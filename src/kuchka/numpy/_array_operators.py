"""The operators of `QuantityArray`, with the type of what each returns.

Written by `tools/generate_overloads.py` from the registry, which is what the
operators return at run time: edit the specification of the container, not this module.
`QuantityArray` derives from `_QuantityArrayOperators`
and implements `_operate`, which each operator calls.
"""
# ruff: noqa: ANN401

from __future__ import annotations

from typing import TYPE_CHECKING
from typing import Any
from typing import Generic
from typing import Literal
from typing import Self
from typing import overload

from kuchka.quantities.base.linear import _LinearT

if TYPE_CHECKING:
    import numpy as np
    from numpy.typing import NDArray

    from kuchka.numeric import Numeric
    from kuchka.numpy import QuantityArray
    from kuchka.quantities.amount import AmountOfSubstance
    from kuchka.quantities.angular import AngularDisplacement
    from kuchka.quantities.chemistry.catalytic_activity import CatalyticActivity
    from kuchka.quantities.chemistry.entities_per_amount import EntitiesPerAmount
    from kuchka.quantities.chemistry.molality import Molality
    from kuchka.quantities.chemistry.molar_charge import MolarCharge
    from kuchka.quantities.chemistry.molar_concentration import MolarConcentration
    from kuchka.quantities.chemistry.molar_energy import MolarEnergy
    from kuchka.quantities.chemistry.molar_flow_rate import MolarFlowRate
    from kuchka.quantities.chemistry.molar_heat_capacity import MolarEntropy
    from kuchka.quantities.chemistry.molar_heat_capacity import MolarHeatCapacity
    from kuchka.quantities.chemistry.molar_mass import MolarMass
    from kuchka.quantities.chemistry.molar_volume import MolarVolume
    from kuchka.quantities.current import Current
    from kuchka.quantities.electromagnetics.ac_power import ApparentPower
    from kuchka.quantities.electromagnetics.ac_power import ReactivePower
    from kuchka.quantities.electromagnetics.capacitance import Capacitance
    from kuchka.quantities.electromagnetics.charge import Charge
    from kuchka.quantities.electromagnetics.conductance import Conductance
    from kuchka.quantities.electromagnetics.current_density import CurrentDensity
    from kuchka.quantities.electromagnetics.current_squared import CurrentSquared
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
    from kuchka.quantities.electromagnetics.inductance import Inductance
    from kuchka.quantities.electromagnetics.linear_charge_density import (
        LinearChargeDensity,
    )
    from kuchka.quantities.electromagnetics.magnetic_field_strength import (
        MagneticFieldStrength,
    )
    from kuchka.quantities.electromagnetics.magnetic_field_strength import Magnetization
    from kuchka.quantities.electromagnetics.magnetic_flux import MagneticFlux
    from kuchka.quantities.electromagnetics.magnetic_flux_density import (
        MagneticFluxDensity,
    )
    from kuchka.quantities.electromagnetics.permeability import Permeability
    from kuchka.quantities.electromagnetics.permittivity import Permittivity
    from kuchka.quantities.electromagnetics.resistance import Impedance
    from kuchka.quantities.electromagnetics.resistance import Reactance
    from kuchka.quantities.electromagnetics.resistance import Resistance
    from kuchka.quantities.electromagnetics.resistance_per_length import (
        ResistancePerLength,
    )
    from kuchka.quantities.electromagnetics.specific_charge import SpecificCharge
    from kuchka.quantities.electromagnetics.specific_current import SpecificCurrent
    from kuchka.quantities.electromagnetics.surface_charge_density import (
        ElectricFluxDensity,
    )
    from kuchka.quantities.electromagnetics.surface_charge_density import (
        SurfaceChargeDensity,
    )
    from kuchka.quantities.electromagnetics.voltage import Voltage
    from kuchka.quantities.electromagnetics.voltage_squared import VoltageSquared
    from kuchka.quantities.electromagnetics.volume_charge_density import (
        VolumeChargeDensity,
    )
    from kuchka.quantities.geometry.area import Area
    from kuchka.quantities.geometry.volume import Volume
    from kuchka.quantities.information.data import Data
    from kuchka.quantities.information.data_rate import DataRate
    from kuchka.quantities.kinematics.acceleration import Acceleration
    from kuchka.quantities.kinematics.angular_acceleration import AngularAcceleration
    from kuchka.quantities.kinematics.angular_jerk import AngularJerk
    from kuchka.quantities.kinematics.angular_velocity import AngularVelocity
    from kuchka.quantities.kinematics.angular_velocity_squared import (
        AngularVelocitySquared,
    )
    from kuchka.quantities.kinematics.jerk import Jerk
    from kuchka.quantities.kinematics.snap import Snap
    from kuchka.quantities.kinematics.time_cubed import TimeCubed
    from kuchka.quantities.kinematics.time_fourth_power import TimeFourthPower
    from kuchka.quantities.kinematics.time_squared import TimeSquared
    from kuchka.quantities.kinematics.velocity import Velocity
    from kuchka.quantities.length import Length
    from kuchka.quantities.luminous_intensity import LuminousIntensity
    from kuchka.quantities.mass import Mass
    from kuchka.quantities.mechanics.angular_momentum import AngularMomentum
    from kuchka.quantities.mechanics.density import Density
    from kuchka.quantities.mechanics.dynamic_viscosity import DynamicViscosity
    from kuchka.quantities.mechanics.energy import Energy
    from kuchka.quantities.mechanics.energy_density import EnergyDensity
    from kuchka.quantities.mechanics.first_moment_of_mass import FirstMomentOfMass
    from kuchka.quantities.mechanics.fluence import Fluence
    from kuchka.quantities.mechanics.force import Force
    from kuchka.quantities.mechanics.impulse import Impulse
    from kuchka.quantities.mechanics.kinematic_viscosity import KinematicViscosity
    from kuchka.quantities.mechanics.mass_flow_rate import MassFlowRate
    from kuchka.quantities.mechanics.moment_of_inertia import MomentOfInertia
    from kuchka.quantities.mechanics.momentum import Momentum
    from kuchka.quantities.mechanics.power import Power
    from kuchka.quantities.mechanics.pressure import Pressure
    from kuchka.quantities.mechanics.pressure import Stress
    from kuchka.quantities.mechanics.specific_energy import SpecificEnergy
    from kuchka.quantities.mechanics.specific_power import SpecificPower
    from kuchka.quantities.mechanics.surface_tension import SurfaceTension
    from kuchka.quantities.mechanics.torque import Torque
    from kuchka.quantities.mechanics.velocity_squared import VelocitySquared
    from kuchka.quantities.mechanics.volumetric_flow_rate import VolumetricFlowRate
    from kuchka.quantities.photometry.illuminance import Illuminance
    from kuchka.quantities.photometry.luminance import Luminance
    from kuchka.quantities.photometry.luminous_efficacy import LuminousEfficacy
    from kuchka.quantities.photometry.luminous_energy import LuminousEnergy
    from kuchka.quantities.photometry.luminous_exposure import LuminousExposure
    from kuchka.quantities.photometry.luminous_flux import LuminousFlux
    from kuchka.quantities.proportion import Proportion
    from kuchka.quantities.radiation.absorbed_dose import AbsorbedDose
    from kuchka.quantities.radiation.absorbed_dose_rate import AbsorbedDoseRate
    from kuchka.quantities.radiation.activity import Activity
    from kuchka.quantities.radiation.activity_concentration import ActivityConcentration
    from kuchka.quantities.radiation.equivalent_dose import EquivalentDose
    from kuchka.quantities.radiation.equivalent_dose_rate import EquivalentDoseRate
    from kuchka.quantities.radiation.exposure import Exposure
    from kuchka.quantities.radiation.exposure_rate import ExposureRate
    from kuchka.quantities.radiation.specific_activity import SpecificActivity
    from kuchka.quantities.radiation.surface_activity import SurfaceActivity
    from kuchka.quantities.solid_angle import SolidAngle
    from kuchka.quantities.temporal import BaudRate
    from kuchka.quantities.temporal import Frequency
    from kuchka.quantities.temporal import SampleRate
    from kuchka.quantities.temporal import SamplingPeriod
    from kuchka.quantities.temporal import Time
    from kuchka.quantities.thermal import TemperatureDelta
    from kuchka.quantities.thermodynamics.heat_capacity import Entropy
    from kuchka.quantities.thermodynamics.heat_capacity import HeatCapacity
    from kuchka.quantities.thermodynamics.heat_flux import HeatFlux
    from kuchka.quantities.thermodynamics.heating_rate import HeatingRate
    from kuchka.quantities.thermodynamics.length_temperature import LengthTemperature
    from kuchka.quantities.thermodynamics.reciprocal_temperature import (
        ReciprocalTemperature,
    )
    from kuchka.quantities.thermodynamics.specific_heat_capacity import SpecificEntropy
    from kuchka.quantities.thermodynamics.specific_heat_capacity import (
        SpecificHeatCapacity,
    )
    from kuchka.quantities.thermodynamics.temperature_gradient import (
        TemperatureGradient,
    )
    from kuchka.quantities.thermodynamics.thermal_conductivity import (
        ThermalConductivity,
    )


class _QuantityArrayOperators(Generic[_LinearT]):
    """The operators of `QuantityArray`, implemented by its `_operate`."""

    __slots__ = ()

    def _operate(self, method: str, other: object) -> Any:
        """Return what the operator `method` gives with `other`."""
        raise NotImplementedError

    @overload  # type: ignore[performance-limit, unused-ignore]
    def __mul__(
        self: _QuantityArrayOperators[AbsorbedDose], other: QuantityArray[Proportion]
    ) -> QuantityArray[AbsorbedDose]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[AbsorbedDoseRate],
        other: QuantityArray[Proportion],
    ) -> QuantityArray[AbsorbedDoseRate]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[AbsorbedDoseRate], other: QuantityArray[Time]
    ) -> QuantityArray[AbsorbedDose]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Acceleration],
        other: QuantityArray[DynamicViscosity],
    ) -> QuantityArray[HeatFlux]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Acceleration],
        other: QuantityArray[FirstMomentOfMass],
    ) -> QuantityArray[Energy]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Acceleration], other: QuantityArray[Frequency]
    ) -> QuantityArray[Jerk]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Acceleration], other: QuantityArray[Impulse]
    ) -> QuantityArray[Power]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Acceleration], other: QuantityArray[Length]
    ) -> QuantityArray[SpecificEnergy]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Acceleration], other: QuantityArray[Mass]
    ) -> QuantityArray[Force]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Acceleration], other: QuantityArray[Momentum]
    ) -> QuantityArray[Power]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Acceleration], other: QuantityArray[Proportion]
    ) -> QuantityArray[Acceleration]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Acceleration], other: QuantityArray[Time]
    ) -> QuantityArray[Velocity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Acceleration], other: QuantityArray[TimeSquared]
    ) -> QuantityArray[Length]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Acceleration], other: QuantityArray[Velocity]
    ) -> QuantityArray[SpecificPower]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Activity], other: QuantityArray[Proportion]
    ) -> QuantityArray[Activity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[ActivityConcentration],
        other: QuantityArray[Length],
    ) -> QuantityArray[SurfaceActivity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[ActivityConcentration],
        other: QuantityArray[Proportion],
    ) -> QuantityArray[ActivityConcentration]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[ActivityConcentration],
        other: QuantityArray[Volume],
    ) -> QuantityArray[Activity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[AmountOfSubstance],
        other: QuantityArray[EntitiesPerAmount],
    ) -> NDArray[np.float64]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[AmountOfSubstance],
        other: QuantityArray[Frequency],
    ) -> QuantityArray[MolarFlowRate]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[AmountOfSubstance],
        other: QuantityArray[MolarCharge],
    ) -> QuantityArray[Charge]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[AmountOfSubstance],
        other: QuantityArray[MolarEnergy],
    ) -> QuantityArray[Energy]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[AmountOfSubstance],
        other: QuantityArray[MolarEntropy],
    ) -> QuantityArray[Entropy]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[AmountOfSubstance],
        other: QuantityArray[MolarHeatCapacity],
    ) -> QuantityArray[HeatCapacity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[AmountOfSubstance],
        other: QuantityArray[MolarMass],
    ) -> QuantityArray[Mass]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[AmountOfSubstance],
        other: QuantityArray[MolarVolume],
    ) -> QuantityArray[Volume]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[AmountOfSubstance],
        other: QuantityArray[Proportion],
    ) -> QuantityArray[AmountOfSubstance]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[AngularAcceleration],
        other: QuantityArray[AngularDisplacement],
    ) -> QuantityArray[AngularVelocitySquared]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[AngularAcceleration],
        other: QuantityArray[AngularMomentum],
    ) -> QuantityArray[Power]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[AngularAcceleration],
        other: QuantityArray[Frequency],
    ) -> QuantityArray[AngularJerk]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[AngularAcceleration], other: QuantityArray[Length]
    ) -> QuantityArray[Acceleration]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[AngularAcceleration],
        other: QuantityArray[MomentOfInertia],
    ) -> QuantityArray[Torque]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[AngularAcceleration],
        other: QuantityArray[Proportion],
    ) -> QuantityArray[AngularAcceleration]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[AngularAcceleration], other: QuantityArray[Time]
    ) -> QuantityArray[AngularVelocity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[AngularAcceleration],
        other: QuantityArray[TimeSquared],
    ) -> QuantityArray[AngularDisplacement]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[AngularDisplacement],
        other: QuantityArray[AngularAcceleration],
    ) -> QuantityArray[AngularVelocitySquared]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[AngularDisplacement],
        other: QuantityArray[Frequency],
    ) -> QuantityArray[AngularVelocity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[AngularDisplacement], other: QuantityArray[Length]
    ) -> QuantityArray[Length]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[AngularDisplacement],
        other: QuantityArray[Proportion],
    ) -> QuantityArray[AngularDisplacement]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[AngularDisplacement], other: QuantityArray[Torque]
    ) -> QuantityArray[Energy]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[AngularJerk], other: QuantityArray[Length]
    ) -> QuantityArray[Jerk]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[AngularJerk], other: QuantityArray[Proportion]
    ) -> QuantityArray[AngularJerk]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[AngularJerk], other: QuantityArray[Time]
    ) -> QuantityArray[AngularAcceleration]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[AngularJerk], other: QuantityArray[TimeCubed]
    ) -> QuantityArray[AngularDisplacement]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[AngularJerk], other: QuantityArray[TimeSquared]
    ) -> QuantityArray[AngularVelocity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[AngularMomentum],
        other: QuantityArray[AngularAcceleration],
    ) -> QuantityArray[Power]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[AngularMomentum],
        other: QuantityArray[AngularVelocity],
    ) -> QuantityArray[Energy]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[AngularMomentum], other: QuantityArray[Frequency]
    ) -> QuantityArray[Torque]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[AngularMomentum], other: QuantityArray[Proportion]
    ) -> QuantityArray[AngularMomentum]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[AngularVelocity],
        other: QuantityArray[AngularMomentum],
    ) -> QuantityArray[Energy]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[AngularVelocity],
        other: QuantityArray[AngularVelocity],
    ) -> QuantityArray[AngularVelocitySquared]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[AngularVelocity],
        other: QuantityArray[FirstMomentOfMass],
    ) -> QuantityArray[Momentum]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[AngularVelocity], other: QuantityArray[Frequency]
    ) -> QuantityArray[AngularAcceleration]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[AngularVelocity], other: QuantityArray[Length]
    ) -> QuantityArray[Velocity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[AngularVelocity],
        other: QuantityArray[MomentOfInertia],
    ) -> QuantityArray[AngularMomentum]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[AngularVelocity], other: QuantityArray[Momentum]
    ) -> QuantityArray[Force]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[AngularVelocity], other: QuantityArray[Proportion]
    ) -> QuantityArray[AngularVelocity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[AngularVelocity], other: QuantityArray[Time]
    ) -> QuantityArray[AngularDisplacement]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[AngularVelocity], other: QuantityArray[Torque]
    ) -> QuantityArray[Power]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[AngularVelocity], other: QuantityArray[Velocity]
    ) -> QuantityArray[Acceleration]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[AngularVelocitySquared],
        other: QuantityArray[Length],
    ) -> QuantityArray[Acceleration]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[AngularVelocitySquared],
        other: QuantityArray[MomentOfInertia],
    ) -> QuantityArray[Energy]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[AngularVelocitySquared],
        other: QuantityArray[Proportion],
    ) -> QuantityArray[AngularVelocitySquared]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[ApparentPower], other: QuantityArray[Proportion]
    ) -> QuantityArray[ApparentPower]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Area], other: QuantityArray[CurrentDensity]
    ) -> QuantityArray[Current]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Area],
        other: QuantityArray[ElectricFieldStrengthSquared],
    ) -> QuantityArray[VoltageSquared]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Area], other: QuantityArray[ElectricFluxDensity]
    ) -> QuantityArray[Charge]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Area], other: QuantityArray[EnergyDensity]
    ) -> QuantityArray[Force]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Area], other: QuantityArray[Fluence]
    ) -> QuantityArray[Energy]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Area], other: QuantityArray[Frequency]
    ) -> QuantityArray[KinematicViscosity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Area], other: QuantityArray[HeatFlux]
    ) -> QuantityArray[Power]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Area], other: QuantityArray[Illuminance]
    ) -> QuantityArray[LuminousFlux]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Area], other: QuantityArray[Length]
    ) -> QuantityArray[Volume]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Area], other: QuantityArray[Luminance]
    ) -> QuantityArray[LuminousIntensity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Area], other: QuantityArray[LuminousExposure]
    ) -> QuantityArray[LuminousEnergy]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Area], other: QuantityArray[MagneticFluxDensity]
    ) -> QuantityArray[MagneticFlux]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Area], other: QuantityArray[Mass]
    ) -> QuantityArray[MomentOfInertia]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Area], other: QuantityArray[Pressure]
    ) -> QuantityArray[Force]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Area], other: QuantityArray[Proportion]
    ) -> QuantityArray[Area]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Area], other: QuantityArray[ResistancePerLength]
    ) -> QuantityArray[ElectricalResistivity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Area], other: QuantityArray[SurfaceActivity]
    ) -> QuantityArray[Activity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Area], other: QuantityArray[SurfaceChargeDensity]
    ) -> QuantityArray[Charge]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Area], other: QuantityArray[SurfaceTension]
    ) -> QuantityArray[Energy]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Area], other: QuantityArray[TemperatureGradient]
    ) -> QuantityArray[LengthTemperature]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Area], other: QuantityArray[Velocity]
    ) -> QuantityArray[VolumetricFlowRate]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Area], other: QuantityArray[VolumeChargeDensity]
    ) -> QuantityArray[LinearChargeDensity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[BaudRate], other: QuantityArray[Proportion]
    ) -> QuantityArray[BaudRate]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[BaudRate], other: QuantityArray[Time]
    ) -> NDArray[np.float64]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Capacitance],
        other: QuantityArray[ElectricFieldStrength],
    ) -> QuantityArray[LinearChargeDensity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Capacitance],
        other: QuantityArray[ElectricFieldStrengthSquared],
    ) -> QuantityArray[SurfaceTension]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Capacitance], other: QuantityArray[Frequency]
    ) -> QuantityArray[Conductance]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Capacitance], other: QuantityArray[Inductance]
    ) -> QuantityArray[TimeSquared]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Capacitance], other: QuantityArray[Proportion]
    ) -> QuantityArray[Capacitance]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Capacitance], other: QuantityArray[Resistance]
    ) -> QuantityArray[Time]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Capacitance], other: QuantityArray[Voltage]
    ) -> QuantityArray[Charge]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Capacitance], other: QuantityArray[VoltageSquared]
    ) -> QuantityArray[Energy]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[CatalyticActivity],
        other: QuantityArray[Proportion],
    ) -> QuantityArray[CatalyticActivity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Charge],
        other: QuantityArray[ElectricFieldStrength],
    ) -> QuantityArray[Force]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Charge], other: QuantityArray[EntitiesPerAmount]
    ) -> QuantityArray[MolarCharge]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Charge], other: QuantityArray[Frequency]
    ) -> QuantityArray[Current]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Charge], other: QuantityArray[MagneticFluxDensity]
    ) -> QuantityArray[MassFlowRate]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Charge], other: QuantityArray[Proportion]
    ) -> QuantityArray[Charge]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Charge], other: QuantityArray[Resistance]
    ) -> QuantityArray[MagneticFlux]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Charge], other: QuantityArray[SpecificActivity]
    ) -> QuantityArray[SpecificCurrent]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Charge], other: QuantityArray[SurfaceActivity]
    ) -> QuantityArray[CurrentDensity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Charge], other: QuantityArray[Voltage]
    ) -> QuantityArray[Energy]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Conductance],
        other: QuantityArray[ElectricFieldStrength],
    ) -> QuantityArray[MagneticFieldStrength]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Conductance],
        other: QuantityArray[ElectricFieldStrengthSquared],
    ) -> QuantityArray[HeatFlux]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Conductance],
        other: QuantityArray[ElectricalResistivity],
    ) -> QuantityArray[Length]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Conductance], other: QuantityArray[Inductance]
    ) -> QuantityArray[Time]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Conductance], other: QuantityArray[MagneticFlux]
    ) -> QuantityArray[Charge]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Conductance],
        other: QuantityArray[MagneticFluxDensity],
    ) -> QuantityArray[SurfaceChargeDensity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Conductance], other: QuantityArray[Power]
    ) -> QuantityArray[CurrentSquared]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Conductance], other: QuantityArray[Proportion]
    ) -> QuantityArray[Conductance]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Conductance], other: QuantityArray[Resistance]
    ) -> NDArray[np.float64]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Conductance], other: QuantityArray[Time]
    ) -> QuantityArray[Capacitance]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Conductance], other: QuantityArray[Voltage]
    ) -> QuantityArray[Current]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Conductance], other: QuantityArray[VoltageSquared]
    ) -> QuantityArray[Power]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Current], other: QuantityArray[Current]
    ) -> QuantityArray[CurrentSquared]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Current], other: QuantityArray[Inductance]
    ) -> QuantityArray[MagneticFlux]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Current], other: QuantityArray[MagneticFlux]
    ) -> QuantityArray[Energy]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Current],
        other: QuantityArray[MagneticFluxDensity],
    ) -> QuantityArray[SurfaceTension]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Current], other: QuantityArray[Proportion]
    ) -> QuantityArray[Current]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Current], other: QuantityArray[Resistance]
    ) -> QuantityArray[Voltage]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Current],
        other: QuantityArray[ResistancePerLength],
    ) -> QuantityArray[ElectricFieldStrength]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Current], other: QuantityArray[Time]
    ) -> QuantityArray[Charge]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Current], other: QuantityArray[Voltage]
    ) -> QuantityArray[Power]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[CurrentDensity], other: QuantityArray[Area]
    ) -> QuantityArray[Current]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[CurrentDensity],
        other: QuantityArray[ElectricalResistivity],
    ) -> QuantityArray[ElectricFieldStrength]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[CurrentDensity], other: QuantityArray[Inductance]
    ) -> QuantityArray[MagneticFluxDensity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[CurrentDensity], other: QuantityArray[Length]
    ) -> QuantityArray[MagneticFieldStrength]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[CurrentDensity],
        other: QuantityArray[MagneticFlux],
    ) -> QuantityArray[SurfaceTension]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[CurrentDensity], other: QuantityArray[Proportion]
    ) -> QuantityArray[CurrentDensity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[CurrentDensity], other: QuantityArray[Time]
    ) -> QuantityArray[SurfaceChargeDensity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[CurrentDensity], other: QuantityArray[Voltage]
    ) -> QuantityArray[HeatFlux]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[CurrentSquared], other: QuantityArray[Inductance]
    ) -> QuantityArray[Energy]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[CurrentSquared],
        other: QuantityArray[Permeability],
    ) -> QuantityArray[Force]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[CurrentSquared], other: QuantityArray[Proportion]
    ) -> QuantityArray[CurrentSquared]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[CurrentSquared], other: QuantityArray[Resistance]
    ) -> QuantityArray[Power]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Data], other: QuantityArray[Frequency]
    ) -> QuantityArray[DataRate]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Data], other: QuantityArray[Proportion]
    ) -> QuantityArray[Data]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[DataRate], other: QuantityArray[Proportion]
    ) -> QuantityArray[DataRate]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[DataRate], other: QuantityArray[Time]
    ) -> QuantityArray[Data]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Density], other: QuantityArray[KinematicViscosity]
    ) -> QuantityArray[DynamicViscosity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Density], other: QuantityArray[Molality]
    ) -> QuantityArray[MolarConcentration]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Density], other: QuantityArray[MolarVolume]
    ) -> QuantityArray[MolarMass]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Density], other: QuantityArray[Proportion]
    ) -> QuantityArray[Density]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Density], other: QuantityArray[SpecificActivity]
    ) -> QuantityArray[ActivityConcentration]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Density], other: QuantityArray[SpecificCharge]
    ) -> QuantityArray[VolumeChargeDensity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Density], other: QuantityArray[SpecificEnergy]
    ) -> QuantityArray[EnergyDensity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Density], other: QuantityArray[VelocitySquared]
    ) -> QuantityArray[Pressure]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Density], other: QuantityArray[Volume]
    ) -> QuantityArray[Mass]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Density], other: QuantityArray[VolumetricFlowRate]
    ) -> QuantityArray[MassFlowRate]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[DynamicViscosity],
        other: QuantityArray[Acceleration],
    ) -> QuantityArray[HeatFlux]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[DynamicViscosity], other: QuantityArray[Frequency]
    ) -> QuantityArray[Stress]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[DynamicViscosity],
        other: QuantityArray[KinematicViscosity],
    ) -> QuantityArray[Force]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[DynamicViscosity], other: QuantityArray[Length]
    ) -> QuantityArray[MassFlowRate]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[DynamicViscosity],
        other: QuantityArray[Proportion],
    ) -> QuantityArray[DynamicViscosity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[DynamicViscosity],
        other: QuantityArray[SpecificCharge],
    ) -> QuantityArray[MagneticFieldStrength]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[DynamicViscosity],
        other: QuantityArray[SpecificHeatCapacity],
    ) -> QuantityArray[ThermalConductivity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[DynamicViscosity], other: QuantityArray[Velocity]
    ) -> QuantityArray[SurfaceTension]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[DynamicViscosity],
        other: QuantityArray[VolumetricFlowRate],
    ) -> QuantityArray[Energy]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[ElectricFieldStrength],
        other: QuantityArray[Capacitance],
    ) -> QuantityArray[LinearChargeDensity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[ElectricFieldStrength],
        other: QuantityArray[Charge],
    ) -> QuantityArray[Force]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[ElectricFieldStrength],
        other: QuantityArray[Conductance],
    ) -> QuantityArray[MagneticFieldStrength]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[ElectricFieldStrength],
        other: QuantityArray[ElectricFieldStrength],
    ) -> QuantityArray[ElectricFieldStrengthSquared]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[ElectricFieldStrength],
        other: QuantityArray[ElectricFluxDensity],
    ) -> QuantityArray[EnergyDensity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[ElectricFieldStrength],
        other: QuantityArray[ElectricalConductivity],
    ) -> QuantityArray[CurrentDensity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[ElectricFieldStrength],
        other: QuantityArray[Length],
    ) -> QuantityArray[Voltage]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[ElectricFieldStrength],
        other: QuantityArray[LinearChargeDensity],
    ) -> QuantityArray[SurfaceTension]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[ElectricFieldStrength],
        other: QuantityArray[MagneticFieldStrength],
    ) -> QuantityArray[HeatFlux]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[ElectricFieldStrength],
        other: QuantityArray[Permittivity],
    ) -> QuantityArray[ElectricFluxDensity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[ElectricFieldStrength],
        other: QuantityArray[Proportion],
    ) -> QuantityArray[ElectricFieldStrength]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[ElectricFieldStrength],
        other: QuantityArray[SpecificCharge],
    ) -> QuantityArray[Acceleration]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[ElectricFieldStrength],
        other: QuantityArray[SpecificCurrent],
    ) -> QuantityArray[Jerk]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[ElectricFieldStrengthSquared],
        other: QuantityArray[Area],
    ) -> QuantityArray[VoltageSquared]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[ElectricFieldStrengthSquared],
        other: QuantityArray[Capacitance],
    ) -> QuantityArray[SurfaceTension]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[ElectricFieldStrengthSquared],
        other: QuantityArray[Conductance],
    ) -> QuantityArray[HeatFlux]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[ElectricFieldStrengthSquared],
        other: QuantityArray[Permittivity],
    ) -> QuantityArray[EnergyDensity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[ElectricFieldStrengthSquared],
        other: QuantityArray[Proportion],
    ) -> QuantityArray[ElectricFieldStrengthSquared]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[ElectricFluxDensity], other: QuantityArray[Area]
    ) -> QuantityArray[Charge]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[ElectricFluxDensity],
        other: QuantityArray[ElectricFieldStrength],
    ) -> QuantityArray[EnergyDensity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[ElectricFluxDensity],
        other: QuantityArray[Proportion],
    ) -> QuantityArray[ElectricFluxDensity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[ElectricalConductivity],
        other: QuantityArray[ElectricFieldStrength],
    ) -> QuantityArray[CurrentDensity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[ElectricalConductivity],
        other: QuantityArray[ElectricalResistivity],
    ) -> NDArray[np.float64]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[ElectricalConductivity],
        other: QuantityArray[Length],
    ) -> QuantityArray[Conductance]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[ElectricalConductivity],
        other: QuantityArray[MagneticFlux],
    ) -> QuantityArray[LinearChargeDensity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[ElectricalConductivity],
        other: QuantityArray[MagneticFluxDensity],
    ) -> QuantityArray[VolumeChargeDensity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[ElectricalConductivity],
        other: QuantityArray[Proportion],
    ) -> QuantityArray[ElectricalConductivity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[ElectricalConductivity],
        other: QuantityArray[Time],
    ) -> QuantityArray[Permittivity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[ElectricalConductivity],
        other: QuantityArray[Voltage],
    ) -> QuantityArray[MagneticFieldStrength]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[ElectricalResistivity],
        other: QuantityArray[Conductance],
    ) -> QuantityArray[Length]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[ElectricalResistivity],
        other: QuantityArray[CurrentDensity],
    ) -> QuantityArray[ElectricFieldStrength]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[ElectricalResistivity],
        other: QuantityArray[ElectricalConductivity],
    ) -> NDArray[np.float64]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[ElectricalResistivity],
        other: QuantityArray[LinearChargeDensity],
    ) -> QuantityArray[MagneticFlux]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[ElectricalResistivity],
        other: QuantityArray[MagneticFieldStrength],
    ) -> QuantityArray[Voltage]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[ElectricalResistivity],
        other: QuantityArray[Permittivity],
    ) -> QuantityArray[Time]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[ElectricalResistivity],
        other: QuantityArray[Proportion],
    ) -> QuantityArray[ElectricalResistivity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[ElectricalResistivity],
        other: QuantityArray[VolumeChargeDensity],
    ) -> QuantityArray[MagneticFluxDensity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Energy], other: QuantityArray[EntitiesPerAmount]
    ) -> QuantityArray[MolarEnergy]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Energy], other: QuantityArray[Frequency]
    ) -> QuantityArray[Power]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Energy], other: QuantityArray[LuminousEfficacy]
    ) -> QuantityArray[LuminousEnergy]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Energy], other: QuantityArray[Proportion]
    ) -> QuantityArray[Energy]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Energy],
        other: QuantityArray[ReciprocalTemperature],
    ) -> QuantityArray[HeatCapacity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Energy], other: QuantityArray[SpecificActivity]
    ) -> QuantityArray[SpecificPower]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Energy], other: QuantityArray[SurfaceActivity]
    ) -> QuantityArray[HeatFlux]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[EnergyDensity], other: QuantityArray[Area]
    ) -> QuantityArray[Force]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[EnergyDensity], other: QuantityArray[Length]
    ) -> QuantityArray[SurfaceTension]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[EnergyDensity], other: QuantityArray[MolarVolume]
    ) -> QuantityArray[MolarEnergy]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[EnergyDensity], other: QuantityArray[Proportion]
    ) -> QuantityArray[EnergyDensity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[EnergyDensity], other: QuantityArray[Time]
    ) -> QuantityArray[DynamicViscosity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[EnergyDensity], other: QuantityArray[Velocity]
    ) -> QuantityArray[HeatFlux]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[EnergyDensity], other: QuantityArray[Volume]
    ) -> QuantityArray[Energy]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[EnergyDensity],
        other: QuantityArray[VolumetricFlowRate],
    ) -> QuantityArray[Power]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[EntitiesPerAmount],
        other: QuantityArray[AmountOfSubstance],
    ) -> NDArray[np.float64]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[EntitiesPerAmount], other: QuantityArray[Charge]
    ) -> QuantityArray[MolarCharge]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[EntitiesPerAmount], other: QuantityArray[Energy]
    ) -> QuantityArray[MolarEnergy]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[EntitiesPerAmount], other: QuantityArray[Entropy]
    ) -> QuantityArray[MolarEntropy]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[EntitiesPerAmount],
        other: QuantityArray[HeatCapacity],
    ) -> QuantityArray[MolarHeatCapacity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[EntitiesPerAmount], other: QuantityArray[Mass]
    ) -> QuantityArray[MolarMass]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[EntitiesPerAmount],
        other: QuantityArray[MolarFlowRate],
    ) -> QuantityArray[Frequency]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[EntitiesPerAmount],
        other: QuantityArray[Proportion],
    ) -> QuantityArray[EntitiesPerAmount]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[EntitiesPerAmount], other: QuantityArray[Volume]
    ) -> QuantityArray[MolarVolume]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Entropy], other: QuantityArray[EntitiesPerAmount]
    ) -> QuantityArray[MolarEntropy]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Entropy], other: QuantityArray[Proportion]
    ) -> QuantityArray[Entropy]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[EquivalentDose], other: QuantityArray[Proportion]
    ) -> QuantityArray[EquivalentDose]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[EquivalentDoseRate],
        other: QuantityArray[Proportion],
    ) -> QuantityArray[EquivalentDoseRate]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[EquivalentDoseRate], other: QuantityArray[Time]
    ) -> QuantityArray[EquivalentDose]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Exposure], other: QuantityArray[Proportion]
    ) -> QuantityArray[Exposure]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[ExposureRate], other: QuantityArray[Proportion]
    ) -> QuantityArray[ExposureRate]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[ExposureRate], other: QuantityArray[Time]
    ) -> QuantityArray[Exposure]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[FirstMomentOfMass],
        other: QuantityArray[Acceleration],
    ) -> QuantityArray[Energy]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[FirstMomentOfMass],
        other: QuantityArray[AngularVelocity],
    ) -> QuantityArray[Momentum]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[FirstMomentOfMass], other: QuantityArray[Jerk]
    ) -> QuantityArray[Power]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[FirstMomentOfMass], other: QuantityArray[Length]
    ) -> QuantityArray[MomentOfInertia]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[FirstMomentOfMass],
        other: QuantityArray[Proportion],
    ) -> QuantityArray[FirstMomentOfMass]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[FirstMomentOfMass],
        other: QuantityArray[SpecificActivity],
    ) -> QuantityArray[Velocity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[FirstMomentOfMass],
        other: QuantityArray[SurfaceActivity],
    ) -> QuantityArray[DynamicViscosity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Fluence], other: QuantityArray[Area]
    ) -> QuantityArray[Energy]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Fluence], other: QuantityArray[Proportion]
    ) -> QuantityArray[Fluence]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Force], other: QuantityArray[Length]
    ) -> QuantityArray[Energy]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Force], other: QuantityArray[Proportion]
    ) -> QuantityArray[Force]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Force], other: QuantityArray[SpecificActivity]
    ) -> QuantityArray[Jerk]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Force], other: QuantityArray[Time]
    ) -> QuantityArray[Impulse]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Force], other: QuantityArray[TimeSquared]
    ) -> QuantityArray[FirstMomentOfMass]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Force], other: QuantityArray[Velocity]
    ) -> QuantityArray[Power]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Frequency], other: QuantityArray[Acceleration]
    ) -> QuantityArray[Jerk]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Frequency],
        other: QuantityArray[AmountOfSubstance],
    ) -> QuantityArray[MolarFlowRate]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Frequency],
        other: QuantityArray[AngularAcceleration],
    ) -> QuantityArray[AngularJerk]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Frequency],
        other: QuantityArray[AngularDisplacement],
    ) -> QuantityArray[AngularVelocity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Frequency], other: QuantityArray[AngularMomentum]
    ) -> QuantityArray[Torque]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Frequency], other: QuantityArray[AngularVelocity]
    ) -> QuantityArray[AngularAcceleration]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Frequency], other: QuantityArray[Area]
    ) -> QuantityArray[KinematicViscosity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Frequency], other: QuantityArray[Capacitance]
    ) -> QuantityArray[Conductance]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Frequency], other: QuantityArray[Charge]
    ) -> QuantityArray[Current]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Frequency], other: QuantityArray[Data]
    ) -> QuantityArray[DataRate]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Frequency], other: QuantityArray[DynamicViscosity]
    ) -> QuantityArray[Stress]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Frequency], other: QuantityArray[Energy]
    ) -> QuantityArray[Power]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Frequency], other: QuantityArray[Impulse]
    ) -> QuantityArray[Force]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Frequency], other: QuantityArray[Inductance]
    ) -> QuantityArray[Resistance]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Frequency], other: QuantityArray[Jerk]
    ) -> QuantityArray[Snap]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Frequency], other: QuantityArray[Length]
    ) -> QuantityArray[Velocity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Frequency],
        other: QuantityArray[LinearChargeDensity],
    ) -> QuantityArray[MagneticFieldStrength]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Frequency], other: QuantityArray[LuminousEnergy]
    ) -> QuantityArray[LuminousFlux]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Frequency], other: QuantityArray[LuminousExposure]
    ) -> QuantityArray[Illuminance]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Frequency], other: QuantityArray[MagneticFlux]
    ) -> QuantityArray[Voltage]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Frequency], other: QuantityArray[Mass]
    ) -> QuantityArray[MassFlowRate]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Frequency], other: QuantityArray[MassFlowRate]
    ) -> QuantityArray[SurfaceTension]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Frequency], other: QuantityArray[Momentum]
    ) -> QuantityArray[Force]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Frequency], other: QuantityArray[Permeability]
    ) -> QuantityArray[ResistancePerLength]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Frequency], other: QuantityArray[Permittivity]
    ) -> QuantityArray[ElectricalConductivity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Frequency], other: QuantityArray[Proportion]
    ) -> QuantityArray[Frequency]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Frequency], other: QuantityArray[SpecificCharge]
    ) -> QuantityArray[SpecificCurrent]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Frequency], other: QuantityArray[SpecificEnergy]
    ) -> QuantityArray[SpecificPower]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Frequency],
        other: QuantityArray[SurfaceChargeDensity],
    ) -> QuantityArray[CurrentDensity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Frequency], other: QuantityArray[SurfaceTension]
    ) -> QuantityArray[HeatFlux]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Frequency], other: QuantityArray[TemperatureDelta]
    ) -> QuantityArray[HeatingRate]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Frequency], other: QuantityArray[Time]
    ) -> NDArray[np.float64]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Frequency], other: QuantityArray[TimeCubed]
    ) -> QuantityArray[TimeSquared]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Frequency], other: QuantityArray[TimeFourthPower]
    ) -> QuantityArray[TimeCubed]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Frequency], other: QuantityArray[TimeSquared]
    ) -> QuantityArray[Time]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Frequency], other: QuantityArray[Velocity]
    ) -> QuantityArray[Acceleration]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Frequency], other: QuantityArray[VelocitySquared]
    ) -> QuantityArray[SpecificPower]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Frequency], other: QuantityArray[Volume]
    ) -> QuantityArray[VolumetricFlowRate]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[HeatCapacity],
        other: QuantityArray[EntitiesPerAmount],
    ) -> QuantityArray[MolarHeatCapacity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[HeatCapacity], other: QuantityArray[HeatingRate]
    ) -> QuantityArray[Power]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[HeatCapacity], other: QuantityArray[Proportion]
    ) -> QuantityArray[HeatCapacity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[HeatCapacity],
        other: QuantityArray[TemperatureDelta],
    ) -> QuantityArray[Energy]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[HeatCapacity],
        other: QuantityArray[TemperatureGradient],
    ) -> QuantityArray[Force]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[HeatFlux], other: QuantityArray[Area]
    ) -> QuantityArray[Power]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[HeatFlux], other: QuantityArray[LuminousEfficacy]
    ) -> QuantityArray[Illuminance]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[HeatFlux], other: QuantityArray[Proportion]
    ) -> QuantityArray[HeatFlux]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[HeatFlux], other: QuantityArray[Resistance]
    ) -> QuantityArray[ElectricFieldStrengthSquared]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[HeatFlux], other: QuantityArray[Time]
    ) -> QuantityArray[Fluence]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[HeatFlux], other: QuantityArray[TimeCubed]
    ) -> QuantityArray[Mass]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[HeatFlux], other: QuantityArray[TimeSquared]
    ) -> QuantityArray[MassFlowRate]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[HeatingRate], other: QuantityArray[HeatCapacity]
    ) -> QuantityArray[Power]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[HeatingRate], other: QuantityArray[Proportion]
    ) -> QuantityArray[HeatingRate]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[HeatingRate],
        other: QuantityArray[ReciprocalTemperature],
    ) -> QuantityArray[Frequency]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[HeatingRate],
        other: QuantityArray[SpecificHeatCapacity],
    ) -> QuantityArray[SpecificPower]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[HeatingRate], other: QuantityArray[Time]
    ) -> QuantityArray[TemperatureDelta]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Illuminance], other: QuantityArray[Area]
    ) -> QuantityArray[LuminousFlux]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Illuminance], other: QuantityArray[Proportion]
    ) -> QuantityArray[Illuminance]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Illuminance], other: QuantityArray[Time]
    ) -> QuantityArray[LuminousExposure]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Impedance], other: QuantityArray[Proportion]
    ) -> QuantityArray[Impedance]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Impulse], other: QuantityArray[Acceleration]
    ) -> QuantityArray[Power]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Impulse], other: QuantityArray[Frequency]
    ) -> QuantityArray[Force]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Impulse], other: QuantityArray[Proportion]
    ) -> QuantityArray[Impulse]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Impulse], other: QuantityArray[SpecificActivity]
    ) -> QuantityArray[Acceleration]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Impulse], other: QuantityArray[Time]
    ) -> QuantityArray[FirstMomentOfMass]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Impulse], other: QuantityArray[Velocity]
    ) -> QuantityArray[Energy]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Inductance], other: QuantityArray[Capacitance]
    ) -> QuantityArray[TimeSquared]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Inductance], other: QuantityArray[Conductance]
    ) -> QuantityArray[Time]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Inductance], other: QuantityArray[Current]
    ) -> QuantityArray[MagneticFlux]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Inductance], other: QuantityArray[CurrentDensity]
    ) -> QuantityArray[MagneticFluxDensity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Inductance], other: QuantityArray[CurrentSquared]
    ) -> QuantityArray[Energy]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Inductance], other: QuantityArray[Frequency]
    ) -> QuantityArray[Resistance]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Inductance], other: QuantityArray[Proportion]
    ) -> QuantityArray[Inductance]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Inductance], other: QuantityArray[Velocity]
    ) -> QuantityArray[ElectricalResistivity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Jerk], other: QuantityArray[FirstMomentOfMass]
    ) -> QuantityArray[Power]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Jerk], other: QuantityArray[Frequency]
    ) -> QuantityArray[Snap]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Jerk], other: QuantityArray[Length]
    ) -> QuantityArray[SpecificPower]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Jerk], other: QuantityArray[Proportion]
    ) -> QuantityArray[Jerk]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Jerk], other: QuantityArray[Time]
    ) -> QuantityArray[Acceleration]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Jerk], other: QuantityArray[TimeCubed]
    ) -> QuantityArray[Length]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Jerk], other: QuantityArray[TimeSquared]
    ) -> QuantityArray[Velocity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[KinematicViscosity], other: QuantityArray[Density]
    ) -> QuantityArray[DynamicViscosity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[KinematicViscosity],
        other: QuantityArray[DynamicViscosity],
    ) -> QuantityArray[Force]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[KinematicViscosity], other: QuantityArray[Length]
    ) -> QuantityArray[VolumetricFlowRate]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[KinematicViscosity],
        other: QuantityArray[LuminousExposure],
    ) -> QuantityArray[LuminousFlux]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[KinematicViscosity],
        other: QuantityArray[MagneticFluxDensity],
    ) -> QuantityArray[Voltage]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[KinematicViscosity],
        other: QuantityArray[MassFlowRate],
    ) -> QuantityArray[Energy]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[KinematicViscosity],
        other: QuantityArray[Permeability],
    ) -> QuantityArray[ElectricalResistivity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[KinematicViscosity],
        other: QuantityArray[Proportion],
    ) -> QuantityArray[KinematicViscosity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[KinematicViscosity],
        other: QuantityArray[SurfaceChargeDensity],
    ) -> QuantityArray[Current]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[KinematicViscosity],
        other: QuantityArray[SurfaceTension],
    ) -> QuantityArray[Power]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[KinematicViscosity], other: QuantityArray[Time]
    ) -> QuantityArray[Area]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[KinematicViscosity],
        other: QuantityArray[VolumeChargeDensity],
    ) -> QuantityArray[MagneticFieldStrength]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Length], other: QuantityArray[Acceleration]
    ) -> QuantityArray[SpecificEnergy]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Length],
        other: QuantityArray[ActivityConcentration],
    ) -> QuantityArray[SurfaceActivity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Length], other: QuantityArray[AngularAcceleration]
    ) -> QuantityArray[Acceleration]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Length], other: QuantityArray[AngularDisplacement]
    ) -> QuantityArray[Length]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Length], other: QuantityArray[AngularJerk]
    ) -> QuantityArray[Jerk]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Length], other: QuantityArray[AngularVelocity]
    ) -> QuantityArray[Velocity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Length],
        other: QuantityArray[AngularVelocitySquared],
    ) -> QuantityArray[Acceleration]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Length], other: QuantityArray[Area]
    ) -> QuantityArray[Volume]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Length], other: QuantityArray[CurrentDensity]
    ) -> QuantityArray[MagneticFieldStrength]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Length], other: QuantityArray[DynamicViscosity]
    ) -> QuantityArray[MassFlowRate]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Length],
        other: QuantityArray[ElectricFieldStrength],
    ) -> QuantityArray[Voltage]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Length],
        other: QuantityArray[ElectricalConductivity],
    ) -> QuantityArray[Conductance]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Length], other: QuantityArray[EnergyDensity]
    ) -> QuantityArray[SurfaceTension]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Length], other: QuantityArray[FirstMomentOfMass]
    ) -> QuantityArray[MomentOfInertia]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Length], other: QuantityArray[Force]
    ) -> QuantityArray[Energy]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Length], other: QuantityArray[Frequency]
    ) -> QuantityArray[Velocity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Length], other: QuantityArray[Jerk]
    ) -> QuantityArray[SpecificPower]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Length], other: QuantityArray[KinematicViscosity]
    ) -> QuantityArray[VolumetricFlowRate]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Length], other: QuantityArray[Length]
    ) -> QuantityArray[Area]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Length], other: QuantityArray[LinearChargeDensity]
    ) -> QuantityArray[Charge]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Length],
        other: QuantityArray[MagneticFieldStrength],
    ) -> QuantityArray[Current]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Length], other: QuantityArray[Mass]
    ) -> QuantityArray[FirstMomentOfMass]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Length], other: QuantityArray[Permeability]
    ) -> QuantityArray[Inductance]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Length], other: QuantityArray[Permittivity]
    ) -> QuantityArray[Capacitance]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Length], other: QuantityArray[Pressure]
    ) -> QuantityArray[SurfaceTension]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Length], other: QuantityArray[Proportion]
    ) -> QuantityArray[Length]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Length], other: QuantityArray[Resistance]
    ) -> QuantityArray[ElectricalResistivity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Length], other: QuantityArray[ResistancePerLength]
    ) -> QuantityArray[Resistance]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Length],
        other: QuantityArray[SurfaceChargeDensity],
    ) -> QuantityArray[LinearChargeDensity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Length], other: QuantityArray[SurfaceTension]
    ) -> QuantityArray[Force]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Length], other: QuantityArray[TemperatureDelta]
    ) -> QuantityArray[LengthTemperature]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Length], other: QuantityArray[TemperatureGradient]
    ) -> QuantityArray[TemperatureDelta]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Length], other: QuantityArray[Velocity]
    ) -> QuantityArray[KinematicViscosity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Length], other: QuantityArray[VolumeChargeDensity]
    ) -> QuantityArray[SurfaceChargeDensity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[LengthTemperature],
        other: QuantityArray[Proportion],
    ) -> QuantityArray[LengthTemperature]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[LengthTemperature],
        other: QuantityArray[ReciprocalTemperature],
    ) -> QuantityArray[Length]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[LengthTemperature],
        other: QuantityArray[ThermalConductivity],
    ) -> QuantityArray[Power]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[LinearChargeDensity],
        other: QuantityArray[ElectricFieldStrength],
    ) -> QuantityArray[SurfaceTension]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[LinearChargeDensity],
        other: QuantityArray[ElectricalResistivity],
    ) -> QuantityArray[MagneticFlux]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[LinearChargeDensity],
        other: QuantityArray[Frequency],
    ) -> QuantityArray[MagneticFieldStrength]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[LinearChargeDensity], other: QuantityArray[Length]
    ) -> QuantityArray[Charge]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[LinearChargeDensity],
        other: QuantityArray[MagneticFluxDensity],
    ) -> QuantityArray[DynamicViscosity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[LinearChargeDensity],
        other: QuantityArray[Proportion],
    ) -> QuantityArray[LinearChargeDensity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[LinearChargeDensity],
        other: QuantityArray[ResistancePerLength],
    ) -> QuantityArray[MagneticFluxDensity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[LinearChargeDensity],
        other: QuantityArray[Velocity],
    ) -> QuantityArray[Current]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[LinearChargeDensity],
        other: QuantityArray[Voltage],
    ) -> QuantityArray[Force]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Luminance], other: QuantityArray[Area]
    ) -> QuantityArray[LuminousIntensity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Luminance], other: QuantityArray[Proportion]
    ) -> QuantityArray[Luminance]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Luminance], other: QuantityArray[SolidAngle]
    ) -> QuantityArray[Illuminance]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[LuminousEfficacy], other: QuantityArray[Energy]
    ) -> QuantityArray[LuminousEnergy]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[LuminousEfficacy], other: QuantityArray[HeatFlux]
    ) -> QuantityArray[Illuminance]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[LuminousEfficacy], other: QuantityArray[Power]
    ) -> QuantityArray[LuminousFlux]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[LuminousEfficacy],
        other: QuantityArray[Proportion],
    ) -> QuantityArray[LuminousEfficacy]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[LuminousEfficacy],
        other: QuantityArray[SurfaceTension],
    ) -> QuantityArray[LuminousExposure]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[LuminousEnergy], other: QuantityArray[Frequency]
    ) -> QuantityArray[LuminousFlux]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[LuminousEnergy], other: QuantityArray[Proportion]
    ) -> QuantityArray[LuminousEnergy]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[LuminousEnergy],
        other: QuantityArray[SurfaceActivity],
    ) -> QuantityArray[Illuminance]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[LuminousExposure], other: QuantityArray[Area]
    ) -> QuantityArray[LuminousEnergy]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[LuminousExposure], other: QuantityArray[Frequency]
    ) -> QuantityArray[Illuminance]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[LuminousExposure],
        other: QuantityArray[KinematicViscosity],
    ) -> QuantityArray[LuminousFlux]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[LuminousExposure],
        other: QuantityArray[Proportion],
    ) -> QuantityArray[LuminousExposure]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[LuminousFlux], other: QuantityArray[Proportion]
    ) -> QuantityArray[LuminousFlux]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[LuminousFlux], other: QuantityArray[Time]
    ) -> QuantityArray[LuminousEnergy]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[LuminousIntensity],
        other: QuantityArray[Proportion],
    ) -> QuantityArray[LuminousIntensity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[LuminousIntensity],
        other: QuantityArray[SolidAngle],
    ) -> QuantityArray[LuminousFlux]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[MagneticFieldStrength],
        other: QuantityArray[ElectricFieldStrength],
    ) -> QuantityArray[HeatFlux]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[MagneticFieldStrength],
        other: QuantityArray[ElectricalResistivity],
    ) -> QuantityArray[Voltage]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[MagneticFieldStrength],
        other: QuantityArray[Length],
    ) -> QuantityArray[Current]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[MagneticFieldStrength],
        other: QuantityArray[MagneticFlux],
    ) -> QuantityArray[Force]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[MagneticFieldStrength],
        other: QuantityArray[MagneticFluxDensity],
    ) -> QuantityArray[EnergyDensity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[MagneticFieldStrength],
        other: QuantityArray[Permeability],
    ) -> QuantityArray[MagneticFluxDensity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[MagneticFieldStrength],
        other: QuantityArray[Proportion],
    ) -> QuantityArray[MagneticFieldStrength]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[MagneticFieldStrength],
        other: QuantityArray[Resistance],
    ) -> QuantityArray[ElectricFieldStrength]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[MagneticFieldStrength], other: QuantityArray[Time]
    ) -> QuantityArray[LinearChargeDensity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[MagneticFlux], other: QuantityArray[Conductance]
    ) -> QuantityArray[Charge]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[MagneticFlux], other: QuantityArray[Current]
    ) -> QuantityArray[Energy]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[MagneticFlux],
        other: QuantityArray[CurrentDensity],
    ) -> QuantityArray[SurfaceTension]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[MagneticFlux],
        other: QuantityArray[ElectricalConductivity],
    ) -> QuantityArray[LinearChargeDensity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[MagneticFlux], other: QuantityArray[Frequency]
    ) -> QuantityArray[Voltage]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[MagneticFlux],
        other: QuantityArray[MagneticFieldStrength],
    ) -> QuantityArray[Force]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[MagneticFlux], other: QuantityArray[Proportion]
    ) -> QuantityArray[MagneticFlux]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[MagneticFlux],
        other: QuantityArray[SpecificCharge],
    ) -> QuantityArray[KinematicViscosity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[MagneticFlux],
        other: QuantityArray[SurfaceChargeDensity],
    ) -> QuantityArray[MassFlowRate]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[MagneticFlux],
        other: QuantityArray[VolumeChargeDensity],
    ) -> QuantityArray[DynamicViscosity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[MagneticFluxDensity], other: QuantityArray[Area]
    ) -> QuantityArray[MagneticFlux]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[MagneticFluxDensity], other: QuantityArray[Charge]
    ) -> QuantityArray[MassFlowRate]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[MagneticFluxDensity],
        other: QuantityArray[Conductance],
    ) -> QuantityArray[SurfaceChargeDensity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[MagneticFluxDensity],
        other: QuantityArray[Current],
    ) -> QuantityArray[SurfaceTension]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[MagneticFluxDensity],
        other: QuantityArray[ElectricalConductivity],
    ) -> QuantityArray[VolumeChargeDensity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[MagneticFluxDensity],
        other: QuantityArray[KinematicViscosity],
    ) -> QuantityArray[Voltage]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[MagneticFluxDensity],
        other: QuantityArray[LinearChargeDensity],
    ) -> QuantityArray[DynamicViscosity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[MagneticFluxDensity],
        other: QuantityArray[MagneticFieldStrength],
    ) -> QuantityArray[EnergyDensity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[MagneticFluxDensity],
        other: QuantityArray[Proportion],
    ) -> QuantityArray[MagneticFluxDensity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[MagneticFluxDensity],
        other: QuantityArray[SpecificCharge],
    ) -> QuantityArray[Frequency]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[MagneticFluxDensity],
        other: QuantityArray[Velocity],
    ) -> QuantityArray[ElectricFieldStrength]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Magnetization], other: QuantityArray[Proportion]
    ) -> QuantityArray[Magnetization]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Mass], other: QuantityArray[Acceleration]
    ) -> QuantityArray[Force]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Mass], other: QuantityArray[Area]
    ) -> QuantityArray[MomentOfInertia]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Mass], other: QuantityArray[EntitiesPerAmount]
    ) -> QuantityArray[MolarMass]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Mass], other: QuantityArray[Frequency]
    ) -> QuantityArray[MassFlowRate]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Mass], other: QuantityArray[Length]
    ) -> QuantityArray[FirstMomentOfMass]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Mass], other: QuantityArray[Molality]
    ) -> QuantityArray[AmountOfSubstance]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Mass], other: QuantityArray[Proportion]
    ) -> QuantityArray[Mass]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Mass], other: QuantityArray[SpecificActivity]
    ) -> QuantityArray[Activity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Mass], other: QuantityArray[SpecificCharge]
    ) -> QuantityArray[Charge]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Mass], other: QuantityArray[SpecificCurrent]
    ) -> QuantityArray[Current]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Mass], other: QuantityArray[SpecificEnergy]
    ) -> QuantityArray[Energy]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Mass], other: QuantityArray[SpecificEntropy]
    ) -> QuantityArray[Entropy]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Mass], other: QuantityArray[SpecificHeatCapacity]
    ) -> QuantityArray[HeatCapacity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Mass], other: QuantityArray[SpecificPower]
    ) -> QuantityArray[Power]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Mass], other: QuantityArray[Velocity]
    ) -> QuantityArray[Momentum]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Mass], other: QuantityArray[VelocitySquared]
    ) -> QuantityArray[Energy]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[MassFlowRate], other: QuantityArray[Frequency]
    ) -> QuantityArray[SurfaceTension]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[MassFlowRate],
        other: QuantityArray[KinematicViscosity],
    ) -> QuantityArray[Energy]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[MassFlowRate], other: QuantityArray[Molality]
    ) -> QuantityArray[MolarFlowRate]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[MassFlowRate], other: QuantityArray[Proportion]
    ) -> QuantityArray[MassFlowRate]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[MassFlowRate],
        other: QuantityArray[SpecificCharge],
    ) -> QuantityArray[Current]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[MassFlowRate],
        other: QuantityArray[SpecificEnergy],
    ) -> QuantityArray[Power]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[MassFlowRate], other: QuantityArray[Time]
    ) -> QuantityArray[Mass]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[MassFlowRate], other: QuantityArray[Velocity]
    ) -> QuantityArray[Force]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[MassFlowRate],
        other: QuantityArray[VelocitySquared],
    ) -> QuantityArray[Power]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Molality], other: QuantityArray[Density]
    ) -> QuantityArray[MolarConcentration]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Molality], other: QuantityArray[Mass]
    ) -> QuantityArray[AmountOfSubstance]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Molality], other: QuantityArray[MassFlowRate]
    ) -> QuantityArray[MolarFlowRate]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Molality], other: QuantityArray[MolarCharge]
    ) -> QuantityArray[SpecificCharge]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Molality], other: QuantityArray[MolarHeatCapacity]
    ) -> QuantityArray[SpecificHeatCapacity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Molality], other: QuantityArray[MolarMass]
    ) -> NDArray[np.float64]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Molality], other: QuantityArray[Proportion]
    ) -> QuantityArray[Molality]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[MolarCharge],
        other: QuantityArray[AmountOfSubstance],
    ) -> QuantityArray[Charge]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[MolarCharge], other: QuantityArray[Molality]
    ) -> QuantityArray[SpecificCharge]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[MolarCharge],
        other: QuantityArray[MolarConcentration],
    ) -> QuantityArray[VolumeChargeDensity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[MolarCharge], other: QuantityArray[MolarFlowRate]
    ) -> QuantityArray[Current]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[MolarCharge], other: QuantityArray[Proportion]
    ) -> QuantityArray[MolarCharge]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[MolarCharge], other: QuantityArray[Voltage]
    ) -> QuantityArray[MolarEnergy]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[MolarConcentration],
        other: QuantityArray[MolarCharge],
    ) -> QuantityArray[VolumeChargeDensity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[MolarConcentration],
        other: QuantityArray[MolarMass],
    ) -> QuantityArray[Density]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[MolarConcentration],
        other: QuantityArray[MolarVolume],
    ) -> NDArray[np.float64]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[MolarConcentration],
        other: QuantityArray[Proportion],
    ) -> QuantityArray[MolarConcentration]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[MolarConcentration], other: QuantityArray[Volume]
    ) -> QuantityArray[AmountOfSubstance]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[MolarConcentration],
        other: QuantityArray[VolumetricFlowRate],
    ) -> QuantityArray[MolarFlowRate]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[MolarEnergy],
        other: QuantityArray[AmountOfSubstance],
    ) -> QuantityArray[Energy]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[MolarEnergy], other: QuantityArray[MolarFlowRate]
    ) -> QuantityArray[Power]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[MolarEnergy], other: QuantityArray[Proportion]
    ) -> QuantityArray[MolarEnergy]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[MolarEnergy],
        other: QuantityArray[ReciprocalTemperature],
    ) -> QuantityArray[MolarHeatCapacity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[MolarEntropy],
        other: QuantityArray[AmountOfSubstance],
    ) -> QuantityArray[Entropy]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[MolarEntropy], other: QuantityArray[Proportion]
    ) -> QuantityArray[MolarEntropy]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[MolarFlowRate],
        other: QuantityArray[EntitiesPerAmount],
    ) -> QuantityArray[Frequency]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[MolarFlowRate], other: QuantityArray[MolarCharge]
    ) -> QuantityArray[Current]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[MolarFlowRate], other: QuantityArray[MolarEnergy]
    ) -> QuantityArray[Power]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[MolarFlowRate], other: QuantityArray[MolarMass]
    ) -> QuantityArray[MassFlowRate]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[MolarFlowRate], other: QuantityArray[MolarVolume]
    ) -> QuantityArray[VolumetricFlowRate]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[MolarFlowRate], other: QuantityArray[Proportion]
    ) -> QuantityArray[MolarFlowRate]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[MolarFlowRate], other: QuantityArray[Time]
    ) -> QuantityArray[AmountOfSubstance]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[MolarHeatCapacity],
        other: QuantityArray[AmountOfSubstance],
    ) -> QuantityArray[HeatCapacity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[MolarHeatCapacity], other: QuantityArray[Molality]
    ) -> QuantityArray[SpecificHeatCapacity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[MolarHeatCapacity],
        other: QuantityArray[Proportion],
    ) -> QuantityArray[MolarHeatCapacity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[MolarHeatCapacity],
        other: QuantityArray[TemperatureDelta],
    ) -> QuantityArray[MolarEnergy]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[MolarMass],
        other: QuantityArray[AmountOfSubstance],
    ) -> QuantityArray[Mass]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[MolarMass], other: QuantityArray[Molality]
    ) -> NDArray[np.float64]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[MolarMass],
        other: QuantityArray[MolarConcentration],
    ) -> QuantityArray[Density]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[MolarMass], other: QuantityArray[MolarFlowRate]
    ) -> QuantityArray[MassFlowRate]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[MolarMass], other: QuantityArray[Proportion]
    ) -> QuantityArray[MolarMass]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[MolarMass], other: QuantityArray[SpecificCharge]
    ) -> QuantityArray[MolarCharge]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[MolarMass], other: QuantityArray[SpecificEnergy]
    ) -> QuantityArray[MolarEnergy]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[MolarMass],
        other: QuantityArray[SpecificHeatCapacity],
    ) -> QuantityArray[MolarHeatCapacity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[MolarMass], other: QuantityArray[VelocitySquared]
    ) -> QuantityArray[MolarEnergy]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[MolarVolume],
        other: QuantityArray[AmountOfSubstance],
    ) -> QuantityArray[Volume]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[MolarVolume], other: QuantityArray[Density]
    ) -> QuantityArray[MolarMass]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[MolarVolume], other: QuantityArray[EnergyDensity]
    ) -> QuantityArray[MolarEnergy]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[MolarVolume],
        other: QuantityArray[MolarConcentration],
    ) -> NDArray[np.float64]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[MolarVolume], other: QuantityArray[MolarFlowRate]
    ) -> QuantityArray[VolumetricFlowRate]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[MolarVolume], other: QuantityArray[Pressure]
    ) -> QuantityArray[MolarEnergy]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[MolarVolume], other: QuantityArray[Proportion]
    ) -> QuantityArray[MolarVolume]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[MolarVolume],
        other: QuantityArray[VolumeChargeDensity],
    ) -> QuantityArray[MolarCharge]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[MomentOfInertia],
        other: QuantityArray[AngularAcceleration],
    ) -> QuantityArray[Torque]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[MomentOfInertia],
        other: QuantityArray[AngularVelocity],
    ) -> QuantityArray[AngularMomentum]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[MomentOfInertia],
        other: QuantityArray[AngularVelocitySquared],
    ) -> QuantityArray[Energy]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[MomentOfInertia], other: QuantityArray[Proportion]
    ) -> QuantityArray[MomentOfInertia]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Momentum], other: QuantityArray[Acceleration]
    ) -> QuantityArray[Power]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Momentum], other: QuantityArray[AngularVelocity]
    ) -> QuantityArray[Force]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Momentum], other: QuantityArray[Frequency]
    ) -> QuantityArray[Force]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Momentum], other: QuantityArray[Proportion]
    ) -> QuantityArray[Momentum]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Momentum], other: QuantityArray[SpecificActivity]
    ) -> QuantityArray[Acceleration]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Momentum], other: QuantityArray[Time]
    ) -> QuantityArray[FirstMomentOfMass]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Momentum], other: QuantityArray[Velocity]
    ) -> QuantityArray[Energy]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Permeability],
        other: QuantityArray[CurrentSquared],
    ) -> QuantityArray[Force]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Permeability], other: QuantityArray[Frequency]
    ) -> QuantityArray[ResistancePerLength]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Permeability],
        other: QuantityArray[KinematicViscosity],
    ) -> QuantityArray[ElectricalResistivity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Permeability], other: QuantityArray[Length]
    ) -> QuantityArray[Inductance]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Permeability],
        other: QuantityArray[MagneticFieldStrength],
    ) -> QuantityArray[MagneticFluxDensity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Permeability], other: QuantityArray[Proportion]
    ) -> QuantityArray[Permeability]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Permeability], other: QuantityArray[Velocity]
    ) -> QuantityArray[Resistance]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Permittivity],
        other: QuantityArray[ElectricFieldStrength],
    ) -> QuantityArray[ElectricFluxDensity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Permittivity],
        other: QuantityArray[ElectricFieldStrengthSquared],
    ) -> QuantityArray[EnergyDensity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Permittivity],
        other: QuantityArray[ElectricalResistivity],
    ) -> QuantityArray[Time]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Permittivity], other: QuantityArray[Frequency]
    ) -> QuantityArray[ElectricalConductivity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Permittivity], other: QuantityArray[Length]
    ) -> QuantityArray[Capacitance]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Permittivity], other: QuantityArray[Proportion]
    ) -> QuantityArray[Permittivity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Permittivity], other: QuantityArray[Velocity]
    ) -> QuantityArray[Conductance]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Permittivity], other: QuantityArray[Voltage]
    ) -> QuantityArray[LinearChargeDensity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Permittivity],
        other: QuantityArray[VoltageSquared],
    ) -> QuantityArray[Force]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Power], other: QuantityArray[Conductance]
    ) -> QuantityArray[CurrentSquared]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Power], other: QuantityArray[LuminousEfficacy]
    ) -> QuantityArray[LuminousFlux]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Power], other: QuantityArray[Proportion]
    ) -> QuantityArray[Power]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Power], other: QuantityArray[Resistance]
    ) -> QuantityArray[VoltageSquared]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Power], other: QuantityArray[Time]
    ) -> QuantityArray[Energy]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Pressure], other: QuantityArray[Area]
    ) -> QuantityArray[Force]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Pressure], other: QuantityArray[Length]
    ) -> QuantityArray[SurfaceTension]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Pressure], other: QuantityArray[MolarVolume]
    ) -> QuantityArray[MolarEnergy]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Pressure], other: QuantityArray[Proportion]
    ) -> QuantityArray[Pressure]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Pressure], other: QuantityArray[Time]
    ) -> QuantityArray[DynamicViscosity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Pressure], other: QuantityArray[Velocity]
    ) -> QuantityArray[HeatFlux]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Pressure], other: QuantityArray[Volume]
    ) -> QuantityArray[Energy]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Pressure],
        other: QuantityArray[VolumetricFlowRate],
    ) -> QuantityArray[Power]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion], other: QuantityArray[AbsorbedDose]
    ) -> QuantityArray[AbsorbedDose]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion],
        other: QuantityArray[AbsorbedDoseRate],
    ) -> QuantityArray[AbsorbedDoseRate]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion], other: QuantityArray[Acceleration]
    ) -> QuantityArray[Acceleration]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion], other: QuantityArray[Activity]
    ) -> QuantityArray[Activity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion],
        other: QuantityArray[ActivityConcentration],
    ) -> QuantityArray[ActivityConcentration]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion],
        other: QuantityArray[AmountOfSubstance],
    ) -> QuantityArray[AmountOfSubstance]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion],
        other: QuantityArray[AngularAcceleration],
    ) -> QuantityArray[AngularAcceleration]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion],
        other: QuantityArray[AngularDisplacement],
    ) -> QuantityArray[AngularDisplacement]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion], other: QuantityArray[AngularJerk]
    ) -> QuantityArray[AngularJerk]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion], other: QuantityArray[AngularMomentum]
    ) -> QuantityArray[AngularMomentum]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion], other: QuantityArray[AngularVelocity]
    ) -> QuantityArray[AngularVelocity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion],
        other: QuantityArray[AngularVelocitySquared],
    ) -> QuantityArray[AngularVelocitySquared]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion], other: QuantityArray[ApparentPower]
    ) -> QuantityArray[ApparentPower]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion], other: QuantityArray[Area]
    ) -> QuantityArray[Area]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion], other: QuantityArray[BaudRate]
    ) -> QuantityArray[BaudRate]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion], other: QuantityArray[Capacitance]
    ) -> QuantityArray[Capacitance]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion],
        other: QuantityArray[CatalyticActivity],
    ) -> QuantityArray[CatalyticActivity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion], other: QuantityArray[Charge]
    ) -> QuantityArray[Charge]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion], other: QuantityArray[Conductance]
    ) -> QuantityArray[Conductance]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion], other: QuantityArray[Current]
    ) -> QuantityArray[Current]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion], other: QuantityArray[CurrentDensity]
    ) -> QuantityArray[CurrentDensity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion], other: QuantityArray[CurrentSquared]
    ) -> QuantityArray[CurrentSquared]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion], other: QuantityArray[Data]
    ) -> QuantityArray[Data]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion], other: QuantityArray[DataRate]
    ) -> QuantityArray[DataRate]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion], other: QuantityArray[Density]
    ) -> QuantityArray[Density]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion],
        other: QuantityArray[DynamicViscosity],
    ) -> QuantityArray[DynamicViscosity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion],
        other: QuantityArray[ElectricFieldStrength],
    ) -> QuantityArray[ElectricFieldStrength]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion],
        other: QuantityArray[ElectricFieldStrengthSquared],
    ) -> QuantityArray[ElectricFieldStrengthSquared]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion],
        other: QuantityArray[ElectricFluxDensity],
    ) -> QuantityArray[ElectricFluxDensity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion],
        other: QuantityArray[ElectricalConductivity],
    ) -> QuantityArray[ElectricalConductivity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion],
        other: QuantityArray[ElectricalResistivity],
    ) -> QuantityArray[ElectricalResistivity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion], other: QuantityArray[Energy]
    ) -> QuantityArray[Energy]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion], other: QuantityArray[EnergyDensity]
    ) -> QuantityArray[EnergyDensity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion],
        other: QuantityArray[EntitiesPerAmount],
    ) -> QuantityArray[EntitiesPerAmount]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion], other: QuantityArray[Entropy]
    ) -> QuantityArray[Entropy]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion], other: QuantityArray[EquivalentDose]
    ) -> QuantityArray[EquivalentDose]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion],
        other: QuantityArray[EquivalentDoseRate],
    ) -> QuantityArray[EquivalentDoseRate]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion], other: QuantityArray[Exposure]
    ) -> QuantityArray[Exposure]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion], other: QuantityArray[ExposureRate]
    ) -> QuantityArray[ExposureRate]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion],
        other: QuantityArray[FirstMomentOfMass],
    ) -> QuantityArray[FirstMomentOfMass]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion], other: QuantityArray[Fluence]
    ) -> QuantityArray[Fluence]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion], other: QuantityArray[Force]
    ) -> QuantityArray[Force]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion], other: QuantityArray[Frequency]
    ) -> QuantityArray[Frequency]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion], other: QuantityArray[HeatCapacity]
    ) -> QuantityArray[HeatCapacity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion], other: QuantityArray[HeatFlux]
    ) -> QuantityArray[HeatFlux]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion], other: QuantityArray[HeatingRate]
    ) -> QuantityArray[HeatingRate]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion], other: QuantityArray[Illuminance]
    ) -> QuantityArray[Illuminance]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion], other: QuantityArray[Impedance]
    ) -> QuantityArray[Impedance]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion], other: QuantityArray[Impulse]
    ) -> QuantityArray[Impulse]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion], other: QuantityArray[Inductance]
    ) -> QuantityArray[Inductance]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion], other: QuantityArray[Jerk]
    ) -> QuantityArray[Jerk]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion],
        other: QuantityArray[KinematicViscosity],
    ) -> QuantityArray[KinematicViscosity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion], other: QuantityArray[Length]
    ) -> QuantityArray[Length]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion],
        other: QuantityArray[LengthTemperature],
    ) -> QuantityArray[LengthTemperature]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion],
        other: QuantityArray[LinearChargeDensity],
    ) -> QuantityArray[LinearChargeDensity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion], other: QuantityArray[Luminance]
    ) -> QuantityArray[Luminance]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion],
        other: QuantityArray[LuminousEfficacy],
    ) -> QuantityArray[LuminousEfficacy]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion], other: QuantityArray[LuminousEnergy]
    ) -> QuantityArray[LuminousEnergy]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion],
        other: QuantityArray[LuminousExposure],
    ) -> QuantityArray[LuminousExposure]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion], other: QuantityArray[LuminousFlux]
    ) -> QuantityArray[LuminousFlux]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion],
        other: QuantityArray[LuminousIntensity],
    ) -> QuantityArray[LuminousIntensity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion],
        other: QuantityArray[MagneticFieldStrength],
    ) -> QuantityArray[MagneticFieldStrength]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion], other: QuantityArray[MagneticFlux]
    ) -> QuantityArray[MagneticFlux]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion],
        other: QuantityArray[MagneticFluxDensity],
    ) -> QuantityArray[MagneticFluxDensity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion], other: QuantityArray[Magnetization]
    ) -> QuantityArray[Magnetization]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion], other: QuantityArray[Mass]
    ) -> QuantityArray[Mass]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion], other: QuantityArray[MassFlowRate]
    ) -> QuantityArray[MassFlowRate]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion], other: QuantityArray[Molality]
    ) -> QuantityArray[Molality]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion], other: QuantityArray[MolarCharge]
    ) -> QuantityArray[MolarCharge]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion],
        other: QuantityArray[MolarConcentration],
    ) -> QuantityArray[MolarConcentration]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion], other: QuantityArray[MolarEnergy]
    ) -> QuantityArray[MolarEnergy]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion], other: QuantityArray[MolarEntropy]
    ) -> QuantityArray[MolarEntropy]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion], other: QuantityArray[MolarFlowRate]
    ) -> QuantityArray[MolarFlowRate]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion],
        other: QuantityArray[MolarHeatCapacity],
    ) -> QuantityArray[MolarHeatCapacity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion], other: QuantityArray[MolarMass]
    ) -> QuantityArray[MolarMass]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion], other: QuantityArray[MolarVolume]
    ) -> QuantityArray[MolarVolume]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion], other: QuantityArray[MomentOfInertia]
    ) -> QuantityArray[MomentOfInertia]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion], other: QuantityArray[Momentum]
    ) -> QuantityArray[Momentum]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion], other: QuantityArray[Permeability]
    ) -> QuantityArray[Permeability]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion], other: QuantityArray[Permittivity]
    ) -> QuantityArray[Permittivity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion], other: QuantityArray[Power]
    ) -> QuantityArray[Power]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion], other: QuantityArray[Pressure]
    ) -> QuantityArray[Pressure]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion], other: QuantityArray[Proportion]
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion], other: QuantityArray[Reactance]
    ) -> QuantityArray[Reactance]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion], other: QuantityArray[ReactivePower]
    ) -> QuantityArray[ReactivePower]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion],
        other: QuantityArray[ReciprocalTemperature],
    ) -> QuantityArray[ReciprocalTemperature]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion], other: QuantityArray[Resistance]
    ) -> QuantityArray[Resistance]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion],
        other: QuantityArray[ResistancePerLength],
    ) -> QuantityArray[ResistancePerLength]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion], other: QuantityArray[SampleRate]
    ) -> QuantityArray[SampleRate]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion], other: QuantityArray[SamplingPeriod]
    ) -> QuantityArray[SamplingPeriod]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion], other: QuantityArray[Snap]
    ) -> QuantityArray[Snap]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion], other: QuantityArray[SolidAngle]
    ) -> QuantityArray[SolidAngle]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion],
        other: QuantityArray[SpecificActivity],
    ) -> QuantityArray[SpecificActivity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion], other: QuantityArray[SpecificCharge]
    ) -> QuantityArray[SpecificCharge]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion], other: QuantityArray[SpecificCurrent]
    ) -> QuantityArray[SpecificCurrent]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion], other: QuantityArray[SpecificEnergy]
    ) -> QuantityArray[SpecificEnergy]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion], other: QuantityArray[SpecificEntropy]
    ) -> QuantityArray[SpecificEntropy]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion],
        other: QuantityArray[SpecificHeatCapacity],
    ) -> QuantityArray[SpecificHeatCapacity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion], other: QuantityArray[SpecificPower]
    ) -> QuantityArray[SpecificPower]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion], other: QuantityArray[Stress]
    ) -> QuantityArray[Stress]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion], other: QuantityArray[SurfaceActivity]
    ) -> QuantityArray[SurfaceActivity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion],
        other: QuantityArray[SurfaceChargeDensity],
    ) -> QuantityArray[SurfaceChargeDensity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion], other: QuantityArray[SurfaceTension]
    ) -> QuantityArray[SurfaceTension]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion],
        other: QuantityArray[TemperatureDelta],
    ) -> QuantityArray[TemperatureDelta]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion],
        other: QuantityArray[TemperatureGradient],
    ) -> QuantityArray[TemperatureGradient]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion],
        other: QuantityArray[ThermalConductivity],
    ) -> QuantityArray[ThermalConductivity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion], other: QuantityArray[Time]
    ) -> QuantityArray[Time]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion], other: QuantityArray[TimeCubed]
    ) -> QuantityArray[TimeCubed]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion], other: QuantityArray[TimeFourthPower]
    ) -> QuantityArray[TimeFourthPower]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion], other: QuantityArray[TimeSquared]
    ) -> QuantityArray[TimeSquared]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion], other: QuantityArray[Torque]
    ) -> QuantityArray[Torque]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion], other: QuantityArray[Velocity]
    ) -> QuantityArray[Velocity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion], other: QuantityArray[VelocitySquared]
    ) -> QuantityArray[VelocitySquared]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion], other: QuantityArray[Voltage]
    ) -> QuantityArray[Voltage]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion], other: QuantityArray[VoltageSquared]
    ) -> QuantityArray[VoltageSquared]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion], other: QuantityArray[Volume]
    ) -> QuantityArray[Volume]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion],
        other: QuantityArray[VolumeChargeDensity],
    ) -> QuantityArray[VolumeChargeDensity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion],
        other: QuantityArray[VolumetricFlowRate],
    ) -> QuantityArray[VolumetricFlowRate]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Reactance], other: QuantityArray[Proportion]
    ) -> QuantityArray[Reactance]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[ReactivePower], other: QuantityArray[Proportion]
    ) -> QuantityArray[ReactivePower]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[ReciprocalTemperature],
        other: QuantityArray[Energy],
    ) -> QuantityArray[HeatCapacity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[ReciprocalTemperature],
        other: QuantityArray[HeatingRate],
    ) -> QuantityArray[Frequency]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[ReciprocalTemperature],
        other: QuantityArray[LengthTemperature],
    ) -> QuantityArray[Length]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[ReciprocalTemperature],
        other: QuantityArray[MolarEnergy],
    ) -> QuantityArray[MolarHeatCapacity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[ReciprocalTemperature],
        other: QuantityArray[Proportion],
    ) -> QuantityArray[ReciprocalTemperature]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[ReciprocalTemperature],
        other: QuantityArray[SpecificEnergy],
    ) -> QuantityArray[SpecificHeatCapacity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[ReciprocalTemperature],
        other: QuantityArray[TemperatureDelta],
    ) -> NDArray[np.float64]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[ReciprocalTemperature],
        other: QuantityArray[VelocitySquared],
    ) -> QuantityArray[SpecificHeatCapacity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Resistance], other: QuantityArray[Capacitance]
    ) -> QuantityArray[Time]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Resistance], other: QuantityArray[Charge]
    ) -> QuantityArray[MagneticFlux]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Resistance], other: QuantityArray[Conductance]
    ) -> NDArray[np.float64]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Resistance], other: QuantityArray[Current]
    ) -> QuantityArray[Voltage]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Resistance], other: QuantityArray[CurrentSquared]
    ) -> QuantityArray[Power]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Resistance], other: QuantityArray[HeatFlux]
    ) -> QuantityArray[ElectricFieldStrengthSquared]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Resistance], other: QuantityArray[Length]
    ) -> QuantityArray[ElectricalResistivity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Resistance],
        other: QuantityArray[MagneticFieldStrength],
    ) -> QuantityArray[ElectricFieldStrength]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Resistance], other: QuantityArray[Power]
    ) -> QuantityArray[VoltageSquared]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Resistance], other: QuantityArray[Proportion]
    ) -> QuantityArray[Resistance]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Resistance],
        other: QuantityArray[SurfaceChargeDensity],
    ) -> QuantityArray[MagneticFluxDensity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Resistance], other: QuantityArray[Time]
    ) -> QuantityArray[Inductance]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[ResistancePerLength], other: QuantityArray[Area]
    ) -> QuantityArray[ElectricalResistivity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[ResistancePerLength],
        other: QuantityArray[Current],
    ) -> QuantityArray[ElectricFieldStrength]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[ResistancePerLength], other: QuantityArray[Length]
    ) -> QuantityArray[Resistance]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[ResistancePerLength],
        other: QuantityArray[LinearChargeDensity],
    ) -> QuantityArray[MagneticFluxDensity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[ResistancePerLength],
        other: QuantityArray[Proportion],
    ) -> QuantityArray[ResistancePerLength]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[ResistancePerLength], other: QuantityArray[Time]
    ) -> QuantityArray[Permeability]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[SampleRate], other: QuantityArray[Proportion]
    ) -> QuantityArray[SampleRate]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[SampleRate], other: QuantityArray[SamplingPeriod]
    ) -> NDArray[np.float64]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[SampleRate], other: QuantityArray[Time]
    ) -> NDArray[np.float64]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[SamplingPeriod], other: QuantityArray[Proportion]
    ) -> QuantityArray[SamplingPeriod]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[SamplingPeriod], other: QuantityArray[SampleRate]
    ) -> NDArray[np.float64]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Snap], other: QuantityArray[Proportion]
    ) -> QuantityArray[Snap]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Snap], other: QuantityArray[Time]
    ) -> QuantityArray[Jerk]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Snap], other: QuantityArray[TimeCubed]
    ) -> QuantityArray[Velocity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Snap], other: QuantityArray[TimeFourthPower]
    ) -> QuantityArray[Length]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Snap], other: QuantityArray[TimeSquared]
    ) -> QuantityArray[Acceleration]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[SolidAngle], other: QuantityArray[Luminance]
    ) -> QuantityArray[Illuminance]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[SolidAngle],
        other: QuantityArray[LuminousIntensity],
    ) -> QuantityArray[LuminousFlux]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[SolidAngle], other: QuantityArray[Proportion]
    ) -> QuantityArray[SolidAngle]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[SpecificActivity], other: QuantityArray[Charge]
    ) -> QuantityArray[SpecificCurrent]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[SpecificActivity], other: QuantityArray[Density]
    ) -> QuantityArray[ActivityConcentration]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[SpecificActivity], other: QuantityArray[Energy]
    ) -> QuantityArray[SpecificPower]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[SpecificActivity],
        other: QuantityArray[FirstMomentOfMass],
    ) -> QuantityArray[Velocity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[SpecificActivity], other: QuantityArray[Force]
    ) -> QuantityArray[Jerk]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[SpecificActivity], other: QuantityArray[Impulse]
    ) -> QuantityArray[Acceleration]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[SpecificActivity], other: QuantityArray[Mass]
    ) -> QuantityArray[Activity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[SpecificActivity], other: QuantityArray[Momentum]
    ) -> QuantityArray[Acceleration]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[SpecificActivity],
        other: QuantityArray[Proportion],
    ) -> QuantityArray[SpecificActivity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[SpecificCharge], other: QuantityArray[Density]
    ) -> QuantityArray[VolumeChargeDensity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[SpecificCharge],
        other: QuantityArray[DynamicViscosity],
    ) -> QuantityArray[MagneticFieldStrength]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[SpecificCharge],
        other: QuantityArray[ElectricFieldStrength],
    ) -> QuantityArray[Acceleration]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[SpecificCharge], other: QuantityArray[Frequency]
    ) -> QuantityArray[SpecificCurrent]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[SpecificCharge],
        other: QuantityArray[MagneticFlux],
    ) -> QuantityArray[KinematicViscosity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[SpecificCharge],
        other: QuantityArray[MagneticFluxDensity],
    ) -> QuantityArray[Frequency]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[SpecificCharge], other: QuantityArray[Mass]
    ) -> QuantityArray[Charge]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[SpecificCharge],
        other: QuantityArray[MassFlowRate],
    ) -> QuantityArray[Current]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[SpecificCharge], other: QuantityArray[MolarMass]
    ) -> QuantityArray[MolarCharge]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[SpecificCharge], other: QuantityArray[Proportion]
    ) -> QuantityArray[SpecificCharge]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[SpecificCurrent],
        other: QuantityArray[ElectricFieldStrength],
    ) -> QuantityArray[Jerk]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[SpecificCurrent], other: QuantityArray[Mass]
    ) -> QuantityArray[Current]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[SpecificCurrent], other: QuantityArray[Proportion]
    ) -> QuantityArray[SpecificCurrent]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[SpecificCurrent], other: QuantityArray[Time]
    ) -> QuantityArray[SpecificCharge]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[SpecificCurrent], other: QuantityArray[Voltage]
    ) -> QuantityArray[SpecificPower]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[SpecificEnergy], other: QuantityArray[Density]
    ) -> QuantityArray[EnergyDensity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[SpecificEnergy], other: QuantityArray[Frequency]
    ) -> QuantityArray[SpecificPower]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[SpecificEnergy], other: QuantityArray[Mass]
    ) -> QuantityArray[Energy]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[SpecificEnergy],
        other: QuantityArray[MassFlowRate],
    ) -> QuantityArray[Power]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[SpecificEnergy], other: QuantityArray[MolarMass]
    ) -> QuantityArray[MolarEnergy]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[SpecificEnergy], other: QuantityArray[Proportion]
    ) -> QuantityArray[SpecificEnergy]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[SpecificEnergy],
        other: QuantityArray[ReciprocalTemperature],
    ) -> QuantityArray[SpecificHeatCapacity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[SpecificEnergy], other: QuantityArray[Time]
    ) -> QuantityArray[KinematicViscosity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[SpecificEnergy], other: QuantityArray[TimeSquared]
    ) -> QuantityArray[Area]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[SpecificEntropy], other: QuantityArray[Mass]
    ) -> QuantityArray[Entropy]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[SpecificEntropy], other: QuantityArray[Proportion]
    ) -> QuantityArray[SpecificEntropy]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[SpecificHeatCapacity],
        other: QuantityArray[DynamicViscosity],
    ) -> QuantityArray[ThermalConductivity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[SpecificHeatCapacity],
        other: QuantityArray[HeatingRate],
    ) -> QuantityArray[SpecificPower]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[SpecificHeatCapacity], other: QuantityArray[Mass]
    ) -> QuantityArray[HeatCapacity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[SpecificHeatCapacity],
        other: QuantityArray[MolarMass],
    ) -> QuantityArray[MolarHeatCapacity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[SpecificHeatCapacity],
        other: QuantityArray[Proportion],
    ) -> QuantityArray[SpecificHeatCapacity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[SpecificHeatCapacity],
        other: QuantityArray[TemperatureDelta],
    ) -> QuantityArray[SpecificEnergy]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[SpecificHeatCapacity],
        other: QuantityArray[TemperatureGradient],
    ) -> QuantityArray[Acceleration]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[SpecificPower], other: QuantityArray[Mass]
    ) -> QuantityArray[Power]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[SpecificPower], other: QuantityArray[Proportion]
    ) -> QuantityArray[SpecificPower]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[SpecificPower], other: QuantityArray[Time]
    ) -> QuantityArray[SpecificEnergy]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[SpecificPower], other: QuantityArray[TimeCubed]
    ) -> QuantityArray[Area]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[SpecificPower], other: QuantityArray[TimeSquared]
    ) -> QuantityArray[KinematicViscosity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Stress], other: QuantityArray[Proportion]
    ) -> QuantityArray[Stress]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Stress], other: QuantityArray[Time]
    ) -> QuantityArray[DynamicViscosity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[SurfaceActivity], other: QuantityArray[Area]
    ) -> QuantityArray[Activity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[SurfaceActivity], other: QuantityArray[Charge]
    ) -> QuantityArray[CurrentDensity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[SurfaceActivity], other: QuantityArray[Energy]
    ) -> QuantityArray[HeatFlux]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[SurfaceActivity],
        other: QuantityArray[FirstMomentOfMass],
    ) -> QuantityArray[DynamicViscosity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[SurfaceActivity],
        other: QuantityArray[LuminousEnergy],
    ) -> QuantityArray[Illuminance]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[SurfaceActivity], other: QuantityArray[Proportion]
    ) -> QuantityArray[SurfaceActivity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[SurfaceActivity], other: QuantityArray[Volume]
    ) -> QuantityArray[Velocity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[SurfaceActivity],
        other: QuantityArray[VolumetricFlowRate],
    ) -> QuantityArray[Acceleration]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[SurfaceChargeDensity], other: QuantityArray[Area]
    ) -> QuantityArray[Charge]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[SurfaceChargeDensity],
        other: QuantityArray[Frequency],
    ) -> QuantityArray[CurrentDensity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[SurfaceChargeDensity],
        other: QuantityArray[KinematicViscosity],
    ) -> QuantityArray[Current]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[SurfaceChargeDensity],
        other: QuantityArray[Length],
    ) -> QuantityArray[LinearChargeDensity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[SurfaceChargeDensity],
        other: QuantityArray[MagneticFlux],
    ) -> QuantityArray[MassFlowRate]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[SurfaceChargeDensity],
        other: QuantityArray[Proportion],
    ) -> QuantityArray[SurfaceChargeDensity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[SurfaceChargeDensity],
        other: QuantityArray[Resistance],
    ) -> QuantityArray[MagneticFluxDensity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[SurfaceChargeDensity],
        other: QuantityArray[Velocity],
    ) -> QuantityArray[MagneticFieldStrength]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[SurfaceChargeDensity],
        other: QuantityArray[Voltage],
    ) -> QuantityArray[SurfaceTension]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[SurfaceTension], other: QuantityArray[Area]
    ) -> QuantityArray[Energy]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[SurfaceTension], other: QuantityArray[Frequency]
    ) -> QuantityArray[HeatFlux]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[SurfaceTension],
        other: QuantityArray[KinematicViscosity],
    ) -> QuantityArray[Power]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[SurfaceTension], other: QuantityArray[Length]
    ) -> QuantityArray[Force]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[SurfaceTension],
        other: QuantityArray[LuminousEfficacy],
    ) -> QuantityArray[LuminousExposure]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[SurfaceTension], other: QuantityArray[Proportion]
    ) -> QuantityArray[SurfaceTension]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[SurfaceTension], other: QuantityArray[Time]
    ) -> QuantityArray[MassFlowRate]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[SurfaceTension], other: QuantityArray[TimeSquared]
    ) -> QuantityArray[Mass]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[TemperatureDelta], other: QuantityArray[Frequency]
    ) -> QuantityArray[HeatingRate]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[TemperatureDelta],
        other: QuantityArray[HeatCapacity],
    ) -> QuantityArray[Energy]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[TemperatureDelta], other: QuantityArray[Length]
    ) -> QuantityArray[LengthTemperature]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[TemperatureDelta],
        other: QuantityArray[MolarHeatCapacity],
    ) -> QuantityArray[MolarEnergy]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[TemperatureDelta],
        other: QuantityArray[Proportion],
    ) -> QuantityArray[TemperatureDelta]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[TemperatureDelta],
        other: QuantityArray[ReciprocalTemperature],
    ) -> NDArray[np.float64]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[TemperatureDelta],
        other: QuantityArray[SpecificHeatCapacity],
    ) -> QuantityArray[SpecificEnergy]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[TemperatureGradient], other: QuantityArray[Area]
    ) -> QuantityArray[LengthTemperature]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[TemperatureGradient],
        other: QuantityArray[HeatCapacity],
    ) -> QuantityArray[Force]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[TemperatureGradient], other: QuantityArray[Length]
    ) -> QuantityArray[TemperatureDelta]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[TemperatureGradient],
        other: QuantityArray[Proportion],
    ) -> QuantityArray[TemperatureGradient]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[TemperatureGradient],
        other: QuantityArray[SpecificHeatCapacity],
    ) -> QuantityArray[Acceleration]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[TemperatureGradient],
        other: QuantityArray[ThermalConductivity],
    ) -> QuantityArray[HeatFlux]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[TemperatureGradient],
        other: QuantityArray[Velocity],
    ) -> QuantityArray[HeatingRate]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[ThermalConductivity],
        other: QuantityArray[LengthTemperature],
    ) -> QuantityArray[Power]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[ThermalConductivity],
        other: QuantityArray[Proportion],
    ) -> QuantityArray[ThermalConductivity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[ThermalConductivity],
        other: QuantityArray[TemperatureGradient],
    ) -> QuantityArray[HeatFlux]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Time], other: QuantityArray[AbsorbedDoseRate]
    ) -> QuantityArray[AbsorbedDose]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Time], other: QuantityArray[Acceleration]
    ) -> QuantityArray[Velocity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Time], other: QuantityArray[AngularAcceleration]
    ) -> QuantityArray[AngularVelocity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Time], other: QuantityArray[AngularJerk]
    ) -> QuantityArray[AngularAcceleration]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Time], other: QuantityArray[AngularVelocity]
    ) -> QuantityArray[AngularDisplacement]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Time], other: QuantityArray[BaudRate]
    ) -> NDArray[np.float64]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Time], other: QuantityArray[Conductance]
    ) -> QuantityArray[Capacitance]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Time], other: QuantityArray[Current]
    ) -> QuantityArray[Charge]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Time], other: QuantityArray[CurrentDensity]
    ) -> QuantityArray[SurfaceChargeDensity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Time], other: QuantityArray[DataRate]
    ) -> QuantityArray[Data]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Time],
        other: QuantityArray[ElectricalConductivity],
    ) -> QuantityArray[Permittivity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Time], other: QuantityArray[EnergyDensity]
    ) -> QuantityArray[DynamicViscosity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Time], other: QuantityArray[EquivalentDoseRate]
    ) -> QuantityArray[EquivalentDose]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Time], other: QuantityArray[ExposureRate]
    ) -> QuantityArray[Exposure]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Time], other: QuantityArray[Force]
    ) -> QuantityArray[Impulse]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Time], other: QuantityArray[Frequency]
    ) -> NDArray[np.float64]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Time], other: QuantityArray[HeatFlux]
    ) -> QuantityArray[Fluence]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Time], other: QuantityArray[HeatingRate]
    ) -> QuantityArray[TemperatureDelta]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Time], other: QuantityArray[Illuminance]
    ) -> QuantityArray[LuminousExposure]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Time], other: QuantityArray[Impulse]
    ) -> QuantityArray[FirstMomentOfMass]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Time], other: QuantityArray[Jerk]
    ) -> QuantityArray[Acceleration]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Time], other: QuantityArray[KinematicViscosity]
    ) -> QuantityArray[Area]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Time], other: QuantityArray[LuminousFlux]
    ) -> QuantityArray[LuminousEnergy]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Time], other: QuantityArray[MagneticFieldStrength]
    ) -> QuantityArray[LinearChargeDensity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Time], other: QuantityArray[MassFlowRate]
    ) -> QuantityArray[Mass]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Time], other: QuantityArray[MolarFlowRate]
    ) -> QuantityArray[AmountOfSubstance]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Time], other: QuantityArray[Momentum]
    ) -> QuantityArray[FirstMomentOfMass]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Time], other: QuantityArray[Power]
    ) -> QuantityArray[Energy]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Time], other: QuantityArray[Pressure]
    ) -> QuantityArray[DynamicViscosity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Time], other: QuantityArray[Proportion]
    ) -> QuantityArray[Time]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Time], other: QuantityArray[Resistance]
    ) -> QuantityArray[Inductance]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Time], other: QuantityArray[ResistancePerLength]
    ) -> QuantityArray[Permeability]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Time], other: QuantityArray[SampleRate]
    ) -> NDArray[np.float64]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Time], other: QuantityArray[Snap]
    ) -> QuantityArray[Jerk]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Time], other: QuantityArray[SpecificCurrent]
    ) -> QuantityArray[SpecificCharge]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Time], other: QuantityArray[SpecificEnergy]
    ) -> QuantityArray[KinematicViscosity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Time], other: QuantityArray[SpecificPower]
    ) -> QuantityArray[SpecificEnergy]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Time], other: QuantityArray[Stress]
    ) -> QuantityArray[DynamicViscosity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Time], other: QuantityArray[SurfaceTension]
    ) -> QuantityArray[MassFlowRate]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Time], other: QuantityArray[Time]
    ) -> QuantityArray[TimeSquared]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Time], other: QuantityArray[TimeCubed]
    ) -> QuantityArray[TimeFourthPower]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Time], other: QuantityArray[TimeSquared]
    ) -> QuantityArray[TimeCubed]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Time], other: QuantityArray[Torque]
    ) -> QuantityArray[AngularMomentum]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Time], other: QuantityArray[Velocity]
    ) -> QuantityArray[Length]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Time], other: QuantityArray[VelocitySquared]
    ) -> QuantityArray[KinematicViscosity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Time], other: QuantityArray[Voltage]
    ) -> QuantityArray[MagneticFlux]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Time], other: QuantityArray[VolumetricFlowRate]
    ) -> QuantityArray[Volume]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[TimeCubed], other: QuantityArray[AngularJerk]
    ) -> QuantityArray[AngularDisplacement]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[TimeCubed], other: QuantityArray[Frequency]
    ) -> QuantityArray[TimeSquared]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[TimeCubed], other: QuantityArray[HeatFlux]
    ) -> QuantityArray[Mass]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[TimeCubed], other: QuantityArray[Jerk]
    ) -> QuantityArray[Length]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[TimeCubed], other: QuantityArray[Proportion]
    ) -> QuantityArray[TimeCubed]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[TimeCubed], other: QuantityArray[Snap]
    ) -> QuantityArray[Velocity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[TimeCubed], other: QuantityArray[SpecificPower]
    ) -> QuantityArray[Area]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[TimeCubed], other: QuantityArray[Time]
    ) -> QuantityArray[TimeFourthPower]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[TimeFourthPower], other: QuantityArray[Frequency]
    ) -> QuantityArray[TimeCubed]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[TimeFourthPower], other: QuantityArray[Proportion]
    ) -> QuantityArray[TimeFourthPower]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[TimeFourthPower], other: QuantityArray[Snap]
    ) -> QuantityArray[Length]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[TimeSquared], other: QuantityArray[Acceleration]
    ) -> QuantityArray[Length]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[TimeSquared],
        other: QuantityArray[AngularAcceleration],
    ) -> QuantityArray[AngularDisplacement]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[TimeSquared], other: QuantityArray[AngularJerk]
    ) -> QuantityArray[AngularVelocity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[TimeSquared], other: QuantityArray[Force]
    ) -> QuantityArray[FirstMomentOfMass]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[TimeSquared], other: QuantityArray[Frequency]
    ) -> QuantityArray[Time]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[TimeSquared], other: QuantityArray[HeatFlux]
    ) -> QuantityArray[MassFlowRate]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[TimeSquared], other: QuantityArray[Jerk]
    ) -> QuantityArray[Velocity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[TimeSquared], other: QuantityArray[Proportion]
    ) -> QuantityArray[TimeSquared]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[TimeSquared], other: QuantityArray[Snap]
    ) -> QuantityArray[Acceleration]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[TimeSquared], other: QuantityArray[SpecificEnergy]
    ) -> QuantityArray[Area]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[TimeSquared], other: QuantityArray[SpecificPower]
    ) -> QuantityArray[KinematicViscosity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[TimeSquared], other: QuantityArray[SurfaceTension]
    ) -> QuantityArray[Mass]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[TimeSquared], other: QuantityArray[Time]
    ) -> QuantityArray[TimeCubed]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[TimeSquared], other: QuantityArray[TimeSquared]
    ) -> QuantityArray[TimeFourthPower]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[TimeSquared],
        other: QuantityArray[VelocitySquared],
    ) -> QuantityArray[Area]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Torque], other: QuantityArray[AngularDisplacement]
    ) -> QuantityArray[Energy]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Torque], other: QuantityArray[AngularVelocity]
    ) -> QuantityArray[Power]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Torque], other: QuantityArray[Proportion]
    ) -> QuantityArray[Torque]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Torque], other: QuantityArray[Time]
    ) -> QuantityArray[AngularMomentum]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Velocity], other: QuantityArray[Acceleration]
    ) -> QuantityArray[SpecificPower]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Velocity], other: QuantityArray[AngularVelocity]
    ) -> QuantityArray[Acceleration]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Velocity], other: QuantityArray[Area]
    ) -> QuantityArray[VolumetricFlowRate]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Velocity], other: QuantityArray[DynamicViscosity]
    ) -> QuantityArray[SurfaceTension]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Velocity], other: QuantityArray[EnergyDensity]
    ) -> QuantityArray[HeatFlux]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Velocity], other: QuantityArray[Force]
    ) -> QuantityArray[Power]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Velocity], other: QuantityArray[Frequency]
    ) -> QuantityArray[Acceleration]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Velocity], other: QuantityArray[Impulse]
    ) -> QuantityArray[Energy]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Velocity], other: QuantityArray[Inductance]
    ) -> QuantityArray[ElectricalResistivity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Velocity], other: QuantityArray[Length]
    ) -> QuantityArray[KinematicViscosity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Velocity],
        other: QuantityArray[LinearChargeDensity],
    ) -> QuantityArray[Current]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Velocity],
        other: QuantityArray[MagneticFluxDensity],
    ) -> QuantityArray[ElectricFieldStrength]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Velocity], other: QuantityArray[Mass]
    ) -> QuantityArray[Momentum]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Velocity], other: QuantityArray[MassFlowRate]
    ) -> QuantityArray[Force]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Velocity], other: QuantityArray[Momentum]
    ) -> QuantityArray[Energy]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Velocity], other: QuantityArray[Permeability]
    ) -> QuantityArray[Resistance]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Velocity], other: QuantityArray[Permittivity]
    ) -> QuantityArray[Conductance]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Velocity], other: QuantityArray[Pressure]
    ) -> QuantityArray[HeatFlux]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Velocity], other: QuantityArray[Proportion]
    ) -> QuantityArray[Velocity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Velocity],
        other: QuantityArray[SurfaceChargeDensity],
    ) -> QuantityArray[MagneticFieldStrength]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Velocity],
        other: QuantityArray[TemperatureGradient],
    ) -> QuantityArray[HeatingRate]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Velocity], other: QuantityArray[Time]
    ) -> QuantityArray[Length]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Velocity], other: QuantityArray[Velocity]
    ) -> QuantityArray[VelocitySquared]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Velocity],
        other: QuantityArray[VolumeChargeDensity],
    ) -> QuantityArray[CurrentDensity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[VelocitySquared], other: QuantityArray[Density]
    ) -> QuantityArray[Pressure]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[VelocitySquared], other: QuantityArray[Frequency]
    ) -> QuantityArray[SpecificPower]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[VelocitySquared], other: QuantityArray[Mass]
    ) -> QuantityArray[Energy]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[VelocitySquared],
        other: QuantityArray[MassFlowRate],
    ) -> QuantityArray[Power]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[VelocitySquared], other: QuantityArray[MolarMass]
    ) -> QuantityArray[MolarEnergy]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[VelocitySquared], other: QuantityArray[Proportion]
    ) -> QuantityArray[VelocitySquared]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[VelocitySquared],
        other: QuantityArray[ReciprocalTemperature],
    ) -> QuantityArray[SpecificHeatCapacity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[VelocitySquared], other: QuantityArray[Time]
    ) -> QuantityArray[KinematicViscosity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[VelocitySquared],
        other: QuantityArray[TimeSquared],
    ) -> QuantityArray[Area]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Voltage], other: QuantityArray[Capacitance]
    ) -> QuantityArray[Charge]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Voltage], other: QuantityArray[Charge]
    ) -> QuantityArray[Energy]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Voltage], other: QuantityArray[Conductance]
    ) -> QuantityArray[Current]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Voltage], other: QuantityArray[Current]
    ) -> QuantityArray[Power]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Voltage], other: QuantityArray[CurrentDensity]
    ) -> QuantityArray[HeatFlux]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Voltage],
        other: QuantityArray[ElectricalConductivity],
    ) -> QuantityArray[MagneticFieldStrength]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Voltage],
        other: QuantityArray[LinearChargeDensity],
    ) -> QuantityArray[Force]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Voltage], other: QuantityArray[MolarCharge]
    ) -> QuantityArray[MolarEnergy]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Voltage], other: QuantityArray[Permittivity]
    ) -> QuantityArray[LinearChargeDensity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Voltage], other: QuantityArray[Proportion]
    ) -> QuantityArray[Voltage]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Voltage], other: QuantityArray[SpecificCurrent]
    ) -> QuantityArray[SpecificPower]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Voltage],
        other: QuantityArray[SurfaceChargeDensity],
    ) -> QuantityArray[SurfaceTension]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Voltage], other: QuantityArray[Time]
    ) -> QuantityArray[MagneticFlux]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Voltage], other: QuantityArray[Voltage]
    ) -> QuantityArray[VoltageSquared]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[VoltageSquared], other: QuantityArray[Capacitance]
    ) -> QuantityArray[Energy]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[VoltageSquared], other: QuantityArray[Conductance]
    ) -> QuantityArray[Power]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[VoltageSquared],
        other: QuantityArray[Permittivity],
    ) -> QuantityArray[Force]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[VoltageSquared], other: QuantityArray[Proportion]
    ) -> QuantityArray[VoltageSquared]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Volume],
        other: QuantityArray[ActivityConcentration],
    ) -> QuantityArray[Activity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Volume], other: QuantityArray[Density]
    ) -> QuantityArray[Mass]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Volume], other: QuantityArray[EnergyDensity]
    ) -> QuantityArray[Energy]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Volume], other: QuantityArray[EntitiesPerAmount]
    ) -> QuantityArray[MolarVolume]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Volume], other: QuantityArray[Frequency]
    ) -> QuantityArray[VolumetricFlowRate]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Volume], other: QuantityArray[MolarConcentration]
    ) -> QuantityArray[AmountOfSubstance]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Volume], other: QuantityArray[Pressure]
    ) -> QuantityArray[Energy]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Volume], other: QuantityArray[Proportion]
    ) -> QuantityArray[Volume]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Volume], other: QuantityArray[SurfaceActivity]
    ) -> QuantityArray[Velocity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Volume], other: QuantityArray[VolumeChargeDensity]
    ) -> QuantityArray[Charge]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[VolumeChargeDensity], other: QuantityArray[Area]
    ) -> QuantityArray[LinearChargeDensity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[VolumeChargeDensity],
        other: QuantityArray[ElectricalResistivity],
    ) -> QuantityArray[MagneticFluxDensity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[VolumeChargeDensity],
        other: QuantityArray[KinematicViscosity],
    ) -> QuantityArray[MagneticFieldStrength]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[VolumeChargeDensity], other: QuantityArray[Length]
    ) -> QuantityArray[SurfaceChargeDensity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[VolumeChargeDensity],
        other: QuantityArray[MagneticFlux],
    ) -> QuantityArray[DynamicViscosity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[VolumeChargeDensity],
        other: QuantityArray[MolarVolume],
    ) -> QuantityArray[MolarCharge]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[VolumeChargeDensity],
        other: QuantityArray[Proportion],
    ) -> QuantityArray[VolumeChargeDensity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[VolumeChargeDensity],
        other: QuantityArray[Velocity],
    ) -> QuantityArray[CurrentDensity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[VolumeChargeDensity], other: QuantityArray[Volume]
    ) -> QuantityArray[Charge]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[VolumeChargeDensity],
        other: QuantityArray[VolumetricFlowRate],
    ) -> QuantityArray[Current]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[VolumetricFlowRate], other: QuantityArray[Density]
    ) -> QuantityArray[MassFlowRate]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[VolumetricFlowRate],
        other: QuantityArray[DynamicViscosity],
    ) -> QuantityArray[Energy]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[VolumetricFlowRate],
        other: QuantityArray[EnergyDensity],
    ) -> QuantityArray[Power]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[VolumetricFlowRate],
        other: QuantityArray[MolarConcentration],
    ) -> QuantityArray[MolarFlowRate]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[VolumetricFlowRate],
        other: QuantityArray[Pressure],
    ) -> QuantityArray[Power]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[VolumetricFlowRate],
        other: QuantityArray[Proportion],
    ) -> QuantityArray[VolumetricFlowRate]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[VolumetricFlowRate],
        other: QuantityArray[SurfaceActivity],
    ) -> QuantityArray[Acceleration]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[VolumetricFlowRate], other: QuantityArray[Time]
    ) -> QuantityArray[Volume]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[VolumetricFlowRate],
        other: QuantityArray[VolumeChargeDensity],
    ) -> QuantityArray[Current]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[AbsorbedDose], other: Proportion
    ) -> QuantityArray[AbsorbedDose]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[AbsorbedDoseRate], other: Proportion
    ) -> QuantityArray[AbsorbedDoseRate]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[AbsorbedDoseRate], other: Time
    ) -> QuantityArray[AbsorbedDose]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Acceleration], other: DynamicViscosity
    ) -> QuantityArray[HeatFlux]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Acceleration], other: FirstMomentOfMass
    ) -> QuantityArray[Energy]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Acceleration], other: Frequency
    ) -> QuantityArray[Jerk]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Acceleration], other: Impulse
    ) -> QuantityArray[Power]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Acceleration], other: Length
    ) -> QuantityArray[SpecificEnergy]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Acceleration], other: Mass
    ) -> QuantityArray[Force]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Acceleration], other: Momentum
    ) -> QuantityArray[Power]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Acceleration], other: Proportion
    ) -> QuantityArray[Acceleration]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Acceleration], other: Time
    ) -> QuantityArray[Velocity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Acceleration], other: TimeSquared
    ) -> QuantityArray[Length]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Acceleration], other: Velocity
    ) -> QuantityArray[SpecificPower]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Activity], other: Proportion
    ) -> QuantityArray[Activity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[ActivityConcentration], other: Length
    ) -> QuantityArray[SurfaceActivity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[ActivityConcentration], other: Proportion
    ) -> QuantityArray[ActivityConcentration]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[ActivityConcentration], other: Volume
    ) -> QuantityArray[Activity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[AmountOfSubstance], other: EntitiesPerAmount
    ) -> NDArray[np.float64]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[AmountOfSubstance], other: Frequency
    ) -> QuantityArray[MolarFlowRate]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[AmountOfSubstance], other: MolarCharge
    ) -> QuantityArray[Charge]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[AmountOfSubstance], other: MolarEnergy
    ) -> QuantityArray[Energy]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[AmountOfSubstance], other: MolarEntropy
    ) -> QuantityArray[Entropy]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[AmountOfSubstance], other: MolarHeatCapacity
    ) -> QuantityArray[HeatCapacity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[AmountOfSubstance], other: MolarMass
    ) -> QuantityArray[Mass]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[AmountOfSubstance], other: MolarVolume
    ) -> QuantityArray[Volume]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[AmountOfSubstance], other: Proportion
    ) -> QuantityArray[AmountOfSubstance]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[AngularAcceleration], other: AngularDisplacement
    ) -> QuantityArray[AngularVelocitySquared]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[AngularAcceleration], other: AngularMomentum
    ) -> QuantityArray[Power]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[AngularAcceleration], other: Frequency
    ) -> QuantityArray[AngularJerk]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[AngularAcceleration], other: Length
    ) -> QuantityArray[Acceleration]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[AngularAcceleration], other: MomentOfInertia
    ) -> QuantityArray[Torque]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[AngularAcceleration], other: Proportion
    ) -> QuantityArray[AngularAcceleration]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[AngularAcceleration], other: Time
    ) -> QuantityArray[AngularVelocity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[AngularAcceleration], other: TimeSquared
    ) -> QuantityArray[AngularDisplacement]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[AngularDisplacement], other: AngularAcceleration
    ) -> QuantityArray[AngularVelocitySquared]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[AngularDisplacement], other: Frequency
    ) -> QuantityArray[AngularVelocity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[AngularDisplacement], other: Length
    ) -> QuantityArray[Length]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[AngularDisplacement], other: Proportion
    ) -> QuantityArray[AngularDisplacement]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[AngularDisplacement], other: Torque
    ) -> QuantityArray[Energy]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[AngularJerk], other: Length
    ) -> QuantityArray[Jerk]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[AngularJerk], other: Proportion
    ) -> QuantityArray[AngularJerk]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[AngularJerk], other: Time
    ) -> QuantityArray[AngularAcceleration]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[AngularJerk], other: TimeCubed
    ) -> QuantityArray[AngularDisplacement]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[AngularJerk], other: TimeSquared
    ) -> QuantityArray[AngularVelocity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[AngularMomentum], other: AngularAcceleration
    ) -> QuantityArray[Power]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[AngularMomentum], other: AngularVelocity
    ) -> QuantityArray[Energy]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[AngularMomentum], other: Frequency
    ) -> QuantityArray[Torque]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[AngularMomentum], other: Proportion
    ) -> QuantityArray[AngularMomentum]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[AngularVelocity], other: AngularMomentum
    ) -> QuantityArray[Energy]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[AngularVelocity], other: AngularVelocity
    ) -> QuantityArray[AngularVelocitySquared]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[AngularVelocity], other: FirstMomentOfMass
    ) -> QuantityArray[Momentum]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[AngularVelocity], other: Frequency
    ) -> QuantityArray[AngularAcceleration]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[AngularVelocity], other: Length
    ) -> QuantityArray[Velocity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[AngularVelocity], other: MomentOfInertia
    ) -> QuantityArray[AngularMomentum]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[AngularVelocity], other: Momentum
    ) -> QuantityArray[Force]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[AngularVelocity], other: Proportion
    ) -> QuantityArray[AngularVelocity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[AngularVelocity], other: Time
    ) -> QuantityArray[AngularDisplacement]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[AngularVelocity], other: Torque
    ) -> QuantityArray[Power]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[AngularVelocity], other: Velocity
    ) -> QuantityArray[Acceleration]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[AngularVelocitySquared], other: Length
    ) -> QuantityArray[Acceleration]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[AngularVelocitySquared], other: MomentOfInertia
    ) -> QuantityArray[Energy]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[AngularVelocitySquared], other: Proportion
    ) -> QuantityArray[AngularVelocitySquared]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[ApparentPower], other: Proportion
    ) -> QuantityArray[ApparentPower]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Area], other: CurrentDensity
    ) -> QuantityArray[Current]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Area], other: ElectricFieldStrengthSquared
    ) -> QuantityArray[VoltageSquared]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Area], other: ElectricFluxDensity
    ) -> QuantityArray[Charge]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Area], other: EnergyDensity
    ) -> QuantityArray[Force]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Area], other: Fluence
    ) -> QuantityArray[Energy]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Area], other: Frequency
    ) -> QuantityArray[KinematicViscosity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Area], other: HeatFlux
    ) -> QuantityArray[Power]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Area], other: Illuminance
    ) -> QuantityArray[LuminousFlux]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Area], other: Length
    ) -> QuantityArray[Volume]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Area], other: Luminance
    ) -> QuantityArray[LuminousIntensity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Area], other: LuminousExposure
    ) -> QuantityArray[LuminousEnergy]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Area], other: MagneticFluxDensity
    ) -> QuantityArray[MagneticFlux]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Area], other: Mass
    ) -> QuantityArray[MomentOfInertia]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Area], other: Pressure
    ) -> QuantityArray[Force]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Area], other: Proportion
    ) -> QuantityArray[Area]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Area], other: ResistancePerLength
    ) -> QuantityArray[ElectricalResistivity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Area], other: SurfaceActivity
    ) -> QuantityArray[Activity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Area], other: SurfaceChargeDensity
    ) -> QuantityArray[Charge]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Area], other: SurfaceTension
    ) -> QuantityArray[Energy]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Area], other: TemperatureGradient
    ) -> QuantityArray[LengthTemperature]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Area], other: Velocity
    ) -> QuantityArray[VolumetricFlowRate]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Area], other: VolumeChargeDensity
    ) -> QuantityArray[LinearChargeDensity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[BaudRate], other: Proportion
    ) -> QuantityArray[BaudRate]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[BaudRate], other: Time
    ) -> NDArray[np.float64]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Capacitance], other: ElectricFieldStrength
    ) -> QuantityArray[LinearChargeDensity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Capacitance], other: ElectricFieldStrengthSquared
    ) -> QuantityArray[SurfaceTension]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Capacitance], other: Frequency
    ) -> QuantityArray[Conductance]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Capacitance], other: Inductance
    ) -> QuantityArray[TimeSquared]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Capacitance], other: Proportion
    ) -> QuantityArray[Capacitance]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Capacitance], other: Resistance
    ) -> QuantityArray[Time]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Capacitance], other: Voltage
    ) -> QuantityArray[Charge]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Capacitance], other: VoltageSquared
    ) -> QuantityArray[Energy]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[CatalyticActivity], other: Proportion
    ) -> QuantityArray[CatalyticActivity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Charge], other: ElectricFieldStrength
    ) -> QuantityArray[Force]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Charge], other: EntitiesPerAmount
    ) -> QuantityArray[MolarCharge]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Charge], other: Frequency
    ) -> QuantityArray[Current]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Charge], other: MagneticFluxDensity
    ) -> QuantityArray[MassFlowRate]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Charge], other: Proportion
    ) -> QuantityArray[Charge]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Charge], other: Resistance
    ) -> QuantityArray[MagneticFlux]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Charge], other: SpecificActivity
    ) -> QuantityArray[SpecificCurrent]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Charge], other: SurfaceActivity
    ) -> QuantityArray[CurrentDensity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Charge], other: Voltage
    ) -> QuantityArray[Energy]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Conductance], other: ElectricFieldStrength
    ) -> QuantityArray[MagneticFieldStrength]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Conductance], other: ElectricFieldStrengthSquared
    ) -> QuantityArray[HeatFlux]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Conductance], other: ElectricalResistivity
    ) -> QuantityArray[Length]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Conductance], other: Inductance
    ) -> QuantityArray[Time]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Conductance], other: MagneticFlux
    ) -> QuantityArray[Charge]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Conductance], other: MagneticFluxDensity
    ) -> QuantityArray[SurfaceChargeDensity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Conductance], other: Power
    ) -> QuantityArray[CurrentSquared]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Conductance], other: Proportion
    ) -> QuantityArray[Conductance]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Conductance], other: Resistance
    ) -> NDArray[np.float64]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Conductance], other: Time
    ) -> QuantityArray[Capacitance]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Conductance], other: Voltage
    ) -> QuantityArray[Current]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Conductance], other: VoltageSquared
    ) -> QuantityArray[Power]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Current], other: Current
    ) -> QuantityArray[CurrentSquared]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Current], other: Inductance
    ) -> QuantityArray[MagneticFlux]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Current], other: MagneticFlux
    ) -> QuantityArray[Energy]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Current], other: MagneticFluxDensity
    ) -> QuantityArray[SurfaceTension]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Current], other: Proportion
    ) -> QuantityArray[Current]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Current], other: Resistance
    ) -> QuantityArray[Voltage]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Current], other: ResistancePerLength
    ) -> QuantityArray[ElectricFieldStrength]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Current], other: Time
    ) -> QuantityArray[Charge]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Current], other: Voltage
    ) -> QuantityArray[Power]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[CurrentDensity], other: Area
    ) -> QuantityArray[Current]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[CurrentDensity], other: ElectricalResistivity
    ) -> QuantityArray[ElectricFieldStrength]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[CurrentDensity], other: Inductance
    ) -> QuantityArray[MagneticFluxDensity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[CurrentDensity], other: Length
    ) -> QuantityArray[MagneticFieldStrength]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[CurrentDensity], other: MagneticFlux
    ) -> QuantityArray[SurfaceTension]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[CurrentDensity], other: Proportion
    ) -> QuantityArray[CurrentDensity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[CurrentDensity], other: Time
    ) -> QuantityArray[SurfaceChargeDensity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[CurrentDensity], other: Voltage
    ) -> QuantityArray[HeatFlux]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[CurrentSquared], other: Inductance
    ) -> QuantityArray[Energy]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[CurrentSquared], other: Permeability
    ) -> QuantityArray[Force]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[CurrentSquared], other: Proportion
    ) -> QuantityArray[CurrentSquared]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[CurrentSquared], other: Resistance
    ) -> QuantityArray[Power]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Data], other: Frequency
    ) -> QuantityArray[DataRate]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Data], other: Proportion
    ) -> QuantityArray[Data]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[DataRate], other: Proportion
    ) -> QuantityArray[DataRate]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[DataRate], other: Time
    ) -> QuantityArray[Data]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Density], other: KinematicViscosity
    ) -> QuantityArray[DynamicViscosity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Density], other: Molality
    ) -> QuantityArray[MolarConcentration]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Density], other: MolarVolume
    ) -> QuantityArray[MolarMass]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Density], other: Proportion
    ) -> QuantityArray[Density]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Density], other: SpecificActivity
    ) -> QuantityArray[ActivityConcentration]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Density], other: SpecificCharge
    ) -> QuantityArray[VolumeChargeDensity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Density], other: SpecificEnergy
    ) -> QuantityArray[EnergyDensity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Density], other: VelocitySquared
    ) -> QuantityArray[Pressure]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Density], other: Volume
    ) -> QuantityArray[Mass]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Density], other: VolumetricFlowRate
    ) -> QuantityArray[MassFlowRate]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[DynamicViscosity], other: Acceleration
    ) -> QuantityArray[HeatFlux]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[DynamicViscosity], other: Frequency
    ) -> QuantityArray[Stress]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[DynamicViscosity], other: KinematicViscosity
    ) -> QuantityArray[Force]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[DynamicViscosity], other: Length
    ) -> QuantityArray[MassFlowRate]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[DynamicViscosity], other: Proportion
    ) -> QuantityArray[DynamicViscosity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[DynamicViscosity], other: SpecificCharge
    ) -> QuantityArray[MagneticFieldStrength]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[DynamicViscosity], other: SpecificHeatCapacity
    ) -> QuantityArray[ThermalConductivity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[DynamicViscosity], other: Velocity
    ) -> QuantityArray[SurfaceTension]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[DynamicViscosity], other: VolumetricFlowRate
    ) -> QuantityArray[Energy]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[ElectricFieldStrength], other: Capacitance
    ) -> QuantityArray[LinearChargeDensity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[ElectricFieldStrength], other: Charge
    ) -> QuantityArray[Force]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[ElectricFieldStrength], other: Conductance
    ) -> QuantityArray[MagneticFieldStrength]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[ElectricFieldStrength],
        other: ElectricFieldStrength,
    ) -> QuantityArray[ElectricFieldStrengthSquared]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[ElectricFieldStrength], other: ElectricFluxDensity
    ) -> QuantityArray[EnergyDensity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[ElectricFieldStrength],
        other: ElectricalConductivity,
    ) -> QuantityArray[CurrentDensity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[ElectricFieldStrength], other: Length
    ) -> QuantityArray[Voltage]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[ElectricFieldStrength], other: LinearChargeDensity
    ) -> QuantityArray[SurfaceTension]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[ElectricFieldStrength],
        other: MagneticFieldStrength,
    ) -> QuantityArray[HeatFlux]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[ElectricFieldStrength], other: Permittivity
    ) -> QuantityArray[ElectricFluxDensity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[ElectricFieldStrength], other: Proportion
    ) -> QuantityArray[ElectricFieldStrength]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[ElectricFieldStrength], other: SpecificCharge
    ) -> QuantityArray[Acceleration]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[ElectricFieldStrength], other: SpecificCurrent
    ) -> QuantityArray[Jerk]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[ElectricFieldStrengthSquared], other: Area
    ) -> QuantityArray[VoltageSquared]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[ElectricFieldStrengthSquared], other: Capacitance
    ) -> QuantityArray[SurfaceTension]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[ElectricFieldStrengthSquared], other: Conductance
    ) -> QuantityArray[HeatFlux]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[ElectricFieldStrengthSquared], other: Permittivity
    ) -> QuantityArray[EnergyDensity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[ElectricFieldStrengthSquared], other: Proportion
    ) -> QuantityArray[ElectricFieldStrengthSquared]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[ElectricFluxDensity], other: Area
    ) -> QuantityArray[Charge]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[ElectricFluxDensity], other: ElectricFieldStrength
    ) -> QuantityArray[EnergyDensity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[ElectricFluxDensity], other: Proportion
    ) -> QuantityArray[ElectricFluxDensity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[ElectricalConductivity],
        other: ElectricFieldStrength,
    ) -> QuantityArray[CurrentDensity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[ElectricalConductivity],
        other: ElectricalResistivity,
    ) -> NDArray[np.float64]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[ElectricalConductivity], other: Length
    ) -> QuantityArray[Conductance]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[ElectricalConductivity], other: MagneticFlux
    ) -> QuantityArray[LinearChargeDensity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[ElectricalConductivity],
        other: MagneticFluxDensity,
    ) -> QuantityArray[VolumeChargeDensity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[ElectricalConductivity], other: Proportion
    ) -> QuantityArray[ElectricalConductivity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[ElectricalConductivity], other: Time
    ) -> QuantityArray[Permittivity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[ElectricalConductivity], other: Voltage
    ) -> QuantityArray[MagneticFieldStrength]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[ElectricalResistivity], other: Conductance
    ) -> QuantityArray[Length]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[ElectricalResistivity], other: CurrentDensity
    ) -> QuantityArray[ElectricFieldStrength]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[ElectricalResistivity],
        other: ElectricalConductivity,
    ) -> NDArray[np.float64]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[ElectricalResistivity], other: LinearChargeDensity
    ) -> QuantityArray[MagneticFlux]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[ElectricalResistivity],
        other: MagneticFieldStrength,
    ) -> QuantityArray[Voltage]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[ElectricalResistivity], other: Permittivity
    ) -> QuantityArray[Time]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[ElectricalResistivity], other: Proportion
    ) -> QuantityArray[ElectricalResistivity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[ElectricalResistivity], other: VolumeChargeDensity
    ) -> QuantityArray[MagneticFluxDensity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Energy], other: EntitiesPerAmount
    ) -> QuantityArray[MolarEnergy]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Energy], other: Frequency
    ) -> QuantityArray[Power]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Energy], other: LuminousEfficacy
    ) -> QuantityArray[LuminousEnergy]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Energy], other: Proportion
    ) -> QuantityArray[Energy]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Energy], other: ReciprocalTemperature
    ) -> QuantityArray[HeatCapacity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Energy], other: SpecificActivity
    ) -> QuantityArray[SpecificPower]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Energy], other: SurfaceActivity
    ) -> QuantityArray[HeatFlux]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[EnergyDensity], other: Area
    ) -> QuantityArray[Force]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[EnergyDensity], other: Length
    ) -> QuantityArray[SurfaceTension]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[EnergyDensity], other: MolarVolume
    ) -> QuantityArray[MolarEnergy]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[EnergyDensity], other: Proportion
    ) -> QuantityArray[EnergyDensity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[EnergyDensity], other: Time
    ) -> QuantityArray[DynamicViscosity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[EnergyDensity], other: Velocity
    ) -> QuantityArray[HeatFlux]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[EnergyDensity], other: Volume
    ) -> QuantityArray[Energy]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[EnergyDensity], other: VolumetricFlowRate
    ) -> QuantityArray[Power]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[EntitiesPerAmount], other: AmountOfSubstance
    ) -> NDArray[np.float64]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[EntitiesPerAmount], other: Charge
    ) -> QuantityArray[MolarCharge]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[EntitiesPerAmount], other: Energy
    ) -> QuantityArray[MolarEnergy]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[EntitiesPerAmount], other: Entropy
    ) -> QuantityArray[MolarEntropy]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[EntitiesPerAmount], other: HeatCapacity
    ) -> QuantityArray[MolarHeatCapacity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[EntitiesPerAmount], other: Mass
    ) -> QuantityArray[MolarMass]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[EntitiesPerAmount], other: MolarFlowRate
    ) -> QuantityArray[Frequency]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[EntitiesPerAmount], other: Proportion
    ) -> QuantityArray[EntitiesPerAmount]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[EntitiesPerAmount], other: Volume
    ) -> QuantityArray[MolarVolume]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Entropy], other: EntitiesPerAmount
    ) -> QuantityArray[MolarEntropy]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Entropy], other: Proportion
    ) -> QuantityArray[Entropy]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[EquivalentDose], other: Proportion
    ) -> QuantityArray[EquivalentDose]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[EquivalentDoseRate], other: Proportion
    ) -> QuantityArray[EquivalentDoseRate]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[EquivalentDoseRate], other: Time
    ) -> QuantityArray[EquivalentDose]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Exposure], other: Proportion
    ) -> QuantityArray[Exposure]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[ExposureRate], other: Proportion
    ) -> QuantityArray[ExposureRate]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[ExposureRate], other: Time
    ) -> QuantityArray[Exposure]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[FirstMomentOfMass], other: Acceleration
    ) -> QuantityArray[Energy]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[FirstMomentOfMass], other: AngularVelocity
    ) -> QuantityArray[Momentum]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[FirstMomentOfMass], other: Jerk
    ) -> QuantityArray[Power]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[FirstMomentOfMass], other: Length
    ) -> QuantityArray[MomentOfInertia]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[FirstMomentOfMass], other: Proportion
    ) -> QuantityArray[FirstMomentOfMass]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[FirstMomentOfMass], other: SpecificActivity
    ) -> QuantityArray[Velocity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[FirstMomentOfMass], other: SurfaceActivity
    ) -> QuantityArray[DynamicViscosity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Fluence], other: Area
    ) -> QuantityArray[Energy]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Fluence], other: Proportion
    ) -> QuantityArray[Fluence]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Force], other: Length
    ) -> QuantityArray[Energy]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Force], other: Proportion
    ) -> QuantityArray[Force]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Force], other: SpecificActivity
    ) -> QuantityArray[Jerk]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Force], other: Time
    ) -> QuantityArray[Impulse]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Force], other: TimeSquared
    ) -> QuantityArray[FirstMomentOfMass]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Force], other: Velocity
    ) -> QuantityArray[Power]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Frequency], other: Acceleration
    ) -> QuantityArray[Jerk]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Frequency], other: AmountOfSubstance
    ) -> QuantityArray[MolarFlowRate]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Frequency], other: AngularAcceleration
    ) -> QuantityArray[AngularJerk]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Frequency], other: AngularDisplacement
    ) -> QuantityArray[AngularVelocity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Frequency], other: AngularMomentum
    ) -> QuantityArray[Torque]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Frequency], other: AngularVelocity
    ) -> QuantityArray[AngularAcceleration]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Frequency], other: Area
    ) -> QuantityArray[KinematicViscosity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Frequency], other: Capacitance
    ) -> QuantityArray[Conductance]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Frequency], other: Charge
    ) -> QuantityArray[Current]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Frequency], other: Data
    ) -> QuantityArray[DataRate]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Frequency], other: DynamicViscosity
    ) -> QuantityArray[Stress]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Frequency], other: Energy
    ) -> QuantityArray[Power]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Frequency], other: Impulse
    ) -> QuantityArray[Force]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Frequency], other: Inductance
    ) -> QuantityArray[Resistance]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Frequency], other: Jerk
    ) -> QuantityArray[Snap]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Frequency], other: Length
    ) -> QuantityArray[Velocity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Frequency], other: LinearChargeDensity
    ) -> QuantityArray[MagneticFieldStrength]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Frequency], other: LuminousEnergy
    ) -> QuantityArray[LuminousFlux]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Frequency], other: LuminousExposure
    ) -> QuantityArray[Illuminance]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Frequency], other: MagneticFlux
    ) -> QuantityArray[Voltage]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Frequency], other: Mass
    ) -> QuantityArray[MassFlowRate]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Frequency], other: MassFlowRate
    ) -> QuantityArray[SurfaceTension]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Frequency], other: Momentum
    ) -> QuantityArray[Force]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Frequency], other: Permeability
    ) -> QuantityArray[ResistancePerLength]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Frequency], other: Permittivity
    ) -> QuantityArray[ElectricalConductivity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Frequency], other: Proportion
    ) -> QuantityArray[Frequency]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Frequency], other: SpecificCharge
    ) -> QuantityArray[SpecificCurrent]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Frequency], other: SpecificEnergy
    ) -> QuantityArray[SpecificPower]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Frequency], other: SurfaceChargeDensity
    ) -> QuantityArray[CurrentDensity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Frequency], other: SurfaceTension
    ) -> QuantityArray[HeatFlux]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Frequency], other: TemperatureDelta
    ) -> QuantityArray[HeatingRate]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Frequency], other: Time
    ) -> NDArray[np.float64]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Frequency], other: TimeCubed
    ) -> QuantityArray[TimeSquared]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Frequency], other: TimeFourthPower
    ) -> QuantityArray[TimeCubed]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Frequency], other: TimeSquared
    ) -> QuantityArray[Time]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Frequency], other: Velocity
    ) -> QuantityArray[Acceleration]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Frequency], other: VelocitySquared
    ) -> QuantityArray[SpecificPower]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Frequency], other: Volume
    ) -> QuantityArray[VolumetricFlowRate]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[HeatCapacity], other: EntitiesPerAmount
    ) -> QuantityArray[MolarHeatCapacity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[HeatCapacity], other: HeatingRate
    ) -> QuantityArray[Power]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[HeatCapacity], other: Proportion
    ) -> QuantityArray[HeatCapacity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[HeatCapacity], other: TemperatureDelta
    ) -> QuantityArray[Energy]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[HeatCapacity], other: TemperatureGradient
    ) -> QuantityArray[Force]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[HeatFlux], other: Area
    ) -> QuantityArray[Power]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[HeatFlux], other: LuminousEfficacy
    ) -> QuantityArray[Illuminance]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[HeatFlux], other: Proportion
    ) -> QuantityArray[HeatFlux]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[HeatFlux], other: Resistance
    ) -> QuantityArray[ElectricFieldStrengthSquared]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[HeatFlux], other: Time
    ) -> QuantityArray[Fluence]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[HeatFlux], other: TimeCubed
    ) -> QuantityArray[Mass]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[HeatFlux], other: TimeSquared
    ) -> QuantityArray[MassFlowRate]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[HeatingRate], other: HeatCapacity
    ) -> QuantityArray[Power]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[HeatingRate], other: Proportion
    ) -> QuantityArray[HeatingRate]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[HeatingRate], other: ReciprocalTemperature
    ) -> QuantityArray[Frequency]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[HeatingRate], other: SpecificHeatCapacity
    ) -> QuantityArray[SpecificPower]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[HeatingRate], other: Time
    ) -> QuantityArray[TemperatureDelta]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Illuminance], other: Area
    ) -> QuantityArray[LuminousFlux]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Illuminance], other: Proportion
    ) -> QuantityArray[Illuminance]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Illuminance], other: Time
    ) -> QuantityArray[LuminousExposure]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Impedance], other: Proportion
    ) -> QuantityArray[Impedance]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Impulse], other: Acceleration
    ) -> QuantityArray[Power]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Impulse], other: Frequency
    ) -> QuantityArray[Force]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Impulse], other: Proportion
    ) -> QuantityArray[Impulse]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Impulse], other: SpecificActivity
    ) -> QuantityArray[Acceleration]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Impulse], other: Time
    ) -> QuantityArray[FirstMomentOfMass]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Impulse], other: Velocity
    ) -> QuantityArray[Energy]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Inductance], other: Capacitance
    ) -> QuantityArray[TimeSquared]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Inductance], other: Conductance
    ) -> QuantityArray[Time]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Inductance], other: Current
    ) -> QuantityArray[MagneticFlux]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Inductance], other: CurrentDensity
    ) -> QuantityArray[MagneticFluxDensity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Inductance], other: CurrentSquared
    ) -> QuantityArray[Energy]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Inductance], other: Frequency
    ) -> QuantityArray[Resistance]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Inductance], other: Proportion
    ) -> QuantityArray[Inductance]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Inductance], other: Velocity
    ) -> QuantityArray[ElectricalResistivity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Jerk], other: FirstMomentOfMass
    ) -> QuantityArray[Power]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Jerk], other: Frequency
    ) -> QuantityArray[Snap]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Jerk], other: Length
    ) -> QuantityArray[SpecificPower]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Jerk], other: Proportion
    ) -> QuantityArray[Jerk]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Jerk], other: Time
    ) -> QuantityArray[Acceleration]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Jerk], other: TimeCubed
    ) -> QuantityArray[Length]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Jerk], other: TimeSquared
    ) -> QuantityArray[Velocity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[KinematicViscosity], other: Density
    ) -> QuantityArray[DynamicViscosity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[KinematicViscosity], other: DynamicViscosity
    ) -> QuantityArray[Force]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[KinematicViscosity], other: Length
    ) -> QuantityArray[VolumetricFlowRate]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[KinematicViscosity], other: LuminousExposure
    ) -> QuantityArray[LuminousFlux]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[KinematicViscosity], other: MagneticFluxDensity
    ) -> QuantityArray[Voltage]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[KinematicViscosity], other: MassFlowRate
    ) -> QuantityArray[Energy]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[KinematicViscosity], other: Permeability
    ) -> QuantityArray[ElectricalResistivity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[KinematicViscosity], other: Proportion
    ) -> QuantityArray[KinematicViscosity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[KinematicViscosity], other: SurfaceChargeDensity
    ) -> QuantityArray[Current]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[KinematicViscosity], other: SurfaceTension
    ) -> QuantityArray[Power]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[KinematicViscosity], other: Time
    ) -> QuantityArray[Area]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[KinematicViscosity], other: VolumeChargeDensity
    ) -> QuantityArray[MagneticFieldStrength]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Length], other: Acceleration
    ) -> QuantityArray[SpecificEnergy]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Length], other: ActivityConcentration
    ) -> QuantityArray[SurfaceActivity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Length], other: AngularAcceleration
    ) -> QuantityArray[Acceleration]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Length], other: AngularDisplacement
    ) -> QuantityArray[Length]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Length], other: AngularJerk
    ) -> QuantityArray[Jerk]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Length], other: AngularVelocity
    ) -> QuantityArray[Velocity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Length], other: AngularVelocitySquared
    ) -> QuantityArray[Acceleration]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Length], other: Area
    ) -> QuantityArray[Volume]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Length], other: CurrentDensity
    ) -> QuantityArray[MagneticFieldStrength]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Length], other: DynamicViscosity
    ) -> QuantityArray[MassFlowRate]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Length], other: ElectricFieldStrength
    ) -> QuantityArray[Voltage]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Length], other: ElectricalConductivity
    ) -> QuantityArray[Conductance]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Length], other: EnergyDensity
    ) -> QuantityArray[SurfaceTension]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Length], other: FirstMomentOfMass
    ) -> QuantityArray[MomentOfInertia]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Length], other: Force
    ) -> QuantityArray[Energy]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Length], other: Frequency
    ) -> QuantityArray[Velocity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Length], other: Jerk
    ) -> QuantityArray[SpecificPower]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Length], other: KinematicViscosity
    ) -> QuantityArray[VolumetricFlowRate]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Length], other: Length
    ) -> QuantityArray[Area]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Length], other: LinearChargeDensity
    ) -> QuantityArray[Charge]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Length], other: MagneticFieldStrength
    ) -> QuantityArray[Current]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Length], other: Mass
    ) -> QuantityArray[FirstMomentOfMass]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Length], other: Permeability
    ) -> QuantityArray[Inductance]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Length], other: Permittivity
    ) -> QuantityArray[Capacitance]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Length], other: Pressure
    ) -> QuantityArray[SurfaceTension]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Length], other: Proportion
    ) -> QuantityArray[Length]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Length], other: Resistance
    ) -> QuantityArray[ElectricalResistivity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Length], other: ResistancePerLength
    ) -> QuantityArray[Resistance]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Length], other: SurfaceChargeDensity
    ) -> QuantityArray[LinearChargeDensity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Length], other: SurfaceTension
    ) -> QuantityArray[Force]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Length], other: TemperatureDelta
    ) -> QuantityArray[LengthTemperature]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Length], other: TemperatureGradient
    ) -> QuantityArray[TemperatureDelta]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Length], other: Velocity
    ) -> QuantityArray[KinematicViscosity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Length], other: VolumeChargeDensity
    ) -> QuantityArray[SurfaceChargeDensity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[LengthTemperature], other: Proportion
    ) -> QuantityArray[LengthTemperature]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[LengthTemperature], other: ReciprocalTemperature
    ) -> QuantityArray[Length]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[LengthTemperature], other: ThermalConductivity
    ) -> QuantityArray[Power]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[LinearChargeDensity], other: ElectricFieldStrength
    ) -> QuantityArray[SurfaceTension]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[LinearChargeDensity], other: ElectricalResistivity
    ) -> QuantityArray[MagneticFlux]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[LinearChargeDensity], other: Frequency
    ) -> QuantityArray[MagneticFieldStrength]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[LinearChargeDensity], other: Length
    ) -> QuantityArray[Charge]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[LinearChargeDensity], other: MagneticFluxDensity
    ) -> QuantityArray[DynamicViscosity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[LinearChargeDensity], other: Proportion
    ) -> QuantityArray[LinearChargeDensity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[LinearChargeDensity], other: ResistancePerLength
    ) -> QuantityArray[MagneticFluxDensity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[LinearChargeDensity], other: Velocity
    ) -> QuantityArray[Current]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[LinearChargeDensity], other: Voltage
    ) -> QuantityArray[Force]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Luminance], other: Area
    ) -> QuantityArray[LuminousIntensity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Luminance], other: Proportion
    ) -> QuantityArray[Luminance]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Luminance], other: SolidAngle
    ) -> QuantityArray[Illuminance]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[LuminousEfficacy], other: Energy
    ) -> QuantityArray[LuminousEnergy]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[LuminousEfficacy], other: HeatFlux
    ) -> QuantityArray[Illuminance]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[LuminousEfficacy], other: Power
    ) -> QuantityArray[LuminousFlux]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[LuminousEfficacy], other: Proportion
    ) -> QuantityArray[LuminousEfficacy]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[LuminousEfficacy], other: SurfaceTension
    ) -> QuantityArray[LuminousExposure]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[LuminousEnergy], other: Frequency
    ) -> QuantityArray[LuminousFlux]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[LuminousEnergy], other: Proportion
    ) -> QuantityArray[LuminousEnergy]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[LuminousEnergy], other: SurfaceActivity
    ) -> QuantityArray[Illuminance]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[LuminousExposure], other: Area
    ) -> QuantityArray[LuminousEnergy]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[LuminousExposure], other: Frequency
    ) -> QuantityArray[Illuminance]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[LuminousExposure], other: KinematicViscosity
    ) -> QuantityArray[LuminousFlux]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[LuminousExposure], other: Proportion
    ) -> QuantityArray[LuminousExposure]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[LuminousFlux], other: Proportion
    ) -> QuantityArray[LuminousFlux]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[LuminousFlux], other: Time
    ) -> QuantityArray[LuminousEnergy]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[LuminousIntensity], other: Proportion
    ) -> QuantityArray[LuminousIntensity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[LuminousIntensity], other: SolidAngle
    ) -> QuantityArray[LuminousFlux]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[MagneticFieldStrength],
        other: ElectricFieldStrength,
    ) -> QuantityArray[HeatFlux]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[MagneticFieldStrength],
        other: ElectricalResistivity,
    ) -> QuantityArray[Voltage]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[MagneticFieldStrength], other: Length
    ) -> QuantityArray[Current]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[MagneticFieldStrength], other: MagneticFlux
    ) -> QuantityArray[Force]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[MagneticFieldStrength], other: MagneticFluxDensity
    ) -> QuantityArray[EnergyDensity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[MagneticFieldStrength], other: Permeability
    ) -> QuantityArray[MagneticFluxDensity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[MagneticFieldStrength], other: Proportion
    ) -> QuantityArray[MagneticFieldStrength]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[MagneticFieldStrength], other: Resistance
    ) -> QuantityArray[ElectricFieldStrength]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[MagneticFieldStrength], other: Time
    ) -> QuantityArray[LinearChargeDensity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[MagneticFlux], other: Conductance
    ) -> QuantityArray[Charge]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[MagneticFlux], other: Current
    ) -> QuantityArray[Energy]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[MagneticFlux], other: CurrentDensity
    ) -> QuantityArray[SurfaceTension]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[MagneticFlux], other: ElectricalConductivity
    ) -> QuantityArray[LinearChargeDensity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[MagneticFlux], other: Frequency
    ) -> QuantityArray[Voltage]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[MagneticFlux], other: MagneticFieldStrength
    ) -> QuantityArray[Force]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[MagneticFlux], other: Proportion
    ) -> QuantityArray[MagneticFlux]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[MagneticFlux], other: SpecificCharge
    ) -> QuantityArray[KinematicViscosity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[MagneticFlux], other: SurfaceChargeDensity
    ) -> QuantityArray[MassFlowRate]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[MagneticFlux], other: VolumeChargeDensity
    ) -> QuantityArray[DynamicViscosity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[MagneticFluxDensity], other: Area
    ) -> QuantityArray[MagneticFlux]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[MagneticFluxDensity], other: Charge
    ) -> QuantityArray[MassFlowRate]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[MagneticFluxDensity], other: Conductance
    ) -> QuantityArray[SurfaceChargeDensity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[MagneticFluxDensity], other: Current
    ) -> QuantityArray[SurfaceTension]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[MagneticFluxDensity],
        other: ElectricalConductivity,
    ) -> QuantityArray[VolumeChargeDensity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[MagneticFluxDensity], other: KinematicViscosity
    ) -> QuantityArray[Voltage]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[MagneticFluxDensity], other: LinearChargeDensity
    ) -> QuantityArray[DynamicViscosity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[MagneticFluxDensity], other: MagneticFieldStrength
    ) -> QuantityArray[EnergyDensity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[MagneticFluxDensity], other: Proportion
    ) -> QuantityArray[MagneticFluxDensity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[MagneticFluxDensity], other: SpecificCharge
    ) -> QuantityArray[Frequency]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[MagneticFluxDensity], other: Velocity
    ) -> QuantityArray[ElectricFieldStrength]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Magnetization], other: Proportion
    ) -> QuantityArray[Magnetization]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Mass], other: Acceleration
    ) -> QuantityArray[Force]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Mass], other: Area
    ) -> QuantityArray[MomentOfInertia]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Mass], other: EntitiesPerAmount
    ) -> QuantityArray[MolarMass]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Mass], other: Frequency
    ) -> QuantityArray[MassFlowRate]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Mass], other: Length
    ) -> QuantityArray[FirstMomentOfMass]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Mass], other: Molality
    ) -> QuantityArray[AmountOfSubstance]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Mass], other: Proportion
    ) -> QuantityArray[Mass]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Mass], other: SpecificActivity
    ) -> QuantityArray[Activity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Mass], other: SpecificCharge
    ) -> QuantityArray[Charge]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Mass], other: SpecificCurrent
    ) -> QuantityArray[Current]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Mass], other: SpecificEnergy
    ) -> QuantityArray[Energy]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Mass], other: SpecificEntropy
    ) -> QuantityArray[Entropy]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Mass], other: SpecificHeatCapacity
    ) -> QuantityArray[HeatCapacity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Mass], other: SpecificPower
    ) -> QuantityArray[Power]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Mass], other: Velocity
    ) -> QuantityArray[Momentum]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Mass], other: VelocitySquared
    ) -> QuantityArray[Energy]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[MassFlowRate], other: Frequency
    ) -> QuantityArray[SurfaceTension]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[MassFlowRate], other: KinematicViscosity
    ) -> QuantityArray[Energy]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[MassFlowRate], other: Molality
    ) -> QuantityArray[MolarFlowRate]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[MassFlowRate], other: Proportion
    ) -> QuantityArray[MassFlowRate]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[MassFlowRate], other: SpecificCharge
    ) -> QuantityArray[Current]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[MassFlowRate], other: SpecificEnergy
    ) -> QuantityArray[Power]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[MassFlowRate], other: Time
    ) -> QuantityArray[Mass]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[MassFlowRate], other: Velocity
    ) -> QuantityArray[Force]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[MassFlowRate], other: VelocitySquared
    ) -> QuantityArray[Power]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Molality], other: Density
    ) -> QuantityArray[MolarConcentration]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Molality], other: Mass
    ) -> QuantityArray[AmountOfSubstance]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Molality], other: MassFlowRate
    ) -> QuantityArray[MolarFlowRate]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Molality], other: MolarCharge
    ) -> QuantityArray[SpecificCharge]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Molality], other: MolarHeatCapacity
    ) -> QuantityArray[SpecificHeatCapacity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Molality], other: MolarMass
    ) -> NDArray[np.float64]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Molality], other: Proportion
    ) -> QuantityArray[Molality]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[MolarCharge], other: AmountOfSubstance
    ) -> QuantityArray[Charge]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[MolarCharge], other: Molality
    ) -> QuantityArray[SpecificCharge]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[MolarCharge], other: MolarConcentration
    ) -> QuantityArray[VolumeChargeDensity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[MolarCharge], other: MolarFlowRate
    ) -> QuantityArray[Current]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[MolarCharge], other: Proportion
    ) -> QuantityArray[MolarCharge]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[MolarCharge], other: Voltage
    ) -> QuantityArray[MolarEnergy]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[MolarConcentration], other: MolarCharge
    ) -> QuantityArray[VolumeChargeDensity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[MolarConcentration], other: MolarMass
    ) -> QuantityArray[Density]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[MolarConcentration], other: MolarVolume
    ) -> NDArray[np.float64]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[MolarConcentration], other: Proportion
    ) -> QuantityArray[MolarConcentration]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[MolarConcentration], other: Volume
    ) -> QuantityArray[AmountOfSubstance]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[MolarConcentration], other: VolumetricFlowRate
    ) -> QuantityArray[MolarFlowRate]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[MolarEnergy], other: AmountOfSubstance
    ) -> QuantityArray[Energy]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[MolarEnergy], other: MolarFlowRate
    ) -> QuantityArray[Power]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[MolarEnergy], other: Proportion
    ) -> QuantityArray[MolarEnergy]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[MolarEnergy], other: ReciprocalTemperature
    ) -> QuantityArray[MolarHeatCapacity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[MolarEntropy], other: AmountOfSubstance
    ) -> QuantityArray[Entropy]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[MolarEntropy], other: Proportion
    ) -> QuantityArray[MolarEntropy]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[MolarFlowRate], other: EntitiesPerAmount
    ) -> QuantityArray[Frequency]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[MolarFlowRate], other: MolarCharge
    ) -> QuantityArray[Current]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[MolarFlowRate], other: MolarEnergy
    ) -> QuantityArray[Power]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[MolarFlowRate], other: MolarMass
    ) -> QuantityArray[MassFlowRate]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[MolarFlowRate], other: MolarVolume
    ) -> QuantityArray[VolumetricFlowRate]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[MolarFlowRate], other: Proportion
    ) -> QuantityArray[MolarFlowRate]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[MolarFlowRate], other: Time
    ) -> QuantityArray[AmountOfSubstance]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[MolarHeatCapacity], other: AmountOfSubstance
    ) -> QuantityArray[HeatCapacity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[MolarHeatCapacity], other: Molality
    ) -> QuantityArray[SpecificHeatCapacity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[MolarHeatCapacity], other: Proportion
    ) -> QuantityArray[MolarHeatCapacity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[MolarHeatCapacity], other: TemperatureDelta
    ) -> QuantityArray[MolarEnergy]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[MolarMass], other: AmountOfSubstance
    ) -> QuantityArray[Mass]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[MolarMass], other: Molality
    ) -> NDArray[np.float64]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[MolarMass], other: MolarConcentration
    ) -> QuantityArray[Density]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[MolarMass], other: MolarFlowRate
    ) -> QuantityArray[MassFlowRate]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[MolarMass], other: Proportion
    ) -> QuantityArray[MolarMass]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[MolarMass], other: SpecificCharge
    ) -> QuantityArray[MolarCharge]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[MolarMass], other: SpecificEnergy
    ) -> QuantityArray[MolarEnergy]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[MolarMass], other: SpecificHeatCapacity
    ) -> QuantityArray[MolarHeatCapacity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[MolarMass], other: VelocitySquared
    ) -> QuantityArray[MolarEnergy]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[MolarVolume], other: AmountOfSubstance
    ) -> QuantityArray[Volume]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[MolarVolume], other: Density
    ) -> QuantityArray[MolarMass]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[MolarVolume], other: EnergyDensity
    ) -> QuantityArray[MolarEnergy]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[MolarVolume], other: MolarConcentration
    ) -> NDArray[np.float64]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[MolarVolume], other: MolarFlowRate
    ) -> QuantityArray[VolumetricFlowRate]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[MolarVolume], other: Pressure
    ) -> QuantityArray[MolarEnergy]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[MolarVolume], other: Proportion
    ) -> QuantityArray[MolarVolume]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[MolarVolume], other: VolumeChargeDensity
    ) -> QuantityArray[MolarCharge]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[MomentOfInertia], other: AngularAcceleration
    ) -> QuantityArray[Torque]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[MomentOfInertia], other: AngularVelocity
    ) -> QuantityArray[AngularMomentum]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[MomentOfInertia], other: AngularVelocitySquared
    ) -> QuantityArray[Energy]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[MomentOfInertia], other: Proportion
    ) -> QuantityArray[MomentOfInertia]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Momentum], other: Acceleration
    ) -> QuantityArray[Power]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Momentum], other: AngularVelocity
    ) -> QuantityArray[Force]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Momentum], other: Frequency
    ) -> QuantityArray[Force]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Momentum], other: Proportion
    ) -> QuantityArray[Momentum]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Momentum], other: SpecificActivity
    ) -> QuantityArray[Acceleration]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Momentum], other: Time
    ) -> QuantityArray[FirstMomentOfMass]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Momentum], other: Velocity
    ) -> QuantityArray[Energy]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Permeability], other: CurrentSquared
    ) -> QuantityArray[Force]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Permeability], other: Frequency
    ) -> QuantityArray[ResistancePerLength]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Permeability], other: KinematicViscosity
    ) -> QuantityArray[ElectricalResistivity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Permeability], other: Length
    ) -> QuantityArray[Inductance]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Permeability], other: MagneticFieldStrength
    ) -> QuantityArray[MagneticFluxDensity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Permeability], other: Proportion
    ) -> QuantityArray[Permeability]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Permeability], other: Velocity
    ) -> QuantityArray[Resistance]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Permittivity], other: ElectricFieldStrength
    ) -> QuantityArray[ElectricFluxDensity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Permittivity], other: ElectricFieldStrengthSquared
    ) -> QuantityArray[EnergyDensity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Permittivity], other: ElectricalResistivity
    ) -> QuantityArray[Time]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Permittivity], other: Frequency
    ) -> QuantityArray[ElectricalConductivity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Permittivity], other: Length
    ) -> QuantityArray[Capacitance]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Permittivity], other: Proportion
    ) -> QuantityArray[Permittivity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Permittivity], other: Velocity
    ) -> QuantityArray[Conductance]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Permittivity], other: Voltage
    ) -> QuantityArray[LinearChargeDensity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Permittivity], other: VoltageSquared
    ) -> QuantityArray[Force]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Power], other: Conductance
    ) -> QuantityArray[CurrentSquared]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Power], other: LuminousEfficacy
    ) -> QuantityArray[LuminousFlux]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Power], other: Proportion
    ) -> QuantityArray[Power]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Power], other: Resistance
    ) -> QuantityArray[VoltageSquared]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Power], other: Time
    ) -> QuantityArray[Energy]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Pressure], other: Area
    ) -> QuantityArray[Force]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Pressure], other: Length
    ) -> QuantityArray[SurfaceTension]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Pressure], other: MolarVolume
    ) -> QuantityArray[MolarEnergy]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Pressure], other: Proportion
    ) -> QuantityArray[Pressure]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Pressure], other: Time
    ) -> QuantityArray[DynamicViscosity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Pressure], other: Velocity
    ) -> QuantityArray[HeatFlux]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Pressure], other: Volume
    ) -> QuantityArray[Energy]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Pressure], other: VolumetricFlowRate
    ) -> QuantityArray[Power]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion], other: AbsorbedDose
    ) -> QuantityArray[AbsorbedDose]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion], other: AbsorbedDoseRate
    ) -> QuantityArray[AbsorbedDoseRate]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion], other: Acceleration
    ) -> QuantityArray[Acceleration]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion], other: Activity
    ) -> QuantityArray[Activity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion], other: ActivityConcentration
    ) -> QuantityArray[ActivityConcentration]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion], other: AmountOfSubstance
    ) -> QuantityArray[AmountOfSubstance]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion], other: AngularAcceleration
    ) -> QuantityArray[AngularAcceleration]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion], other: AngularDisplacement
    ) -> QuantityArray[AngularDisplacement]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion], other: AngularJerk
    ) -> QuantityArray[AngularJerk]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion], other: AngularMomentum
    ) -> QuantityArray[AngularMomentum]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion], other: AngularVelocity
    ) -> QuantityArray[AngularVelocity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion], other: AngularVelocitySquared
    ) -> QuantityArray[AngularVelocitySquared]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion], other: ApparentPower
    ) -> QuantityArray[ApparentPower]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion], other: Area
    ) -> QuantityArray[Area]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion], other: BaudRate
    ) -> QuantityArray[BaudRate]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion], other: Capacitance
    ) -> QuantityArray[Capacitance]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion], other: CatalyticActivity
    ) -> QuantityArray[CatalyticActivity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion], other: Charge
    ) -> QuantityArray[Charge]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion], other: Conductance
    ) -> QuantityArray[Conductance]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion], other: Current
    ) -> QuantityArray[Current]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion], other: CurrentDensity
    ) -> QuantityArray[CurrentDensity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion], other: CurrentSquared
    ) -> QuantityArray[CurrentSquared]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion], other: Data
    ) -> QuantityArray[Data]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion], other: DataRate
    ) -> QuantityArray[DataRate]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion], other: Density
    ) -> QuantityArray[Density]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion], other: DynamicViscosity
    ) -> QuantityArray[DynamicViscosity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion], other: ElectricFieldStrength
    ) -> QuantityArray[ElectricFieldStrength]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion], other: ElectricFieldStrengthSquared
    ) -> QuantityArray[ElectricFieldStrengthSquared]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion], other: ElectricFluxDensity
    ) -> QuantityArray[ElectricFluxDensity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion], other: ElectricalConductivity
    ) -> QuantityArray[ElectricalConductivity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion], other: ElectricalResistivity
    ) -> QuantityArray[ElectricalResistivity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion], other: Energy
    ) -> QuantityArray[Energy]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion], other: EnergyDensity
    ) -> QuantityArray[EnergyDensity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion], other: EntitiesPerAmount
    ) -> QuantityArray[EntitiesPerAmount]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion], other: Entropy
    ) -> QuantityArray[Entropy]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion], other: EquivalentDose
    ) -> QuantityArray[EquivalentDose]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion], other: EquivalentDoseRate
    ) -> QuantityArray[EquivalentDoseRate]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion], other: Exposure
    ) -> QuantityArray[Exposure]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion], other: ExposureRate
    ) -> QuantityArray[ExposureRate]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion], other: FirstMomentOfMass
    ) -> QuantityArray[FirstMomentOfMass]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion], other: Fluence
    ) -> QuantityArray[Fluence]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion], other: Force
    ) -> QuantityArray[Force]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion], other: Frequency
    ) -> QuantityArray[Frequency]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion], other: HeatCapacity
    ) -> QuantityArray[HeatCapacity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion], other: HeatFlux
    ) -> QuantityArray[HeatFlux]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion], other: HeatingRate
    ) -> QuantityArray[HeatingRate]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion], other: Illuminance
    ) -> QuantityArray[Illuminance]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion], other: Impedance
    ) -> QuantityArray[Impedance]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion], other: Impulse
    ) -> QuantityArray[Impulse]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion], other: Inductance
    ) -> QuantityArray[Inductance]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion], other: Jerk
    ) -> QuantityArray[Jerk]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion], other: KinematicViscosity
    ) -> QuantityArray[KinematicViscosity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion], other: Length
    ) -> QuantityArray[Length]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion], other: LengthTemperature
    ) -> QuantityArray[LengthTemperature]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion], other: LinearChargeDensity
    ) -> QuantityArray[LinearChargeDensity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion], other: Luminance
    ) -> QuantityArray[Luminance]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion], other: LuminousEfficacy
    ) -> QuantityArray[LuminousEfficacy]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion], other: LuminousEnergy
    ) -> QuantityArray[LuminousEnergy]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion], other: LuminousExposure
    ) -> QuantityArray[LuminousExposure]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion], other: LuminousFlux
    ) -> QuantityArray[LuminousFlux]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion], other: LuminousIntensity
    ) -> QuantityArray[LuminousIntensity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion], other: MagneticFieldStrength
    ) -> QuantityArray[MagneticFieldStrength]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion], other: MagneticFlux
    ) -> QuantityArray[MagneticFlux]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion], other: MagneticFluxDensity
    ) -> QuantityArray[MagneticFluxDensity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion], other: Magnetization
    ) -> QuantityArray[Magnetization]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion], other: Mass
    ) -> QuantityArray[Mass]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion], other: MassFlowRate
    ) -> QuantityArray[MassFlowRate]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion], other: Molality
    ) -> QuantityArray[Molality]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion], other: MolarCharge
    ) -> QuantityArray[MolarCharge]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion], other: MolarConcentration
    ) -> QuantityArray[MolarConcentration]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion], other: MolarEnergy
    ) -> QuantityArray[MolarEnergy]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion], other: MolarEntropy
    ) -> QuantityArray[MolarEntropy]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion], other: MolarFlowRate
    ) -> QuantityArray[MolarFlowRate]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion], other: MolarHeatCapacity
    ) -> QuantityArray[MolarHeatCapacity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion], other: MolarMass
    ) -> QuantityArray[MolarMass]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion], other: MolarVolume
    ) -> QuantityArray[MolarVolume]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion], other: MomentOfInertia
    ) -> QuantityArray[MomentOfInertia]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion], other: Momentum
    ) -> QuantityArray[Momentum]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion], other: Permeability
    ) -> QuantityArray[Permeability]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion], other: Permittivity
    ) -> QuantityArray[Permittivity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion], other: Power
    ) -> QuantityArray[Power]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion], other: Pressure
    ) -> QuantityArray[Pressure]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion], other: Proportion
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion], other: Reactance
    ) -> QuantityArray[Reactance]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion], other: ReactivePower
    ) -> QuantityArray[ReactivePower]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion], other: ReciprocalTemperature
    ) -> QuantityArray[ReciprocalTemperature]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion], other: Resistance
    ) -> QuantityArray[Resistance]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion], other: ResistancePerLength
    ) -> QuantityArray[ResistancePerLength]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion], other: SampleRate
    ) -> QuantityArray[SampleRate]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion], other: SamplingPeriod
    ) -> QuantityArray[SamplingPeriod]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion], other: Snap
    ) -> QuantityArray[Snap]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion], other: SolidAngle
    ) -> QuantityArray[SolidAngle]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion], other: SpecificActivity
    ) -> QuantityArray[SpecificActivity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion], other: SpecificCharge
    ) -> QuantityArray[SpecificCharge]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion], other: SpecificCurrent
    ) -> QuantityArray[SpecificCurrent]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion], other: SpecificEnergy
    ) -> QuantityArray[SpecificEnergy]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion], other: SpecificEntropy
    ) -> QuantityArray[SpecificEntropy]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion], other: SpecificHeatCapacity
    ) -> QuantityArray[SpecificHeatCapacity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion], other: SpecificPower
    ) -> QuantityArray[SpecificPower]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion], other: Stress
    ) -> QuantityArray[Stress]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion], other: SurfaceActivity
    ) -> QuantityArray[SurfaceActivity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion], other: SurfaceChargeDensity
    ) -> QuantityArray[SurfaceChargeDensity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion], other: SurfaceTension
    ) -> QuantityArray[SurfaceTension]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion], other: TemperatureDelta
    ) -> QuantityArray[TemperatureDelta]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion], other: TemperatureGradient
    ) -> QuantityArray[TemperatureGradient]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion], other: ThermalConductivity
    ) -> QuantityArray[ThermalConductivity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion], other: Time
    ) -> QuantityArray[Time]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion], other: TimeCubed
    ) -> QuantityArray[TimeCubed]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion], other: TimeFourthPower
    ) -> QuantityArray[TimeFourthPower]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion], other: TimeSquared
    ) -> QuantityArray[TimeSquared]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion], other: Torque
    ) -> QuantityArray[Torque]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion], other: Velocity
    ) -> QuantityArray[Velocity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion], other: VelocitySquared
    ) -> QuantityArray[VelocitySquared]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion], other: Voltage
    ) -> QuantityArray[Voltage]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion], other: VoltageSquared
    ) -> QuantityArray[VoltageSquared]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion], other: Volume
    ) -> QuantityArray[Volume]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion], other: VolumeChargeDensity
    ) -> QuantityArray[VolumeChargeDensity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion], other: VolumetricFlowRate
    ) -> QuantityArray[VolumetricFlowRate]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Reactance], other: Proportion
    ) -> QuantityArray[Reactance]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[ReactivePower], other: Proportion
    ) -> QuantityArray[ReactivePower]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[ReciprocalTemperature], other: Energy
    ) -> QuantityArray[HeatCapacity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[ReciprocalTemperature], other: HeatingRate
    ) -> QuantityArray[Frequency]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[ReciprocalTemperature], other: LengthTemperature
    ) -> QuantityArray[Length]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[ReciprocalTemperature], other: MolarEnergy
    ) -> QuantityArray[MolarHeatCapacity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[ReciprocalTemperature], other: Proportion
    ) -> QuantityArray[ReciprocalTemperature]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[ReciprocalTemperature], other: SpecificEnergy
    ) -> QuantityArray[SpecificHeatCapacity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[ReciprocalTemperature], other: TemperatureDelta
    ) -> NDArray[np.float64]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[ReciprocalTemperature], other: VelocitySquared
    ) -> QuantityArray[SpecificHeatCapacity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Resistance], other: Capacitance
    ) -> QuantityArray[Time]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Resistance], other: Charge
    ) -> QuantityArray[MagneticFlux]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Resistance], other: Conductance
    ) -> NDArray[np.float64]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Resistance], other: Current
    ) -> QuantityArray[Voltage]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Resistance], other: CurrentSquared
    ) -> QuantityArray[Power]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Resistance], other: HeatFlux
    ) -> QuantityArray[ElectricFieldStrengthSquared]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Resistance], other: Length
    ) -> QuantityArray[ElectricalResistivity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Resistance], other: MagneticFieldStrength
    ) -> QuantityArray[ElectricFieldStrength]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Resistance], other: Power
    ) -> QuantityArray[VoltageSquared]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Resistance], other: Proportion
    ) -> QuantityArray[Resistance]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Resistance], other: SurfaceChargeDensity
    ) -> QuantityArray[MagneticFluxDensity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Resistance], other: Time
    ) -> QuantityArray[Inductance]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[ResistancePerLength], other: Area
    ) -> QuantityArray[ElectricalResistivity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[ResistancePerLength], other: Current
    ) -> QuantityArray[ElectricFieldStrength]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[ResistancePerLength], other: Length
    ) -> QuantityArray[Resistance]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[ResistancePerLength], other: LinearChargeDensity
    ) -> QuantityArray[MagneticFluxDensity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[ResistancePerLength], other: Proportion
    ) -> QuantityArray[ResistancePerLength]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[ResistancePerLength], other: Time
    ) -> QuantityArray[Permeability]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[SampleRate], other: Proportion
    ) -> QuantityArray[SampleRate]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[SampleRate], other: SamplingPeriod
    ) -> NDArray[np.float64]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[SampleRate], other: Time
    ) -> NDArray[np.float64]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[SamplingPeriod], other: Proportion
    ) -> QuantityArray[SamplingPeriod]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[SamplingPeriod], other: SampleRate
    ) -> NDArray[np.float64]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Snap], other: Proportion
    ) -> QuantityArray[Snap]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Snap], other: Time
    ) -> QuantityArray[Jerk]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Snap], other: TimeCubed
    ) -> QuantityArray[Velocity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Snap], other: TimeFourthPower
    ) -> QuantityArray[Length]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Snap], other: TimeSquared
    ) -> QuantityArray[Acceleration]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[SolidAngle], other: Luminance
    ) -> QuantityArray[Illuminance]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[SolidAngle], other: LuminousIntensity
    ) -> QuantityArray[LuminousFlux]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[SolidAngle], other: Proportion
    ) -> QuantityArray[SolidAngle]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[SpecificActivity], other: Charge
    ) -> QuantityArray[SpecificCurrent]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[SpecificActivity], other: Density
    ) -> QuantityArray[ActivityConcentration]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[SpecificActivity], other: Energy
    ) -> QuantityArray[SpecificPower]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[SpecificActivity], other: FirstMomentOfMass
    ) -> QuantityArray[Velocity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[SpecificActivity], other: Force
    ) -> QuantityArray[Jerk]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[SpecificActivity], other: Impulse
    ) -> QuantityArray[Acceleration]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[SpecificActivity], other: Mass
    ) -> QuantityArray[Activity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[SpecificActivity], other: Momentum
    ) -> QuantityArray[Acceleration]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[SpecificActivity], other: Proportion
    ) -> QuantityArray[SpecificActivity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[SpecificCharge], other: Density
    ) -> QuantityArray[VolumeChargeDensity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[SpecificCharge], other: DynamicViscosity
    ) -> QuantityArray[MagneticFieldStrength]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[SpecificCharge], other: ElectricFieldStrength
    ) -> QuantityArray[Acceleration]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[SpecificCharge], other: Frequency
    ) -> QuantityArray[SpecificCurrent]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[SpecificCharge], other: MagneticFlux
    ) -> QuantityArray[KinematicViscosity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[SpecificCharge], other: MagneticFluxDensity
    ) -> QuantityArray[Frequency]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[SpecificCharge], other: Mass
    ) -> QuantityArray[Charge]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[SpecificCharge], other: MassFlowRate
    ) -> QuantityArray[Current]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[SpecificCharge], other: MolarMass
    ) -> QuantityArray[MolarCharge]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[SpecificCharge], other: Proportion
    ) -> QuantityArray[SpecificCharge]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[SpecificCurrent], other: ElectricFieldStrength
    ) -> QuantityArray[Jerk]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[SpecificCurrent], other: Mass
    ) -> QuantityArray[Current]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[SpecificCurrent], other: Proportion
    ) -> QuantityArray[SpecificCurrent]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[SpecificCurrent], other: Time
    ) -> QuantityArray[SpecificCharge]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[SpecificCurrent], other: Voltage
    ) -> QuantityArray[SpecificPower]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[SpecificEnergy], other: Density
    ) -> QuantityArray[EnergyDensity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[SpecificEnergy], other: Frequency
    ) -> QuantityArray[SpecificPower]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[SpecificEnergy], other: Mass
    ) -> QuantityArray[Energy]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[SpecificEnergy], other: MassFlowRate
    ) -> QuantityArray[Power]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[SpecificEnergy], other: MolarMass
    ) -> QuantityArray[MolarEnergy]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[SpecificEnergy], other: Proportion
    ) -> QuantityArray[SpecificEnergy]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[SpecificEnergy], other: ReciprocalTemperature
    ) -> QuantityArray[SpecificHeatCapacity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[SpecificEnergy], other: Time
    ) -> QuantityArray[KinematicViscosity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[SpecificEnergy], other: TimeSquared
    ) -> QuantityArray[Area]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[SpecificEntropy], other: Mass
    ) -> QuantityArray[Entropy]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[SpecificEntropy], other: Proportion
    ) -> QuantityArray[SpecificEntropy]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[SpecificHeatCapacity], other: DynamicViscosity
    ) -> QuantityArray[ThermalConductivity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[SpecificHeatCapacity], other: HeatingRate
    ) -> QuantityArray[SpecificPower]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[SpecificHeatCapacity], other: Mass
    ) -> QuantityArray[HeatCapacity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[SpecificHeatCapacity], other: MolarMass
    ) -> QuantityArray[MolarHeatCapacity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[SpecificHeatCapacity], other: Proportion
    ) -> QuantityArray[SpecificHeatCapacity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[SpecificHeatCapacity], other: TemperatureDelta
    ) -> QuantityArray[SpecificEnergy]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[SpecificHeatCapacity], other: TemperatureGradient
    ) -> QuantityArray[Acceleration]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[SpecificPower], other: Mass
    ) -> QuantityArray[Power]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[SpecificPower], other: Proportion
    ) -> QuantityArray[SpecificPower]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[SpecificPower], other: Time
    ) -> QuantityArray[SpecificEnergy]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[SpecificPower], other: TimeCubed
    ) -> QuantityArray[Area]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[SpecificPower], other: TimeSquared
    ) -> QuantityArray[KinematicViscosity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Stress], other: Proportion
    ) -> QuantityArray[Stress]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Stress], other: Time
    ) -> QuantityArray[DynamicViscosity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[SurfaceActivity], other: Area
    ) -> QuantityArray[Activity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[SurfaceActivity], other: Charge
    ) -> QuantityArray[CurrentDensity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[SurfaceActivity], other: Energy
    ) -> QuantityArray[HeatFlux]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[SurfaceActivity], other: FirstMomentOfMass
    ) -> QuantityArray[DynamicViscosity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[SurfaceActivity], other: LuminousEnergy
    ) -> QuantityArray[Illuminance]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[SurfaceActivity], other: Proportion
    ) -> QuantityArray[SurfaceActivity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[SurfaceActivity], other: Volume
    ) -> QuantityArray[Velocity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[SurfaceActivity], other: VolumetricFlowRate
    ) -> QuantityArray[Acceleration]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[SurfaceChargeDensity], other: Area
    ) -> QuantityArray[Charge]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[SurfaceChargeDensity], other: Frequency
    ) -> QuantityArray[CurrentDensity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[SurfaceChargeDensity], other: KinematicViscosity
    ) -> QuantityArray[Current]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[SurfaceChargeDensity], other: Length
    ) -> QuantityArray[LinearChargeDensity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[SurfaceChargeDensity], other: MagneticFlux
    ) -> QuantityArray[MassFlowRate]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[SurfaceChargeDensity], other: Proportion
    ) -> QuantityArray[SurfaceChargeDensity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[SurfaceChargeDensity], other: Resistance
    ) -> QuantityArray[MagneticFluxDensity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[SurfaceChargeDensity], other: Velocity
    ) -> QuantityArray[MagneticFieldStrength]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[SurfaceChargeDensity], other: Voltage
    ) -> QuantityArray[SurfaceTension]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[SurfaceTension], other: Area
    ) -> QuantityArray[Energy]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[SurfaceTension], other: Frequency
    ) -> QuantityArray[HeatFlux]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[SurfaceTension], other: KinematicViscosity
    ) -> QuantityArray[Power]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[SurfaceTension], other: Length
    ) -> QuantityArray[Force]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[SurfaceTension], other: LuminousEfficacy
    ) -> QuantityArray[LuminousExposure]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[SurfaceTension], other: Proportion
    ) -> QuantityArray[SurfaceTension]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[SurfaceTension], other: Time
    ) -> QuantityArray[MassFlowRate]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[SurfaceTension], other: TimeSquared
    ) -> QuantityArray[Mass]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[TemperatureDelta], other: Frequency
    ) -> QuantityArray[HeatingRate]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[TemperatureDelta], other: HeatCapacity
    ) -> QuantityArray[Energy]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[TemperatureDelta], other: Length
    ) -> QuantityArray[LengthTemperature]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[TemperatureDelta], other: MolarHeatCapacity
    ) -> QuantityArray[MolarEnergy]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[TemperatureDelta], other: Proportion
    ) -> QuantityArray[TemperatureDelta]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[TemperatureDelta], other: ReciprocalTemperature
    ) -> NDArray[np.float64]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[TemperatureDelta], other: SpecificHeatCapacity
    ) -> QuantityArray[SpecificEnergy]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[TemperatureGradient], other: Area
    ) -> QuantityArray[LengthTemperature]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[TemperatureGradient], other: HeatCapacity
    ) -> QuantityArray[Force]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[TemperatureGradient], other: Length
    ) -> QuantityArray[TemperatureDelta]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[TemperatureGradient], other: Proportion
    ) -> QuantityArray[TemperatureGradient]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[TemperatureGradient], other: SpecificHeatCapacity
    ) -> QuantityArray[Acceleration]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[TemperatureGradient], other: ThermalConductivity
    ) -> QuantityArray[HeatFlux]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[TemperatureGradient], other: Velocity
    ) -> QuantityArray[HeatingRate]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[ThermalConductivity], other: LengthTemperature
    ) -> QuantityArray[Power]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[ThermalConductivity], other: Proportion
    ) -> QuantityArray[ThermalConductivity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[ThermalConductivity], other: TemperatureGradient
    ) -> QuantityArray[HeatFlux]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Time], other: AbsorbedDoseRate
    ) -> QuantityArray[AbsorbedDose]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Time], other: Acceleration
    ) -> QuantityArray[Velocity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Time], other: AngularAcceleration
    ) -> QuantityArray[AngularVelocity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Time], other: AngularJerk
    ) -> QuantityArray[AngularAcceleration]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Time], other: AngularVelocity
    ) -> QuantityArray[AngularDisplacement]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Time], other: BaudRate
    ) -> NDArray[np.float64]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Time], other: Conductance
    ) -> QuantityArray[Capacitance]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Time], other: Current
    ) -> QuantityArray[Charge]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Time], other: CurrentDensity
    ) -> QuantityArray[SurfaceChargeDensity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Time], other: DataRate
    ) -> QuantityArray[Data]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Time], other: ElectricalConductivity
    ) -> QuantityArray[Permittivity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Time], other: EnergyDensity
    ) -> QuantityArray[DynamicViscosity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Time], other: EquivalentDoseRate
    ) -> QuantityArray[EquivalentDose]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Time], other: ExposureRate
    ) -> QuantityArray[Exposure]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Time], other: Force
    ) -> QuantityArray[Impulse]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Time], other: Frequency
    ) -> NDArray[np.float64]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Time], other: HeatFlux
    ) -> QuantityArray[Fluence]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Time], other: HeatingRate
    ) -> QuantityArray[TemperatureDelta]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Time], other: Illuminance
    ) -> QuantityArray[LuminousExposure]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Time], other: Impulse
    ) -> QuantityArray[FirstMomentOfMass]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Time], other: Jerk
    ) -> QuantityArray[Acceleration]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Time], other: KinematicViscosity
    ) -> QuantityArray[Area]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Time], other: LuminousFlux
    ) -> QuantityArray[LuminousEnergy]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Time], other: MagneticFieldStrength
    ) -> QuantityArray[LinearChargeDensity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Time], other: MassFlowRate
    ) -> QuantityArray[Mass]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Time], other: MolarFlowRate
    ) -> QuantityArray[AmountOfSubstance]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Time], other: Momentum
    ) -> QuantityArray[FirstMomentOfMass]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Time], other: Power
    ) -> QuantityArray[Energy]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Time], other: Pressure
    ) -> QuantityArray[DynamicViscosity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Time], other: Proportion
    ) -> QuantityArray[Time]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Time], other: Resistance
    ) -> QuantityArray[Inductance]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Time], other: ResistancePerLength
    ) -> QuantityArray[Permeability]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Time], other: SampleRate
    ) -> NDArray[np.float64]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Time], other: Snap
    ) -> QuantityArray[Jerk]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Time], other: SpecificCurrent
    ) -> QuantityArray[SpecificCharge]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Time], other: SpecificEnergy
    ) -> QuantityArray[KinematicViscosity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Time], other: SpecificPower
    ) -> QuantityArray[SpecificEnergy]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Time], other: Stress
    ) -> QuantityArray[DynamicViscosity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Time], other: SurfaceTension
    ) -> QuantityArray[MassFlowRate]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Time], other: Time
    ) -> QuantityArray[TimeSquared]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Time], other: TimeCubed
    ) -> QuantityArray[TimeFourthPower]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Time], other: TimeSquared
    ) -> QuantityArray[TimeCubed]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Time], other: Torque
    ) -> QuantityArray[AngularMomentum]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Time], other: Velocity
    ) -> QuantityArray[Length]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Time], other: VelocitySquared
    ) -> QuantityArray[KinematicViscosity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Time], other: Voltage
    ) -> QuantityArray[MagneticFlux]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Time], other: VolumetricFlowRate
    ) -> QuantityArray[Volume]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[TimeCubed], other: AngularJerk
    ) -> QuantityArray[AngularDisplacement]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[TimeCubed], other: Frequency
    ) -> QuantityArray[TimeSquared]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[TimeCubed], other: HeatFlux
    ) -> QuantityArray[Mass]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[TimeCubed], other: Jerk
    ) -> QuantityArray[Length]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[TimeCubed], other: Proportion
    ) -> QuantityArray[TimeCubed]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[TimeCubed], other: Snap
    ) -> QuantityArray[Velocity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[TimeCubed], other: SpecificPower
    ) -> QuantityArray[Area]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[TimeCubed], other: Time
    ) -> QuantityArray[TimeFourthPower]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[TimeFourthPower], other: Frequency
    ) -> QuantityArray[TimeCubed]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[TimeFourthPower], other: Proportion
    ) -> QuantityArray[TimeFourthPower]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[TimeFourthPower], other: Snap
    ) -> QuantityArray[Length]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[TimeSquared], other: Acceleration
    ) -> QuantityArray[Length]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[TimeSquared], other: AngularAcceleration
    ) -> QuantityArray[AngularDisplacement]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[TimeSquared], other: AngularJerk
    ) -> QuantityArray[AngularVelocity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[TimeSquared], other: Force
    ) -> QuantityArray[FirstMomentOfMass]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[TimeSquared], other: Frequency
    ) -> QuantityArray[Time]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[TimeSquared], other: HeatFlux
    ) -> QuantityArray[MassFlowRate]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[TimeSquared], other: Jerk
    ) -> QuantityArray[Velocity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[TimeSquared], other: Proportion
    ) -> QuantityArray[TimeSquared]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[TimeSquared], other: Snap
    ) -> QuantityArray[Acceleration]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[TimeSquared], other: SpecificEnergy
    ) -> QuantityArray[Area]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[TimeSquared], other: SpecificPower
    ) -> QuantityArray[KinematicViscosity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[TimeSquared], other: SurfaceTension
    ) -> QuantityArray[Mass]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[TimeSquared], other: Time
    ) -> QuantityArray[TimeCubed]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[TimeSquared], other: TimeSquared
    ) -> QuantityArray[TimeFourthPower]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[TimeSquared], other: VelocitySquared
    ) -> QuantityArray[Area]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Torque], other: AngularDisplacement
    ) -> QuantityArray[Energy]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Torque], other: AngularVelocity
    ) -> QuantityArray[Power]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Torque], other: Proportion
    ) -> QuantityArray[Torque]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Torque], other: Time
    ) -> QuantityArray[AngularMomentum]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Velocity], other: Acceleration
    ) -> QuantityArray[SpecificPower]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Velocity], other: AngularVelocity
    ) -> QuantityArray[Acceleration]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Velocity], other: Area
    ) -> QuantityArray[VolumetricFlowRate]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Velocity], other: DynamicViscosity
    ) -> QuantityArray[SurfaceTension]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Velocity], other: EnergyDensity
    ) -> QuantityArray[HeatFlux]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Velocity], other: Force
    ) -> QuantityArray[Power]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Velocity], other: Frequency
    ) -> QuantityArray[Acceleration]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Velocity], other: Impulse
    ) -> QuantityArray[Energy]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Velocity], other: Inductance
    ) -> QuantityArray[ElectricalResistivity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Velocity], other: Length
    ) -> QuantityArray[KinematicViscosity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Velocity], other: LinearChargeDensity
    ) -> QuantityArray[Current]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Velocity], other: MagneticFluxDensity
    ) -> QuantityArray[ElectricFieldStrength]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Velocity], other: Mass
    ) -> QuantityArray[Momentum]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Velocity], other: MassFlowRate
    ) -> QuantityArray[Force]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Velocity], other: Momentum
    ) -> QuantityArray[Energy]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Velocity], other: Permeability
    ) -> QuantityArray[Resistance]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Velocity], other: Permittivity
    ) -> QuantityArray[Conductance]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Velocity], other: Pressure
    ) -> QuantityArray[HeatFlux]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Velocity], other: Proportion
    ) -> QuantityArray[Velocity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Velocity], other: SurfaceChargeDensity
    ) -> QuantityArray[MagneticFieldStrength]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Velocity], other: TemperatureGradient
    ) -> QuantityArray[HeatingRate]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Velocity], other: Time
    ) -> QuantityArray[Length]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Velocity], other: Velocity
    ) -> QuantityArray[VelocitySquared]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Velocity], other: VolumeChargeDensity
    ) -> QuantityArray[CurrentDensity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[VelocitySquared], other: Density
    ) -> QuantityArray[Pressure]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[VelocitySquared], other: Frequency
    ) -> QuantityArray[SpecificPower]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[VelocitySquared], other: Mass
    ) -> QuantityArray[Energy]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[VelocitySquared], other: MassFlowRate
    ) -> QuantityArray[Power]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[VelocitySquared], other: MolarMass
    ) -> QuantityArray[MolarEnergy]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[VelocitySquared], other: Proportion
    ) -> QuantityArray[VelocitySquared]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[VelocitySquared], other: ReciprocalTemperature
    ) -> QuantityArray[SpecificHeatCapacity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[VelocitySquared], other: Time
    ) -> QuantityArray[KinematicViscosity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[VelocitySquared], other: TimeSquared
    ) -> QuantityArray[Area]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Voltage], other: Capacitance
    ) -> QuantityArray[Charge]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Voltage], other: Charge
    ) -> QuantityArray[Energy]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Voltage], other: Conductance
    ) -> QuantityArray[Current]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Voltage], other: Current
    ) -> QuantityArray[Power]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Voltage], other: CurrentDensity
    ) -> QuantityArray[HeatFlux]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Voltage], other: ElectricalConductivity
    ) -> QuantityArray[MagneticFieldStrength]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Voltage], other: LinearChargeDensity
    ) -> QuantityArray[Force]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Voltage], other: MolarCharge
    ) -> QuantityArray[MolarEnergy]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Voltage], other: Permittivity
    ) -> QuantityArray[LinearChargeDensity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Voltage], other: Proportion
    ) -> QuantityArray[Voltage]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Voltage], other: SpecificCurrent
    ) -> QuantityArray[SpecificPower]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Voltage], other: SurfaceChargeDensity
    ) -> QuantityArray[SurfaceTension]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Voltage], other: Time
    ) -> QuantityArray[MagneticFlux]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Voltage], other: Voltage
    ) -> QuantityArray[VoltageSquared]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[VoltageSquared], other: Capacitance
    ) -> QuantityArray[Energy]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[VoltageSquared], other: Conductance
    ) -> QuantityArray[Power]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[VoltageSquared], other: Permittivity
    ) -> QuantityArray[Force]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[VoltageSquared], other: Proportion
    ) -> QuantityArray[VoltageSquared]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Volume], other: ActivityConcentration
    ) -> QuantityArray[Activity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Volume], other: Density
    ) -> QuantityArray[Mass]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Volume], other: EnergyDensity
    ) -> QuantityArray[Energy]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Volume], other: EntitiesPerAmount
    ) -> QuantityArray[MolarVolume]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Volume], other: Frequency
    ) -> QuantityArray[VolumetricFlowRate]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Volume], other: MolarConcentration
    ) -> QuantityArray[AmountOfSubstance]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Volume], other: Pressure
    ) -> QuantityArray[Energy]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Volume], other: Proportion
    ) -> QuantityArray[Volume]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Volume], other: SurfaceActivity
    ) -> QuantityArray[Velocity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Volume], other: VolumeChargeDensity
    ) -> QuantityArray[Charge]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[VolumeChargeDensity], other: Area
    ) -> QuantityArray[LinearChargeDensity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[VolumeChargeDensity], other: ElectricalResistivity
    ) -> QuantityArray[MagneticFluxDensity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[VolumeChargeDensity], other: KinematicViscosity
    ) -> QuantityArray[MagneticFieldStrength]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[VolumeChargeDensity], other: Length
    ) -> QuantityArray[SurfaceChargeDensity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[VolumeChargeDensity], other: MagneticFlux
    ) -> QuantityArray[DynamicViscosity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[VolumeChargeDensity], other: MolarVolume
    ) -> QuantityArray[MolarCharge]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[VolumeChargeDensity], other: Proportion
    ) -> QuantityArray[VolumeChargeDensity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[VolumeChargeDensity], other: Velocity
    ) -> QuantityArray[CurrentDensity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[VolumeChargeDensity], other: Volume
    ) -> QuantityArray[Charge]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[VolumeChargeDensity], other: VolumetricFlowRate
    ) -> QuantityArray[Current]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[VolumetricFlowRate], other: Density
    ) -> QuantityArray[MassFlowRate]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[VolumetricFlowRate], other: DynamicViscosity
    ) -> QuantityArray[Energy]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[VolumetricFlowRate], other: EnergyDensity
    ) -> QuantityArray[Power]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[VolumetricFlowRate], other: MolarConcentration
    ) -> QuantityArray[MolarFlowRate]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[VolumetricFlowRate], other: Pressure
    ) -> QuantityArray[Power]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[VolumetricFlowRate], other: Proportion
    ) -> QuantityArray[VolumetricFlowRate]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[VolumetricFlowRate], other: SurfaceActivity
    ) -> QuantityArray[Acceleration]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[VolumetricFlowRate], other: Time
    ) -> QuantityArray[Volume]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[VolumetricFlowRate], other: VolumeChargeDensity
    ) -> QuantityArray[Current]: ...
    @overload
    def __mul__(self, other: Numeric | Proportion) -> Self: ...
    def __mul__(self, other: Any) -> Any:
        return self._operate("__mul__", other)

    @overload
    def __pow__(
        self: _QuantityArrayOperators[AngularVelocity], exponent: Literal[2]
    ) -> QuantityArray[AngularVelocitySquared]: ...
    @overload
    def __pow__(
        self: _QuantityArrayOperators[Current], exponent: Literal[2]
    ) -> QuantityArray[CurrentSquared]: ...
    @overload
    def __pow__(
        self: _QuantityArrayOperators[ElectricFieldStrength], exponent: Literal[2]
    ) -> QuantityArray[ElectricFieldStrengthSquared]: ...
    @overload
    def __pow__(
        self: _QuantityArrayOperators[Length], exponent: Literal[2]
    ) -> QuantityArray[Area]: ...
    @overload
    def __pow__(
        self: _QuantityArrayOperators[Length], exponent: Literal[3]
    ) -> QuantityArray[Volume]: ...
    @overload
    def __pow__(
        self: _QuantityArrayOperators[Proportion], exponent: Literal[2]
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __pow__(
        self: _QuantityArrayOperators[Proportion], exponent: Literal[3]
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __pow__(
        self: _QuantityArrayOperators[Proportion], exponent: Literal[4]
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __pow__(
        self: _QuantityArrayOperators[Time], exponent: Literal[2]
    ) -> QuantityArray[TimeSquared]: ...
    @overload
    def __pow__(
        self: _QuantityArrayOperators[Time], exponent: Literal[3]
    ) -> QuantityArray[TimeCubed]: ...
    @overload
    def __pow__(
        self: _QuantityArrayOperators[Time], exponent: Literal[4]
    ) -> QuantityArray[TimeFourthPower]: ...
    @overload
    def __pow__(
        self: _QuantityArrayOperators[TimeSquared], exponent: Literal[2]
    ) -> QuantityArray[TimeFourthPower]: ...
    @overload
    def __pow__(
        self: _QuantityArrayOperators[Velocity], exponent: Literal[2]
    ) -> QuantityArray[VelocitySquared]: ...
    @overload
    def __pow__(
        self: _QuantityArrayOperators[Voltage], exponent: Literal[2]
    ) -> QuantityArray[VoltageSquared]: ...
    def __pow__(self, exponent: Any) -> Any:
        return self._operate("__pow__", exponent)

    @overload  # type: ignore[performance-limit, unused-ignore]
    def __rmul__(
        self: _QuantityArrayOperators[AbsorbedDose], other: Proportion
    ) -> QuantityArray[AbsorbedDose]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[AbsorbedDoseRate], other: Proportion
    ) -> QuantityArray[AbsorbedDoseRate]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[AbsorbedDoseRate], other: Time
    ) -> QuantityArray[AbsorbedDose]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Acceleration], other: DynamicViscosity
    ) -> QuantityArray[HeatFlux]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Acceleration], other: FirstMomentOfMass
    ) -> QuantityArray[Energy]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Acceleration], other: Frequency
    ) -> QuantityArray[Jerk]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Acceleration], other: Impulse
    ) -> QuantityArray[Power]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Acceleration], other: Length
    ) -> QuantityArray[SpecificEnergy]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Acceleration], other: Mass
    ) -> QuantityArray[Force]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Acceleration], other: Momentum
    ) -> QuantityArray[Power]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Acceleration], other: Proportion
    ) -> QuantityArray[Acceleration]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Acceleration], other: Time
    ) -> QuantityArray[Velocity]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Acceleration], other: TimeSquared
    ) -> QuantityArray[Length]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Acceleration], other: Velocity
    ) -> QuantityArray[SpecificPower]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Activity], other: Proportion
    ) -> QuantityArray[Activity]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[ActivityConcentration], other: Length
    ) -> QuantityArray[SurfaceActivity]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[ActivityConcentration], other: Proportion
    ) -> QuantityArray[ActivityConcentration]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[ActivityConcentration], other: Volume
    ) -> QuantityArray[Activity]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[AmountOfSubstance], other: EntitiesPerAmount
    ) -> NDArray[np.float64]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[AmountOfSubstance], other: Frequency
    ) -> QuantityArray[MolarFlowRate]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[AmountOfSubstance], other: MolarCharge
    ) -> QuantityArray[Charge]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[AmountOfSubstance], other: MolarEnergy
    ) -> QuantityArray[Energy]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[AmountOfSubstance], other: MolarEntropy
    ) -> QuantityArray[Entropy]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[AmountOfSubstance], other: MolarHeatCapacity
    ) -> QuantityArray[HeatCapacity]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[AmountOfSubstance], other: MolarMass
    ) -> QuantityArray[Mass]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[AmountOfSubstance], other: MolarVolume
    ) -> QuantityArray[Volume]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[AmountOfSubstance], other: Proportion
    ) -> QuantityArray[AmountOfSubstance]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[AngularAcceleration], other: AngularDisplacement
    ) -> QuantityArray[AngularVelocitySquared]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[AngularAcceleration], other: AngularMomentum
    ) -> QuantityArray[Power]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[AngularAcceleration], other: Frequency
    ) -> QuantityArray[AngularJerk]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[AngularAcceleration], other: Length
    ) -> QuantityArray[Acceleration]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[AngularAcceleration], other: MomentOfInertia
    ) -> QuantityArray[Torque]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[AngularAcceleration], other: Proportion
    ) -> QuantityArray[AngularAcceleration]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[AngularAcceleration], other: Time
    ) -> QuantityArray[AngularVelocity]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[AngularAcceleration], other: TimeSquared
    ) -> QuantityArray[AngularDisplacement]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[AngularDisplacement], other: AngularAcceleration
    ) -> QuantityArray[AngularVelocitySquared]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[AngularDisplacement], other: Frequency
    ) -> QuantityArray[AngularVelocity]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[AngularDisplacement], other: Length
    ) -> QuantityArray[Length]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[AngularDisplacement], other: Proportion
    ) -> QuantityArray[AngularDisplacement]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[AngularDisplacement], other: Torque
    ) -> QuantityArray[Energy]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[AngularJerk], other: Length
    ) -> QuantityArray[Jerk]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[AngularJerk], other: Proportion
    ) -> QuantityArray[AngularJerk]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[AngularJerk], other: Time
    ) -> QuantityArray[AngularAcceleration]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[AngularJerk], other: TimeCubed
    ) -> QuantityArray[AngularDisplacement]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[AngularJerk], other: TimeSquared
    ) -> QuantityArray[AngularVelocity]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[AngularMomentum], other: AngularAcceleration
    ) -> QuantityArray[Power]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[AngularMomentum], other: AngularVelocity
    ) -> QuantityArray[Energy]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[AngularMomentum], other: Frequency
    ) -> QuantityArray[Torque]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[AngularMomentum], other: Proportion
    ) -> QuantityArray[AngularMomentum]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[AngularVelocity], other: AngularMomentum
    ) -> QuantityArray[Energy]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[AngularVelocity], other: AngularVelocity
    ) -> QuantityArray[AngularVelocitySquared]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[AngularVelocity], other: FirstMomentOfMass
    ) -> QuantityArray[Momentum]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[AngularVelocity], other: Frequency
    ) -> QuantityArray[AngularAcceleration]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[AngularVelocity], other: Length
    ) -> QuantityArray[Velocity]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[AngularVelocity], other: MomentOfInertia
    ) -> QuantityArray[AngularMomentum]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[AngularVelocity], other: Momentum
    ) -> QuantityArray[Force]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[AngularVelocity], other: Proportion
    ) -> QuantityArray[AngularVelocity]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[AngularVelocity], other: Time
    ) -> QuantityArray[AngularDisplacement]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[AngularVelocity], other: Torque
    ) -> QuantityArray[Power]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[AngularVelocity], other: Velocity
    ) -> QuantityArray[Acceleration]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[AngularVelocitySquared], other: Length
    ) -> QuantityArray[Acceleration]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[AngularVelocitySquared], other: MomentOfInertia
    ) -> QuantityArray[Energy]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[AngularVelocitySquared], other: Proportion
    ) -> QuantityArray[AngularVelocitySquared]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[ApparentPower], other: Proportion
    ) -> QuantityArray[ApparentPower]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Area], other: CurrentDensity
    ) -> QuantityArray[Current]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Area], other: ElectricFieldStrengthSquared
    ) -> QuantityArray[VoltageSquared]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Area], other: ElectricFluxDensity
    ) -> QuantityArray[Charge]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Area], other: EnergyDensity
    ) -> QuantityArray[Force]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Area], other: Fluence
    ) -> QuantityArray[Energy]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Area], other: Frequency
    ) -> QuantityArray[KinematicViscosity]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Area], other: HeatFlux
    ) -> QuantityArray[Power]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Area], other: Illuminance
    ) -> QuantityArray[LuminousFlux]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Area], other: Length
    ) -> QuantityArray[Volume]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Area], other: Luminance
    ) -> QuantityArray[LuminousIntensity]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Area], other: LuminousExposure
    ) -> QuantityArray[LuminousEnergy]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Area], other: MagneticFluxDensity
    ) -> QuantityArray[MagneticFlux]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Area], other: Mass
    ) -> QuantityArray[MomentOfInertia]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Area], other: Pressure
    ) -> QuantityArray[Force]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Area], other: Proportion
    ) -> QuantityArray[Area]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Area], other: ResistancePerLength
    ) -> QuantityArray[ElectricalResistivity]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Area], other: SurfaceActivity
    ) -> QuantityArray[Activity]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Area], other: SurfaceChargeDensity
    ) -> QuantityArray[Charge]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Area], other: SurfaceTension
    ) -> QuantityArray[Energy]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Area], other: TemperatureGradient
    ) -> QuantityArray[LengthTemperature]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Area], other: Velocity
    ) -> QuantityArray[VolumetricFlowRate]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Area], other: VolumeChargeDensity
    ) -> QuantityArray[LinearChargeDensity]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[BaudRate], other: Proportion
    ) -> QuantityArray[BaudRate]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[BaudRate], other: Time
    ) -> NDArray[np.float64]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Capacitance], other: ElectricFieldStrength
    ) -> QuantityArray[LinearChargeDensity]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Capacitance], other: ElectricFieldStrengthSquared
    ) -> QuantityArray[SurfaceTension]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Capacitance], other: Frequency
    ) -> QuantityArray[Conductance]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Capacitance], other: Inductance
    ) -> QuantityArray[TimeSquared]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Capacitance], other: Proportion
    ) -> QuantityArray[Capacitance]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Capacitance], other: Resistance
    ) -> QuantityArray[Time]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Capacitance], other: Voltage
    ) -> QuantityArray[Charge]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Capacitance], other: VoltageSquared
    ) -> QuantityArray[Energy]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[CatalyticActivity], other: Proportion
    ) -> QuantityArray[CatalyticActivity]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Charge], other: ElectricFieldStrength
    ) -> QuantityArray[Force]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Charge], other: EntitiesPerAmount
    ) -> QuantityArray[MolarCharge]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Charge], other: Frequency
    ) -> QuantityArray[Current]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Charge], other: MagneticFluxDensity
    ) -> QuantityArray[MassFlowRate]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Charge], other: Proportion
    ) -> QuantityArray[Charge]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Charge], other: Resistance
    ) -> QuantityArray[MagneticFlux]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Charge], other: SpecificActivity
    ) -> QuantityArray[SpecificCurrent]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Charge], other: SurfaceActivity
    ) -> QuantityArray[CurrentDensity]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Charge], other: Voltage
    ) -> QuantityArray[Energy]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Conductance], other: ElectricFieldStrength
    ) -> QuantityArray[MagneticFieldStrength]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Conductance], other: ElectricFieldStrengthSquared
    ) -> QuantityArray[HeatFlux]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Conductance], other: ElectricalResistivity
    ) -> QuantityArray[Length]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Conductance], other: Inductance
    ) -> QuantityArray[Time]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Conductance], other: MagneticFlux
    ) -> QuantityArray[Charge]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Conductance], other: MagneticFluxDensity
    ) -> QuantityArray[SurfaceChargeDensity]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Conductance], other: Power
    ) -> QuantityArray[CurrentSquared]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Conductance], other: Proportion
    ) -> QuantityArray[Conductance]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Conductance], other: Resistance
    ) -> NDArray[np.float64]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Conductance], other: Time
    ) -> QuantityArray[Capacitance]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Conductance], other: Voltage
    ) -> QuantityArray[Current]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Conductance], other: VoltageSquared
    ) -> QuantityArray[Power]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Current], other: Current
    ) -> QuantityArray[CurrentSquared]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Current], other: Inductance
    ) -> QuantityArray[MagneticFlux]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Current], other: MagneticFlux
    ) -> QuantityArray[Energy]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Current], other: MagneticFluxDensity
    ) -> QuantityArray[SurfaceTension]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Current], other: Proportion
    ) -> QuantityArray[Current]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Current], other: Resistance
    ) -> QuantityArray[Voltage]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Current], other: ResistancePerLength
    ) -> QuantityArray[ElectricFieldStrength]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Current], other: Time
    ) -> QuantityArray[Charge]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Current], other: Voltage
    ) -> QuantityArray[Power]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[CurrentDensity], other: Area
    ) -> QuantityArray[Current]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[CurrentDensity], other: ElectricalResistivity
    ) -> QuantityArray[ElectricFieldStrength]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[CurrentDensity], other: Inductance
    ) -> QuantityArray[MagneticFluxDensity]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[CurrentDensity], other: Length
    ) -> QuantityArray[MagneticFieldStrength]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[CurrentDensity], other: MagneticFlux
    ) -> QuantityArray[SurfaceTension]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[CurrentDensity], other: Proportion
    ) -> QuantityArray[CurrentDensity]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[CurrentDensity], other: Time
    ) -> QuantityArray[SurfaceChargeDensity]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[CurrentDensity], other: Voltage
    ) -> QuantityArray[HeatFlux]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[CurrentSquared], other: Inductance
    ) -> QuantityArray[Energy]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[CurrentSquared], other: Permeability
    ) -> QuantityArray[Force]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[CurrentSquared], other: Proportion
    ) -> QuantityArray[CurrentSquared]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[CurrentSquared], other: Resistance
    ) -> QuantityArray[Power]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Data], other: Frequency
    ) -> QuantityArray[DataRate]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Data], other: Proportion
    ) -> QuantityArray[Data]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[DataRate], other: Proportion
    ) -> QuantityArray[DataRate]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[DataRate], other: Time
    ) -> QuantityArray[Data]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Density], other: KinematicViscosity
    ) -> QuantityArray[DynamicViscosity]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Density], other: Molality
    ) -> QuantityArray[MolarConcentration]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Density], other: MolarVolume
    ) -> QuantityArray[MolarMass]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Density], other: Proportion
    ) -> QuantityArray[Density]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Density], other: SpecificActivity
    ) -> QuantityArray[ActivityConcentration]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Density], other: SpecificCharge
    ) -> QuantityArray[VolumeChargeDensity]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Density], other: SpecificEnergy
    ) -> QuantityArray[EnergyDensity]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Density], other: VelocitySquared
    ) -> QuantityArray[Pressure]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Density], other: Volume
    ) -> QuantityArray[Mass]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Density], other: VolumetricFlowRate
    ) -> QuantityArray[MassFlowRate]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[DynamicViscosity], other: Acceleration
    ) -> QuantityArray[HeatFlux]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[DynamicViscosity], other: Frequency
    ) -> QuantityArray[Stress]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[DynamicViscosity], other: KinematicViscosity
    ) -> QuantityArray[Force]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[DynamicViscosity], other: Length
    ) -> QuantityArray[MassFlowRate]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[DynamicViscosity], other: Proportion
    ) -> QuantityArray[DynamicViscosity]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[DynamicViscosity], other: SpecificCharge
    ) -> QuantityArray[MagneticFieldStrength]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[DynamicViscosity], other: SpecificHeatCapacity
    ) -> QuantityArray[ThermalConductivity]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[DynamicViscosity], other: Velocity
    ) -> QuantityArray[SurfaceTension]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[DynamicViscosity], other: VolumetricFlowRate
    ) -> QuantityArray[Energy]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[ElectricFieldStrength], other: Capacitance
    ) -> QuantityArray[LinearChargeDensity]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[ElectricFieldStrength], other: Charge
    ) -> QuantityArray[Force]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[ElectricFieldStrength], other: Conductance
    ) -> QuantityArray[MagneticFieldStrength]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[ElectricFieldStrength],
        other: ElectricFieldStrength,
    ) -> QuantityArray[ElectricFieldStrengthSquared]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[ElectricFieldStrength], other: ElectricFluxDensity
    ) -> QuantityArray[EnergyDensity]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[ElectricFieldStrength],
        other: ElectricalConductivity,
    ) -> QuantityArray[CurrentDensity]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[ElectricFieldStrength], other: Length
    ) -> QuantityArray[Voltage]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[ElectricFieldStrength], other: LinearChargeDensity
    ) -> QuantityArray[SurfaceTension]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[ElectricFieldStrength],
        other: MagneticFieldStrength,
    ) -> QuantityArray[HeatFlux]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[ElectricFieldStrength], other: Permittivity
    ) -> QuantityArray[ElectricFluxDensity]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[ElectricFieldStrength], other: Proportion
    ) -> QuantityArray[ElectricFieldStrength]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[ElectricFieldStrength], other: SpecificCharge
    ) -> QuantityArray[Acceleration]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[ElectricFieldStrength], other: SpecificCurrent
    ) -> QuantityArray[Jerk]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[ElectricFieldStrengthSquared], other: Area
    ) -> QuantityArray[VoltageSquared]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[ElectricFieldStrengthSquared], other: Capacitance
    ) -> QuantityArray[SurfaceTension]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[ElectricFieldStrengthSquared], other: Conductance
    ) -> QuantityArray[HeatFlux]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[ElectricFieldStrengthSquared], other: Permittivity
    ) -> QuantityArray[EnergyDensity]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[ElectricFieldStrengthSquared], other: Proportion
    ) -> QuantityArray[ElectricFieldStrengthSquared]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[ElectricFluxDensity], other: Area
    ) -> QuantityArray[Charge]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[ElectricFluxDensity], other: ElectricFieldStrength
    ) -> QuantityArray[EnergyDensity]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[ElectricFluxDensity], other: Proportion
    ) -> QuantityArray[ElectricFluxDensity]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[ElectricalConductivity],
        other: ElectricFieldStrength,
    ) -> QuantityArray[CurrentDensity]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[ElectricalConductivity],
        other: ElectricalResistivity,
    ) -> NDArray[np.float64]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[ElectricalConductivity], other: Length
    ) -> QuantityArray[Conductance]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[ElectricalConductivity], other: MagneticFlux
    ) -> QuantityArray[LinearChargeDensity]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[ElectricalConductivity],
        other: MagneticFluxDensity,
    ) -> QuantityArray[VolumeChargeDensity]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[ElectricalConductivity], other: Proportion
    ) -> QuantityArray[ElectricalConductivity]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[ElectricalConductivity], other: Time
    ) -> QuantityArray[Permittivity]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[ElectricalConductivity], other: Voltage
    ) -> QuantityArray[MagneticFieldStrength]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[ElectricalResistivity], other: Conductance
    ) -> QuantityArray[Length]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[ElectricalResistivity], other: CurrentDensity
    ) -> QuantityArray[ElectricFieldStrength]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[ElectricalResistivity],
        other: ElectricalConductivity,
    ) -> NDArray[np.float64]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[ElectricalResistivity], other: LinearChargeDensity
    ) -> QuantityArray[MagneticFlux]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[ElectricalResistivity],
        other: MagneticFieldStrength,
    ) -> QuantityArray[Voltage]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[ElectricalResistivity], other: Permittivity
    ) -> QuantityArray[Time]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[ElectricalResistivity], other: Proportion
    ) -> QuantityArray[ElectricalResistivity]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[ElectricalResistivity], other: VolumeChargeDensity
    ) -> QuantityArray[MagneticFluxDensity]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Energy], other: EntitiesPerAmount
    ) -> QuantityArray[MolarEnergy]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Energy], other: Frequency
    ) -> QuantityArray[Power]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Energy], other: LuminousEfficacy
    ) -> QuantityArray[LuminousEnergy]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Energy], other: Proportion
    ) -> QuantityArray[Energy]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Energy], other: ReciprocalTemperature
    ) -> QuantityArray[HeatCapacity]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Energy], other: SpecificActivity
    ) -> QuantityArray[SpecificPower]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Energy], other: SurfaceActivity
    ) -> QuantityArray[HeatFlux]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[EnergyDensity], other: Area
    ) -> QuantityArray[Force]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[EnergyDensity], other: Length
    ) -> QuantityArray[SurfaceTension]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[EnergyDensity], other: MolarVolume
    ) -> QuantityArray[MolarEnergy]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[EnergyDensity], other: Proportion
    ) -> QuantityArray[EnergyDensity]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[EnergyDensity], other: Time
    ) -> QuantityArray[DynamicViscosity]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[EnergyDensity], other: Velocity
    ) -> QuantityArray[HeatFlux]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[EnergyDensity], other: Volume
    ) -> QuantityArray[Energy]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[EnergyDensity], other: VolumetricFlowRate
    ) -> QuantityArray[Power]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[EntitiesPerAmount], other: AmountOfSubstance
    ) -> NDArray[np.float64]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[EntitiesPerAmount], other: Charge
    ) -> QuantityArray[MolarCharge]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[EntitiesPerAmount], other: Energy
    ) -> QuantityArray[MolarEnergy]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[EntitiesPerAmount], other: Entropy
    ) -> QuantityArray[MolarEntropy]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[EntitiesPerAmount], other: HeatCapacity
    ) -> QuantityArray[MolarHeatCapacity]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[EntitiesPerAmount], other: Mass
    ) -> QuantityArray[MolarMass]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[EntitiesPerAmount], other: MolarFlowRate
    ) -> QuantityArray[Frequency]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[EntitiesPerAmount], other: Proportion
    ) -> QuantityArray[EntitiesPerAmount]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[EntitiesPerAmount], other: Volume
    ) -> QuantityArray[MolarVolume]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Entropy], other: EntitiesPerAmount
    ) -> QuantityArray[MolarEntropy]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Entropy], other: Proportion
    ) -> QuantityArray[Entropy]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[EquivalentDose], other: Proportion
    ) -> QuantityArray[EquivalentDose]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[EquivalentDoseRate], other: Proportion
    ) -> QuantityArray[EquivalentDoseRate]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[EquivalentDoseRate], other: Time
    ) -> QuantityArray[EquivalentDose]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Exposure], other: Proportion
    ) -> QuantityArray[Exposure]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[ExposureRate], other: Proportion
    ) -> QuantityArray[ExposureRate]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[ExposureRate], other: Time
    ) -> QuantityArray[Exposure]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[FirstMomentOfMass], other: Acceleration
    ) -> QuantityArray[Energy]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[FirstMomentOfMass], other: AngularVelocity
    ) -> QuantityArray[Momentum]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[FirstMomentOfMass], other: Jerk
    ) -> QuantityArray[Power]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[FirstMomentOfMass], other: Length
    ) -> QuantityArray[MomentOfInertia]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[FirstMomentOfMass], other: Proportion
    ) -> QuantityArray[FirstMomentOfMass]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[FirstMomentOfMass], other: SpecificActivity
    ) -> QuantityArray[Velocity]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[FirstMomentOfMass], other: SurfaceActivity
    ) -> QuantityArray[DynamicViscosity]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Fluence], other: Area
    ) -> QuantityArray[Energy]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Fluence], other: Proportion
    ) -> QuantityArray[Fluence]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Force], other: Length
    ) -> QuantityArray[Energy]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Force], other: Proportion
    ) -> QuantityArray[Force]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Force], other: SpecificActivity
    ) -> QuantityArray[Jerk]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Force], other: Time
    ) -> QuantityArray[Impulse]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Force], other: TimeSquared
    ) -> QuantityArray[FirstMomentOfMass]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Force], other: Velocity
    ) -> QuantityArray[Power]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Frequency], other: Acceleration
    ) -> QuantityArray[Jerk]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Frequency], other: AmountOfSubstance
    ) -> QuantityArray[MolarFlowRate]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Frequency], other: AngularAcceleration
    ) -> QuantityArray[AngularJerk]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Frequency], other: AngularDisplacement
    ) -> QuantityArray[AngularVelocity]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Frequency], other: AngularMomentum
    ) -> QuantityArray[Torque]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Frequency], other: AngularVelocity
    ) -> QuantityArray[AngularAcceleration]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Frequency], other: Area
    ) -> QuantityArray[KinematicViscosity]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Frequency], other: Capacitance
    ) -> QuantityArray[Conductance]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Frequency], other: Charge
    ) -> QuantityArray[Current]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Frequency], other: Data
    ) -> QuantityArray[DataRate]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Frequency], other: DynamicViscosity
    ) -> QuantityArray[Stress]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Frequency], other: Energy
    ) -> QuantityArray[Power]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Frequency], other: Impulse
    ) -> QuantityArray[Force]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Frequency], other: Inductance
    ) -> QuantityArray[Resistance]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Frequency], other: Jerk
    ) -> QuantityArray[Snap]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Frequency], other: Length
    ) -> QuantityArray[Velocity]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Frequency], other: LinearChargeDensity
    ) -> QuantityArray[MagneticFieldStrength]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Frequency], other: LuminousEnergy
    ) -> QuantityArray[LuminousFlux]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Frequency], other: LuminousExposure
    ) -> QuantityArray[Illuminance]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Frequency], other: MagneticFlux
    ) -> QuantityArray[Voltage]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Frequency], other: Mass
    ) -> QuantityArray[MassFlowRate]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Frequency], other: MassFlowRate
    ) -> QuantityArray[SurfaceTension]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Frequency], other: Momentum
    ) -> QuantityArray[Force]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Frequency], other: Permeability
    ) -> QuantityArray[ResistancePerLength]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Frequency], other: Permittivity
    ) -> QuantityArray[ElectricalConductivity]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Frequency], other: Proportion
    ) -> QuantityArray[Frequency]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Frequency], other: SpecificCharge
    ) -> QuantityArray[SpecificCurrent]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Frequency], other: SpecificEnergy
    ) -> QuantityArray[SpecificPower]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Frequency], other: SurfaceChargeDensity
    ) -> QuantityArray[CurrentDensity]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Frequency], other: SurfaceTension
    ) -> QuantityArray[HeatFlux]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Frequency], other: TemperatureDelta
    ) -> QuantityArray[HeatingRate]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Frequency], other: Time
    ) -> NDArray[np.float64]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Frequency], other: TimeCubed
    ) -> QuantityArray[TimeSquared]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Frequency], other: TimeFourthPower
    ) -> QuantityArray[TimeCubed]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Frequency], other: TimeSquared
    ) -> QuantityArray[Time]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Frequency], other: Velocity
    ) -> QuantityArray[Acceleration]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Frequency], other: VelocitySquared
    ) -> QuantityArray[SpecificPower]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Frequency], other: Volume
    ) -> QuantityArray[VolumetricFlowRate]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[HeatCapacity], other: EntitiesPerAmount
    ) -> QuantityArray[MolarHeatCapacity]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[HeatCapacity], other: HeatingRate
    ) -> QuantityArray[Power]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[HeatCapacity], other: Proportion
    ) -> QuantityArray[HeatCapacity]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[HeatCapacity], other: TemperatureDelta
    ) -> QuantityArray[Energy]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[HeatCapacity], other: TemperatureGradient
    ) -> QuantityArray[Force]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[HeatFlux], other: Area
    ) -> QuantityArray[Power]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[HeatFlux], other: LuminousEfficacy
    ) -> QuantityArray[Illuminance]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[HeatFlux], other: Proportion
    ) -> QuantityArray[HeatFlux]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[HeatFlux], other: Resistance
    ) -> QuantityArray[ElectricFieldStrengthSquared]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[HeatFlux], other: Time
    ) -> QuantityArray[Fluence]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[HeatFlux], other: TimeCubed
    ) -> QuantityArray[Mass]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[HeatFlux], other: TimeSquared
    ) -> QuantityArray[MassFlowRate]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[HeatingRate], other: HeatCapacity
    ) -> QuantityArray[Power]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[HeatingRate], other: Proportion
    ) -> QuantityArray[HeatingRate]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[HeatingRate], other: ReciprocalTemperature
    ) -> QuantityArray[Frequency]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[HeatingRate], other: SpecificHeatCapacity
    ) -> QuantityArray[SpecificPower]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[HeatingRate], other: Time
    ) -> QuantityArray[TemperatureDelta]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Illuminance], other: Area
    ) -> QuantityArray[LuminousFlux]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Illuminance], other: Proportion
    ) -> QuantityArray[Illuminance]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Illuminance], other: Time
    ) -> QuantityArray[LuminousExposure]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Impedance], other: Proportion
    ) -> QuantityArray[Impedance]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Impulse], other: Acceleration
    ) -> QuantityArray[Power]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Impulse], other: Frequency
    ) -> QuantityArray[Force]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Impulse], other: Proportion
    ) -> QuantityArray[Impulse]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Impulse], other: SpecificActivity
    ) -> QuantityArray[Acceleration]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Impulse], other: Time
    ) -> QuantityArray[FirstMomentOfMass]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Impulse], other: Velocity
    ) -> QuantityArray[Energy]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Inductance], other: Capacitance
    ) -> QuantityArray[TimeSquared]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Inductance], other: Conductance
    ) -> QuantityArray[Time]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Inductance], other: Current
    ) -> QuantityArray[MagneticFlux]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Inductance], other: CurrentDensity
    ) -> QuantityArray[MagneticFluxDensity]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Inductance], other: CurrentSquared
    ) -> QuantityArray[Energy]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Inductance], other: Frequency
    ) -> QuantityArray[Resistance]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Inductance], other: Proportion
    ) -> QuantityArray[Inductance]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Inductance], other: Velocity
    ) -> QuantityArray[ElectricalResistivity]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Jerk], other: FirstMomentOfMass
    ) -> QuantityArray[Power]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Jerk], other: Frequency
    ) -> QuantityArray[Snap]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Jerk], other: Length
    ) -> QuantityArray[SpecificPower]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Jerk], other: Proportion
    ) -> QuantityArray[Jerk]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Jerk], other: Time
    ) -> QuantityArray[Acceleration]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Jerk], other: TimeCubed
    ) -> QuantityArray[Length]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Jerk], other: TimeSquared
    ) -> QuantityArray[Velocity]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[KinematicViscosity], other: Density
    ) -> QuantityArray[DynamicViscosity]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[KinematicViscosity], other: DynamicViscosity
    ) -> QuantityArray[Force]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[KinematicViscosity], other: Length
    ) -> QuantityArray[VolumetricFlowRate]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[KinematicViscosity], other: LuminousExposure
    ) -> QuantityArray[LuminousFlux]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[KinematicViscosity], other: MagneticFluxDensity
    ) -> QuantityArray[Voltage]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[KinematicViscosity], other: MassFlowRate
    ) -> QuantityArray[Energy]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[KinematicViscosity], other: Permeability
    ) -> QuantityArray[ElectricalResistivity]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[KinematicViscosity], other: Proportion
    ) -> QuantityArray[KinematicViscosity]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[KinematicViscosity], other: SurfaceChargeDensity
    ) -> QuantityArray[Current]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[KinematicViscosity], other: SurfaceTension
    ) -> QuantityArray[Power]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[KinematicViscosity], other: Time
    ) -> QuantityArray[Area]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[KinematicViscosity], other: VolumeChargeDensity
    ) -> QuantityArray[MagneticFieldStrength]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Length], other: Acceleration
    ) -> QuantityArray[SpecificEnergy]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Length], other: ActivityConcentration
    ) -> QuantityArray[SurfaceActivity]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Length], other: AngularAcceleration
    ) -> QuantityArray[Acceleration]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Length], other: AngularDisplacement
    ) -> QuantityArray[Length]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Length], other: AngularJerk
    ) -> QuantityArray[Jerk]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Length], other: AngularVelocity
    ) -> QuantityArray[Velocity]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Length], other: AngularVelocitySquared
    ) -> QuantityArray[Acceleration]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Length], other: Area
    ) -> QuantityArray[Volume]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Length], other: CurrentDensity
    ) -> QuantityArray[MagneticFieldStrength]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Length], other: DynamicViscosity
    ) -> QuantityArray[MassFlowRate]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Length], other: ElectricFieldStrength
    ) -> QuantityArray[Voltage]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Length], other: ElectricalConductivity
    ) -> QuantityArray[Conductance]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Length], other: EnergyDensity
    ) -> QuantityArray[SurfaceTension]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Length], other: FirstMomentOfMass
    ) -> QuantityArray[MomentOfInertia]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Length], other: Force
    ) -> QuantityArray[Energy]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Length], other: Frequency
    ) -> QuantityArray[Velocity]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Length], other: Jerk
    ) -> QuantityArray[SpecificPower]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Length], other: KinematicViscosity
    ) -> QuantityArray[VolumetricFlowRate]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Length], other: Length
    ) -> QuantityArray[Area]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Length], other: LinearChargeDensity
    ) -> QuantityArray[Charge]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Length], other: MagneticFieldStrength
    ) -> QuantityArray[Current]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Length], other: Mass
    ) -> QuantityArray[FirstMomentOfMass]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Length], other: Permeability
    ) -> QuantityArray[Inductance]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Length], other: Permittivity
    ) -> QuantityArray[Capacitance]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Length], other: Pressure
    ) -> QuantityArray[SurfaceTension]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Length], other: Proportion
    ) -> QuantityArray[Length]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Length], other: Resistance
    ) -> QuantityArray[ElectricalResistivity]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Length], other: ResistancePerLength
    ) -> QuantityArray[Resistance]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Length], other: SurfaceChargeDensity
    ) -> QuantityArray[LinearChargeDensity]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Length], other: SurfaceTension
    ) -> QuantityArray[Force]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Length], other: TemperatureDelta
    ) -> QuantityArray[LengthTemperature]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Length], other: TemperatureGradient
    ) -> QuantityArray[TemperatureDelta]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Length], other: Velocity
    ) -> QuantityArray[KinematicViscosity]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Length], other: VolumeChargeDensity
    ) -> QuantityArray[SurfaceChargeDensity]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[LengthTemperature], other: Proportion
    ) -> QuantityArray[LengthTemperature]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[LengthTemperature], other: ReciprocalTemperature
    ) -> QuantityArray[Length]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[LengthTemperature], other: ThermalConductivity
    ) -> QuantityArray[Power]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[LinearChargeDensity], other: ElectricFieldStrength
    ) -> QuantityArray[SurfaceTension]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[LinearChargeDensity], other: ElectricalResistivity
    ) -> QuantityArray[MagneticFlux]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[LinearChargeDensity], other: Frequency
    ) -> QuantityArray[MagneticFieldStrength]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[LinearChargeDensity], other: Length
    ) -> QuantityArray[Charge]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[LinearChargeDensity], other: MagneticFluxDensity
    ) -> QuantityArray[DynamicViscosity]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[LinearChargeDensity], other: Proportion
    ) -> QuantityArray[LinearChargeDensity]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[LinearChargeDensity], other: ResistancePerLength
    ) -> QuantityArray[MagneticFluxDensity]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[LinearChargeDensity], other: Velocity
    ) -> QuantityArray[Current]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[LinearChargeDensity], other: Voltage
    ) -> QuantityArray[Force]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Luminance], other: Area
    ) -> QuantityArray[LuminousIntensity]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Luminance], other: Proportion
    ) -> QuantityArray[Luminance]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Luminance], other: SolidAngle
    ) -> QuantityArray[Illuminance]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[LuminousEfficacy], other: Energy
    ) -> QuantityArray[LuminousEnergy]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[LuminousEfficacy], other: HeatFlux
    ) -> QuantityArray[Illuminance]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[LuminousEfficacy], other: Power
    ) -> QuantityArray[LuminousFlux]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[LuminousEfficacy], other: Proportion
    ) -> QuantityArray[LuminousEfficacy]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[LuminousEfficacy], other: SurfaceTension
    ) -> QuantityArray[LuminousExposure]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[LuminousEnergy], other: Frequency
    ) -> QuantityArray[LuminousFlux]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[LuminousEnergy], other: Proportion
    ) -> QuantityArray[LuminousEnergy]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[LuminousEnergy], other: SurfaceActivity
    ) -> QuantityArray[Illuminance]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[LuminousExposure], other: Area
    ) -> QuantityArray[LuminousEnergy]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[LuminousExposure], other: Frequency
    ) -> QuantityArray[Illuminance]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[LuminousExposure], other: KinematicViscosity
    ) -> QuantityArray[LuminousFlux]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[LuminousExposure], other: Proportion
    ) -> QuantityArray[LuminousExposure]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[LuminousFlux], other: Proportion
    ) -> QuantityArray[LuminousFlux]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[LuminousFlux], other: Time
    ) -> QuantityArray[LuminousEnergy]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[LuminousIntensity], other: Proportion
    ) -> QuantityArray[LuminousIntensity]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[LuminousIntensity], other: SolidAngle
    ) -> QuantityArray[LuminousFlux]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[MagneticFieldStrength],
        other: ElectricFieldStrength,
    ) -> QuantityArray[HeatFlux]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[MagneticFieldStrength],
        other: ElectricalResistivity,
    ) -> QuantityArray[Voltage]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[MagneticFieldStrength], other: Length
    ) -> QuantityArray[Current]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[MagneticFieldStrength], other: MagneticFlux
    ) -> QuantityArray[Force]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[MagneticFieldStrength], other: MagneticFluxDensity
    ) -> QuantityArray[EnergyDensity]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[MagneticFieldStrength], other: Permeability
    ) -> QuantityArray[MagneticFluxDensity]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[MagneticFieldStrength], other: Proportion
    ) -> QuantityArray[MagneticFieldStrength]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[MagneticFieldStrength], other: Resistance
    ) -> QuantityArray[ElectricFieldStrength]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[MagneticFieldStrength], other: Time
    ) -> QuantityArray[LinearChargeDensity]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[MagneticFlux], other: Conductance
    ) -> QuantityArray[Charge]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[MagneticFlux], other: Current
    ) -> QuantityArray[Energy]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[MagneticFlux], other: CurrentDensity
    ) -> QuantityArray[SurfaceTension]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[MagneticFlux], other: ElectricalConductivity
    ) -> QuantityArray[LinearChargeDensity]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[MagneticFlux], other: Frequency
    ) -> QuantityArray[Voltage]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[MagneticFlux], other: MagneticFieldStrength
    ) -> QuantityArray[Force]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[MagneticFlux], other: Proportion
    ) -> QuantityArray[MagneticFlux]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[MagneticFlux], other: SpecificCharge
    ) -> QuantityArray[KinematicViscosity]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[MagneticFlux], other: SurfaceChargeDensity
    ) -> QuantityArray[MassFlowRate]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[MagneticFlux], other: VolumeChargeDensity
    ) -> QuantityArray[DynamicViscosity]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[MagneticFluxDensity], other: Area
    ) -> QuantityArray[MagneticFlux]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[MagneticFluxDensity], other: Charge
    ) -> QuantityArray[MassFlowRate]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[MagneticFluxDensity], other: Conductance
    ) -> QuantityArray[SurfaceChargeDensity]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[MagneticFluxDensity], other: Current
    ) -> QuantityArray[SurfaceTension]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[MagneticFluxDensity],
        other: ElectricalConductivity,
    ) -> QuantityArray[VolumeChargeDensity]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[MagneticFluxDensity], other: KinematicViscosity
    ) -> QuantityArray[Voltage]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[MagneticFluxDensity], other: LinearChargeDensity
    ) -> QuantityArray[DynamicViscosity]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[MagneticFluxDensity], other: MagneticFieldStrength
    ) -> QuantityArray[EnergyDensity]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[MagneticFluxDensity], other: Proportion
    ) -> QuantityArray[MagneticFluxDensity]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[MagneticFluxDensity], other: SpecificCharge
    ) -> QuantityArray[Frequency]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[MagneticFluxDensity], other: Velocity
    ) -> QuantityArray[ElectricFieldStrength]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Magnetization], other: Proportion
    ) -> QuantityArray[Magnetization]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Mass], other: Acceleration
    ) -> QuantityArray[Force]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Mass], other: Area
    ) -> QuantityArray[MomentOfInertia]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Mass], other: EntitiesPerAmount
    ) -> QuantityArray[MolarMass]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Mass], other: Frequency
    ) -> QuantityArray[MassFlowRate]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Mass], other: Length
    ) -> QuantityArray[FirstMomentOfMass]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Mass], other: Molality
    ) -> QuantityArray[AmountOfSubstance]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Mass], other: Proportion
    ) -> QuantityArray[Mass]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Mass], other: SpecificActivity
    ) -> QuantityArray[Activity]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Mass], other: SpecificCharge
    ) -> QuantityArray[Charge]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Mass], other: SpecificCurrent
    ) -> QuantityArray[Current]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Mass], other: SpecificEnergy
    ) -> QuantityArray[Energy]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Mass], other: SpecificEntropy
    ) -> QuantityArray[Entropy]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Mass], other: SpecificHeatCapacity
    ) -> QuantityArray[HeatCapacity]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Mass], other: SpecificPower
    ) -> QuantityArray[Power]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Mass], other: Velocity
    ) -> QuantityArray[Momentum]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Mass], other: VelocitySquared
    ) -> QuantityArray[Energy]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[MassFlowRate], other: Frequency
    ) -> QuantityArray[SurfaceTension]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[MassFlowRate], other: KinematicViscosity
    ) -> QuantityArray[Energy]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[MassFlowRate], other: Molality
    ) -> QuantityArray[MolarFlowRate]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[MassFlowRate], other: Proportion
    ) -> QuantityArray[MassFlowRate]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[MassFlowRate], other: SpecificCharge
    ) -> QuantityArray[Current]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[MassFlowRate], other: SpecificEnergy
    ) -> QuantityArray[Power]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[MassFlowRate], other: Time
    ) -> QuantityArray[Mass]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[MassFlowRate], other: Velocity
    ) -> QuantityArray[Force]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[MassFlowRate], other: VelocitySquared
    ) -> QuantityArray[Power]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Molality], other: Density
    ) -> QuantityArray[MolarConcentration]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Molality], other: Mass
    ) -> QuantityArray[AmountOfSubstance]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Molality], other: MassFlowRate
    ) -> QuantityArray[MolarFlowRate]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Molality], other: MolarCharge
    ) -> QuantityArray[SpecificCharge]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Molality], other: MolarHeatCapacity
    ) -> QuantityArray[SpecificHeatCapacity]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Molality], other: MolarMass
    ) -> NDArray[np.float64]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Molality], other: Proportion
    ) -> QuantityArray[Molality]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[MolarCharge], other: AmountOfSubstance
    ) -> QuantityArray[Charge]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[MolarCharge], other: Molality
    ) -> QuantityArray[SpecificCharge]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[MolarCharge], other: MolarConcentration
    ) -> QuantityArray[VolumeChargeDensity]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[MolarCharge], other: MolarFlowRate
    ) -> QuantityArray[Current]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[MolarCharge], other: Proportion
    ) -> QuantityArray[MolarCharge]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[MolarCharge], other: Voltage
    ) -> QuantityArray[MolarEnergy]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[MolarConcentration], other: MolarCharge
    ) -> QuantityArray[VolumeChargeDensity]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[MolarConcentration], other: MolarMass
    ) -> QuantityArray[Density]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[MolarConcentration], other: MolarVolume
    ) -> NDArray[np.float64]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[MolarConcentration], other: Proportion
    ) -> QuantityArray[MolarConcentration]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[MolarConcentration], other: Volume
    ) -> QuantityArray[AmountOfSubstance]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[MolarConcentration], other: VolumetricFlowRate
    ) -> QuantityArray[MolarFlowRate]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[MolarEnergy], other: AmountOfSubstance
    ) -> QuantityArray[Energy]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[MolarEnergy], other: MolarFlowRate
    ) -> QuantityArray[Power]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[MolarEnergy], other: Proportion
    ) -> QuantityArray[MolarEnergy]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[MolarEnergy], other: ReciprocalTemperature
    ) -> QuantityArray[MolarHeatCapacity]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[MolarEntropy], other: AmountOfSubstance
    ) -> QuantityArray[Entropy]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[MolarEntropy], other: Proportion
    ) -> QuantityArray[MolarEntropy]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[MolarFlowRate], other: EntitiesPerAmount
    ) -> QuantityArray[Frequency]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[MolarFlowRate], other: MolarCharge
    ) -> QuantityArray[Current]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[MolarFlowRate], other: MolarEnergy
    ) -> QuantityArray[Power]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[MolarFlowRate], other: MolarMass
    ) -> QuantityArray[MassFlowRate]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[MolarFlowRate], other: MolarVolume
    ) -> QuantityArray[VolumetricFlowRate]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[MolarFlowRate], other: Proportion
    ) -> QuantityArray[MolarFlowRate]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[MolarFlowRate], other: Time
    ) -> QuantityArray[AmountOfSubstance]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[MolarHeatCapacity], other: AmountOfSubstance
    ) -> QuantityArray[HeatCapacity]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[MolarHeatCapacity], other: Molality
    ) -> QuantityArray[SpecificHeatCapacity]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[MolarHeatCapacity], other: Proportion
    ) -> QuantityArray[MolarHeatCapacity]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[MolarHeatCapacity], other: TemperatureDelta
    ) -> QuantityArray[MolarEnergy]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[MolarMass], other: AmountOfSubstance
    ) -> QuantityArray[Mass]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[MolarMass], other: Molality
    ) -> NDArray[np.float64]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[MolarMass], other: MolarConcentration
    ) -> QuantityArray[Density]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[MolarMass], other: MolarFlowRate
    ) -> QuantityArray[MassFlowRate]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[MolarMass], other: Proportion
    ) -> QuantityArray[MolarMass]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[MolarMass], other: SpecificCharge
    ) -> QuantityArray[MolarCharge]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[MolarMass], other: SpecificEnergy
    ) -> QuantityArray[MolarEnergy]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[MolarMass], other: SpecificHeatCapacity
    ) -> QuantityArray[MolarHeatCapacity]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[MolarMass], other: VelocitySquared
    ) -> QuantityArray[MolarEnergy]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[MolarVolume], other: AmountOfSubstance
    ) -> QuantityArray[Volume]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[MolarVolume], other: Density
    ) -> QuantityArray[MolarMass]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[MolarVolume], other: EnergyDensity
    ) -> QuantityArray[MolarEnergy]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[MolarVolume], other: MolarConcentration
    ) -> NDArray[np.float64]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[MolarVolume], other: MolarFlowRate
    ) -> QuantityArray[VolumetricFlowRate]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[MolarVolume], other: Pressure
    ) -> QuantityArray[MolarEnergy]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[MolarVolume], other: Proportion
    ) -> QuantityArray[MolarVolume]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[MolarVolume], other: VolumeChargeDensity
    ) -> QuantityArray[MolarCharge]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[MomentOfInertia], other: AngularAcceleration
    ) -> QuantityArray[Torque]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[MomentOfInertia], other: AngularVelocity
    ) -> QuantityArray[AngularMomentum]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[MomentOfInertia], other: AngularVelocitySquared
    ) -> QuantityArray[Energy]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[MomentOfInertia], other: Proportion
    ) -> QuantityArray[MomentOfInertia]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Momentum], other: Acceleration
    ) -> QuantityArray[Power]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Momentum], other: AngularVelocity
    ) -> QuantityArray[Force]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Momentum], other: Frequency
    ) -> QuantityArray[Force]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Momentum], other: Proportion
    ) -> QuantityArray[Momentum]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Momentum], other: SpecificActivity
    ) -> QuantityArray[Acceleration]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Momentum], other: Time
    ) -> QuantityArray[FirstMomentOfMass]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Momentum], other: Velocity
    ) -> QuantityArray[Energy]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Permeability], other: CurrentSquared
    ) -> QuantityArray[Force]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Permeability], other: Frequency
    ) -> QuantityArray[ResistancePerLength]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Permeability], other: KinematicViscosity
    ) -> QuantityArray[ElectricalResistivity]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Permeability], other: Length
    ) -> QuantityArray[Inductance]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Permeability], other: MagneticFieldStrength
    ) -> QuantityArray[MagneticFluxDensity]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Permeability], other: Proportion
    ) -> QuantityArray[Permeability]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Permeability], other: Velocity
    ) -> QuantityArray[Resistance]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Permittivity], other: ElectricFieldStrength
    ) -> QuantityArray[ElectricFluxDensity]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Permittivity], other: ElectricFieldStrengthSquared
    ) -> QuantityArray[EnergyDensity]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Permittivity], other: ElectricalResistivity
    ) -> QuantityArray[Time]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Permittivity], other: Frequency
    ) -> QuantityArray[ElectricalConductivity]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Permittivity], other: Length
    ) -> QuantityArray[Capacitance]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Permittivity], other: Proportion
    ) -> QuantityArray[Permittivity]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Permittivity], other: Velocity
    ) -> QuantityArray[Conductance]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Permittivity], other: Voltage
    ) -> QuantityArray[LinearChargeDensity]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Permittivity], other: VoltageSquared
    ) -> QuantityArray[Force]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Power], other: Conductance
    ) -> QuantityArray[CurrentSquared]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Power], other: LuminousEfficacy
    ) -> QuantityArray[LuminousFlux]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Power], other: Proportion
    ) -> QuantityArray[Power]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Power], other: Resistance
    ) -> QuantityArray[VoltageSquared]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Power], other: Time
    ) -> QuantityArray[Energy]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Pressure], other: Area
    ) -> QuantityArray[Force]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Pressure], other: Length
    ) -> QuantityArray[SurfaceTension]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Pressure], other: MolarVolume
    ) -> QuantityArray[MolarEnergy]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Pressure], other: Proportion
    ) -> QuantityArray[Pressure]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Pressure], other: Time
    ) -> QuantityArray[DynamicViscosity]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Pressure], other: Velocity
    ) -> QuantityArray[HeatFlux]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Pressure], other: Volume
    ) -> QuantityArray[Energy]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Pressure], other: VolumetricFlowRate
    ) -> QuantityArray[Power]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Proportion], other: AbsorbedDose
    ) -> QuantityArray[AbsorbedDose]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Proportion], other: AbsorbedDoseRate
    ) -> QuantityArray[AbsorbedDoseRate]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Proportion], other: Acceleration
    ) -> QuantityArray[Acceleration]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Proportion], other: Activity
    ) -> QuantityArray[Activity]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Proportion], other: ActivityConcentration
    ) -> QuantityArray[ActivityConcentration]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Proportion], other: AmountOfSubstance
    ) -> QuantityArray[AmountOfSubstance]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Proportion], other: AngularAcceleration
    ) -> QuantityArray[AngularAcceleration]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Proportion], other: AngularDisplacement
    ) -> QuantityArray[AngularDisplacement]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Proportion], other: AngularJerk
    ) -> QuantityArray[AngularJerk]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Proportion], other: AngularMomentum
    ) -> QuantityArray[AngularMomentum]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Proportion], other: AngularVelocity
    ) -> QuantityArray[AngularVelocity]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Proportion], other: AngularVelocitySquared
    ) -> QuantityArray[AngularVelocitySquared]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Proportion], other: ApparentPower
    ) -> QuantityArray[ApparentPower]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Proportion], other: Area
    ) -> QuantityArray[Area]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Proportion], other: BaudRate
    ) -> QuantityArray[BaudRate]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Proportion], other: Capacitance
    ) -> QuantityArray[Capacitance]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Proportion], other: CatalyticActivity
    ) -> QuantityArray[CatalyticActivity]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Proportion], other: Charge
    ) -> QuantityArray[Charge]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Proportion], other: Conductance
    ) -> QuantityArray[Conductance]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Proportion], other: Current
    ) -> QuantityArray[Current]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Proportion], other: CurrentDensity
    ) -> QuantityArray[CurrentDensity]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Proportion], other: CurrentSquared
    ) -> QuantityArray[CurrentSquared]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Proportion], other: Data
    ) -> QuantityArray[Data]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Proportion], other: DataRate
    ) -> QuantityArray[DataRate]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Proportion], other: Density
    ) -> QuantityArray[Density]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Proportion], other: DynamicViscosity
    ) -> QuantityArray[DynamicViscosity]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Proportion], other: ElectricFieldStrength
    ) -> QuantityArray[ElectricFieldStrength]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Proportion], other: ElectricFieldStrengthSquared
    ) -> QuantityArray[ElectricFieldStrengthSquared]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Proportion], other: ElectricFluxDensity
    ) -> QuantityArray[ElectricFluxDensity]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Proportion], other: ElectricalConductivity
    ) -> QuantityArray[ElectricalConductivity]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Proportion], other: ElectricalResistivity
    ) -> QuantityArray[ElectricalResistivity]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Proportion], other: Energy
    ) -> QuantityArray[Energy]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Proportion], other: EnergyDensity
    ) -> QuantityArray[EnergyDensity]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Proportion], other: EntitiesPerAmount
    ) -> QuantityArray[EntitiesPerAmount]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Proportion], other: Entropy
    ) -> QuantityArray[Entropy]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Proportion], other: EquivalentDose
    ) -> QuantityArray[EquivalentDose]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Proportion], other: EquivalentDoseRate
    ) -> QuantityArray[EquivalentDoseRate]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Proportion], other: Exposure
    ) -> QuantityArray[Exposure]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Proportion], other: ExposureRate
    ) -> QuantityArray[ExposureRate]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Proportion], other: FirstMomentOfMass
    ) -> QuantityArray[FirstMomentOfMass]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Proportion], other: Fluence
    ) -> QuantityArray[Fluence]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Proportion], other: Force
    ) -> QuantityArray[Force]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Proportion], other: Frequency
    ) -> QuantityArray[Frequency]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Proportion], other: HeatCapacity
    ) -> QuantityArray[HeatCapacity]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Proportion], other: HeatFlux
    ) -> QuantityArray[HeatFlux]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Proportion], other: HeatingRate
    ) -> QuantityArray[HeatingRate]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Proportion], other: Illuminance
    ) -> QuantityArray[Illuminance]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Proportion], other: Impedance
    ) -> QuantityArray[Impedance]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Proportion], other: Impulse
    ) -> QuantityArray[Impulse]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Proportion], other: Inductance
    ) -> QuantityArray[Inductance]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Proportion], other: Jerk
    ) -> QuantityArray[Jerk]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Proportion], other: KinematicViscosity
    ) -> QuantityArray[KinematicViscosity]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Proportion], other: Length
    ) -> QuantityArray[Length]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Proportion], other: LengthTemperature
    ) -> QuantityArray[LengthTemperature]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Proportion], other: LinearChargeDensity
    ) -> QuantityArray[LinearChargeDensity]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Proportion], other: Luminance
    ) -> QuantityArray[Luminance]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Proportion], other: LuminousEfficacy
    ) -> QuantityArray[LuminousEfficacy]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Proportion], other: LuminousEnergy
    ) -> QuantityArray[LuminousEnergy]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Proportion], other: LuminousExposure
    ) -> QuantityArray[LuminousExposure]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Proportion], other: LuminousFlux
    ) -> QuantityArray[LuminousFlux]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Proportion], other: LuminousIntensity
    ) -> QuantityArray[LuminousIntensity]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Proportion], other: MagneticFieldStrength
    ) -> QuantityArray[MagneticFieldStrength]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Proportion], other: MagneticFlux
    ) -> QuantityArray[MagneticFlux]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Proportion], other: MagneticFluxDensity
    ) -> QuantityArray[MagneticFluxDensity]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Proportion], other: Magnetization
    ) -> QuantityArray[Magnetization]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Proportion], other: Mass
    ) -> QuantityArray[Mass]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Proportion], other: MassFlowRate
    ) -> QuantityArray[MassFlowRate]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Proportion], other: Molality
    ) -> QuantityArray[Molality]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Proportion], other: MolarCharge
    ) -> QuantityArray[MolarCharge]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Proportion], other: MolarConcentration
    ) -> QuantityArray[MolarConcentration]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Proportion], other: MolarEnergy
    ) -> QuantityArray[MolarEnergy]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Proportion], other: MolarEntropy
    ) -> QuantityArray[MolarEntropy]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Proportion], other: MolarFlowRate
    ) -> QuantityArray[MolarFlowRate]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Proportion], other: MolarHeatCapacity
    ) -> QuantityArray[MolarHeatCapacity]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Proportion], other: MolarMass
    ) -> QuantityArray[MolarMass]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Proportion], other: MolarVolume
    ) -> QuantityArray[MolarVolume]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Proportion], other: MomentOfInertia
    ) -> QuantityArray[MomentOfInertia]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Proportion], other: Momentum
    ) -> QuantityArray[Momentum]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Proportion], other: Permeability
    ) -> QuantityArray[Permeability]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Proportion], other: Permittivity
    ) -> QuantityArray[Permittivity]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Proportion], other: Power
    ) -> QuantityArray[Power]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Proportion], other: Pressure
    ) -> QuantityArray[Pressure]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Proportion], other: Proportion
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Proportion], other: Reactance
    ) -> QuantityArray[Reactance]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Proportion], other: ReactivePower
    ) -> QuantityArray[ReactivePower]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Proportion], other: ReciprocalTemperature
    ) -> QuantityArray[ReciprocalTemperature]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Proportion], other: Resistance
    ) -> QuantityArray[Resistance]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Proportion], other: ResistancePerLength
    ) -> QuantityArray[ResistancePerLength]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Proportion], other: SampleRate
    ) -> QuantityArray[SampleRate]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Proportion], other: SamplingPeriod
    ) -> QuantityArray[SamplingPeriod]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Proportion], other: Snap
    ) -> QuantityArray[Snap]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Proportion], other: SolidAngle
    ) -> QuantityArray[SolidAngle]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Proportion], other: SpecificActivity
    ) -> QuantityArray[SpecificActivity]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Proportion], other: SpecificCharge
    ) -> QuantityArray[SpecificCharge]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Proportion], other: SpecificCurrent
    ) -> QuantityArray[SpecificCurrent]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Proportion], other: SpecificEnergy
    ) -> QuantityArray[SpecificEnergy]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Proportion], other: SpecificEntropy
    ) -> QuantityArray[SpecificEntropy]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Proportion], other: SpecificHeatCapacity
    ) -> QuantityArray[SpecificHeatCapacity]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Proportion], other: SpecificPower
    ) -> QuantityArray[SpecificPower]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Proportion], other: Stress
    ) -> QuantityArray[Stress]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Proportion], other: SurfaceActivity
    ) -> QuantityArray[SurfaceActivity]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Proportion], other: SurfaceChargeDensity
    ) -> QuantityArray[SurfaceChargeDensity]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Proportion], other: SurfaceTension
    ) -> QuantityArray[SurfaceTension]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Proportion], other: TemperatureDelta
    ) -> QuantityArray[TemperatureDelta]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Proportion], other: TemperatureGradient
    ) -> QuantityArray[TemperatureGradient]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Proportion], other: ThermalConductivity
    ) -> QuantityArray[ThermalConductivity]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Proportion], other: Time
    ) -> QuantityArray[Time]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Proportion], other: TimeCubed
    ) -> QuantityArray[TimeCubed]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Proportion], other: TimeFourthPower
    ) -> QuantityArray[TimeFourthPower]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Proportion], other: TimeSquared
    ) -> QuantityArray[TimeSquared]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Proportion], other: Torque
    ) -> QuantityArray[Torque]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Proportion], other: Velocity
    ) -> QuantityArray[Velocity]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Proportion], other: VelocitySquared
    ) -> QuantityArray[VelocitySquared]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Proportion], other: Voltage
    ) -> QuantityArray[Voltage]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Proportion], other: VoltageSquared
    ) -> QuantityArray[VoltageSquared]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Proportion], other: Volume
    ) -> QuantityArray[Volume]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Proportion], other: VolumeChargeDensity
    ) -> QuantityArray[VolumeChargeDensity]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Proportion], other: VolumetricFlowRate
    ) -> QuantityArray[VolumetricFlowRate]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Reactance], other: Proportion
    ) -> QuantityArray[Reactance]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[ReactivePower], other: Proportion
    ) -> QuantityArray[ReactivePower]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[ReciprocalTemperature], other: Energy
    ) -> QuantityArray[HeatCapacity]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[ReciprocalTemperature], other: HeatingRate
    ) -> QuantityArray[Frequency]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[ReciprocalTemperature], other: LengthTemperature
    ) -> QuantityArray[Length]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[ReciprocalTemperature], other: MolarEnergy
    ) -> QuantityArray[MolarHeatCapacity]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[ReciprocalTemperature], other: Proportion
    ) -> QuantityArray[ReciprocalTemperature]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[ReciprocalTemperature], other: SpecificEnergy
    ) -> QuantityArray[SpecificHeatCapacity]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[ReciprocalTemperature], other: TemperatureDelta
    ) -> NDArray[np.float64]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[ReciprocalTemperature], other: VelocitySquared
    ) -> QuantityArray[SpecificHeatCapacity]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Resistance], other: Capacitance
    ) -> QuantityArray[Time]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Resistance], other: Charge
    ) -> QuantityArray[MagneticFlux]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Resistance], other: Conductance
    ) -> NDArray[np.float64]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Resistance], other: Current
    ) -> QuantityArray[Voltage]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Resistance], other: CurrentSquared
    ) -> QuantityArray[Power]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Resistance], other: HeatFlux
    ) -> QuantityArray[ElectricFieldStrengthSquared]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Resistance], other: Length
    ) -> QuantityArray[ElectricalResistivity]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Resistance], other: MagneticFieldStrength
    ) -> QuantityArray[ElectricFieldStrength]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Resistance], other: Power
    ) -> QuantityArray[VoltageSquared]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Resistance], other: Proportion
    ) -> QuantityArray[Resistance]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Resistance], other: SurfaceChargeDensity
    ) -> QuantityArray[MagneticFluxDensity]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Resistance], other: Time
    ) -> QuantityArray[Inductance]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[ResistancePerLength], other: Area
    ) -> QuantityArray[ElectricalResistivity]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[ResistancePerLength], other: Current
    ) -> QuantityArray[ElectricFieldStrength]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[ResistancePerLength], other: Length
    ) -> QuantityArray[Resistance]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[ResistancePerLength], other: LinearChargeDensity
    ) -> QuantityArray[MagneticFluxDensity]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[ResistancePerLength], other: Proportion
    ) -> QuantityArray[ResistancePerLength]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[ResistancePerLength], other: Time
    ) -> QuantityArray[Permeability]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[SampleRate], other: Proportion
    ) -> QuantityArray[SampleRate]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[SampleRate], other: SamplingPeriod
    ) -> NDArray[np.float64]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[SampleRate], other: Time
    ) -> NDArray[np.float64]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[SamplingPeriod], other: Proportion
    ) -> QuantityArray[SamplingPeriod]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[SamplingPeriod], other: SampleRate
    ) -> NDArray[np.float64]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Snap], other: Proportion
    ) -> QuantityArray[Snap]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Snap], other: Time
    ) -> QuantityArray[Jerk]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Snap], other: TimeCubed
    ) -> QuantityArray[Velocity]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Snap], other: TimeFourthPower
    ) -> QuantityArray[Length]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Snap], other: TimeSquared
    ) -> QuantityArray[Acceleration]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[SolidAngle], other: Luminance
    ) -> QuantityArray[Illuminance]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[SolidAngle], other: LuminousIntensity
    ) -> QuantityArray[LuminousFlux]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[SolidAngle], other: Proportion
    ) -> QuantityArray[SolidAngle]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[SpecificActivity], other: Charge
    ) -> QuantityArray[SpecificCurrent]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[SpecificActivity], other: Density
    ) -> QuantityArray[ActivityConcentration]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[SpecificActivity], other: Energy
    ) -> QuantityArray[SpecificPower]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[SpecificActivity], other: FirstMomentOfMass
    ) -> QuantityArray[Velocity]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[SpecificActivity], other: Force
    ) -> QuantityArray[Jerk]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[SpecificActivity], other: Impulse
    ) -> QuantityArray[Acceleration]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[SpecificActivity], other: Mass
    ) -> QuantityArray[Activity]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[SpecificActivity], other: Momentum
    ) -> QuantityArray[Acceleration]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[SpecificActivity], other: Proportion
    ) -> QuantityArray[SpecificActivity]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[SpecificCharge], other: Density
    ) -> QuantityArray[VolumeChargeDensity]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[SpecificCharge], other: DynamicViscosity
    ) -> QuantityArray[MagneticFieldStrength]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[SpecificCharge], other: ElectricFieldStrength
    ) -> QuantityArray[Acceleration]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[SpecificCharge], other: Frequency
    ) -> QuantityArray[SpecificCurrent]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[SpecificCharge], other: MagneticFlux
    ) -> QuantityArray[KinematicViscosity]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[SpecificCharge], other: MagneticFluxDensity
    ) -> QuantityArray[Frequency]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[SpecificCharge], other: Mass
    ) -> QuantityArray[Charge]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[SpecificCharge], other: MassFlowRate
    ) -> QuantityArray[Current]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[SpecificCharge], other: MolarMass
    ) -> QuantityArray[MolarCharge]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[SpecificCharge], other: Proportion
    ) -> QuantityArray[SpecificCharge]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[SpecificCurrent], other: ElectricFieldStrength
    ) -> QuantityArray[Jerk]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[SpecificCurrent], other: Mass
    ) -> QuantityArray[Current]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[SpecificCurrent], other: Proportion
    ) -> QuantityArray[SpecificCurrent]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[SpecificCurrent], other: Time
    ) -> QuantityArray[SpecificCharge]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[SpecificCurrent], other: Voltage
    ) -> QuantityArray[SpecificPower]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[SpecificEnergy], other: Density
    ) -> QuantityArray[EnergyDensity]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[SpecificEnergy], other: Frequency
    ) -> QuantityArray[SpecificPower]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[SpecificEnergy], other: Mass
    ) -> QuantityArray[Energy]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[SpecificEnergy], other: MassFlowRate
    ) -> QuantityArray[Power]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[SpecificEnergy], other: MolarMass
    ) -> QuantityArray[MolarEnergy]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[SpecificEnergy], other: Proportion
    ) -> QuantityArray[SpecificEnergy]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[SpecificEnergy], other: ReciprocalTemperature
    ) -> QuantityArray[SpecificHeatCapacity]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[SpecificEnergy], other: Time
    ) -> QuantityArray[KinematicViscosity]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[SpecificEnergy], other: TimeSquared
    ) -> QuantityArray[Area]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[SpecificEntropy], other: Mass
    ) -> QuantityArray[Entropy]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[SpecificEntropy], other: Proportion
    ) -> QuantityArray[SpecificEntropy]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[SpecificHeatCapacity], other: DynamicViscosity
    ) -> QuantityArray[ThermalConductivity]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[SpecificHeatCapacity], other: HeatingRate
    ) -> QuantityArray[SpecificPower]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[SpecificHeatCapacity], other: Mass
    ) -> QuantityArray[HeatCapacity]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[SpecificHeatCapacity], other: MolarMass
    ) -> QuantityArray[MolarHeatCapacity]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[SpecificHeatCapacity], other: Proportion
    ) -> QuantityArray[SpecificHeatCapacity]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[SpecificHeatCapacity], other: TemperatureDelta
    ) -> QuantityArray[SpecificEnergy]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[SpecificHeatCapacity], other: TemperatureGradient
    ) -> QuantityArray[Acceleration]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[SpecificPower], other: Mass
    ) -> QuantityArray[Power]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[SpecificPower], other: Proportion
    ) -> QuantityArray[SpecificPower]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[SpecificPower], other: Time
    ) -> QuantityArray[SpecificEnergy]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[SpecificPower], other: TimeCubed
    ) -> QuantityArray[Area]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[SpecificPower], other: TimeSquared
    ) -> QuantityArray[KinematicViscosity]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Stress], other: Proportion
    ) -> QuantityArray[Stress]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Stress], other: Time
    ) -> QuantityArray[DynamicViscosity]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[SurfaceActivity], other: Area
    ) -> QuantityArray[Activity]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[SurfaceActivity], other: Charge
    ) -> QuantityArray[CurrentDensity]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[SurfaceActivity], other: Energy
    ) -> QuantityArray[HeatFlux]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[SurfaceActivity], other: FirstMomentOfMass
    ) -> QuantityArray[DynamicViscosity]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[SurfaceActivity], other: LuminousEnergy
    ) -> QuantityArray[Illuminance]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[SurfaceActivity], other: Proportion
    ) -> QuantityArray[SurfaceActivity]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[SurfaceActivity], other: Volume
    ) -> QuantityArray[Velocity]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[SurfaceActivity], other: VolumetricFlowRate
    ) -> QuantityArray[Acceleration]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[SurfaceChargeDensity], other: Area
    ) -> QuantityArray[Charge]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[SurfaceChargeDensity], other: Frequency
    ) -> QuantityArray[CurrentDensity]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[SurfaceChargeDensity], other: KinematicViscosity
    ) -> QuantityArray[Current]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[SurfaceChargeDensity], other: Length
    ) -> QuantityArray[LinearChargeDensity]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[SurfaceChargeDensity], other: MagneticFlux
    ) -> QuantityArray[MassFlowRate]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[SurfaceChargeDensity], other: Proportion
    ) -> QuantityArray[SurfaceChargeDensity]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[SurfaceChargeDensity], other: Resistance
    ) -> QuantityArray[MagneticFluxDensity]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[SurfaceChargeDensity], other: Velocity
    ) -> QuantityArray[MagneticFieldStrength]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[SurfaceChargeDensity], other: Voltage
    ) -> QuantityArray[SurfaceTension]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[SurfaceTension], other: Area
    ) -> QuantityArray[Energy]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[SurfaceTension], other: Frequency
    ) -> QuantityArray[HeatFlux]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[SurfaceTension], other: KinematicViscosity
    ) -> QuantityArray[Power]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[SurfaceTension], other: Length
    ) -> QuantityArray[Force]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[SurfaceTension], other: LuminousEfficacy
    ) -> QuantityArray[LuminousExposure]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[SurfaceTension], other: Proportion
    ) -> QuantityArray[SurfaceTension]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[SurfaceTension], other: Time
    ) -> QuantityArray[MassFlowRate]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[SurfaceTension], other: TimeSquared
    ) -> QuantityArray[Mass]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[TemperatureDelta], other: Frequency
    ) -> QuantityArray[HeatingRate]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[TemperatureDelta], other: HeatCapacity
    ) -> QuantityArray[Energy]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[TemperatureDelta], other: Length
    ) -> QuantityArray[LengthTemperature]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[TemperatureDelta], other: MolarHeatCapacity
    ) -> QuantityArray[MolarEnergy]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[TemperatureDelta], other: Proportion
    ) -> QuantityArray[TemperatureDelta]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[TemperatureDelta], other: ReciprocalTemperature
    ) -> NDArray[np.float64]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[TemperatureDelta], other: SpecificHeatCapacity
    ) -> QuantityArray[SpecificEnergy]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[TemperatureGradient], other: Area
    ) -> QuantityArray[LengthTemperature]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[TemperatureGradient], other: HeatCapacity
    ) -> QuantityArray[Force]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[TemperatureGradient], other: Length
    ) -> QuantityArray[TemperatureDelta]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[TemperatureGradient], other: Proportion
    ) -> QuantityArray[TemperatureGradient]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[TemperatureGradient], other: SpecificHeatCapacity
    ) -> QuantityArray[Acceleration]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[TemperatureGradient], other: ThermalConductivity
    ) -> QuantityArray[HeatFlux]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[TemperatureGradient], other: Velocity
    ) -> QuantityArray[HeatingRate]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[ThermalConductivity], other: LengthTemperature
    ) -> QuantityArray[Power]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[ThermalConductivity], other: Proportion
    ) -> QuantityArray[ThermalConductivity]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[ThermalConductivity], other: TemperatureGradient
    ) -> QuantityArray[HeatFlux]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Time], other: AbsorbedDoseRate
    ) -> QuantityArray[AbsorbedDose]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Time], other: Acceleration
    ) -> QuantityArray[Velocity]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Time], other: AngularAcceleration
    ) -> QuantityArray[AngularVelocity]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Time], other: AngularJerk
    ) -> QuantityArray[AngularAcceleration]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Time], other: AngularVelocity
    ) -> QuantityArray[AngularDisplacement]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Time], other: BaudRate
    ) -> NDArray[np.float64]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Time], other: Conductance
    ) -> QuantityArray[Capacitance]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Time], other: Current
    ) -> QuantityArray[Charge]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Time], other: CurrentDensity
    ) -> QuantityArray[SurfaceChargeDensity]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Time], other: DataRate
    ) -> QuantityArray[Data]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Time], other: ElectricalConductivity
    ) -> QuantityArray[Permittivity]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Time], other: EnergyDensity
    ) -> QuantityArray[DynamicViscosity]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Time], other: EquivalentDoseRate
    ) -> QuantityArray[EquivalentDose]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Time], other: ExposureRate
    ) -> QuantityArray[Exposure]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Time], other: Force
    ) -> QuantityArray[Impulse]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Time], other: Frequency
    ) -> NDArray[np.float64]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Time], other: HeatFlux
    ) -> QuantityArray[Fluence]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Time], other: HeatingRate
    ) -> QuantityArray[TemperatureDelta]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Time], other: Illuminance
    ) -> QuantityArray[LuminousExposure]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Time], other: Impulse
    ) -> QuantityArray[FirstMomentOfMass]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Time], other: Jerk
    ) -> QuantityArray[Acceleration]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Time], other: KinematicViscosity
    ) -> QuantityArray[Area]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Time], other: LuminousFlux
    ) -> QuantityArray[LuminousEnergy]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Time], other: MagneticFieldStrength
    ) -> QuantityArray[LinearChargeDensity]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Time], other: MassFlowRate
    ) -> QuantityArray[Mass]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Time], other: MolarFlowRate
    ) -> QuantityArray[AmountOfSubstance]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Time], other: Momentum
    ) -> QuantityArray[FirstMomentOfMass]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Time], other: Power
    ) -> QuantityArray[Energy]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Time], other: Pressure
    ) -> QuantityArray[DynamicViscosity]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Time], other: Proportion
    ) -> QuantityArray[Time]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Time], other: Resistance
    ) -> QuantityArray[Inductance]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Time], other: ResistancePerLength
    ) -> QuantityArray[Permeability]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Time], other: SampleRate
    ) -> NDArray[np.float64]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Time], other: Snap
    ) -> QuantityArray[Jerk]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Time], other: SpecificCurrent
    ) -> QuantityArray[SpecificCharge]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Time], other: SpecificEnergy
    ) -> QuantityArray[KinematicViscosity]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Time], other: SpecificPower
    ) -> QuantityArray[SpecificEnergy]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Time], other: Stress
    ) -> QuantityArray[DynamicViscosity]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Time], other: SurfaceTension
    ) -> QuantityArray[MassFlowRate]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Time], other: Time
    ) -> QuantityArray[TimeSquared]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Time], other: TimeCubed
    ) -> QuantityArray[TimeFourthPower]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Time], other: TimeSquared
    ) -> QuantityArray[TimeCubed]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Time], other: Torque
    ) -> QuantityArray[AngularMomentum]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Time], other: Velocity
    ) -> QuantityArray[Length]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Time], other: VelocitySquared
    ) -> QuantityArray[KinematicViscosity]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Time], other: Voltage
    ) -> QuantityArray[MagneticFlux]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Time], other: VolumetricFlowRate
    ) -> QuantityArray[Volume]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[TimeCubed], other: AngularJerk
    ) -> QuantityArray[AngularDisplacement]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[TimeCubed], other: Frequency
    ) -> QuantityArray[TimeSquared]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[TimeCubed], other: HeatFlux
    ) -> QuantityArray[Mass]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[TimeCubed], other: Jerk
    ) -> QuantityArray[Length]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[TimeCubed], other: Proportion
    ) -> QuantityArray[TimeCubed]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[TimeCubed], other: Snap
    ) -> QuantityArray[Velocity]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[TimeCubed], other: SpecificPower
    ) -> QuantityArray[Area]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[TimeCubed], other: Time
    ) -> QuantityArray[TimeFourthPower]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[TimeFourthPower], other: Frequency
    ) -> QuantityArray[TimeCubed]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[TimeFourthPower], other: Proportion
    ) -> QuantityArray[TimeFourthPower]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[TimeFourthPower], other: Snap
    ) -> QuantityArray[Length]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[TimeSquared], other: Acceleration
    ) -> QuantityArray[Length]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[TimeSquared], other: AngularAcceleration
    ) -> QuantityArray[AngularDisplacement]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[TimeSquared], other: AngularJerk
    ) -> QuantityArray[AngularVelocity]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[TimeSquared], other: Force
    ) -> QuantityArray[FirstMomentOfMass]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[TimeSquared], other: Frequency
    ) -> QuantityArray[Time]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[TimeSquared], other: HeatFlux
    ) -> QuantityArray[MassFlowRate]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[TimeSquared], other: Jerk
    ) -> QuantityArray[Velocity]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[TimeSquared], other: Proportion
    ) -> QuantityArray[TimeSquared]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[TimeSquared], other: Snap
    ) -> QuantityArray[Acceleration]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[TimeSquared], other: SpecificEnergy
    ) -> QuantityArray[Area]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[TimeSquared], other: SpecificPower
    ) -> QuantityArray[KinematicViscosity]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[TimeSquared], other: SurfaceTension
    ) -> QuantityArray[Mass]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[TimeSquared], other: Time
    ) -> QuantityArray[TimeCubed]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[TimeSquared], other: TimeSquared
    ) -> QuantityArray[TimeFourthPower]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[TimeSquared], other: VelocitySquared
    ) -> QuantityArray[Area]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Torque], other: AngularDisplacement
    ) -> QuantityArray[Energy]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Torque], other: AngularVelocity
    ) -> QuantityArray[Power]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Torque], other: Proportion
    ) -> QuantityArray[Torque]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Torque], other: Time
    ) -> QuantityArray[AngularMomentum]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Velocity], other: Acceleration
    ) -> QuantityArray[SpecificPower]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Velocity], other: AngularVelocity
    ) -> QuantityArray[Acceleration]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Velocity], other: Area
    ) -> QuantityArray[VolumetricFlowRate]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Velocity], other: DynamicViscosity
    ) -> QuantityArray[SurfaceTension]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Velocity], other: EnergyDensity
    ) -> QuantityArray[HeatFlux]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Velocity], other: Force
    ) -> QuantityArray[Power]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Velocity], other: Frequency
    ) -> QuantityArray[Acceleration]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Velocity], other: Impulse
    ) -> QuantityArray[Energy]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Velocity], other: Inductance
    ) -> QuantityArray[ElectricalResistivity]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Velocity], other: Length
    ) -> QuantityArray[KinematicViscosity]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Velocity], other: LinearChargeDensity
    ) -> QuantityArray[Current]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Velocity], other: MagneticFluxDensity
    ) -> QuantityArray[ElectricFieldStrength]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Velocity], other: Mass
    ) -> QuantityArray[Momentum]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Velocity], other: MassFlowRate
    ) -> QuantityArray[Force]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Velocity], other: Momentum
    ) -> QuantityArray[Energy]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Velocity], other: Permeability
    ) -> QuantityArray[Resistance]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Velocity], other: Permittivity
    ) -> QuantityArray[Conductance]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Velocity], other: Pressure
    ) -> QuantityArray[HeatFlux]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Velocity], other: Proportion
    ) -> QuantityArray[Velocity]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Velocity], other: SurfaceChargeDensity
    ) -> QuantityArray[MagneticFieldStrength]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Velocity], other: TemperatureGradient
    ) -> QuantityArray[HeatingRate]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Velocity], other: Time
    ) -> QuantityArray[Length]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Velocity], other: Velocity
    ) -> QuantityArray[VelocitySquared]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Velocity], other: VolumeChargeDensity
    ) -> QuantityArray[CurrentDensity]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[VelocitySquared], other: Density
    ) -> QuantityArray[Pressure]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[VelocitySquared], other: Frequency
    ) -> QuantityArray[SpecificPower]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[VelocitySquared], other: Mass
    ) -> QuantityArray[Energy]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[VelocitySquared], other: MassFlowRate
    ) -> QuantityArray[Power]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[VelocitySquared], other: MolarMass
    ) -> QuantityArray[MolarEnergy]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[VelocitySquared], other: Proportion
    ) -> QuantityArray[VelocitySquared]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[VelocitySquared], other: ReciprocalTemperature
    ) -> QuantityArray[SpecificHeatCapacity]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[VelocitySquared], other: Time
    ) -> QuantityArray[KinematicViscosity]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[VelocitySquared], other: TimeSquared
    ) -> QuantityArray[Area]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Voltage], other: Capacitance
    ) -> QuantityArray[Charge]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Voltage], other: Charge
    ) -> QuantityArray[Energy]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Voltage], other: Conductance
    ) -> QuantityArray[Current]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Voltage], other: Current
    ) -> QuantityArray[Power]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Voltage], other: CurrentDensity
    ) -> QuantityArray[HeatFlux]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Voltage], other: ElectricalConductivity
    ) -> QuantityArray[MagneticFieldStrength]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Voltage], other: LinearChargeDensity
    ) -> QuantityArray[Force]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Voltage], other: MolarCharge
    ) -> QuantityArray[MolarEnergy]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Voltage], other: Permittivity
    ) -> QuantityArray[LinearChargeDensity]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Voltage], other: Proportion
    ) -> QuantityArray[Voltage]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Voltage], other: SpecificCurrent
    ) -> QuantityArray[SpecificPower]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Voltage], other: SurfaceChargeDensity
    ) -> QuantityArray[SurfaceTension]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Voltage], other: Time
    ) -> QuantityArray[MagneticFlux]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Voltage], other: Voltage
    ) -> QuantityArray[VoltageSquared]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[VoltageSquared], other: Capacitance
    ) -> QuantityArray[Energy]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[VoltageSquared], other: Conductance
    ) -> QuantityArray[Power]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[VoltageSquared], other: Permittivity
    ) -> QuantityArray[Force]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[VoltageSquared], other: Proportion
    ) -> QuantityArray[VoltageSquared]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Volume], other: ActivityConcentration
    ) -> QuantityArray[Activity]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Volume], other: Density
    ) -> QuantityArray[Mass]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Volume], other: EnergyDensity
    ) -> QuantityArray[Energy]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Volume], other: EntitiesPerAmount
    ) -> QuantityArray[MolarVolume]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Volume], other: Frequency
    ) -> QuantityArray[VolumetricFlowRate]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Volume], other: MolarConcentration
    ) -> QuantityArray[AmountOfSubstance]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Volume], other: Pressure
    ) -> QuantityArray[Energy]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Volume], other: Proportion
    ) -> QuantityArray[Volume]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Volume], other: SurfaceActivity
    ) -> QuantityArray[Velocity]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Volume], other: VolumeChargeDensity
    ) -> QuantityArray[Charge]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[VolumeChargeDensity], other: Area
    ) -> QuantityArray[LinearChargeDensity]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[VolumeChargeDensity], other: ElectricalResistivity
    ) -> QuantityArray[MagneticFluxDensity]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[VolumeChargeDensity], other: KinematicViscosity
    ) -> QuantityArray[MagneticFieldStrength]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[VolumeChargeDensity], other: Length
    ) -> QuantityArray[SurfaceChargeDensity]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[VolumeChargeDensity], other: MagneticFlux
    ) -> QuantityArray[DynamicViscosity]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[VolumeChargeDensity], other: MolarVolume
    ) -> QuantityArray[MolarCharge]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[VolumeChargeDensity], other: Proportion
    ) -> QuantityArray[VolumeChargeDensity]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[VolumeChargeDensity], other: Velocity
    ) -> QuantityArray[CurrentDensity]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[VolumeChargeDensity], other: Volume
    ) -> QuantityArray[Charge]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[VolumeChargeDensity], other: VolumetricFlowRate
    ) -> QuantityArray[Current]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[VolumetricFlowRate], other: Density
    ) -> QuantityArray[MassFlowRate]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[VolumetricFlowRate], other: DynamicViscosity
    ) -> QuantityArray[Energy]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[VolumetricFlowRate], other: EnergyDensity
    ) -> QuantityArray[Power]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[VolumetricFlowRate], other: MolarConcentration
    ) -> QuantityArray[MolarFlowRate]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[VolumetricFlowRate], other: Pressure
    ) -> QuantityArray[Power]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[VolumetricFlowRate], other: Proportion
    ) -> QuantityArray[VolumetricFlowRate]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[VolumetricFlowRate], other: SurfaceActivity
    ) -> QuantityArray[Acceleration]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[VolumetricFlowRate], other: Time
    ) -> QuantityArray[Volume]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[VolumetricFlowRate], other: VolumeChargeDensity
    ) -> QuantityArray[Current]: ...
    @overload
    def __rmul__(self, other: Numeric | Proportion) -> Self: ...
    def __rmul__(self, other: Any) -> Any:
        return self._operate("__rmul__", other)

    @overload  # type: ignore[performance-limit, unused-ignore]
    def __rtruediv__(
        self: _QuantityArrayOperators[AbsorbedDose], other: AbsorbedDose
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[AbsorbedDoseRate], other: AbsorbedDose
    ) -> QuantityArray[Time]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[AbsorbedDoseRate], other: AbsorbedDoseRate
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Acceleration], other: Acceleration
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Acceleration], other: Energy
    ) -> QuantityArray[FirstMomentOfMass]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Acceleration], other: Force
    ) -> QuantityArray[Mass]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Acceleration], other: HeatFlux
    ) -> QuantityArray[DynamicViscosity]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Acceleration], other: Jerk
    ) -> QuantityArray[Frequency]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Acceleration], other: Length
    ) -> QuantityArray[TimeSquared]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Acceleration], other: SpecificEnergy
    ) -> QuantityArray[Length]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Acceleration], other: SpecificPower
    ) -> QuantityArray[Velocity]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Acceleration], other: Velocity
    ) -> QuantityArray[Time]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Acceleration], other: VelocitySquared
    ) -> QuantityArray[Length]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Activity], other: Activity
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[ActivityConcentration], other: Activity
    ) -> QuantityArray[Volume]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[ActivityConcentration],
        other: ActivityConcentration,
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[ActivityConcentration], other: Frequency
    ) -> QuantityArray[Volume]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[ActivityConcentration], other: SurfaceActivity
    ) -> QuantityArray[Length]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[AmountOfSubstance], other: AmountOfSubstance
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[AmountOfSubstance], other: Charge
    ) -> QuantityArray[MolarCharge]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[AmountOfSubstance], other: Energy
    ) -> QuantityArray[MolarEnergy]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[AmountOfSubstance], other: Entropy
    ) -> QuantityArray[MolarEntropy]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[AmountOfSubstance], other: HeatCapacity
    ) -> QuantityArray[MolarHeatCapacity]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[AmountOfSubstance], other: Mass
    ) -> QuantityArray[MolarMass]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[AmountOfSubstance], other: MolarFlowRate
    ) -> QuantityArray[Frequency]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[AmountOfSubstance], other: Proportion
    ) -> QuantityArray[EntitiesPerAmount]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[AmountOfSubstance], other: Volume
    ) -> QuantityArray[MolarVolume]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[AngularAcceleration], other: Acceleration
    ) -> QuantityArray[Length]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[AngularAcceleration], other: AngularAcceleration
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[AngularAcceleration], other: AngularDisplacement
    ) -> QuantityArray[TimeSquared]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[AngularAcceleration], other: AngularJerk
    ) -> QuantityArray[Frequency]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[AngularAcceleration], other: AngularVelocity
    ) -> QuantityArray[Time]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[AngularAcceleration],
        other: AngularVelocitySquared,
    ) -> QuantityArray[AngularDisplacement]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[AngularAcceleration], other: Power
    ) -> QuantityArray[AngularMomentum]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[AngularAcceleration], other: Torque
    ) -> QuantityArray[MomentOfInertia]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[AngularDisplacement], other: AngularDisplacement
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[AngularDisplacement], other: AngularVelocity
    ) -> QuantityArray[Frequency]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[AngularDisplacement],
        other: AngularVelocitySquared,
    ) -> QuantityArray[AngularAcceleration]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[AngularDisplacement], other: Energy
    ) -> QuantityArray[Torque]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[AngularDisplacement], other: Length
    ) -> QuantityArray[Length]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[AngularJerk], other: AngularAcceleration
    ) -> QuantityArray[Time]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[AngularJerk], other: AngularDisplacement
    ) -> QuantityArray[TimeCubed]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[AngularJerk], other: AngularJerk
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[AngularJerk], other: AngularVelocity
    ) -> QuantityArray[TimeSquared]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[AngularJerk], other: Jerk
    ) -> QuantityArray[Length]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[AngularMomentum], other: AngularMomentum
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[AngularMomentum], other: Energy
    ) -> QuantityArray[AngularVelocity]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[AngularMomentum], other: Power
    ) -> QuantityArray[AngularAcceleration]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[AngularMomentum], other: Torque
    ) -> QuantityArray[Frequency]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[AngularVelocity], other: Acceleration
    ) -> QuantityArray[Velocity]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[AngularVelocity], other: AngularAcceleration
    ) -> QuantityArray[Frequency]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[AngularVelocity], other: AngularDisplacement
    ) -> QuantityArray[Time]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[AngularVelocity], other: AngularMomentum
    ) -> QuantityArray[MomentOfInertia]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[AngularVelocity], other: AngularVelocity
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[AngularVelocity], other: AngularVelocitySquared
    ) -> QuantityArray[AngularVelocity]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[AngularVelocity], other: Energy
    ) -> QuantityArray[AngularMomentum]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[AngularVelocity], other: Force
    ) -> QuantityArray[Momentum]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[AngularVelocity], other: Momentum
    ) -> QuantityArray[FirstMomentOfMass]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[AngularVelocity], other: Power
    ) -> QuantityArray[Torque]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[AngularVelocity], other: Velocity
    ) -> QuantityArray[Length]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[AngularVelocitySquared], other: Acceleration
    ) -> QuantityArray[Length]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[AngularVelocitySquared],
        other: AngularVelocitySquared,
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[AngularVelocitySquared], other: Energy
    ) -> QuantityArray[MomentOfInertia]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[ApparentPower], other: ApparentPower
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Area], other: Activity
    ) -> QuantityArray[SurfaceActivity]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Area], other: Area
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Area], other: Charge
    ) -> QuantityArray[SurfaceChargeDensity]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Area], other: Current
    ) -> QuantityArray[CurrentDensity]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Area], other: ElectricalResistivity
    ) -> QuantityArray[ResistancePerLength]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Area], other: Energy
    ) -> QuantityArray[Fluence]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Area], other: Force
    ) -> QuantityArray[Pressure]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Area], other: Frequency
    ) -> QuantityArray[SurfaceActivity]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Area], other: Impulse
    ) -> QuantityArray[DynamicViscosity]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Area], other: KinematicViscosity
    ) -> QuantityArray[Frequency]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Area], other: LengthTemperature
    ) -> QuantityArray[TemperatureGradient]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Area], other: LinearChargeDensity
    ) -> QuantityArray[VolumeChargeDensity]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Area], other: LuminousEnergy
    ) -> QuantityArray[LuminousExposure]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Area], other: LuminousFlux
    ) -> QuantityArray[Illuminance]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Area], other: LuminousIntensity
    ) -> QuantityArray[Luminance]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Area], other: MagneticFlux
    ) -> QuantityArray[MagneticFluxDensity]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Area], other: MomentOfInertia
    ) -> QuantityArray[Mass]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Area], other: Momentum
    ) -> QuantityArray[DynamicViscosity]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Area], other: Power
    ) -> QuantityArray[HeatFlux]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Area], other: VoltageSquared
    ) -> QuantityArray[ElectricFieldStrengthSquared]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Area], other: Volume
    ) -> QuantityArray[Length]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Area], other: VolumetricFlowRate
    ) -> QuantityArray[Velocity]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[BaudRate], other: BaudRate
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Capacitance], other: Capacitance
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Capacitance], other: Charge
    ) -> QuantityArray[Voltage]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Capacitance], other: Conductance
    ) -> QuantityArray[Frequency]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Capacitance], other: Energy
    ) -> QuantityArray[VoltageSquared]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Capacitance], other: LinearChargeDensity
    ) -> QuantityArray[ElectricFieldStrength]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Capacitance], other: SurfaceTension
    ) -> QuantityArray[ElectricFieldStrengthSquared]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Capacitance], other: Time
    ) -> QuantityArray[Resistance]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Capacitance], other: TimeSquared
    ) -> QuantityArray[Inductance]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[CatalyticActivity], other: CatalyticActivity
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Charge], other: Charge
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Charge], other: Current
    ) -> QuantityArray[Frequency]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Charge], other: CurrentDensity
    ) -> QuantityArray[SurfaceActivity]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Charge], other: Energy
    ) -> QuantityArray[Voltage]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Charge], other: Force
    ) -> QuantityArray[ElectricFieldStrength]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Charge], other: MagneticFlux
    ) -> QuantityArray[Resistance]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Charge], other: MassFlowRate
    ) -> QuantityArray[MagneticFluxDensity]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Charge], other: MolarCharge
    ) -> QuantityArray[EntitiesPerAmount]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Charge], other: SpecificCurrent
    ) -> QuantityArray[SpecificActivity]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Conductance], other: Capacitance
    ) -> QuantityArray[Time]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Conductance], other: Charge
    ) -> QuantityArray[MagneticFlux]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Conductance], other: Conductance
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Conductance], other: Current
    ) -> QuantityArray[Voltage]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Conductance], other: CurrentSquared
    ) -> QuantityArray[Power]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Conductance], other: HeatFlux
    ) -> QuantityArray[ElectricFieldStrengthSquared]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Conductance], other: Length
    ) -> QuantityArray[ElectricalResistivity]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Conductance], other: MagneticFieldStrength
    ) -> QuantityArray[ElectricFieldStrength]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Conductance], other: Power
    ) -> QuantityArray[VoltageSquared]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Conductance], other: Proportion
    ) -> QuantityArray[Resistance]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Conductance], other: SurfaceChargeDensity
    ) -> QuantityArray[MagneticFluxDensity]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Conductance], other: Time
    ) -> QuantityArray[Inductance]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Current], other: Charge
    ) -> QuantityArray[Time]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Current], other: Current
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Current], other: CurrentSquared
    ) -> QuantityArray[Current]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Current], other: ElectricFieldStrength
    ) -> QuantityArray[ResistancePerLength]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Current], other: Energy
    ) -> QuantityArray[MagneticFlux]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Current], other: MagneticFlux
    ) -> QuantityArray[Inductance]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Current], other: Power
    ) -> QuantityArray[Voltage]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Current], other: SurfaceTension
    ) -> QuantityArray[MagneticFluxDensity]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Current], other: Voltage
    ) -> QuantityArray[Resistance]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[CurrentDensity], other: Current
    ) -> QuantityArray[Area]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[CurrentDensity], other: CurrentDensity
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[CurrentDensity], other: ElectricFieldStrength
    ) -> QuantityArray[ElectricalResistivity]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[CurrentDensity], other: HeatFlux
    ) -> QuantityArray[Voltage]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[CurrentDensity], other: MagneticFieldStrength
    ) -> QuantityArray[Length]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[CurrentDensity], other: MagneticFluxDensity
    ) -> QuantityArray[Inductance]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[CurrentDensity], other: SurfaceChargeDensity
    ) -> QuantityArray[Time]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[CurrentDensity], other: SurfaceTension
    ) -> QuantityArray[MagneticFlux]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[CurrentSquared], other: CurrentSquared
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[CurrentSquared], other: Energy
    ) -> QuantityArray[Inductance]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[CurrentSquared], other: Force
    ) -> QuantityArray[Permeability]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[CurrentSquared], other: Power
    ) -> QuantityArray[Resistance]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Data], other: Data
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Data], other: DataRate
    ) -> QuantityArray[Frequency]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[DataRate], other: Data
    ) -> QuantityArray[Time]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[DataRate], other: DataRate
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Density], other: ActivityConcentration
    ) -> QuantityArray[SpecificActivity]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Density], other: Density
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Density], other: DynamicViscosity
    ) -> QuantityArray[KinematicViscosity]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Density], other: EnergyDensity
    ) -> QuantityArray[SpecificEnergy]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Density], other: Mass
    ) -> QuantityArray[Volume]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Density], other: MassFlowRate
    ) -> QuantityArray[VolumetricFlowRate]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Density], other: MolarConcentration
    ) -> QuantityArray[Molality]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Density], other: MolarMass
    ) -> QuantityArray[MolarVolume]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Density], other: Pressure
    ) -> QuantityArray[SpecificEnergy]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Density], other: VolumeChargeDensity
    ) -> QuantityArray[SpecificCharge]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[DynamicViscosity], other: DynamicViscosity
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[DynamicViscosity], other: Energy
    ) -> QuantityArray[VolumetricFlowRate]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[DynamicViscosity], other: EnergyDensity
    ) -> QuantityArray[Frequency]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[DynamicViscosity], other: Force
    ) -> QuantityArray[KinematicViscosity]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[DynamicViscosity], other: HeatFlux
    ) -> QuantityArray[Acceleration]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[DynamicViscosity], other: Impulse
    ) -> QuantityArray[Area]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[DynamicViscosity], other: MagneticFieldStrength
    ) -> QuantityArray[SpecificCharge]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[DynamicViscosity], other: MassFlowRate
    ) -> QuantityArray[Length]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[DynamicViscosity], other: Momentum
    ) -> QuantityArray[Area]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[DynamicViscosity], other: Pressure
    ) -> QuantityArray[Frequency]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[DynamicViscosity], other: Stress
    ) -> QuantityArray[Frequency]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[DynamicViscosity], other: SurfaceTension
    ) -> QuantityArray[Velocity]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[DynamicViscosity], other: ThermalConductivity
    ) -> QuantityArray[SpecificHeatCapacity]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[ElectricFieldStrength], other: Acceleration
    ) -> QuantityArray[SpecificCharge]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[ElectricFieldStrength], other: CurrentDensity
    ) -> QuantityArray[ElectricalConductivity]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[ElectricFieldStrength],
        other: ElectricFieldStrength,
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[ElectricFieldStrength],
        other: ElectricFieldStrengthSquared,
    ) -> QuantityArray[ElectricFieldStrength]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[ElectricFieldStrength], other: ElectricFluxDensity
    ) -> QuantityArray[Permittivity]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[ElectricFieldStrength], other: EnergyDensity
    ) -> QuantityArray[SurfaceChargeDensity]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[ElectricFieldStrength], other: Force
    ) -> QuantityArray[Charge]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[ElectricFieldStrength], other: HeatFlux
    ) -> QuantityArray[MagneticFieldStrength]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[ElectricFieldStrength], other: Jerk
    ) -> QuantityArray[SpecificCurrent]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[ElectricFieldStrength], other: LinearChargeDensity
    ) -> QuantityArray[Capacitance]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[ElectricFieldStrength],
        other: MagneticFieldStrength,
    ) -> QuantityArray[Conductance]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[ElectricFieldStrength], other: Pressure
    ) -> QuantityArray[SurfaceChargeDensity]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[ElectricFieldStrength],
        other: SurfaceChargeDensity,
    ) -> QuantityArray[Permittivity]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[ElectricFieldStrength], other: SurfaceTension
    ) -> QuantityArray[LinearChargeDensity]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[ElectricFieldStrength], other: Voltage
    ) -> QuantityArray[Length]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[ElectricFieldStrengthSquared],
        other: ElectricFieldStrengthSquared,
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[ElectricFieldStrengthSquared],
        other: EnergyDensity,
    ) -> QuantityArray[Permittivity]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[ElectricFieldStrengthSquared], other: HeatFlux
    ) -> QuantityArray[Conductance]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[ElectricFieldStrengthSquared], other: Pressure
    ) -> QuantityArray[Permittivity]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[ElectricFieldStrengthSquared],
        other: SurfaceTension,
    ) -> QuantityArray[Capacitance]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[ElectricFieldStrengthSquared],
        other: VoltageSquared,
    ) -> QuantityArray[Area]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[ElectricFluxDensity], other: ElectricFluxDensity
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[ElectricalConductivity], other: Conductance
    ) -> QuantityArray[Length]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[ElectricalConductivity], other: CurrentDensity
    ) -> QuantityArray[ElectricFieldStrength]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[ElectricalConductivity],
        other: ElectricalConductivity,
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[ElectricalConductivity],
        other: LinearChargeDensity,
    ) -> QuantityArray[MagneticFlux]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[ElectricalConductivity],
        other: MagneticFieldStrength,
    ) -> QuantityArray[Voltage]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[ElectricalConductivity], other: Permittivity
    ) -> QuantityArray[Time]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[ElectricalConductivity], other: Proportion
    ) -> QuantityArray[ElectricalResistivity]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[ElectricalConductivity],
        other: VolumeChargeDensity,
    ) -> QuantityArray[MagneticFluxDensity]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[ElectricalResistivity],
        other: ElectricFieldStrength,
    ) -> QuantityArray[CurrentDensity]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[ElectricalResistivity],
        other: ElectricalResistivity,
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[ElectricalResistivity], other: Length
    ) -> QuantityArray[Conductance]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[ElectricalResistivity], other: MagneticFlux
    ) -> QuantityArray[LinearChargeDensity]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[ElectricalResistivity], other: MagneticFluxDensity
    ) -> QuantityArray[VolumeChargeDensity]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[ElectricalResistivity], other: Proportion
    ) -> QuantityArray[ElectricalConductivity]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[ElectricalResistivity], other: Time
    ) -> QuantityArray[Permittivity]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[ElectricalResistivity], other: Voltage
    ) -> QuantityArray[MagneticFieldStrength]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Energy], other: Energy
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Energy], other: HeatCapacity
    ) -> QuantityArray[ReciprocalTemperature]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Energy], other: HeatFlux
    ) -> QuantityArray[SurfaceActivity]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Energy], other: LuminousEnergy
    ) -> QuantityArray[LuminousEfficacy]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Energy], other: MolarEnergy
    ) -> QuantityArray[EntitiesPerAmount]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Energy], other: Power
    ) -> QuantityArray[Frequency]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Energy], other: SpecificPower
    ) -> QuantityArray[SpecificActivity]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[EnergyDensity], other: DynamicViscosity
    ) -> QuantityArray[Time]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[EnergyDensity], other: Energy
    ) -> QuantityArray[Volume]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[EnergyDensity], other: EnergyDensity
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[EnergyDensity], other: Force
    ) -> QuantityArray[Area]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[EnergyDensity], other: HeatFlux
    ) -> QuantityArray[Velocity]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[EnergyDensity], other: MolarEnergy
    ) -> QuantityArray[MolarVolume]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[EnergyDensity], other: Power
    ) -> QuantityArray[VolumetricFlowRate]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[EnergyDensity], other: Pressure
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[EnergyDensity], other: SurfaceTension
    ) -> QuantityArray[Length]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[EntitiesPerAmount], other: EntitiesPerAmount
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[EntitiesPerAmount], other: Frequency
    ) -> QuantityArray[MolarFlowRate]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[EntitiesPerAmount], other: MolarCharge
    ) -> QuantityArray[Charge]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[EntitiesPerAmount], other: MolarEnergy
    ) -> QuantityArray[Energy]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[EntitiesPerAmount], other: MolarEntropy
    ) -> QuantityArray[Entropy]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[EntitiesPerAmount], other: MolarHeatCapacity
    ) -> QuantityArray[HeatCapacity]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[EntitiesPerAmount], other: MolarMass
    ) -> QuantityArray[Mass]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[EntitiesPerAmount], other: MolarVolume
    ) -> QuantityArray[Volume]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[EntitiesPerAmount], other: Proportion
    ) -> QuantityArray[AmountOfSubstance]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Entropy], other: Entropy
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Entropy], other: MolarEntropy
    ) -> QuantityArray[EntitiesPerAmount]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[EquivalentDose], other: EquivalentDose
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[EquivalentDoseRate], other: EquivalentDose
    ) -> QuantityArray[Time]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[EquivalentDoseRate], other: EquivalentDoseRate
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Exposure], other: Exposure
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[ExposureRate], other: Exposure
    ) -> QuantityArray[Time]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[ExposureRate], other: ExposureRate
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[FirstMomentOfMass], other: DynamicViscosity
    ) -> QuantityArray[SurfaceActivity]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[FirstMomentOfMass], other: Energy
    ) -> QuantityArray[Acceleration]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[FirstMomentOfMass], other: FirstMomentOfMass
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[FirstMomentOfMass], other: Impulse
    ) -> QuantityArray[Frequency]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[FirstMomentOfMass], other: MomentOfInertia
    ) -> QuantityArray[Length]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[FirstMomentOfMass], other: Momentum
    ) -> QuantityArray[Frequency]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[FirstMomentOfMass], other: Power
    ) -> QuantityArray[Jerk]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[FirstMomentOfMass], other: Velocity
    ) -> QuantityArray[SpecificActivity]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Fluence], other: Energy
    ) -> QuantityArray[Area]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Fluence], other: Fluence
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Force], other: Energy
    ) -> QuantityArray[Length]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Force], other: FirstMomentOfMass
    ) -> QuantityArray[TimeSquared]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Force], other: Force
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Force], other: Impulse
    ) -> QuantityArray[Time]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Force], other: Jerk
    ) -> QuantityArray[SpecificActivity]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Force], other: Momentum
    ) -> QuantityArray[Time]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Force], other: Power
    ) -> QuantityArray[Velocity]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Force], other: Torque
    ) -> QuantityArray[Length]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Frequency], other: Acceleration
    ) -> QuantityArray[Velocity]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Frequency], other: AngularAcceleration
    ) -> QuantityArray[AngularVelocity]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Frequency], other: AngularJerk
    ) -> QuantityArray[AngularAcceleration]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Frequency], other: AngularVelocity
    ) -> QuantityArray[AngularDisplacement]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Frequency], other: Conductance
    ) -> QuantityArray[Capacitance]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Frequency], other: Current
    ) -> QuantityArray[Charge]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Frequency], other: CurrentDensity
    ) -> QuantityArray[SurfaceChargeDensity]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Frequency], other: DataRate
    ) -> QuantityArray[Data]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Frequency], other: ElectricalConductivity
    ) -> QuantityArray[Permittivity]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Frequency], other: EnergyDensity
    ) -> QuantityArray[DynamicViscosity]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Frequency], other: Force
    ) -> QuantityArray[Impulse]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Frequency], other: Frequency
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Frequency], other: HeatFlux
    ) -> QuantityArray[SurfaceTension]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Frequency], other: HeatingRate
    ) -> QuantityArray[TemperatureDelta]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Frequency], other: Illuminance
    ) -> QuantityArray[LuminousExposure]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Frequency], other: Impulse
    ) -> QuantityArray[FirstMomentOfMass]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Frequency], other: Jerk
    ) -> QuantityArray[Acceleration]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Frequency], other: KinematicViscosity
    ) -> QuantityArray[Area]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Frequency], other: LuminousFlux
    ) -> QuantityArray[LuminousEnergy]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Frequency], other: MagneticFieldStrength
    ) -> QuantityArray[LinearChargeDensity]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Frequency], other: MassFlowRate
    ) -> QuantityArray[Mass]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Frequency], other: MolarFlowRate
    ) -> QuantityArray[AmountOfSubstance]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Frequency], other: Momentum
    ) -> QuantityArray[FirstMomentOfMass]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Frequency], other: Power
    ) -> QuantityArray[Energy]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Frequency], other: Pressure
    ) -> QuantityArray[DynamicViscosity]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Frequency], other: Proportion
    ) -> QuantityArray[Time]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Frequency], other: Resistance
    ) -> QuantityArray[Inductance]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Frequency], other: ResistancePerLength
    ) -> QuantityArray[Permeability]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Frequency], other: Snap
    ) -> QuantityArray[Jerk]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Frequency], other: SpecificCurrent
    ) -> QuantityArray[SpecificCharge]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Frequency], other: SpecificEnergy
    ) -> QuantityArray[KinematicViscosity]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Frequency], other: Stress
    ) -> QuantityArray[DynamicViscosity]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Frequency], other: SurfaceTension
    ) -> QuantityArray[MassFlowRate]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Frequency], other: Time
    ) -> QuantityArray[TimeSquared]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Frequency], other: TimeCubed
    ) -> QuantityArray[TimeFourthPower]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Frequency], other: TimeSquared
    ) -> QuantityArray[TimeCubed]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Frequency], other: Torque
    ) -> QuantityArray[AngularMomentum]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Frequency], other: Velocity
    ) -> QuantityArray[Length]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Frequency], other: VelocitySquared
    ) -> QuantityArray[KinematicViscosity]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Frequency], other: Voltage
    ) -> QuantityArray[MagneticFlux]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Frequency], other: VolumetricFlowRate
    ) -> QuantityArray[Volume]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[HeatCapacity], other: Energy
    ) -> QuantityArray[TemperatureDelta]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[HeatCapacity], other: Force
    ) -> QuantityArray[TemperatureGradient]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[HeatCapacity], other: HeatCapacity
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[HeatCapacity], other: MolarHeatCapacity
    ) -> QuantityArray[EntitiesPerAmount]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[HeatCapacity], other: Power
    ) -> QuantityArray[HeatingRate]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[HeatFlux], other: ElectricFieldStrengthSquared
    ) -> QuantityArray[Resistance]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[HeatFlux], other: Fluence
    ) -> QuantityArray[Time]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[HeatFlux], other: HeatFlux
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[HeatFlux], other: Illuminance
    ) -> QuantityArray[LuminousEfficacy]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[HeatFlux], other: Mass
    ) -> QuantityArray[TimeCubed]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[HeatFlux], other: MassFlowRate
    ) -> QuantityArray[TimeSquared]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[HeatFlux], other: Power
    ) -> QuantityArray[Area]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[HeatFlux], other: SurfaceTension
    ) -> QuantityArray[Time]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[HeatingRate], other: Frequency
    ) -> QuantityArray[ReciprocalTemperature]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[HeatingRate], other: HeatingRate
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[HeatingRate], other: Power
    ) -> QuantityArray[HeatCapacity]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[HeatingRate], other: SpecificPower
    ) -> QuantityArray[SpecificHeatCapacity]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[HeatingRate], other: TemperatureDelta
    ) -> QuantityArray[Time]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Illuminance], other: Illuminance
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Illuminance], other: LuminousExposure
    ) -> QuantityArray[Time]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Illuminance], other: LuminousFlux
    ) -> QuantityArray[Area]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Impedance], other: Impedance
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Impulse], other: Acceleration
    ) -> QuantityArray[SpecificActivity]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Impulse], other: Energy
    ) -> QuantityArray[Velocity]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Impulse], other: EnergyDensity
    ) -> QuantityArray[SurfaceActivity]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Impulse], other: FirstMomentOfMass
    ) -> QuantityArray[Time]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Impulse], other: Force
    ) -> QuantityArray[Frequency]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Impulse], other: Impulse
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Impulse], other: Momentum
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Impulse], other: Power
    ) -> QuantityArray[Acceleration]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Impulse], other: Pressure
    ) -> QuantityArray[SurfaceActivity]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Inductance], other: ElectricalResistivity
    ) -> QuantityArray[Velocity]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Inductance], other: Energy
    ) -> QuantityArray[CurrentSquared]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Inductance], other: Inductance
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Inductance], other: MagneticFlux
    ) -> QuantityArray[Current]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Inductance], other: MagneticFluxDensity
    ) -> QuantityArray[CurrentDensity]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Inductance], other: Resistance
    ) -> QuantityArray[Frequency]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Inductance], other: Time
    ) -> QuantityArray[Conductance]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Inductance], other: TimeSquared
    ) -> QuantityArray[Capacitance]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Jerk], other: Acceleration
    ) -> QuantityArray[Time]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Jerk], other: Jerk
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Jerk], other: Length
    ) -> QuantityArray[TimeCubed]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Jerk], other: Power
    ) -> QuantityArray[FirstMomentOfMass]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Jerk], other: Snap
    ) -> QuantityArray[Frequency]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Jerk], other: SpecificPower
    ) -> QuantityArray[Length]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Jerk], other: Velocity
    ) -> QuantityArray[TimeSquared]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[KinematicViscosity], other: Area
    ) -> QuantityArray[Time]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[KinematicViscosity], other: Current
    ) -> QuantityArray[SurfaceChargeDensity]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[KinematicViscosity], other: DynamicViscosity
    ) -> QuantityArray[Density]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[KinematicViscosity], other: ElectricalResistivity
    ) -> QuantityArray[Permeability]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[KinematicViscosity], other: Energy
    ) -> QuantityArray[MassFlowRate]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[KinematicViscosity], other: Force
    ) -> QuantityArray[DynamicViscosity]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[KinematicViscosity], other: KinematicViscosity
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[KinematicViscosity], other: LuminousFlux
    ) -> QuantityArray[LuminousExposure]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[KinematicViscosity], other: MagneticFieldStrength
    ) -> QuantityArray[VolumeChargeDensity]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[KinematicViscosity], other: Power
    ) -> QuantityArray[SurfaceTension]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[KinematicViscosity], other: SpecificEnergy
    ) -> QuantityArray[Frequency]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[KinematicViscosity], other: VelocitySquared
    ) -> QuantityArray[Frequency]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[KinematicViscosity], other: Voltage
    ) -> QuantityArray[MagneticFluxDensity]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[KinematicViscosity], other: VolumetricFlowRate
    ) -> QuantityArray[Length]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Length], other: Area
    ) -> QuantityArray[Length]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Length], other: Capacitance
    ) -> QuantityArray[Permittivity]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Length], other: Charge
    ) -> QuantityArray[LinearChargeDensity]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Length], other: Conductance
    ) -> QuantityArray[ElectricalConductivity]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Length], other: Current
    ) -> QuantityArray[MagneticFieldStrength]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Length], other: ElectricalResistivity
    ) -> QuantityArray[Resistance]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Length], other: Energy
    ) -> QuantityArray[Force]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Length], other: FirstMomentOfMass
    ) -> QuantityArray[Mass]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Length], other: Force
    ) -> QuantityArray[SurfaceTension]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Length], other: Impulse
    ) -> QuantityArray[MassFlowRate]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Length], other: Inductance
    ) -> QuantityArray[Permeability]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Length], other: KinematicViscosity
    ) -> QuantityArray[Velocity]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Length], other: Length
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Length], other: LengthTemperature
    ) -> QuantityArray[TemperatureDelta]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Length], other: LinearChargeDensity
    ) -> QuantityArray[SurfaceChargeDensity]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Length], other: MagneticFieldStrength
    ) -> QuantityArray[CurrentDensity]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Length], other: MassFlowRate
    ) -> QuantityArray[DynamicViscosity]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Length], other: MomentOfInertia
    ) -> QuantityArray[FirstMomentOfMass]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Length], other: Momentum
    ) -> QuantityArray[MassFlowRate]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Length], other: Resistance
    ) -> QuantityArray[ResistancePerLength]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Length], other: SpecificEnergy
    ) -> QuantityArray[Acceleration]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Length], other: SpecificPower
    ) -> QuantityArray[Jerk]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Length], other: SurfaceActivity
    ) -> QuantityArray[ActivityConcentration]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Length], other: SurfaceChargeDensity
    ) -> QuantityArray[VolumeChargeDensity]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Length], other: SurfaceTension
    ) -> QuantityArray[Pressure]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Length], other: TemperatureDelta
    ) -> QuantityArray[TemperatureGradient]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Length], other: Torque
    ) -> QuantityArray[Force]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Length], other: Velocity
    ) -> QuantityArray[Frequency]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Length], other: VelocitySquared
    ) -> QuantityArray[Acceleration]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Length], other: Voltage
    ) -> QuantityArray[ElectricFieldStrength]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Length], other: Volume
    ) -> QuantityArray[Area]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Length], other: VolumetricFlowRate
    ) -> QuantityArray[KinematicViscosity]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[LengthTemperature], other: Length
    ) -> QuantityArray[ReciprocalTemperature]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[LengthTemperature], other: LengthTemperature
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[LengthTemperature], other: Power
    ) -> QuantityArray[ThermalConductivity]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[LinearChargeDensity], other: Charge
    ) -> QuantityArray[Length]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[LinearChargeDensity], other: Current
    ) -> QuantityArray[Velocity]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[LinearChargeDensity], other: DynamicViscosity
    ) -> QuantityArray[MagneticFluxDensity]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[LinearChargeDensity], other: Force
    ) -> QuantityArray[Voltage]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[LinearChargeDensity], other: Impulse
    ) -> QuantityArray[MagneticFlux]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[LinearChargeDensity], other: LinearChargeDensity
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[LinearChargeDensity], other: MagneticFieldStrength
    ) -> QuantityArray[Frequency]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[LinearChargeDensity], other: MagneticFlux
    ) -> QuantityArray[ElectricalResistivity]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[LinearChargeDensity], other: MagneticFluxDensity
    ) -> QuantityArray[ResistancePerLength]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[LinearChargeDensity], other: Momentum
    ) -> QuantityArray[MagneticFlux]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[LinearChargeDensity], other: SurfaceTension
    ) -> QuantityArray[ElectricFieldStrength]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Luminance], other: Illuminance
    ) -> QuantityArray[SolidAngle]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Luminance], other: Luminance
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Luminance], other: LuminousIntensity
    ) -> QuantityArray[Area]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[LuminousEfficacy], other: Illuminance
    ) -> QuantityArray[HeatFlux]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[LuminousEfficacy], other: LuminousEfficacy
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[LuminousEfficacy], other: LuminousEnergy
    ) -> QuantityArray[Energy]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[LuminousEfficacy], other: LuminousExposure
    ) -> QuantityArray[SurfaceTension]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[LuminousEfficacy], other: LuminousFlux
    ) -> QuantityArray[Power]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[LuminousEnergy], other: Illuminance
    ) -> QuantityArray[SurfaceActivity]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[LuminousEnergy], other: LuminousEnergy
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[LuminousEnergy], other: LuminousFlux
    ) -> QuantityArray[Frequency]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[LuminousExposure], other: Illuminance
    ) -> QuantityArray[Frequency]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[LuminousExposure], other: LuminousEnergy
    ) -> QuantityArray[Area]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[LuminousExposure], other: LuminousExposure
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[LuminousExposure], other: LuminousFlux
    ) -> QuantityArray[KinematicViscosity]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[LuminousFlux], other: LuminousEnergy
    ) -> QuantityArray[Time]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[LuminousFlux], other: LuminousFlux
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[LuminousIntensity], other: LuminousFlux
    ) -> QuantityArray[SolidAngle]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[LuminousIntensity], other: LuminousIntensity
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[MagneticFieldStrength], other: Current
    ) -> QuantityArray[Length]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[MagneticFieldStrength],
        other: ElectricFieldStrength,
    ) -> QuantityArray[Resistance]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[MagneticFieldStrength], other: EnergyDensity
    ) -> QuantityArray[MagneticFluxDensity]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[MagneticFieldStrength], other: Force
    ) -> QuantityArray[MagneticFlux]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[MagneticFieldStrength], other: HeatFlux
    ) -> QuantityArray[ElectricFieldStrength]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[MagneticFieldStrength], other: LinearChargeDensity
    ) -> QuantityArray[Time]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[MagneticFieldStrength],
        other: MagneticFieldStrength,
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[MagneticFieldStrength], other: MagneticFluxDensity
    ) -> QuantityArray[Permeability]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[MagneticFieldStrength], other: Pressure
    ) -> QuantityArray[MagneticFluxDensity]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[MagneticFieldStrength], other: Voltage
    ) -> QuantityArray[ElectricalResistivity]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[MagneticFlux], other: Charge
    ) -> QuantityArray[Conductance]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[MagneticFlux], other: DynamicViscosity
    ) -> QuantityArray[VolumeChargeDensity]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[MagneticFlux], other: Energy
    ) -> QuantityArray[Current]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[MagneticFlux], other: Force
    ) -> QuantityArray[MagneticFieldStrength]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[MagneticFlux], other: Impulse
    ) -> QuantityArray[LinearChargeDensity]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[MagneticFlux], other: KinematicViscosity
    ) -> QuantityArray[SpecificCharge]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[MagneticFlux], other: LinearChargeDensity
    ) -> QuantityArray[ElectricalConductivity]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[MagneticFlux], other: MagneticFlux
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[MagneticFlux], other: MassFlowRate
    ) -> QuantityArray[SurfaceChargeDensity]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[MagneticFlux], other: Momentum
    ) -> QuantityArray[LinearChargeDensity]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[MagneticFlux], other: SpecificEnergy
    ) -> QuantityArray[SpecificCurrent]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[MagneticFlux], other: SurfaceTension
    ) -> QuantityArray[CurrentDensity]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[MagneticFlux], other: VelocitySquared
    ) -> QuantityArray[SpecificCurrent]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[MagneticFlux], other: Voltage
    ) -> QuantityArray[Frequency]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[MagneticFluxDensity], other: DynamicViscosity
    ) -> QuantityArray[LinearChargeDensity]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[MagneticFluxDensity], other: ElectricFieldStrength
    ) -> QuantityArray[Velocity]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[MagneticFluxDensity], other: EnergyDensity
    ) -> QuantityArray[MagneticFieldStrength]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[MagneticFluxDensity], other: Frequency
    ) -> QuantityArray[SpecificCharge]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[MagneticFluxDensity], other: MagneticFlux
    ) -> QuantityArray[Area]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[MagneticFluxDensity], other: MagneticFluxDensity
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[MagneticFluxDensity], other: MassFlowRate
    ) -> QuantityArray[Charge]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[MagneticFluxDensity], other: Pressure
    ) -> QuantityArray[MagneticFieldStrength]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[MagneticFluxDensity], other: SurfaceChargeDensity
    ) -> QuantityArray[Conductance]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[MagneticFluxDensity], other: SurfaceTension
    ) -> QuantityArray[Current]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[MagneticFluxDensity], other: Voltage
    ) -> QuantityArray[KinematicViscosity]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[MagneticFluxDensity], other: VolumeChargeDensity
    ) -> QuantityArray[ElectricalConductivity]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Magnetization], other: Magnetization
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Mass], other: Activity
    ) -> QuantityArray[SpecificActivity]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Mass], other: AmountOfSubstance
    ) -> QuantityArray[Molality]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Mass], other: Charge
    ) -> QuantityArray[SpecificCharge]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Mass], other: Current
    ) -> QuantityArray[SpecificCurrent]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Mass], other: Energy
    ) -> QuantityArray[SpecificEnergy]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Mass], other: Entropy
    ) -> QuantityArray[SpecificEntropy]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Mass], other: FirstMomentOfMass
    ) -> QuantityArray[Length]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Mass], other: Force
    ) -> QuantityArray[Acceleration]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Mass], other: Frequency
    ) -> QuantityArray[SpecificActivity]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Mass], other: HeatCapacity
    ) -> QuantityArray[SpecificHeatCapacity]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Mass], other: Impulse
    ) -> QuantityArray[Velocity]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Mass], other: Mass
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Mass], other: MassFlowRate
    ) -> QuantityArray[Frequency]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Mass], other: MolarMass
    ) -> QuantityArray[EntitiesPerAmount]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Mass], other: MomentOfInertia
    ) -> QuantityArray[Area]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Mass], other: Momentum
    ) -> QuantityArray[Velocity]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Mass], other: Power
    ) -> QuantityArray[SpecificPower]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[MassFlowRate], other: Current
    ) -> QuantityArray[SpecificCharge]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[MassFlowRate], other: Energy
    ) -> QuantityArray[KinematicViscosity]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[MassFlowRate], other: Force
    ) -> QuantityArray[Velocity]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[MassFlowRate], other: Impulse
    ) -> QuantityArray[Length]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[MassFlowRate], other: Mass
    ) -> QuantityArray[Time]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[MassFlowRate], other: MassFlowRate
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[MassFlowRate], other: MolarFlowRate
    ) -> QuantityArray[Molality]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[MassFlowRate], other: Momentum
    ) -> QuantityArray[Length]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[MassFlowRate], other: SurfaceTension
    ) -> QuantityArray[Frequency]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Molality], other: AmountOfSubstance
    ) -> QuantityArray[Mass]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Molality], other: Molality
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Molality], other: MolarConcentration
    ) -> QuantityArray[Density]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Molality], other: MolarFlowRate
    ) -> QuantityArray[MassFlowRate]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Molality], other: Proportion
    ) -> QuantityArray[MolarMass]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Molality], other: SpecificCharge
    ) -> QuantityArray[MolarCharge]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Molality], other: SpecificEnergy
    ) -> QuantityArray[MolarEnergy]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Molality], other: SpecificHeatCapacity
    ) -> QuantityArray[MolarHeatCapacity]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Molality], other: VelocitySquared
    ) -> QuantityArray[MolarEnergy]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[MolarCharge], other: Charge
    ) -> QuantityArray[AmountOfSubstance]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[MolarCharge], other: Current
    ) -> QuantityArray[MolarFlowRate]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[MolarCharge], other: MolarCharge
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[MolarCharge], other: MolarEnergy
    ) -> QuantityArray[Voltage]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[MolarCharge], other: SpecificCharge
    ) -> QuantityArray[Molality]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[MolarCharge], other: VolumeChargeDensity
    ) -> QuantityArray[MolarConcentration]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[MolarConcentration], other: AmountOfSubstance
    ) -> QuantityArray[Volume]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[MolarConcentration], other: Density
    ) -> QuantityArray[MolarMass]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[MolarConcentration], other: EnergyDensity
    ) -> QuantityArray[MolarEnergy]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[MolarConcentration], other: MolarConcentration
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[MolarConcentration], other: MolarFlowRate
    ) -> QuantityArray[VolumetricFlowRate]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[MolarConcentration], other: Pressure
    ) -> QuantityArray[MolarEnergy]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[MolarConcentration], other: Proportion
    ) -> QuantityArray[MolarVolume]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[MolarConcentration], other: VolumeChargeDensity
    ) -> QuantityArray[MolarCharge]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[MolarEnergy], other: Energy
    ) -> QuantityArray[AmountOfSubstance]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[MolarEnergy], other: EnergyDensity
    ) -> QuantityArray[MolarConcentration]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[MolarEnergy], other: MolarEnergy
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[MolarEnergy], other: MolarHeatCapacity
    ) -> QuantityArray[ReciprocalTemperature]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[MolarEnergy], other: Power
    ) -> QuantityArray[MolarFlowRate]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[MolarEnergy], other: Pressure
    ) -> QuantityArray[MolarConcentration]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[MolarEnergy], other: SpecificEnergy
    ) -> QuantityArray[Molality]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[MolarEnergy], other: VelocitySquared
    ) -> QuantityArray[Molality]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[MolarEntropy], other: Entropy
    ) -> QuantityArray[AmountOfSubstance]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[MolarEntropy], other: MolarEntropy
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[MolarFlowRate], other: AmountOfSubstance
    ) -> QuantityArray[Time]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[MolarFlowRate], other: Current
    ) -> QuantityArray[MolarCharge]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[MolarFlowRate], other: Frequency
    ) -> QuantityArray[EntitiesPerAmount]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[MolarFlowRate], other: MassFlowRate
    ) -> QuantityArray[MolarMass]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[MolarFlowRate], other: MolarFlowRate
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[MolarFlowRate], other: Power
    ) -> QuantityArray[MolarEnergy]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[MolarFlowRate], other: VolumetricFlowRate
    ) -> QuantityArray[MolarVolume]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[MolarHeatCapacity], other: HeatCapacity
    ) -> QuantityArray[AmountOfSubstance]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[MolarHeatCapacity], other: MolarEnergy
    ) -> QuantityArray[TemperatureDelta]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[MolarHeatCapacity], other: MolarHeatCapacity
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[MolarHeatCapacity], other: SpecificHeatCapacity
    ) -> QuantityArray[Molality]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[MolarMass], other: Density
    ) -> QuantityArray[MolarConcentration]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[MolarMass], other: Mass
    ) -> QuantityArray[AmountOfSubstance]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[MolarMass], other: MassFlowRate
    ) -> QuantityArray[MolarFlowRate]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[MolarMass], other: MolarCharge
    ) -> QuantityArray[SpecificCharge]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[MolarMass], other: MolarHeatCapacity
    ) -> QuantityArray[SpecificHeatCapacity]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[MolarMass], other: MolarMass
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[MolarMass], other: Proportion
    ) -> QuantityArray[Molality]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[MolarVolume], other: MolarCharge
    ) -> QuantityArray[VolumeChargeDensity]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[MolarVolume], other: MolarMass
    ) -> QuantityArray[Density]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[MolarVolume], other: MolarVolume
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[MolarVolume], other: Proportion
    ) -> QuantityArray[MolarConcentration]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[MolarVolume], other: Volume
    ) -> QuantityArray[AmountOfSubstance]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[MolarVolume], other: VolumetricFlowRate
    ) -> QuantityArray[MolarFlowRate]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[MomentOfInertia], other: AngularMomentum
    ) -> QuantityArray[AngularVelocity]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[MomentOfInertia], other: Energy
    ) -> QuantityArray[AngularVelocitySquared]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[MomentOfInertia], other: MomentOfInertia
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[MomentOfInertia], other: Torque
    ) -> QuantityArray[AngularAcceleration]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Momentum], other: Acceleration
    ) -> QuantityArray[SpecificActivity]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Momentum], other: Energy
    ) -> QuantityArray[Velocity]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Momentum], other: EnergyDensity
    ) -> QuantityArray[SurfaceActivity]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Momentum], other: FirstMomentOfMass
    ) -> QuantityArray[Time]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Momentum], other: Force
    ) -> QuantityArray[Frequency]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Momentum], other: Impulse
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Momentum], other: Momentum
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Momentum], other: Power
    ) -> QuantityArray[Acceleration]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Momentum], other: Pressure
    ) -> QuantityArray[SurfaceActivity]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Permeability], other: ElectricalResistivity
    ) -> QuantityArray[KinematicViscosity]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Permeability], other: Force
    ) -> QuantityArray[CurrentSquared]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Permeability], other: Inductance
    ) -> QuantityArray[Length]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Permeability], other: MagneticFluxDensity
    ) -> QuantityArray[MagneticFieldStrength]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Permeability], other: Permeability
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Permeability], other: Resistance
    ) -> QuantityArray[Velocity]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Permeability], other: ResistancePerLength
    ) -> QuantityArray[Frequency]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Permittivity], other: Capacitance
    ) -> QuantityArray[Length]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Permittivity], other: Conductance
    ) -> QuantityArray[Velocity]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Permittivity], other: ElectricFluxDensity
    ) -> QuantityArray[ElectricFieldStrength]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Permittivity], other: ElectricalConductivity
    ) -> QuantityArray[Frequency]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Permittivity], other: EnergyDensity
    ) -> QuantityArray[ElectricFieldStrengthSquared]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Permittivity], other: Force
    ) -> QuantityArray[VoltageSquared]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Permittivity], other: LinearChargeDensity
    ) -> QuantityArray[Voltage]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Permittivity], other: Permittivity
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Permittivity], other: Pressure
    ) -> QuantityArray[ElectricFieldStrengthSquared]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Permittivity], other: SurfaceChargeDensity
    ) -> QuantityArray[ElectricFieldStrength]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Permittivity], other: Time
    ) -> QuantityArray[ElectricalResistivity]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Power], other: CurrentSquared
    ) -> QuantityArray[Conductance]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Power], other: Energy
    ) -> QuantityArray[Time]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Power], other: LuminousFlux
    ) -> QuantityArray[LuminousEfficacy]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Power], other: Power
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Power], other: VoltageSquared
    ) -> QuantityArray[Resistance]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Pressure], other: DynamicViscosity
    ) -> QuantityArray[Time]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Pressure], other: Energy
    ) -> QuantityArray[Volume]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Pressure], other: EnergyDensity
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Pressure], other: Force
    ) -> QuantityArray[Area]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Pressure], other: HeatFlux
    ) -> QuantityArray[Velocity]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Pressure], other: MolarEnergy
    ) -> QuantityArray[MolarVolume]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Pressure], other: Power
    ) -> QuantityArray[VolumetricFlowRate]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Pressure], other: Pressure
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Pressure], other: SurfaceTension
    ) -> QuantityArray[Length]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Proportion], other: AbsorbedDose
    ) -> QuantityArray[AbsorbedDose]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Proportion], other: AbsorbedDoseRate
    ) -> QuantityArray[AbsorbedDoseRate]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Proportion], other: Acceleration
    ) -> QuantityArray[Acceleration]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Proportion], other: Activity
    ) -> QuantityArray[Activity]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Proportion], other: ActivityConcentration
    ) -> QuantityArray[ActivityConcentration]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Proportion], other: AmountOfSubstance
    ) -> QuantityArray[AmountOfSubstance]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Proportion], other: AngularAcceleration
    ) -> QuantityArray[AngularAcceleration]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Proportion], other: AngularDisplacement
    ) -> QuantityArray[AngularDisplacement]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Proportion], other: AngularJerk
    ) -> QuantityArray[AngularJerk]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Proportion], other: AngularMomentum
    ) -> QuantityArray[AngularMomentum]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Proportion], other: AngularVelocity
    ) -> QuantityArray[AngularVelocity]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Proportion], other: AngularVelocitySquared
    ) -> QuantityArray[AngularVelocitySquared]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Proportion], other: ApparentPower
    ) -> QuantityArray[ApparentPower]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Proportion], other: Area
    ) -> QuantityArray[Area]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Proportion], other: BaudRate
    ) -> QuantityArray[BaudRate]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Proportion], other: Capacitance
    ) -> QuantityArray[Capacitance]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Proportion], other: CatalyticActivity
    ) -> QuantityArray[CatalyticActivity]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Proportion], other: Charge
    ) -> QuantityArray[Charge]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Proportion], other: Conductance
    ) -> QuantityArray[Conductance]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Proportion], other: Current
    ) -> QuantityArray[Current]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Proportion], other: CurrentDensity
    ) -> QuantityArray[CurrentDensity]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Proportion], other: CurrentSquared
    ) -> QuantityArray[CurrentSquared]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Proportion], other: Data
    ) -> QuantityArray[Data]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Proportion], other: DataRate
    ) -> QuantityArray[DataRate]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Proportion], other: Density
    ) -> QuantityArray[Density]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Proportion], other: DynamicViscosity
    ) -> QuantityArray[DynamicViscosity]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Proportion], other: ElectricFieldStrength
    ) -> QuantityArray[ElectricFieldStrength]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Proportion], other: ElectricFieldStrengthSquared
    ) -> QuantityArray[ElectricFieldStrengthSquared]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Proportion], other: ElectricFluxDensity
    ) -> QuantityArray[ElectricFluxDensity]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Proportion], other: ElectricalConductivity
    ) -> QuantityArray[ElectricalConductivity]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Proportion], other: ElectricalResistivity
    ) -> QuantityArray[ElectricalResistivity]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Proportion], other: Energy
    ) -> QuantityArray[Energy]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Proportion], other: EnergyDensity
    ) -> QuantityArray[EnergyDensity]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Proportion], other: EntitiesPerAmount
    ) -> QuantityArray[EntitiesPerAmount]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Proportion], other: Entropy
    ) -> QuantityArray[Entropy]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Proportion], other: EquivalentDose
    ) -> QuantityArray[EquivalentDose]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Proportion], other: EquivalentDoseRate
    ) -> QuantityArray[EquivalentDoseRate]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Proportion], other: Exposure
    ) -> QuantityArray[Exposure]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Proportion], other: ExposureRate
    ) -> QuantityArray[ExposureRate]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Proportion], other: FirstMomentOfMass
    ) -> QuantityArray[FirstMomentOfMass]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Proportion], other: Fluence
    ) -> QuantityArray[Fluence]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Proportion], other: Force
    ) -> QuantityArray[Force]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Proportion], other: Frequency
    ) -> QuantityArray[Frequency]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Proportion], other: HeatCapacity
    ) -> QuantityArray[HeatCapacity]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Proportion], other: HeatFlux
    ) -> QuantityArray[HeatFlux]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Proportion], other: HeatingRate
    ) -> QuantityArray[HeatingRate]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Proportion], other: Illuminance
    ) -> QuantityArray[Illuminance]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Proportion], other: Impedance
    ) -> QuantityArray[Impedance]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Proportion], other: Impulse
    ) -> QuantityArray[Impulse]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Proportion], other: Inductance
    ) -> QuantityArray[Inductance]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Proportion], other: Jerk
    ) -> QuantityArray[Jerk]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Proportion], other: KinematicViscosity
    ) -> QuantityArray[KinematicViscosity]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Proportion], other: Length
    ) -> QuantityArray[Length]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Proportion], other: LengthTemperature
    ) -> QuantityArray[LengthTemperature]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Proportion], other: LinearChargeDensity
    ) -> QuantityArray[LinearChargeDensity]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Proportion], other: Luminance
    ) -> QuantityArray[Luminance]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Proportion], other: LuminousEfficacy
    ) -> QuantityArray[LuminousEfficacy]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Proportion], other: LuminousEnergy
    ) -> QuantityArray[LuminousEnergy]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Proportion], other: LuminousExposure
    ) -> QuantityArray[LuminousExposure]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Proportion], other: LuminousFlux
    ) -> QuantityArray[LuminousFlux]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Proportion], other: LuminousIntensity
    ) -> QuantityArray[LuminousIntensity]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Proportion], other: MagneticFieldStrength
    ) -> QuantityArray[MagneticFieldStrength]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Proportion], other: MagneticFlux
    ) -> QuantityArray[MagneticFlux]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Proportion], other: MagneticFluxDensity
    ) -> QuantityArray[MagneticFluxDensity]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Proportion], other: Magnetization
    ) -> QuantityArray[Magnetization]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Proportion], other: Mass
    ) -> QuantityArray[Mass]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Proportion], other: MassFlowRate
    ) -> QuantityArray[MassFlowRate]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Proportion], other: Molality
    ) -> QuantityArray[Molality]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Proportion], other: MolarCharge
    ) -> QuantityArray[MolarCharge]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Proportion], other: MolarConcentration
    ) -> QuantityArray[MolarConcentration]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Proportion], other: MolarEnergy
    ) -> QuantityArray[MolarEnergy]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Proportion], other: MolarEntropy
    ) -> QuantityArray[MolarEntropy]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Proportion], other: MolarFlowRate
    ) -> QuantityArray[MolarFlowRate]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Proportion], other: MolarHeatCapacity
    ) -> QuantityArray[MolarHeatCapacity]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Proportion], other: MolarMass
    ) -> QuantityArray[MolarMass]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Proportion], other: MolarVolume
    ) -> QuantityArray[MolarVolume]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Proportion], other: MomentOfInertia
    ) -> QuantityArray[MomentOfInertia]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Proportion], other: Momentum
    ) -> QuantityArray[Momentum]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Proportion], other: Permeability
    ) -> QuantityArray[Permeability]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Proportion], other: Permittivity
    ) -> QuantityArray[Permittivity]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Proportion], other: Power
    ) -> QuantityArray[Power]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Proportion], other: Pressure
    ) -> QuantityArray[Pressure]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Proportion], other: Proportion
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Proportion], other: Reactance
    ) -> QuantityArray[Reactance]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Proportion], other: ReactivePower
    ) -> QuantityArray[ReactivePower]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Proportion], other: ReciprocalTemperature
    ) -> QuantityArray[ReciprocalTemperature]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Proportion], other: Resistance
    ) -> QuantityArray[Resistance]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Proportion], other: ResistancePerLength
    ) -> QuantityArray[ResistancePerLength]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Proportion], other: SampleRate
    ) -> QuantityArray[SampleRate]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Proportion], other: SamplingPeriod
    ) -> QuantityArray[SamplingPeriod]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Proportion], other: Snap
    ) -> QuantityArray[Snap]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Proportion], other: SolidAngle
    ) -> QuantityArray[SolidAngle]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Proportion], other: SpecificActivity
    ) -> QuantityArray[SpecificActivity]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Proportion], other: SpecificCharge
    ) -> QuantityArray[SpecificCharge]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Proportion], other: SpecificCurrent
    ) -> QuantityArray[SpecificCurrent]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Proportion], other: SpecificEnergy
    ) -> QuantityArray[SpecificEnergy]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Proportion], other: SpecificEntropy
    ) -> QuantityArray[SpecificEntropy]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Proportion], other: SpecificHeatCapacity
    ) -> QuantityArray[SpecificHeatCapacity]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Proportion], other: SpecificPower
    ) -> QuantityArray[SpecificPower]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Proportion], other: Stress
    ) -> QuantityArray[Stress]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Proportion], other: SurfaceActivity
    ) -> QuantityArray[SurfaceActivity]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Proportion], other: SurfaceChargeDensity
    ) -> QuantityArray[SurfaceChargeDensity]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Proportion], other: SurfaceTension
    ) -> QuantityArray[SurfaceTension]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Proportion], other: TemperatureDelta
    ) -> QuantityArray[TemperatureDelta]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Proportion], other: TemperatureGradient
    ) -> QuantityArray[TemperatureGradient]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Proportion], other: ThermalConductivity
    ) -> QuantityArray[ThermalConductivity]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Proportion], other: Time
    ) -> QuantityArray[Time]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Proportion], other: TimeCubed
    ) -> QuantityArray[TimeCubed]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Proportion], other: TimeFourthPower
    ) -> QuantityArray[TimeFourthPower]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Proportion], other: TimeSquared
    ) -> QuantityArray[TimeSquared]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Proportion], other: Torque
    ) -> QuantityArray[Torque]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Proportion], other: Velocity
    ) -> QuantityArray[Velocity]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Proportion], other: VelocitySquared
    ) -> QuantityArray[VelocitySquared]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Proportion], other: Voltage
    ) -> QuantityArray[Voltage]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Proportion], other: VoltageSquared
    ) -> QuantityArray[VoltageSquared]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Proportion], other: Volume
    ) -> QuantityArray[Volume]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Proportion], other: VolumeChargeDensity
    ) -> QuantityArray[VolumeChargeDensity]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Proportion], other: VolumetricFlowRate
    ) -> QuantityArray[VolumetricFlowRate]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Reactance], other: Reactance
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[ReactivePower], other: ReactivePower
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[ReciprocalTemperature], other: Frequency
    ) -> QuantityArray[HeatingRate]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[ReciprocalTemperature], other: HeatCapacity
    ) -> QuantityArray[Energy]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[ReciprocalTemperature], other: Length
    ) -> QuantityArray[LengthTemperature]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[ReciprocalTemperature], other: MolarHeatCapacity
    ) -> QuantityArray[MolarEnergy]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[ReciprocalTemperature], other: Proportion
    ) -> QuantityArray[TemperatureDelta]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[ReciprocalTemperature],
        other: ReciprocalTemperature,
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Resistance], other: ElectricFieldStrength
    ) -> QuantityArray[MagneticFieldStrength]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Resistance], other: ElectricFieldStrengthSquared
    ) -> QuantityArray[HeatFlux]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Resistance], other: ElectricalResistivity
    ) -> QuantityArray[Length]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Resistance], other: Inductance
    ) -> QuantityArray[Time]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Resistance], other: MagneticFlux
    ) -> QuantityArray[Charge]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Resistance], other: MagneticFluxDensity
    ) -> QuantityArray[SurfaceChargeDensity]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Resistance], other: Power
    ) -> QuantityArray[CurrentSquared]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Resistance], other: Proportion
    ) -> QuantityArray[Conductance]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Resistance], other: Resistance
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Resistance], other: Time
    ) -> QuantityArray[Capacitance]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Resistance], other: Voltage
    ) -> QuantityArray[Current]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Resistance], other: VoltageSquared
    ) -> QuantityArray[Power]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[ResistancePerLength], other: ElectricFieldStrength
    ) -> QuantityArray[Current]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[ResistancePerLength], other: ElectricalResistivity
    ) -> QuantityArray[Area]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[ResistancePerLength], other: MagneticFluxDensity
    ) -> QuantityArray[LinearChargeDensity]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[ResistancePerLength], other: Permeability
    ) -> QuantityArray[Time]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[ResistancePerLength], other: Resistance
    ) -> QuantityArray[Length]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[ResistancePerLength], other: ResistancePerLength
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[SampleRate], other: Proportion
    ) -> QuantityArray[SamplingPeriod]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[SampleRate], other: SampleRate
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[SamplingPeriod], other: Proportion
    ) -> QuantityArray[SampleRate]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[SamplingPeriod], other: SamplingPeriod
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Snap], other: Acceleration
    ) -> QuantityArray[TimeSquared]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Snap], other: Jerk
    ) -> QuantityArray[Time]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Snap], other: Length
    ) -> QuantityArray[TimeFourthPower]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Snap], other: Snap
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Snap], other: Velocity
    ) -> QuantityArray[TimeCubed]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[SolidAngle], other: Illuminance
    ) -> QuantityArray[Luminance]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[SolidAngle], other: LuminousFlux
    ) -> QuantityArray[LuminousIntensity]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[SolidAngle], other: SolidAngle
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[SpecificActivity], other: Activity
    ) -> QuantityArray[Mass]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[SpecificActivity], other: ActivityConcentration
    ) -> QuantityArray[Density]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[SpecificActivity], other: Frequency
    ) -> QuantityArray[Mass]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[SpecificActivity], other: Jerk
    ) -> QuantityArray[Force]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[SpecificActivity], other: SpecificActivity
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[SpecificActivity], other: SpecificCurrent
    ) -> QuantityArray[Charge]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[SpecificActivity], other: SpecificPower
    ) -> QuantityArray[Energy]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[SpecificActivity], other: Velocity
    ) -> QuantityArray[FirstMomentOfMass]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[SpecificCharge], other: Acceleration
    ) -> QuantityArray[ElectricFieldStrength]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[SpecificCharge], other: Charge
    ) -> QuantityArray[Mass]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[SpecificCharge], other: Current
    ) -> QuantityArray[MassFlowRate]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[SpecificCharge], other: Frequency
    ) -> QuantityArray[MagneticFluxDensity]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[SpecificCharge], other: KinematicViscosity
    ) -> QuantityArray[MagneticFlux]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[SpecificCharge], other: MagneticFieldStrength
    ) -> QuantityArray[DynamicViscosity]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[SpecificCharge], other: MolarCharge
    ) -> QuantityArray[MolarMass]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[SpecificCharge], other: SpecificCharge
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[SpecificCharge], other: SpecificCurrent
    ) -> QuantityArray[Frequency]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[SpecificCharge], other: SpecificEnergy
    ) -> QuantityArray[Voltage]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[SpecificCharge], other: VelocitySquared
    ) -> QuantityArray[Voltage]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[SpecificCharge], other: VolumeChargeDensity
    ) -> QuantityArray[Density]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[SpecificCurrent], other: Current
    ) -> QuantityArray[Mass]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[SpecificCurrent], other: Jerk
    ) -> QuantityArray[ElectricFieldStrength]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[SpecificCurrent], other: SpecificCharge
    ) -> QuantityArray[Time]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[SpecificCurrent], other: SpecificCurrent
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[SpecificCurrent], other: SpecificEnergy
    ) -> QuantityArray[MagneticFlux]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[SpecificCurrent], other: SpecificPower
    ) -> QuantityArray[Voltage]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[SpecificCurrent], other: VelocitySquared
    ) -> QuantityArray[MagneticFlux]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[SpecificEnergy], other: Area
    ) -> QuantityArray[TimeSquared]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[SpecificEnergy], other: Energy
    ) -> QuantityArray[Mass]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[SpecificEnergy], other: EnergyDensity
    ) -> QuantityArray[Density]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[SpecificEnergy], other: KinematicViscosity
    ) -> QuantityArray[Time]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[SpecificEnergy], other: MolarEnergy
    ) -> QuantityArray[MolarMass]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[SpecificEnergy], other: Power
    ) -> QuantityArray[MassFlowRate]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[SpecificEnergy], other: Pressure
    ) -> QuantityArray[Density]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[SpecificEnergy], other: SpecificEnergy
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[SpecificEnergy], other: SpecificHeatCapacity
    ) -> QuantityArray[ReciprocalTemperature]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[SpecificEnergy], other: SpecificPower
    ) -> QuantityArray[Frequency]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[SpecificEnergy], other: VelocitySquared
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[SpecificEntropy], other: Entropy
    ) -> QuantityArray[Mass]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[SpecificEntropy], other: SpecificEntropy
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[SpecificHeatCapacity], other: Acceleration
    ) -> QuantityArray[TemperatureGradient]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[SpecificHeatCapacity], other: HeatCapacity
    ) -> QuantityArray[Mass]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[SpecificHeatCapacity], other: MolarHeatCapacity
    ) -> QuantityArray[MolarMass]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[SpecificHeatCapacity], other: SpecificEnergy
    ) -> QuantityArray[TemperatureDelta]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[SpecificHeatCapacity], other: SpecificHeatCapacity
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[SpecificHeatCapacity], other: SpecificPower
    ) -> QuantityArray[HeatingRate]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[SpecificHeatCapacity], other: ThermalConductivity
    ) -> QuantityArray[DynamicViscosity]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[SpecificHeatCapacity], other: VelocitySquared
    ) -> QuantityArray[TemperatureDelta]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[SpecificPower], other: Area
    ) -> QuantityArray[TimeCubed]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[SpecificPower], other: KinematicViscosity
    ) -> QuantityArray[TimeSquared]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[SpecificPower], other: Power
    ) -> QuantityArray[Mass]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[SpecificPower], other: SpecificEnergy
    ) -> QuantityArray[Time]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[SpecificPower], other: SpecificPower
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[SpecificPower], other: VelocitySquared
    ) -> QuantityArray[Time]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Stress], other: Stress
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[SurfaceActivity], other: Acceleration
    ) -> QuantityArray[VolumetricFlowRate]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[SurfaceActivity], other: Activity
    ) -> QuantityArray[Area]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[SurfaceActivity], other: CurrentDensity
    ) -> QuantityArray[Charge]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[SurfaceActivity], other: DynamicViscosity
    ) -> QuantityArray[FirstMomentOfMass]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[SurfaceActivity], other: Frequency
    ) -> QuantityArray[Area]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[SurfaceActivity], other: HeatFlux
    ) -> QuantityArray[Energy]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[SurfaceActivity], other: Illuminance
    ) -> QuantityArray[LuminousEnergy]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[SurfaceActivity], other: SurfaceActivity
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[SurfaceActivity], other: Velocity
    ) -> QuantityArray[Volume]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[SurfaceChargeDensity], other: Charge
    ) -> QuantityArray[Area]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[SurfaceChargeDensity], other: Current
    ) -> QuantityArray[KinematicViscosity]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[SurfaceChargeDensity], other: CurrentDensity
    ) -> QuantityArray[Frequency]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[SurfaceChargeDensity], other: EnergyDensity
    ) -> QuantityArray[ElectricFieldStrength]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[SurfaceChargeDensity], other: LinearChargeDensity
    ) -> QuantityArray[Length]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[SurfaceChargeDensity],
        other: MagneticFieldStrength,
    ) -> QuantityArray[Velocity]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[SurfaceChargeDensity], other: MagneticFluxDensity
    ) -> QuantityArray[Resistance]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[SurfaceChargeDensity], other: MassFlowRate
    ) -> QuantityArray[MagneticFlux]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[SurfaceChargeDensity], other: Pressure
    ) -> QuantityArray[ElectricFieldStrength]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[SurfaceChargeDensity], other: SurfaceChargeDensity
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[SurfaceChargeDensity], other: SurfaceTension
    ) -> QuantityArray[Voltage]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[SurfaceTension], other: Energy
    ) -> QuantityArray[Area]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[SurfaceTension], other: Force
    ) -> QuantityArray[Length]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[SurfaceTension], other: HeatFlux
    ) -> QuantityArray[Frequency]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[SurfaceTension], other: LuminousExposure
    ) -> QuantityArray[LuminousEfficacy]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[SurfaceTension], other: Mass
    ) -> QuantityArray[TimeSquared]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[SurfaceTension], other: MassFlowRate
    ) -> QuantityArray[Time]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[SurfaceTension], other: Power
    ) -> QuantityArray[KinematicViscosity]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[SurfaceTension], other: SurfaceTension
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[TemperatureDelta], other: Energy
    ) -> QuantityArray[HeatCapacity]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[TemperatureDelta], other: HeatingRate
    ) -> QuantityArray[Frequency]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[TemperatureDelta], other: LengthTemperature
    ) -> QuantityArray[Length]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[TemperatureDelta], other: MolarEnergy
    ) -> QuantityArray[MolarHeatCapacity]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[TemperatureDelta], other: Proportion
    ) -> QuantityArray[ReciprocalTemperature]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[TemperatureDelta], other: SpecificEnergy
    ) -> QuantityArray[SpecificHeatCapacity]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[TemperatureDelta], other: TemperatureDelta
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[TemperatureDelta], other: VelocitySquared
    ) -> QuantityArray[SpecificHeatCapacity]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[TemperatureGradient], other: Acceleration
    ) -> QuantityArray[SpecificHeatCapacity]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[TemperatureGradient], other: Force
    ) -> QuantityArray[HeatCapacity]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[TemperatureGradient], other: HeatFlux
    ) -> QuantityArray[ThermalConductivity]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[TemperatureGradient], other: HeatingRate
    ) -> QuantityArray[Velocity]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[TemperatureGradient], other: LengthTemperature
    ) -> QuantityArray[Area]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[TemperatureGradient], other: TemperatureDelta
    ) -> QuantityArray[Length]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[TemperatureGradient], other: TemperatureGradient
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[ThermalConductivity], other: HeatFlux
    ) -> QuantityArray[TemperatureGradient]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[ThermalConductivity], other: Power
    ) -> QuantityArray[LengthTemperature]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[ThermalConductivity], other: ThermalConductivity
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Time], other: AbsorbedDose
    ) -> QuantityArray[AbsorbedDoseRate]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Time], other: Acceleration
    ) -> QuantityArray[Jerk]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Time], other: AmountOfSubstance
    ) -> QuantityArray[MolarFlowRate]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Time], other: AngularAcceleration
    ) -> QuantityArray[AngularJerk]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Time], other: AngularDisplacement
    ) -> QuantityArray[AngularVelocity]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Time], other: AngularMomentum
    ) -> QuantityArray[Torque]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Time], other: AngularVelocity
    ) -> QuantityArray[AngularAcceleration]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Time], other: Area
    ) -> QuantityArray[KinematicViscosity]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Time], other: Capacitance
    ) -> QuantityArray[Conductance]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Time], other: Charge
    ) -> QuantityArray[Current]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Time], other: Data
    ) -> QuantityArray[DataRate]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Time], other: Energy
    ) -> QuantityArray[Power]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Time], other: EquivalentDose
    ) -> QuantityArray[EquivalentDoseRate]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Time], other: Exposure
    ) -> QuantityArray[ExposureRate]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Time], other: Fluence
    ) -> QuantityArray[HeatFlux]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Time], other: Impulse
    ) -> QuantityArray[Force]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Time], other: Inductance
    ) -> QuantityArray[Resistance]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Time], other: Jerk
    ) -> QuantityArray[Snap]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Time], other: Length
    ) -> QuantityArray[Velocity]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Time], other: LinearChargeDensity
    ) -> QuantityArray[MagneticFieldStrength]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Time], other: LuminousEnergy
    ) -> QuantityArray[LuminousFlux]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Time], other: LuminousExposure
    ) -> QuantityArray[Illuminance]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Time], other: MagneticFlux
    ) -> QuantityArray[Voltage]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Time], other: Mass
    ) -> QuantityArray[MassFlowRate]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Time], other: MassFlowRate
    ) -> QuantityArray[SurfaceTension]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Time], other: Momentum
    ) -> QuantityArray[Force]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Time], other: Permeability
    ) -> QuantityArray[ResistancePerLength]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Time], other: Permittivity
    ) -> QuantityArray[ElectricalConductivity]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Time], other: Proportion
    ) -> QuantityArray[Frequency]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Time], other: SpecificCharge
    ) -> QuantityArray[SpecificCurrent]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Time], other: SpecificEnergy
    ) -> QuantityArray[SpecificPower]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Time], other: SurfaceChargeDensity
    ) -> QuantityArray[CurrentDensity]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Time], other: SurfaceTension
    ) -> QuantityArray[HeatFlux]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Time], other: TemperatureDelta
    ) -> QuantityArray[HeatingRate]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Time], other: Time
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Time], other: TimeCubed
    ) -> QuantityArray[TimeSquared]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Time], other: TimeFourthPower
    ) -> QuantityArray[TimeCubed]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Time], other: TimeSquared
    ) -> QuantityArray[Time]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Time], other: Velocity
    ) -> QuantityArray[Acceleration]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Time], other: VelocitySquared
    ) -> QuantityArray[SpecificPower]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Time], other: Volume
    ) -> QuantityArray[VolumetricFlowRate]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[TimeCubed], other: AngularDisplacement
    ) -> QuantityArray[AngularJerk]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[TimeCubed], other: Area
    ) -> QuantityArray[SpecificPower]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[TimeCubed], other: Length
    ) -> QuantityArray[Jerk]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[TimeCubed], other: Mass
    ) -> QuantityArray[HeatFlux]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[TimeCubed], other: TimeCubed
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[TimeCubed], other: TimeFourthPower
    ) -> QuantityArray[Time]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[TimeCubed], other: TimeSquared
    ) -> QuantityArray[Frequency]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[TimeCubed], other: Velocity
    ) -> QuantityArray[Snap]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[TimeFourthPower], other: Length
    ) -> QuantityArray[Snap]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[TimeFourthPower], other: TimeCubed
    ) -> QuantityArray[Frequency]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[TimeFourthPower], other: TimeFourthPower
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[TimeSquared], other: Acceleration
    ) -> QuantityArray[Snap]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[TimeSquared], other: AngularDisplacement
    ) -> QuantityArray[AngularAcceleration]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[TimeSquared], other: AngularVelocity
    ) -> QuantityArray[AngularJerk]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[TimeSquared], other: FirstMomentOfMass
    ) -> QuantityArray[Force]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[TimeSquared], other: KinematicViscosity
    ) -> QuantityArray[SpecificPower]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[TimeSquared], other: Length
    ) -> QuantityArray[Acceleration]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[TimeSquared], other: Mass
    ) -> QuantityArray[SurfaceTension]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[TimeSquared], other: MassFlowRate
    ) -> QuantityArray[HeatFlux]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[TimeSquared], other: Time
    ) -> QuantityArray[Frequency]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[TimeSquared], other: TimeCubed
    ) -> QuantityArray[Time]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[TimeSquared], other: TimeFourthPower
    ) -> QuantityArray[TimeSquared]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[TimeSquared], other: TimeSquared
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[TimeSquared], other: Velocity
    ) -> QuantityArray[Jerk]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Torque], other: AngularMomentum
    ) -> QuantityArray[Time]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Torque], other: Energy
    ) -> QuantityArray[AngularDisplacement]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Torque], other: Power
    ) -> QuantityArray[AngularVelocity]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Torque], other: Torque
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Velocity], other: Acceleration
    ) -> QuantityArray[Frequency]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Velocity], other: Conductance
    ) -> QuantityArray[Permittivity]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Velocity], other: Current
    ) -> QuantityArray[LinearChargeDensity]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Velocity], other: CurrentDensity
    ) -> QuantityArray[VolumeChargeDensity]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Velocity], other: ElectricFieldStrength
    ) -> QuantityArray[MagneticFluxDensity]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Velocity], other: ElectricalResistivity
    ) -> QuantityArray[Inductance]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Velocity], other: Force
    ) -> QuantityArray[MassFlowRate]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Velocity], other: HeatingRate
    ) -> QuantityArray[TemperatureGradient]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Velocity], other: Impulse
    ) -> QuantityArray[Mass]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Velocity], other: KinematicViscosity
    ) -> QuantityArray[Length]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Velocity], other: Length
    ) -> QuantityArray[Time]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Velocity], other: MagneticFieldStrength
    ) -> QuantityArray[SurfaceChargeDensity]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Velocity], other: Momentum
    ) -> QuantityArray[Mass]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Velocity], other: Power
    ) -> QuantityArray[Force]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Velocity], other: Resistance
    ) -> QuantityArray[Permeability]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Velocity], other: SpecificEnergy
    ) -> QuantityArray[Velocity]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Velocity], other: SpecificPower
    ) -> QuantityArray[Acceleration]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Velocity], other: SurfaceTension
    ) -> QuantityArray[DynamicViscosity]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Velocity], other: Velocity
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Velocity], other: VelocitySquared
    ) -> QuantityArray[Velocity]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Velocity], other: VolumetricFlowRate
    ) -> QuantityArray[Area]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[VelocitySquared], other: Area
    ) -> QuantityArray[TimeSquared]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[VelocitySquared], other: Energy
    ) -> QuantityArray[Mass]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[VelocitySquared], other: EnergyDensity
    ) -> QuantityArray[Density]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[VelocitySquared], other: KinematicViscosity
    ) -> QuantityArray[Time]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[VelocitySquared], other: MolarEnergy
    ) -> QuantityArray[MolarMass]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[VelocitySquared], other: Power
    ) -> QuantityArray[MassFlowRate]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[VelocitySquared], other: Pressure
    ) -> QuantityArray[Density]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[VelocitySquared], other: SpecificEnergy
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[VelocitySquared], other: SpecificHeatCapacity
    ) -> QuantityArray[ReciprocalTemperature]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[VelocitySquared], other: SpecificPower
    ) -> QuantityArray[Frequency]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[VelocitySquared], other: VelocitySquared
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Voltage], other: Charge
    ) -> QuantityArray[Capacitance]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Voltage], other: Current
    ) -> QuantityArray[Conductance]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Voltage], other: Energy
    ) -> QuantityArray[Charge]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Voltage], other: EnergyDensity
    ) -> QuantityArray[VolumeChargeDensity]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Voltage], other: Force
    ) -> QuantityArray[LinearChargeDensity]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Voltage], other: HeatFlux
    ) -> QuantityArray[CurrentDensity]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Voltage], other: LinearChargeDensity
    ) -> QuantityArray[Permittivity]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Voltage], other: MagneticFieldStrength
    ) -> QuantityArray[ElectricalConductivity]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Voltage], other: MagneticFlux
    ) -> QuantityArray[Time]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Voltage], other: MolarEnergy
    ) -> QuantityArray[MolarCharge]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Voltage], other: Power
    ) -> QuantityArray[Current]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Voltage], other: Pressure
    ) -> QuantityArray[VolumeChargeDensity]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Voltage], other: SpecificEnergy
    ) -> QuantityArray[SpecificCharge]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Voltage], other: SpecificPower
    ) -> QuantityArray[SpecificCurrent]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Voltage], other: SurfaceTension
    ) -> QuantityArray[SurfaceChargeDensity]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Voltage], other: VelocitySquared
    ) -> QuantityArray[SpecificCharge]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Voltage], other: Voltage
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Voltage], other: VoltageSquared
    ) -> QuantityArray[Voltage]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[VoltageSquared], other: Energy
    ) -> QuantityArray[Capacitance]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[VoltageSquared], other: Force
    ) -> QuantityArray[Permittivity]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[VoltageSquared], other: Power
    ) -> QuantityArray[Conductance]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[VoltageSquared], other: VoltageSquared
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Volume], other: Activity
    ) -> QuantityArray[ActivityConcentration]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Volume], other: AmountOfSubstance
    ) -> QuantityArray[MolarConcentration]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Volume], other: Charge
    ) -> QuantityArray[VolumeChargeDensity]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Volume], other: Energy
    ) -> QuantityArray[EnergyDensity]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Volume], other: Frequency
    ) -> QuantityArray[ActivityConcentration]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Volume], other: Mass
    ) -> QuantityArray[Density]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Volume], other: MolarVolume
    ) -> QuantityArray[EntitiesPerAmount]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Volume], other: Velocity
    ) -> QuantityArray[SurfaceActivity]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Volume], other: Volume
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Volume], other: VolumetricFlowRate
    ) -> QuantityArray[Frequency]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[VolumeChargeDensity], other: Charge
    ) -> QuantityArray[Volume]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[VolumeChargeDensity], other: Current
    ) -> QuantityArray[VolumetricFlowRate]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[VolumeChargeDensity], other: CurrentDensity
    ) -> QuantityArray[Velocity]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[VolumeChargeDensity], other: DynamicViscosity
    ) -> QuantityArray[MagneticFlux]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[VolumeChargeDensity], other: EnergyDensity
    ) -> QuantityArray[Voltage]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[VolumeChargeDensity], other: LinearChargeDensity
    ) -> QuantityArray[Area]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[VolumeChargeDensity], other: MagneticFieldStrength
    ) -> QuantityArray[KinematicViscosity]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[VolumeChargeDensity], other: MagneticFluxDensity
    ) -> QuantityArray[ElectricalResistivity]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[VolumeChargeDensity], other: MolarCharge
    ) -> QuantityArray[MolarVolume]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[VolumeChargeDensity], other: Pressure
    ) -> QuantityArray[Voltage]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[VolumeChargeDensity], other: SurfaceChargeDensity
    ) -> QuantityArray[Length]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[VolumeChargeDensity], other: VolumeChargeDensity
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[VolumetricFlowRate], other: Acceleration
    ) -> QuantityArray[SurfaceActivity]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[VolumetricFlowRate], other: Current
    ) -> QuantityArray[VolumeChargeDensity]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[VolumetricFlowRate], other: Energy
    ) -> QuantityArray[DynamicViscosity]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[VolumetricFlowRate], other: MassFlowRate
    ) -> QuantityArray[Density]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[VolumetricFlowRate], other: MolarFlowRate
    ) -> QuantityArray[MolarConcentration]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[VolumetricFlowRate], other: Volume
    ) -> QuantityArray[Time]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[VolumetricFlowRate], other: VolumetricFlowRate
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[AmountOfSubstance], other: Numeric
    ) -> QuantityArray[EntitiesPerAmount]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Conductance], other: Numeric
    ) -> QuantityArray[Resistance]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[ElectricalConductivity], other: Numeric
    ) -> QuantityArray[ElectricalResistivity]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[ElectricalResistivity], other: Numeric
    ) -> QuantityArray[ElectricalConductivity]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[EntitiesPerAmount], other: Numeric
    ) -> QuantityArray[AmountOfSubstance]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Frequency], other: Numeric
    ) -> QuantityArray[Time]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Molality], other: Numeric
    ) -> QuantityArray[MolarMass]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[MolarConcentration], other: Numeric
    ) -> QuantityArray[MolarVolume]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[MolarMass], other: Numeric
    ) -> QuantityArray[Molality]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[MolarVolume], other: Numeric
    ) -> QuantityArray[MolarConcentration]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[ReciprocalTemperature], other: Numeric
    ) -> QuantityArray[TemperatureDelta]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Resistance], other: Numeric
    ) -> QuantityArray[Conductance]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[SampleRate], other: Numeric
    ) -> QuantityArray[SamplingPeriod]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[SamplingPeriod], other: Numeric
    ) -> QuantityArray[SampleRate]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[TemperatureDelta], other: Numeric
    ) -> QuantityArray[ReciprocalTemperature]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Time], other: Numeric
    ) -> QuantityArray[Frequency]: ...
    def __rtruediv__(self, other: Any) -> Any:
        return self._operate("__rtruediv__", other)

    @overload  # type: ignore[performance-limit, unused-ignore]
    def __truediv__(
        self: _QuantityArrayOperators[AbsorbedDose], other: QuantityArray[AbsorbedDose]
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[AbsorbedDose],
        other: QuantityArray[AbsorbedDoseRate],
    ) -> QuantityArray[Time]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[AbsorbedDose], other: QuantityArray[Proportion]
    ) -> QuantityArray[AbsorbedDose]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[AbsorbedDose], other: QuantityArray[Time]
    ) -> QuantityArray[AbsorbedDoseRate]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[AbsorbedDoseRate],
        other: QuantityArray[AbsorbedDoseRate],
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[AbsorbedDoseRate],
        other: QuantityArray[Proportion],
    ) -> QuantityArray[AbsorbedDoseRate]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Acceleration], other: QuantityArray[Acceleration]
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Acceleration],
        other: QuantityArray[AngularAcceleration],
    ) -> QuantityArray[Length]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Acceleration],
        other: QuantityArray[AngularVelocity],
    ) -> QuantityArray[Velocity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Acceleration],
        other: QuantityArray[AngularVelocitySquared],
    ) -> QuantityArray[Length]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Acceleration],
        other: QuantityArray[ElectricFieldStrength],
    ) -> QuantityArray[SpecificCharge]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Acceleration], other: QuantityArray[Frequency]
    ) -> QuantityArray[Velocity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Acceleration], other: QuantityArray[Impulse]
    ) -> QuantityArray[SpecificActivity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Acceleration], other: QuantityArray[Jerk]
    ) -> QuantityArray[Time]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Acceleration], other: QuantityArray[Momentum]
    ) -> QuantityArray[SpecificActivity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Acceleration], other: QuantityArray[Proportion]
    ) -> QuantityArray[Acceleration]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Acceleration], other: QuantityArray[Snap]
    ) -> QuantityArray[TimeSquared]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Acceleration],
        other: QuantityArray[SpecificCharge],
    ) -> QuantityArray[ElectricFieldStrength]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Acceleration],
        other: QuantityArray[SpecificHeatCapacity],
    ) -> QuantityArray[TemperatureGradient]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Acceleration],
        other: QuantityArray[SurfaceActivity],
    ) -> QuantityArray[VolumetricFlowRate]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Acceleration],
        other: QuantityArray[TemperatureGradient],
    ) -> QuantityArray[SpecificHeatCapacity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Acceleration], other: QuantityArray[Time]
    ) -> QuantityArray[Jerk]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Acceleration], other: QuantityArray[TimeSquared]
    ) -> QuantityArray[Snap]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Acceleration], other: QuantityArray[Velocity]
    ) -> QuantityArray[Frequency]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Acceleration],
        other: QuantityArray[VolumetricFlowRate],
    ) -> QuantityArray[SurfaceActivity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Activity], other: QuantityArray[Activity]
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Activity],
        other: QuantityArray[ActivityConcentration],
    ) -> QuantityArray[Volume]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Activity], other: QuantityArray[Area]
    ) -> QuantityArray[SurfaceActivity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Activity], other: QuantityArray[Mass]
    ) -> QuantityArray[SpecificActivity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Activity], other: QuantityArray[Proportion]
    ) -> QuantityArray[Activity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Activity], other: QuantityArray[SpecificActivity]
    ) -> QuantityArray[Mass]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Activity], other: QuantityArray[SurfaceActivity]
    ) -> QuantityArray[Area]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Activity], other: QuantityArray[Volume]
    ) -> QuantityArray[ActivityConcentration]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[ActivityConcentration],
        other: QuantityArray[ActivityConcentration],
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[ActivityConcentration],
        other: QuantityArray[Density],
    ) -> QuantityArray[SpecificActivity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[ActivityConcentration],
        other: QuantityArray[Proportion],
    ) -> QuantityArray[ActivityConcentration]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[ActivityConcentration],
        other: QuantityArray[SpecificActivity],
    ) -> QuantityArray[Density]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[AmountOfSubstance],
        other: QuantityArray[AmountOfSubstance],
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[AmountOfSubstance], other: QuantityArray[Mass]
    ) -> QuantityArray[Molality]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[AmountOfSubstance], other: QuantityArray[Molality]
    ) -> QuantityArray[Mass]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[AmountOfSubstance],
        other: QuantityArray[MolarConcentration],
    ) -> QuantityArray[Volume]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[AmountOfSubstance],
        other: QuantityArray[MolarFlowRate],
    ) -> QuantityArray[Time]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[AmountOfSubstance],
        other: QuantityArray[Proportion],
    ) -> QuantityArray[AmountOfSubstance]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[AmountOfSubstance], other: QuantityArray[Time]
    ) -> QuantityArray[MolarFlowRate]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[AmountOfSubstance], other: QuantityArray[Volume]
    ) -> QuantityArray[MolarConcentration]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[AngularAcceleration],
        other: QuantityArray[AngularAcceleration],
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[AngularAcceleration],
        other: QuantityArray[AngularJerk],
    ) -> QuantityArray[Time]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[AngularAcceleration],
        other: QuantityArray[AngularVelocity],
    ) -> QuantityArray[Frequency]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[AngularAcceleration],
        other: QuantityArray[Frequency],
    ) -> QuantityArray[AngularVelocity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[AngularAcceleration],
        other: QuantityArray[Proportion],
    ) -> QuantityArray[AngularAcceleration]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[AngularAcceleration], other: QuantityArray[Time]
    ) -> QuantityArray[AngularJerk]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[AngularDisplacement],
        other: QuantityArray[AngularAcceleration],
    ) -> QuantityArray[TimeSquared]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[AngularDisplacement],
        other: QuantityArray[AngularDisplacement],
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[AngularDisplacement],
        other: QuantityArray[AngularJerk],
    ) -> QuantityArray[TimeCubed]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[AngularDisplacement],
        other: QuantityArray[AngularVelocity],
    ) -> QuantityArray[Time]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[AngularDisplacement],
        other: QuantityArray[Proportion],
    ) -> QuantityArray[AngularDisplacement]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[AngularDisplacement], other: QuantityArray[Time]
    ) -> QuantityArray[AngularVelocity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[AngularDisplacement],
        other: QuantityArray[TimeCubed],
    ) -> QuantityArray[AngularJerk]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[AngularDisplacement],
        other: QuantityArray[TimeSquared],
    ) -> QuantityArray[AngularAcceleration]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[AngularJerk],
        other: QuantityArray[AngularAcceleration],
    ) -> QuantityArray[Frequency]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[AngularJerk], other: QuantityArray[AngularJerk]
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[AngularJerk], other: QuantityArray[Frequency]
    ) -> QuantityArray[AngularAcceleration]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[AngularJerk], other: QuantityArray[Proportion]
    ) -> QuantityArray[AngularJerk]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[AngularMomentum],
        other: QuantityArray[AngularMomentum],
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[AngularMomentum],
        other: QuantityArray[AngularVelocity],
    ) -> QuantityArray[MomentOfInertia]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[AngularMomentum],
        other: QuantityArray[MomentOfInertia],
    ) -> QuantityArray[AngularVelocity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[AngularMomentum], other: QuantityArray[Proportion]
    ) -> QuantityArray[AngularMomentum]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[AngularMomentum], other: QuantityArray[Time]
    ) -> QuantityArray[Torque]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[AngularMomentum], other: QuantityArray[Torque]
    ) -> QuantityArray[Time]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[AngularVelocity],
        other: QuantityArray[AngularAcceleration],
    ) -> QuantityArray[Time]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[AngularVelocity],
        other: QuantityArray[AngularDisplacement],
    ) -> QuantityArray[Frequency]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[AngularVelocity],
        other: QuantityArray[AngularJerk],
    ) -> QuantityArray[TimeSquared]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[AngularVelocity],
        other: QuantityArray[AngularVelocity],
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[AngularVelocity], other: QuantityArray[Frequency]
    ) -> QuantityArray[AngularDisplacement]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[AngularVelocity], other: QuantityArray[Proportion]
    ) -> QuantityArray[AngularVelocity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[AngularVelocity], other: QuantityArray[Time]
    ) -> QuantityArray[AngularAcceleration]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[AngularVelocity],
        other: QuantityArray[TimeSquared],
    ) -> QuantityArray[AngularJerk]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[AngularVelocitySquared],
        other: QuantityArray[AngularAcceleration],
    ) -> QuantityArray[AngularDisplacement]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[AngularVelocitySquared],
        other: QuantityArray[AngularDisplacement],
    ) -> QuantityArray[AngularAcceleration]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[AngularVelocitySquared],
        other: QuantityArray[AngularVelocity],
    ) -> QuantityArray[AngularVelocity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[AngularVelocitySquared],
        other: QuantityArray[AngularVelocitySquared],
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[AngularVelocitySquared],
        other: QuantityArray[Proportion],
    ) -> QuantityArray[AngularVelocitySquared]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[ApparentPower],
        other: QuantityArray[ApparentPower],
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[ApparentPower], other: QuantityArray[Proportion]
    ) -> QuantityArray[ApparentPower]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Area], other: QuantityArray[Area]
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Area], other: QuantityArray[KinematicViscosity]
    ) -> QuantityArray[Time]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Area], other: QuantityArray[Length]
    ) -> QuantityArray[Length]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Area], other: QuantityArray[Proportion]
    ) -> QuantityArray[Area]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Area], other: QuantityArray[SpecificEnergy]
    ) -> QuantityArray[TimeSquared]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Area], other: QuantityArray[SpecificPower]
    ) -> QuantityArray[TimeCubed]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Area], other: QuantityArray[Time]
    ) -> QuantityArray[KinematicViscosity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Area], other: QuantityArray[TimeCubed]
    ) -> QuantityArray[SpecificPower]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Area], other: QuantityArray[VelocitySquared]
    ) -> QuantityArray[TimeSquared]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[BaudRate], other: QuantityArray[BaudRate]
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[BaudRate], other: QuantityArray[Proportion]
    ) -> QuantityArray[BaudRate]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Capacitance], other: QuantityArray[Capacitance]
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Capacitance], other: QuantityArray[Conductance]
    ) -> QuantityArray[Time]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Capacitance], other: QuantityArray[Length]
    ) -> QuantityArray[Permittivity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Capacitance], other: QuantityArray[Permittivity]
    ) -> QuantityArray[Length]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Capacitance], other: QuantityArray[Proportion]
    ) -> QuantityArray[Capacitance]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Capacitance], other: QuantityArray[Time]
    ) -> QuantityArray[Conductance]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[CatalyticActivity],
        other: QuantityArray[CatalyticActivity],
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[CatalyticActivity],
        other: QuantityArray[Proportion],
    ) -> QuantityArray[CatalyticActivity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Charge], other: QuantityArray[AmountOfSubstance]
    ) -> QuantityArray[MolarCharge]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Charge], other: QuantityArray[Area]
    ) -> QuantityArray[SurfaceChargeDensity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Charge], other: QuantityArray[Capacitance]
    ) -> QuantityArray[Voltage]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Charge], other: QuantityArray[Charge]
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Charge], other: QuantityArray[Conductance]
    ) -> QuantityArray[MagneticFlux]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Charge], other: QuantityArray[Current]
    ) -> QuantityArray[Time]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Charge], other: QuantityArray[Length]
    ) -> QuantityArray[LinearChargeDensity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Charge], other: QuantityArray[LinearChargeDensity]
    ) -> QuantityArray[Length]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Charge], other: QuantityArray[MagneticFlux]
    ) -> QuantityArray[Conductance]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Charge], other: QuantityArray[Mass]
    ) -> QuantityArray[SpecificCharge]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Charge], other: QuantityArray[MolarCharge]
    ) -> QuantityArray[AmountOfSubstance]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Charge], other: QuantityArray[Proportion]
    ) -> QuantityArray[Charge]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Charge], other: QuantityArray[SpecificCharge]
    ) -> QuantityArray[Mass]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Charge],
        other: QuantityArray[SurfaceChargeDensity],
    ) -> QuantityArray[Area]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Charge], other: QuantityArray[Time]
    ) -> QuantityArray[Current]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Charge], other: QuantityArray[Voltage]
    ) -> QuantityArray[Capacitance]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Charge], other: QuantityArray[Volume]
    ) -> QuantityArray[VolumeChargeDensity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Charge], other: QuantityArray[VolumeChargeDensity]
    ) -> QuantityArray[Volume]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Conductance], other: QuantityArray[Capacitance]
    ) -> QuantityArray[Frequency]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Conductance], other: QuantityArray[Conductance]
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Conductance],
        other: QuantityArray[ElectricalConductivity],
    ) -> QuantityArray[Length]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Conductance], other: QuantityArray[Frequency]
    ) -> QuantityArray[Capacitance]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Conductance], other: QuantityArray[Length]
    ) -> QuantityArray[ElectricalConductivity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Conductance], other: QuantityArray[Permittivity]
    ) -> QuantityArray[Velocity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Conductance], other: QuantityArray[Proportion]
    ) -> QuantityArray[Conductance]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Conductance], other: QuantityArray[Velocity]
    ) -> QuantityArray[Permittivity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Current], other: QuantityArray[Area]
    ) -> QuantityArray[CurrentDensity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Current], other: QuantityArray[Charge]
    ) -> QuantityArray[Frequency]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Current], other: QuantityArray[Conductance]
    ) -> QuantityArray[Voltage]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Current], other: QuantityArray[Current]
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Current], other: QuantityArray[CurrentDensity]
    ) -> QuantityArray[Area]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Current], other: QuantityArray[Frequency]
    ) -> QuantityArray[Charge]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Current], other: QuantityArray[KinematicViscosity]
    ) -> QuantityArray[SurfaceChargeDensity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Current], other: QuantityArray[Length]
    ) -> QuantityArray[MagneticFieldStrength]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Current],
        other: QuantityArray[LinearChargeDensity],
    ) -> QuantityArray[Velocity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Current],
        other: QuantityArray[MagneticFieldStrength],
    ) -> QuantityArray[Length]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Current], other: QuantityArray[Mass]
    ) -> QuantityArray[SpecificCurrent]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Current], other: QuantityArray[MassFlowRate]
    ) -> QuantityArray[SpecificCharge]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Current], other: QuantityArray[MolarCharge]
    ) -> QuantityArray[MolarFlowRate]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Current], other: QuantityArray[MolarFlowRate]
    ) -> QuantityArray[MolarCharge]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Current], other: QuantityArray[Proportion]
    ) -> QuantityArray[Current]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Current], other: QuantityArray[SpecificCharge]
    ) -> QuantityArray[MassFlowRate]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Current], other: QuantityArray[SpecificCurrent]
    ) -> QuantityArray[Mass]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Current],
        other: QuantityArray[SurfaceChargeDensity],
    ) -> QuantityArray[KinematicViscosity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Current], other: QuantityArray[Velocity]
    ) -> QuantityArray[LinearChargeDensity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Current], other: QuantityArray[Voltage]
    ) -> QuantityArray[Conductance]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Current],
        other: QuantityArray[VolumeChargeDensity],
    ) -> QuantityArray[VolumetricFlowRate]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Current], other: QuantityArray[VolumetricFlowRate]
    ) -> QuantityArray[VolumeChargeDensity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[CurrentDensity], other: QuantityArray[Charge]
    ) -> QuantityArray[SurfaceActivity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[CurrentDensity],
        other: QuantityArray[CurrentDensity],
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[CurrentDensity],
        other: QuantityArray[ElectricFieldStrength],
    ) -> QuantityArray[ElectricalConductivity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[CurrentDensity],
        other: QuantityArray[ElectricalConductivity],
    ) -> QuantityArray[ElectricFieldStrength]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[CurrentDensity], other: QuantityArray[Frequency]
    ) -> QuantityArray[SurfaceChargeDensity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[CurrentDensity], other: QuantityArray[Proportion]
    ) -> QuantityArray[CurrentDensity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[CurrentDensity],
        other: QuantityArray[SurfaceActivity],
    ) -> QuantityArray[Charge]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[CurrentDensity],
        other: QuantityArray[SurfaceChargeDensity],
    ) -> QuantityArray[Frequency]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[CurrentDensity], other: QuantityArray[Velocity]
    ) -> QuantityArray[VolumeChargeDensity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[CurrentDensity],
        other: QuantityArray[VolumeChargeDensity],
    ) -> QuantityArray[Velocity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[CurrentSquared], other: QuantityArray[Conductance]
    ) -> QuantityArray[Power]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[CurrentSquared], other: QuantityArray[Current]
    ) -> QuantityArray[Current]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[CurrentSquared],
        other: QuantityArray[CurrentSquared],
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[CurrentSquared], other: QuantityArray[Power]
    ) -> QuantityArray[Conductance]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[CurrentSquared], other: QuantityArray[Proportion]
    ) -> QuantityArray[CurrentSquared]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Data], other: QuantityArray[Data]
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Data], other: QuantityArray[DataRate]
    ) -> QuantityArray[Time]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Data], other: QuantityArray[Proportion]
    ) -> QuantityArray[Data]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Data], other: QuantityArray[Time]
    ) -> QuantityArray[DataRate]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[DataRate], other: QuantityArray[Data]
    ) -> QuantityArray[Frequency]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[DataRate], other: QuantityArray[DataRate]
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[DataRate], other: QuantityArray[Frequency]
    ) -> QuantityArray[Data]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[DataRate], other: QuantityArray[Proportion]
    ) -> QuantityArray[DataRate]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Density], other: QuantityArray[Density]
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Density], other: QuantityArray[MolarConcentration]
    ) -> QuantityArray[MolarMass]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Density], other: QuantityArray[MolarMass]
    ) -> QuantityArray[MolarConcentration]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Density], other: QuantityArray[Proportion]
    ) -> QuantityArray[Density]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[DynamicViscosity], other: QuantityArray[Density]
    ) -> QuantityArray[KinematicViscosity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[DynamicViscosity],
        other: QuantityArray[DynamicViscosity],
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[DynamicViscosity],
        other: QuantityArray[EnergyDensity],
    ) -> QuantityArray[Time]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[DynamicViscosity],
        other: QuantityArray[FirstMomentOfMass],
    ) -> QuantityArray[SurfaceActivity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[DynamicViscosity],
        other: QuantityArray[KinematicViscosity],
    ) -> QuantityArray[Density]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[DynamicViscosity],
        other: QuantityArray[LinearChargeDensity],
    ) -> QuantityArray[MagneticFluxDensity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[DynamicViscosity],
        other: QuantityArray[MagneticFlux],
    ) -> QuantityArray[VolumeChargeDensity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[DynamicViscosity],
        other: QuantityArray[MagneticFluxDensity],
    ) -> QuantityArray[LinearChargeDensity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[DynamicViscosity], other: QuantityArray[Pressure]
    ) -> QuantityArray[Time]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[DynamicViscosity],
        other: QuantityArray[Proportion],
    ) -> QuantityArray[DynamicViscosity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[DynamicViscosity],
        other: QuantityArray[SurfaceActivity],
    ) -> QuantityArray[FirstMomentOfMass]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[DynamicViscosity],
        other: QuantityArray[VolumeChargeDensity],
    ) -> QuantityArray[MagneticFlux]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[ElectricFieldStrength],
        other: QuantityArray[Current],
    ) -> QuantityArray[ResistancePerLength]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[ElectricFieldStrength],
        other: QuantityArray[CurrentDensity],
    ) -> QuantityArray[ElectricalResistivity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[ElectricFieldStrength],
        other: QuantityArray[ElectricFieldStrength],
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[ElectricFieldStrength],
        other: QuantityArray[ElectricalResistivity],
    ) -> QuantityArray[CurrentDensity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[ElectricFieldStrength],
        other: QuantityArray[MagneticFieldStrength],
    ) -> QuantityArray[Resistance]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[ElectricFieldStrength],
        other: QuantityArray[MagneticFluxDensity],
    ) -> QuantityArray[Velocity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[ElectricFieldStrength],
        other: QuantityArray[Proportion],
    ) -> QuantityArray[ElectricFieldStrength]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[ElectricFieldStrength],
        other: QuantityArray[Resistance],
    ) -> QuantityArray[MagneticFieldStrength]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[ElectricFieldStrength],
        other: QuantityArray[ResistancePerLength],
    ) -> QuantityArray[Current]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[ElectricFieldStrength],
        other: QuantityArray[Velocity],
    ) -> QuantityArray[MagneticFluxDensity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[ElectricFieldStrengthSquared],
        other: QuantityArray[ElectricFieldStrength],
    ) -> QuantityArray[ElectricFieldStrength]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[ElectricFieldStrengthSquared],
        other: QuantityArray[ElectricFieldStrengthSquared],
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[ElectricFieldStrengthSquared],
        other: QuantityArray[HeatFlux],
    ) -> QuantityArray[Resistance]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[ElectricFieldStrengthSquared],
        other: QuantityArray[Proportion],
    ) -> QuantityArray[ElectricFieldStrengthSquared]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[ElectricFieldStrengthSquared],
        other: QuantityArray[Resistance],
    ) -> QuantityArray[HeatFlux]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[ElectricFluxDensity],
        other: QuantityArray[ElectricFieldStrength],
    ) -> QuantityArray[Permittivity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[ElectricFluxDensity],
        other: QuantityArray[ElectricFluxDensity],
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[ElectricFluxDensity],
        other: QuantityArray[Permittivity],
    ) -> QuantityArray[ElectricFieldStrength]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[ElectricFluxDensity],
        other: QuantityArray[Proportion],
    ) -> QuantityArray[ElectricFluxDensity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[ElectricalConductivity],
        other: QuantityArray[ElectricalConductivity],
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[ElectricalConductivity],
        other: QuantityArray[Frequency],
    ) -> QuantityArray[Permittivity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[ElectricalConductivity],
        other: QuantityArray[Permittivity],
    ) -> QuantityArray[Frequency]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[ElectricalConductivity],
        other: QuantityArray[Proportion],
    ) -> QuantityArray[ElectricalConductivity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[ElectricalResistivity], other: QuantityArray[Area]
    ) -> QuantityArray[ResistancePerLength]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[ElectricalResistivity],
        other: QuantityArray[ElectricalResistivity],
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[ElectricalResistivity],
        other: QuantityArray[Inductance],
    ) -> QuantityArray[Velocity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[ElectricalResistivity],
        other: QuantityArray[KinematicViscosity],
    ) -> QuantityArray[Permeability]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[ElectricalResistivity],
        other: QuantityArray[Length],
    ) -> QuantityArray[Resistance]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[ElectricalResistivity],
        other: QuantityArray[Permeability],
    ) -> QuantityArray[KinematicViscosity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[ElectricalResistivity],
        other: QuantityArray[Proportion],
    ) -> QuantityArray[ElectricalResistivity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[ElectricalResistivity],
        other: QuantityArray[Resistance],
    ) -> QuantityArray[Length]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[ElectricalResistivity],
        other: QuantityArray[ResistancePerLength],
    ) -> QuantityArray[Area]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[ElectricalResistivity],
        other: QuantityArray[Velocity],
    ) -> QuantityArray[Inductance]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Energy], other: QuantityArray[Acceleration]
    ) -> QuantityArray[FirstMomentOfMass]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Energy], other: QuantityArray[AmountOfSubstance]
    ) -> QuantityArray[MolarEnergy]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Energy], other: QuantityArray[AngularDisplacement]
    ) -> QuantityArray[Torque]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Energy], other: QuantityArray[AngularMomentum]
    ) -> QuantityArray[AngularVelocity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Energy], other: QuantityArray[AngularVelocity]
    ) -> QuantityArray[AngularMomentum]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Energy],
        other: QuantityArray[AngularVelocitySquared],
    ) -> QuantityArray[MomentOfInertia]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Energy], other: QuantityArray[Area]
    ) -> QuantityArray[Fluence]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Energy], other: QuantityArray[Capacitance]
    ) -> QuantityArray[VoltageSquared]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Energy], other: QuantityArray[Charge]
    ) -> QuantityArray[Voltage]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Energy], other: QuantityArray[Current]
    ) -> QuantityArray[MagneticFlux]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Energy], other: QuantityArray[CurrentSquared]
    ) -> QuantityArray[Inductance]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Energy], other: QuantityArray[DynamicViscosity]
    ) -> QuantityArray[VolumetricFlowRate]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Energy], other: QuantityArray[Energy]
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Energy], other: QuantityArray[EnergyDensity]
    ) -> QuantityArray[Volume]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Energy], other: QuantityArray[FirstMomentOfMass]
    ) -> QuantityArray[Acceleration]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Energy], other: QuantityArray[Fluence]
    ) -> QuantityArray[Area]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Energy], other: QuantityArray[Force]
    ) -> QuantityArray[Length]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Energy], other: QuantityArray[HeatCapacity]
    ) -> QuantityArray[TemperatureDelta]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Energy], other: QuantityArray[Impulse]
    ) -> QuantityArray[Velocity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Energy], other: QuantityArray[Inductance]
    ) -> QuantityArray[CurrentSquared]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Energy], other: QuantityArray[KinematicViscosity]
    ) -> QuantityArray[MassFlowRate]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Energy], other: QuantityArray[Length]
    ) -> QuantityArray[Force]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Energy], other: QuantityArray[MagneticFlux]
    ) -> QuantityArray[Current]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Energy], other: QuantityArray[Mass]
    ) -> QuantityArray[SpecificEnergy]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Energy], other: QuantityArray[MassFlowRate]
    ) -> QuantityArray[KinematicViscosity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Energy], other: QuantityArray[MolarEnergy]
    ) -> QuantityArray[AmountOfSubstance]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Energy], other: QuantityArray[MomentOfInertia]
    ) -> QuantityArray[AngularVelocitySquared]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Energy], other: QuantityArray[Momentum]
    ) -> QuantityArray[Velocity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Energy], other: QuantityArray[Power]
    ) -> QuantityArray[Time]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Energy], other: QuantityArray[Pressure]
    ) -> QuantityArray[Volume]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Energy], other: QuantityArray[Proportion]
    ) -> QuantityArray[Energy]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Energy], other: QuantityArray[SpecificEnergy]
    ) -> QuantityArray[Mass]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Energy], other: QuantityArray[SurfaceTension]
    ) -> QuantityArray[Area]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Energy], other: QuantityArray[TemperatureDelta]
    ) -> QuantityArray[HeatCapacity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Energy], other: QuantityArray[Time]
    ) -> QuantityArray[Power]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Energy], other: QuantityArray[Torque]
    ) -> QuantityArray[AngularDisplacement]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Energy], other: QuantityArray[VelocitySquared]
    ) -> QuantityArray[Mass]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Energy], other: QuantityArray[Voltage]
    ) -> QuantityArray[Charge]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Energy], other: QuantityArray[VoltageSquared]
    ) -> QuantityArray[Capacitance]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Energy], other: QuantityArray[Volume]
    ) -> QuantityArray[EnergyDensity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Energy], other: QuantityArray[VolumetricFlowRate]
    ) -> QuantityArray[DynamicViscosity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[EnergyDensity], other: QuantityArray[Density]
    ) -> QuantityArray[SpecificEnergy]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[EnergyDensity],
        other: QuantityArray[DynamicViscosity],
    ) -> QuantityArray[Frequency]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[EnergyDensity],
        other: QuantityArray[ElectricFieldStrength],
    ) -> QuantityArray[SurfaceChargeDensity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[EnergyDensity],
        other: QuantityArray[ElectricFieldStrengthSquared],
    ) -> QuantityArray[Permittivity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[EnergyDensity],
        other: QuantityArray[EnergyDensity],
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[EnergyDensity], other: QuantityArray[Frequency]
    ) -> QuantityArray[DynamicViscosity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[EnergyDensity], other: QuantityArray[Impulse]
    ) -> QuantityArray[SurfaceActivity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[EnergyDensity],
        other: QuantityArray[MagneticFieldStrength],
    ) -> QuantityArray[MagneticFluxDensity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[EnergyDensity],
        other: QuantityArray[MagneticFluxDensity],
    ) -> QuantityArray[MagneticFieldStrength]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[EnergyDensity],
        other: QuantityArray[MolarConcentration],
    ) -> QuantityArray[MolarEnergy]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[EnergyDensity], other: QuantityArray[MolarEnergy]
    ) -> QuantityArray[MolarConcentration]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[EnergyDensity], other: QuantityArray[Momentum]
    ) -> QuantityArray[SurfaceActivity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[EnergyDensity], other: QuantityArray[Permittivity]
    ) -> QuantityArray[ElectricFieldStrengthSquared]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[EnergyDensity], other: QuantityArray[Pressure]
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[EnergyDensity], other: QuantityArray[Proportion]
    ) -> QuantityArray[EnergyDensity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[EnergyDensity],
        other: QuantityArray[SpecificEnergy],
    ) -> QuantityArray[Density]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[EnergyDensity],
        other: QuantityArray[SurfaceChargeDensity],
    ) -> QuantityArray[ElectricFieldStrength]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[EnergyDensity],
        other: QuantityArray[VelocitySquared],
    ) -> QuantityArray[Density]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[EnergyDensity], other: QuantityArray[Voltage]
    ) -> QuantityArray[VolumeChargeDensity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[EnergyDensity],
        other: QuantityArray[VolumeChargeDensity],
    ) -> QuantityArray[Voltage]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[EntitiesPerAmount],
        other: QuantityArray[EntitiesPerAmount],
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[EntitiesPerAmount],
        other: QuantityArray[Proportion],
    ) -> QuantityArray[EntitiesPerAmount]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Entropy], other: QuantityArray[AmountOfSubstance]
    ) -> QuantityArray[MolarEntropy]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Entropy], other: QuantityArray[Entropy]
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Entropy], other: QuantityArray[Mass]
    ) -> QuantityArray[SpecificEntropy]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Entropy], other: QuantityArray[MolarEntropy]
    ) -> QuantityArray[AmountOfSubstance]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Entropy], other: QuantityArray[Proportion]
    ) -> QuantityArray[Entropy]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Entropy], other: QuantityArray[SpecificEntropy]
    ) -> QuantityArray[Mass]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[EquivalentDose],
        other: QuantityArray[EquivalentDose],
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[EquivalentDose],
        other: QuantityArray[EquivalentDoseRate],
    ) -> QuantityArray[Time]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[EquivalentDose], other: QuantityArray[Proportion]
    ) -> QuantityArray[EquivalentDose]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[EquivalentDose], other: QuantityArray[Time]
    ) -> QuantityArray[EquivalentDoseRate]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[EquivalentDoseRate],
        other: QuantityArray[EquivalentDoseRate],
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[EquivalentDoseRate],
        other: QuantityArray[Proportion],
    ) -> QuantityArray[EquivalentDoseRate]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Exposure], other: QuantityArray[Exposure]
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Exposure], other: QuantityArray[ExposureRate]
    ) -> QuantityArray[Time]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Exposure], other: QuantityArray[Proportion]
    ) -> QuantityArray[Exposure]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Exposure], other: QuantityArray[Time]
    ) -> QuantityArray[ExposureRate]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[ExposureRate], other: QuantityArray[ExposureRate]
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[ExposureRate], other: QuantityArray[Proportion]
    ) -> QuantityArray[ExposureRate]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[FirstMomentOfMass],
        other: QuantityArray[FirstMomentOfMass],
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[FirstMomentOfMass], other: QuantityArray[Force]
    ) -> QuantityArray[TimeSquared]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[FirstMomentOfMass], other: QuantityArray[Impulse]
    ) -> QuantityArray[Time]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[FirstMomentOfMass], other: QuantityArray[Length]
    ) -> QuantityArray[Mass]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[FirstMomentOfMass], other: QuantityArray[Mass]
    ) -> QuantityArray[Length]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[FirstMomentOfMass], other: QuantityArray[Momentum]
    ) -> QuantityArray[Time]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[FirstMomentOfMass],
        other: QuantityArray[Proportion],
    ) -> QuantityArray[FirstMomentOfMass]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[FirstMomentOfMass],
        other: QuantityArray[TimeSquared],
    ) -> QuantityArray[Force]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Fluence], other: QuantityArray[Fluence]
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Fluence], other: QuantityArray[HeatFlux]
    ) -> QuantityArray[Time]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Fluence], other: QuantityArray[Proportion]
    ) -> QuantityArray[Fluence]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Fluence], other: QuantityArray[Time]
    ) -> QuantityArray[HeatFlux]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Force], other: QuantityArray[Acceleration]
    ) -> QuantityArray[Mass]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Force], other: QuantityArray[AngularVelocity]
    ) -> QuantityArray[Momentum]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Force], other: QuantityArray[Area]
    ) -> QuantityArray[Pressure]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Force], other: QuantityArray[Charge]
    ) -> QuantityArray[ElectricFieldStrength]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Force], other: QuantityArray[CurrentSquared]
    ) -> QuantityArray[Permeability]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Force], other: QuantityArray[DynamicViscosity]
    ) -> QuantityArray[KinematicViscosity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Force],
        other: QuantityArray[ElectricFieldStrength],
    ) -> QuantityArray[Charge]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Force], other: QuantityArray[EnergyDensity]
    ) -> QuantityArray[Area]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Force], other: QuantityArray[Force]
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Force], other: QuantityArray[Frequency]
    ) -> QuantityArray[Impulse]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Force], other: QuantityArray[HeatCapacity]
    ) -> QuantityArray[TemperatureGradient]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Force], other: QuantityArray[Impulse]
    ) -> QuantityArray[Frequency]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Force], other: QuantityArray[KinematicViscosity]
    ) -> QuantityArray[DynamicViscosity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Force], other: QuantityArray[Length]
    ) -> QuantityArray[SurfaceTension]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Force], other: QuantityArray[LinearChargeDensity]
    ) -> QuantityArray[Voltage]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Force],
        other: QuantityArray[MagneticFieldStrength],
    ) -> QuantityArray[MagneticFlux]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Force], other: QuantityArray[MagneticFlux]
    ) -> QuantityArray[MagneticFieldStrength]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Force], other: QuantityArray[Mass]
    ) -> QuantityArray[Acceleration]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Force], other: QuantityArray[MassFlowRate]
    ) -> QuantityArray[Velocity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Force], other: QuantityArray[Momentum]
    ) -> QuantityArray[Frequency]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Force], other: QuantityArray[Permeability]
    ) -> QuantityArray[CurrentSquared]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Force], other: QuantityArray[Permittivity]
    ) -> QuantityArray[VoltageSquared]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Force], other: QuantityArray[Pressure]
    ) -> QuantityArray[Area]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Force], other: QuantityArray[Proportion]
    ) -> QuantityArray[Force]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Force], other: QuantityArray[SurfaceTension]
    ) -> QuantityArray[Length]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Force], other: QuantityArray[TemperatureGradient]
    ) -> QuantityArray[HeatCapacity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Force], other: QuantityArray[Velocity]
    ) -> QuantityArray[MassFlowRate]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Force], other: QuantityArray[Voltage]
    ) -> QuantityArray[LinearChargeDensity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Force], other: QuantityArray[VoltageSquared]
    ) -> QuantityArray[Permittivity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Frequency],
        other: QuantityArray[ActivityConcentration],
    ) -> QuantityArray[Volume]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Frequency], other: QuantityArray[Area]
    ) -> QuantityArray[SurfaceActivity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Frequency],
        other: QuantityArray[EntitiesPerAmount],
    ) -> QuantityArray[MolarFlowRate]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Frequency], other: QuantityArray[Frequency]
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Frequency], other: QuantityArray[HeatingRate]
    ) -> QuantityArray[ReciprocalTemperature]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Frequency],
        other: QuantityArray[MagneticFluxDensity],
    ) -> QuantityArray[SpecificCharge]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Frequency], other: QuantityArray[Mass]
    ) -> QuantityArray[SpecificActivity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Frequency], other: QuantityArray[MolarFlowRate]
    ) -> QuantityArray[EntitiesPerAmount]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Frequency], other: QuantityArray[Proportion]
    ) -> QuantityArray[Frequency]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Frequency],
        other: QuantityArray[ReciprocalTemperature],
    ) -> QuantityArray[HeatingRate]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Frequency], other: QuantityArray[SpecificActivity]
    ) -> QuantityArray[Mass]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Frequency], other: QuantityArray[SpecificCharge]
    ) -> QuantityArray[MagneticFluxDensity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Frequency], other: QuantityArray[SurfaceActivity]
    ) -> QuantityArray[Area]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Frequency], other: QuantityArray[Volume]
    ) -> QuantityArray[ActivityConcentration]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[HeatCapacity],
        other: QuantityArray[AmountOfSubstance],
    ) -> QuantityArray[MolarHeatCapacity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[HeatCapacity], other: QuantityArray[Energy]
    ) -> QuantityArray[ReciprocalTemperature]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[HeatCapacity], other: QuantityArray[HeatCapacity]
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[HeatCapacity], other: QuantityArray[Mass]
    ) -> QuantityArray[SpecificHeatCapacity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[HeatCapacity],
        other: QuantityArray[MolarHeatCapacity],
    ) -> QuantityArray[AmountOfSubstance]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[HeatCapacity], other: QuantityArray[Proportion]
    ) -> QuantityArray[HeatCapacity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[HeatCapacity],
        other: QuantityArray[ReciprocalTemperature],
    ) -> QuantityArray[Energy]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[HeatCapacity],
        other: QuantityArray[SpecificHeatCapacity],
    ) -> QuantityArray[Mass]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[HeatFlux], other: QuantityArray[Acceleration]
    ) -> QuantityArray[DynamicViscosity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[HeatFlux], other: QuantityArray[Conductance]
    ) -> QuantityArray[ElectricFieldStrengthSquared]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[HeatFlux], other: QuantityArray[CurrentDensity]
    ) -> QuantityArray[Voltage]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[HeatFlux], other: QuantityArray[DynamicViscosity]
    ) -> QuantityArray[Acceleration]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[HeatFlux],
        other: QuantityArray[ElectricFieldStrength],
    ) -> QuantityArray[MagneticFieldStrength]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[HeatFlux],
        other: QuantityArray[ElectricFieldStrengthSquared],
    ) -> QuantityArray[Conductance]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[HeatFlux], other: QuantityArray[Energy]
    ) -> QuantityArray[SurfaceActivity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[HeatFlux], other: QuantityArray[EnergyDensity]
    ) -> QuantityArray[Velocity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[HeatFlux], other: QuantityArray[Frequency]
    ) -> QuantityArray[SurfaceTension]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[HeatFlux], other: QuantityArray[HeatFlux]
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[HeatFlux],
        other: QuantityArray[MagneticFieldStrength],
    ) -> QuantityArray[ElectricFieldStrength]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[HeatFlux], other: QuantityArray[Pressure]
    ) -> QuantityArray[Velocity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[HeatFlux], other: QuantityArray[Proportion]
    ) -> QuantityArray[HeatFlux]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[HeatFlux], other: QuantityArray[SurfaceActivity]
    ) -> QuantityArray[Energy]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[HeatFlux], other: QuantityArray[SurfaceTension]
    ) -> QuantityArray[Frequency]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[HeatFlux],
        other: QuantityArray[TemperatureGradient],
    ) -> QuantityArray[ThermalConductivity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[HeatFlux],
        other: QuantityArray[ThermalConductivity],
    ) -> QuantityArray[TemperatureGradient]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[HeatFlux], other: QuantityArray[Voltage]
    ) -> QuantityArray[CurrentDensity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[HeatingRate], other: QuantityArray[Frequency]
    ) -> QuantityArray[TemperatureDelta]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[HeatingRate], other: QuantityArray[HeatingRate]
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[HeatingRate], other: QuantityArray[Proportion]
    ) -> QuantityArray[HeatingRate]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[HeatingRate],
        other: QuantityArray[TemperatureDelta],
    ) -> QuantityArray[Frequency]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[HeatingRate],
        other: QuantityArray[TemperatureGradient],
    ) -> QuantityArray[Velocity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[HeatingRate], other: QuantityArray[Velocity]
    ) -> QuantityArray[TemperatureGradient]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Illuminance], other: QuantityArray[Frequency]
    ) -> QuantityArray[LuminousExposure]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Illuminance], other: QuantityArray[HeatFlux]
    ) -> QuantityArray[LuminousEfficacy]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Illuminance], other: QuantityArray[Illuminance]
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Illuminance], other: QuantityArray[Luminance]
    ) -> QuantityArray[SolidAngle]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Illuminance],
        other: QuantityArray[LuminousEfficacy],
    ) -> QuantityArray[HeatFlux]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Illuminance], other: QuantityArray[LuminousEnergy]
    ) -> QuantityArray[SurfaceActivity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Illuminance],
        other: QuantityArray[LuminousExposure],
    ) -> QuantityArray[Frequency]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Illuminance], other: QuantityArray[Proportion]
    ) -> QuantityArray[Illuminance]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Illuminance], other: QuantityArray[SolidAngle]
    ) -> QuantityArray[Luminance]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Illuminance],
        other: QuantityArray[SurfaceActivity],
    ) -> QuantityArray[LuminousEnergy]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Impedance], other: QuantityArray[Impedance]
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Impedance], other: QuantityArray[Proportion]
    ) -> QuantityArray[Impedance]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Impulse], other: QuantityArray[Area]
    ) -> QuantityArray[DynamicViscosity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Impulse], other: QuantityArray[DynamicViscosity]
    ) -> QuantityArray[Area]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Impulse], other: QuantityArray[FirstMomentOfMass]
    ) -> QuantityArray[Frequency]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Impulse], other: QuantityArray[Force]
    ) -> QuantityArray[Time]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Impulse], other: QuantityArray[Frequency]
    ) -> QuantityArray[FirstMomentOfMass]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Impulse], other: QuantityArray[Impulse]
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Impulse], other: QuantityArray[Length]
    ) -> QuantityArray[MassFlowRate]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Impulse],
        other: QuantityArray[LinearChargeDensity],
    ) -> QuantityArray[MagneticFlux]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Impulse], other: QuantityArray[MagneticFlux]
    ) -> QuantityArray[LinearChargeDensity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Impulse], other: QuantityArray[Mass]
    ) -> QuantityArray[Velocity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Impulse], other: QuantityArray[MassFlowRate]
    ) -> QuantityArray[Length]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Impulse], other: QuantityArray[Momentum]
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Impulse], other: QuantityArray[Proportion]
    ) -> QuantityArray[Impulse]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Impulse], other: QuantityArray[Time]
    ) -> QuantityArray[Force]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Impulse], other: QuantityArray[Velocity]
    ) -> QuantityArray[Mass]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Inductance], other: QuantityArray[Inductance]
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Inductance], other: QuantityArray[Length]
    ) -> QuantityArray[Permeability]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Inductance], other: QuantityArray[Permeability]
    ) -> QuantityArray[Length]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Inductance], other: QuantityArray[Proportion]
    ) -> QuantityArray[Inductance]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Inductance], other: QuantityArray[Resistance]
    ) -> QuantityArray[Time]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Inductance], other: QuantityArray[Time]
    ) -> QuantityArray[Resistance]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Jerk], other: QuantityArray[Acceleration]
    ) -> QuantityArray[Frequency]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Jerk], other: QuantityArray[AngularJerk]
    ) -> QuantityArray[Length]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Jerk], other: QuantityArray[ElectricFieldStrength]
    ) -> QuantityArray[SpecificCurrent]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Jerk], other: QuantityArray[Force]
    ) -> QuantityArray[SpecificActivity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Jerk], other: QuantityArray[Frequency]
    ) -> QuantityArray[Acceleration]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Jerk], other: QuantityArray[Jerk]
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Jerk], other: QuantityArray[Proportion]
    ) -> QuantityArray[Jerk]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Jerk], other: QuantityArray[Snap]
    ) -> QuantityArray[Time]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Jerk], other: QuantityArray[SpecificActivity]
    ) -> QuantityArray[Force]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Jerk], other: QuantityArray[SpecificCurrent]
    ) -> QuantityArray[ElectricFieldStrength]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Jerk], other: QuantityArray[Time]
    ) -> QuantityArray[Snap]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[KinematicViscosity], other: QuantityArray[Area]
    ) -> QuantityArray[Frequency]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[KinematicViscosity],
        other: QuantityArray[Frequency],
    ) -> QuantityArray[Area]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[KinematicViscosity],
        other: QuantityArray[KinematicViscosity],
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[KinematicViscosity], other: QuantityArray[Length]
    ) -> QuantityArray[Velocity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[KinematicViscosity],
        other: QuantityArray[MagneticFlux],
    ) -> QuantityArray[SpecificCharge]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[KinematicViscosity],
        other: QuantityArray[Proportion],
    ) -> QuantityArray[KinematicViscosity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[KinematicViscosity],
        other: QuantityArray[SpecificCharge],
    ) -> QuantityArray[MagneticFlux]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[KinematicViscosity],
        other: QuantityArray[SpecificEnergy],
    ) -> QuantityArray[Time]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[KinematicViscosity],
        other: QuantityArray[SpecificPower],
    ) -> QuantityArray[TimeSquared]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[KinematicViscosity],
        other: QuantityArray[TimeSquared],
    ) -> QuantityArray[SpecificPower]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[KinematicViscosity],
        other: QuantityArray[Velocity],
    ) -> QuantityArray[Length]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[KinematicViscosity],
        other: QuantityArray[VelocitySquared],
    ) -> QuantityArray[Time]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Length], other: QuantityArray[Acceleration]
    ) -> QuantityArray[TimeSquared]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Length], other: QuantityArray[AngularDisplacement]
    ) -> QuantityArray[Length]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Length], other: QuantityArray[Conductance]
    ) -> QuantityArray[ElectricalResistivity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Length],
        other: QuantityArray[ElectricalResistivity],
    ) -> QuantityArray[Conductance]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Length], other: QuantityArray[Jerk]
    ) -> QuantityArray[TimeCubed]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Length], other: QuantityArray[Length]
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Length], other: QuantityArray[LengthTemperature]
    ) -> QuantityArray[ReciprocalTemperature]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Length], other: QuantityArray[Proportion]
    ) -> QuantityArray[Length]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Length],
        other: QuantityArray[ReciprocalTemperature],
    ) -> QuantityArray[LengthTemperature]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Length], other: QuantityArray[Snap]
    ) -> QuantityArray[TimeFourthPower]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Length], other: QuantityArray[Time]
    ) -> QuantityArray[Velocity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Length], other: QuantityArray[TimeCubed]
    ) -> QuantityArray[Jerk]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Length], other: QuantityArray[TimeFourthPower]
    ) -> QuantityArray[Snap]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Length], other: QuantityArray[TimeSquared]
    ) -> QuantityArray[Acceleration]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Length], other: QuantityArray[Velocity]
    ) -> QuantityArray[Time]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[LengthTemperature], other: QuantityArray[Area]
    ) -> QuantityArray[TemperatureGradient]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[LengthTemperature], other: QuantityArray[Length]
    ) -> QuantityArray[TemperatureDelta]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[LengthTemperature],
        other: QuantityArray[LengthTemperature],
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[LengthTemperature],
        other: QuantityArray[Proportion],
    ) -> QuantityArray[LengthTemperature]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[LengthTemperature],
        other: QuantityArray[TemperatureDelta],
    ) -> QuantityArray[Length]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[LengthTemperature],
        other: QuantityArray[TemperatureGradient],
    ) -> QuantityArray[Area]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[LinearChargeDensity], other: QuantityArray[Area]
    ) -> QuantityArray[VolumeChargeDensity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[LinearChargeDensity],
        other: QuantityArray[Capacitance],
    ) -> QuantityArray[ElectricFieldStrength]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[LinearChargeDensity],
        other: QuantityArray[ElectricFieldStrength],
    ) -> QuantityArray[Capacitance]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[LinearChargeDensity],
        other: QuantityArray[ElectricalConductivity],
    ) -> QuantityArray[MagneticFlux]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[LinearChargeDensity], other: QuantityArray[Length]
    ) -> QuantityArray[SurfaceChargeDensity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[LinearChargeDensity],
        other: QuantityArray[LinearChargeDensity],
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[LinearChargeDensity],
        other: QuantityArray[MagneticFieldStrength],
    ) -> QuantityArray[Time]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[LinearChargeDensity],
        other: QuantityArray[MagneticFlux],
    ) -> QuantityArray[ElectricalConductivity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[LinearChargeDensity],
        other: QuantityArray[Permittivity],
    ) -> QuantityArray[Voltage]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[LinearChargeDensity],
        other: QuantityArray[Proportion],
    ) -> QuantityArray[LinearChargeDensity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[LinearChargeDensity],
        other: QuantityArray[SurfaceChargeDensity],
    ) -> QuantityArray[Length]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[LinearChargeDensity], other: QuantityArray[Time]
    ) -> QuantityArray[MagneticFieldStrength]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[LinearChargeDensity],
        other: QuantityArray[Voltage],
    ) -> QuantityArray[Permittivity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[LinearChargeDensity],
        other: QuantityArray[VolumeChargeDensity],
    ) -> QuantityArray[Area]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Luminance], other: QuantityArray[Luminance]
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Luminance], other: QuantityArray[Proportion]
    ) -> QuantityArray[Luminance]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[LuminousEfficacy],
        other: QuantityArray[LuminousEfficacy],
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[LuminousEfficacy],
        other: QuantityArray[Proportion],
    ) -> QuantityArray[LuminousEfficacy]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[LuminousEnergy], other: QuantityArray[Area]
    ) -> QuantityArray[LuminousExposure]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[LuminousEnergy], other: QuantityArray[Energy]
    ) -> QuantityArray[LuminousEfficacy]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[LuminousEnergy],
        other: QuantityArray[LuminousEfficacy],
    ) -> QuantityArray[Energy]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[LuminousEnergy],
        other: QuantityArray[LuminousEnergy],
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[LuminousEnergy],
        other: QuantityArray[LuminousExposure],
    ) -> QuantityArray[Area]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[LuminousEnergy],
        other: QuantityArray[LuminousFlux],
    ) -> QuantityArray[Time]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[LuminousEnergy], other: QuantityArray[Proportion]
    ) -> QuantityArray[LuminousEnergy]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[LuminousEnergy], other: QuantityArray[Time]
    ) -> QuantityArray[LuminousFlux]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[LuminousExposure],
        other: QuantityArray[Illuminance],
    ) -> QuantityArray[Time]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[LuminousExposure],
        other: QuantityArray[LuminousEfficacy],
    ) -> QuantityArray[SurfaceTension]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[LuminousExposure],
        other: QuantityArray[LuminousExposure],
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[LuminousExposure],
        other: QuantityArray[Proportion],
    ) -> QuantityArray[LuminousExposure]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[LuminousExposure],
        other: QuantityArray[SurfaceTension],
    ) -> QuantityArray[LuminousEfficacy]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[LuminousExposure], other: QuantityArray[Time]
    ) -> QuantityArray[Illuminance]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[LuminousFlux], other: QuantityArray[Area]
    ) -> QuantityArray[Illuminance]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[LuminousFlux], other: QuantityArray[Frequency]
    ) -> QuantityArray[LuminousEnergy]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[LuminousFlux], other: QuantityArray[Illuminance]
    ) -> QuantityArray[Area]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[LuminousFlux],
        other: QuantityArray[KinematicViscosity],
    ) -> QuantityArray[LuminousExposure]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[LuminousFlux],
        other: QuantityArray[LuminousEfficacy],
    ) -> QuantityArray[Power]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[LuminousFlux],
        other: QuantityArray[LuminousEnergy],
    ) -> QuantityArray[Frequency]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[LuminousFlux],
        other: QuantityArray[LuminousExposure],
    ) -> QuantityArray[KinematicViscosity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[LuminousFlux], other: QuantityArray[LuminousFlux]
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[LuminousFlux],
        other: QuantityArray[LuminousIntensity],
    ) -> QuantityArray[SolidAngle]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[LuminousFlux], other: QuantityArray[Power]
    ) -> QuantityArray[LuminousEfficacy]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[LuminousFlux], other: QuantityArray[Proportion]
    ) -> QuantityArray[LuminousFlux]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[LuminousFlux], other: QuantityArray[SolidAngle]
    ) -> QuantityArray[LuminousIntensity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[LuminousIntensity], other: QuantityArray[Area]
    ) -> QuantityArray[Luminance]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[LuminousIntensity],
        other: QuantityArray[Luminance],
    ) -> QuantityArray[Area]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[LuminousIntensity],
        other: QuantityArray[LuminousIntensity],
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[LuminousIntensity],
        other: QuantityArray[Proportion],
    ) -> QuantityArray[LuminousIntensity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MagneticFieldStrength],
        other: QuantityArray[Conductance],
    ) -> QuantityArray[ElectricFieldStrength]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MagneticFieldStrength],
        other: QuantityArray[CurrentDensity],
    ) -> QuantityArray[Length]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MagneticFieldStrength],
        other: QuantityArray[DynamicViscosity],
    ) -> QuantityArray[SpecificCharge]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MagneticFieldStrength],
        other: QuantityArray[ElectricFieldStrength],
    ) -> QuantityArray[Conductance]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MagneticFieldStrength],
        other: QuantityArray[ElectricalConductivity],
    ) -> QuantityArray[Voltage]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MagneticFieldStrength],
        other: QuantityArray[Frequency],
    ) -> QuantityArray[LinearChargeDensity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MagneticFieldStrength],
        other: QuantityArray[KinematicViscosity],
    ) -> QuantityArray[VolumeChargeDensity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MagneticFieldStrength],
        other: QuantityArray[Length],
    ) -> QuantityArray[CurrentDensity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MagneticFieldStrength],
        other: QuantityArray[LinearChargeDensity],
    ) -> QuantityArray[Frequency]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MagneticFieldStrength],
        other: QuantityArray[MagneticFieldStrength],
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MagneticFieldStrength],
        other: QuantityArray[Proportion],
    ) -> QuantityArray[MagneticFieldStrength]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MagneticFieldStrength],
        other: QuantityArray[SpecificCharge],
    ) -> QuantityArray[DynamicViscosity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MagneticFieldStrength],
        other: QuantityArray[SurfaceChargeDensity],
    ) -> QuantityArray[Velocity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MagneticFieldStrength],
        other: QuantityArray[Velocity],
    ) -> QuantityArray[SurfaceChargeDensity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MagneticFieldStrength],
        other: QuantityArray[Voltage],
    ) -> QuantityArray[ElectricalConductivity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MagneticFieldStrength],
        other: QuantityArray[VolumeChargeDensity],
    ) -> QuantityArray[KinematicViscosity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MagneticFlux], other: QuantityArray[Area]
    ) -> QuantityArray[MagneticFluxDensity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MagneticFlux], other: QuantityArray[Charge]
    ) -> QuantityArray[Resistance]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MagneticFlux], other: QuantityArray[Current]
    ) -> QuantityArray[Inductance]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MagneticFlux],
        other: QuantityArray[ElectricalResistivity],
    ) -> QuantityArray[LinearChargeDensity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MagneticFlux], other: QuantityArray[Inductance]
    ) -> QuantityArray[Current]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MagneticFlux],
        other: QuantityArray[LinearChargeDensity],
    ) -> QuantityArray[ElectricalResistivity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MagneticFlux], other: QuantityArray[MagneticFlux]
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MagneticFlux],
        other: QuantityArray[MagneticFluxDensity],
    ) -> QuantityArray[Area]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MagneticFlux], other: QuantityArray[Proportion]
    ) -> QuantityArray[MagneticFlux]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MagneticFlux], other: QuantityArray[Resistance]
    ) -> QuantityArray[Charge]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MagneticFlux], other: QuantityArray[Time]
    ) -> QuantityArray[Voltage]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MagneticFlux], other: QuantityArray[Voltage]
    ) -> QuantityArray[Time]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MagneticFluxDensity],
        other: QuantityArray[CurrentDensity],
    ) -> QuantityArray[Inductance]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MagneticFluxDensity],
        other: QuantityArray[ElectricalResistivity],
    ) -> QuantityArray[VolumeChargeDensity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MagneticFluxDensity],
        other: QuantityArray[Inductance],
    ) -> QuantityArray[CurrentDensity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MagneticFluxDensity],
        other: QuantityArray[LinearChargeDensity],
    ) -> QuantityArray[ResistancePerLength]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MagneticFluxDensity],
        other: QuantityArray[MagneticFieldStrength],
    ) -> QuantityArray[Permeability]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MagneticFluxDensity],
        other: QuantityArray[MagneticFluxDensity],
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MagneticFluxDensity],
        other: QuantityArray[Permeability],
    ) -> QuantityArray[MagneticFieldStrength]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MagneticFluxDensity],
        other: QuantityArray[Proportion],
    ) -> QuantityArray[MagneticFluxDensity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MagneticFluxDensity],
        other: QuantityArray[Resistance],
    ) -> QuantityArray[SurfaceChargeDensity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MagneticFluxDensity],
        other: QuantityArray[ResistancePerLength],
    ) -> QuantityArray[LinearChargeDensity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MagneticFluxDensity],
        other: QuantityArray[SurfaceChargeDensity],
    ) -> QuantityArray[Resistance]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MagneticFluxDensity],
        other: QuantityArray[VolumeChargeDensity],
    ) -> QuantityArray[ElectricalResistivity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Magnetization],
        other: QuantityArray[Magnetization],
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Magnetization], other: QuantityArray[Proportion]
    ) -> QuantityArray[Magnetization]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Mass], other: QuantityArray[AmountOfSubstance]
    ) -> QuantityArray[MolarMass]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Mass], other: QuantityArray[Density]
    ) -> QuantityArray[Volume]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Mass], other: QuantityArray[HeatFlux]
    ) -> QuantityArray[TimeCubed]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Mass], other: QuantityArray[Mass]
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Mass], other: QuantityArray[MassFlowRate]
    ) -> QuantityArray[Time]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Mass], other: QuantityArray[MolarMass]
    ) -> QuantityArray[AmountOfSubstance]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Mass], other: QuantityArray[Proportion]
    ) -> QuantityArray[Mass]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Mass], other: QuantityArray[SurfaceTension]
    ) -> QuantityArray[TimeSquared]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Mass], other: QuantityArray[Time]
    ) -> QuantityArray[MassFlowRate]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Mass], other: QuantityArray[TimeCubed]
    ) -> QuantityArray[HeatFlux]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Mass], other: QuantityArray[TimeSquared]
    ) -> QuantityArray[SurfaceTension]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Mass], other: QuantityArray[Volume]
    ) -> QuantityArray[Density]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MassFlowRate], other: QuantityArray[Charge]
    ) -> QuantityArray[MagneticFluxDensity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MassFlowRate], other: QuantityArray[Density]
    ) -> QuantityArray[VolumetricFlowRate]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MassFlowRate],
        other: QuantityArray[DynamicViscosity],
    ) -> QuantityArray[Length]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MassFlowRate], other: QuantityArray[Frequency]
    ) -> QuantityArray[Mass]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MassFlowRate], other: QuantityArray[HeatFlux]
    ) -> QuantityArray[TimeSquared]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MassFlowRate], other: QuantityArray[Length]
    ) -> QuantityArray[DynamicViscosity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MassFlowRate], other: QuantityArray[MagneticFlux]
    ) -> QuantityArray[SurfaceChargeDensity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MassFlowRate],
        other: QuantityArray[MagneticFluxDensity],
    ) -> QuantityArray[Charge]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MassFlowRate], other: QuantityArray[Mass]
    ) -> QuantityArray[Frequency]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MassFlowRate], other: QuantityArray[MassFlowRate]
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MassFlowRate], other: QuantityArray[MolarFlowRate]
    ) -> QuantityArray[MolarMass]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MassFlowRate], other: QuantityArray[MolarMass]
    ) -> QuantityArray[MolarFlowRate]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MassFlowRate], other: QuantityArray[Proportion]
    ) -> QuantityArray[MassFlowRate]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MassFlowRate],
        other: QuantityArray[SurfaceChargeDensity],
    ) -> QuantityArray[MagneticFlux]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MassFlowRate],
        other: QuantityArray[SurfaceTension],
    ) -> QuantityArray[Time]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MassFlowRate], other: QuantityArray[Time]
    ) -> QuantityArray[SurfaceTension]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MassFlowRate], other: QuantityArray[TimeSquared]
    ) -> QuantityArray[HeatFlux]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MassFlowRate],
        other: QuantityArray[VolumetricFlowRate],
    ) -> QuantityArray[Density]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Molality], other: QuantityArray[Molality]
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Molality], other: QuantityArray[Proportion]
    ) -> QuantityArray[Molality]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MolarCharge], other: QuantityArray[Charge]
    ) -> QuantityArray[EntitiesPerAmount]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MolarCharge],
        other: QuantityArray[EntitiesPerAmount],
    ) -> QuantityArray[Charge]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MolarCharge], other: QuantityArray[MolarCharge]
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MolarCharge], other: QuantityArray[MolarMass]
    ) -> QuantityArray[SpecificCharge]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MolarCharge], other: QuantityArray[MolarVolume]
    ) -> QuantityArray[VolumeChargeDensity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MolarCharge], other: QuantityArray[Proportion]
    ) -> QuantityArray[MolarCharge]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MolarCharge], other: QuantityArray[SpecificCharge]
    ) -> QuantityArray[MolarMass]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MolarCharge],
        other: QuantityArray[VolumeChargeDensity],
    ) -> QuantityArray[MolarVolume]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MolarConcentration], other: QuantityArray[Density]
    ) -> QuantityArray[Molality]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MolarConcentration],
        other: QuantityArray[Molality],
    ) -> QuantityArray[Density]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MolarConcentration],
        other: QuantityArray[MolarConcentration],
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MolarConcentration],
        other: QuantityArray[Proportion],
    ) -> QuantityArray[MolarConcentration]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MolarEnergy], other: QuantityArray[Energy]
    ) -> QuantityArray[EntitiesPerAmount]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MolarEnergy], other: QuantityArray[EnergyDensity]
    ) -> QuantityArray[MolarVolume]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MolarEnergy],
        other: QuantityArray[EntitiesPerAmount],
    ) -> QuantityArray[Energy]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MolarEnergy], other: QuantityArray[MolarCharge]
    ) -> QuantityArray[Voltage]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MolarEnergy], other: QuantityArray[MolarEnergy]
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MolarEnergy],
        other: QuantityArray[MolarHeatCapacity],
    ) -> QuantityArray[TemperatureDelta]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MolarEnergy], other: QuantityArray[Pressure]
    ) -> QuantityArray[MolarVolume]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MolarEnergy], other: QuantityArray[Proportion]
    ) -> QuantityArray[MolarEnergy]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MolarEnergy], other: QuantityArray[SpecificEnergy]
    ) -> QuantityArray[MolarMass]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MolarEnergy],
        other: QuantityArray[TemperatureDelta],
    ) -> QuantityArray[MolarHeatCapacity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MolarEnergy],
        other: QuantityArray[VelocitySquared],
    ) -> QuantityArray[MolarMass]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MolarEnergy], other: QuantityArray[Voltage]
    ) -> QuantityArray[MolarCharge]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MolarEntropy],
        other: QuantityArray[EntitiesPerAmount],
    ) -> QuantityArray[Entropy]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MolarEntropy], other: QuantityArray[Entropy]
    ) -> QuantityArray[EntitiesPerAmount]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MolarEntropy], other: QuantityArray[MolarEntropy]
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MolarEntropy], other: QuantityArray[Proportion]
    ) -> QuantityArray[MolarEntropy]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MolarFlowRate],
        other: QuantityArray[AmountOfSubstance],
    ) -> QuantityArray[Frequency]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MolarFlowRate], other: QuantityArray[Frequency]
    ) -> QuantityArray[AmountOfSubstance]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MolarFlowRate], other: QuantityArray[MassFlowRate]
    ) -> QuantityArray[Molality]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MolarFlowRate], other: QuantityArray[Molality]
    ) -> QuantityArray[MassFlowRate]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MolarFlowRate],
        other: QuantityArray[MolarConcentration],
    ) -> QuantityArray[VolumetricFlowRate]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MolarFlowRate],
        other: QuantityArray[MolarFlowRate],
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MolarFlowRate], other: QuantityArray[Proportion]
    ) -> QuantityArray[MolarFlowRate]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MolarFlowRate],
        other: QuantityArray[VolumetricFlowRate],
    ) -> QuantityArray[MolarConcentration]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MolarHeatCapacity],
        other: QuantityArray[EntitiesPerAmount],
    ) -> QuantityArray[HeatCapacity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MolarHeatCapacity],
        other: QuantityArray[HeatCapacity],
    ) -> QuantityArray[EntitiesPerAmount]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MolarHeatCapacity],
        other: QuantityArray[MolarEnergy],
    ) -> QuantityArray[ReciprocalTemperature]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MolarHeatCapacity],
        other: QuantityArray[MolarHeatCapacity],
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MolarHeatCapacity],
        other: QuantityArray[MolarMass],
    ) -> QuantityArray[SpecificHeatCapacity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MolarHeatCapacity],
        other: QuantityArray[Proportion],
    ) -> QuantityArray[MolarHeatCapacity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MolarHeatCapacity],
        other: QuantityArray[ReciprocalTemperature],
    ) -> QuantityArray[MolarEnergy]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MolarHeatCapacity],
        other: QuantityArray[SpecificHeatCapacity],
    ) -> QuantityArray[MolarMass]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MolarMass], other: QuantityArray[Density]
    ) -> QuantityArray[MolarVolume]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MolarMass],
        other: QuantityArray[EntitiesPerAmount],
    ) -> QuantityArray[Mass]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MolarMass], other: QuantityArray[Mass]
    ) -> QuantityArray[EntitiesPerAmount]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MolarMass], other: QuantityArray[MolarMass]
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MolarMass], other: QuantityArray[MolarVolume]
    ) -> QuantityArray[Density]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MolarMass], other: QuantityArray[Proportion]
    ) -> QuantityArray[MolarMass]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MolarVolume],
        other: QuantityArray[EntitiesPerAmount],
    ) -> QuantityArray[Volume]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MolarVolume], other: QuantityArray[MolarVolume]
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MolarVolume], other: QuantityArray[Proportion]
    ) -> QuantityArray[MolarVolume]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MolarVolume], other: QuantityArray[Volume]
    ) -> QuantityArray[EntitiesPerAmount]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MomentOfInertia], other: QuantityArray[Area]
    ) -> QuantityArray[Mass]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MomentOfInertia],
        other: QuantityArray[FirstMomentOfMass],
    ) -> QuantityArray[Length]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MomentOfInertia], other: QuantityArray[Length]
    ) -> QuantityArray[FirstMomentOfMass]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MomentOfInertia], other: QuantityArray[Mass]
    ) -> QuantityArray[Area]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MomentOfInertia],
        other: QuantityArray[MomentOfInertia],
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MomentOfInertia], other: QuantityArray[Proportion]
    ) -> QuantityArray[MomentOfInertia]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Momentum], other: QuantityArray[AngularVelocity]
    ) -> QuantityArray[FirstMomentOfMass]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Momentum], other: QuantityArray[Area]
    ) -> QuantityArray[DynamicViscosity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Momentum], other: QuantityArray[DynamicViscosity]
    ) -> QuantityArray[Area]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Momentum], other: QuantityArray[FirstMomentOfMass]
    ) -> QuantityArray[Frequency]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Momentum], other: QuantityArray[Force]
    ) -> QuantityArray[Time]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Momentum], other: QuantityArray[Frequency]
    ) -> QuantityArray[FirstMomentOfMass]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Momentum], other: QuantityArray[Impulse]
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Momentum], other: QuantityArray[Length]
    ) -> QuantityArray[MassFlowRate]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Momentum],
        other: QuantityArray[LinearChargeDensity],
    ) -> QuantityArray[MagneticFlux]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Momentum], other: QuantityArray[MagneticFlux]
    ) -> QuantityArray[LinearChargeDensity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Momentum], other: QuantityArray[Mass]
    ) -> QuantityArray[Velocity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Momentum], other: QuantityArray[MassFlowRate]
    ) -> QuantityArray[Length]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Momentum], other: QuantityArray[Momentum]
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Momentum], other: QuantityArray[Proportion]
    ) -> QuantityArray[Momentum]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Momentum], other: QuantityArray[Time]
    ) -> QuantityArray[Force]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Momentum], other: QuantityArray[Velocity]
    ) -> QuantityArray[Mass]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Permeability], other: QuantityArray[Permeability]
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Permeability], other: QuantityArray[Proportion]
    ) -> QuantityArray[Permeability]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Permeability],
        other: QuantityArray[ResistancePerLength],
    ) -> QuantityArray[Time]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Permeability], other: QuantityArray[Time]
    ) -> QuantityArray[ResistancePerLength]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Permittivity],
        other: QuantityArray[ElectricalConductivity],
    ) -> QuantityArray[Time]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Permittivity], other: QuantityArray[Permittivity]
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Permittivity], other: QuantityArray[Proportion]
    ) -> QuantityArray[Permittivity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Permittivity], other: QuantityArray[Time]
    ) -> QuantityArray[ElectricalConductivity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Power], other: QuantityArray[AngularAcceleration]
    ) -> QuantityArray[AngularMomentum]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Power], other: QuantityArray[AngularMomentum]
    ) -> QuantityArray[AngularAcceleration]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Power], other: QuantityArray[AngularVelocity]
    ) -> QuantityArray[Torque]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Power], other: QuantityArray[Area]
    ) -> QuantityArray[HeatFlux]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Power], other: QuantityArray[Conductance]
    ) -> QuantityArray[VoltageSquared]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Power], other: QuantityArray[Current]
    ) -> QuantityArray[Voltage]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Power], other: QuantityArray[CurrentSquared]
    ) -> QuantityArray[Resistance]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Power], other: QuantityArray[Energy]
    ) -> QuantityArray[Frequency]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Power], other: QuantityArray[EnergyDensity]
    ) -> QuantityArray[VolumetricFlowRate]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Power], other: QuantityArray[FirstMomentOfMass]
    ) -> QuantityArray[Jerk]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Power], other: QuantityArray[Force]
    ) -> QuantityArray[Velocity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Power], other: QuantityArray[Frequency]
    ) -> QuantityArray[Energy]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Power], other: QuantityArray[HeatCapacity]
    ) -> QuantityArray[HeatingRate]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Power], other: QuantityArray[HeatFlux]
    ) -> QuantityArray[Area]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Power], other: QuantityArray[HeatingRate]
    ) -> QuantityArray[HeatCapacity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Power], other: QuantityArray[Impulse]
    ) -> QuantityArray[Acceleration]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Power], other: QuantityArray[Jerk]
    ) -> QuantityArray[FirstMomentOfMass]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Power], other: QuantityArray[KinematicViscosity]
    ) -> QuantityArray[SurfaceTension]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Power], other: QuantityArray[LengthTemperature]
    ) -> QuantityArray[ThermalConductivity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Power], other: QuantityArray[Mass]
    ) -> QuantityArray[SpecificPower]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Power], other: QuantityArray[MolarEnergy]
    ) -> QuantityArray[MolarFlowRate]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Power], other: QuantityArray[MolarFlowRate]
    ) -> QuantityArray[MolarEnergy]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Power], other: QuantityArray[Momentum]
    ) -> QuantityArray[Acceleration]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Power], other: QuantityArray[Power]
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Power], other: QuantityArray[Pressure]
    ) -> QuantityArray[VolumetricFlowRate]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Power], other: QuantityArray[Proportion]
    ) -> QuantityArray[Power]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Power], other: QuantityArray[Resistance]
    ) -> QuantityArray[CurrentSquared]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Power], other: QuantityArray[SpecificEnergy]
    ) -> QuantityArray[MassFlowRate]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Power], other: QuantityArray[SpecificPower]
    ) -> QuantityArray[Mass]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Power], other: QuantityArray[SurfaceTension]
    ) -> QuantityArray[KinematicViscosity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Power], other: QuantityArray[ThermalConductivity]
    ) -> QuantityArray[LengthTemperature]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Power], other: QuantityArray[Torque]
    ) -> QuantityArray[AngularVelocity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Power], other: QuantityArray[Velocity]
    ) -> QuantityArray[Force]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Power], other: QuantityArray[VelocitySquared]
    ) -> QuantityArray[MassFlowRate]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Power], other: QuantityArray[Voltage]
    ) -> QuantityArray[Current]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Power], other: QuantityArray[VoltageSquared]
    ) -> QuantityArray[Conductance]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Pressure], other: QuantityArray[Density]
    ) -> QuantityArray[SpecificEnergy]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Pressure], other: QuantityArray[DynamicViscosity]
    ) -> QuantityArray[Frequency]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Pressure],
        other: QuantityArray[ElectricFieldStrength],
    ) -> QuantityArray[SurfaceChargeDensity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Pressure],
        other: QuantityArray[ElectricFieldStrengthSquared],
    ) -> QuantityArray[Permittivity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Pressure], other: QuantityArray[EnergyDensity]
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Pressure], other: QuantityArray[Frequency]
    ) -> QuantityArray[DynamicViscosity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Pressure], other: QuantityArray[Impulse]
    ) -> QuantityArray[SurfaceActivity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Pressure],
        other: QuantityArray[MagneticFieldStrength],
    ) -> QuantityArray[MagneticFluxDensity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Pressure],
        other: QuantityArray[MagneticFluxDensity],
    ) -> QuantityArray[MagneticFieldStrength]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Pressure],
        other: QuantityArray[MolarConcentration],
    ) -> QuantityArray[MolarEnergy]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Pressure], other: QuantityArray[MolarEnergy]
    ) -> QuantityArray[MolarConcentration]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Pressure], other: QuantityArray[Momentum]
    ) -> QuantityArray[SurfaceActivity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Pressure], other: QuantityArray[Permittivity]
    ) -> QuantityArray[ElectricFieldStrengthSquared]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Pressure], other: QuantityArray[Pressure]
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Pressure], other: QuantityArray[Proportion]
    ) -> QuantityArray[Pressure]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Pressure], other: QuantityArray[SpecificEnergy]
    ) -> QuantityArray[Density]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Pressure],
        other: QuantityArray[SurfaceChargeDensity],
    ) -> QuantityArray[ElectricFieldStrength]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Pressure], other: QuantityArray[VelocitySquared]
    ) -> QuantityArray[Density]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Pressure], other: QuantityArray[Voltage]
    ) -> QuantityArray[VolumeChargeDensity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Pressure],
        other: QuantityArray[VolumeChargeDensity],
    ) -> QuantityArray[Voltage]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Proportion],
        other: QuantityArray[AmountOfSubstance],
    ) -> QuantityArray[EntitiesPerAmount]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Proportion], other: QuantityArray[Conductance]
    ) -> QuantityArray[Resistance]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Proportion],
        other: QuantityArray[ElectricalConductivity],
    ) -> QuantityArray[ElectricalResistivity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Proportion],
        other: QuantityArray[ElectricalResistivity],
    ) -> QuantityArray[ElectricalConductivity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Proportion],
        other: QuantityArray[EntitiesPerAmount],
    ) -> QuantityArray[AmountOfSubstance]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Proportion], other: QuantityArray[Frequency]
    ) -> QuantityArray[Time]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Proportion], other: QuantityArray[Molality]
    ) -> QuantityArray[MolarMass]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Proportion],
        other: QuantityArray[MolarConcentration],
    ) -> QuantityArray[MolarVolume]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Proportion], other: QuantityArray[MolarMass]
    ) -> QuantityArray[Molality]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Proportion], other: QuantityArray[MolarVolume]
    ) -> QuantityArray[MolarConcentration]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Proportion], other: QuantityArray[Proportion]
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Proportion],
        other: QuantityArray[ReciprocalTemperature],
    ) -> QuantityArray[TemperatureDelta]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Proportion], other: QuantityArray[Resistance]
    ) -> QuantityArray[Conductance]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Proportion], other: QuantityArray[SampleRate]
    ) -> QuantityArray[SamplingPeriod]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Proportion], other: QuantityArray[SamplingPeriod]
    ) -> QuantityArray[SampleRate]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Proportion],
        other: QuantityArray[TemperatureDelta],
    ) -> QuantityArray[ReciprocalTemperature]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Proportion], other: QuantityArray[Time]
    ) -> QuantityArray[Frequency]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Reactance], other: QuantityArray[Proportion]
    ) -> QuantityArray[Reactance]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Reactance], other: QuantityArray[Reactance]
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[ReactivePower], other: QuantityArray[Proportion]
    ) -> QuantityArray[ReactivePower]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[ReactivePower],
        other: QuantityArray[ReactivePower],
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[ReciprocalTemperature],
        other: QuantityArray[Proportion],
    ) -> QuantityArray[ReciprocalTemperature]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[ReciprocalTemperature],
        other: QuantityArray[ReciprocalTemperature],
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Resistance], other: QuantityArray[Frequency]
    ) -> QuantityArray[Inductance]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Resistance], other: QuantityArray[Inductance]
    ) -> QuantityArray[Frequency]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Resistance], other: QuantityArray[Length]
    ) -> QuantityArray[ResistancePerLength]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Resistance], other: QuantityArray[Permeability]
    ) -> QuantityArray[Velocity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Resistance], other: QuantityArray[Proportion]
    ) -> QuantityArray[Resistance]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Resistance], other: QuantityArray[Resistance]
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Resistance],
        other: QuantityArray[ResistancePerLength],
    ) -> QuantityArray[Length]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Resistance], other: QuantityArray[Velocity]
    ) -> QuantityArray[Permeability]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[ResistancePerLength],
        other: QuantityArray[Frequency],
    ) -> QuantityArray[Permeability]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[ResistancePerLength],
        other: QuantityArray[Permeability],
    ) -> QuantityArray[Frequency]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[ResistancePerLength],
        other: QuantityArray[Proportion],
    ) -> QuantityArray[ResistancePerLength]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[ResistancePerLength],
        other: QuantityArray[ResistancePerLength],
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[SampleRate], other: QuantityArray[Proportion]
    ) -> QuantityArray[SampleRate]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[SampleRate], other: QuantityArray[SampleRate]
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[SamplingPeriod], other: QuantityArray[Proportion]
    ) -> QuantityArray[SamplingPeriod]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[SamplingPeriod],
        other: QuantityArray[SamplingPeriod],
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Snap], other: QuantityArray[Frequency]
    ) -> QuantityArray[Jerk]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Snap], other: QuantityArray[Jerk]
    ) -> QuantityArray[Frequency]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Snap], other: QuantityArray[Proportion]
    ) -> QuantityArray[Snap]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Snap], other: QuantityArray[Snap]
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[SolidAngle], other: QuantityArray[Proportion]
    ) -> QuantityArray[SolidAngle]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[SolidAngle], other: QuantityArray[SolidAngle]
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[SpecificActivity],
        other: QuantityArray[Proportion],
    ) -> QuantityArray[SpecificActivity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[SpecificActivity],
        other: QuantityArray[SpecificActivity],
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[SpecificCharge], other: QuantityArray[Molality]
    ) -> QuantityArray[MolarCharge]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[SpecificCharge], other: QuantityArray[MolarCharge]
    ) -> QuantityArray[Molality]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[SpecificCharge], other: QuantityArray[Proportion]
    ) -> QuantityArray[SpecificCharge]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[SpecificCharge],
        other: QuantityArray[SpecificCharge],
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[SpecificCharge],
        other: QuantityArray[SpecificCurrent],
    ) -> QuantityArray[Time]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[SpecificCharge], other: QuantityArray[Time]
    ) -> QuantityArray[SpecificCurrent]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[SpecificCurrent], other: QuantityArray[Charge]
    ) -> QuantityArray[SpecificActivity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[SpecificCurrent], other: QuantityArray[Frequency]
    ) -> QuantityArray[SpecificCharge]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[SpecificCurrent], other: QuantityArray[Proportion]
    ) -> QuantityArray[SpecificCurrent]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[SpecificCurrent],
        other: QuantityArray[SpecificActivity],
    ) -> QuantityArray[Charge]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[SpecificCurrent],
        other: QuantityArray[SpecificCharge],
    ) -> QuantityArray[Frequency]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[SpecificCurrent],
        other: QuantityArray[SpecificCurrent],
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[SpecificEnergy],
        other: QuantityArray[Acceleration],
    ) -> QuantityArray[Length]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[SpecificEnergy], other: QuantityArray[Frequency]
    ) -> QuantityArray[KinematicViscosity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[SpecificEnergy],
        other: QuantityArray[KinematicViscosity],
    ) -> QuantityArray[Frequency]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[SpecificEnergy], other: QuantityArray[Length]
    ) -> QuantityArray[Acceleration]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[SpecificEnergy],
        other: QuantityArray[MagneticFlux],
    ) -> QuantityArray[SpecificCurrent]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[SpecificEnergy], other: QuantityArray[Molality]
    ) -> QuantityArray[MolarEnergy]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[SpecificEnergy], other: QuantityArray[MolarEnergy]
    ) -> QuantityArray[Molality]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[SpecificEnergy], other: QuantityArray[Proportion]
    ) -> QuantityArray[SpecificEnergy]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[SpecificEnergy],
        other: QuantityArray[SpecificCharge],
    ) -> QuantityArray[Voltage]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[SpecificEnergy],
        other: QuantityArray[SpecificCurrent],
    ) -> QuantityArray[MagneticFlux]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[SpecificEnergy],
        other: QuantityArray[SpecificEnergy],
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[SpecificEnergy],
        other: QuantityArray[SpecificHeatCapacity],
    ) -> QuantityArray[TemperatureDelta]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[SpecificEnergy],
        other: QuantityArray[SpecificPower],
    ) -> QuantityArray[Time]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[SpecificEnergy],
        other: QuantityArray[TemperatureDelta],
    ) -> QuantityArray[SpecificHeatCapacity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[SpecificEnergy], other: QuantityArray[Time]
    ) -> QuantityArray[SpecificPower]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[SpecificEnergy], other: QuantityArray[Velocity]
    ) -> QuantityArray[Velocity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[SpecificEnergy],
        other: QuantityArray[VelocitySquared],
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[SpecificEnergy], other: QuantityArray[Voltage]
    ) -> QuantityArray[SpecificCharge]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[SpecificEntropy], other: QuantityArray[Proportion]
    ) -> QuantityArray[SpecificEntropy]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[SpecificEntropy],
        other: QuantityArray[SpecificEntropy],
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[SpecificHeatCapacity],
        other: QuantityArray[Molality],
    ) -> QuantityArray[MolarHeatCapacity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[SpecificHeatCapacity],
        other: QuantityArray[MolarHeatCapacity],
    ) -> QuantityArray[Molality]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[SpecificHeatCapacity],
        other: QuantityArray[Proportion],
    ) -> QuantityArray[SpecificHeatCapacity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[SpecificHeatCapacity],
        other: QuantityArray[SpecificEnergy],
    ) -> QuantityArray[ReciprocalTemperature]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[SpecificHeatCapacity],
        other: QuantityArray[SpecificHeatCapacity],
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[SpecificHeatCapacity],
        other: QuantityArray[VelocitySquared],
    ) -> QuantityArray[ReciprocalTemperature]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[SpecificPower], other: QuantityArray[Acceleration]
    ) -> QuantityArray[Velocity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[SpecificPower], other: QuantityArray[Energy]
    ) -> QuantityArray[SpecificActivity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[SpecificPower], other: QuantityArray[HeatingRate]
    ) -> QuantityArray[SpecificHeatCapacity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[SpecificPower], other: QuantityArray[Jerk]
    ) -> QuantityArray[Length]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[SpecificPower], other: QuantityArray[Length]
    ) -> QuantityArray[Jerk]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[SpecificPower], other: QuantityArray[Proportion]
    ) -> QuantityArray[SpecificPower]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[SpecificPower],
        other: QuantityArray[SpecificActivity],
    ) -> QuantityArray[Energy]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[SpecificPower],
        other: QuantityArray[SpecificCurrent],
    ) -> QuantityArray[Voltage]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[SpecificPower],
        other: QuantityArray[SpecificEnergy],
    ) -> QuantityArray[Frequency]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[SpecificPower],
        other: QuantityArray[SpecificHeatCapacity],
    ) -> QuantityArray[HeatingRate]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[SpecificPower],
        other: QuantityArray[SpecificPower],
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[SpecificPower], other: QuantityArray[Velocity]
    ) -> QuantityArray[Acceleration]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[SpecificPower],
        other: QuantityArray[VelocitySquared],
    ) -> QuantityArray[Frequency]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[SpecificPower], other: QuantityArray[Voltage]
    ) -> QuantityArray[SpecificCurrent]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Stress], other: QuantityArray[DynamicViscosity]
    ) -> QuantityArray[Frequency]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Stress], other: QuantityArray[Frequency]
    ) -> QuantityArray[DynamicViscosity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Stress], other: QuantityArray[Proportion]
    ) -> QuantityArray[Stress]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Stress], other: QuantityArray[Stress]
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[SurfaceActivity],
        other: QuantityArray[ActivityConcentration],
    ) -> QuantityArray[Length]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[SurfaceActivity], other: QuantityArray[Length]
    ) -> QuantityArray[ActivityConcentration]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[SurfaceActivity], other: QuantityArray[Proportion]
    ) -> QuantityArray[SurfaceActivity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[SurfaceActivity],
        other: QuantityArray[SurfaceActivity],
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[SurfaceChargeDensity],
        other: QuantityArray[Conductance],
    ) -> QuantityArray[MagneticFluxDensity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[SurfaceChargeDensity],
        other: QuantityArray[CurrentDensity],
    ) -> QuantityArray[Time]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[SurfaceChargeDensity],
        other: QuantityArray[ElectricFieldStrength],
    ) -> QuantityArray[Permittivity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[SurfaceChargeDensity],
        other: QuantityArray[Length],
    ) -> QuantityArray[VolumeChargeDensity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[SurfaceChargeDensity],
        other: QuantityArray[MagneticFluxDensity],
    ) -> QuantityArray[Conductance]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[SurfaceChargeDensity],
        other: QuantityArray[Permittivity],
    ) -> QuantityArray[ElectricFieldStrength]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[SurfaceChargeDensity],
        other: QuantityArray[Proportion],
    ) -> QuantityArray[SurfaceChargeDensity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[SurfaceChargeDensity],
        other: QuantityArray[SurfaceChargeDensity],
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[SurfaceChargeDensity], other: QuantityArray[Time]
    ) -> QuantityArray[CurrentDensity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[SurfaceChargeDensity],
        other: QuantityArray[VolumeChargeDensity],
    ) -> QuantityArray[Length]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[SurfaceTension], other: QuantityArray[Capacitance]
    ) -> QuantityArray[ElectricFieldStrengthSquared]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[SurfaceTension], other: QuantityArray[Current]
    ) -> QuantityArray[MagneticFluxDensity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[SurfaceTension],
        other: QuantityArray[CurrentDensity],
    ) -> QuantityArray[MagneticFlux]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[SurfaceTension],
        other: QuantityArray[DynamicViscosity],
    ) -> QuantityArray[Velocity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[SurfaceTension],
        other: QuantityArray[ElectricFieldStrength],
    ) -> QuantityArray[LinearChargeDensity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[SurfaceTension],
        other: QuantityArray[ElectricFieldStrengthSquared],
    ) -> QuantityArray[Capacitance]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[SurfaceTension],
        other: QuantityArray[EnergyDensity],
    ) -> QuantityArray[Length]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[SurfaceTension], other: QuantityArray[Frequency]
    ) -> QuantityArray[MassFlowRate]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[SurfaceTension], other: QuantityArray[HeatFlux]
    ) -> QuantityArray[Time]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[SurfaceTension], other: QuantityArray[Length]
    ) -> QuantityArray[Pressure]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[SurfaceTension],
        other: QuantityArray[LinearChargeDensity],
    ) -> QuantityArray[ElectricFieldStrength]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[SurfaceTension],
        other: QuantityArray[MagneticFlux],
    ) -> QuantityArray[CurrentDensity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[SurfaceTension],
        other: QuantityArray[MagneticFluxDensity],
    ) -> QuantityArray[Current]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[SurfaceTension],
        other: QuantityArray[MassFlowRate],
    ) -> QuantityArray[Frequency]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[SurfaceTension], other: QuantityArray[Pressure]
    ) -> QuantityArray[Length]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[SurfaceTension], other: QuantityArray[Proportion]
    ) -> QuantityArray[SurfaceTension]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[SurfaceTension],
        other: QuantityArray[SurfaceChargeDensity],
    ) -> QuantityArray[Voltage]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[SurfaceTension],
        other: QuantityArray[SurfaceTension],
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[SurfaceTension], other: QuantityArray[Time]
    ) -> QuantityArray[HeatFlux]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[SurfaceTension], other: QuantityArray[Velocity]
    ) -> QuantityArray[DynamicViscosity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[SurfaceTension], other: QuantityArray[Voltage]
    ) -> QuantityArray[SurfaceChargeDensity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[TemperatureDelta],
        other: QuantityArray[HeatingRate],
    ) -> QuantityArray[Time]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[TemperatureDelta], other: QuantityArray[Length]
    ) -> QuantityArray[TemperatureGradient]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[TemperatureDelta],
        other: QuantityArray[Proportion],
    ) -> QuantityArray[TemperatureDelta]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[TemperatureDelta],
        other: QuantityArray[TemperatureDelta],
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[TemperatureDelta],
        other: QuantityArray[TemperatureGradient],
    ) -> QuantityArray[Length]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[TemperatureDelta], other: QuantityArray[Time]
    ) -> QuantityArray[HeatingRate]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[TemperatureGradient],
        other: QuantityArray[Proportion],
    ) -> QuantityArray[TemperatureGradient]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[TemperatureGradient],
        other: QuantityArray[TemperatureGradient],
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[ThermalConductivity],
        other: QuantityArray[DynamicViscosity],
    ) -> QuantityArray[SpecificHeatCapacity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[ThermalConductivity],
        other: QuantityArray[Proportion],
    ) -> QuantityArray[ThermalConductivity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[ThermalConductivity],
        other: QuantityArray[SpecificHeatCapacity],
    ) -> QuantityArray[DynamicViscosity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[ThermalConductivity],
        other: QuantityArray[ThermalConductivity],
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Time], other: QuantityArray[Capacitance]
    ) -> QuantityArray[Resistance]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Time], other: QuantityArray[Conductance]
    ) -> QuantityArray[Inductance]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Time], other: QuantityArray[ElectricalResistivity]
    ) -> QuantityArray[Permittivity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Time], other: QuantityArray[Frequency]
    ) -> QuantityArray[TimeSquared]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Time], other: QuantityArray[Inductance]
    ) -> QuantityArray[Conductance]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Time], other: QuantityArray[Permittivity]
    ) -> QuantityArray[ElectricalResistivity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Time], other: QuantityArray[Proportion]
    ) -> QuantityArray[Time]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Time], other: QuantityArray[Resistance]
    ) -> QuantityArray[Capacitance]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Time], other: QuantityArray[Time]
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Time], other: QuantityArray[TimeSquared]
    ) -> QuantityArray[Frequency]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[TimeCubed], other: QuantityArray[Frequency]
    ) -> QuantityArray[TimeFourthPower]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[TimeCubed], other: QuantityArray[Proportion]
    ) -> QuantityArray[TimeCubed]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[TimeCubed], other: QuantityArray[Time]
    ) -> QuantityArray[TimeSquared]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[TimeCubed], other: QuantityArray[TimeCubed]
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[TimeCubed], other: QuantityArray[TimeFourthPower]
    ) -> QuantityArray[Frequency]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[TimeCubed], other: QuantityArray[TimeSquared]
    ) -> QuantityArray[Time]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[TimeFourthPower], other: QuantityArray[Proportion]
    ) -> QuantityArray[TimeFourthPower]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[TimeFourthPower], other: QuantityArray[Time]
    ) -> QuantityArray[TimeCubed]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[TimeFourthPower], other: QuantityArray[TimeCubed]
    ) -> QuantityArray[Time]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[TimeFourthPower],
        other: QuantityArray[TimeFourthPower],
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[TimeFourthPower],
        other: QuantityArray[TimeSquared],
    ) -> QuantityArray[TimeSquared]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[TimeSquared], other: QuantityArray[Capacitance]
    ) -> QuantityArray[Inductance]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[TimeSquared], other: QuantityArray[Frequency]
    ) -> QuantityArray[TimeCubed]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[TimeSquared], other: QuantityArray[Inductance]
    ) -> QuantityArray[Capacitance]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[TimeSquared], other: QuantityArray[Proportion]
    ) -> QuantityArray[TimeSquared]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[TimeSquared], other: QuantityArray[Time]
    ) -> QuantityArray[Time]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[TimeSquared], other: QuantityArray[TimeCubed]
    ) -> QuantityArray[Frequency]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[TimeSquared], other: QuantityArray[TimeSquared]
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Torque], other: QuantityArray[AngularAcceleration]
    ) -> QuantityArray[MomentOfInertia]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Torque], other: QuantityArray[AngularMomentum]
    ) -> QuantityArray[Frequency]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Torque], other: QuantityArray[Force]
    ) -> QuantityArray[Length]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Torque], other: QuantityArray[Frequency]
    ) -> QuantityArray[AngularMomentum]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Torque], other: QuantityArray[Length]
    ) -> QuantityArray[Force]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Torque], other: QuantityArray[MomentOfInertia]
    ) -> QuantityArray[AngularAcceleration]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Torque], other: QuantityArray[Proportion]
    ) -> QuantityArray[Torque]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Torque], other: QuantityArray[Torque]
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Velocity], other: QuantityArray[Acceleration]
    ) -> QuantityArray[Time]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Velocity], other: QuantityArray[AngularVelocity]
    ) -> QuantityArray[Length]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Velocity], other: QuantityArray[FirstMomentOfMass]
    ) -> QuantityArray[SpecificActivity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Velocity], other: QuantityArray[Frequency]
    ) -> QuantityArray[Length]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Velocity], other: QuantityArray[Jerk]
    ) -> QuantityArray[TimeSquared]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Velocity], other: QuantityArray[Length]
    ) -> QuantityArray[Frequency]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Velocity], other: QuantityArray[Proportion]
    ) -> QuantityArray[Velocity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Velocity], other: QuantityArray[Snap]
    ) -> QuantityArray[TimeCubed]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Velocity], other: QuantityArray[SpecificActivity]
    ) -> QuantityArray[FirstMomentOfMass]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Velocity], other: QuantityArray[SurfaceActivity]
    ) -> QuantityArray[Volume]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Velocity], other: QuantityArray[Time]
    ) -> QuantityArray[Acceleration]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Velocity], other: QuantityArray[TimeCubed]
    ) -> QuantityArray[Snap]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Velocity], other: QuantityArray[TimeSquared]
    ) -> QuantityArray[Jerk]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Velocity], other: QuantityArray[Velocity]
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Velocity], other: QuantityArray[Volume]
    ) -> QuantityArray[SurfaceActivity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[VelocitySquared],
        other: QuantityArray[Acceleration],
    ) -> QuantityArray[Length]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[VelocitySquared], other: QuantityArray[Frequency]
    ) -> QuantityArray[KinematicViscosity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[VelocitySquared],
        other: QuantityArray[KinematicViscosity],
    ) -> QuantityArray[Frequency]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[VelocitySquared], other: QuantityArray[Length]
    ) -> QuantityArray[Acceleration]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[VelocitySquared],
        other: QuantityArray[MagneticFlux],
    ) -> QuantityArray[SpecificCurrent]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[VelocitySquared], other: QuantityArray[Molality]
    ) -> QuantityArray[MolarEnergy]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[VelocitySquared],
        other: QuantityArray[MolarEnergy],
    ) -> QuantityArray[Molality]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[VelocitySquared], other: QuantityArray[Proportion]
    ) -> QuantityArray[VelocitySquared]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[VelocitySquared],
        other: QuantityArray[SpecificCharge],
    ) -> QuantityArray[Voltage]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[VelocitySquared],
        other: QuantityArray[SpecificCurrent],
    ) -> QuantityArray[MagneticFlux]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[VelocitySquared],
        other: QuantityArray[SpecificEnergy],
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[VelocitySquared],
        other: QuantityArray[SpecificHeatCapacity],
    ) -> QuantityArray[TemperatureDelta]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[VelocitySquared],
        other: QuantityArray[SpecificPower],
    ) -> QuantityArray[Time]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[VelocitySquared],
        other: QuantityArray[TemperatureDelta],
    ) -> QuantityArray[SpecificHeatCapacity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[VelocitySquared], other: QuantityArray[Time]
    ) -> QuantityArray[SpecificPower]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[VelocitySquared], other: QuantityArray[Velocity]
    ) -> QuantityArray[Velocity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[VelocitySquared],
        other: QuantityArray[VelocitySquared],
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[VelocitySquared], other: QuantityArray[Voltage]
    ) -> QuantityArray[SpecificCharge]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Voltage], other: QuantityArray[Current]
    ) -> QuantityArray[Resistance]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Voltage],
        other: QuantityArray[ElectricFieldStrength],
    ) -> QuantityArray[Length]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Voltage],
        other: QuantityArray[ElectricalResistivity],
    ) -> QuantityArray[MagneticFieldStrength]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Voltage], other: QuantityArray[Frequency]
    ) -> QuantityArray[MagneticFlux]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Voltage], other: QuantityArray[KinematicViscosity]
    ) -> QuantityArray[MagneticFluxDensity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Voltage], other: QuantityArray[Length]
    ) -> QuantityArray[ElectricFieldStrength]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Voltage],
        other: QuantityArray[MagneticFieldStrength],
    ) -> QuantityArray[ElectricalResistivity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Voltage], other: QuantityArray[MagneticFlux]
    ) -> QuantityArray[Frequency]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Voltage],
        other: QuantityArray[MagneticFluxDensity],
    ) -> QuantityArray[KinematicViscosity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Voltage], other: QuantityArray[Proportion]
    ) -> QuantityArray[Voltage]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Voltage], other: QuantityArray[Resistance]
    ) -> QuantityArray[Current]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Voltage], other: QuantityArray[Voltage]
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[VoltageSquared], other: QuantityArray[Area]
    ) -> QuantityArray[ElectricFieldStrengthSquared]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[VoltageSquared],
        other: QuantityArray[ElectricFieldStrengthSquared],
    ) -> QuantityArray[Area]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[VoltageSquared], other: QuantityArray[Power]
    ) -> QuantityArray[Resistance]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[VoltageSquared], other: QuantityArray[Proportion]
    ) -> QuantityArray[VoltageSquared]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[VoltageSquared], other: QuantityArray[Resistance]
    ) -> QuantityArray[Power]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[VoltageSquared], other: QuantityArray[Voltage]
    ) -> QuantityArray[Voltage]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[VoltageSquared],
        other: QuantityArray[VoltageSquared],
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Volume], other: QuantityArray[AmountOfSubstance]
    ) -> QuantityArray[MolarVolume]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Volume], other: QuantityArray[Area]
    ) -> QuantityArray[Length]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Volume], other: QuantityArray[Length]
    ) -> QuantityArray[Area]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Volume], other: QuantityArray[MolarVolume]
    ) -> QuantityArray[AmountOfSubstance]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Volume], other: QuantityArray[Proportion]
    ) -> QuantityArray[Volume]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Volume], other: QuantityArray[Time]
    ) -> QuantityArray[VolumetricFlowRate]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Volume], other: QuantityArray[Volume]
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Volume], other: QuantityArray[VolumetricFlowRate]
    ) -> QuantityArray[Time]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[VolumeChargeDensity],
        other: QuantityArray[Density],
    ) -> QuantityArray[SpecificCharge]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[VolumeChargeDensity],
        other: QuantityArray[ElectricalConductivity],
    ) -> QuantityArray[MagneticFluxDensity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[VolumeChargeDensity],
        other: QuantityArray[MagneticFluxDensity],
    ) -> QuantityArray[ElectricalConductivity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[VolumeChargeDensity],
        other: QuantityArray[MolarCharge],
    ) -> QuantityArray[MolarConcentration]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[VolumeChargeDensity],
        other: QuantityArray[MolarConcentration],
    ) -> QuantityArray[MolarCharge]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[VolumeChargeDensity],
        other: QuantityArray[Proportion],
    ) -> QuantityArray[VolumeChargeDensity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[VolumeChargeDensity],
        other: QuantityArray[SpecificCharge],
    ) -> QuantityArray[Density]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[VolumeChargeDensity],
        other: QuantityArray[VolumeChargeDensity],
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[VolumetricFlowRate], other: QuantityArray[Area]
    ) -> QuantityArray[Velocity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[VolumetricFlowRate],
        other: QuantityArray[Frequency],
    ) -> QuantityArray[Volume]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[VolumetricFlowRate],
        other: QuantityArray[KinematicViscosity],
    ) -> QuantityArray[Length]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[VolumetricFlowRate], other: QuantityArray[Length]
    ) -> QuantityArray[KinematicViscosity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[VolumetricFlowRate],
        other: QuantityArray[MolarFlowRate],
    ) -> QuantityArray[MolarVolume]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[VolumetricFlowRate],
        other: QuantityArray[MolarVolume],
    ) -> QuantityArray[MolarFlowRate]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[VolumetricFlowRate],
        other: QuantityArray[Proportion],
    ) -> QuantityArray[VolumetricFlowRate]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[VolumetricFlowRate],
        other: QuantityArray[Velocity],
    ) -> QuantityArray[Area]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[VolumetricFlowRate], other: QuantityArray[Volume]
    ) -> QuantityArray[Frequency]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[VolumetricFlowRate],
        other: QuantityArray[VolumetricFlowRate],
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[AbsorbedDose], other: AbsorbedDose
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[AbsorbedDose], other: AbsorbedDoseRate
    ) -> QuantityArray[Time]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[AbsorbedDose], other: Proportion
    ) -> QuantityArray[AbsorbedDose]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[AbsorbedDose], other: Time
    ) -> QuantityArray[AbsorbedDoseRate]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[AbsorbedDoseRate], other: AbsorbedDoseRate
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[AbsorbedDoseRate], other: Proportion
    ) -> QuantityArray[AbsorbedDoseRate]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Acceleration], other: Acceleration
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Acceleration], other: AngularAcceleration
    ) -> QuantityArray[Length]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Acceleration], other: AngularVelocity
    ) -> QuantityArray[Velocity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Acceleration], other: AngularVelocitySquared
    ) -> QuantityArray[Length]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Acceleration], other: ElectricFieldStrength
    ) -> QuantityArray[SpecificCharge]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Acceleration], other: Frequency
    ) -> QuantityArray[Velocity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Acceleration], other: Impulse
    ) -> QuantityArray[SpecificActivity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Acceleration], other: Jerk
    ) -> QuantityArray[Time]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Acceleration], other: Momentum
    ) -> QuantityArray[SpecificActivity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Acceleration], other: Proportion
    ) -> QuantityArray[Acceleration]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Acceleration], other: Snap
    ) -> QuantityArray[TimeSquared]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Acceleration], other: SpecificCharge
    ) -> QuantityArray[ElectricFieldStrength]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Acceleration], other: SpecificHeatCapacity
    ) -> QuantityArray[TemperatureGradient]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Acceleration], other: SurfaceActivity
    ) -> QuantityArray[VolumetricFlowRate]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Acceleration], other: TemperatureGradient
    ) -> QuantityArray[SpecificHeatCapacity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Acceleration], other: Time
    ) -> QuantityArray[Jerk]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Acceleration], other: TimeSquared
    ) -> QuantityArray[Snap]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Acceleration], other: Velocity
    ) -> QuantityArray[Frequency]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Acceleration], other: VolumetricFlowRate
    ) -> QuantityArray[SurfaceActivity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Activity], other: Activity
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Activity], other: ActivityConcentration
    ) -> QuantityArray[Volume]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Activity], other: Area
    ) -> QuantityArray[SurfaceActivity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Activity], other: Mass
    ) -> QuantityArray[SpecificActivity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Activity], other: Proportion
    ) -> QuantityArray[Activity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Activity], other: SpecificActivity
    ) -> QuantityArray[Mass]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Activity], other: SurfaceActivity
    ) -> QuantityArray[Area]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Activity], other: Volume
    ) -> QuantityArray[ActivityConcentration]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[ActivityConcentration],
        other: ActivityConcentration,
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[ActivityConcentration], other: Density
    ) -> QuantityArray[SpecificActivity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[ActivityConcentration], other: Proportion
    ) -> QuantityArray[ActivityConcentration]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[ActivityConcentration], other: SpecificActivity
    ) -> QuantityArray[Density]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[AmountOfSubstance], other: AmountOfSubstance
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[AmountOfSubstance], other: Mass
    ) -> QuantityArray[Molality]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[AmountOfSubstance], other: Molality
    ) -> QuantityArray[Mass]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[AmountOfSubstance], other: MolarConcentration
    ) -> QuantityArray[Volume]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[AmountOfSubstance], other: MolarFlowRate
    ) -> QuantityArray[Time]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[AmountOfSubstance], other: Proportion
    ) -> QuantityArray[AmountOfSubstance]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[AmountOfSubstance], other: Time
    ) -> QuantityArray[MolarFlowRate]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[AmountOfSubstance], other: Volume
    ) -> QuantityArray[MolarConcentration]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[AngularAcceleration], other: AngularAcceleration
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[AngularAcceleration], other: AngularJerk
    ) -> QuantityArray[Time]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[AngularAcceleration], other: AngularVelocity
    ) -> QuantityArray[Frequency]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[AngularAcceleration], other: Frequency
    ) -> QuantityArray[AngularVelocity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[AngularAcceleration], other: Proportion
    ) -> QuantityArray[AngularAcceleration]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[AngularAcceleration], other: Time
    ) -> QuantityArray[AngularJerk]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[AngularDisplacement], other: AngularAcceleration
    ) -> QuantityArray[TimeSquared]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[AngularDisplacement], other: AngularDisplacement
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[AngularDisplacement], other: AngularJerk
    ) -> QuantityArray[TimeCubed]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[AngularDisplacement], other: AngularVelocity
    ) -> QuantityArray[Time]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[AngularDisplacement], other: Proportion
    ) -> QuantityArray[AngularDisplacement]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[AngularDisplacement], other: Time
    ) -> QuantityArray[AngularVelocity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[AngularDisplacement], other: TimeCubed
    ) -> QuantityArray[AngularJerk]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[AngularDisplacement], other: TimeSquared
    ) -> QuantityArray[AngularAcceleration]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[AngularJerk], other: AngularAcceleration
    ) -> QuantityArray[Frequency]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[AngularJerk], other: AngularJerk
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[AngularJerk], other: Frequency
    ) -> QuantityArray[AngularAcceleration]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[AngularJerk], other: Proportion
    ) -> QuantityArray[AngularJerk]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[AngularMomentum], other: AngularMomentum
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[AngularMomentum], other: AngularVelocity
    ) -> QuantityArray[MomentOfInertia]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[AngularMomentum], other: MomentOfInertia
    ) -> QuantityArray[AngularVelocity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[AngularMomentum], other: Proportion
    ) -> QuantityArray[AngularMomentum]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[AngularMomentum], other: Time
    ) -> QuantityArray[Torque]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[AngularMomentum], other: Torque
    ) -> QuantityArray[Time]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[AngularVelocity], other: AngularAcceleration
    ) -> QuantityArray[Time]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[AngularVelocity], other: AngularDisplacement
    ) -> QuantityArray[Frequency]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[AngularVelocity], other: AngularJerk
    ) -> QuantityArray[TimeSquared]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[AngularVelocity], other: AngularVelocity
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[AngularVelocity], other: Frequency
    ) -> QuantityArray[AngularDisplacement]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[AngularVelocity], other: Proportion
    ) -> QuantityArray[AngularVelocity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[AngularVelocity], other: Time
    ) -> QuantityArray[AngularAcceleration]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[AngularVelocity], other: TimeSquared
    ) -> QuantityArray[AngularJerk]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[AngularVelocitySquared],
        other: AngularAcceleration,
    ) -> QuantityArray[AngularDisplacement]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[AngularVelocitySquared],
        other: AngularDisplacement,
    ) -> QuantityArray[AngularAcceleration]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[AngularVelocitySquared], other: AngularVelocity
    ) -> QuantityArray[AngularVelocity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[AngularVelocitySquared],
        other: AngularVelocitySquared,
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[AngularVelocitySquared], other: Proportion
    ) -> QuantityArray[AngularVelocitySquared]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[ApparentPower], other: ApparentPower
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[ApparentPower], other: Proportion
    ) -> QuantityArray[ApparentPower]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Area], other: Area
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Area], other: KinematicViscosity
    ) -> QuantityArray[Time]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Area], other: Length
    ) -> QuantityArray[Length]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Area], other: Proportion
    ) -> QuantityArray[Area]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Area], other: SpecificEnergy
    ) -> QuantityArray[TimeSquared]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Area], other: SpecificPower
    ) -> QuantityArray[TimeCubed]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Area], other: Time
    ) -> QuantityArray[KinematicViscosity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Area], other: TimeCubed
    ) -> QuantityArray[SpecificPower]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Area], other: VelocitySquared
    ) -> QuantityArray[TimeSquared]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[BaudRate], other: BaudRate
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[BaudRate], other: Proportion
    ) -> QuantityArray[BaudRate]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Capacitance], other: Capacitance
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Capacitance], other: Conductance
    ) -> QuantityArray[Time]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Capacitance], other: Length
    ) -> QuantityArray[Permittivity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Capacitance], other: Permittivity
    ) -> QuantityArray[Length]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Capacitance], other: Proportion
    ) -> QuantityArray[Capacitance]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Capacitance], other: Time
    ) -> QuantityArray[Conductance]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[CatalyticActivity], other: CatalyticActivity
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[CatalyticActivity], other: Proportion
    ) -> QuantityArray[CatalyticActivity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Charge], other: AmountOfSubstance
    ) -> QuantityArray[MolarCharge]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Charge], other: Area
    ) -> QuantityArray[SurfaceChargeDensity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Charge], other: Capacitance
    ) -> QuantityArray[Voltage]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Charge], other: Charge
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Charge], other: Conductance
    ) -> QuantityArray[MagneticFlux]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Charge], other: Current
    ) -> QuantityArray[Time]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Charge], other: Length
    ) -> QuantityArray[LinearChargeDensity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Charge], other: LinearChargeDensity
    ) -> QuantityArray[Length]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Charge], other: MagneticFlux
    ) -> QuantityArray[Conductance]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Charge], other: Mass
    ) -> QuantityArray[SpecificCharge]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Charge], other: MolarCharge
    ) -> QuantityArray[AmountOfSubstance]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Charge], other: Proportion
    ) -> QuantityArray[Charge]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Charge], other: SpecificCharge
    ) -> QuantityArray[Mass]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Charge], other: SurfaceChargeDensity
    ) -> QuantityArray[Area]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Charge], other: Time
    ) -> QuantityArray[Current]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Charge], other: Voltage
    ) -> QuantityArray[Capacitance]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Charge], other: Volume
    ) -> QuantityArray[VolumeChargeDensity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Charge], other: VolumeChargeDensity
    ) -> QuantityArray[Volume]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Conductance], other: Capacitance
    ) -> QuantityArray[Frequency]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Conductance], other: Conductance
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Conductance], other: ElectricalConductivity
    ) -> QuantityArray[Length]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Conductance], other: Frequency
    ) -> QuantityArray[Capacitance]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Conductance], other: Length
    ) -> QuantityArray[ElectricalConductivity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Conductance], other: Permittivity
    ) -> QuantityArray[Velocity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Conductance], other: Proportion
    ) -> QuantityArray[Conductance]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Conductance], other: Velocity
    ) -> QuantityArray[Permittivity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Current], other: Area
    ) -> QuantityArray[CurrentDensity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Current], other: Charge
    ) -> QuantityArray[Frequency]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Current], other: Conductance
    ) -> QuantityArray[Voltage]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Current], other: Current
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Current], other: CurrentDensity
    ) -> QuantityArray[Area]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Current], other: Frequency
    ) -> QuantityArray[Charge]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Current], other: KinematicViscosity
    ) -> QuantityArray[SurfaceChargeDensity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Current], other: Length
    ) -> QuantityArray[MagneticFieldStrength]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Current], other: LinearChargeDensity
    ) -> QuantityArray[Velocity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Current], other: MagneticFieldStrength
    ) -> QuantityArray[Length]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Current], other: Mass
    ) -> QuantityArray[SpecificCurrent]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Current], other: MassFlowRate
    ) -> QuantityArray[SpecificCharge]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Current], other: MolarCharge
    ) -> QuantityArray[MolarFlowRate]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Current], other: MolarFlowRate
    ) -> QuantityArray[MolarCharge]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Current], other: Proportion
    ) -> QuantityArray[Current]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Current], other: SpecificCharge
    ) -> QuantityArray[MassFlowRate]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Current], other: SpecificCurrent
    ) -> QuantityArray[Mass]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Current], other: SurfaceChargeDensity
    ) -> QuantityArray[KinematicViscosity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Current], other: Velocity
    ) -> QuantityArray[LinearChargeDensity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Current], other: Voltage
    ) -> QuantityArray[Conductance]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Current], other: VolumeChargeDensity
    ) -> QuantityArray[VolumetricFlowRate]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Current], other: VolumetricFlowRate
    ) -> QuantityArray[VolumeChargeDensity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[CurrentDensity], other: Charge
    ) -> QuantityArray[SurfaceActivity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[CurrentDensity], other: CurrentDensity
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[CurrentDensity], other: ElectricFieldStrength
    ) -> QuantityArray[ElectricalConductivity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[CurrentDensity], other: ElectricalConductivity
    ) -> QuantityArray[ElectricFieldStrength]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[CurrentDensity], other: Frequency
    ) -> QuantityArray[SurfaceChargeDensity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[CurrentDensity], other: Proportion
    ) -> QuantityArray[CurrentDensity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[CurrentDensity], other: SurfaceActivity
    ) -> QuantityArray[Charge]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[CurrentDensity], other: SurfaceChargeDensity
    ) -> QuantityArray[Frequency]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[CurrentDensity], other: Velocity
    ) -> QuantityArray[VolumeChargeDensity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[CurrentDensity], other: VolumeChargeDensity
    ) -> QuantityArray[Velocity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[CurrentSquared], other: Conductance
    ) -> QuantityArray[Power]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[CurrentSquared], other: Current
    ) -> QuantityArray[Current]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[CurrentSquared], other: CurrentSquared
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[CurrentSquared], other: Power
    ) -> QuantityArray[Conductance]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[CurrentSquared], other: Proportion
    ) -> QuantityArray[CurrentSquared]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Data], other: Data
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Data], other: DataRate
    ) -> QuantityArray[Time]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Data], other: Proportion
    ) -> QuantityArray[Data]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Data], other: Time
    ) -> QuantityArray[DataRate]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[DataRate], other: Data
    ) -> QuantityArray[Frequency]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[DataRate], other: DataRate
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[DataRate], other: Frequency
    ) -> QuantityArray[Data]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[DataRate], other: Proportion
    ) -> QuantityArray[DataRate]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Density], other: Density
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Density], other: MolarConcentration
    ) -> QuantityArray[MolarMass]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Density], other: MolarMass
    ) -> QuantityArray[MolarConcentration]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Density], other: Proportion
    ) -> QuantityArray[Density]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[DynamicViscosity], other: Density
    ) -> QuantityArray[KinematicViscosity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[DynamicViscosity], other: DynamicViscosity
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[DynamicViscosity], other: EnergyDensity
    ) -> QuantityArray[Time]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[DynamicViscosity], other: FirstMomentOfMass
    ) -> QuantityArray[SurfaceActivity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[DynamicViscosity], other: KinematicViscosity
    ) -> QuantityArray[Density]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[DynamicViscosity], other: LinearChargeDensity
    ) -> QuantityArray[MagneticFluxDensity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[DynamicViscosity], other: MagneticFlux
    ) -> QuantityArray[VolumeChargeDensity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[DynamicViscosity], other: MagneticFluxDensity
    ) -> QuantityArray[LinearChargeDensity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[DynamicViscosity], other: Pressure
    ) -> QuantityArray[Time]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[DynamicViscosity], other: Proportion
    ) -> QuantityArray[DynamicViscosity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[DynamicViscosity], other: SurfaceActivity
    ) -> QuantityArray[FirstMomentOfMass]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[DynamicViscosity], other: VolumeChargeDensity
    ) -> QuantityArray[MagneticFlux]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[ElectricFieldStrength], other: Current
    ) -> QuantityArray[ResistancePerLength]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[ElectricFieldStrength], other: CurrentDensity
    ) -> QuantityArray[ElectricalResistivity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[ElectricFieldStrength],
        other: ElectricFieldStrength,
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[ElectricFieldStrength],
        other: ElectricalResistivity,
    ) -> QuantityArray[CurrentDensity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[ElectricFieldStrength],
        other: MagneticFieldStrength,
    ) -> QuantityArray[Resistance]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[ElectricFieldStrength], other: MagneticFluxDensity
    ) -> QuantityArray[Velocity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[ElectricFieldStrength], other: Proportion
    ) -> QuantityArray[ElectricFieldStrength]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[ElectricFieldStrength], other: Resistance
    ) -> QuantityArray[MagneticFieldStrength]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[ElectricFieldStrength], other: ResistancePerLength
    ) -> QuantityArray[Current]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[ElectricFieldStrength], other: Velocity
    ) -> QuantityArray[MagneticFluxDensity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[ElectricFieldStrengthSquared],
        other: ElectricFieldStrength,
    ) -> QuantityArray[ElectricFieldStrength]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[ElectricFieldStrengthSquared],
        other: ElectricFieldStrengthSquared,
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[ElectricFieldStrengthSquared], other: HeatFlux
    ) -> QuantityArray[Resistance]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[ElectricFieldStrengthSquared], other: Proportion
    ) -> QuantityArray[ElectricFieldStrengthSquared]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[ElectricFieldStrengthSquared], other: Resistance
    ) -> QuantityArray[HeatFlux]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[ElectricFluxDensity], other: ElectricFieldStrength
    ) -> QuantityArray[Permittivity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[ElectricFluxDensity], other: ElectricFluxDensity
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[ElectricFluxDensity], other: Permittivity
    ) -> QuantityArray[ElectricFieldStrength]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[ElectricFluxDensity], other: Proportion
    ) -> QuantityArray[ElectricFluxDensity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[ElectricalConductivity],
        other: ElectricalConductivity,
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[ElectricalConductivity], other: Frequency
    ) -> QuantityArray[Permittivity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[ElectricalConductivity], other: Permittivity
    ) -> QuantityArray[Frequency]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[ElectricalConductivity], other: Proportion
    ) -> QuantityArray[ElectricalConductivity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[ElectricalResistivity], other: Area
    ) -> QuantityArray[ResistancePerLength]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[ElectricalResistivity],
        other: ElectricalResistivity,
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[ElectricalResistivity], other: Inductance
    ) -> QuantityArray[Velocity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[ElectricalResistivity], other: KinematicViscosity
    ) -> QuantityArray[Permeability]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[ElectricalResistivity], other: Length
    ) -> QuantityArray[Resistance]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[ElectricalResistivity], other: Permeability
    ) -> QuantityArray[KinematicViscosity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[ElectricalResistivity], other: Proportion
    ) -> QuantityArray[ElectricalResistivity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[ElectricalResistivity], other: Resistance
    ) -> QuantityArray[Length]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[ElectricalResistivity], other: ResistancePerLength
    ) -> QuantityArray[Area]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[ElectricalResistivity], other: Velocity
    ) -> QuantityArray[Inductance]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Energy], other: Acceleration
    ) -> QuantityArray[FirstMomentOfMass]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Energy], other: AmountOfSubstance
    ) -> QuantityArray[MolarEnergy]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Energy], other: AngularDisplacement
    ) -> QuantityArray[Torque]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Energy], other: AngularMomentum
    ) -> QuantityArray[AngularVelocity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Energy], other: AngularVelocity
    ) -> QuantityArray[AngularMomentum]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Energy], other: AngularVelocitySquared
    ) -> QuantityArray[MomentOfInertia]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Energy], other: Area
    ) -> QuantityArray[Fluence]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Energy], other: Capacitance
    ) -> QuantityArray[VoltageSquared]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Energy], other: Charge
    ) -> QuantityArray[Voltage]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Energy], other: Current
    ) -> QuantityArray[MagneticFlux]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Energy], other: CurrentSquared
    ) -> QuantityArray[Inductance]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Energy], other: DynamicViscosity
    ) -> QuantityArray[VolumetricFlowRate]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Energy], other: Energy
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Energy], other: EnergyDensity
    ) -> QuantityArray[Volume]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Energy], other: FirstMomentOfMass
    ) -> QuantityArray[Acceleration]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Energy], other: Fluence
    ) -> QuantityArray[Area]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Energy], other: Force
    ) -> QuantityArray[Length]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Energy], other: HeatCapacity
    ) -> QuantityArray[TemperatureDelta]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Energy], other: Impulse
    ) -> QuantityArray[Velocity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Energy], other: Inductance
    ) -> QuantityArray[CurrentSquared]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Energy], other: KinematicViscosity
    ) -> QuantityArray[MassFlowRate]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Energy], other: Length
    ) -> QuantityArray[Force]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Energy], other: MagneticFlux
    ) -> QuantityArray[Current]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Energy], other: Mass
    ) -> QuantityArray[SpecificEnergy]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Energy], other: MassFlowRate
    ) -> QuantityArray[KinematicViscosity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Energy], other: MolarEnergy
    ) -> QuantityArray[AmountOfSubstance]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Energy], other: MomentOfInertia
    ) -> QuantityArray[AngularVelocitySquared]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Energy], other: Momentum
    ) -> QuantityArray[Velocity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Energy], other: Power
    ) -> QuantityArray[Time]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Energy], other: Pressure
    ) -> QuantityArray[Volume]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Energy], other: Proportion
    ) -> QuantityArray[Energy]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Energy], other: SpecificEnergy
    ) -> QuantityArray[Mass]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Energy], other: SurfaceTension
    ) -> QuantityArray[Area]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Energy], other: TemperatureDelta
    ) -> QuantityArray[HeatCapacity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Energy], other: Time
    ) -> QuantityArray[Power]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Energy], other: Torque
    ) -> QuantityArray[AngularDisplacement]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Energy], other: VelocitySquared
    ) -> QuantityArray[Mass]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Energy], other: Voltage
    ) -> QuantityArray[Charge]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Energy], other: VoltageSquared
    ) -> QuantityArray[Capacitance]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Energy], other: Volume
    ) -> QuantityArray[EnergyDensity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Energy], other: VolumetricFlowRate
    ) -> QuantityArray[DynamicViscosity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[EnergyDensity], other: Density
    ) -> QuantityArray[SpecificEnergy]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[EnergyDensity], other: DynamicViscosity
    ) -> QuantityArray[Frequency]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[EnergyDensity], other: ElectricFieldStrength
    ) -> QuantityArray[SurfaceChargeDensity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[EnergyDensity],
        other: ElectricFieldStrengthSquared,
    ) -> QuantityArray[Permittivity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[EnergyDensity], other: EnergyDensity
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[EnergyDensity], other: Frequency
    ) -> QuantityArray[DynamicViscosity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[EnergyDensity], other: Impulse
    ) -> QuantityArray[SurfaceActivity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[EnergyDensity], other: MagneticFieldStrength
    ) -> QuantityArray[MagneticFluxDensity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[EnergyDensity], other: MagneticFluxDensity
    ) -> QuantityArray[MagneticFieldStrength]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[EnergyDensity], other: MolarConcentration
    ) -> QuantityArray[MolarEnergy]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[EnergyDensity], other: MolarEnergy
    ) -> QuantityArray[MolarConcentration]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[EnergyDensity], other: Momentum
    ) -> QuantityArray[SurfaceActivity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[EnergyDensity], other: Permittivity
    ) -> QuantityArray[ElectricFieldStrengthSquared]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[EnergyDensity], other: Pressure
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[EnergyDensity], other: Proportion
    ) -> QuantityArray[EnergyDensity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[EnergyDensity], other: SpecificEnergy
    ) -> QuantityArray[Density]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[EnergyDensity], other: SurfaceChargeDensity
    ) -> QuantityArray[ElectricFieldStrength]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[EnergyDensity], other: VelocitySquared
    ) -> QuantityArray[Density]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[EnergyDensity], other: Voltage
    ) -> QuantityArray[VolumeChargeDensity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[EnergyDensity], other: VolumeChargeDensity
    ) -> QuantityArray[Voltage]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[EntitiesPerAmount], other: EntitiesPerAmount
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[EntitiesPerAmount], other: Proportion
    ) -> QuantityArray[EntitiesPerAmount]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Entropy], other: AmountOfSubstance
    ) -> QuantityArray[MolarEntropy]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Entropy], other: Entropy
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Entropy], other: Mass
    ) -> QuantityArray[SpecificEntropy]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Entropy], other: MolarEntropy
    ) -> QuantityArray[AmountOfSubstance]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Entropy], other: Proportion
    ) -> QuantityArray[Entropy]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Entropy], other: SpecificEntropy
    ) -> QuantityArray[Mass]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[EquivalentDose], other: EquivalentDose
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[EquivalentDose], other: EquivalentDoseRate
    ) -> QuantityArray[Time]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[EquivalentDose], other: Proportion
    ) -> QuantityArray[EquivalentDose]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[EquivalentDose], other: Time
    ) -> QuantityArray[EquivalentDoseRate]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[EquivalentDoseRate], other: EquivalentDoseRate
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[EquivalentDoseRate], other: Proportion
    ) -> QuantityArray[EquivalentDoseRate]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Exposure], other: Exposure
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Exposure], other: ExposureRate
    ) -> QuantityArray[Time]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Exposure], other: Proportion
    ) -> QuantityArray[Exposure]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Exposure], other: Time
    ) -> QuantityArray[ExposureRate]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[ExposureRate], other: ExposureRate
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[ExposureRate], other: Proportion
    ) -> QuantityArray[ExposureRate]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[FirstMomentOfMass], other: FirstMomentOfMass
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[FirstMomentOfMass], other: Force
    ) -> QuantityArray[TimeSquared]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[FirstMomentOfMass], other: Impulse
    ) -> QuantityArray[Time]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[FirstMomentOfMass], other: Length
    ) -> QuantityArray[Mass]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[FirstMomentOfMass], other: Mass
    ) -> QuantityArray[Length]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[FirstMomentOfMass], other: Momentum
    ) -> QuantityArray[Time]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[FirstMomentOfMass], other: Proportion
    ) -> QuantityArray[FirstMomentOfMass]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[FirstMomentOfMass], other: TimeSquared
    ) -> QuantityArray[Force]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Fluence], other: Fluence
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Fluence], other: HeatFlux
    ) -> QuantityArray[Time]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Fluence], other: Proportion
    ) -> QuantityArray[Fluence]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Fluence], other: Time
    ) -> QuantityArray[HeatFlux]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Force], other: Acceleration
    ) -> QuantityArray[Mass]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Force], other: AngularVelocity
    ) -> QuantityArray[Momentum]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Force], other: Area
    ) -> QuantityArray[Pressure]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Force], other: Charge
    ) -> QuantityArray[ElectricFieldStrength]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Force], other: CurrentSquared
    ) -> QuantityArray[Permeability]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Force], other: DynamicViscosity
    ) -> QuantityArray[KinematicViscosity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Force], other: ElectricFieldStrength
    ) -> QuantityArray[Charge]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Force], other: EnergyDensity
    ) -> QuantityArray[Area]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Force], other: Force
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Force], other: Frequency
    ) -> QuantityArray[Impulse]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Force], other: HeatCapacity
    ) -> QuantityArray[TemperatureGradient]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Force], other: Impulse
    ) -> QuantityArray[Frequency]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Force], other: KinematicViscosity
    ) -> QuantityArray[DynamicViscosity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Force], other: Length
    ) -> QuantityArray[SurfaceTension]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Force], other: LinearChargeDensity
    ) -> QuantityArray[Voltage]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Force], other: MagneticFieldStrength
    ) -> QuantityArray[MagneticFlux]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Force], other: MagneticFlux
    ) -> QuantityArray[MagneticFieldStrength]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Force], other: Mass
    ) -> QuantityArray[Acceleration]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Force], other: MassFlowRate
    ) -> QuantityArray[Velocity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Force], other: Momentum
    ) -> QuantityArray[Frequency]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Force], other: Permeability
    ) -> QuantityArray[CurrentSquared]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Force], other: Permittivity
    ) -> QuantityArray[VoltageSquared]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Force], other: Pressure
    ) -> QuantityArray[Area]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Force], other: Proportion
    ) -> QuantityArray[Force]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Force], other: SurfaceTension
    ) -> QuantityArray[Length]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Force], other: TemperatureGradient
    ) -> QuantityArray[HeatCapacity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Force], other: Velocity
    ) -> QuantityArray[MassFlowRate]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Force], other: Voltage
    ) -> QuantityArray[LinearChargeDensity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Force], other: VoltageSquared
    ) -> QuantityArray[Permittivity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Frequency], other: ActivityConcentration
    ) -> QuantityArray[Volume]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Frequency], other: Area
    ) -> QuantityArray[SurfaceActivity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Frequency], other: EntitiesPerAmount
    ) -> QuantityArray[MolarFlowRate]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Frequency], other: Frequency
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Frequency], other: HeatingRate
    ) -> QuantityArray[ReciprocalTemperature]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Frequency], other: MagneticFluxDensity
    ) -> QuantityArray[SpecificCharge]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Frequency], other: Mass
    ) -> QuantityArray[SpecificActivity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Frequency], other: MolarFlowRate
    ) -> QuantityArray[EntitiesPerAmount]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Frequency], other: Proportion
    ) -> QuantityArray[Frequency]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Frequency], other: ReciprocalTemperature
    ) -> QuantityArray[HeatingRate]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Frequency], other: SpecificActivity
    ) -> QuantityArray[Mass]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Frequency], other: SpecificCharge
    ) -> QuantityArray[MagneticFluxDensity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Frequency], other: SurfaceActivity
    ) -> QuantityArray[Area]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Frequency], other: Volume
    ) -> QuantityArray[ActivityConcentration]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[HeatCapacity], other: AmountOfSubstance
    ) -> QuantityArray[MolarHeatCapacity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[HeatCapacity], other: Energy
    ) -> QuantityArray[ReciprocalTemperature]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[HeatCapacity], other: HeatCapacity
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[HeatCapacity], other: Mass
    ) -> QuantityArray[SpecificHeatCapacity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[HeatCapacity], other: MolarHeatCapacity
    ) -> QuantityArray[AmountOfSubstance]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[HeatCapacity], other: Proportion
    ) -> QuantityArray[HeatCapacity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[HeatCapacity], other: ReciprocalTemperature
    ) -> QuantityArray[Energy]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[HeatCapacity], other: SpecificHeatCapacity
    ) -> QuantityArray[Mass]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[HeatFlux], other: Acceleration
    ) -> QuantityArray[DynamicViscosity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[HeatFlux], other: Conductance
    ) -> QuantityArray[ElectricFieldStrengthSquared]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[HeatFlux], other: CurrentDensity
    ) -> QuantityArray[Voltage]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[HeatFlux], other: DynamicViscosity
    ) -> QuantityArray[Acceleration]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[HeatFlux], other: ElectricFieldStrength
    ) -> QuantityArray[MagneticFieldStrength]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[HeatFlux], other: ElectricFieldStrengthSquared
    ) -> QuantityArray[Conductance]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[HeatFlux], other: Energy
    ) -> QuantityArray[SurfaceActivity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[HeatFlux], other: EnergyDensity
    ) -> QuantityArray[Velocity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[HeatFlux], other: Frequency
    ) -> QuantityArray[SurfaceTension]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[HeatFlux], other: HeatFlux
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[HeatFlux], other: MagneticFieldStrength
    ) -> QuantityArray[ElectricFieldStrength]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[HeatFlux], other: Pressure
    ) -> QuantityArray[Velocity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[HeatFlux], other: Proportion
    ) -> QuantityArray[HeatFlux]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[HeatFlux], other: SurfaceActivity
    ) -> QuantityArray[Energy]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[HeatFlux], other: SurfaceTension
    ) -> QuantityArray[Frequency]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[HeatFlux], other: TemperatureGradient
    ) -> QuantityArray[ThermalConductivity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[HeatFlux], other: ThermalConductivity
    ) -> QuantityArray[TemperatureGradient]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[HeatFlux], other: Voltage
    ) -> QuantityArray[CurrentDensity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[HeatingRate], other: Frequency
    ) -> QuantityArray[TemperatureDelta]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[HeatingRate], other: HeatingRate
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[HeatingRate], other: Proportion
    ) -> QuantityArray[HeatingRate]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[HeatingRate], other: TemperatureDelta
    ) -> QuantityArray[Frequency]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[HeatingRate], other: TemperatureGradient
    ) -> QuantityArray[Velocity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[HeatingRate], other: Velocity
    ) -> QuantityArray[TemperatureGradient]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Illuminance], other: Frequency
    ) -> QuantityArray[LuminousExposure]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Illuminance], other: HeatFlux
    ) -> QuantityArray[LuminousEfficacy]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Illuminance], other: Illuminance
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Illuminance], other: Luminance
    ) -> QuantityArray[SolidAngle]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Illuminance], other: LuminousEfficacy
    ) -> QuantityArray[HeatFlux]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Illuminance], other: LuminousEnergy
    ) -> QuantityArray[SurfaceActivity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Illuminance], other: LuminousExposure
    ) -> QuantityArray[Frequency]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Illuminance], other: Proportion
    ) -> QuantityArray[Illuminance]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Illuminance], other: SolidAngle
    ) -> QuantityArray[Luminance]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Illuminance], other: SurfaceActivity
    ) -> QuantityArray[LuminousEnergy]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Impedance], other: Impedance
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Impedance], other: Proportion
    ) -> QuantityArray[Impedance]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Impulse], other: Area
    ) -> QuantityArray[DynamicViscosity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Impulse], other: DynamicViscosity
    ) -> QuantityArray[Area]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Impulse], other: FirstMomentOfMass
    ) -> QuantityArray[Frequency]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Impulse], other: Force
    ) -> QuantityArray[Time]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Impulse], other: Frequency
    ) -> QuantityArray[FirstMomentOfMass]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Impulse], other: Impulse
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Impulse], other: Length
    ) -> QuantityArray[MassFlowRate]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Impulse], other: LinearChargeDensity
    ) -> QuantityArray[MagneticFlux]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Impulse], other: MagneticFlux
    ) -> QuantityArray[LinearChargeDensity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Impulse], other: Mass
    ) -> QuantityArray[Velocity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Impulse], other: MassFlowRate
    ) -> QuantityArray[Length]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Impulse], other: Momentum
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Impulse], other: Proportion
    ) -> QuantityArray[Impulse]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Impulse], other: Time
    ) -> QuantityArray[Force]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Impulse], other: Velocity
    ) -> QuantityArray[Mass]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Inductance], other: Inductance
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Inductance], other: Length
    ) -> QuantityArray[Permeability]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Inductance], other: Permeability
    ) -> QuantityArray[Length]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Inductance], other: Proportion
    ) -> QuantityArray[Inductance]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Inductance], other: Resistance
    ) -> QuantityArray[Time]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Inductance], other: Time
    ) -> QuantityArray[Resistance]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Jerk], other: Acceleration
    ) -> QuantityArray[Frequency]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Jerk], other: AngularJerk
    ) -> QuantityArray[Length]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Jerk], other: ElectricFieldStrength
    ) -> QuantityArray[SpecificCurrent]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Jerk], other: Force
    ) -> QuantityArray[SpecificActivity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Jerk], other: Frequency
    ) -> QuantityArray[Acceleration]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Jerk], other: Jerk
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Jerk], other: Proportion
    ) -> QuantityArray[Jerk]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Jerk], other: Snap
    ) -> QuantityArray[Time]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Jerk], other: SpecificActivity
    ) -> QuantityArray[Force]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Jerk], other: SpecificCurrent
    ) -> QuantityArray[ElectricFieldStrength]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Jerk], other: Time
    ) -> QuantityArray[Snap]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[KinematicViscosity], other: Area
    ) -> QuantityArray[Frequency]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[KinematicViscosity], other: Frequency
    ) -> QuantityArray[Area]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[KinematicViscosity], other: KinematicViscosity
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[KinematicViscosity], other: Length
    ) -> QuantityArray[Velocity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[KinematicViscosity], other: MagneticFlux
    ) -> QuantityArray[SpecificCharge]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[KinematicViscosity], other: Proportion
    ) -> QuantityArray[KinematicViscosity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[KinematicViscosity], other: SpecificCharge
    ) -> QuantityArray[MagneticFlux]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[KinematicViscosity], other: SpecificEnergy
    ) -> QuantityArray[Time]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[KinematicViscosity], other: SpecificPower
    ) -> QuantityArray[TimeSquared]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[KinematicViscosity], other: TimeSquared
    ) -> QuantityArray[SpecificPower]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[KinematicViscosity], other: Velocity
    ) -> QuantityArray[Length]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[KinematicViscosity], other: VelocitySquared
    ) -> QuantityArray[Time]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Length], other: Acceleration
    ) -> QuantityArray[TimeSquared]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Length], other: AngularDisplacement
    ) -> QuantityArray[Length]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Length], other: Conductance
    ) -> QuantityArray[ElectricalResistivity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Length], other: ElectricalResistivity
    ) -> QuantityArray[Conductance]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Length], other: Jerk
    ) -> QuantityArray[TimeCubed]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Length], other: Length
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Length], other: LengthTemperature
    ) -> QuantityArray[ReciprocalTemperature]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Length], other: Proportion
    ) -> QuantityArray[Length]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Length], other: ReciprocalTemperature
    ) -> QuantityArray[LengthTemperature]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Length], other: Snap
    ) -> QuantityArray[TimeFourthPower]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Length], other: Time
    ) -> QuantityArray[Velocity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Length], other: TimeCubed
    ) -> QuantityArray[Jerk]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Length], other: TimeFourthPower
    ) -> QuantityArray[Snap]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Length], other: TimeSquared
    ) -> QuantityArray[Acceleration]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Length], other: Velocity
    ) -> QuantityArray[Time]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[LengthTemperature], other: Area
    ) -> QuantityArray[TemperatureGradient]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[LengthTemperature], other: Length
    ) -> QuantityArray[TemperatureDelta]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[LengthTemperature], other: LengthTemperature
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[LengthTemperature], other: Proportion
    ) -> QuantityArray[LengthTemperature]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[LengthTemperature], other: TemperatureDelta
    ) -> QuantityArray[Length]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[LengthTemperature], other: TemperatureGradient
    ) -> QuantityArray[Area]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[LinearChargeDensity], other: Area
    ) -> QuantityArray[VolumeChargeDensity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[LinearChargeDensity], other: Capacitance
    ) -> QuantityArray[ElectricFieldStrength]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[LinearChargeDensity], other: ElectricFieldStrength
    ) -> QuantityArray[Capacitance]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[LinearChargeDensity],
        other: ElectricalConductivity,
    ) -> QuantityArray[MagneticFlux]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[LinearChargeDensity], other: Length
    ) -> QuantityArray[SurfaceChargeDensity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[LinearChargeDensity], other: LinearChargeDensity
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[LinearChargeDensity], other: MagneticFieldStrength
    ) -> QuantityArray[Time]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[LinearChargeDensity], other: MagneticFlux
    ) -> QuantityArray[ElectricalConductivity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[LinearChargeDensity], other: Permittivity
    ) -> QuantityArray[Voltage]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[LinearChargeDensity], other: Proportion
    ) -> QuantityArray[LinearChargeDensity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[LinearChargeDensity], other: SurfaceChargeDensity
    ) -> QuantityArray[Length]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[LinearChargeDensity], other: Time
    ) -> QuantityArray[MagneticFieldStrength]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[LinearChargeDensity], other: Voltage
    ) -> QuantityArray[Permittivity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[LinearChargeDensity], other: VolumeChargeDensity
    ) -> QuantityArray[Area]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Luminance], other: Luminance
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Luminance], other: Proportion
    ) -> QuantityArray[Luminance]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[LuminousEfficacy], other: LuminousEfficacy
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[LuminousEfficacy], other: Proportion
    ) -> QuantityArray[LuminousEfficacy]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[LuminousEnergy], other: Area
    ) -> QuantityArray[LuminousExposure]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[LuminousEnergy], other: Energy
    ) -> QuantityArray[LuminousEfficacy]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[LuminousEnergy], other: LuminousEfficacy
    ) -> QuantityArray[Energy]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[LuminousEnergy], other: LuminousEnergy
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[LuminousEnergy], other: LuminousExposure
    ) -> QuantityArray[Area]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[LuminousEnergy], other: LuminousFlux
    ) -> QuantityArray[Time]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[LuminousEnergy], other: Proportion
    ) -> QuantityArray[LuminousEnergy]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[LuminousEnergy], other: Time
    ) -> QuantityArray[LuminousFlux]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[LuminousExposure], other: Illuminance
    ) -> QuantityArray[Time]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[LuminousExposure], other: LuminousEfficacy
    ) -> QuantityArray[SurfaceTension]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[LuminousExposure], other: LuminousExposure
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[LuminousExposure], other: Proportion
    ) -> QuantityArray[LuminousExposure]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[LuminousExposure], other: SurfaceTension
    ) -> QuantityArray[LuminousEfficacy]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[LuminousExposure], other: Time
    ) -> QuantityArray[Illuminance]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[LuminousFlux], other: Area
    ) -> QuantityArray[Illuminance]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[LuminousFlux], other: Frequency
    ) -> QuantityArray[LuminousEnergy]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[LuminousFlux], other: Illuminance
    ) -> QuantityArray[Area]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[LuminousFlux], other: KinematicViscosity
    ) -> QuantityArray[LuminousExposure]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[LuminousFlux], other: LuminousEfficacy
    ) -> QuantityArray[Power]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[LuminousFlux], other: LuminousEnergy
    ) -> QuantityArray[Frequency]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[LuminousFlux], other: LuminousExposure
    ) -> QuantityArray[KinematicViscosity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[LuminousFlux], other: LuminousFlux
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[LuminousFlux], other: LuminousIntensity
    ) -> QuantityArray[SolidAngle]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[LuminousFlux], other: Power
    ) -> QuantityArray[LuminousEfficacy]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[LuminousFlux], other: Proportion
    ) -> QuantityArray[LuminousFlux]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[LuminousFlux], other: SolidAngle
    ) -> QuantityArray[LuminousIntensity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[LuminousIntensity], other: Area
    ) -> QuantityArray[Luminance]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[LuminousIntensity], other: Luminance
    ) -> QuantityArray[Area]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[LuminousIntensity], other: LuminousIntensity
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[LuminousIntensity], other: Proportion
    ) -> QuantityArray[LuminousIntensity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MagneticFieldStrength], other: Conductance
    ) -> QuantityArray[ElectricFieldStrength]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MagneticFieldStrength], other: CurrentDensity
    ) -> QuantityArray[Length]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MagneticFieldStrength], other: DynamicViscosity
    ) -> QuantityArray[SpecificCharge]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MagneticFieldStrength],
        other: ElectricFieldStrength,
    ) -> QuantityArray[Conductance]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MagneticFieldStrength],
        other: ElectricalConductivity,
    ) -> QuantityArray[Voltage]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MagneticFieldStrength], other: Frequency
    ) -> QuantityArray[LinearChargeDensity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MagneticFieldStrength], other: KinematicViscosity
    ) -> QuantityArray[VolumeChargeDensity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MagneticFieldStrength], other: Length
    ) -> QuantityArray[CurrentDensity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MagneticFieldStrength], other: LinearChargeDensity
    ) -> QuantityArray[Frequency]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MagneticFieldStrength],
        other: MagneticFieldStrength,
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MagneticFieldStrength], other: Proportion
    ) -> QuantityArray[MagneticFieldStrength]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MagneticFieldStrength], other: SpecificCharge
    ) -> QuantityArray[DynamicViscosity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MagneticFieldStrength],
        other: SurfaceChargeDensity,
    ) -> QuantityArray[Velocity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MagneticFieldStrength], other: Velocity
    ) -> QuantityArray[SurfaceChargeDensity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MagneticFieldStrength], other: Voltage
    ) -> QuantityArray[ElectricalConductivity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MagneticFieldStrength], other: VolumeChargeDensity
    ) -> QuantityArray[KinematicViscosity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MagneticFlux], other: Area
    ) -> QuantityArray[MagneticFluxDensity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MagneticFlux], other: Charge
    ) -> QuantityArray[Resistance]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MagneticFlux], other: Current
    ) -> QuantityArray[Inductance]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MagneticFlux], other: ElectricalResistivity
    ) -> QuantityArray[LinearChargeDensity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MagneticFlux], other: Inductance
    ) -> QuantityArray[Current]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MagneticFlux], other: LinearChargeDensity
    ) -> QuantityArray[ElectricalResistivity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MagneticFlux], other: MagneticFlux
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MagneticFlux], other: MagneticFluxDensity
    ) -> QuantityArray[Area]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MagneticFlux], other: Proportion
    ) -> QuantityArray[MagneticFlux]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MagneticFlux], other: Resistance
    ) -> QuantityArray[Charge]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MagneticFlux], other: Time
    ) -> QuantityArray[Voltage]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MagneticFlux], other: Voltage
    ) -> QuantityArray[Time]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MagneticFluxDensity], other: CurrentDensity
    ) -> QuantityArray[Inductance]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MagneticFluxDensity], other: ElectricalResistivity
    ) -> QuantityArray[VolumeChargeDensity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MagneticFluxDensity], other: Inductance
    ) -> QuantityArray[CurrentDensity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MagneticFluxDensity], other: LinearChargeDensity
    ) -> QuantityArray[ResistancePerLength]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MagneticFluxDensity], other: MagneticFieldStrength
    ) -> QuantityArray[Permeability]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MagneticFluxDensity], other: MagneticFluxDensity
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MagneticFluxDensity], other: Permeability
    ) -> QuantityArray[MagneticFieldStrength]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MagneticFluxDensity], other: Proportion
    ) -> QuantityArray[MagneticFluxDensity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MagneticFluxDensity], other: Resistance
    ) -> QuantityArray[SurfaceChargeDensity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MagneticFluxDensity], other: ResistancePerLength
    ) -> QuantityArray[LinearChargeDensity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MagneticFluxDensity], other: SurfaceChargeDensity
    ) -> QuantityArray[Resistance]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MagneticFluxDensity], other: VolumeChargeDensity
    ) -> QuantityArray[ElectricalResistivity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Magnetization], other: Magnetization
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Magnetization], other: Proportion
    ) -> QuantityArray[Magnetization]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Mass], other: AmountOfSubstance
    ) -> QuantityArray[MolarMass]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Mass], other: Density
    ) -> QuantityArray[Volume]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Mass], other: HeatFlux
    ) -> QuantityArray[TimeCubed]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Mass], other: Mass
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Mass], other: MassFlowRate
    ) -> QuantityArray[Time]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Mass], other: MolarMass
    ) -> QuantityArray[AmountOfSubstance]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Mass], other: Proportion
    ) -> QuantityArray[Mass]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Mass], other: SurfaceTension
    ) -> QuantityArray[TimeSquared]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Mass], other: Time
    ) -> QuantityArray[MassFlowRate]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Mass], other: TimeCubed
    ) -> QuantityArray[HeatFlux]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Mass], other: TimeSquared
    ) -> QuantityArray[SurfaceTension]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Mass], other: Volume
    ) -> QuantityArray[Density]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MassFlowRate], other: Charge
    ) -> QuantityArray[MagneticFluxDensity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MassFlowRate], other: Density
    ) -> QuantityArray[VolumetricFlowRate]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MassFlowRate], other: DynamicViscosity
    ) -> QuantityArray[Length]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MassFlowRate], other: Frequency
    ) -> QuantityArray[Mass]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MassFlowRate], other: HeatFlux
    ) -> QuantityArray[TimeSquared]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MassFlowRate], other: Length
    ) -> QuantityArray[DynamicViscosity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MassFlowRate], other: MagneticFlux
    ) -> QuantityArray[SurfaceChargeDensity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MassFlowRate], other: MagneticFluxDensity
    ) -> QuantityArray[Charge]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MassFlowRate], other: Mass
    ) -> QuantityArray[Frequency]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MassFlowRate], other: MassFlowRate
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MassFlowRate], other: MolarFlowRate
    ) -> QuantityArray[MolarMass]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MassFlowRate], other: MolarMass
    ) -> QuantityArray[MolarFlowRate]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MassFlowRate], other: Proportion
    ) -> QuantityArray[MassFlowRate]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MassFlowRate], other: SurfaceChargeDensity
    ) -> QuantityArray[MagneticFlux]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MassFlowRate], other: SurfaceTension
    ) -> QuantityArray[Time]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MassFlowRate], other: Time
    ) -> QuantityArray[SurfaceTension]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MassFlowRate], other: TimeSquared
    ) -> QuantityArray[HeatFlux]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MassFlowRate], other: VolumetricFlowRate
    ) -> QuantityArray[Density]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Molality], other: Molality
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Molality], other: Proportion
    ) -> QuantityArray[Molality]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MolarCharge], other: Charge
    ) -> QuantityArray[EntitiesPerAmount]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MolarCharge], other: EntitiesPerAmount
    ) -> QuantityArray[Charge]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MolarCharge], other: MolarCharge
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MolarCharge], other: MolarMass
    ) -> QuantityArray[SpecificCharge]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MolarCharge], other: MolarVolume
    ) -> QuantityArray[VolumeChargeDensity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MolarCharge], other: Proportion
    ) -> QuantityArray[MolarCharge]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MolarCharge], other: SpecificCharge
    ) -> QuantityArray[MolarMass]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MolarCharge], other: VolumeChargeDensity
    ) -> QuantityArray[MolarVolume]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MolarConcentration], other: Density
    ) -> QuantityArray[Molality]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MolarConcentration], other: Molality
    ) -> QuantityArray[Density]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MolarConcentration], other: MolarConcentration
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MolarConcentration], other: Proportion
    ) -> QuantityArray[MolarConcentration]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MolarEnergy], other: Energy
    ) -> QuantityArray[EntitiesPerAmount]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MolarEnergy], other: EnergyDensity
    ) -> QuantityArray[MolarVolume]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MolarEnergy], other: EntitiesPerAmount
    ) -> QuantityArray[Energy]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MolarEnergy], other: MolarCharge
    ) -> QuantityArray[Voltage]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MolarEnergy], other: MolarEnergy
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MolarEnergy], other: MolarHeatCapacity
    ) -> QuantityArray[TemperatureDelta]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MolarEnergy], other: Pressure
    ) -> QuantityArray[MolarVolume]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MolarEnergy], other: Proportion
    ) -> QuantityArray[MolarEnergy]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MolarEnergy], other: SpecificEnergy
    ) -> QuantityArray[MolarMass]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MolarEnergy], other: TemperatureDelta
    ) -> QuantityArray[MolarHeatCapacity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MolarEnergy], other: VelocitySquared
    ) -> QuantityArray[MolarMass]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MolarEnergy], other: Voltage
    ) -> QuantityArray[MolarCharge]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MolarEntropy], other: EntitiesPerAmount
    ) -> QuantityArray[Entropy]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MolarEntropy], other: Entropy
    ) -> QuantityArray[EntitiesPerAmount]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MolarEntropy], other: MolarEntropy
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MolarEntropy], other: Proportion
    ) -> QuantityArray[MolarEntropy]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MolarFlowRate], other: AmountOfSubstance
    ) -> QuantityArray[Frequency]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MolarFlowRate], other: Frequency
    ) -> QuantityArray[AmountOfSubstance]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MolarFlowRate], other: MassFlowRate
    ) -> QuantityArray[Molality]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MolarFlowRate], other: Molality
    ) -> QuantityArray[MassFlowRate]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MolarFlowRate], other: MolarConcentration
    ) -> QuantityArray[VolumetricFlowRate]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MolarFlowRate], other: MolarFlowRate
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MolarFlowRate], other: Proportion
    ) -> QuantityArray[MolarFlowRate]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MolarFlowRate], other: VolumetricFlowRate
    ) -> QuantityArray[MolarConcentration]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MolarHeatCapacity], other: EntitiesPerAmount
    ) -> QuantityArray[HeatCapacity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MolarHeatCapacity], other: HeatCapacity
    ) -> QuantityArray[EntitiesPerAmount]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MolarHeatCapacity], other: MolarEnergy
    ) -> QuantityArray[ReciprocalTemperature]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MolarHeatCapacity], other: MolarHeatCapacity
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MolarHeatCapacity], other: MolarMass
    ) -> QuantityArray[SpecificHeatCapacity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MolarHeatCapacity], other: Proportion
    ) -> QuantityArray[MolarHeatCapacity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MolarHeatCapacity], other: ReciprocalTemperature
    ) -> QuantityArray[MolarEnergy]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MolarHeatCapacity], other: SpecificHeatCapacity
    ) -> QuantityArray[MolarMass]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MolarMass], other: Density
    ) -> QuantityArray[MolarVolume]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MolarMass], other: EntitiesPerAmount
    ) -> QuantityArray[Mass]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MolarMass], other: Mass
    ) -> QuantityArray[EntitiesPerAmount]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MolarMass], other: MolarMass
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MolarMass], other: MolarVolume
    ) -> QuantityArray[Density]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MolarMass], other: Proportion
    ) -> QuantityArray[MolarMass]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MolarVolume], other: EntitiesPerAmount
    ) -> QuantityArray[Volume]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MolarVolume], other: MolarVolume
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MolarVolume], other: Proportion
    ) -> QuantityArray[MolarVolume]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MolarVolume], other: Volume
    ) -> QuantityArray[EntitiesPerAmount]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MomentOfInertia], other: Area
    ) -> QuantityArray[Mass]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MomentOfInertia], other: FirstMomentOfMass
    ) -> QuantityArray[Length]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MomentOfInertia], other: Length
    ) -> QuantityArray[FirstMomentOfMass]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MomentOfInertia], other: Mass
    ) -> QuantityArray[Area]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MomentOfInertia], other: MomentOfInertia
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MomentOfInertia], other: Proportion
    ) -> QuantityArray[MomentOfInertia]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Momentum], other: AngularVelocity
    ) -> QuantityArray[FirstMomentOfMass]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Momentum], other: Area
    ) -> QuantityArray[DynamicViscosity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Momentum], other: DynamicViscosity
    ) -> QuantityArray[Area]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Momentum], other: FirstMomentOfMass
    ) -> QuantityArray[Frequency]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Momentum], other: Force
    ) -> QuantityArray[Time]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Momentum], other: Frequency
    ) -> QuantityArray[FirstMomentOfMass]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Momentum], other: Impulse
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Momentum], other: Length
    ) -> QuantityArray[MassFlowRate]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Momentum], other: LinearChargeDensity
    ) -> QuantityArray[MagneticFlux]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Momentum], other: MagneticFlux
    ) -> QuantityArray[LinearChargeDensity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Momentum], other: Mass
    ) -> QuantityArray[Velocity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Momentum], other: MassFlowRate
    ) -> QuantityArray[Length]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Momentum], other: Momentum
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Momentum], other: Proportion
    ) -> QuantityArray[Momentum]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Momentum], other: Time
    ) -> QuantityArray[Force]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Momentum], other: Velocity
    ) -> QuantityArray[Mass]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Permeability], other: Permeability
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Permeability], other: Proportion
    ) -> QuantityArray[Permeability]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Permeability], other: ResistancePerLength
    ) -> QuantityArray[Time]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Permeability], other: Time
    ) -> QuantityArray[ResistancePerLength]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Permittivity], other: ElectricalConductivity
    ) -> QuantityArray[Time]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Permittivity], other: Permittivity
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Permittivity], other: Proportion
    ) -> QuantityArray[Permittivity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Permittivity], other: Time
    ) -> QuantityArray[ElectricalConductivity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Power], other: AngularAcceleration
    ) -> QuantityArray[AngularMomentum]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Power], other: AngularMomentum
    ) -> QuantityArray[AngularAcceleration]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Power], other: AngularVelocity
    ) -> QuantityArray[Torque]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Power], other: Area
    ) -> QuantityArray[HeatFlux]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Power], other: Conductance
    ) -> QuantityArray[VoltageSquared]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Power], other: Current
    ) -> QuantityArray[Voltage]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Power], other: CurrentSquared
    ) -> QuantityArray[Resistance]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Power], other: Energy
    ) -> QuantityArray[Frequency]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Power], other: EnergyDensity
    ) -> QuantityArray[VolumetricFlowRate]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Power], other: FirstMomentOfMass
    ) -> QuantityArray[Jerk]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Power], other: Force
    ) -> QuantityArray[Velocity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Power], other: Frequency
    ) -> QuantityArray[Energy]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Power], other: HeatCapacity
    ) -> QuantityArray[HeatingRate]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Power], other: HeatFlux
    ) -> QuantityArray[Area]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Power], other: HeatingRate
    ) -> QuantityArray[HeatCapacity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Power], other: Impulse
    ) -> QuantityArray[Acceleration]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Power], other: Jerk
    ) -> QuantityArray[FirstMomentOfMass]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Power], other: KinematicViscosity
    ) -> QuantityArray[SurfaceTension]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Power], other: LengthTemperature
    ) -> QuantityArray[ThermalConductivity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Power], other: Mass
    ) -> QuantityArray[SpecificPower]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Power], other: MolarEnergy
    ) -> QuantityArray[MolarFlowRate]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Power], other: MolarFlowRate
    ) -> QuantityArray[MolarEnergy]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Power], other: Momentum
    ) -> QuantityArray[Acceleration]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Power], other: Power
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Power], other: Pressure
    ) -> QuantityArray[VolumetricFlowRate]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Power], other: Proportion
    ) -> QuantityArray[Power]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Power], other: Resistance
    ) -> QuantityArray[CurrentSquared]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Power], other: SpecificEnergy
    ) -> QuantityArray[MassFlowRate]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Power], other: SpecificPower
    ) -> QuantityArray[Mass]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Power], other: SurfaceTension
    ) -> QuantityArray[KinematicViscosity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Power], other: ThermalConductivity
    ) -> QuantityArray[LengthTemperature]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Power], other: Torque
    ) -> QuantityArray[AngularVelocity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Power], other: Velocity
    ) -> QuantityArray[Force]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Power], other: VelocitySquared
    ) -> QuantityArray[MassFlowRate]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Power], other: Voltage
    ) -> QuantityArray[Current]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Power], other: VoltageSquared
    ) -> QuantityArray[Conductance]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Pressure], other: Density
    ) -> QuantityArray[SpecificEnergy]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Pressure], other: DynamicViscosity
    ) -> QuantityArray[Frequency]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Pressure], other: ElectricFieldStrength
    ) -> QuantityArray[SurfaceChargeDensity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Pressure], other: ElectricFieldStrengthSquared
    ) -> QuantityArray[Permittivity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Pressure], other: EnergyDensity
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Pressure], other: Frequency
    ) -> QuantityArray[DynamicViscosity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Pressure], other: Impulse
    ) -> QuantityArray[SurfaceActivity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Pressure], other: MagneticFieldStrength
    ) -> QuantityArray[MagneticFluxDensity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Pressure], other: MagneticFluxDensity
    ) -> QuantityArray[MagneticFieldStrength]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Pressure], other: MolarConcentration
    ) -> QuantityArray[MolarEnergy]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Pressure], other: MolarEnergy
    ) -> QuantityArray[MolarConcentration]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Pressure], other: Momentum
    ) -> QuantityArray[SurfaceActivity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Pressure], other: Permittivity
    ) -> QuantityArray[ElectricFieldStrengthSquared]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Pressure], other: Pressure
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Pressure], other: Proportion
    ) -> QuantityArray[Pressure]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Pressure], other: SpecificEnergy
    ) -> QuantityArray[Density]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Pressure], other: SurfaceChargeDensity
    ) -> QuantityArray[ElectricFieldStrength]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Pressure], other: VelocitySquared
    ) -> QuantityArray[Density]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Pressure], other: Voltage
    ) -> QuantityArray[VolumeChargeDensity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Pressure], other: VolumeChargeDensity
    ) -> QuantityArray[Voltage]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Proportion], other: AmountOfSubstance
    ) -> QuantityArray[EntitiesPerAmount]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Proportion], other: Conductance
    ) -> QuantityArray[Resistance]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Proportion], other: ElectricalConductivity
    ) -> QuantityArray[ElectricalResistivity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Proportion], other: ElectricalResistivity
    ) -> QuantityArray[ElectricalConductivity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Proportion], other: EntitiesPerAmount
    ) -> QuantityArray[AmountOfSubstance]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Proportion], other: Frequency
    ) -> QuantityArray[Time]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Proportion], other: Molality
    ) -> QuantityArray[MolarMass]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Proportion], other: MolarConcentration
    ) -> QuantityArray[MolarVolume]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Proportion], other: MolarMass
    ) -> QuantityArray[Molality]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Proportion], other: MolarVolume
    ) -> QuantityArray[MolarConcentration]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Proportion], other: Proportion
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Proportion], other: ReciprocalTemperature
    ) -> QuantityArray[TemperatureDelta]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Proportion], other: Resistance
    ) -> QuantityArray[Conductance]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Proportion], other: SampleRate
    ) -> QuantityArray[SamplingPeriod]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Proportion], other: SamplingPeriod
    ) -> QuantityArray[SampleRate]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Proportion], other: TemperatureDelta
    ) -> QuantityArray[ReciprocalTemperature]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Proportion], other: Time
    ) -> QuantityArray[Frequency]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Reactance], other: Proportion
    ) -> QuantityArray[Reactance]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Reactance], other: Reactance
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[ReactivePower], other: Proportion
    ) -> QuantityArray[ReactivePower]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[ReactivePower], other: ReactivePower
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[ReciprocalTemperature], other: Proportion
    ) -> QuantityArray[ReciprocalTemperature]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[ReciprocalTemperature],
        other: ReciprocalTemperature,
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Resistance], other: Frequency
    ) -> QuantityArray[Inductance]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Resistance], other: Inductance
    ) -> QuantityArray[Frequency]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Resistance], other: Length
    ) -> QuantityArray[ResistancePerLength]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Resistance], other: Permeability
    ) -> QuantityArray[Velocity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Resistance], other: Proportion
    ) -> QuantityArray[Resistance]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Resistance], other: Resistance
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Resistance], other: ResistancePerLength
    ) -> QuantityArray[Length]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Resistance], other: Velocity
    ) -> QuantityArray[Permeability]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[ResistancePerLength], other: Frequency
    ) -> QuantityArray[Permeability]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[ResistancePerLength], other: Permeability
    ) -> QuantityArray[Frequency]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[ResistancePerLength], other: Proportion
    ) -> QuantityArray[ResistancePerLength]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[ResistancePerLength], other: ResistancePerLength
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[SampleRate], other: Proportion
    ) -> QuantityArray[SampleRate]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[SampleRate], other: SampleRate
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[SamplingPeriod], other: Proportion
    ) -> QuantityArray[SamplingPeriod]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[SamplingPeriod], other: SamplingPeriod
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Snap], other: Frequency
    ) -> QuantityArray[Jerk]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Snap], other: Jerk
    ) -> QuantityArray[Frequency]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Snap], other: Proportion
    ) -> QuantityArray[Snap]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Snap], other: Snap
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[SolidAngle], other: Proportion
    ) -> QuantityArray[SolidAngle]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[SolidAngle], other: SolidAngle
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[SpecificActivity], other: Proportion
    ) -> QuantityArray[SpecificActivity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[SpecificActivity], other: SpecificActivity
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[SpecificCharge], other: Molality
    ) -> QuantityArray[MolarCharge]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[SpecificCharge], other: MolarCharge
    ) -> QuantityArray[Molality]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[SpecificCharge], other: Proportion
    ) -> QuantityArray[SpecificCharge]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[SpecificCharge], other: SpecificCharge
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[SpecificCharge], other: SpecificCurrent
    ) -> QuantityArray[Time]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[SpecificCharge], other: Time
    ) -> QuantityArray[SpecificCurrent]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[SpecificCurrent], other: Charge
    ) -> QuantityArray[SpecificActivity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[SpecificCurrent], other: Frequency
    ) -> QuantityArray[SpecificCharge]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[SpecificCurrent], other: Proportion
    ) -> QuantityArray[SpecificCurrent]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[SpecificCurrent], other: SpecificActivity
    ) -> QuantityArray[Charge]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[SpecificCurrent], other: SpecificCharge
    ) -> QuantityArray[Frequency]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[SpecificCurrent], other: SpecificCurrent
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[SpecificEnergy], other: Acceleration
    ) -> QuantityArray[Length]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[SpecificEnergy], other: Frequency
    ) -> QuantityArray[KinematicViscosity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[SpecificEnergy], other: KinematicViscosity
    ) -> QuantityArray[Frequency]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[SpecificEnergy], other: Length
    ) -> QuantityArray[Acceleration]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[SpecificEnergy], other: MagneticFlux
    ) -> QuantityArray[SpecificCurrent]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[SpecificEnergy], other: Molality
    ) -> QuantityArray[MolarEnergy]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[SpecificEnergy], other: MolarEnergy
    ) -> QuantityArray[Molality]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[SpecificEnergy], other: Proportion
    ) -> QuantityArray[SpecificEnergy]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[SpecificEnergy], other: SpecificCharge
    ) -> QuantityArray[Voltage]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[SpecificEnergy], other: SpecificCurrent
    ) -> QuantityArray[MagneticFlux]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[SpecificEnergy], other: SpecificEnergy
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[SpecificEnergy], other: SpecificHeatCapacity
    ) -> QuantityArray[TemperatureDelta]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[SpecificEnergy], other: SpecificPower
    ) -> QuantityArray[Time]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[SpecificEnergy], other: TemperatureDelta
    ) -> QuantityArray[SpecificHeatCapacity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[SpecificEnergy], other: Time
    ) -> QuantityArray[SpecificPower]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[SpecificEnergy], other: Velocity
    ) -> QuantityArray[Velocity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[SpecificEnergy], other: VelocitySquared
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[SpecificEnergy], other: Voltage
    ) -> QuantityArray[SpecificCharge]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[SpecificEntropy], other: Proportion
    ) -> QuantityArray[SpecificEntropy]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[SpecificEntropy], other: SpecificEntropy
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[SpecificHeatCapacity], other: Molality
    ) -> QuantityArray[MolarHeatCapacity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[SpecificHeatCapacity], other: MolarHeatCapacity
    ) -> QuantityArray[Molality]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[SpecificHeatCapacity], other: Proportion
    ) -> QuantityArray[SpecificHeatCapacity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[SpecificHeatCapacity], other: SpecificEnergy
    ) -> QuantityArray[ReciprocalTemperature]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[SpecificHeatCapacity], other: SpecificHeatCapacity
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[SpecificHeatCapacity], other: VelocitySquared
    ) -> QuantityArray[ReciprocalTemperature]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[SpecificPower], other: Acceleration
    ) -> QuantityArray[Velocity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[SpecificPower], other: Energy
    ) -> QuantityArray[SpecificActivity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[SpecificPower], other: HeatingRate
    ) -> QuantityArray[SpecificHeatCapacity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[SpecificPower], other: Jerk
    ) -> QuantityArray[Length]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[SpecificPower], other: Length
    ) -> QuantityArray[Jerk]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[SpecificPower], other: Proportion
    ) -> QuantityArray[SpecificPower]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[SpecificPower], other: SpecificActivity
    ) -> QuantityArray[Energy]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[SpecificPower], other: SpecificCurrent
    ) -> QuantityArray[Voltage]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[SpecificPower], other: SpecificEnergy
    ) -> QuantityArray[Frequency]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[SpecificPower], other: SpecificHeatCapacity
    ) -> QuantityArray[HeatingRate]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[SpecificPower], other: SpecificPower
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[SpecificPower], other: Velocity
    ) -> QuantityArray[Acceleration]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[SpecificPower], other: VelocitySquared
    ) -> QuantityArray[Frequency]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[SpecificPower], other: Voltage
    ) -> QuantityArray[SpecificCurrent]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Stress], other: DynamicViscosity
    ) -> QuantityArray[Frequency]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Stress], other: Frequency
    ) -> QuantityArray[DynamicViscosity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Stress], other: Proportion
    ) -> QuantityArray[Stress]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Stress], other: Stress
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[SurfaceActivity], other: ActivityConcentration
    ) -> QuantityArray[Length]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[SurfaceActivity], other: Length
    ) -> QuantityArray[ActivityConcentration]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[SurfaceActivity], other: Proportion
    ) -> QuantityArray[SurfaceActivity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[SurfaceActivity], other: SurfaceActivity
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[SurfaceChargeDensity], other: Conductance
    ) -> QuantityArray[MagneticFluxDensity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[SurfaceChargeDensity], other: CurrentDensity
    ) -> QuantityArray[Time]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[SurfaceChargeDensity],
        other: ElectricFieldStrength,
    ) -> QuantityArray[Permittivity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[SurfaceChargeDensity], other: Length
    ) -> QuantityArray[VolumeChargeDensity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[SurfaceChargeDensity], other: MagneticFluxDensity
    ) -> QuantityArray[Conductance]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[SurfaceChargeDensity], other: Permittivity
    ) -> QuantityArray[ElectricFieldStrength]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[SurfaceChargeDensity], other: Proportion
    ) -> QuantityArray[SurfaceChargeDensity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[SurfaceChargeDensity], other: SurfaceChargeDensity
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[SurfaceChargeDensity], other: Time
    ) -> QuantityArray[CurrentDensity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[SurfaceChargeDensity], other: VolumeChargeDensity
    ) -> QuantityArray[Length]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[SurfaceTension], other: Capacitance
    ) -> QuantityArray[ElectricFieldStrengthSquared]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[SurfaceTension], other: Current
    ) -> QuantityArray[MagneticFluxDensity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[SurfaceTension], other: CurrentDensity
    ) -> QuantityArray[MagneticFlux]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[SurfaceTension], other: DynamicViscosity
    ) -> QuantityArray[Velocity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[SurfaceTension], other: ElectricFieldStrength
    ) -> QuantityArray[LinearChargeDensity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[SurfaceTension],
        other: ElectricFieldStrengthSquared,
    ) -> QuantityArray[Capacitance]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[SurfaceTension], other: EnergyDensity
    ) -> QuantityArray[Length]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[SurfaceTension], other: Frequency
    ) -> QuantityArray[MassFlowRate]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[SurfaceTension], other: HeatFlux
    ) -> QuantityArray[Time]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[SurfaceTension], other: Length
    ) -> QuantityArray[Pressure]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[SurfaceTension], other: LinearChargeDensity
    ) -> QuantityArray[ElectricFieldStrength]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[SurfaceTension], other: MagneticFlux
    ) -> QuantityArray[CurrentDensity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[SurfaceTension], other: MagneticFluxDensity
    ) -> QuantityArray[Current]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[SurfaceTension], other: MassFlowRate
    ) -> QuantityArray[Frequency]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[SurfaceTension], other: Pressure
    ) -> QuantityArray[Length]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[SurfaceTension], other: Proportion
    ) -> QuantityArray[SurfaceTension]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[SurfaceTension], other: SurfaceChargeDensity
    ) -> QuantityArray[Voltage]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[SurfaceTension], other: SurfaceTension
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[SurfaceTension], other: Time
    ) -> QuantityArray[HeatFlux]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[SurfaceTension], other: Velocity
    ) -> QuantityArray[DynamicViscosity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[SurfaceTension], other: Voltage
    ) -> QuantityArray[SurfaceChargeDensity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[TemperatureDelta], other: HeatingRate
    ) -> QuantityArray[Time]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[TemperatureDelta], other: Length
    ) -> QuantityArray[TemperatureGradient]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[TemperatureDelta], other: Proportion
    ) -> QuantityArray[TemperatureDelta]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[TemperatureDelta], other: TemperatureDelta
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[TemperatureDelta], other: TemperatureGradient
    ) -> QuantityArray[Length]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[TemperatureDelta], other: Time
    ) -> QuantityArray[HeatingRate]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[TemperatureGradient], other: Proportion
    ) -> QuantityArray[TemperatureGradient]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[TemperatureGradient], other: TemperatureGradient
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[ThermalConductivity], other: DynamicViscosity
    ) -> QuantityArray[SpecificHeatCapacity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[ThermalConductivity], other: Proportion
    ) -> QuantityArray[ThermalConductivity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[ThermalConductivity], other: SpecificHeatCapacity
    ) -> QuantityArray[DynamicViscosity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[ThermalConductivity], other: ThermalConductivity
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Time], other: Capacitance
    ) -> QuantityArray[Resistance]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Time], other: Conductance
    ) -> QuantityArray[Inductance]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Time], other: ElectricalResistivity
    ) -> QuantityArray[Permittivity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Time], other: Frequency
    ) -> QuantityArray[TimeSquared]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Time], other: Inductance
    ) -> QuantityArray[Conductance]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Time], other: Permittivity
    ) -> QuantityArray[ElectricalResistivity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Time], other: Proportion
    ) -> QuantityArray[Time]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Time], other: Resistance
    ) -> QuantityArray[Capacitance]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Time], other: Time
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Time], other: TimeSquared
    ) -> QuantityArray[Frequency]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[TimeCubed], other: Frequency
    ) -> QuantityArray[TimeFourthPower]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[TimeCubed], other: Proportion
    ) -> QuantityArray[TimeCubed]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[TimeCubed], other: Time
    ) -> QuantityArray[TimeSquared]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[TimeCubed], other: TimeCubed
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[TimeCubed], other: TimeFourthPower
    ) -> QuantityArray[Frequency]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[TimeCubed], other: TimeSquared
    ) -> QuantityArray[Time]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[TimeFourthPower], other: Proportion
    ) -> QuantityArray[TimeFourthPower]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[TimeFourthPower], other: Time
    ) -> QuantityArray[TimeCubed]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[TimeFourthPower], other: TimeCubed
    ) -> QuantityArray[Time]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[TimeFourthPower], other: TimeFourthPower
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[TimeFourthPower], other: TimeSquared
    ) -> QuantityArray[TimeSquared]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[TimeSquared], other: Capacitance
    ) -> QuantityArray[Inductance]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[TimeSquared], other: Frequency
    ) -> QuantityArray[TimeCubed]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[TimeSquared], other: Inductance
    ) -> QuantityArray[Capacitance]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[TimeSquared], other: Proportion
    ) -> QuantityArray[TimeSquared]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[TimeSquared], other: Time
    ) -> QuantityArray[Time]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[TimeSquared], other: TimeCubed
    ) -> QuantityArray[Frequency]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[TimeSquared], other: TimeSquared
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Torque], other: AngularAcceleration
    ) -> QuantityArray[MomentOfInertia]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Torque], other: AngularMomentum
    ) -> QuantityArray[Frequency]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Torque], other: Force
    ) -> QuantityArray[Length]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Torque], other: Frequency
    ) -> QuantityArray[AngularMomentum]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Torque], other: Length
    ) -> QuantityArray[Force]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Torque], other: MomentOfInertia
    ) -> QuantityArray[AngularAcceleration]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Torque], other: Proportion
    ) -> QuantityArray[Torque]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Torque], other: Torque
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Velocity], other: Acceleration
    ) -> QuantityArray[Time]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Velocity], other: AngularVelocity
    ) -> QuantityArray[Length]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Velocity], other: FirstMomentOfMass
    ) -> QuantityArray[SpecificActivity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Velocity], other: Frequency
    ) -> QuantityArray[Length]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Velocity], other: Jerk
    ) -> QuantityArray[TimeSquared]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Velocity], other: Length
    ) -> QuantityArray[Frequency]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Velocity], other: Proportion
    ) -> QuantityArray[Velocity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Velocity], other: Snap
    ) -> QuantityArray[TimeCubed]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Velocity], other: SpecificActivity
    ) -> QuantityArray[FirstMomentOfMass]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Velocity], other: SurfaceActivity
    ) -> QuantityArray[Volume]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Velocity], other: Time
    ) -> QuantityArray[Acceleration]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Velocity], other: TimeCubed
    ) -> QuantityArray[Snap]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Velocity], other: TimeSquared
    ) -> QuantityArray[Jerk]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Velocity], other: Velocity
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Velocity], other: Volume
    ) -> QuantityArray[SurfaceActivity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[VelocitySquared], other: Acceleration
    ) -> QuantityArray[Length]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[VelocitySquared], other: Frequency
    ) -> QuantityArray[KinematicViscosity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[VelocitySquared], other: KinematicViscosity
    ) -> QuantityArray[Frequency]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[VelocitySquared], other: Length
    ) -> QuantityArray[Acceleration]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[VelocitySquared], other: MagneticFlux
    ) -> QuantityArray[SpecificCurrent]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[VelocitySquared], other: Molality
    ) -> QuantityArray[MolarEnergy]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[VelocitySquared], other: MolarEnergy
    ) -> QuantityArray[Molality]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[VelocitySquared], other: Proportion
    ) -> QuantityArray[VelocitySquared]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[VelocitySquared], other: SpecificCharge
    ) -> QuantityArray[Voltage]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[VelocitySquared], other: SpecificCurrent
    ) -> QuantityArray[MagneticFlux]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[VelocitySquared], other: SpecificEnergy
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[VelocitySquared], other: SpecificHeatCapacity
    ) -> QuantityArray[TemperatureDelta]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[VelocitySquared], other: SpecificPower
    ) -> QuantityArray[Time]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[VelocitySquared], other: TemperatureDelta
    ) -> QuantityArray[SpecificHeatCapacity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[VelocitySquared], other: Time
    ) -> QuantityArray[SpecificPower]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[VelocitySquared], other: Velocity
    ) -> QuantityArray[Velocity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[VelocitySquared], other: VelocitySquared
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[VelocitySquared], other: Voltage
    ) -> QuantityArray[SpecificCharge]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Voltage], other: Current
    ) -> QuantityArray[Resistance]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Voltage], other: ElectricFieldStrength
    ) -> QuantityArray[Length]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Voltage], other: ElectricalResistivity
    ) -> QuantityArray[MagneticFieldStrength]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Voltage], other: Frequency
    ) -> QuantityArray[MagneticFlux]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Voltage], other: KinematicViscosity
    ) -> QuantityArray[MagneticFluxDensity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Voltage], other: Length
    ) -> QuantityArray[ElectricFieldStrength]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Voltage], other: MagneticFieldStrength
    ) -> QuantityArray[ElectricalResistivity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Voltage], other: MagneticFlux
    ) -> QuantityArray[Frequency]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Voltage], other: MagneticFluxDensity
    ) -> QuantityArray[KinematicViscosity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Voltage], other: Proportion
    ) -> QuantityArray[Voltage]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Voltage], other: Resistance
    ) -> QuantityArray[Current]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Voltage], other: Voltage
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[VoltageSquared], other: Area
    ) -> QuantityArray[ElectricFieldStrengthSquared]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[VoltageSquared],
        other: ElectricFieldStrengthSquared,
    ) -> QuantityArray[Area]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[VoltageSquared], other: Power
    ) -> QuantityArray[Resistance]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[VoltageSquared], other: Proportion
    ) -> QuantityArray[VoltageSquared]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[VoltageSquared], other: Resistance
    ) -> QuantityArray[Power]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[VoltageSquared], other: Voltage
    ) -> QuantityArray[Voltage]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[VoltageSquared], other: VoltageSquared
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Volume], other: AmountOfSubstance
    ) -> QuantityArray[MolarVolume]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Volume], other: Area
    ) -> QuantityArray[Length]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Volume], other: Length
    ) -> QuantityArray[Area]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Volume], other: MolarVolume
    ) -> QuantityArray[AmountOfSubstance]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Volume], other: Proportion
    ) -> QuantityArray[Volume]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Volume], other: Time
    ) -> QuantityArray[VolumetricFlowRate]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Volume], other: Volume
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Volume], other: VolumetricFlowRate
    ) -> QuantityArray[Time]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[VolumeChargeDensity], other: Density
    ) -> QuantityArray[SpecificCharge]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[VolumeChargeDensity],
        other: ElectricalConductivity,
    ) -> QuantityArray[MagneticFluxDensity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[VolumeChargeDensity], other: MagneticFluxDensity
    ) -> QuantityArray[ElectricalConductivity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[VolumeChargeDensity], other: MolarCharge
    ) -> QuantityArray[MolarConcentration]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[VolumeChargeDensity], other: MolarConcentration
    ) -> QuantityArray[MolarCharge]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[VolumeChargeDensity], other: Proportion
    ) -> QuantityArray[VolumeChargeDensity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[VolumeChargeDensity], other: SpecificCharge
    ) -> QuantityArray[Density]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[VolumeChargeDensity], other: VolumeChargeDensity
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[VolumetricFlowRate], other: Area
    ) -> QuantityArray[Velocity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[VolumetricFlowRate], other: Frequency
    ) -> QuantityArray[Volume]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[VolumetricFlowRate], other: KinematicViscosity
    ) -> QuantityArray[Length]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[VolumetricFlowRate], other: Length
    ) -> QuantityArray[KinematicViscosity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[VolumetricFlowRate], other: MolarFlowRate
    ) -> QuantityArray[MolarVolume]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[VolumetricFlowRate], other: MolarVolume
    ) -> QuantityArray[MolarFlowRate]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[VolumetricFlowRate], other: Proportion
    ) -> QuantityArray[VolumetricFlowRate]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[VolumetricFlowRate], other: Velocity
    ) -> QuantityArray[Area]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[VolumetricFlowRate], other: Volume
    ) -> QuantityArray[Frequency]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[VolumetricFlowRate], other: VolumetricFlowRate
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(self, other: Numeric | Proportion) -> Self: ...
    def __truediv__(self, other: Any) -> Any:
        return self._operate("__truediv__", other)
