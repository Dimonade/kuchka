"""Thermal conductance: the power transferred per temperature difference.

Its dimension is `Power / TemperatureDelta`, and its coherent SI unit is the watt per
kelvin (`W/K`).
It is the reciprocal of `ThermalResistance`.
Multiplying a thermal conductance by a temperature difference gives the transferred
power. Multiplying `ThermalConductivity` by the effective geometry factor
`Area / Length` gives a thermal conductance.
"""

from __future__ import annotations

from typing import TYPE_CHECKING
from typing import ClassVar
from typing import overload

from kuchka.dimensions import THERMAL_CONDUCTANCE
from kuchka.internal.typing import override
from kuchka.quantities.base import LinearQuantity
from kuchka.quantities.base.registry import _register

if TYPE_CHECKING:
    from fractions import Fraction

    from kuchka.dimensions import Dimension
    from kuchka.numeric import Numeric
    from kuchka.quantities.chemistry.molar_flow_rate import MolarFlowRate
    from kuchka.quantities.chemistry.molar_heat_capacity import MolarHeatCapacity
    from kuchka.quantities.length import Length
    from kuchka.quantities.mechanics.mass_flow_rate import MassFlowRate
    from kuchka.quantities.mechanics.power import Power
    from kuchka.quantities.proportion import Proportion
    from kuchka.quantities.temporal import Frequency
    from kuchka.quantities.temporal import Time
    from kuchka.quantities.thermal import TemperatureDelta
    from kuchka.quantities.thermodynamics.heat_capacity import HeatCapacity
    from kuchka.quantities.thermodynamics.reciprocal_temperature import (
        ReciprocalTemperature,
    )
    from kuchka.quantities.thermodynamics.specific_heat_capacity import (
        SpecificHeatCapacity,
    )
    from kuchka.quantities.thermodynamics.thermal_conductivity import (
        ThermalConductivity,
    )
    from kuchka.quantities.thermodynamics.thermal_resistance import ThermalResistance


class ThermalConductance(LinearQuantity):
    """The rate of heat transfer per kelvin of temperature difference."""

    dimension: ClassVar[Dimension] = THERMAL_CONDUCTANCE
    __slots__ = ()

    # BEGIN GENERATED __mul__
    @overload
    def __mul__(self, other: Proportion) -> ThermalConductance: ...
    @overload
    def __mul__(self, other: TemperatureDelta) -> Power: ...
    @overload
    def __mul__(self, other: ThermalResistance) -> Fraction: ...
    @overload
    def __mul__(self, other: Time) -> HeatCapacity: ...
    @overload
    def __mul__(self, other: Numeric) -> ThermalConductance: ...
    @overload
    def __mul__(self, other: LinearQuantity | Numeric) -> LinearQuantity | Fraction: ...

    # END GENERATED

    @override
    def __mul__(self, other: LinearQuantity | Numeric) -> LinearQuantity | Fraction:
        return super().__mul__(other)

    # BEGIN GENERATED __truediv__
    @overload
    def __truediv__(self, other: Frequency) -> HeatCapacity: ...
    @overload
    def __truediv__(self, other: HeatCapacity) -> Frequency: ...
    @overload
    def __truediv__(self, other: Length) -> ThermalConductivity: ...
    @overload
    def __truediv__(self, other: MassFlowRate) -> SpecificHeatCapacity: ...
    @overload
    def __truediv__(self, other: MolarFlowRate) -> MolarHeatCapacity: ...
    @overload
    def __truediv__(self, other: MolarHeatCapacity) -> MolarFlowRate: ...
    @overload
    def __truediv__(self, other: Power) -> ReciprocalTemperature: ...
    @overload
    def __truediv__(self, other: Proportion) -> ThermalConductance: ...
    @overload
    def __truediv__(self, other: ReciprocalTemperature) -> Power: ...
    @overload
    def __truediv__(self, other: SpecificHeatCapacity) -> MassFlowRate: ...
    @overload
    def __truediv__(self, other: ThermalConductance) -> Proportion: ...
    @overload
    def __truediv__(self, other: ThermalConductivity) -> Length: ...
    @overload
    def __truediv__(self, other: Numeric) -> ThermalConductance: ...
    @overload
    def __truediv__(
        self, other: LinearQuantity | Numeric
    ) -> LinearQuantity | Fraction: ...

    # END GENERATED

    @override
    def __truediv__(self, other: LinearQuantity | Numeric) -> LinearQuantity | Fraction:
        return super().__truediv__(other)

    # BEGIN GENERATED __rtruediv__
    @overload
    def __rtruediv__(self, other: Numeric) -> ThermalResistance: ...
    @overload
    def __rtruediv__(
        self, other: LinearQuantity | Numeric
    ) -> LinearQuantity | Fraction: ...

    # END GENERATED

    @override
    def __rtruediv__(
        self, other: LinearQuantity | Numeric
    ) -> LinearQuantity | Fraction:
        return super().__rtruediv__(other)


_register(THERMAL_CONDUCTANCE, ThermalConductance)

__all__ = ["ThermalConductance"]
