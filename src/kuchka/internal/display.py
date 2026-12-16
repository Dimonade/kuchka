"""How the magnitude of a measurement is rendered as text.

A magnitude is an exact `Fraction`, and rendering is the one place it is approximated.
The approximation runs in a `Decimal` context built here, so the text depends on the
value and the format spec alone: the precision, rounding mode, and traps of the
caller's active context have no effect, and the caller's context flags are left as
they were.

Rounding happens once, from the exact value.
The `Decimal` handed to the formatter carries enough digits, plus a marker digit for
any remainder, that a tie in the requested precision is a tie only when the exact
value is one.
"""

from __future__ import annotations

import re
from decimal import MAX_EMAX
from decimal import MAX_PREC
from decimal import MIN_EMIN
from decimal import ROUND_DOWN
from decimal import ROUND_HALF_UP
from decimal import Context
from decimal import Decimal
from decimal import Inexact
from decimal import localcontext
from fractions import Fraction
from typing import Final

DISPLAY_DIGITS: Final = 28
"""Significant digits shown when a format spec gives no precision."""

GUM_DIGITS: Final = 2
"""Significant digits of the uncertainty shown when no precision is given."""

DISPLAY_ROUNDING: Final = ROUND_HALF_UP
"""How a tie rounds: away from zero, so `2.665` shows as `2.67` at two places."""

_GUARD_DIGITS: Final = 5
"""Digits kept beyond the requested precision before the marker digit."""

_PRECISION: Final = re.compile(r"\.(\d+)")

_UNCERTAIN_SPEC: Final = re.compile(
    r"\A"
    r"(?:(?P<fill>.)?(?P<align>[<>^]))?"
    r"(?P<sign>[+\- ])?"
    r"(?P<zero_sign>z)?"
    r"(?P<width>[1-9]\d*)?"
    r"(?P<grouping>[,_])?"
    r"(?:\.(?P<precision>\d+))?"
    r"(?P<kind>[fFgG])?"
    r"\Z",
    re.DOTALL,
)


def _context(precision: int, rounding: str) -> Context:
    return Context(
        prec=precision,
        rounding=rounding,
        Emin=MIN_EMIN,
        Emax=MAX_EMAX,
        capitals=1,
        clamp=0,
        flags=[],
        traps=[],
    )


def _integer_digits(value: Fraction) -> int:
    """Upper bound on the digits left of the point, without rendering the integer."""
    bits = value.numerator.bit_length() - value.denominator.bit_length()
    return max(1, bits * 30103 // 100000 + 2)


def _requested_precision(format_spec: str) -> int | None:
    # NOTE: a `.` followed by digits is always the precision: a fill character is
    # followed by an alignment character, never by a digit.
    found = _PRECISION.search(format_spec)
    if found is None:
        return None
    precision = int(found.group(1))
    if precision > MAX_PREC // 2:
        raise ValueError(f"invalid format string: precision {precision} is too large")
    return precision


def _with_marker(value: Fraction, digits: int) -> Decimal:
    """`value` to `digits` significant digits, with a marker digit if truncated.

    The marker is a trailing `1`.
    It keeps a truncated remainder from looking like an exact tie when the result is
    rounded again to fewer digits.
    """
    context = _context(digits, ROUND_DOWN)
    quotient = context.divide(Decimal(value.numerator), Decimal(value.denominator))
    if not context.flags[Inexact]:
        return quotient
    sign, mantissa, exponent = quotient.as_tuple()
    assert isinstance(exponent, int)  # noqa: S101 -- a finite quotient has an int exponent
    return Decimal((sign, (*mantissa, 1), exponent - 1))


def render(value: Fraction, format_spec: str = "f") -> str:
    """Format `value` with `format_spec`, in the `Decimal` format mini-language.

    Without a precision in the spec the value is rounded to `DISPLAY_DIGITS`
    significant digits; with one, to exactly the places or digits it names.
    Ties follow `DISPLAY_ROUNDING`.
    """
    precision = _requested_precision(format_spec)
    if precision is None:
        digits = DISPLAY_DIGITS + _GUARD_DIGITS
        number = _context(DISPLAY_DIGITS, DISPLAY_ROUNDING).plus(
            _with_marker(value, digits)
        )
    else:
        digits = max(DISPLAY_DIGITS, _integer_digits(value) + precision) + _GUARD_DIGITS
        number = _with_marker(value, digits)
    with localcontext(_context(digits + 1, DISPLAY_ROUNDING)):
        return format(number, format_spec)


def _parse_uncertain_spec(format_spec: str) -> tuple[str, str, str, str, str, str, int]:
    """Parse an `Uncertain` format spec into its alignment, rounding, and mode parts."""
    matched = _UNCERTAIN_SPEC.match(format_spec)
    if matched is None:
        raise ValueError(f"invalid format string: {format_spec!r}")
    fill, align, sign, zero_sign, width, grouping, precision_text, kind_raw = (
        matched.groups("")
    )
    kind = kind_raw.lower()
    nominal_group = "," if grouping else ""
    nominal_prefix = f"{sign}{zero_sign}{nominal_group}"
    if not precision_text:
        if kind == "f":
            msg = (
                "invalid format string: 'f' on Uncertain requires a '.precision', "
                "such as '.3f'"
            )
            raise ValueError(msg)
        return fill, align, width, nominal_prefix, grouping, "g", GUM_DIGITS
    count = int(precision_text)
    if count > MAX_PREC // 2:
        raise ValueError(f"invalid format string: precision {count} is too large")
    if kind == "":
        msg = (
            "invalid format string: give 'f' for decimal places or 'g' for "
            "significant digits of the uncertainty"
        )
        raise ValueError(msg)
    if kind == "g" and count == 0:
        msg = "invalid format string: precision 0 is not allowed with 'g' on Uncertain"
        raise ValueError(msg)
    return fill, align, width, nominal_prefix, grouping, kind, count


def _render_gum_pair(
    nominal: Fraction,
    uncertainty: Fraction,
    nominal_prefix: str,
    decimal_grouping: str,
    sig_digits: int,
) -> tuple[str, str]:
    """Render `(nominal, uncertainty)` to `sig_digits` uncertainty digits."""
    if uncertainty == 0:
        return render(nominal, f"{nominal_prefix}f"), "0"
    marked_unc = _with_marker(
        uncertainty, max(DISPLAY_DIGITS, sig_digits) + _GUARD_DIGITS
    )
    rounded_unc = _context(sig_digits, DISPLAY_ROUNDING).plus(marked_unc)
    quantum_exp = rounded_unc.adjusted() - (sig_digits - 1)
    if quantum_exp <= 0:
        places = -quantum_exp
        nominal_text = render(nominal, f"{nominal_prefix}.{places}f")
        unc_digits = max(DISPLAY_DIGITS, sig_digits + places) + _GUARD_DIGITS
        with localcontext(_context(unc_digits + 1, DISPLAY_ROUNDING)):
            uncertainty_text = format(rounded_unc, f"{decimal_grouping}.{places}f")
        return nominal_text, uncertainty_text
    scaled_nominal = Fraction(nominal.numerator, nominal.denominator * 10**quantum_exp)
    nom_digits = (
        max(DISPLAY_DIGITS, _integer_digits(scaled_nominal) + quantum_exp)
        + _GUARD_DIGITS
    )
    rounded_scaled = _context(nom_digits, DISPLAY_ROUNDING).quantize(
        _with_marker(scaled_nominal, nom_digits), Decimal(1)
    )
    nom_sign, nom_mantissa, _ = rounded_scaled.as_tuple()
    shifted_nominal = (
        Decimal((nom_sign, (0,), 0))
        if nom_mantissa == (0,)
        else Decimal((nom_sign, nom_mantissa, quantum_exp))
    )
    unc_digits = max(nom_digits, sig_digits + quantum_exp + _GUARD_DIGITS)
    with localcontext(_context(unc_digits + 1, DISPLAY_ROUNDING)):
        return (
            format(shifted_nominal, f"{nominal_prefix}.0f"),
            format(rounded_unc, f"{decimal_grouping}.0f"),
        )


def render_uncertain(
    nominal: Fraction, uncertainty: Fraction, format_spec: str = ""
) -> str:
    """Format `(nominal, uncertainty)` as `'nominal ± uncertainty'` per the GUM.

    With an empty spec or `g` / `.Ng`, `uncertainty` is rounded once from its exact
    value to two (or `N`) significant digits and `nominal` is rounded once to the same
    decimal place; when `uncertainty` is zero, `nominal` renders at full positional
    precision alongside `'0'`.
    With `.Nf`, both render to `N` decimal places.
    Ties follow `DISPLAY_ROUNDING`, and rendering is always positional and independent
    of the caller's active `Decimal` context.
    """
    fill, align, width, nominal_prefix, grouping, mode, count = _parse_uncertain_spec(
        format_spec
    )
    decimal_grouping = "," if grouping else ""
    if mode == "f":
        nominal_text = render(nominal, f"{nominal_prefix}.{count}f")
        uncertainty_text = render(uncertainty, f"{decimal_grouping}.{count}f")
    else:
        nominal_text, uncertainty_text = _render_gum_pair(
            nominal, uncertainty, nominal_prefix, decimal_grouping, count
        )
    if grouping == "_":
        nominal_text = nominal_text.replace(",", "_")
        uncertainty_text = uncertainty_text.replace(",", "_")
    pair = f"{nominal_text} \u00b1 {uncertainty_text}"
    if not width:
        return pair
    return format(pair, f"{fill}{align or '>'}{width}s")


__all__ = [
    "DISPLAY_DIGITS",
    "DISPLAY_ROUNDING",
    "GUM_DIGITS",
    "render",
    "render_uncertain",
]
