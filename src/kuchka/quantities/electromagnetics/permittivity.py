"""Permittivity: how a material stores electric field energy."""

from __future__ import annotations

from typing import TYPE_CHECKING
from typing import ClassVar
from typing import overload

from kuchka.dimensions import PERMITTIVITY
from kuchka.internal.typing import override
from kuchka.quantities.base import LinearQuantity
from kuchka.quantities.base.registry import _register

if TYPE_CHECKING:
    from fractions import Fraction

    from kuchka.dimensions import Dimension
    from kuchka.numeric import Numeric
    from kuchka.quantities.electromagnetics.capacitance import Capacitance
    from kuchka.quantities.electromagnetics.conductance import Conductance
    from kuchka.quantities.electromagnetics.electric_field_strength import (
        ElectricFieldStrength,
    )
    from kuchka.quantities.electromagnetics.electric_field_strength_squared import (
        ElectricFieldStrengthSquared,
    )
    from kuchka.quantities.electromagnetics.electrical_conductivity import (
        ElectricalConductivity,
    )
    from kuchka.quantities.electromagnetics.electrical_resistivity import (
        ElectricalResistivity,
    )
    from kuchka.quantities.electromagnetics.linear_charge_density import (
        LinearChargeDensity,
    )
    from kuchka.quantities.electromagnetics.surface_charge_density import (
        ElectricFluxDensity,
    )
    from kuchka.quantities.electromagnetics.voltage import Voltage
    from kuchka.quantities.electromagnetics.voltage_squared import VoltageSquared
    from kuchka.quantities.kinematics.velocity import Velocity
    from kuchka.quantities.length import Length
    from kuchka.quantities.mechanics.energy_density import EnergyDensity
    from kuchka.quantities.mechanics.force import Force
    from kuchka.quantities.proportion import Proportion
    from kuchka.quantities.temporal import Frequency
    from kuchka.quantities.temporal import Time


class Permittivity(LinearQuantity):
    """How a material stores energy in an electric field: capacitance per length."""

    dimension: ClassVar[Dimension] = PERMITTIVITY
    __slots__ = ()

    # BEGIN GENERATED __mul__
    @overload
    def __mul__(self, other: ElectricFieldStrength) -> ElectricFluxDensity: ...
    @overload
    def __mul__(self, other: ElectricFieldStrengthSquared) -> EnergyDensity: ...
    @overload
    def __mul__(self, other: ElectricalResistivity) -> Time: ...
    @overload
    def __mul__(self, other: Frequency) -> ElectricalConductivity: ...
    @overload
    def __mul__(self, other: Length) -> Capacitance: ...
    @overload
    def __mul__(self, other: Proportion) -> Permittivity: ...
    @overload
    def __mul__(self, other: Velocity) -> Conductance: ...
    @overload
    def __mul__(self, other: Voltage) -> LinearChargeDensity: ...
    @overload
    def __mul__(self, other: VoltageSquared) -> Force: ...
    @overload
    def __mul__(self, other: Numeric) -> Permittivity: ...
    @overload
    def __mul__(self, other: LinearQuantity | Numeric) -> LinearQuantity | Fraction: ...

    # END GENERATED

    @override
    def __mul__(self, other: LinearQuantity | Numeric) -> LinearQuantity | Fraction:
        return super().__mul__(other)

    # BEGIN GENERATED __truediv__
    @overload
    def __truediv__(self, other: ElectricalConductivity) -> Time: ...
    @overload
    def __truediv__(self, other: Permittivity) -> Proportion: ...
    @overload
    def __truediv__(self, other: Proportion) -> Permittivity: ...
    @overload
    def __truediv__(self, other: Time) -> ElectricalConductivity: ...
    @overload
    def __truediv__(self, other: Numeric) -> Permittivity: ...
    @overload
    def __truediv__(
        self, other: LinearQuantity | Numeric
    ) -> LinearQuantity | Fraction: ...

    # END GENERATED

    @override
    def __truediv__(self, other: LinearQuantity | Numeric) -> LinearQuantity | Fraction:
        return super().__truediv__(other)


_register(PERMITTIVITY, Permittivity)

__all__ = ["Permittivity"]
