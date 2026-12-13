"""VoltageLevel: the level of a voltage against a reference, such as -10 dBV.

A voltage level states how many times a voltage exceeds a reference voltage, on a
logarithmic scale: ``20 * log10(voltage / reference)`` decibels.
The reference is 1 V for the decibel-volt, the canonical unit, 1 mV for the
decibel-millivolt, and 1 µV for the decibel-microvolt.
See `kuchka.units.electromagnetics.voltage_level` for the unit constructors and worked
examples.

The voltage of a level is an effective (RMS) voltage.
A voltage is a root-power quantity, since the power it delivers into a resistance goes
with its square, so ten times the voltage is 20 dB more.
A level of the same signal as a voltage and as a power therefore differs by the
resistance it works into, and `to_power_level()` and `from_power_level()` take it
explicitly.

A level against a reference is a point on a scale, as a temperature is, so two levels
do not add: the difference of two levels is a `LogarithmicRatio`, and a level shifts by
one.
The units of a voltage level differ by an offset, so converting a level between them is
exact for the decibel-volt, the decibel-millivolt, and the decibel-microvolt, and exact
to 100 decimal places for the decibel-unloaded, whose reference is irrational.

Converting between a level and the voltage it describes evaluates a logarithm.
It runs in `Decimal` at the active context precision and the result is stored as the
exact `Fraction` of that `Decimal`.
A level that is a whole multiple of 20 dB from the reference converts exactly.
"""

from __future__ import annotations

from typing import TYPE_CHECKING
from typing import ClassVar
from typing import Self
from typing import cast

from kuchka.dimensions import VOLTAGE
from kuchka.internal.display import render
from kuchka.internal.logarithm import log10_of
from kuchka.quantities.base import ReferencedLogarithmicQuantity
from kuchka.quantities.base.registry import _register
from kuchka.quantities.electromagnetics.resistance import Resistance
from kuchka.quantities.electromagnetics.voltage import Voltage
from kuchka.quantities.mechanics.power_level import PowerLevel

if TYPE_CHECKING:
    from fractions import Fraction

    from kuchka.dimensions import Dimension
    from kuchka.quantities.base import LinearQuantity


def _resistance_decibels(resistance: Resistance) -> Fraction:
    """Return ``10 * log10(resistance / 1 ohm)``, the offset between the two scales.

    A power level and a voltage level of one signal differ by this many decibels.

    Raises
    ------
    TypeError
        `resistance` is not a `Resistance`.
    InvalidMeasurementError
        `resistance` is not positive, which a load cannot be.

    """
    if not isinstance(resistance, Resistance):
        msg = (
            "the resistance a level works into is a Resistance, such as Ohm(50), "
            f"not {type(resistance).__name__} ({resistance!r})."
        )
        raise TypeError(msg)
    ohms = resistance._magnitude  # noqa: SLF001 -- the exact value, in ohms
    what = f"a resistance of {render(ohms, '.6g')} ohm"
    return log10_of(ohms, what=what, kind="resistance") * 10


class VoltageLevel(ReferencedLogarithmicQuantity):
    """The level of an effective voltage against a reference voltage, in decibels.

    Supports the arithmetic of `ReferencedLogarithmicQuantity`, plus conversion to and
    from the `Voltage` a level describes, and to and from the `PowerLevel` it makes
    into a resistance.
    A voltage is a root-power quantity, so ten times the voltage is 20 dB more.
    """

    dimension: ClassVar[Dimension] = VOLTAGE
    _reference_type: ClassVar[type[LinearQuantity]] = Voltage
    _decibels_per_decade: ClassVar[int] = 20
    __slots__ = ()

    def to_voltage(self) -> Voltage:
        """Return the effective (RMS) voltage this level describes.

        ``DecibelVolt(20).to_voltage() == Volt(10)``.
        Raises `InvalidMeasurementError` for a level whose voltage is beyond the range
        `Decimal` can represent.
        """
        return cast("Voltage", self._to_reference())

    @classmethod
    def from_voltage(cls, voltage: Voltage) -> Self:
        """Return the level, in decibel-volts, of an effective (RMS) voltage.

        ``VoltageLevel.from_voltage(Millivolt(1)) == DecibelMillivolt(0)``.
        Raises `InvalidMeasurementError` unless the voltage is positive, and
        `TypeError` unless it is a `Voltage`.
        """
        return cls._from_reference(voltage)

    def to_power_level(self, into: Resistance) -> PowerLevel:
        """Return the level of the power this voltage delivers into `into`.

        The power of an effective voltage ``V`` in a resistance ``R`` is ``V² / R``,
        so the power level is the voltage level less ``10 * log10(R / 1 ohm)``
        decibels, a logarithm taken of the resistance alone.
        ``DecibelMillivolt(0).to_power_level(Ohm(75))`` is the -48.75 dBm of a cable
        television signal of 0 dBmV.
        Raises `InvalidMeasurementError` unless the resistance is positive, and
        `TypeError` unless it is a `Resistance`.
        """
        decibels = _resistance_decibels(into)
        return PowerLevel._make(self._magnitude - decibels, PowerLevel.canonical_unit)

    @classmethod
    def from_power_level(cls, power_level: PowerLevel, into: Resistance) -> Self:
        """Return the voltage level of a power level that works into `into`.

        The inverse of `to_power_level`.
        Raises `InvalidMeasurementError` unless the resistance is positive, `TypeError`
        unless it is a `Resistance` or the level is not a `PowerLevel`.
        """
        if not isinstance(power_level, PowerLevel):
            msg = (
                f"a {cls.__name__} is made from a PowerLevel, "
                f"not {type(power_level).__name__} ({power_level!r})."
            )
            raise TypeError(msg)
        decibels = _resistance_decibels(into)
        return cls._make(power_level._magnitude + decibels, cls.canonical_unit)  # noqa: SLF001 -- same class family, same storage


_register(VOLTAGE, VoltageLevel)

__all__ = ["VoltageLevel"]
