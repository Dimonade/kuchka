"""ReciprocalArea: one over an area."""

from __future__ import annotations

from typing import TYPE_CHECKING
from typing import ClassVar
from typing import overload

from kuchka.dimensions import RECIPROCAL_AREA
from kuchka.internal.typing import override
from kuchka.quantities.base import LinearQuantity
from kuchka.quantities.base.registry import _register
from kuchka.quantities.base.registry import _result_unit

if TYPE_CHECKING:
    from fractions import Fraction

    from kuchka.dimensions import Dimension
    from kuchka.numeric import Numeric
    from kuchka.quantities.current import Current
    from kuchka.quantities.electromagnetics.charge import Charge
    from kuchka.quantities.electromagnetics.current_density import CurrentDensity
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
    from kuchka.quantities.electromagnetics.magnetic_flux import MagneticFlux
    from kuchka.quantities.electromagnetics.magnetic_flux_density import (
        MagneticFluxDensity,
    )
    from kuchka.quantities.electromagnetics.resistance_per_length import (
        ResistancePerLength,
    )
    from kuchka.quantities.electromagnetics.surface_charge_density import (
        SurfaceChargeDensity,
    )
    from kuchka.quantities.electromagnetics.voltage_squared import VoltageSquared
    from kuchka.quantities.electromagnetics.volume_charge_density import (
        VolumeChargeDensity,
    )
    from kuchka.quantities.geometry.area import Area
    from kuchka.quantities.geometry.fuel import FuelEconomy
    from kuchka.quantities.geometry.volume import Volume
    from kuchka.quantities.kinematics.frequency_squared import FrequencySquared
    from kuchka.quantities.kinematics.velocity import Velocity
    from kuchka.quantities.length import Length
    from kuchka.quantities.luminous_intensity import LuminousIntensity
    from kuchka.quantities.mechanics.dynamic_viscosity import DynamicViscosity
    from kuchka.quantities.mechanics.energy import Energy
    from kuchka.quantities.mechanics.impulse import Impulse
    from kuchka.quantities.mechanics.kinematic_viscosity import KinematicViscosity
    from kuchka.quantities.mechanics.momentum import Momentum
    from kuchka.quantities.mechanics.power import Power
    from kuchka.quantities.mechanics.specific_energy import SpecificEnergy
    from kuchka.quantities.mechanics.surface_tension import SurfaceTension
    from kuchka.quantities.mechanics.velocity_squared import VelocitySquared
    from kuchka.quantities.mechanics.volumetric_flow_rate import VolumetricFlowRate
    from kuchka.quantities.photometry.illuminance import Illuminance
    from kuchka.quantities.photometry.luminance import Luminance
    from kuchka.quantities.photometry.luminous_energy import LuminousEnergy
    from kuchka.quantities.photometry.luminous_exposure import LuminousExposure
    from kuchka.quantities.photometry.luminous_flux import LuminousFlux
    from kuchka.quantities.proportion import Proportion
    from kuchka.quantities.radiation.surface_activity import SurfaceActivity
    from kuchka.quantities.temporal import Frequency
    from kuchka.quantities.temporal import Time
    from kuchka.quantities.thermodynamics.heat_flux import HeatFlux
    from kuchka.quantities.thermodynamics.length_temperature import LengthTemperature
    from kuchka.quantities.thermodynamics.temperature_gradient import (
        TemperatureGradient,
    )


class ReciprocalArea(LinearQuantity):
    """One over an area, in reciprocal square metres (1/m²).

    It is what `Length / Volume` and a plain number divided by an `Area` are.
    A distance per volume of fuel is its role `FuelEconomy`, which
    `to_fuel_economy()` gives.
    """

    dimension: ClassVar[Dimension] = RECIPROCAL_AREA
    __slots__ = ()

    # BEGIN GENERATED __mul__
    @overload
    def __mul__(self, other: Area) -> Fraction: ...
    @overload
    def __mul__(self, other: Charge) -> SurfaceChargeDensity: ...
    @overload
    def __mul__(self, other: Current) -> CurrentDensity: ...
    @overload
    def __mul__(self, other: ElectricalResistivity) -> ResistancePerLength: ...
    @overload
    def __mul__(self, other: Energy) -> SurfaceTension: ...
    @overload
    def __mul__(self, other: Frequency) -> SurfaceActivity: ...
    @overload
    def __mul__(self, other: Impulse) -> DynamicViscosity: ...
    @overload
    def __mul__(self, other: KinematicViscosity) -> Frequency: ...
    @overload
    def __mul__(self, other: LengthTemperature) -> TemperatureGradient: ...
    @overload
    def __mul__(self, other: LinearChargeDensity) -> VolumeChargeDensity: ...
    @overload
    def __mul__(self, other: LuminousEnergy) -> LuminousExposure: ...
    @overload
    def __mul__(self, other: LuminousFlux) -> Illuminance: ...
    @overload
    def __mul__(self, other: LuminousIntensity) -> Luminance: ...
    @overload
    def __mul__(self, other: MagneticFlux) -> MagneticFluxDensity: ...
    @overload
    def __mul__(self, other: Momentum) -> DynamicViscosity: ...
    @overload
    def __mul__(self, other: Power) -> HeatFlux: ...
    @overload
    def __mul__(self, other: Proportion) -> ReciprocalArea: ...
    @overload
    def __mul__(self, other: SpecificEnergy) -> FrequencySquared: ...
    @overload
    def __mul__(self, other: VelocitySquared) -> FrequencySquared: ...
    @overload
    def __mul__(self, other: VoltageSquared) -> ElectricFieldStrengthSquared: ...
    @overload
    def __mul__(self, other: Volume) -> Length: ...
    @overload
    def __mul__(self, other: VolumetricFlowRate) -> Velocity: ...
    @overload
    def __mul__(self, other: Numeric) -> ReciprocalArea: ...
    @overload
    def __mul__(self, other: LinearQuantity | Numeric) -> LinearQuantity | Fraction: ...

    # END GENERATED

    @override
    def __mul__(self, other: LinearQuantity | Numeric) -> LinearQuantity | Fraction:
        return super().__mul__(other)

    # BEGIN GENERATED __truediv__
    @overload
    def __truediv__(self, other: ElectricalConductivity) -> ResistancePerLength: ...
    @overload
    def __truediv__(self, other: Proportion) -> ReciprocalArea: ...
    @overload
    def __truediv__(self, other: ReciprocalArea) -> Proportion: ...
    @overload
    def __truediv__(self, other: ResistancePerLength) -> ElectricalConductivity: ...
    @overload
    def __truediv__(self, other: SurfaceActivity) -> Time: ...
    @overload
    def __truediv__(self, other: Time) -> SurfaceActivity: ...
    @overload
    def __truediv__(self, other: Numeric) -> ReciprocalArea: ...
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
    def __rtruediv__(self, other: Numeric) -> Area: ...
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

    def to_fuel_economy(self) -> FuelEconomy:
        """Read this as the distance covered per volume of fuel, shown in km/L."""
        from kuchka.quantities.geometry.fuel import FuelEconomy  # noqa: PLC0415

        return FuelEconomy._make(self._magnitude, _result_unit(FuelEconomy))


_register(RECIPROCAL_AREA, ReciprocalArea)

__all__ = ["ReciprocalArea"]
