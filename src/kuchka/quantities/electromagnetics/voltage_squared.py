"""VoltageSquared: a voltage times a voltage."""

from __future__ import annotations

from typing import TYPE_CHECKING
from typing import ClassVar
from typing import overload

from kuchka.dimensions import VOLTAGE_SQUARED
from kuchka.internal.display import render
from kuchka.internal.roots import square_root
from kuchka.internal.typing import override
from kuchka.quantities.base import LinearQuantity
from kuchka.quantities.base.registry import _register
from kuchka.quantities.electromagnetics.voltage import Voltage

if TYPE_CHECKING:
    from fractions import Fraction

    from kuchka.dimensions import Dimension
    from kuchka.numeric import Numeric
    from kuchka.quantities.electromagnetics.capacitance import Capacitance
    from kuchka.quantities.electromagnetics.conductance import Conductance
    from kuchka.quantities.electromagnetics.electric_field_strength_squared import (
        ElectricFieldStrengthSquared,
    )
    from kuchka.quantities.electromagnetics.permittivity import Permittivity
    from kuchka.quantities.electromagnetics.resistance import Resistance
    from kuchka.quantities.geometry.area import Area
    from kuchka.quantities.geometry.reciprocal_area import ReciprocalArea
    from kuchka.quantities.mechanics.energy import Energy
    from kuchka.quantities.mechanics.force import Force
    from kuchka.quantities.mechanics.power import Power
    from kuchka.quantities.proportion import Proportion


class VoltageSquared(LinearQuantity):
    """A voltage times a voltage, in square volts.

        dissipated = Volt(230) * Volt(230) / Ohm(52.9)   # a Power of 1 kW

    It is the square the formulas of an electric circuit are written with, so they hold
    in any grouping of the factors: `VoltageSquared / Resistance` is a `Power`,
    `VoltageSquared * Conductance` a `Power`, and `Capacitance * VoltageSquared` an
    `Energy`, where `Capacitance * Voltage * Voltage` and `Voltage * Voltage *
    Capacitance` give the same result.
    `VoltageSquared / Area` is an `ElectricFieldStrengthSquared`.
    A power of a `Voltage` is a `VoltageSquared` for the exponent 2.

    `sqrt()` returns the `Voltage` it is the square of, exactly when that voltage is
    rational:

        (Volt(3) ** 2).sqrt() == Volt(3)

    The effective (RMS) voltage of a signal is the square root of its mean square, and
    a mean square is exact where the root is not, so a signal is best kept as a
    `VoltageSquared` until a voltage is read out of it.
    """

    dimension: ClassVar[Dimension] = VOLTAGE_SQUARED
    __slots__ = ()

    def sqrt(self) -> Voltage:
        """Return the voltage this is the square of, in volts.

        The root of a perfect square is exact, so ``(Volt(3) ** 2).sqrt() ==
        Volt(3)``, and 1/2 V² has the irrational root ``0.7071...`` V, evaluated in
        `Decimal` at the active context precision and stored as the exact `Fraction`
        of that `Decimal`.
        Raises `InvalidMeasurementError` for a negative square, which has no real
        root.
        """
        what = f"{render(self._magnitude, '.6g')} V²"
        return Voltage._make(
            square_root(self._magnitude, what=what), Voltage.canonical_unit
        )

    # BEGIN GENERATED __mul__
    @overload
    def __mul__(self, other: Capacitance) -> Energy: ...
    @overload
    def __mul__(self, other: Conductance) -> Power: ...
    @overload
    def __mul__(self, other: Permittivity) -> Force: ...
    @overload
    def __mul__(self, other: Proportion) -> VoltageSquared: ...
    @overload
    def __mul__(self, other: ReciprocalArea) -> ElectricFieldStrengthSquared: ...
    @overload
    def __mul__(self, other: Numeric) -> VoltageSquared: ...
    @overload
    def __mul__(self, other: LinearQuantity | Numeric) -> LinearQuantity | Fraction: ...

    # END GENERATED

    @override
    def __mul__(self, other: LinearQuantity | Numeric) -> LinearQuantity | Fraction:
        return super().__mul__(other)

    # BEGIN GENERATED __truediv__
    @overload
    def __truediv__(self, other: Area) -> ElectricFieldStrengthSquared: ...
    @overload
    def __truediv__(self, other: ElectricFieldStrengthSquared) -> Area: ...
    @overload
    def __truediv__(self, other: Power) -> Resistance: ...
    @overload
    def __truediv__(self, other: Proportion) -> VoltageSquared: ...
    @overload
    def __truediv__(self, other: Resistance) -> Power: ...
    @overload
    def __truediv__(self, other: Voltage) -> Voltage: ...
    @overload
    def __truediv__(self, other: VoltageSquared) -> Proportion: ...
    @overload
    def __truediv__(self, other: Numeric) -> VoltageSquared: ...
    @overload
    def __truediv__(
        self, other: LinearQuantity | Numeric
    ) -> LinearQuantity | Fraction: ...

    # END GENERATED

    @override
    def __truediv__(self, other: LinearQuantity | Numeric) -> LinearQuantity | Fraction:
        return super().__truediv__(other)

    # BEGIN GENERATED __rtruediv__
    # END GENERATED

    @override
    def __rtruediv__(
        self, other: LinearQuantity | Numeric
    ) -> LinearQuantity | Fraction:
        return super().__rtruediv__(other)


_register(VOLTAGE_SQUARED, VoltageSquared)

__all__ = ["VoltageSquared"]
