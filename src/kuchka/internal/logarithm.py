"""Powers and logarithms of ten, the one place a level leaves exact arithmetic.

A level is the logarithm of a ratio, so converting between a level and the linear
quantity it describes is the only step of the library that evaluates a function with an
irrational result.
It runs in `Decimal` at the active context precision, and the result is stored as the
exact `Fraction` of that `Decimal`.
A whole power of ten, such as `10 ** 3` or `log10(0.001)`, comes out exact.
"""

from __future__ import annotations

from decimal import Decimal
from decimal import Overflow
from typing import TYPE_CHECKING

from kuchka.errors import InvalidMeasurementError
from kuchka.numeric import to_decimal
from kuchka.numeric import to_exact

if TYPE_CHECKING:
    from fractions import Fraction


def power_of_ten(exponent: Fraction, *, what: str) -> Fraction:
    """Return ``10 ** exponent`` as an exact `Fraction` of the `Decimal` result.

    `what` names the conversion for the error, such as ``"a level of 3 dB as a linear
    ratio"``.

    Raises
    ------
    InvalidMeasurementError
        The result is beyond the range `Decimal` can represent, as a power of ten of a
        very large or very small exponent is.

    """
    msg = (
        f"cannot express {what}: "
        "the result is outside the range `Decimal` can represent."
    )
    try:
        result = Decimal(10) ** to_decimal(exponent)
    except Overflow as exc:
        raise InvalidMeasurementError(msg) from exc
    if result == 0:
        raise InvalidMeasurementError(msg)
    return to_exact(result)


def log10_of(value: Fraction, *, what: str, kind: str) -> Fraction:
    """Return ``log10(value)`` as an exact `Fraction` of the `Decimal` result.

    `what` names the value whose logarithm is taken, such as ``"a ratio of 0"``, and
    `kind` names what has to be positive, such as ``"ratio"``.

    Raises
    ------
    InvalidMeasurementError
        `value` is not positive, which no logarithm exists for.

    """
    if value <= 0:
        msg = (
            f"cannot express {what} logarithmically: "
            f"only a positive {kind} has a logarithm."
        )
        raise InvalidMeasurementError(msg)
    return to_exact(to_decimal(value).log10())
