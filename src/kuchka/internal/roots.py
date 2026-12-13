"""Square roots: exact where the root is rational, `Decimal` precision otherwise."""

from __future__ import annotations

from fractions import Fraction
from math import isqrt

from kuchka.errors import InvalidMeasurementError
from kuchka.numeric import to_decimal
from kuchka.numeric import to_exact


def square_root(value: Fraction, *, what: str) -> Fraction:
    """Return the square root of `value` as an exact `Fraction`.

    A perfect square of integers, such as 9/4, has an exact root.
    Any other value has an irrational root, which is evaluated in `Decimal` at the
    active context precision and stored as the exact `Fraction` of that `Decimal`.
    `what` names the value for the error, such as ``"-1 V²"``.

    Raises
    ------
    InvalidMeasurementError
        `value` is negative, which has no real square root.

    """
    if value < 0:
        msg = (
            f"cannot take the square root of {what}: "
            "only a value of zero or more has a real square root."
        )
        raise InvalidMeasurementError(msg)
    numerator = isqrt(value.numerator)
    denominator = isqrt(value.denominator)
    if (
        numerator * numerator == value.numerator
        and denominator * denominator == value.denominator
    ):
        return Fraction(numerator, denominator)
    return to_exact(to_decimal(value).sqrt())
