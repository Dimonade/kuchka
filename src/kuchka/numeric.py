"""Numeric coercion: boundary validation into Fraction, materialization into Decimal.

Three functions, three directions:

- `to_exact`: raw input at a construction boundary -> `Fraction`.
    Every unit constructor (`Volt`, `Ampere`, `Celsius`, ...) routes through this.
    Rejects anything that is not `int`, `float`, `Decimal`, or `Fraction`, plus `bool`,
    non-finite `float`/`Decimal` values, and numbers larger than
    `kuchka.internal.limits.NUMERIC_LIMITS` allows.
- `to_decimal`: an already-exact `Fraction` -> `Decimal`, for computations that run
    in `Decimal` (logarithms and powers).
    Exact when the denominator's prime factors are 2 and 5;
    rounded to the active `Decimal` context precision otherwise.
    Display has its own path, `kuchka.internal.display.render`, which does not read
    the active context.

- `to_float`: an exact magnitude -> `float`, for the boundary of code that takes plain
    numbers (`time.sleep`, a vendor SDK, a plot).
    The one lossy step of the library, so it is named and checked: a magnitude outside
    the range of a `float`, or so small that a `float` would hold it as zero, raises
    where `float(Fraction)` would raise a bare `OverflowError` or silently give zero.

`int` and `Decimal` convert to `Fraction` exactly, with no rounding, in either
direction.
`float` is routed through `str()` before parsing: `Volt(4.2)` stores the digits typed
(`Fraction(str(4.2)) == Fraction(21, 5)`), not float's binary representation of them.
`Fraction` is stored as-is: `Litre(Fraction(5, 18)).value_in(LITRE) == Fraction(5, 18)`.
"""

from __future__ import annotations

from decimal import Decimal
from fractions import Fraction
from numbers import Integral

from kuchka.errors import DivisionByZeroError
from kuchka.errors import InvalidMeasurementError
from kuchka.internal.limits import NUMERIC_LIMITS

Numeric = int | float | Decimal | Fraction


def _too_large(subject: str, detail: str) -> InvalidMeasurementError:
    # NOTE: `subject` describes the value by its size; the value itself is never
    # rendered, because rendering a number of this size is the cost being avoided.
    return InvalidMeasurementError(
        f"cannot construct a measurement from {subject}: {detail}.",
    )


def _check_integer(value: int, subject: str) -> None:
    limit = NUMERIC_LIMITS.max_exact_bits
    if value.bit_length() > limit:
        raise _too_large(subject, f"it needs more than {limit} bits to store exactly")


def _check_fraction(value: Fraction) -> None:
    subject = (
        f"a Fraction with a {value.numerator.bit_length()}-bit numerator and a "
        f"{value.denominator.bit_length()}-bit denominator"
    )
    _check_integer(value.numerator, subject)
    _check_integer(value.denominator, subject)


def _check_decimal(value: Decimal) -> None:
    limits = NUMERIC_LIMITS
    _, digits, exponent = value.as_tuple()
    subject = f"a Decimal with {len(digits)} digits and exponent {exponent}"
    if abs(int(exponent)) > limits.max_decimal_exponent:
        raise _too_large(
            subject, f"the exponent must be within +/-{limits.max_decimal_exponent}"
        )
    if len(digits) > limits.max_decimal_digits:
        raise _too_large(
            subject, f"at most {limits.max_decimal_digits} digits are accepted"
        )


def to_exact(value: object) -> Fraction:
    """Coerce `value` into an exact `Fraction`."""
    # NOTE: bool is a subclass of int.
    # Therefore, True/False silently becoming 1/0 is rejected explicitly.
    if isinstance(value, bool):
        raise InvalidMeasurementError(
            f"cannot construct a measurement from a bool ({value!r}); "
            "expected int, float, Decimal, or Fraction",
        )
    if isinstance(value, Fraction):
        _check_fraction(value)
        return value
    if isinstance(value, int):
        _check_integer(value, f"an int of {value.bit_length()} bits")
        return Fraction(value)
    if isinstance(value, Integral):
        # An integer of another library, such as `numpy.int16`; `bool` is refused above.
        return to_exact(int(value))
    if isinstance(value, Decimal):
        if not value.is_finite():
            raise InvalidMeasurementError(
                f"cannot construct a measurement from {value!r}: not finite.",
            )
        _check_decimal(value)
        return Fraction(value)
    if isinstance(value, float):
        try:
            return Fraction(str(value))
        except ValueError as exc:
            raise InvalidMeasurementError(
                f"cannot construct a measurement from {value!r}: not finite.",
            ) from exc

    type_name = type(value).__name__
    hint = ""
    if hasattr(value, "value_in") or hasattr(value, "dimension"):
        hint = (
            " It looks like you passed a measurement where a plain number "
            "was expected -- did you mean to use its value_in(unit), or is "
            "this a dimension mismatch?"
        )
    raise InvalidMeasurementError(
        f"cannot construct a measurement from {type_name}; expected int, "
        f"float, Decimal, or Fraction.{hint}",
    )


def exact_quotient(
    dividend: Fraction, divisor: Fraction, *, left: object, right: object
) -> Fraction:
    """Divide exactly, raising `DivisionByZeroError` for a zero `divisor`.

    `left` and `right` are the operands as the caller received them, quoted in the
    error.
    """
    if not divisor:
        raise DivisionByZeroError(left, right)
    return dividend / divisor


def to_float(magnitude: Fraction) -> float:
    """Return `magnitude` as the nearest `float`, or raise `InvalidMeasurementError`.

    Raises
    ------
    InvalidMeasurementError
        If `magnitude` is beyond the range of a `float`, or is not zero and so small
        that a `float` would hold it as zero.

    """
    try:
        result = float(magnitude)
    except OverflowError:
        msg = f"{magnitude} is beyond the range of a float."
        raise InvalidMeasurementError(msg) from None
    if result == 0.0 and magnitude != 0:
        msg = f"{magnitude} is so small that a float would write it as zero."
        raise InvalidMeasurementError(msg)
    return result


def to_decimal(value: Fraction) -> Decimal:
    """Materialize an exact `Fraction` as a `Decimal` at the active precision."""
    return Decimal(value.numerator) / Decimal(value.denominator)


__all__ = ["Numeric", "to_decimal", "to_exact"]
