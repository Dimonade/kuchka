"""Reciprocal temperature: the inverse of a temperature difference."""

from __future__ import annotations

from typing import TYPE_CHECKING
from typing import ClassVar
from typing import overload

from kuchka.dimensions import RECIPROCAL_TEMPERATURE
from kuchka.internal.typing import override
from kuchka.quantities.base import LinearQuantity
from kuchka.quantities.base.registry import _register

if TYPE_CHECKING:
    from fractions import Fraction

    from kuchka.dimensions import Dimension
    from kuchka.numeric import Numeric
    from kuchka.quantities.chemistry.molar_energy import MolarEnergy
    from kuchka.quantities.chemistry.molar_heat_capacity import MolarHeatCapacity
    from kuchka.quantities.length import Length
    from kuchka.quantities.mechanics.energy import Energy
    from kuchka.quantities.mechanics.power import Power
    from kuchka.quantities.mechanics.specific_energy import SpecificEnergy
    from kuchka.quantities.mechanics.velocity_squared import VelocitySquared
    from kuchka.quantities.proportion import Proportion
    from kuchka.quantities.temporal import Frequency
    from kuchka.quantities.thermal import TemperatureDelta
    from kuchka.quantities.thermodynamics.heat_capacity import HeatCapacity
    from kuchka.quantities.thermodynamics.heating_rate import HeatingRate
    from kuchka.quantities.thermodynamics.length_temperature import LengthTemperature
    from kuchka.quantities.thermodynamics.specific_heat_capacity import (
        SpecificHeatCapacity,
    )
    from kuchka.quantities.thermodynamics.thermal_conductance import ThermalConductance


class ReciprocalTemperature(LinearQuantity):
    """The inverse of a temperature difference, in reciprocal kelvins (K⁻¹).

    It is the natural result of expressions such as a thermal expansion coefficient,
    ``(change in length / length) / temperature difference``.
    Celsius intervals have the same size as kelvins; Fahrenheit and Rankine inverses
    carry the reciprocal of their 5/9 scale.
    """

    dimension: ClassVar[Dimension] = RECIPROCAL_TEMPERATURE
    __slots__ = ()

    # BEGIN GENERATED __mul__
    @overload
    def __mul__(self, other: Energy) -> HeatCapacity: ...
    @overload
    def __mul__(self, other: HeatingRate) -> Frequency: ...
    @overload
    def __mul__(self, other: LengthTemperature) -> Length: ...
    @overload
    def __mul__(self, other: MolarEnergy) -> MolarHeatCapacity: ...
    @overload
    def __mul__(self, other: Power) -> ThermalConductance: ...
    @overload
    def __mul__(self, other: Proportion) -> ReciprocalTemperature: ...
    @overload
    def __mul__(self, other: SpecificEnergy) -> SpecificHeatCapacity: ...
    @overload
    def __mul__(self, other: TemperatureDelta) -> Fraction: ...
    @overload
    def __mul__(self, other: VelocitySquared) -> SpecificHeatCapacity: ...
    @overload
    def __mul__(self, other: Numeric) -> ReciprocalTemperature: ...
    @overload
    def __mul__(self, other: LinearQuantity | Numeric) -> LinearQuantity | Fraction: ...

    # END GENERATED

    @override
    def __mul__(self, other: LinearQuantity | Numeric) -> LinearQuantity | Fraction:
        return super().__mul__(other)

    # BEGIN GENERATED __truediv__
    @overload
    def __truediv__(self, other: Proportion) -> ReciprocalTemperature: ...
    @overload
    def __truediv__(self, other: ReciprocalTemperature) -> Proportion: ...
    @overload
    def __truediv__(self, other: Numeric) -> ReciprocalTemperature: ...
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
    def __rtruediv__(self, other: Numeric) -> TemperatureDelta: ...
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


_register(RECIPROCAL_TEMPERATURE, ReciprocalTemperature)

__all__ = ["ReciprocalTemperature"]
