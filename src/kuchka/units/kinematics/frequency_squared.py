"""FrequencySquared constructors: reciprocal seconds squared.

`FrequencySquared` is what a frequency times a frequency gives:

>>> from kuchka import Hertz
>>> Hertz(3) * Hertz(4)
12 1/s²

Examples
--------
The square of the natural frequency of a 250 g mass on a 100 N/m spring:

>>> from kuchka import Kilogram
>>> from kuchka import NewtonPerMetre
>>> NewtonPerMetre(100) / Kilogram(0.25)
400 1/s²

Notes
-----
`1/s²`, `s⁻²`, and `Hz²` are one unit.
The rate of change of a frequency is a `FrequencyDrift`, which `to_frequency_drift()`
gives.

"""

from __future__ import annotations

from decimal import Decimal
from typing import TYPE_CHECKING

from kuchka.dimensions import FREQUENCY_SQUARED
from kuchka.internal.unit_table import unit_table
from kuchka.quantities import FrequencySquared
from kuchka.quantities import UnitDef

if TYPE_CHECKING:
    from collections.abc import Callable
    from collections.abc import Mapping

    from kuchka.numeric import Numeric

PER_SECOND_SQUARED = UnitDef(
    "per_second_squared",
    "1/s²",
    Decimal(1),
    FREQUENCY_SQUARED,
    aliases=("s⁻²", "/s²", "Hz²"),
    words=("per second squared",),
)

FrequencySquared.canonical_unit = PER_SECOND_SQUARED


def PerSecondSquared(value: Numeric) -> FrequencySquared:
    """Construct a FrequencySquared from reciprocal seconds squared.

    Parameters
    ----------
    value : Numeric
        Magnitude in reciprocal seconds squared.

    Returns
    -------
    FrequencySquared
        FrequencySquared represented in reciprocal seconds squared.

    Examples
    --------
    A servo loop model carries the square of its natural frequency:

    >>> PerSecondSquared(400)
    400 1/s²

    A pendulum a quarter of a metre long has the same square, `g / L`, near:

    >>> from kuchka import Metre
    >>> from kuchka import MetrePerSecondSquared
    >>> MetrePerSecondSquared(10) / Metre(0.25)
    40 1/s²

    """
    return FrequencySquared.of(value, PER_SECOND_SQUARED)


FREQUENCY_SQUARED_UNITS: Mapping[str, Callable[[Numeric], FrequencySquared]] = (
    unit_table("FREQUENCY_SQUARED_UNITS", {PER_SECOND_SQUARED: PerSecondSquared})
)

__all__ = [
    "FREQUENCY_SQUARED_UNITS",
    "PER_SECOND_SQUARED",
    "PerSecondSquared",
]
