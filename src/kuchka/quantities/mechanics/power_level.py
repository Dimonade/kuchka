"""PowerLevel: the level of a power against a reference, such as -10 dBm.

A power level states how many times a power exceeds a reference power, on a logarithmic
scale: ``10 * log10(power / reference)`` decibels.
The reference is 1 W for the decibel-watt, the canonical unit, and 1 mW for the
decibel-milliwatt.
See `kuchka.units.mechanics.power_level` for the unit constructors and worked examples.

A level against a reference is a point on a scale, as a temperature is, so two levels
do not add: the difference of two levels is a `LogarithmicRatio`, and a level shifts by
one.
The units of a power level differ by an offset, so converting a level between them is
exact: 0 dBW is exactly 30 dBm.

Converting between a level and the power it describes is the one place a logarithm is
evaluated.
It runs in `Decimal` at the active context precision and the result is stored as the
exact `Fraction` of that `Decimal`.
A level that is a whole multiple of 10 dB from the reference converts exactly, since the
power is then an exact power of ten.
"""

from __future__ import annotations

from typing import TYPE_CHECKING
from typing import ClassVar
from typing import Self
from typing import cast

from kuchka.dimensions import POWER
from kuchka.quantities.base import ReferencedLogarithmicQuantity
from kuchka.quantities.base.registry import _register
from kuchka.quantities.mechanics.power import Power

if TYPE_CHECKING:
    from kuchka.dimensions import Dimension
    from kuchka.quantities.base import LinearQuantity


class PowerLevel(ReferencedLogarithmicQuantity):
    """The level of a power against a reference power, in decibels.

    Supports the arithmetic of `ReferencedLogarithmicQuantity`, plus conversion to and
    from the `Power` a level describes.
    A power is a power quantity, so ten times the power is 10 dB more.
    """

    dimension: ClassVar[Dimension] = POWER
    _reference_type: ClassVar[type[LinearQuantity]] = Power
    _decibels_per_decade: ClassVar[int] = 10
    __slots__ = ()

    def to_power(self) -> Power:
        """Return the power this level describes.

        ``DecibelMilliwatt(30).to_power() == Watt(1)``.
        Raises `InvalidMeasurementError` for a level whose power is beyond the range
        `Decimal` can represent.
        """
        return cast("Power", self._to_reference())

    @classmethod
    def from_power(cls, power: Power) -> Self:
        """Return the level, in decibel-watts, of a power.

        ``PowerLevel.from_power(Milliwatt(1)) == DecibelMilliwatt(0)``.
        Raises `InvalidMeasurementError` unless the power is positive, and `TypeError`
        unless it is a `Power`.
        """
        return cls._from_reference(power)


_register(POWER, PowerLevel)

__all__ = ["PowerLevel"]
