"""The operators of `Trace`, with the type of what each returns.

Written by `tools/generate_overloads.py` from the registry, which is what the
operators return at run time: edit the specification of the container, not this module.
`Trace` derives from `_TraceOperators`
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
    from kuchka.numeric import Numeric
    from kuchka.numpy import Trace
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
    from kuchka.quantities.geometry.fuel import FuelConsumption
    from kuchka.quantities.geometry.fuel import FuelEconomy
    from kuchka.quantities.geometry.reciprocal_area import ReciprocalArea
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
    from kuchka.quantities.kinematics.frequency_drift import FrequencyDrift
    from kuchka.quantities.kinematics.frequency_squared import FrequencySquared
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
    from kuchka.quantities.thermodynamics.thermal_conductance import ThermalConductance
    from kuchka.quantities.thermodynamics.thermal_conductivity import (
        ThermalConductivity,
    )
    from kuchka.quantities.thermodynamics.thermal_resistance import ThermalResistance


class _TraceOperators(Generic[_LinearT]):
    """The operators of `Trace`, implemented by its `_operate`."""

    __slots__ = ()

    def _operate(self, method: str, other: object) -> Any:
        """Return what the operator `method` gives with `other`."""
        raise NotImplementedError

    @overload
    def __mul__(
        self: _TraceOperators[AbsorbedDose], other: Proportion
    ) -> Trace[AbsorbedDose]: ...
    @overload
    def __mul__(
        self: _TraceOperators[AbsorbedDoseRate], other: Proportion
    ) -> Trace[AbsorbedDoseRate]: ...
    @overload
    def __mul__(
        self: _TraceOperators[AbsorbedDoseRate], other: Time
    ) -> Trace[AbsorbedDose]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Acceleration], other: DynamicViscosity
    ) -> Trace[HeatFlux]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Acceleration], other: FirstMomentOfMass
    ) -> Trace[Energy]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Acceleration], other: Frequency
    ) -> Trace[Jerk]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Acceleration], other: FrequencySquared
    ) -> Trace[Snap]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Acceleration], other: Impulse
    ) -> Trace[Power]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Acceleration], other: Length
    ) -> Trace[SpecificEnergy]: ...
    @overload
    def __mul__(self: _TraceOperators[Acceleration], other: Mass) -> Trace[Force]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Acceleration], other: Momentum
    ) -> Trace[Power]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Acceleration], other: Proportion
    ) -> Trace[Acceleration]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Acceleration], other: Time
    ) -> Trace[Velocity]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Acceleration], other: TimeSquared
    ) -> Trace[Length]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Acceleration], other: Velocity
    ) -> Trace[SpecificPower]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Activity], other: Proportion
    ) -> Trace[Activity]: ...
    @overload
    def __mul__(
        self: _TraceOperators[ActivityConcentration], other: Length
    ) -> Trace[SurfaceActivity]: ...
    @overload
    def __mul__(
        self: _TraceOperators[ActivityConcentration], other: Proportion
    ) -> Trace[ActivityConcentration]: ...
    @overload
    def __mul__(
        self: _TraceOperators[ActivityConcentration], other: Volume
    ) -> Trace[Activity]: ...
    @overload
    def __mul__(
        self: _TraceOperators[ActivityConcentration], other: VolumetricFlowRate
    ) -> Trace[FrequencySquared]: ...
    @overload
    def __mul__(
        self: _TraceOperators[AmountOfSubstance], other: Frequency
    ) -> Trace[MolarFlowRate]: ...
    @overload
    def __mul__(
        self: _TraceOperators[AmountOfSubstance], other: MolarCharge
    ) -> Trace[Charge]: ...
    @overload
    def __mul__(
        self: _TraceOperators[AmountOfSubstance], other: MolarEnergy
    ) -> Trace[Energy]: ...
    @overload
    def __mul__(
        self: _TraceOperators[AmountOfSubstance], other: MolarEntropy
    ) -> Trace[Entropy]: ...
    @overload
    def __mul__(
        self: _TraceOperators[AmountOfSubstance], other: MolarHeatCapacity
    ) -> Trace[HeatCapacity]: ...
    @overload
    def __mul__(
        self: _TraceOperators[AmountOfSubstance], other: MolarMass
    ) -> Trace[Mass]: ...
    @overload
    def __mul__(
        self: _TraceOperators[AmountOfSubstance], other: MolarVolume
    ) -> Trace[Volume]: ...
    @overload
    def __mul__(
        self: _TraceOperators[AmountOfSubstance], other: Proportion
    ) -> Trace[AmountOfSubstance]: ...
    @overload
    def __mul__(
        self: _TraceOperators[AngularAcceleration], other: AngularDisplacement
    ) -> Trace[AngularVelocitySquared]: ...
    @overload
    def __mul__(
        self: _TraceOperators[AngularAcceleration], other: AngularMomentum
    ) -> Trace[Power]: ...
    @overload
    def __mul__(
        self: _TraceOperators[AngularAcceleration], other: Frequency
    ) -> Trace[AngularJerk]: ...
    @overload
    def __mul__(
        self: _TraceOperators[AngularAcceleration], other: Length
    ) -> Trace[Acceleration]: ...
    @overload
    def __mul__(
        self: _TraceOperators[AngularAcceleration], other: MomentOfInertia
    ) -> Trace[Torque]: ...
    @overload
    def __mul__(
        self: _TraceOperators[AngularAcceleration], other: Proportion
    ) -> Trace[AngularAcceleration]: ...
    @overload
    def __mul__(
        self: _TraceOperators[AngularAcceleration], other: Time
    ) -> Trace[AngularVelocity]: ...
    @overload
    def __mul__(
        self: _TraceOperators[AngularAcceleration], other: TimeSquared
    ) -> Trace[AngularDisplacement]: ...
    @overload
    def __mul__(
        self: _TraceOperators[AngularDisplacement], other: AngularAcceleration
    ) -> Trace[AngularVelocitySquared]: ...
    @overload
    def __mul__(
        self: _TraceOperators[AngularDisplacement], other: Frequency
    ) -> Trace[AngularVelocity]: ...
    @overload
    def __mul__(
        self: _TraceOperators[AngularDisplacement], other: FrequencySquared
    ) -> Trace[AngularAcceleration]: ...
    @overload
    def __mul__(
        self: _TraceOperators[AngularDisplacement], other: Length
    ) -> Trace[Length]: ...
    @overload
    def __mul__(
        self: _TraceOperators[AngularDisplacement], other: Proportion
    ) -> Trace[AngularDisplacement]: ...
    @overload
    def __mul__(
        self: _TraceOperators[AngularDisplacement], other: Torque
    ) -> Trace[Energy]: ...
    @overload
    def __mul__(self: _TraceOperators[AngularJerk], other: Length) -> Trace[Jerk]: ...
    @overload
    def __mul__(
        self: _TraceOperators[AngularJerk], other: Proportion
    ) -> Trace[AngularJerk]: ...
    @overload
    def __mul__(
        self: _TraceOperators[AngularJerk], other: Time
    ) -> Trace[AngularAcceleration]: ...
    @overload
    def __mul__(
        self: _TraceOperators[AngularJerk], other: TimeCubed
    ) -> Trace[AngularDisplacement]: ...
    @overload
    def __mul__(
        self: _TraceOperators[AngularJerk], other: TimeSquared
    ) -> Trace[AngularVelocity]: ...
    @overload
    def __mul__(
        self: _TraceOperators[AngularMomentum], other: AngularAcceleration
    ) -> Trace[Power]: ...
    @overload
    def __mul__(
        self: _TraceOperators[AngularMomentum], other: AngularVelocity
    ) -> Trace[Energy]: ...
    @overload
    def __mul__(
        self: _TraceOperators[AngularMomentum], other: Frequency
    ) -> Trace[Torque]: ...
    @overload
    def __mul__(
        self: _TraceOperators[AngularMomentum], other: Proportion
    ) -> Trace[AngularMomentum]: ...
    @overload
    def __mul__(
        self: _TraceOperators[AngularVelocity], other: AngularMomentum
    ) -> Trace[Energy]: ...
    @overload
    def __mul__(
        self: _TraceOperators[AngularVelocity], other: AngularVelocity
    ) -> Trace[AngularVelocitySquared]: ...
    @overload
    def __mul__(
        self: _TraceOperators[AngularVelocity], other: FirstMomentOfMass
    ) -> Trace[Momentum]: ...
    @overload
    def __mul__(
        self: _TraceOperators[AngularVelocity], other: Frequency
    ) -> Trace[AngularAcceleration]: ...
    @overload
    def __mul__(
        self: _TraceOperators[AngularVelocity], other: FrequencySquared
    ) -> Trace[AngularJerk]: ...
    @overload
    def __mul__(
        self: _TraceOperators[AngularVelocity], other: Length
    ) -> Trace[Velocity]: ...
    @overload
    def __mul__(
        self: _TraceOperators[AngularVelocity], other: MomentOfInertia
    ) -> Trace[AngularMomentum]: ...
    @overload
    def __mul__(
        self: _TraceOperators[AngularVelocity], other: Momentum
    ) -> Trace[Force]: ...
    @overload
    def __mul__(
        self: _TraceOperators[AngularVelocity], other: Proportion
    ) -> Trace[AngularVelocity]: ...
    @overload
    def __mul__(
        self: _TraceOperators[AngularVelocity], other: Time
    ) -> Trace[AngularDisplacement]: ...
    @overload
    def __mul__(
        self: _TraceOperators[AngularVelocity], other: Torque
    ) -> Trace[Power]: ...
    @overload
    def __mul__(
        self: _TraceOperators[AngularVelocity], other: Velocity
    ) -> Trace[Acceleration]: ...
    @overload
    def __mul__(
        self: _TraceOperators[AngularVelocitySquared], other: Length
    ) -> Trace[Acceleration]: ...
    @overload
    def __mul__(
        self: _TraceOperators[AngularVelocitySquared], other: MomentOfInertia
    ) -> Trace[Energy]: ...
    @overload
    def __mul__(
        self: _TraceOperators[AngularVelocitySquared], other: Proportion
    ) -> Trace[AngularVelocitySquared]: ...
    @overload
    def __mul__(
        self: _TraceOperators[ApparentPower], other: Proportion
    ) -> Trace[ApparentPower]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Area], other: CurrentDensity
    ) -> Trace[Current]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Area], other: ElectricFieldStrengthSquared
    ) -> Trace[VoltageSquared]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Area], other: ElectricFluxDensity
    ) -> Trace[Charge]: ...
    @overload
    def __mul__(self: _TraceOperators[Area], other: EnergyDensity) -> Trace[Force]: ...
    @overload
    def __mul__(self: _TraceOperators[Area], other: Fluence) -> Trace[Energy]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Area], other: Frequency
    ) -> Trace[KinematicViscosity]: ...
    @overload
    def __mul__(self: _TraceOperators[Area], other: HeatFlux) -> Trace[Power]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Area], other: Illuminance
    ) -> Trace[LuminousFlux]: ...
    @overload
    def __mul__(self: _TraceOperators[Area], other: Length) -> Trace[Volume]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Area], other: Luminance
    ) -> Trace[LuminousIntensity]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Area], other: LuminousExposure
    ) -> Trace[LuminousEnergy]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Area], other: MagneticFluxDensity
    ) -> Trace[MagneticFlux]: ...
    @overload
    def __mul__(self: _TraceOperators[Area], other: Mass) -> Trace[MomentOfInertia]: ...
    @overload
    def __mul__(self: _TraceOperators[Area], other: Pressure) -> Trace[Force]: ...
    @overload
    def __mul__(self: _TraceOperators[Area], other: Proportion) -> Trace[Area]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Area], other: ResistancePerLength
    ) -> Trace[ElectricalResistivity]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Area], other: SurfaceActivity
    ) -> Trace[Activity]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Area], other: SurfaceChargeDensity
    ) -> Trace[Charge]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Area], other: SurfaceTension
    ) -> Trace[Energy]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Area], other: TemperatureGradient
    ) -> Trace[LengthTemperature]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Area], other: Velocity
    ) -> Trace[VolumetricFlowRate]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Area], other: VolumeChargeDensity
    ) -> Trace[LinearChargeDensity]: ...
    @overload
    def __mul__(
        self: _TraceOperators[BaudRate], other: Proportion
    ) -> Trace[BaudRate]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Capacitance], other: ElectricFieldStrength
    ) -> Trace[LinearChargeDensity]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Capacitance], other: ElectricFieldStrengthSquared
    ) -> Trace[SurfaceTension]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Capacitance], other: Frequency
    ) -> Trace[Conductance]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Capacitance], other: Inductance
    ) -> Trace[TimeSquared]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Capacitance], other: Proportion
    ) -> Trace[Capacitance]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Capacitance], other: Resistance
    ) -> Trace[Time]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Capacitance], other: Voltage
    ) -> Trace[Charge]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Capacitance], other: VoltageSquared
    ) -> Trace[Energy]: ...
    @overload
    def __mul__(
        self: _TraceOperators[CatalyticActivity], other: Proportion
    ) -> Trace[CatalyticActivity]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Charge], other: ElectricFieldStrength
    ) -> Trace[Force]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Charge], other: EntitiesPerAmount
    ) -> Trace[MolarCharge]: ...
    @overload
    def __mul__(self: _TraceOperators[Charge], other: Frequency) -> Trace[Current]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Charge], other: MagneticFluxDensity
    ) -> Trace[MassFlowRate]: ...
    @overload
    def __mul__(self: _TraceOperators[Charge], other: Proportion) -> Trace[Charge]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Charge], other: ReciprocalArea
    ) -> Trace[SurfaceChargeDensity]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Charge], other: Resistance
    ) -> Trace[MagneticFlux]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Charge], other: SpecificActivity
    ) -> Trace[SpecificCurrent]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Charge], other: SurfaceActivity
    ) -> Trace[CurrentDensity]: ...
    @overload
    def __mul__(self: _TraceOperators[Charge], other: Voltage) -> Trace[Energy]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Conductance], other: ElectricFieldStrength
    ) -> Trace[MagneticFieldStrength]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Conductance], other: ElectricFieldStrengthSquared
    ) -> Trace[HeatFlux]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Conductance], other: ElectricalResistivity
    ) -> Trace[Length]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Conductance], other: Inductance
    ) -> Trace[Time]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Conductance], other: MagneticFlux
    ) -> Trace[Charge]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Conductance], other: MagneticFluxDensity
    ) -> Trace[SurfaceChargeDensity]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Conductance], other: Power
    ) -> Trace[CurrentSquared]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Conductance], other: Proportion
    ) -> Trace[Conductance]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Conductance], other: Time
    ) -> Trace[Capacitance]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Conductance], other: Voltage
    ) -> Trace[Current]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Conductance], other: VoltageSquared
    ) -> Trace[Power]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Current], other: Current
    ) -> Trace[CurrentSquared]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Current], other: Inductance
    ) -> Trace[MagneticFlux]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Current], other: MagneticFlux
    ) -> Trace[Energy]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Current], other: MagneticFluxDensity
    ) -> Trace[SurfaceTension]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Current], other: Proportion
    ) -> Trace[Current]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Current], other: ReciprocalArea
    ) -> Trace[CurrentDensity]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Current], other: Resistance
    ) -> Trace[Voltage]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Current], other: ResistancePerLength
    ) -> Trace[ElectricFieldStrength]: ...
    @overload
    def __mul__(self: _TraceOperators[Current], other: Time) -> Trace[Charge]: ...
    @overload
    def __mul__(self: _TraceOperators[Current], other: Voltage) -> Trace[Power]: ...
    @overload
    def __mul__(
        self: _TraceOperators[CurrentDensity], other: Area
    ) -> Trace[Current]: ...
    @overload
    def __mul__(
        self: _TraceOperators[CurrentDensity], other: ElectricalResistivity
    ) -> Trace[ElectricFieldStrength]: ...
    @overload
    def __mul__(
        self: _TraceOperators[CurrentDensity], other: Inductance
    ) -> Trace[MagneticFluxDensity]: ...
    @overload
    def __mul__(
        self: _TraceOperators[CurrentDensity], other: Length
    ) -> Trace[MagneticFieldStrength]: ...
    @overload
    def __mul__(
        self: _TraceOperators[CurrentDensity], other: MagneticFlux
    ) -> Trace[SurfaceTension]: ...
    @overload
    def __mul__(
        self: _TraceOperators[CurrentDensity], other: Proportion
    ) -> Trace[CurrentDensity]: ...
    @overload
    def __mul__(
        self: _TraceOperators[CurrentDensity], other: Time
    ) -> Trace[SurfaceChargeDensity]: ...
    @overload
    def __mul__(
        self: _TraceOperators[CurrentDensity], other: Voltage
    ) -> Trace[HeatFlux]: ...
    @overload
    def __mul__(
        self: _TraceOperators[CurrentSquared], other: Inductance
    ) -> Trace[Energy]: ...
    @overload
    def __mul__(
        self: _TraceOperators[CurrentSquared], other: Permeability
    ) -> Trace[Force]: ...
    @overload
    def __mul__(
        self: _TraceOperators[CurrentSquared], other: Proportion
    ) -> Trace[CurrentSquared]: ...
    @overload
    def __mul__(
        self: _TraceOperators[CurrentSquared], other: Resistance
    ) -> Trace[Power]: ...
    @overload
    def __mul__(self: _TraceOperators[Data], other: Frequency) -> Trace[DataRate]: ...
    @overload
    def __mul__(self: _TraceOperators[Data], other: Proportion) -> Trace[Data]: ...
    @overload
    def __mul__(
        self: _TraceOperators[DataRate], other: Proportion
    ) -> Trace[DataRate]: ...
    @overload
    def __mul__(self: _TraceOperators[DataRate], other: Time) -> Trace[Data]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Density], other: KinematicViscosity
    ) -> Trace[DynamicViscosity]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Density], other: Molality
    ) -> Trace[MolarConcentration]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Density], other: MolarVolume
    ) -> Trace[MolarMass]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Density], other: Proportion
    ) -> Trace[Density]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Density], other: SpecificActivity
    ) -> Trace[ActivityConcentration]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Density], other: SpecificCharge
    ) -> Trace[VolumeChargeDensity]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Density], other: SpecificEnergy
    ) -> Trace[EnergyDensity]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Density], other: VelocitySquared
    ) -> Trace[Pressure]: ...
    @overload
    def __mul__(self: _TraceOperators[Density], other: Volume) -> Trace[Mass]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Density], other: VolumetricFlowRate
    ) -> Trace[MassFlowRate]: ...
    @overload
    def __mul__(
        self: _TraceOperators[DynamicViscosity], other: Acceleration
    ) -> Trace[HeatFlux]: ...
    @overload
    def __mul__(
        self: _TraceOperators[DynamicViscosity], other: Frequency
    ) -> Trace[Stress]: ...
    @overload
    def __mul__(
        self: _TraceOperators[DynamicViscosity], other: KinematicViscosity
    ) -> Trace[Force]: ...
    @overload
    def __mul__(
        self: _TraceOperators[DynamicViscosity], other: Length
    ) -> Trace[MassFlowRate]: ...
    @overload
    def __mul__(
        self: _TraceOperators[DynamicViscosity], other: Proportion
    ) -> Trace[DynamicViscosity]: ...
    @overload
    def __mul__(
        self: _TraceOperators[DynamicViscosity], other: SpecificCharge
    ) -> Trace[MagneticFieldStrength]: ...
    @overload
    def __mul__(
        self: _TraceOperators[DynamicViscosity], other: SpecificHeatCapacity
    ) -> Trace[ThermalConductivity]: ...
    @overload
    def __mul__(
        self: _TraceOperators[DynamicViscosity], other: Velocity
    ) -> Trace[SurfaceTension]: ...
    @overload
    def __mul__(
        self: _TraceOperators[DynamicViscosity], other: VolumetricFlowRate
    ) -> Trace[Energy]: ...
    @overload
    def __mul__(
        self: _TraceOperators[ElectricFieldStrength], other: Capacitance
    ) -> Trace[LinearChargeDensity]: ...
    @overload
    def __mul__(
        self: _TraceOperators[ElectricFieldStrength], other: Charge
    ) -> Trace[Force]: ...
    @overload
    def __mul__(
        self: _TraceOperators[ElectricFieldStrength], other: Conductance
    ) -> Trace[MagneticFieldStrength]: ...
    @overload
    def __mul__(
        self: _TraceOperators[ElectricFieldStrength], other: ElectricFieldStrength
    ) -> Trace[ElectricFieldStrengthSquared]: ...
    @overload
    def __mul__(
        self: _TraceOperators[ElectricFieldStrength], other: ElectricFluxDensity
    ) -> Trace[EnergyDensity]: ...
    @overload
    def __mul__(
        self: _TraceOperators[ElectricFieldStrength], other: ElectricalConductivity
    ) -> Trace[CurrentDensity]: ...
    @overload
    def __mul__(
        self: _TraceOperators[ElectricFieldStrength], other: Length
    ) -> Trace[Voltage]: ...
    @overload
    def __mul__(
        self: _TraceOperators[ElectricFieldStrength], other: LinearChargeDensity
    ) -> Trace[SurfaceTension]: ...
    @overload
    def __mul__(
        self: _TraceOperators[ElectricFieldStrength], other: MagneticFieldStrength
    ) -> Trace[HeatFlux]: ...
    @overload
    def __mul__(
        self: _TraceOperators[ElectricFieldStrength], other: Permittivity
    ) -> Trace[ElectricFluxDensity]: ...
    @overload
    def __mul__(
        self: _TraceOperators[ElectricFieldStrength], other: Proportion
    ) -> Trace[ElectricFieldStrength]: ...
    @overload
    def __mul__(
        self: _TraceOperators[ElectricFieldStrength], other: SpecificCharge
    ) -> Trace[Acceleration]: ...
    @overload
    def __mul__(
        self: _TraceOperators[ElectricFieldStrength], other: SpecificCurrent
    ) -> Trace[Jerk]: ...
    @overload
    def __mul__(
        self: _TraceOperators[ElectricFieldStrengthSquared], other: Area
    ) -> Trace[VoltageSquared]: ...
    @overload
    def __mul__(
        self: _TraceOperators[ElectricFieldStrengthSquared], other: Capacitance
    ) -> Trace[SurfaceTension]: ...
    @overload
    def __mul__(
        self: _TraceOperators[ElectricFieldStrengthSquared], other: Conductance
    ) -> Trace[HeatFlux]: ...
    @overload
    def __mul__(
        self: _TraceOperators[ElectricFieldStrengthSquared], other: Permittivity
    ) -> Trace[EnergyDensity]: ...
    @overload
    def __mul__(
        self: _TraceOperators[ElectricFieldStrengthSquared], other: Proportion
    ) -> Trace[ElectricFieldStrengthSquared]: ...
    @overload
    def __mul__(
        self: _TraceOperators[ElectricFluxDensity], other: Area
    ) -> Trace[Charge]: ...
    @overload
    def __mul__(
        self: _TraceOperators[ElectricFluxDensity], other: ElectricFieldStrength
    ) -> Trace[EnergyDensity]: ...
    @overload
    def __mul__(
        self: _TraceOperators[ElectricFluxDensity], other: Proportion
    ) -> Trace[ElectricFluxDensity]: ...
    @overload
    def __mul__(
        self: _TraceOperators[ElectricalConductivity], other: ElectricFieldStrength
    ) -> Trace[CurrentDensity]: ...
    @overload
    def __mul__(
        self: _TraceOperators[ElectricalConductivity], other: Length
    ) -> Trace[Conductance]: ...
    @overload
    def __mul__(
        self: _TraceOperators[ElectricalConductivity], other: MagneticFlux
    ) -> Trace[LinearChargeDensity]: ...
    @overload
    def __mul__(
        self: _TraceOperators[ElectricalConductivity], other: MagneticFluxDensity
    ) -> Trace[VolumeChargeDensity]: ...
    @overload
    def __mul__(
        self: _TraceOperators[ElectricalConductivity], other: Proportion
    ) -> Trace[ElectricalConductivity]: ...
    @overload
    def __mul__(
        self: _TraceOperators[ElectricalConductivity], other: ResistancePerLength
    ) -> Trace[ReciprocalArea]: ...
    @overload
    def __mul__(
        self: _TraceOperators[ElectricalConductivity], other: Time
    ) -> Trace[Permittivity]: ...
    @overload
    def __mul__(
        self: _TraceOperators[ElectricalConductivity], other: Voltage
    ) -> Trace[MagneticFieldStrength]: ...
    @overload
    def __mul__(
        self: _TraceOperators[ElectricalResistivity], other: Conductance
    ) -> Trace[Length]: ...
    @overload
    def __mul__(
        self: _TraceOperators[ElectricalResistivity], other: CurrentDensity
    ) -> Trace[ElectricFieldStrength]: ...
    @overload
    def __mul__(
        self: _TraceOperators[ElectricalResistivity], other: LinearChargeDensity
    ) -> Trace[MagneticFlux]: ...
    @overload
    def __mul__(
        self: _TraceOperators[ElectricalResistivity], other: MagneticFieldStrength
    ) -> Trace[Voltage]: ...
    @overload
    def __mul__(
        self: _TraceOperators[ElectricalResistivity], other: Permittivity
    ) -> Trace[Time]: ...
    @overload
    def __mul__(
        self: _TraceOperators[ElectricalResistivity], other: Proportion
    ) -> Trace[ElectricalResistivity]: ...
    @overload
    def __mul__(
        self: _TraceOperators[ElectricalResistivity], other: ReciprocalArea
    ) -> Trace[ResistancePerLength]: ...
    @overload
    def __mul__(
        self: _TraceOperators[ElectricalResistivity], other: VolumeChargeDensity
    ) -> Trace[MagneticFluxDensity]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Energy], other: EntitiesPerAmount
    ) -> Trace[MolarEnergy]: ...
    @overload
    def __mul__(self: _TraceOperators[Energy], other: Frequency) -> Trace[Power]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Energy], other: LuminousEfficacy
    ) -> Trace[LuminousEnergy]: ...
    @overload
    def __mul__(self: _TraceOperators[Energy], other: Proportion) -> Trace[Energy]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Energy], other: ReciprocalArea
    ) -> Trace[SurfaceTension]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Energy], other: ReciprocalTemperature
    ) -> Trace[HeatCapacity]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Energy], other: SpecificActivity
    ) -> Trace[SpecificPower]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Energy], other: SurfaceActivity
    ) -> Trace[HeatFlux]: ...
    @overload
    def __mul__(self: _TraceOperators[EnergyDensity], other: Area) -> Trace[Force]: ...
    @overload
    def __mul__(
        self: _TraceOperators[EnergyDensity], other: Length
    ) -> Trace[SurfaceTension]: ...
    @overload
    def __mul__(
        self: _TraceOperators[EnergyDensity], other: MolarVolume
    ) -> Trace[MolarEnergy]: ...
    @overload
    def __mul__(
        self: _TraceOperators[EnergyDensity], other: Proportion
    ) -> Trace[EnergyDensity]: ...
    @overload
    def __mul__(
        self: _TraceOperators[EnergyDensity], other: Time
    ) -> Trace[DynamicViscosity]: ...
    @overload
    def __mul__(
        self: _TraceOperators[EnergyDensity], other: Velocity
    ) -> Trace[HeatFlux]: ...
    @overload
    def __mul__(
        self: _TraceOperators[EnergyDensity], other: Volume
    ) -> Trace[Energy]: ...
    @overload
    def __mul__(
        self: _TraceOperators[EnergyDensity], other: VolumetricFlowRate
    ) -> Trace[Power]: ...
    @overload
    def __mul__(
        self: _TraceOperators[EntitiesPerAmount], other: Charge
    ) -> Trace[MolarCharge]: ...
    @overload
    def __mul__(
        self: _TraceOperators[EntitiesPerAmount], other: Energy
    ) -> Trace[MolarEnergy]: ...
    @overload
    def __mul__(
        self: _TraceOperators[EntitiesPerAmount], other: Entropy
    ) -> Trace[MolarEntropy]: ...
    @overload
    def __mul__(
        self: _TraceOperators[EntitiesPerAmount], other: HeatCapacity
    ) -> Trace[MolarHeatCapacity]: ...
    @overload
    def __mul__(
        self: _TraceOperators[EntitiesPerAmount], other: Mass
    ) -> Trace[MolarMass]: ...
    @overload
    def __mul__(
        self: _TraceOperators[EntitiesPerAmount], other: MolarFlowRate
    ) -> Trace[Frequency]: ...
    @overload
    def __mul__(
        self: _TraceOperators[EntitiesPerAmount], other: Proportion
    ) -> Trace[EntitiesPerAmount]: ...
    @overload
    def __mul__(
        self: _TraceOperators[EntitiesPerAmount], other: Volume
    ) -> Trace[MolarVolume]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Entropy], other: EntitiesPerAmount
    ) -> Trace[MolarEntropy]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Entropy], other: Proportion
    ) -> Trace[Entropy]: ...
    @overload
    def __mul__(
        self: _TraceOperators[EquivalentDose], other: Proportion
    ) -> Trace[EquivalentDose]: ...
    @overload
    def __mul__(
        self: _TraceOperators[EquivalentDoseRate], other: Proportion
    ) -> Trace[EquivalentDoseRate]: ...
    @overload
    def __mul__(
        self: _TraceOperators[EquivalentDoseRate], other: Time
    ) -> Trace[EquivalentDose]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Exposure], other: Proportion
    ) -> Trace[Exposure]: ...
    @overload
    def __mul__(
        self: _TraceOperators[ExposureRate], other: Proportion
    ) -> Trace[ExposureRate]: ...
    @overload
    def __mul__(
        self: _TraceOperators[ExposureRate], other: Time
    ) -> Trace[Exposure]: ...
    @overload
    def __mul__(
        self: _TraceOperators[FirstMomentOfMass], other: Acceleration
    ) -> Trace[Energy]: ...
    @overload
    def __mul__(
        self: _TraceOperators[FirstMomentOfMass], other: AngularVelocity
    ) -> Trace[Momentum]: ...
    @overload
    def __mul__(
        self: _TraceOperators[FirstMomentOfMass], other: FrequencySquared
    ) -> Trace[Force]: ...
    @overload
    def __mul__(
        self: _TraceOperators[FirstMomentOfMass], other: Jerk
    ) -> Trace[Power]: ...
    @overload
    def __mul__(
        self: _TraceOperators[FirstMomentOfMass], other: Length
    ) -> Trace[MomentOfInertia]: ...
    @overload
    def __mul__(
        self: _TraceOperators[FirstMomentOfMass], other: Proportion
    ) -> Trace[FirstMomentOfMass]: ...
    @overload
    def __mul__(
        self: _TraceOperators[FirstMomentOfMass], other: SpecificActivity
    ) -> Trace[Velocity]: ...
    @overload
    def __mul__(
        self: _TraceOperators[FirstMomentOfMass], other: SurfaceActivity
    ) -> Trace[DynamicViscosity]: ...
    @overload
    def __mul__(self: _TraceOperators[Fluence], other: Area) -> Trace[Energy]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Fluence], other: Proportion
    ) -> Trace[Fluence]: ...
    @overload
    def __mul__(self: _TraceOperators[Force], other: Length) -> Trace[Energy]: ...
    @overload
    def __mul__(self: _TraceOperators[Force], other: Proportion) -> Trace[Force]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Force], other: SpecificActivity
    ) -> Trace[Jerk]: ...
    @overload
    def __mul__(self: _TraceOperators[Force], other: Time) -> Trace[Impulse]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Force], other: TimeSquared
    ) -> Trace[FirstMomentOfMass]: ...
    @overload
    def __mul__(self: _TraceOperators[Force], other: Velocity) -> Trace[Power]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Frequency], other: Acceleration
    ) -> Trace[Jerk]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Frequency], other: AmountOfSubstance
    ) -> Trace[MolarFlowRate]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Frequency], other: AngularAcceleration
    ) -> Trace[AngularJerk]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Frequency], other: AngularDisplacement
    ) -> Trace[AngularVelocity]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Frequency], other: AngularMomentum
    ) -> Trace[Torque]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Frequency], other: AngularVelocity
    ) -> Trace[AngularAcceleration]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Frequency], other: Area
    ) -> Trace[KinematicViscosity]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Frequency], other: Capacitance
    ) -> Trace[Conductance]: ...
    @overload
    def __mul__(self: _TraceOperators[Frequency], other: Charge) -> Trace[Current]: ...
    @overload
    def __mul__(self: _TraceOperators[Frequency], other: Data) -> Trace[DataRate]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Frequency], other: DynamicViscosity
    ) -> Trace[Stress]: ...
    @overload
    def __mul__(self: _TraceOperators[Frequency], other: Energy) -> Trace[Power]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Frequency], other: Frequency
    ) -> Trace[FrequencySquared]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Frequency], other: HeatCapacity
    ) -> Trace[ThermalConductance]: ...
    @overload
    def __mul__(self: _TraceOperators[Frequency], other: Impulse) -> Trace[Force]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Frequency], other: Inductance
    ) -> Trace[Resistance]: ...
    @overload
    def __mul__(self: _TraceOperators[Frequency], other: Jerk) -> Trace[Snap]: ...
    @overload
    def __mul__(self: _TraceOperators[Frequency], other: Length) -> Trace[Velocity]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Frequency], other: LinearChargeDensity
    ) -> Trace[MagneticFieldStrength]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Frequency], other: LuminousEnergy
    ) -> Trace[LuminousFlux]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Frequency], other: LuminousExposure
    ) -> Trace[Illuminance]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Frequency], other: MagneticFlux
    ) -> Trace[Voltage]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Frequency], other: Mass
    ) -> Trace[MassFlowRate]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Frequency], other: MassFlowRate
    ) -> Trace[SurfaceTension]: ...
    @overload
    def __mul__(self: _TraceOperators[Frequency], other: Momentum) -> Trace[Force]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Frequency], other: Permeability
    ) -> Trace[ResistancePerLength]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Frequency], other: Permittivity
    ) -> Trace[ElectricalConductivity]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Frequency], other: Proportion
    ) -> Trace[Frequency]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Frequency], other: ReciprocalArea
    ) -> Trace[SurfaceActivity]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Frequency], other: SpecificCharge
    ) -> Trace[SpecificCurrent]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Frequency], other: SpecificEnergy
    ) -> Trace[SpecificPower]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Frequency], other: SurfaceChargeDensity
    ) -> Trace[CurrentDensity]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Frequency], other: SurfaceTension
    ) -> Trace[HeatFlux]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Frequency], other: TemperatureDelta
    ) -> Trace[HeatingRate]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Frequency], other: TimeCubed
    ) -> Trace[TimeSquared]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Frequency], other: TimeFourthPower
    ) -> Trace[TimeCubed]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Frequency], other: TimeSquared
    ) -> Trace[Time]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Frequency], other: Velocity
    ) -> Trace[Acceleration]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Frequency], other: VelocitySquared
    ) -> Trace[SpecificPower]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Frequency], other: Volume
    ) -> Trace[VolumetricFlowRate]: ...
    @overload
    def __mul__(
        self: _TraceOperators[FrequencyDrift], other: Length
    ) -> Trace[Acceleration]: ...
    @overload
    def __mul__(
        self: _TraceOperators[FrequencyDrift], other: Proportion
    ) -> Trace[FrequencyDrift]: ...
    @overload
    def __mul__(
        self: _TraceOperators[FrequencyDrift], other: Time
    ) -> Trace[Frequency]: ...
    @overload
    def __mul__(
        self: _TraceOperators[FrequencySquared], other: Acceleration
    ) -> Trace[Snap]: ...
    @overload
    def __mul__(
        self: _TraceOperators[FrequencySquared], other: AngularDisplacement
    ) -> Trace[AngularAcceleration]: ...
    @overload
    def __mul__(
        self: _TraceOperators[FrequencySquared], other: AngularVelocity
    ) -> Trace[AngularJerk]: ...
    @overload
    def __mul__(
        self: _TraceOperators[FrequencySquared], other: FirstMomentOfMass
    ) -> Trace[Force]: ...
    @overload
    def __mul__(
        self: _TraceOperators[FrequencySquared], other: KinematicViscosity
    ) -> Trace[SpecificPower]: ...
    @overload
    def __mul__(
        self: _TraceOperators[FrequencySquared], other: Length
    ) -> Trace[Acceleration]: ...
    @overload
    def __mul__(
        self: _TraceOperators[FrequencySquared], other: Mass
    ) -> Trace[SurfaceTension]: ...
    @overload
    def __mul__(
        self: _TraceOperators[FrequencySquared], other: MassFlowRate
    ) -> Trace[HeatFlux]: ...
    @overload
    def __mul__(
        self: _TraceOperators[FrequencySquared], other: Proportion
    ) -> Trace[FrequencySquared]: ...
    @overload
    def __mul__(
        self: _TraceOperators[FrequencySquared], other: Time
    ) -> Trace[Frequency]: ...
    @overload
    def __mul__(
        self: _TraceOperators[FrequencySquared], other: TimeCubed
    ) -> Trace[Time]: ...
    @overload
    def __mul__(
        self: _TraceOperators[FrequencySquared], other: TimeFourthPower
    ) -> Trace[TimeSquared]: ...
    @overload
    def __mul__(
        self: _TraceOperators[FrequencySquared], other: Velocity
    ) -> Trace[Jerk]: ...
    @overload
    def __mul__(
        self: _TraceOperators[FuelConsumption], other: Length
    ) -> Trace[Volume]: ...
    @overload
    def __mul__(
        self: _TraceOperators[FuelConsumption], other: Proportion
    ) -> Trace[FuelConsumption]: ...
    @overload
    def __mul__(
        self: _TraceOperators[FuelEconomy], other: Proportion
    ) -> Trace[FuelEconomy]: ...
    @overload
    def __mul__(self: _TraceOperators[FuelEconomy], other: Volume) -> Trace[Length]: ...
    @overload
    def __mul__(
        self: _TraceOperators[HeatCapacity], other: EntitiesPerAmount
    ) -> Trace[MolarHeatCapacity]: ...
    @overload
    def __mul__(
        self: _TraceOperators[HeatCapacity], other: Frequency
    ) -> Trace[ThermalConductance]: ...
    @overload
    def __mul__(
        self: _TraceOperators[HeatCapacity], other: HeatingRate
    ) -> Trace[Power]: ...
    @overload
    def __mul__(
        self: _TraceOperators[HeatCapacity], other: Proportion
    ) -> Trace[HeatCapacity]: ...
    @overload
    def __mul__(
        self: _TraceOperators[HeatCapacity], other: TemperatureDelta
    ) -> Trace[Energy]: ...
    @overload
    def __mul__(
        self: _TraceOperators[HeatCapacity], other: TemperatureGradient
    ) -> Trace[Force]: ...
    @overload
    def __mul__(
        self: _TraceOperators[HeatCapacity], other: ThermalResistance
    ) -> Trace[Time]: ...
    @overload
    def __mul__(self: _TraceOperators[HeatFlux], other: Area) -> Trace[Power]: ...
    @overload
    def __mul__(
        self: _TraceOperators[HeatFlux], other: LuminousEfficacy
    ) -> Trace[Illuminance]: ...
    @overload
    def __mul__(
        self: _TraceOperators[HeatFlux], other: Proportion
    ) -> Trace[HeatFlux]: ...
    @overload
    def __mul__(
        self: _TraceOperators[HeatFlux], other: Resistance
    ) -> Trace[ElectricFieldStrengthSquared]: ...
    @overload
    def __mul__(self: _TraceOperators[HeatFlux], other: Time) -> Trace[Fluence]: ...
    @overload
    def __mul__(self: _TraceOperators[HeatFlux], other: TimeCubed) -> Trace[Mass]: ...
    @overload
    def __mul__(
        self: _TraceOperators[HeatFlux], other: TimeSquared
    ) -> Trace[MassFlowRate]: ...
    @overload
    def __mul__(
        self: _TraceOperators[HeatingRate], other: HeatCapacity
    ) -> Trace[Power]: ...
    @overload
    def __mul__(
        self: _TraceOperators[HeatingRate], other: Proportion
    ) -> Trace[HeatingRate]: ...
    @overload
    def __mul__(
        self: _TraceOperators[HeatingRate], other: ReciprocalTemperature
    ) -> Trace[Frequency]: ...
    @overload
    def __mul__(
        self: _TraceOperators[HeatingRate], other: SpecificHeatCapacity
    ) -> Trace[SpecificPower]: ...
    @overload
    def __mul__(
        self: _TraceOperators[HeatingRate], other: Time
    ) -> Trace[TemperatureDelta]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Illuminance], other: Area
    ) -> Trace[LuminousFlux]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Illuminance], other: Proportion
    ) -> Trace[Illuminance]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Illuminance], other: Time
    ) -> Trace[LuminousExposure]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Impedance], other: Proportion
    ) -> Trace[Impedance]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Impulse], other: Acceleration
    ) -> Trace[Power]: ...
    @overload
    def __mul__(self: _TraceOperators[Impulse], other: Frequency) -> Trace[Force]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Impulse], other: Proportion
    ) -> Trace[Impulse]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Impulse], other: ReciprocalArea
    ) -> Trace[DynamicViscosity]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Impulse], other: SpecificActivity
    ) -> Trace[Acceleration]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Impulse], other: Time
    ) -> Trace[FirstMomentOfMass]: ...
    @overload
    def __mul__(self: _TraceOperators[Impulse], other: Velocity) -> Trace[Energy]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Inductance], other: Capacitance
    ) -> Trace[TimeSquared]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Inductance], other: Conductance
    ) -> Trace[Time]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Inductance], other: Current
    ) -> Trace[MagneticFlux]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Inductance], other: CurrentDensity
    ) -> Trace[MagneticFluxDensity]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Inductance], other: CurrentSquared
    ) -> Trace[Energy]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Inductance], other: Frequency
    ) -> Trace[Resistance]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Inductance], other: Proportion
    ) -> Trace[Inductance]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Inductance], other: Velocity
    ) -> Trace[ElectricalResistivity]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Jerk], other: FirstMomentOfMass
    ) -> Trace[Power]: ...
    @overload
    def __mul__(self: _TraceOperators[Jerk], other: Frequency) -> Trace[Snap]: ...
    @overload
    def __mul__(self: _TraceOperators[Jerk], other: Length) -> Trace[SpecificPower]: ...
    @overload
    def __mul__(self: _TraceOperators[Jerk], other: Proportion) -> Trace[Jerk]: ...
    @overload
    def __mul__(self: _TraceOperators[Jerk], other: Time) -> Trace[Acceleration]: ...
    @overload
    def __mul__(self: _TraceOperators[Jerk], other: TimeCubed) -> Trace[Length]: ...
    @overload
    def __mul__(self: _TraceOperators[Jerk], other: TimeSquared) -> Trace[Velocity]: ...
    @overload
    def __mul__(
        self: _TraceOperators[KinematicViscosity], other: Density
    ) -> Trace[DynamicViscosity]: ...
    @overload
    def __mul__(
        self: _TraceOperators[KinematicViscosity], other: DynamicViscosity
    ) -> Trace[Force]: ...
    @overload
    def __mul__(
        self: _TraceOperators[KinematicViscosity], other: FrequencySquared
    ) -> Trace[SpecificPower]: ...
    @overload
    def __mul__(
        self: _TraceOperators[KinematicViscosity], other: Length
    ) -> Trace[VolumetricFlowRate]: ...
    @overload
    def __mul__(
        self: _TraceOperators[KinematicViscosity], other: LuminousExposure
    ) -> Trace[LuminousFlux]: ...
    @overload
    def __mul__(
        self: _TraceOperators[KinematicViscosity], other: MagneticFluxDensity
    ) -> Trace[Voltage]: ...
    @overload
    def __mul__(
        self: _TraceOperators[KinematicViscosity], other: MassFlowRate
    ) -> Trace[Energy]: ...
    @overload
    def __mul__(
        self: _TraceOperators[KinematicViscosity], other: Permeability
    ) -> Trace[ElectricalResistivity]: ...
    @overload
    def __mul__(
        self: _TraceOperators[KinematicViscosity], other: Proportion
    ) -> Trace[KinematicViscosity]: ...
    @overload
    def __mul__(
        self: _TraceOperators[KinematicViscosity], other: ReciprocalArea
    ) -> Trace[Frequency]: ...
    @overload
    def __mul__(
        self: _TraceOperators[KinematicViscosity], other: SurfaceActivity
    ) -> Trace[FrequencySquared]: ...
    @overload
    def __mul__(
        self: _TraceOperators[KinematicViscosity], other: SurfaceChargeDensity
    ) -> Trace[Current]: ...
    @overload
    def __mul__(
        self: _TraceOperators[KinematicViscosity], other: SurfaceTension
    ) -> Trace[Power]: ...
    @overload
    def __mul__(
        self: _TraceOperators[KinematicViscosity], other: Time
    ) -> Trace[Area]: ...
    @overload
    def __mul__(
        self: _TraceOperators[KinematicViscosity], other: VolumeChargeDensity
    ) -> Trace[MagneticFieldStrength]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Length], other: Acceleration
    ) -> Trace[SpecificEnergy]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Length], other: ActivityConcentration
    ) -> Trace[SurfaceActivity]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Length], other: AngularAcceleration
    ) -> Trace[Acceleration]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Length], other: AngularDisplacement
    ) -> Trace[Length]: ...
    @overload
    def __mul__(self: _TraceOperators[Length], other: AngularJerk) -> Trace[Jerk]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Length], other: AngularVelocity
    ) -> Trace[Velocity]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Length], other: AngularVelocitySquared
    ) -> Trace[Acceleration]: ...
    @overload
    def __mul__(self: _TraceOperators[Length], other: Area) -> Trace[Volume]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Length], other: CurrentDensity
    ) -> Trace[MagneticFieldStrength]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Length], other: DynamicViscosity
    ) -> Trace[MassFlowRate]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Length], other: ElectricFieldStrength
    ) -> Trace[Voltage]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Length], other: ElectricalConductivity
    ) -> Trace[Conductance]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Length], other: EnergyDensity
    ) -> Trace[SurfaceTension]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Length], other: FirstMomentOfMass
    ) -> Trace[MomentOfInertia]: ...
    @overload
    def __mul__(self: _TraceOperators[Length], other: Force) -> Trace[Energy]: ...
    @overload
    def __mul__(self: _TraceOperators[Length], other: Frequency) -> Trace[Velocity]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Length], other: FrequencyDrift
    ) -> Trace[Acceleration]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Length], other: FrequencySquared
    ) -> Trace[Acceleration]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Length], other: FuelConsumption
    ) -> Trace[Volume]: ...
    @overload
    def __mul__(self: _TraceOperators[Length], other: Jerk) -> Trace[SpecificPower]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Length], other: KinematicViscosity
    ) -> Trace[VolumetricFlowRate]: ...
    @overload
    def __mul__(self: _TraceOperators[Length], other: Length) -> Trace[Area]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Length], other: LinearChargeDensity
    ) -> Trace[Charge]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Length], other: MagneticFieldStrength
    ) -> Trace[Current]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Length], other: Mass
    ) -> Trace[FirstMomentOfMass]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Length], other: Permeability
    ) -> Trace[Inductance]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Length], other: Permittivity
    ) -> Trace[Capacitance]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Length], other: Pressure
    ) -> Trace[SurfaceTension]: ...
    @overload
    def __mul__(self: _TraceOperators[Length], other: Proportion) -> Trace[Length]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Length], other: Resistance
    ) -> Trace[ElectricalResistivity]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Length], other: ResistancePerLength
    ) -> Trace[Resistance]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Length], other: SurfaceChargeDensity
    ) -> Trace[LinearChargeDensity]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Length], other: SurfaceTension
    ) -> Trace[Force]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Length], other: TemperatureDelta
    ) -> Trace[LengthTemperature]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Length], other: TemperatureGradient
    ) -> Trace[TemperatureDelta]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Length], other: ThermalConductivity
    ) -> Trace[ThermalConductance]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Length], other: Velocity
    ) -> Trace[KinematicViscosity]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Length], other: VolumeChargeDensity
    ) -> Trace[SurfaceChargeDensity]: ...
    @overload
    def __mul__(
        self: _TraceOperators[LengthTemperature], other: Proportion
    ) -> Trace[LengthTemperature]: ...
    @overload
    def __mul__(
        self: _TraceOperators[LengthTemperature], other: ReciprocalArea
    ) -> Trace[TemperatureGradient]: ...
    @overload
    def __mul__(
        self: _TraceOperators[LengthTemperature], other: ReciprocalTemperature
    ) -> Trace[Length]: ...
    @overload
    def __mul__(
        self: _TraceOperators[LengthTemperature], other: ThermalConductivity
    ) -> Trace[Power]: ...
    @overload
    def __mul__(
        self: _TraceOperators[LinearChargeDensity], other: ElectricFieldStrength
    ) -> Trace[SurfaceTension]: ...
    @overload
    def __mul__(
        self: _TraceOperators[LinearChargeDensity], other: ElectricalResistivity
    ) -> Trace[MagneticFlux]: ...
    @overload
    def __mul__(
        self: _TraceOperators[LinearChargeDensity], other: Frequency
    ) -> Trace[MagneticFieldStrength]: ...
    @overload
    def __mul__(
        self: _TraceOperators[LinearChargeDensity], other: Length
    ) -> Trace[Charge]: ...
    @overload
    def __mul__(
        self: _TraceOperators[LinearChargeDensity], other: MagneticFluxDensity
    ) -> Trace[DynamicViscosity]: ...
    @overload
    def __mul__(
        self: _TraceOperators[LinearChargeDensity], other: Proportion
    ) -> Trace[LinearChargeDensity]: ...
    @overload
    def __mul__(
        self: _TraceOperators[LinearChargeDensity], other: ReciprocalArea
    ) -> Trace[VolumeChargeDensity]: ...
    @overload
    def __mul__(
        self: _TraceOperators[LinearChargeDensity], other: ResistancePerLength
    ) -> Trace[MagneticFluxDensity]: ...
    @overload
    def __mul__(
        self: _TraceOperators[LinearChargeDensity], other: Velocity
    ) -> Trace[Current]: ...
    @overload
    def __mul__(
        self: _TraceOperators[LinearChargeDensity], other: Voltage
    ) -> Trace[Force]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Luminance], other: Area
    ) -> Trace[LuminousIntensity]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Luminance], other: Proportion
    ) -> Trace[Luminance]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Luminance], other: SolidAngle
    ) -> Trace[Illuminance]: ...
    @overload
    def __mul__(
        self: _TraceOperators[LuminousEfficacy], other: Energy
    ) -> Trace[LuminousEnergy]: ...
    @overload
    def __mul__(
        self: _TraceOperators[LuminousEfficacy], other: HeatFlux
    ) -> Trace[Illuminance]: ...
    @overload
    def __mul__(
        self: _TraceOperators[LuminousEfficacy], other: Power
    ) -> Trace[LuminousFlux]: ...
    @overload
    def __mul__(
        self: _TraceOperators[LuminousEfficacy], other: Proportion
    ) -> Trace[LuminousEfficacy]: ...
    @overload
    def __mul__(
        self: _TraceOperators[LuminousEfficacy], other: SurfaceTension
    ) -> Trace[LuminousExposure]: ...
    @overload
    def __mul__(
        self: _TraceOperators[LuminousEnergy], other: Frequency
    ) -> Trace[LuminousFlux]: ...
    @overload
    def __mul__(
        self: _TraceOperators[LuminousEnergy], other: Proportion
    ) -> Trace[LuminousEnergy]: ...
    @overload
    def __mul__(
        self: _TraceOperators[LuminousEnergy], other: ReciprocalArea
    ) -> Trace[LuminousExposure]: ...
    @overload
    def __mul__(
        self: _TraceOperators[LuminousEnergy], other: SurfaceActivity
    ) -> Trace[Illuminance]: ...
    @overload
    def __mul__(
        self: _TraceOperators[LuminousExposure], other: Area
    ) -> Trace[LuminousEnergy]: ...
    @overload
    def __mul__(
        self: _TraceOperators[LuminousExposure], other: Frequency
    ) -> Trace[Illuminance]: ...
    @overload
    def __mul__(
        self: _TraceOperators[LuminousExposure], other: KinematicViscosity
    ) -> Trace[LuminousFlux]: ...
    @overload
    def __mul__(
        self: _TraceOperators[LuminousExposure], other: Proportion
    ) -> Trace[LuminousExposure]: ...
    @overload
    def __mul__(
        self: _TraceOperators[LuminousFlux], other: Proportion
    ) -> Trace[LuminousFlux]: ...
    @overload
    def __mul__(
        self: _TraceOperators[LuminousFlux], other: ReciprocalArea
    ) -> Trace[Illuminance]: ...
    @overload
    def __mul__(
        self: _TraceOperators[LuminousFlux], other: Time
    ) -> Trace[LuminousEnergy]: ...
    @overload
    def __mul__(
        self: _TraceOperators[LuminousIntensity], other: Proportion
    ) -> Trace[LuminousIntensity]: ...
    @overload
    def __mul__(
        self: _TraceOperators[LuminousIntensity], other: ReciprocalArea
    ) -> Trace[Luminance]: ...
    @overload
    def __mul__(
        self: _TraceOperators[LuminousIntensity], other: SolidAngle
    ) -> Trace[LuminousFlux]: ...
    @overload
    def __mul__(
        self: _TraceOperators[MagneticFieldStrength], other: ElectricFieldStrength
    ) -> Trace[HeatFlux]: ...
    @overload
    def __mul__(
        self: _TraceOperators[MagneticFieldStrength], other: ElectricalResistivity
    ) -> Trace[Voltage]: ...
    @overload
    def __mul__(
        self: _TraceOperators[MagneticFieldStrength], other: Length
    ) -> Trace[Current]: ...
    @overload
    def __mul__(
        self: _TraceOperators[MagneticFieldStrength], other: MagneticFlux
    ) -> Trace[Force]: ...
    @overload
    def __mul__(
        self: _TraceOperators[MagneticFieldStrength], other: MagneticFluxDensity
    ) -> Trace[EnergyDensity]: ...
    @overload
    def __mul__(
        self: _TraceOperators[MagneticFieldStrength], other: Permeability
    ) -> Trace[MagneticFluxDensity]: ...
    @overload
    def __mul__(
        self: _TraceOperators[MagneticFieldStrength], other: Proportion
    ) -> Trace[MagneticFieldStrength]: ...
    @overload
    def __mul__(
        self: _TraceOperators[MagneticFieldStrength], other: Resistance
    ) -> Trace[ElectricFieldStrength]: ...
    @overload
    def __mul__(
        self: _TraceOperators[MagneticFieldStrength], other: Time
    ) -> Trace[LinearChargeDensity]: ...
    @overload
    def __mul__(
        self: _TraceOperators[MagneticFlux], other: Conductance
    ) -> Trace[Charge]: ...
    @overload
    def __mul__(
        self: _TraceOperators[MagneticFlux], other: Current
    ) -> Trace[Energy]: ...
    @overload
    def __mul__(
        self: _TraceOperators[MagneticFlux], other: CurrentDensity
    ) -> Trace[SurfaceTension]: ...
    @overload
    def __mul__(
        self: _TraceOperators[MagneticFlux], other: ElectricalConductivity
    ) -> Trace[LinearChargeDensity]: ...
    @overload
    def __mul__(
        self: _TraceOperators[MagneticFlux], other: Frequency
    ) -> Trace[Voltage]: ...
    @overload
    def __mul__(
        self: _TraceOperators[MagneticFlux], other: MagneticFieldStrength
    ) -> Trace[Force]: ...
    @overload
    def __mul__(
        self: _TraceOperators[MagneticFlux], other: Proportion
    ) -> Trace[MagneticFlux]: ...
    @overload
    def __mul__(
        self: _TraceOperators[MagneticFlux], other: ReciprocalArea
    ) -> Trace[MagneticFluxDensity]: ...
    @overload
    def __mul__(
        self: _TraceOperators[MagneticFlux], other: SpecificCharge
    ) -> Trace[KinematicViscosity]: ...
    @overload
    def __mul__(
        self: _TraceOperators[MagneticFlux], other: SurfaceChargeDensity
    ) -> Trace[MassFlowRate]: ...
    @overload
    def __mul__(
        self: _TraceOperators[MagneticFlux], other: VolumeChargeDensity
    ) -> Trace[DynamicViscosity]: ...
    @overload
    def __mul__(
        self: _TraceOperators[MagneticFluxDensity], other: Area
    ) -> Trace[MagneticFlux]: ...
    @overload
    def __mul__(
        self: _TraceOperators[MagneticFluxDensity], other: Charge
    ) -> Trace[MassFlowRate]: ...
    @overload
    def __mul__(
        self: _TraceOperators[MagneticFluxDensity], other: Conductance
    ) -> Trace[SurfaceChargeDensity]: ...
    @overload
    def __mul__(
        self: _TraceOperators[MagneticFluxDensity], other: Current
    ) -> Trace[SurfaceTension]: ...
    @overload
    def __mul__(
        self: _TraceOperators[MagneticFluxDensity], other: ElectricalConductivity
    ) -> Trace[VolumeChargeDensity]: ...
    @overload
    def __mul__(
        self: _TraceOperators[MagneticFluxDensity], other: KinematicViscosity
    ) -> Trace[Voltage]: ...
    @overload
    def __mul__(
        self: _TraceOperators[MagneticFluxDensity], other: LinearChargeDensity
    ) -> Trace[DynamicViscosity]: ...
    @overload
    def __mul__(
        self: _TraceOperators[MagneticFluxDensity], other: MagneticFieldStrength
    ) -> Trace[EnergyDensity]: ...
    @overload
    def __mul__(
        self: _TraceOperators[MagneticFluxDensity], other: Proportion
    ) -> Trace[MagneticFluxDensity]: ...
    @overload
    def __mul__(
        self: _TraceOperators[MagneticFluxDensity], other: SpecificCharge
    ) -> Trace[Frequency]: ...
    @overload
    def __mul__(
        self: _TraceOperators[MagneticFluxDensity], other: SpecificCurrent
    ) -> Trace[FrequencySquared]: ...
    @overload
    def __mul__(
        self: _TraceOperators[MagneticFluxDensity], other: Velocity
    ) -> Trace[ElectricFieldStrength]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Magnetization], other: Proportion
    ) -> Trace[Magnetization]: ...
    @overload
    def __mul__(self: _TraceOperators[Mass], other: Acceleration) -> Trace[Force]: ...
    @overload
    def __mul__(self: _TraceOperators[Mass], other: Area) -> Trace[MomentOfInertia]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Mass], other: EntitiesPerAmount
    ) -> Trace[MolarMass]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Mass], other: Frequency
    ) -> Trace[MassFlowRate]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Mass], other: FrequencySquared
    ) -> Trace[SurfaceTension]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Mass], other: Length
    ) -> Trace[FirstMomentOfMass]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Mass], other: Molality
    ) -> Trace[AmountOfSubstance]: ...
    @overload
    def __mul__(self: _TraceOperators[Mass], other: Proportion) -> Trace[Mass]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Mass], other: SpecificActivity
    ) -> Trace[Activity]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Mass], other: SpecificCharge
    ) -> Trace[Charge]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Mass], other: SpecificCurrent
    ) -> Trace[Current]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Mass], other: SpecificEnergy
    ) -> Trace[Energy]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Mass], other: SpecificEntropy
    ) -> Trace[Entropy]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Mass], other: SpecificHeatCapacity
    ) -> Trace[HeatCapacity]: ...
    @overload
    def __mul__(self: _TraceOperators[Mass], other: SpecificPower) -> Trace[Power]: ...
    @overload
    def __mul__(self: _TraceOperators[Mass], other: Velocity) -> Trace[Momentum]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Mass], other: VelocitySquared
    ) -> Trace[Energy]: ...
    @overload
    def __mul__(
        self: _TraceOperators[MassFlowRate], other: Frequency
    ) -> Trace[SurfaceTension]: ...
    @overload
    def __mul__(
        self: _TraceOperators[MassFlowRate], other: FrequencySquared
    ) -> Trace[HeatFlux]: ...
    @overload
    def __mul__(
        self: _TraceOperators[MassFlowRate], other: KinematicViscosity
    ) -> Trace[Energy]: ...
    @overload
    def __mul__(
        self: _TraceOperators[MassFlowRate], other: Molality
    ) -> Trace[MolarFlowRate]: ...
    @overload
    def __mul__(
        self: _TraceOperators[MassFlowRate], other: Proportion
    ) -> Trace[MassFlowRate]: ...
    @overload
    def __mul__(
        self: _TraceOperators[MassFlowRate], other: SpecificActivity
    ) -> Trace[FrequencySquared]: ...
    @overload
    def __mul__(
        self: _TraceOperators[MassFlowRate], other: SpecificCharge
    ) -> Trace[Current]: ...
    @overload
    def __mul__(
        self: _TraceOperators[MassFlowRate], other: SpecificEnergy
    ) -> Trace[Power]: ...
    @overload
    def __mul__(
        self: _TraceOperators[MassFlowRate], other: SpecificHeatCapacity
    ) -> Trace[ThermalConductance]: ...
    @overload
    def __mul__(self: _TraceOperators[MassFlowRate], other: Time) -> Trace[Mass]: ...
    @overload
    def __mul__(
        self: _TraceOperators[MassFlowRate], other: Velocity
    ) -> Trace[Force]: ...
    @overload
    def __mul__(
        self: _TraceOperators[MassFlowRate], other: VelocitySquared
    ) -> Trace[Power]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Molality], other: Density
    ) -> Trace[MolarConcentration]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Molality], other: Mass
    ) -> Trace[AmountOfSubstance]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Molality], other: MassFlowRate
    ) -> Trace[MolarFlowRate]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Molality], other: MolarCharge
    ) -> Trace[SpecificCharge]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Molality], other: MolarHeatCapacity
    ) -> Trace[SpecificHeatCapacity]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Molality], other: Proportion
    ) -> Trace[Molality]: ...
    @overload
    def __mul__(
        self: _TraceOperators[MolarCharge], other: AmountOfSubstance
    ) -> Trace[Charge]: ...
    @overload
    def __mul__(
        self: _TraceOperators[MolarCharge], other: Molality
    ) -> Trace[SpecificCharge]: ...
    @overload
    def __mul__(
        self: _TraceOperators[MolarCharge], other: MolarConcentration
    ) -> Trace[VolumeChargeDensity]: ...
    @overload
    def __mul__(
        self: _TraceOperators[MolarCharge], other: MolarFlowRate
    ) -> Trace[Current]: ...
    @overload
    def __mul__(
        self: _TraceOperators[MolarCharge], other: Proportion
    ) -> Trace[MolarCharge]: ...
    @overload
    def __mul__(
        self: _TraceOperators[MolarCharge], other: Voltage
    ) -> Trace[MolarEnergy]: ...
    @overload
    def __mul__(
        self: _TraceOperators[MolarConcentration], other: MolarCharge
    ) -> Trace[VolumeChargeDensity]: ...
    @overload
    def __mul__(
        self: _TraceOperators[MolarConcentration], other: MolarMass
    ) -> Trace[Density]: ...
    @overload
    def __mul__(
        self: _TraceOperators[MolarConcentration], other: Proportion
    ) -> Trace[MolarConcentration]: ...
    @overload
    def __mul__(
        self: _TraceOperators[MolarConcentration], other: Volume
    ) -> Trace[AmountOfSubstance]: ...
    @overload
    def __mul__(
        self: _TraceOperators[MolarConcentration], other: VolumetricFlowRate
    ) -> Trace[MolarFlowRate]: ...
    @overload
    def __mul__(
        self: _TraceOperators[MolarEnergy], other: AmountOfSubstance
    ) -> Trace[Energy]: ...
    @overload
    def __mul__(
        self: _TraceOperators[MolarEnergy], other: MolarFlowRate
    ) -> Trace[Power]: ...
    @overload
    def __mul__(
        self: _TraceOperators[MolarEnergy], other: Proportion
    ) -> Trace[MolarEnergy]: ...
    @overload
    def __mul__(
        self: _TraceOperators[MolarEnergy], other: ReciprocalTemperature
    ) -> Trace[MolarHeatCapacity]: ...
    @overload
    def __mul__(
        self: _TraceOperators[MolarEntropy], other: AmountOfSubstance
    ) -> Trace[Entropy]: ...
    @overload
    def __mul__(
        self: _TraceOperators[MolarEntropy], other: Proportion
    ) -> Trace[MolarEntropy]: ...
    @overload
    def __mul__(
        self: _TraceOperators[MolarFlowRate], other: EntitiesPerAmount
    ) -> Trace[Frequency]: ...
    @overload
    def __mul__(
        self: _TraceOperators[MolarFlowRate], other: MolarCharge
    ) -> Trace[Current]: ...
    @overload
    def __mul__(
        self: _TraceOperators[MolarFlowRate], other: MolarEnergy
    ) -> Trace[Power]: ...
    @overload
    def __mul__(
        self: _TraceOperators[MolarFlowRate], other: MolarHeatCapacity
    ) -> Trace[ThermalConductance]: ...
    @overload
    def __mul__(
        self: _TraceOperators[MolarFlowRate], other: MolarMass
    ) -> Trace[MassFlowRate]: ...
    @overload
    def __mul__(
        self: _TraceOperators[MolarFlowRate], other: MolarVolume
    ) -> Trace[VolumetricFlowRate]: ...
    @overload
    def __mul__(
        self: _TraceOperators[MolarFlowRate], other: Proportion
    ) -> Trace[MolarFlowRate]: ...
    @overload
    def __mul__(
        self: _TraceOperators[MolarFlowRate], other: Time
    ) -> Trace[AmountOfSubstance]: ...
    @overload
    def __mul__(
        self: _TraceOperators[MolarHeatCapacity], other: AmountOfSubstance
    ) -> Trace[HeatCapacity]: ...
    @overload
    def __mul__(
        self: _TraceOperators[MolarHeatCapacity], other: Molality
    ) -> Trace[SpecificHeatCapacity]: ...
    @overload
    def __mul__(
        self: _TraceOperators[MolarHeatCapacity], other: MolarFlowRate
    ) -> Trace[ThermalConductance]: ...
    @overload
    def __mul__(
        self: _TraceOperators[MolarHeatCapacity], other: Proportion
    ) -> Trace[MolarHeatCapacity]: ...
    @overload
    def __mul__(
        self: _TraceOperators[MolarHeatCapacity], other: TemperatureDelta
    ) -> Trace[MolarEnergy]: ...
    @overload
    def __mul__(
        self: _TraceOperators[MolarMass], other: AmountOfSubstance
    ) -> Trace[Mass]: ...
    @overload
    def __mul__(
        self: _TraceOperators[MolarMass], other: MolarConcentration
    ) -> Trace[Density]: ...
    @overload
    def __mul__(
        self: _TraceOperators[MolarMass], other: MolarFlowRate
    ) -> Trace[MassFlowRate]: ...
    @overload
    def __mul__(
        self: _TraceOperators[MolarMass], other: Proportion
    ) -> Trace[MolarMass]: ...
    @overload
    def __mul__(
        self: _TraceOperators[MolarMass], other: SpecificCharge
    ) -> Trace[MolarCharge]: ...
    @overload
    def __mul__(
        self: _TraceOperators[MolarMass], other: SpecificEnergy
    ) -> Trace[MolarEnergy]: ...
    @overload
    def __mul__(
        self: _TraceOperators[MolarMass], other: SpecificHeatCapacity
    ) -> Trace[MolarHeatCapacity]: ...
    @overload
    def __mul__(
        self: _TraceOperators[MolarMass], other: VelocitySquared
    ) -> Trace[MolarEnergy]: ...
    @overload
    def __mul__(
        self: _TraceOperators[MolarVolume], other: AmountOfSubstance
    ) -> Trace[Volume]: ...
    @overload
    def __mul__(
        self: _TraceOperators[MolarVolume], other: Density
    ) -> Trace[MolarMass]: ...
    @overload
    def __mul__(
        self: _TraceOperators[MolarVolume], other: EnergyDensity
    ) -> Trace[MolarEnergy]: ...
    @overload
    def __mul__(
        self: _TraceOperators[MolarVolume], other: MolarFlowRate
    ) -> Trace[VolumetricFlowRate]: ...
    @overload
    def __mul__(
        self: _TraceOperators[MolarVolume], other: Pressure
    ) -> Trace[MolarEnergy]: ...
    @overload
    def __mul__(
        self: _TraceOperators[MolarVolume], other: Proportion
    ) -> Trace[MolarVolume]: ...
    @overload
    def __mul__(
        self: _TraceOperators[MolarVolume], other: VolumeChargeDensity
    ) -> Trace[MolarCharge]: ...
    @overload
    def __mul__(
        self: _TraceOperators[MomentOfInertia], other: AngularAcceleration
    ) -> Trace[Torque]: ...
    @overload
    def __mul__(
        self: _TraceOperators[MomentOfInertia], other: AngularVelocity
    ) -> Trace[AngularMomentum]: ...
    @overload
    def __mul__(
        self: _TraceOperators[MomentOfInertia], other: AngularVelocitySquared
    ) -> Trace[Energy]: ...
    @overload
    def __mul__(
        self: _TraceOperators[MomentOfInertia], other: Proportion
    ) -> Trace[MomentOfInertia]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Momentum], other: Acceleration
    ) -> Trace[Power]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Momentum], other: AngularVelocity
    ) -> Trace[Force]: ...
    @overload
    def __mul__(self: _TraceOperators[Momentum], other: Frequency) -> Trace[Force]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Momentum], other: Proportion
    ) -> Trace[Momentum]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Momentum], other: ReciprocalArea
    ) -> Trace[DynamicViscosity]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Momentum], other: SpecificActivity
    ) -> Trace[Acceleration]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Momentum], other: Time
    ) -> Trace[FirstMomentOfMass]: ...
    @overload
    def __mul__(self: _TraceOperators[Momentum], other: Velocity) -> Trace[Energy]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Permeability], other: CurrentSquared
    ) -> Trace[Force]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Permeability], other: Frequency
    ) -> Trace[ResistancePerLength]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Permeability], other: KinematicViscosity
    ) -> Trace[ElectricalResistivity]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Permeability], other: Length
    ) -> Trace[Inductance]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Permeability], other: MagneticFieldStrength
    ) -> Trace[MagneticFluxDensity]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Permeability], other: Proportion
    ) -> Trace[Permeability]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Permeability], other: Velocity
    ) -> Trace[Resistance]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Permittivity], other: ElectricFieldStrength
    ) -> Trace[ElectricFluxDensity]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Permittivity], other: ElectricFieldStrengthSquared
    ) -> Trace[EnergyDensity]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Permittivity], other: ElectricalResistivity
    ) -> Trace[Time]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Permittivity], other: Frequency
    ) -> Trace[ElectricalConductivity]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Permittivity], other: Length
    ) -> Trace[Capacitance]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Permittivity], other: Proportion
    ) -> Trace[Permittivity]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Permittivity], other: Velocity
    ) -> Trace[Conductance]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Permittivity], other: Voltage
    ) -> Trace[LinearChargeDensity]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Permittivity], other: VoltageSquared
    ) -> Trace[Force]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Power], other: Conductance
    ) -> Trace[CurrentSquared]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Power], other: LuminousEfficacy
    ) -> Trace[LuminousFlux]: ...
    @overload
    def __mul__(self: _TraceOperators[Power], other: Proportion) -> Trace[Power]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Power], other: ReciprocalArea
    ) -> Trace[HeatFlux]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Power], other: ReciprocalTemperature
    ) -> Trace[ThermalConductance]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Power], other: Resistance
    ) -> Trace[VoltageSquared]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Power], other: ThermalResistance
    ) -> Trace[TemperatureDelta]: ...
    @overload
    def __mul__(self: _TraceOperators[Power], other: Time) -> Trace[Energy]: ...
    @overload
    def __mul__(self: _TraceOperators[Pressure], other: Area) -> Trace[Force]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Pressure], other: Length
    ) -> Trace[SurfaceTension]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Pressure], other: MolarVolume
    ) -> Trace[MolarEnergy]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Pressure], other: Proportion
    ) -> Trace[Pressure]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Pressure], other: Time
    ) -> Trace[DynamicViscosity]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Pressure], other: Velocity
    ) -> Trace[HeatFlux]: ...
    @overload
    def __mul__(self: _TraceOperators[Pressure], other: Volume) -> Trace[Energy]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Pressure], other: VolumetricFlowRate
    ) -> Trace[Power]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Proportion], other: AbsorbedDose
    ) -> Trace[AbsorbedDose]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Proportion], other: AbsorbedDoseRate
    ) -> Trace[AbsorbedDoseRate]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Proportion], other: Acceleration
    ) -> Trace[Acceleration]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Proportion], other: Activity
    ) -> Trace[Activity]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Proportion], other: ActivityConcentration
    ) -> Trace[ActivityConcentration]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Proportion], other: AmountOfSubstance
    ) -> Trace[AmountOfSubstance]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Proportion], other: AngularAcceleration
    ) -> Trace[AngularAcceleration]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Proportion], other: AngularDisplacement
    ) -> Trace[AngularDisplacement]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Proportion], other: AngularJerk
    ) -> Trace[AngularJerk]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Proportion], other: AngularMomentum
    ) -> Trace[AngularMomentum]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Proportion], other: AngularVelocity
    ) -> Trace[AngularVelocity]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Proportion], other: AngularVelocitySquared
    ) -> Trace[AngularVelocitySquared]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Proportion], other: ApparentPower
    ) -> Trace[ApparentPower]: ...
    @overload
    def __mul__(self: _TraceOperators[Proportion], other: Area) -> Trace[Area]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Proportion], other: BaudRate
    ) -> Trace[BaudRate]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Proportion], other: Capacitance
    ) -> Trace[Capacitance]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Proportion], other: CatalyticActivity
    ) -> Trace[CatalyticActivity]: ...
    @overload
    def __mul__(self: _TraceOperators[Proportion], other: Charge) -> Trace[Charge]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Proportion], other: Conductance
    ) -> Trace[Conductance]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Proportion], other: Current
    ) -> Trace[Current]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Proportion], other: CurrentDensity
    ) -> Trace[CurrentDensity]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Proportion], other: CurrentSquared
    ) -> Trace[CurrentSquared]: ...
    @overload
    def __mul__(self: _TraceOperators[Proportion], other: Data) -> Trace[Data]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Proportion], other: DataRate
    ) -> Trace[DataRate]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Proportion], other: Density
    ) -> Trace[Density]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Proportion], other: DynamicViscosity
    ) -> Trace[DynamicViscosity]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Proportion], other: ElectricFieldStrength
    ) -> Trace[ElectricFieldStrength]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Proportion], other: ElectricFieldStrengthSquared
    ) -> Trace[ElectricFieldStrengthSquared]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Proportion], other: ElectricFluxDensity
    ) -> Trace[ElectricFluxDensity]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Proportion], other: ElectricalConductivity
    ) -> Trace[ElectricalConductivity]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Proportion], other: ElectricalResistivity
    ) -> Trace[ElectricalResistivity]: ...
    @overload
    def __mul__(self: _TraceOperators[Proportion], other: Energy) -> Trace[Energy]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Proportion], other: EnergyDensity
    ) -> Trace[EnergyDensity]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Proportion], other: EntitiesPerAmount
    ) -> Trace[EntitiesPerAmount]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Proportion], other: Entropy
    ) -> Trace[Entropy]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Proportion], other: EquivalentDose
    ) -> Trace[EquivalentDose]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Proportion], other: EquivalentDoseRate
    ) -> Trace[EquivalentDoseRate]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Proportion], other: Exposure
    ) -> Trace[Exposure]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Proportion], other: ExposureRate
    ) -> Trace[ExposureRate]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Proportion], other: FirstMomentOfMass
    ) -> Trace[FirstMomentOfMass]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Proportion], other: Fluence
    ) -> Trace[Fluence]: ...
    @overload
    def __mul__(self: _TraceOperators[Proportion], other: Force) -> Trace[Force]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Proportion], other: Frequency
    ) -> Trace[Frequency]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Proportion], other: FrequencyDrift
    ) -> Trace[FrequencyDrift]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Proportion], other: FrequencySquared
    ) -> Trace[FrequencySquared]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Proportion], other: FuelConsumption
    ) -> Trace[FuelConsumption]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Proportion], other: FuelEconomy
    ) -> Trace[FuelEconomy]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Proportion], other: HeatCapacity
    ) -> Trace[HeatCapacity]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Proportion], other: HeatFlux
    ) -> Trace[HeatFlux]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Proportion], other: HeatingRate
    ) -> Trace[HeatingRate]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Proportion], other: Illuminance
    ) -> Trace[Illuminance]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Proportion], other: Impedance
    ) -> Trace[Impedance]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Proportion], other: Impulse
    ) -> Trace[Impulse]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Proportion], other: Inductance
    ) -> Trace[Inductance]: ...
    @overload
    def __mul__(self: _TraceOperators[Proportion], other: Jerk) -> Trace[Jerk]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Proportion], other: KinematicViscosity
    ) -> Trace[KinematicViscosity]: ...
    @overload
    def __mul__(self: _TraceOperators[Proportion], other: Length) -> Trace[Length]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Proportion], other: LengthTemperature
    ) -> Trace[LengthTemperature]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Proportion], other: LinearChargeDensity
    ) -> Trace[LinearChargeDensity]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Proportion], other: Luminance
    ) -> Trace[Luminance]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Proportion], other: LuminousEfficacy
    ) -> Trace[LuminousEfficacy]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Proportion], other: LuminousEnergy
    ) -> Trace[LuminousEnergy]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Proportion], other: LuminousExposure
    ) -> Trace[LuminousExposure]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Proportion], other: LuminousFlux
    ) -> Trace[LuminousFlux]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Proportion], other: LuminousIntensity
    ) -> Trace[LuminousIntensity]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Proportion], other: MagneticFieldStrength
    ) -> Trace[MagneticFieldStrength]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Proportion], other: MagneticFlux
    ) -> Trace[MagneticFlux]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Proportion], other: MagneticFluxDensity
    ) -> Trace[MagneticFluxDensity]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Proportion], other: Magnetization
    ) -> Trace[Magnetization]: ...
    @overload
    def __mul__(self: _TraceOperators[Proportion], other: Mass) -> Trace[Mass]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Proportion], other: MassFlowRate
    ) -> Trace[MassFlowRate]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Proportion], other: Molality
    ) -> Trace[Molality]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Proportion], other: MolarCharge
    ) -> Trace[MolarCharge]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Proportion], other: MolarConcentration
    ) -> Trace[MolarConcentration]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Proportion], other: MolarEnergy
    ) -> Trace[MolarEnergy]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Proportion], other: MolarEntropy
    ) -> Trace[MolarEntropy]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Proportion], other: MolarFlowRate
    ) -> Trace[MolarFlowRate]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Proportion], other: MolarHeatCapacity
    ) -> Trace[MolarHeatCapacity]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Proportion], other: MolarMass
    ) -> Trace[MolarMass]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Proportion], other: MolarVolume
    ) -> Trace[MolarVolume]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Proportion], other: MomentOfInertia
    ) -> Trace[MomentOfInertia]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Proportion], other: Momentum
    ) -> Trace[Momentum]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Proportion], other: Permeability
    ) -> Trace[Permeability]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Proportion], other: Permittivity
    ) -> Trace[Permittivity]: ...
    @overload
    def __mul__(self: _TraceOperators[Proportion], other: Power) -> Trace[Power]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Proportion], other: Pressure
    ) -> Trace[Pressure]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Proportion], other: Proportion
    ) -> Trace[Proportion]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Proportion], other: Reactance
    ) -> Trace[Reactance]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Proportion], other: ReactivePower
    ) -> Trace[ReactivePower]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Proportion], other: ReciprocalArea
    ) -> Trace[ReciprocalArea]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Proportion], other: ReciprocalTemperature
    ) -> Trace[ReciprocalTemperature]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Proportion], other: Resistance
    ) -> Trace[Resistance]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Proportion], other: ResistancePerLength
    ) -> Trace[ResistancePerLength]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Proportion], other: SampleRate
    ) -> Trace[SampleRate]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Proportion], other: SamplingPeriod
    ) -> Trace[SamplingPeriod]: ...
    @overload
    def __mul__(self: _TraceOperators[Proportion], other: Snap) -> Trace[Snap]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Proportion], other: SolidAngle
    ) -> Trace[SolidAngle]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Proportion], other: SpecificActivity
    ) -> Trace[SpecificActivity]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Proportion], other: SpecificCharge
    ) -> Trace[SpecificCharge]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Proportion], other: SpecificCurrent
    ) -> Trace[SpecificCurrent]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Proportion], other: SpecificEnergy
    ) -> Trace[SpecificEnergy]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Proportion], other: SpecificEntropy
    ) -> Trace[SpecificEntropy]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Proportion], other: SpecificHeatCapacity
    ) -> Trace[SpecificHeatCapacity]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Proportion], other: SpecificPower
    ) -> Trace[SpecificPower]: ...
    @overload
    def __mul__(self: _TraceOperators[Proportion], other: Stress) -> Trace[Stress]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Proportion], other: SurfaceActivity
    ) -> Trace[SurfaceActivity]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Proportion], other: SurfaceChargeDensity
    ) -> Trace[SurfaceChargeDensity]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Proportion], other: SurfaceTension
    ) -> Trace[SurfaceTension]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Proportion], other: TemperatureDelta
    ) -> Trace[TemperatureDelta]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Proportion], other: TemperatureGradient
    ) -> Trace[TemperatureGradient]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Proportion], other: ThermalConductance
    ) -> Trace[ThermalConductance]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Proportion], other: ThermalConductivity
    ) -> Trace[ThermalConductivity]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Proportion], other: ThermalResistance
    ) -> Trace[ThermalResistance]: ...
    @overload
    def __mul__(self: _TraceOperators[Proportion], other: Time) -> Trace[Time]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Proportion], other: TimeCubed
    ) -> Trace[TimeCubed]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Proportion], other: TimeFourthPower
    ) -> Trace[TimeFourthPower]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Proportion], other: TimeSquared
    ) -> Trace[TimeSquared]: ...
    @overload
    def __mul__(self: _TraceOperators[Proportion], other: Torque) -> Trace[Torque]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Proportion], other: Velocity
    ) -> Trace[Velocity]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Proportion], other: VelocitySquared
    ) -> Trace[VelocitySquared]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Proportion], other: Voltage
    ) -> Trace[Voltage]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Proportion], other: VoltageSquared
    ) -> Trace[VoltageSquared]: ...
    @overload
    def __mul__(self: _TraceOperators[Proportion], other: Volume) -> Trace[Volume]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Proportion], other: VolumeChargeDensity
    ) -> Trace[VolumeChargeDensity]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Proportion], other: VolumetricFlowRate
    ) -> Trace[VolumetricFlowRate]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Reactance], other: Proportion
    ) -> Trace[Reactance]: ...
    @overload
    def __mul__(
        self: _TraceOperators[ReactivePower], other: Proportion
    ) -> Trace[ReactivePower]: ...
    @overload
    def __mul__(
        self: _TraceOperators[ReciprocalArea], other: Charge
    ) -> Trace[SurfaceChargeDensity]: ...
    @overload
    def __mul__(
        self: _TraceOperators[ReciprocalArea], other: Current
    ) -> Trace[CurrentDensity]: ...
    @overload
    def __mul__(
        self: _TraceOperators[ReciprocalArea], other: ElectricalResistivity
    ) -> Trace[ResistancePerLength]: ...
    @overload
    def __mul__(
        self: _TraceOperators[ReciprocalArea], other: Energy
    ) -> Trace[SurfaceTension]: ...
    @overload
    def __mul__(
        self: _TraceOperators[ReciprocalArea], other: Frequency
    ) -> Trace[SurfaceActivity]: ...
    @overload
    def __mul__(
        self: _TraceOperators[ReciprocalArea], other: Impulse
    ) -> Trace[DynamicViscosity]: ...
    @overload
    def __mul__(
        self: _TraceOperators[ReciprocalArea], other: KinematicViscosity
    ) -> Trace[Frequency]: ...
    @overload
    def __mul__(
        self: _TraceOperators[ReciprocalArea], other: LengthTemperature
    ) -> Trace[TemperatureGradient]: ...
    @overload
    def __mul__(
        self: _TraceOperators[ReciprocalArea], other: LinearChargeDensity
    ) -> Trace[VolumeChargeDensity]: ...
    @overload
    def __mul__(
        self: _TraceOperators[ReciprocalArea], other: LuminousEnergy
    ) -> Trace[LuminousExposure]: ...
    @overload
    def __mul__(
        self: _TraceOperators[ReciprocalArea], other: LuminousFlux
    ) -> Trace[Illuminance]: ...
    @overload
    def __mul__(
        self: _TraceOperators[ReciprocalArea], other: LuminousIntensity
    ) -> Trace[Luminance]: ...
    @overload
    def __mul__(
        self: _TraceOperators[ReciprocalArea], other: MagneticFlux
    ) -> Trace[MagneticFluxDensity]: ...
    @overload
    def __mul__(
        self: _TraceOperators[ReciprocalArea], other: Momentum
    ) -> Trace[DynamicViscosity]: ...
    @overload
    def __mul__(
        self: _TraceOperators[ReciprocalArea], other: Power
    ) -> Trace[HeatFlux]: ...
    @overload
    def __mul__(
        self: _TraceOperators[ReciprocalArea], other: Proportion
    ) -> Trace[ReciprocalArea]: ...
    @overload
    def __mul__(
        self: _TraceOperators[ReciprocalArea], other: SpecificEnergy
    ) -> Trace[FrequencySquared]: ...
    @overload
    def __mul__(
        self: _TraceOperators[ReciprocalArea], other: VelocitySquared
    ) -> Trace[FrequencySquared]: ...
    @overload
    def __mul__(
        self: _TraceOperators[ReciprocalArea], other: VoltageSquared
    ) -> Trace[ElectricFieldStrengthSquared]: ...
    @overload
    def __mul__(
        self: _TraceOperators[ReciprocalArea], other: Volume
    ) -> Trace[Length]: ...
    @overload
    def __mul__(
        self: _TraceOperators[ReciprocalArea], other: VolumetricFlowRate
    ) -> Trace[Velocity]: ...
    @overload
    def __mul__(
        self: _TraceOperators[ReciprocalTemperature], other: Energy
    ) -> Trace[HeatCapacity]: ...
    @overload
    def __mul__(
        self: _TraceOperators[ReciprocalTemperature], other: HeatingRate
    ) -> Trace[Frequency]: ...
    @overload
    def __mul__(
        self: _TraceOperators[ReciprocalTemperature], other: LengthTemperature
    ) -> Trace[Length]: ...
    @overload
    def __mul__(
        self: _TraceOperators[ReciprocalTemperature], other: MolarEnergy
    ) -> Trace[MolarHeatCapacity]: ...
    @overload
    def __mul__(
        self: _TraceOperators[ReciprocalTemperature], other: Power
    ) -> Trace[ThermalConductance]: ...
    @overload
    def __mul__(
        self: _TraceOperators[ReciprocalTemperature], other: Proportion
    ) -> Trace[ReciprocalTemperature]: ...
    @overload
    def __mul__(
        self: _TraceOperators[ReciprocalTemperature], other: SpecificEnergy
    ) -> Trace[SpecificHeatCapacity]: ...
    @overload
    def __mul__(
        self: _TraceOperators[ReciprocalTemperature], other: VelocitySquared
    ) -> Trace[SpecificHeatCapacity]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Resistance], other: Capacitance
    ) -> Trace[Time]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Resistance], other: Charge
    ) -> Trace[MagneticFlux]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Resistance], other: Current
    ) -> Trace[Voltage]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Resistance], other: CurrentSquared
    ) -> Trace[Power]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Resistance], other: HeatFlux
    ) -> Trace[ElectricFieldStrengthSquared]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Resistance], other: Length
    ) -> Trace[ElectricalResistivity]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Resistance], other: MagneticFieldStrength
    ) -> Trace[ElectricFieldStrength]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Resistance], other: Power
    ) -> Trace[VoltageSquared]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Resistance], other: Proportion
    ) -> Trace[Resistance]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Resistance], other: SurfaceChargeDensity
    ) -> Trace[MagneticFluxDensity]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Resistance], other: Time
    ) -> Trace[Inductance]: ...
    @overload
    def __mul__(
        self: _TraceOperators[ResistancePerLength], other: Area
    ) -> Trace[ElectricalResistivity]: ...
    @overload
    def __mul__(
        self: _TraceOperators[ResistancePerLength], other: Current
    ) -> Trace[ElectricFieldStrength]: ...
    @overload
    def __mul__(
        self: _TraceOperators[ResistancePerLength], other: ElectricalConductivity
    ) -> Trace[ReciprocalArea]: ...
    @overload
    def __mul__(
        self: _TraceOperators[ResistancePerLength], other: Length
    ) -> Trace[Resistance]: ...
    @overload
    def __mul__(
        self: _TraceOperators[ResistancePerLength], other: LinearChargeDensity
    ) -> Trace[MagneticFluxDensity]: ...
    @overload
    def __mul__(
        self: _TraceOperators[ResistancePerLength], other: Proportion
    ) -> Trace[ResistancePerLength]: ...
    @overload
    def __mul__(
        self: _TraceOperators[ResistancePerLength], other: Time
    ) -> Trace[Permeability]: ...
    @overload
    def __mul__(
        self: _TraceOperators[SampleRate], other: Proportion
    ) -> Trace[SampleRate]: ...
    @overload
    def __mul__(
        self: _TraceOperators[SamplingPeriod], other: Proportion
    ) -> Trace[SamplingPeriod]: ...
    @overload
    def __mul__(self: _TraceOperators[Snap], other: Proportion) -> Trace[Snap]: ...
    @overload
    def __mul__(self: _TraceOperators[Snap], other: Time) -> Trace[Jerk]: ...
    @overload
    def __mul__(self: _TraceOperators[Snap], other: TimeCubed) -> Trace[Velocity]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Snap], other: TimeFourthPower
    ) -> Trace[Length]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Snap], other: TimeSquared
    ) -> Trace[Acceleration]: ...
    @overload
    def __mul__(
        self: _TraceOperators[SolidAngle], other: Luminance
    ) -> Trace[Illuminance]: ...
    @overload
    def __mul__(
        self: _TraceOperators[SolidAngle], other: LuminousIntensity
    ) -> Trace[LuminousFlux]: ...
    @overload
    def __mul__(
        self: _TraceOperators[SolidAngle], other: Proportion
    ) -> Trace[SolidAngle]: ...
    @overload
    def __mul__(
        self: _TraceOperators[SpecificActivity], other: Charge
    ) -> Trace[SpecificCurrent]: ...
    @overload
    def __mul__(
        self: _TraceOperators[SpecificActivity], other: Density
    ) -> Trace[ActivityConcentration]: ...
    @overload
    def __mul__(
        self: _TraceOperators[SpecificActivity], other: Energy
    ) -> Trace[SpecificPower]: ...
    @overload
    def __mul__(
        self: _TraceOperators[SpecificActivity], other: FirstMomentOfMass
    ) -> Trace[Velocity]: ...
    @overload
    def __mul__(
        self: _TraceOperators[SpecificActivity], other: Force
    ) -> Trace[Jerk]: ...
    @overload
    def __mul__(
        self: _TraceOperators[SpecificActivity], other: Impulse
    ) -> Trace[Acceleration]: ...
    @overload
    def __mul__(
        self: _TraceOperators[SpecificActivity], other: Mass
    ) -> Trace[Activity]: ...
    @overload
    def __mul__(
        self: _TraceOperators[SpecificActivity], other: MassFlowRate
    ) -> Trace[FrequencySquared]: ...
    @overload
    def __mul__(
        self: _TraceOperators[SpecificActivity], other: Momentum
    ) -> Trace[Acceleration]: ...
    @overload
    def __mul__(
        self: _TraceOperators[SpecificActivity], other: Proportion
    ) -> Trace[SpecificActivity]: ...
    @overload
    def __mul__(
        self: _TraceOperators[SpecificCharge], other: Density
    ) -> Trace[VolumeChargeDensity]: ...
    @overload
    def __mul__(
        self: _TraceOperators[SpecificCharge], other: DynamicViscosity
    ) -> Trace[MagneticFieldStrength]: ...
    @overload
    def __mul__(
        self: _TraceOperators[SpecificCharge], other: ElectricFieldStrength
    ) -> Trace[Acceleration]: ...
    @overload
    def __mul__(
        self: _TraceOperators[SpecificCharge], other: Frequency
    ) -> Trace[SpecificCurrent]: ...
    @overload
    def __mul__(
        self: _TraceOperators[SpecificCharge], other: MagneticFlux
    ) -> Trace[KinematicViscosity]: ...
    @overload
    def __mul__(
        self: _TraceOperators[SpecificCharge], other: MagneticFluxDensity
    ) -> Trace[Frequency]: ...
    @overload
    def __mul__(
        self: _TraceOperators[SpecificCharge], other: Mass
    ) -> Trace[Charge]: ...
    @overload
    def __mul__(
        self: _TraceOperators[SpecificCharge], other: MassFlowRate
    ) -> Trace[Current]: ...
    @overload
    def __mul__(
        self: _TraceOperators[SpecificCharge], other: MolarMass
    ) -> Trace[MolarCharge]: ...
    @overload
    def __mul__(
        self: _TraceOperators[SpecificCharge], other: Proportion
    ) -> Trace[SpecificCharge]: ...
    @overload
    def __mul__(
        self: _TraceOperators[SpecificCurrent], other: ElectricFieldStrength
    ) -> Trace[Jerk]: ...
    @overload
    def __mul__(
        self: _TraceOperators[SpecificCurrent], other: MagneticFluxDensity
    ) -> Trace[FrequencySquared]: ...
    @overload
    def __mul__(
        self: _TraceOperators[SpecificCurrent], other: Mass
    ) -> Trace[Current]: ...
    @overload
    def __mul__(
        self: _TraceOperators[SpecificCurrent], other: Proportion
    ) -> Trace[SpecificCurrent]: ...
    @overload
    def __mul__(
        self: _TraceOperators[SpecificCurrent], other: Time
    ) -> Trace[SpecificCharge]: ...
    @overload
    def __mul__(
        self: _TraceOperators[SpecificCurrent], other: Voltage
    ) -> Trace[SpecificPower]: ...
    @overload
    def __mul__(
        self: _TraceOperators[SpecificEnergy], other: Density
    ) -> Trace[EnergyDensity]: ...
    @overload
    def __mul__(
        self: _TraceOperators[SpecificEnergy], other: Frequency
    ) -> Trace[SpecificPower]: ...
    @overload
    def __mul__(
        self: _TraceOperators[SpecificEnergy], other: Mass
    ) -> Trace[Energy]: ...
    @overload
    def __mul__(
        self: _TraceOperators[SpecificEnergy], other: MassFlowRate
    ) -> Trace[Power]: ...
    @overload
    def __mul__(
        self: _TraceOperators[SpecificEnergy], other: MolarMass
    ) -> Trace[MolarEnergy]: ...
    @overload
    def __mul__(
        self: _TraceOperators[SpecificEnergy], other: Proportion
    ) -> Trace[SpecificEnergy]: ...
    @overload
    def __mul__(
        self: _TraceOperators[SpecificEnergy], other: ReciprocalArea
    ) -> Trace[FrequencySquared]: ...
    @overload
    def __mul__(
        self: _TraceOperators[SpecificEnergy], other: ReciprocalTemperature
    ) -> Trace[SpecificHeatCapacity]: ...
    @overload
    def __mul__(
        self: _TraceOperators[SpecificEnergy], other: Time
    ) -> Trace[KinematicViscosity]: ...
    @overload
    def __mul__(
        self: _TraceOperators[SpecificEnergy], other: TimeSquared
    ) -> Trace[Area]: ...
    @overload
    def __mul__(
        self: _TraceOperators[SpecificEntropy], other: Mass
    ) -> Trace[Entropy]: ...
    @overload
    def __mul__(
        self: _TraceOperators[SpecificEntropy], other: Proportion
    ) -> Trace[SpecificEntropy]: ...
    @overload
    def __mul__(
        self: _TraceOperators[SpecificHeatCapacity], other: DynamicViscosity
    ) -> Trace[ThermalConductivity]: ...
    @overload
    def __mul__(
        self: _TraceOperators[SpecificHeatCapacity], other: HeatingRate
    ) -> Trace[SpecificPower]: ...
    @overload
    def __mul__(
        self: _TraceOperators[SpecificHeatCapacity], other: Mass
    ) -> Trace[HeatCapacity]: ...
    @overload
    def __mul__(
        self: _TraceOperators[SpecificHeatCapacity], other: MassFlowRate
    ) -> Trace[ThermalConductance]: ...
    @overload
    def __mul__(
        self: _TraceOperators[SpecificHeatCapacity], other: MolarMass
    ) -> Trace[MolarHeatCapacity]: ...
    @overload
    def __mul__(
        self: _TraceOperators[SpecificHeatCapacity], other: Proportion
    ) -> Trace[SpecificHeatCapacity]: ...
    @overload
    def __mul__(
        self: _TraceOperators[SpecificHeatCapacity], other: TemperatureDelta
    ) -> Trace[SpecificEnergy]: ...
    @overload
    def __mul__(
        self: _TraceOperators[SpecificHeatCapacity], other: TemperatureGradient
    ) -> Trace[Acceleration]: ...
    @overload
    def __mul__(self: _TraceOperators[SpecificPower], other: Mass) -> Trace[Power]: ...
    @overload
    def __mul__(
        self: _TraceOperators[SpecificPower], other: Proportion
    ) -> Trace[SpecificPower]: ...
    @overload
    def __mul__(
        self: _TraceOperators[SpecificPower], other: Time
    ) -> Trace[SpecificEnergy]: ...
    @overload
    def __mul__(
        self: _TraceOperators[SpecificPower], other: TimeCubed
    ) -> Trace[Area]: ...
    @overload
    def __mul__(
        self: _TraceOperators[SpecificPower], other: TimeSquared
    ) -> Trace[KinematicViscosity]: ...
    @overload
    def __mul__(self: _TraceOperators[Stress], other: Proportion) -> Trace[Stress]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Stress], other: Time
    ) -> Trace[DynamicViscosity]: ...
    @overload
    def __mul__(
        self: _TraceOperators[SurfaceActivity], other: Area
    ) -> Trace[Activity]: ...
    @overload
    def __mul__(
        self: _TraceOperators[SurfaceActivity], other: Charge
    ) -> Trace[CurrentDensity]: ...
    @overload
    def __mul__(
        self: _TraceOperators[SurfaceActivity], other: Energy
    ) -> Trace[HeatFlux]: ...
    @overload
    def __mul__(
        self: _TraceOperators[SurfaceActivity], other: FirstMomentOfMass
    ) -> Trace[DynamicViscosity]: ...
    @overload
    def __mul__(
        self: _TraceOperators[SurfaceActivity], other: KinematicViscosity
    ) -> Trace[FrequencySquared]: ...
    @overload
    def __mul__(
        self: _TraceOperators[SurfaceActivity], other: LuminousEnergy
    ) -> Trace[Illuminance]: ...
    @overload
    def __mul__(
        self: _TraceOperators[SurfaceActivity], other: Proportion
    ) -> Trace[SurfaceActivity]: ...
    @overload
    def __mul__(
        self: _TraceOperators[SurfaceActivity], other: Time
    ) -> Trace[ReciprocalArea]: ...
    @overload
    def __mul__(
        self: _TraceOperators[SurfaceActivity], other: Volume
    ) -> Trace[Velocity]: ...
    @overload
    def __mul__(
        self: _TraceOperators[SurfaceActivity], other: VolumetricFlowRate
    ) -> Trace[Acceleration]: ...
    @overload
    def __mul__(
        self: _TraceOperators[SurfaceChargeDensity], other: Area
    ) -> Trace[Charge]: ...
    @overload
    def __mul__(
        self: _TraceOperators[SurfaceChargeDensity], other: Frequency
    ) -> Trace[CurrentDensity]: ...
    @overload
    def __mul__(
        self: _TraceOperators[SurfaceChargeDensity], other: KinematicViscosity
    ) -> Trace[Current]: ...
    @overload
    def __mul__(
        self: _TraceOperators[SurfaceChargeDensity], other: Length
    ) -> Trace[LinearChargeDensity]: ...
    @overload
    def __mul__(
        self: _TraceOperators[SurfaceChargeDensity], other: MagneticFlux
    ) -> Trace[MassFlowRate]: ...
    @overload
    def __mul__(
        self: _TraceOperators[SurfaceChargeDensity], other: Proportion
    ) -> Trace[SurfaceChargeDensity]: ...
    @overload
    def __mul__(
        self: _TraceOperators[SurfaceChargeDensity], other: Resistance
    ) -> Trace[MagneticFluxDensity]: ...
    @overload
    def __mul__(
        self: _TraceOperators[SurfaceChargeDensity], other: Velocity
    ) -> Trace[MagneticFieldStrength]: ...
    @overload
    def __mul__(
        self: _TraceOperators[SurfaceChargeDensity], other: Voltage
    ) -> Trace[SurfaceTension]: ...
    @overload
    def __mul__(
        self: _TraceOperators[SurfaceTension], other: Area
    ) -> Trace[Energy]: ...
    @overload
    def __mul__(
        self: _TraceOperators[SurfaceTension], other: Frequency
    ) -> Trace[HeatFlux]: ...
    @overload
    def __mul__(
        self: _TraceOperators[SurfaceTension], other: KinematicViscosity
    ) -> Trace[Power]: ...
    @overload
    def __mul__(
        self: _TraceOperators[SurfaceTension], other: Length
    ) -> Trace[Force]: ...
    @overload
    def __mul__(
        self: _TraceOperators[SurfaceTension], other: LuminousEfficacy
    ) -> Trace[LuminousExposure]: ...
    @overload
    def __mul__(
        self: _TraceOperators[SurfaceTension], other: Proportion
    ) -> Trace[SurfaceTension]: ...
    @overload
    def __mul__(
        self: _TraceOperators[SurfaceTension], other: Time
    ) -> Trace[MassFlowRate]: ...
    @overload
    def __mul__(
        self: _TraceOperators[SurfaceTension], other: TimeSquared
    ) -> Trace[Mass]: ...
    @overload
    def __mul__(
        self: _TraceOperators[TemperatureDelta], other: Frequency
    ) -> Trace[HeatingRate]: ...
    @overload
    def __mul__(
        self: _TraceOperators[TemperatureDelta], other: HeatCapacity
    ) -> Trace[Energy]: ...
    @overload
    def __mul__(
        self: _TraceOperators[TemperatureDelta], other: Length
    ) -> Trace[LengthTemperature]: ...
    @overload
    def __mul__(
        self: _TraceOperators[TemperatureDelta], other: MolarHeatCapacity
    ) -> Trace[MolarEnergy]: ...
    @overload
    def __mul__(
        self: _TraceOperators[TemperatureDelta], other: Proportion
    ) -> Trace[TemperatureDelta]: ...
    @overload
    def __mul__(
        self: _TraceOperators[TemperatureDelta], other: SpecificHeatCapacity
    ) -> Trace[SpecificEnergy]: ...
    @overload
    def __mul__(
        self: _TraceOperators[TemperatureDelta], other: ThermalConductance
    ) -> Trace[Power]: ...
    @overload
    def __mul__(
        self: _TraceOperators[TemperatureGradient], other: Area
    ) -> Trace[LengthTemperature]: ...
    @overload
    def __mul__(
        self: _TraceOperators[TemperatureGradient], other: HeatCapacity
    ) -> Trace[Force]: ...
    @overload
    def __mul__(
        self: _TraceOperators[TemperatureGradient], other: Length
    ) -> Trace[TemperatureDelta]: ...
    @overload
    def __mul__(
        self: _TraceOperators[TemperatureGradient], other: Proportion
    ) -> Trace[TemperatureGradient]: ...
    @overload
    def __mul__(
        self: _TraceOperators[TemperatureGradient], other: SpecificHeatCapacity
    ) -> Trace[Acceleration]: ...
    @overload
    def __mul__(
        self: _TraceOperators[TemperatureGradient], other: ThermalConductivity
    ) -> Trace[HeatFlux]: ...
    @overload
    def __mul__(
        self: _TraceOperators[TemperatureGradient], other: Velocity
    ) -> Trace[HeatingRate]: ...
    @overload
    def __mul__(
        self: _TraceOperators[ThermalConductance], other: Proportion
    ) -> Trace[ThermalConductance]: ...
    @overload
    def __mul__(
        self: _TraceOperators[ThermalConductance], other: TemperatureDelta
    ) -> Trace[Power]: ...
    @overload
    def __mul__(
        self: _TraceOperators[ThermalConductance], other: Time
    ) -> Trace[HeatCapacity]: ...
    @overload
    def __mul__(
        self: _TraceOperators[ThermalConductivity], other: Length
    ) -> Trace[ThermalConductance]: ...
    @overload
    def __mul__(
        self: _TraceOperators[ThermalConductivity], other: LengthTemperature
    ) -> Trace[Power]: ...
    @overload
    def __mul__(
        self: _TraceOperators[ThermalConductivity], other: Proportion
    ) -> Trace[ThermalConductivity]: ...
    @overload
    def __mul__(
        self: _TraceOperators[ThermalConductivity], other: TemperatureGradient
    ) -> Trace[HeatFlux]: ...
    @overload
    def __mul__(
        self: _TraceOperators[ThermalResistance], other: HeatCapacity
    ) -> Trace[Time]: ...
    @overload
    def __mul__(
        self: _TraceOperators[ThermalResistance], other: Power
    ) -> Trace[TemperatureDelta]: ...
    @overload
    def __mul__(
        self: _TraceOperators[ThermalResistance], other: Proportion
    ) -> Trace[ThermalResistance]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Time], other: AbsorbedDoseRate
    ) -> Trace[AbsorbedDose]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Time], other: Acceleration
    ) -> Trace[Velocity]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Time], other: AngularAcceleration
    ) -> Trace[AngularVelocity]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Time], other: AngularJerk
    ) -> Trace[AngularAcceleration]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Time], other: AngularVelocity
    ) -> Trace[AngularDisplacement]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Time], other: Conductance
    ) -> Trace[Capacitance]: ...
    @overload
    def __mul__(self: _TraceOperators[Time], other: Current) -> Trace[Charge]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Time], other: CurrentDensity
    ) -> Trace[SurfaceChargeDensity]: ...
    @overload
    def __mul__(self: _TraceOperators[Time], other: DataRate) -> Trace[Data]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Time], other: ElectricalConductivity
    ) -> Trace[Permittivity]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Time], other: EnergyDensity
    ) -> Trace[DynamicViscosity]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Time], other: EquivalentDoseRate
    ) -> Trace[EquivalentDose]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Time], other: ExposureRate
    ) -> Trace[Exposure]: ...
    @overload
    def __mul__(self: _TraceOperators[Time], other: Force) -> Trace[Impulse]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Time], other: FrequencyDrift
    ) -> Trace[Frequency]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Time], other: FrequencySquared
    ) -> Trace[Frequency]: ...
    @overload
    def __mul__(self: _TraceOperators[Time], other: HeatFlux) -> Trace[Fluence]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Time], other: HeatingRate
    ) -> Trace[TemperatureDelta]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Time], other: Illuminance
    ) -> Trace[LuminousExposure]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Time], other: Impulse
    ) -> Trace[FirstMomentOfMass]: ...
    @overload
    def __mul__(self: _TraceOperators[Time], other: Jerk) -> Trace[Acceleration]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Time], other: KinematicViscosity
    ) -> Trace[Area]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Time], other: LuminousFlux
    ) -> Trace[LuminousEnergy]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Time], other: MagneticFieldStrength
    ) -> Trace[LinearChargeDensity]: ...
    @overload
    def __mul__(self: _TraceOperators[Time], other: MassFlowRate) -> Trace[Mass]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Time], other: MolarFlowRate
    ) -> Trace[AmountOfSubstance]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Time], other: Momentum
    ) -> Trace[FirstMomentOfMass]: ...
    @overload
    def __mul__(self: _TraceOperators[Time], other: Power) -> Trace[Energy]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Time], other: Pressure
    ) -> Trace[DynamicViscosity]: ...
    @overload
    def __mul__(self: _TraceOperators[Time], other: Proportion) -> Trace[Time]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Time], other: Resistance
    ) -> Trace[Inductance]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Time], other: ResistancePerLength
    ) -> Trace[Permeability]: ...
    @overload
    def __mul__(self: _TraceOperators[Time], other: Snap) -> Trace[Jerk]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Time], other: SpecificCurrent
    ) -> Trace[SpecificCharge]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Time], other: SpecificEnergy
    ) -> Trace[KinematicViscosity]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Time], other: SpecificPower
    ) -> Trace[SpecificEnergy]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Time], other: Stress
    ) -> Trace[DynamicViscosity]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Time], other: SurfaceActivity
    ) -> Trace[ReciprocalArea]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Time], other: SurfaceTension
    ) -> Trace[MassFlowRate]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Time], other: ThermalConductance
    ) -> Trace[HeatCapacity]: ...
    @overload
    def __mul__(self: _TraceOperators[Time], other: Time) -> Trace[TimeSquared]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Time], other: TimeCubed
    ) -> Trace[TimeFourthPower]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Time], other: TimeSquared
    ) -> Trace[TimeCubed]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Time], other: Torque
    ) -> Trace[AngularMomentum]: ...
    @overload
    def __mul__(self: _TraceOperators[Time], other: Velocity) -> Trace[Length]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Time], other: VelocitySquared
    ) -> Trace[KinematicViscosity]: ...
    @overload
    def __mul__(self: _TraceOperators[Time], other: Voltage) -> Trace[MagneticFlux]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Time], other: VolumetricFlowRate
    ) -> Trace[Volume]: ...
    @overload
    def __mul__(
        self: _TraceOperators[TimeCubed], other: AngularJerk
    ) -> Trace[AngularDisplacement]: ...
    @overload
    def __mul__(
        self: _TraceOperators[TimeCubed], other: Frequency
    ) -> Trace[TimeSquared]: ...
    @overload
    def __mul__(
        self: _TraceOperators[TimeCubed], other: FrequencySquared
    ) -> Trace[Time]: ...
    @overload
    def __mul__(self: _TraceOperators[TimeCubed], other: HeatFlux) -> Trace[Mass]: ...
    @overload
    def __mul__(self: _TraceOperators[TimeCubed], other: Jerk) -> Trace[Length]: ...
    @overload
    def __mul__(
        self: _TraceOperators[TimeCubed], other: Proportion
    ) -> Trace[TimeCubed]: ...
    @overload
    def __mul__(self: _TraceOperators[TimeCubed], other: Snap) -> Trace[Velocity]: ...
    @overload
    def __mul__(
        self: _TraceOperators[TimeCubed], other: SpecificPower
    ) -> Trace[Area]: ...
    @overload
    def __mul__(
        self: _TraceOperators[TimeCubed], other: Time
    ) -> Trace[TimeFourthPower]: ...
    @overload
    def __mul__(
        self: _TraceOperators[TimeFourthPower], other: Frequency
    ) -> Trace[TimeCubed]: ...
    @overload
    def __mul__(
        self: _TraceOperators[TimeFourthPower], other: FrequencySquared
    ) -> Trace[TimeSquared]: ...
    @overload
    def __mul__(
        self: _TraceOperators[TimeFourthPower], other: Proportion
    ) -> Trace[TimeFourthPower]: ...
    @overload
    def __mul__(
        self: _TraceOperators[TimeFourthPower], other: Snap
    ) -> Trace[Length]: ...
    @overload
    def __mul__(
        self: _TraceOperators[TimeSquared], other: Acceleration
    ) -> Trace[Length]: ...
    @overload
    def __mul__(
        self: _TraceOperators[TimeSquared], other: AngularAcceleration
    ) -> Trace[AngularDisplacement]: ...
    @overload
    def __mul__(
        self: _TraceOperators[TimeSquared], other: AngularJerk
    ) -> Trace[AngularVelocity]: ...
    @overload
    def __mul__(
        self: _TraceOperators[TimeSquared], other: Force
    ) -> Trace[FirstMomentOfMass]: ...
    @overload
    def __mul__(
        self: _TraceOperators[TimeSquared], other: Frequency
    ) -> Trace[Time]: ...
    @overload
    def __mul__(
        self: _TraceOperators[TimeSquared], other: HeatFlux
    ) -> Trace[MassFlowRate]: ...
    @overload
    def __mul__(self: _TraceOperators[TimeSquared], other: Jerk) -> Trace[Velocity]: ...
    @overload
    def __mul__(
        self: _TraceOperators[TimeSquared], other: Proportion
    ) -> Trace[TimeSquared]: ...
    @overload
    def __mul__(
        self: _TraceOperators[TimeSquared], other: Snap
    ) -> Trace[Acceleration]: ...
    @overload
    def __mul__(
        self: _TraceOperators[TimeSquared], other: SpecificEnergy
    ) -> Trace[Area]: ...
    @overload
    def __mul__(
        self: _TraceOperators[TimeSquared], other: SpecificPower
    ) -> Trace[KinematicViscosity]: ...
    @overload
    def __mul__(
        self: _TraceOperators[TimeSquared], other: SurfaceTension
    ) -> Trace[Mass]: ...
    @overload
    def __mul__(
        self: _TraceOperators[TimeSquared], other: Time
    ) -> Trace[TimeCubed]: ...
    @overload
    def __mul__(
        self: _TraceOperators[TimeSquared], other: TimeSquared
    ) -> Trace[TimeFourthPower]: ...
    @overload
    def __mul__(
        self: _TraceOperators[TimeSquared], other: VelocitySquared
    ) -> Trace[Area]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Torque], other: AngularDisplacement
    ) -> Trace[Energy]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Torque], other: AngularVelocity
    ) -> Trace[Power]: ...
    @overload
    def __mul__(self: _TraceOperators[Torque], other: Proportion) -> Trace[Torque]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Torque], other: Time
    ) -> Trace[AngularMomentum]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Velocity], other: Acceleration
    ) -> Trace[SpecificPower]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Velocity], other: AngularVelocity
    ) -> Trace[Acceleration]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Velocity], other: Area
    ) -> Trace[VolumetricFlowRate]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Velocity], other: DynamicViscosity
    ) -> Trace[SurfaceTension]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Velocity], other: EnergyDensity
    ) -> Trace[HeatFlux]: ...
    @overload
    def __mul__(self: _TraceOperators[Velocity], other: Force) -> Trace[Power]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Velocity], other: Frequency
    ) -> Trace[Acceleration]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Velocity], other: FrequencySquared
    ) -> Trace[Jerk]: ...
    @overload
    def __mul__(self: _TraceOperators[Velocity], other: Impulse) -> Trace[Energy]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Velocity], other: Inductance
    ) -> Trace[ElectricalResistivity]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Velocity], other: Length
    ) -> Trace[KinematicViscosity]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Velocity], other: LinearChargeDensity
    ) -> Trace[Current]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Velocity], other: MagneticFluxDensity
    ) -> Trace[ElectricFieldStrength]: ...
    @overload
    def __mul__(self: _TraceOperators[Velocity], other: Mass) -> Trace[Momentum]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Velocity], other: MassFlowRate
    ) -> Trace[Force]: ...
    @overload
    def __mul__(self: _TraceOperators[Velocity], other: Momentum) -> Trace[Energy]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Velocity], other: Permeability
    ) -> Trace[Resistance]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Velocity], other: Permittivity
    ) -> Trace[Conductance]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Velocity], other: Pressure
    ) -> Trace[HeatFlux]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Velocity], other: Proportion
    ) -> Trace[Velocity]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Velocity], other: SurfaceChargeDensity
    ) -> Trace[MagneticFieldStrength]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Velocity], other: TemperatureGradient
    ) -> Trace[HeatingRate]: ...
    @overload
    def __mul__(self: _TraceOperators[Velocity], other: Time) -> Trace[Length]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Velocity], other: Velocity
    ) -> Trace[VelocitySquared]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Velocity], other: VolumeChargeDensity
    ) -> Trace[CurrentDensity]: ...
    @overload
    def __mul__(
        self: _TraceOperators[VelocitySquared], other: Density
    ) -> Trace[Pressure]: ...
    @overload
    def __mul__(
        self: _TraceOperators[VelocitySquared], other: Frequency
    ) -> Trace[SpecificPower]: ...
    @overload
    def __mul__(
        self: _TraceOperators[VelocitySquared], other: Mass
    ) -> Trace[Energy]: ...
    @overload
    def __mul__(
        self: _TraceOperators[VelocitySquared], other: MassFlowRate
    ) -> Trace[Power]: ...
    @overload
    def __mul__(
        self: _TraceOperators[VelocitySquared], other: MolarMass
    ) -> Trace[MolarEnergy]: ...
    @overload
    def __mul__(
        self: _TraceOperators[VelocitySquared], other: Proportion
    ) -> Trace[VelocitySquared]: ...
    @overload
    def __mul__(
        self: _TraceOperators[VelocitySquared], other: ReciprocalArea
    ) -> Trace[FrequencySquared]: ...
    @overload
    def __mul__(
        self: _TraceOperators[VelocitySquared], other: ReciprocalTemperature
    ) -> Trace[SpecificHeatCapacity]: ...
    @overload
    def __mul__(
        self: _TraceOperators[VelocitySquared], other: Time
    ) -> Trace[KinematicViscosity]: ...
    @overload
    def __mul__(
        self: _TraceOperators[VelocitySquared], other: TimeSquared
    ) -> Trace[Area]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Voltage], other: Capacitance
    ) -> Trace[Charge]: ...
    @overload
    def __mul__(self: _TraceOperators[Voltage], other: Charge) -> Trace[Energy]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Voltage], other: Conductance
    ) -> Trace[Current]: ...
    @overload
    def __mul__(self: _TraceOperators[Voltage], other: Current) -> Trace[Power]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Voltage], other: CurrentDensity
    ) -> Trace[HeatFlux]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Voltage], other: ElectricalConductivity
    ) -> Trace[MagneticFieldStrength]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Voltage], other: LinearChargeDensity
    ) -> Trace[Force]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Voltage], other: MolarCharge
    ) -> Trace[MolarEnergy]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Voltage], other: Permittivity
    ) -> Trace[LinearChargeDensity]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Voltage], other: Proportion
    ) -> Trace[Voltage]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Voltage], other: SpecificCurrent
    ) -> Trace[SpecificPower]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Voltage], other: SurfaceChargeDensity
    ) -> Trace[SurfaceTension]: ...
    @overload
    def __mul__(self: _TraceOperators[Voltage], other: Time) -> Trace[MagneticFlux]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Voltage], other: Voltage
    ) -> Trace[VoltageSquared]: ...
    @overload
    def __mul__(
        self: _TraceOperators[VoltageSquared], other: Capacitance
    ) -> Trace[Energy]: ...
    @overload
    def __mul__(
        self: _TraceOperators[VoltageSquared], other: Conductance
    ) -> Trace[Power]: ...
    @overload
    def __mul__(
        self: _TraceOperators[VoltageSquared], other: Permittivity
    ) -> Trace[Force]: ...
    @overload
    def __mul__(
        self: _TraceOperators[VoltageSquared], other: Proportion
    ) -> Trace[VoltageSquared]: ...
    @overload
    def __mul__(
        self: _TraceOperators[VoltageSquared], other: ReciprocalArea
    ) -> Trace[ElectricFieldStrengthSquared]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Volume], other: ActivityConcentration
    ) -> Trace[Activity]: ...
    @overload
    def __mul__(self: _TraceOperators[Volume], other: Density) -> Trace[Mass]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Volume], other: EnergyDensity
    ) -> Trace[Energy]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Volume], other: EntitiesPerAmount
    ) -> Trace[MolarVolume]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Volume], other: Frequency
    ) -> Trace[VolumetricFlowRate]: ...
    @overload
    def __mul__(self: _TraceOperators[Volume], other: FuelEconomy) -> Trace[Length]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Volume], other: MolarConcentration
    ) -> Trace[AmountOfSubstance]: ...
    @overload
    def __mul__(self: _TraceOperators[Volume], other: Pressure) -> Trace[Energy]: ...
    @overload
    def __mul__(self: _TraceOperators[Volume], other: Proportion) -> Trace[Volume]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Volume], other: ReciprocalArea
    ) -> Trace[Length]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Volume], other: SurfaceActivity
    ) -> Trace[Velocity]: ...
    @overload
    def __mul__(
        self: _TraceOperators[Volume], other: VolumeChargeDensity
    ) -> Trace[Charge]: ...
    @overload
    def __mul__(
        self: _TraceOperators[VolumeChargeDensity], other: Area
    ) -> Trace[LinearChargeDensity]: ...
    @overload
    def __mul__(
        self: _TraceOperators[VolumeChargeDensity], other: ElectricalResistivity
    ) -> Trace[MagneticFluxDensity]: ...
    @overload
    def __mul__(
        self: _TraceOperators[VolumeChargeDensity], other: KinematicViscosity
    ) -> Trace[MagneticFieldStrength]: ...
    @overload
    def __mul__(
        self: _TraceOperators[VolumeChargeDensity], other: Length
    ) -> Trace[SurfaceChargeDensity]: ...
    @overload
    def __mul__(
        self: _TraceOperators[VolumeChargeDensity], other: MagneticFlux
    ) -> Trace[DynamicViscosity]: ...
    @overload
    def __mul__(
        self: _TraceOperators[VolumeChargeDensity], other: MolarVolume
    ) -> Trace[MolarCharge]: ...
    @overload
    def __mul__(
        self: _TraceOperators[VolumeChargeDensity], other: Proportion
    ) -> Trace[VolumeChargeDensity]: ...
    @overload
    def __mul__(
        self: _TraceOperators[VolumeChargeDensity], other: Velocity
    ) -> Trace[CurrentDensity]: ...
    @overload
    def __mul__(
        self: _TraceOperators[VolumeChargeDensity], other: Volume
    ) -> Trace[Charge]: ...
    @overload
    def __mul__(
        self: _TraceOperators[VolumeChargeDensity], other: VolumetricFlowRate
    ) -> Trace[Current]: ...
    @overload
    def __mul__(
        self: _TraceOperators[VolumetricFlowRate], other: ActivityConcentration
    ) -> Trace[FrequencySquared]: ...
    @overload
    def __mul__(
        self: _TraceOperators[VolumetricFlowRate], other: Density
    ) -> Trace[MassFlowRate]: ...
    @overload
    def __mul__(
        self: _TraceOperators[VolumetricFlowRate], other: DynamicViscosity
    ) -> Trace[Energy]: ...
    @overload
    def __mul__(
        self: _TraceOperators[VolumetricFlowRate], other: EnergyDensity
    ) -> Trace[Power]: ...
    @overload
    def __mul__(
        self: _TraceOperators[VolumetricFlowRate], other: MolarConcentration
    ) -> Trace[MolarFlowRate]: ...
    @overload
    def __mul__(
        self: _TraceOperators[VolumetricFlowRate], other: Pressure
    ) -> Trace[Power]: ...
    @overload
    def __mul__(
        self: _TraceOperators[VolumetricFlowRate], other: Proportion
    ) -> Trace[VolumetricFlowRate]: ...
    @overload
    def __mul__(
        self: _TraceOperators[VolumetricFlowRate], other: ReciprocalArea
    ) -> Trace[Velocity]: ...
    @overload
    def __mul__(
        self: _TraceOperators[VolumetricFlowRate], other: SurfaceActivity
    ) -> Trace[Acceleration]: ...
    @overload
    def __mul__(
        self: _TraceOperators[VolumetricFlowRate], other: Time
    ) -> Trace[Volume]: ...
    @overload
    def __mul__(
        self: _TraceOperators[VolumetricFlowRate], other: VolumeChargeDensity
    ) -> Trace[Current]: ...
    @overload
    def __mul__(self, other: Numeric | Proportion) -> Self: ...
    def __mul__(self, other: Any) -> Any:
        return self._operate("__mul__", other)

    @overload
    def __pow__(
        self: _TraceOperators[AngularVelocity], exponent: Literal[2]
    ) -> Trace[AngularVelocitySquared]: ...
    @overload
    def __pow__(
        self: _TraceOperators[Current], exponent: Literal[2]
    ) -> Trace[CurrentSquared]: ...
    @overload
    def __pow__(
        self: _TraceOperators[ElectricFieldStrength], exponent: Literal[2]
    ) -> Trace[ElectricFieldStrengthSquared]: ...
    @overload
    def __pow__(
        self: _TraceOperators[Frequency], exponent: Literal[2]
    ) -> Trace[FrequencySquared]: ...
    @overload
    def __pow__(self: _TraceOperators[Length], exponent: Literal[2]) -> Trace[Area]: ...
    @overload
    def __pow__(
        self: _TraceOperators[Length], exponent: Literal[3]
    ) -> Trace[Volume]: ...
    @overload
    def __pow__(
        self: _TraceOperators[Proportion], exponent: Literal[2]
    ) -> Trace[Proportion]: ...
    @overload
    def __pow__(
        self: _TraceOperators[Proportion], exponent: Literal[3]
    ) -> Trace[Proportion]: ...
    @overload
    def __pow__(
        self: _TraceOperators[Proportion], exponent: Literal[4]
    ) -> Trace[Proportion]: ...
    @overload
    def __pow__(
        self: _TraceOperators[Time], exponent: Literal[2]
    ) -> Trace[TimeSquared]: ...
    @overload
    def __pow__(
        self: _TraceOperators[Time], exponent: Literal[3]
    ) -> Trace[TimeCubed]: ...
    @overload
    def __pow__(
        self: _TraceOperators[Time], exponent: Literal[4]
    ) -> Trace[TimeFourthPower]: ...
    @overload
    def __pow__(
        self: _TraceOperators[TimeSquared], exponent: Literal[2]
    ) -> Trace[TimeFourthPower]: ...
    @overload
    def __pow__(
        self: _TraceOperators[Velocity], exponent: Literal[2]
    ) -> Trace[VelocitySquared]: ...
    @overload
    def __pow__(
        self: _TraceOperators[Voltage], exponent: Literal[2]
    ) -> Trace[VoltageSquared]: ...
    def __pow__(self, exponent: Any) -> Any:
        return self._operate("__pow__", exponent)

    @overload
    def __rmul__(
        self: _TraceOperators[AbsorbedDose], other: Proportion
    ) -> Trace[AbsorbedDose]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[AbsorbedDoseRate], other: Proportion
    ) -> Trace[AbsorbedDoseRate]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[AbsorbedDoseRate], other: Time
    ) -> Trace[AbsorbedDose]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Acceleration], other: DynamicViscosity
    ) -> Trace[HeatFlux]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Acceleration], other: FirstMomentOfMass
    ) -> Trace[Energy]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Acceleration], other: Frequency
    ) -> Trace[Jerk]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Acceleration], other: FrequencySquared
    ) -> Trace[Snap]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Acceleration], other: Impulse
    ) -> Trace[Power]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Acceleration], other: Length
    ) -> Trace[SpecificEnergy]: ...
    @overload
    def __rmul__(self: _TraceOperators[Acceleration], other: Mass) -> Trace[Force]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Acceleration], other: Momentum
    ) -> Trace[Power]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Acceleration], other: Proportion
    ) -> Trace[Acceleration]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Acceleration], other: Time
    ) -> Trace[Velocity]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Acceleration], other: TimeSquared
    ) -> Trace[Length]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Acceleration], other: Velocity
    ) -> Trace[SpecificPower]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Activity], other: Proportion
    ) -> Trace[Activity]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[ActivityConcentration], other: Length
    ) -> Trace[SurfaceActivity]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[ActivityConcentration], other: Proportion
    ) -> Trace[ActivityConcentration]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[ActivityConcentration], other: Volume
    ) -> Trace[Activity]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[ActivityConcentration], other: VolumetricFlowRate
    ) -> Trace[FrequencySquared]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[AmountOfSubstance], other: Frequency
    ) -> Trace[MolarFlowRate]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[AmountOfSubstance], other: MolarCharge
    ) -> Trace[Charge]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[AmountOfSubstance], other: MolarEnergy
    ) -> Trace[Energy]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[AmountOfSubstance], other: MolarEntropy
    ) -> Trace[Entropy]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[AmountOfSubstance], other: MolarHeatCapacity
    ) -> Trace[HeatCapacity]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[AmountOfSubstance], other: MolarMass
    ) -> Trace[Mass]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[AmountOfSubstance], other: MolarVolume
    ) -> Trace[Volume]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[AmountOfSubstance], other: Proportion
    ) -> Trace[AmountOfSubstance]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[AngularAcceleration], other: AngularDisplacement
    ) -> Trace[AngularVelocitySquared]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[AngularAcceleration], other: AngularMomentum
    ) -> Trace[Power]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[AngularAcceleration], other: Frequency
    ) -> Trace[AngularJerk]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[AngularAcceleration], other: Length
    ) -> Trace[Acceleration]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[AngularAcceleration], other: MomentOfInertia
    ) -> Trace[Torque]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[AngularAcceleration], other: Proportion
    ) -> Trace[AngularAcceleration]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[AngularAcceleration], other: Time
    ) -> Trace[AngularVelocity]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[AngularAcceleration], other: TimeSquared
    ) -> Trace[AngularDisplacement]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[AngularDisplacement], other: AngularAcceleration
    ) -> Trace[AngularVelocitySquared]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[AngularDisplacement], other: Frequency
    ) -> Trace[AngularVelocity]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[AngularDisplacement], other: FrequencySquared
    ) -> Trace[AngularAcceleration]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[AngularDisplacement], other: Length
    ) -> Trace[Length]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[AngularDisplacement], other: Proportion
    ) -> Trace[AngularDisplacement]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[AngularDisplacement], other: Torque
    ) -> Trace[Energy]: ...
    @overload
    def __rmul__(self: _TraceOperators[AngularJerk], other: Length) -> Trace[Jerk]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[AngularJerk], other: Proportion
    ) -> Trace[AngularJerk]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[AngularJerk], other: Time
    ) -> Trace[AngularAcceleration]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[AngularJerk], other: TimeCubed
    ) -> Trace[AngularDisplacement]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[AngularJerk], other: TimeSquared
    ) -> Trace[AngularVelocity]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[AngularMomentum], other: AngularAcceleration
    ) -> Trace[Power]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[AngularMomentum], other: AngularVelocity
    ) -> Trace[Energy]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[AngularMomentum], other: Frequency
    ) -> Trace[Torque]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[AngularMomentum], other: Proportion
    ) -> Trace[AngularMomentum]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[AngularVelocity], other: AngularMomentum
    ) -> Trace[Energy]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[AngularVelocity], other: AngularVelocity
    ) -> Trace[AngularVelocitySquared]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[AngularVelocity], other: FirstMomentOfMass
    ) -> Trace[Momentum]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[AngularVelocity], other: Frequency
    ) -> Trace[AngularAcceleration]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[AngularVelocity], other: FrequencySquared
    ) -> Trace[AngularJerk]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[AngularVelocity], other: Length
    ) -> Trace[Velocity]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[AngularVelocity], other: MomentOfInertia
    ) -> Trace[AngularMomentum]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[AngularVelocity], other: Momentum
    ) -> Trace[Force]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[AngularVelocity], other: Proportion
    ) -> Trace[AngularVelocity]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[AngularVelocity], other: Time
    ) -> Trace[AngularDisplacement]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[AngularVelocity], other: Torque
    ) -> Trace[Power]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[AngularVelocity], other: Velocity
    ) -> Trace[Acceleration]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[AngularVelocitySquared], other: Length
    ) -> Trace[Acceleration]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[AngularVelocitySquared], other: MomentOfInertia
    ) -> Trace[Energy]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[AngularVelocitySquared], other: Proportion
    ) -> Trace[AngularVelocitySquared]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[ApparentPower], other: Proportion
    ) -> Trace[ApparentPower]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Area], other: CurrentDensity
    ) -> Trace[Current]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Area], other: ElectricFieldStrengthSquared
    ) -> Trace[VoltageSquared]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Area], other: ElectricFluxDensity
    ) -> Trace[Charge]: ...
    @overload
    def __rmul__(self: _TraceOperators[Area], other: EnergyDensity) -> Trace[Force]: ...
    @overload
    def __rmul__(self: _TraceOperators[Area], other: Fluence) -> Trace[Energy]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Area], other: Frequency
    ) -> Trace[KinematicViscosity]: ...
    @overload
    def __rmul__(self: _TraceOperators[Area], other: HeatFlux) -> Trace[Power]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Area], other: Illuminance
    ) -> Trace[LuminousFlux]: ...
    @overload
    def __rmul__(self: _TraceOperators[Area], other: Length) -> Trace[Volume]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Area], other: Luminance
    ) -> Trace[LuminousIntensity]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Area], other: LuminousExposure
    ) -> Trace[LuminousEnergy]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Area], other: MagneticFluxDensity
    ) -> Trace[MagneticFlux]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Area], other: Mass
    ) -> Trace[MomentOfInertia]: ...
    @overload
    def __rmul__(self: _TraceOperators[Area], other: Pressure) -> Trace[Force]: ...
    @overload
    def __rmul__(self: _TraceOperators[Area], other: Proportion) -> Trace[Area]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Area], other: ResistancePerLength
    ) -> Trace[ElectricalResistivity]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Area], other: SurfaceActivity
    ) -> Trace[Activity]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Area], other: SurfaceChargeDensity
    ) -> Trace[Charge]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Area], other: SurfaceTension
    ) -> Trace[Energy]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Area], other: TemperatureGradient
    ) -> Trace[LengthTemperature]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Area], other: Velocity
    ) -> Trace[VolumetricFlowRate]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Area], other: VolumeChargeDensity
    ) -> Trace[LinearChargeDensity]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[BaudRate], other: Proportion
    ) -> Trace[BaudRate]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Capacitance], other: ElectricFieldStrength
    ) -> Trace[LinearChargeDensity]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Capacitance], other: ElectricFieldStrengthSquared
    ) -> Trace[SurfaceTension]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Capacitance], other: Frequency
    ) -> Trace[Conductance]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Capacitance], other: Inductance
    ) -> Trace[TimeSquared]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Capacitance], other: Proportion
    ) -> Trace[Capacitance]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Capacitance], other: Resistance
    ) -> Trace[Time]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Capacitance], other: Voltage
    ) -> Trace[Charge]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Capacitance], other: VoltageSquared
    ) -> Trace[Energy]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[CatalyticActivity], other: Proportion
    ) -> Trace[CatalyticActivity]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Charge], other: ElectricFieldStrength
    ) -> Trace[Force]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Charge], other: EntitiesPerAmount
    ) -> Trace[MolarCharge]: ...
    @overload
    def __rmul__(self: _TraceOperators[Charge], other: Frequency) -> Trace[Current]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Charge], other: MagneticFluxDensity
    ) -> Trace[MassFlowRate]: ...
    @overload
    def __rmul__(self: _TraceOperators[Charge], other: Proportion) -> Trace[Charge]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Charge], other: ReciprocalArea
    ) -> Trace[SurfaceChargeDensity]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Charge], other: Resistance
    ) -> Trace[MagneticFlux]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Charge], other: SpecificActivity
    ) -> Trace[SpecificCurrent]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Charge], other: SurfaceActivity
    ) -> Trace[CurrentDensity]: ...
    @overload
    def __rmul__(self: _TraceOperators[Charge], other: Voltage) -> Trace[Energy]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Conductance], other: ElectricFieldStrength
    ) -> Trace[MagneticFieldStrength]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Conductance], other: ElectricFieldStrengthSquared
    ) -> Trace[HeatFlux]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Conductance], other: ElectricalResistivity
    ) -> Trace[Length]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Conductance], other: Inductance
    ) -> Trace[Time]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Conductance], other: MagneticFlux
    ) -> Trace[Charge]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Conductance], other: MagneticFluxDensity
    ) -> Trace[SurfaceChargeDensity]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Conductance], other: Power
    ) -> Trace[CurrentSquared]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Conductance], other: Proportion
    ) -> Trace[Conductance]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Conductance], other: Time
    ) -> Trace[Capacitance]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Conductance], other: Voltage
    ) -> Trace[Current]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Conductance], other: VoltageSquared
    ) -> Trace[Power]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Current], other: Current
    ) -> Trace[CurrentSquared]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Current], other: Inductance
    ) -> Trace[MagneticFlux]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Current], other: MagneticFlux
    ) -> Trace[Energy]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Current], other: MagneticFluxDensity
    ) -> Trace[SurfaceTension]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Current], other: Proportion
    ) -> Trace[Current]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Current], other: ReciprocalArea
    ) -> Trace[CurrentDensity]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Current], other: Resistance
    ) -> Trace[Voltage]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Current], other: ResistancePerLength
    ) -> Trace[ElectricFieldStrength]: ...
    @overload
    def __rmul__(self: _TraceOperators[Current], other: Time) -> Trace[Charge]: ...
    @overload
    def __rmul__(self: _TraceOperators[Current], other: Voltage) -> Trace[Power]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[CurrentDensity], other: Area
    ) -> Trace[Current]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[CurrentDensity], other: ElectricalResistivity
    ) -> Trace[ElectricFieldStrength]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[CurrentDensity], other: Inductance
    ) -> Trace[MagneticFluxDensity]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[CurrentDensity], other: Length
    ) -> Trace[MagneticFieldStrength]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[CurrentDensity], other: MagneticFlux
    ) -> Trace[SurfaceTension]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[CurrentDensity], other: Proportion
    ) -> Trace[CurrentDensity]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[CurrentDensity], other: Time
    ) -> Trace[SurfaceChargeDensity]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[CurrentDensity], other: Voltage
    ) -> Trace[HeatFlux]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[CurrentSquared], other: Inductance
    ) -> Trace[Energy]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[CurrentSquared], other: Permeability
    ) -> Trace[Force]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[CurrentSquared], other: Proportion
    ) -> Trace[CurrentSquared]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[CurrentSquared], other: Resistance
    ) -> Trace[Power]: ...
    @overload
    def __rmul__(self: _TraceOperators[Data], other: Frequency) -> Trace[DataRate]: ...
    @overload
    def __rmul__(self: _TraceOperators[Data], other: Proportion) -> Trace[Data]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[DataRate], other: Proportion
    ) -> Trace[DataRate]: ...
    @overload
    def __rmul__(self: _TraceOperators[DataRate], other: Time) -> Trace[Data]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Density], other: KinematicViscosity
    ) -> Trace[DynamicViscosity]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Density], other: Molality
    ) -> Trace[MolarConcentration]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Density], other: MolarVolume
    ) -> Trace[MolarMass]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Density], other: Proportion
    ) -> Trace[Density]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Density], other: SpecificActivity
    ) -> Trace[ActivityConcentration]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Density], other: SpecificCharge
    ) -> Trace[VolumeChargeDensity]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Density], other: SpecificEnergy
    ) -> Trace[EnergyDensity]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Density], other: VelocitySquared
    ) -> Trace[Pressure]: ...
    @overload
    def __rmul__(self: _TraceOperators[Density], other: Volume) -> Trace[Mass]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Density], other: VolumetricFlowRate
    ) -> Trace[MassFlowRate]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[DynamicViscosity], other: Acceleration
    ) -> Trace[HeatFlux]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[DynamicViscosity], other: Frequency
    ) -> Trace[Stress]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[DynamicViscosity], other: KinematicViscosity
    ) -> Trace[Force]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[DynamicViscosity], other: Length
    ) -> Trace[MassFlowRate]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[DynamicViscosity], other: Proportion
    ) -> Trace[DynamicViscosity]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[DynamicViscosity], other: SpecificCharge
    ) -> Trace[MagneticFieldStrength]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[DynamicViscosity], other: SpecificHeatCapacity
    ) -> Trace[ThermalConductivity]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[DynamicViscosity], other: Velocity
    ) -> Trace[SurfaceTension]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[DynamicViscosity], other: VolumetricFlowRate
    ) -> Trace[Energy]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[ElectricFieldStrength], other: Capacitance
    ) -> Trace[LinearChargeDensity]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[ElectricFieldStrength], other: Charge
    ) -> Trace[Force]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[ElectricFieldStrength], other: Conductance
    ) -> Trace[MagneticFieldStrength]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[ElectricFieldStrength], other: ElectricFieldStrength
    ) -> Trace[ElectricFieldStrengthSquared]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[ElectricFieldStrength], other: ElectricFluxDensity
    ) -> Trace[EnergyDensity]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[ElectricFieldStrength], other: ElectricalConductivity
    ) -> Trace[CurrentDensity]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[ElectricFieldStrength], other: Length
    ) -> Trace[Voltage]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[ElectricFieldStrength], other: LinearChargeDensity
    ) -> Trace[SurfaceTension]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[ElectricFieldStrength], other: MagneticFieldStrength
    ) -> Trace[HeatFlux]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[ElectricFieldStrength], other: Permittivity
    ) -> Trace[ElectricFluxDensity]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[ElectricFieldStrength], other: Proportion
    ) -> Trace[ElectricFieldStrength]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[ElectricFieldStrength], other: SpecificCharge
    ) -> Trace[Acceleration]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[ElectricFieldStrength], other: SpecificCurrent
    ) -> Trace[Jerk]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[ElectricFieldStrengthSquared], other: Area
    ) -> Trace[VoltageSquared]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[ElectricFieldStrengthSquared], other: Capacitance
    ) -> Trace[SurfaceTension]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[ElectricFieldStrengthSquared], other: Conductance
    ) -> Trace[HeatFlux]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[ElectricFieldStrengthSquared], other: Permittivity
    ) -> Trace[EnergyDensity]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[ElectricFieldStrengthSquared], other: Proportion
    ) -> Trace[ElectricFieldStrengthSquared]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[ElectricFluxDensity], other: Area
    ) -> Trace[Charge]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[ElectricFluxDensity], other: ElectricFieldStrength
    ) -> Trace[EnergyDensity]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[ElectricFluxDensity], other: Proportion
    ) -> Trace[ElectricFluxDensity]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[ElectricalConductivity], other: ElectricFieldStrength
    ) -> Trace[CurrentDensity]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[ElectricalConductivity], other: Length
    ) -> Trace[Conductance]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[ElectricalConductivity], other: MagneticFlux
    ) -> Trace[LinearChargeDensity]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[ElectricalConductivity], other: MagneticFluxDensity
    ) -> Trace[VolumeChargeDensity]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[ElectricalConductivity], other: Proportion
    ) -> Trace[ElectricalConductivity]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[ElectricalConductivity], other: ResistancePerLength
    ) -> Trace[ReciprocalArea]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[ElectricalConductivity], other: Time
    ) -> Trace[Permittivity]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[ElectricalConductivity], other: Voltage
    ) -> Trace[MagneticFieldStrength]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[ElectricalResistivity], other: Conductance
    ) -> Trace[Length]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[ElectricalResistivity], other: CurrentDensity
    ) -> Trace[ElectricFieldStrength]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[ElectricalResistivity], other: LinearChargeDensity
    ) -> Trace[MagneticFlux]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[ElectricalResistivity], other: MagneticFieldStrength
    ) -> Trace[Voltage]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[ElectricalResistivity], other: Permittivity
    ) -> Trace[Time]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[ElectricalResistivity], other: Proportion
    ) -> Trace[ElectricalResistivity]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[ElectricalResistivity], other: ReciprocalArea
    ) -> Trace[ResistancePerLength]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[ElectricalResistivity], other: VolumeChargeDensity
    ) -> Trace[MagneticFluxDensity]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Energy], other: EntitiesPerAmount
    ) -> Trace[MolarEnergy]: ...
    @overload
    def __rmul__(self: _TraceOperators[Energy], other: Frequency) -> Trace[Power]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Energy], other: LuminousEfficacy
    ) -> Trace[LuminousEnergy]: ...
    @overload
    def __rmul__(self: _TraceOperators[Energy], other: Proportion) -> Trace[Energy]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Energy], other: ReciprocalArea
    ) -> Trace[SurfaceTension]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Energy], other: ReciprocalTemperature
    ) -> Trace[HeatCapacity]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Energy], other: SpecificActivity
    ) -> Trace[SpecificPower]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Energy], other: SurfaceActivity
    ) -> Trace[HeatFlux]: ...
    @overload
    def __rmul__(self: _TraceOperators[EnergyDensity], other: Area) -> Trace[Force]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[EnergyDensity], other: Length
    ) -> Trace[SurfaceTension]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[EnergyDensity], other: MolarVolume
    ) -> Trace[MolarEnergy]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[EnergyDensity], other: Proportion
    ) -> Trace[EnergyDensity]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[EnergyDensity], other: Time
    ) -> Trace[DynamicViscosity]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[EnergyDensity], other: Velocity
    ) -> Trace[HeatFlux]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[EnergyDensity], other: Volume
    ) -> Trace[Energy]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[EnergyDensity], other: VolumetricFlowRate
    ) -> Trace[Power]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[EntitiesPerAmount], other: Charge
    ) -> Trace[MolarCharge]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[EntitiesPerAmount], other: Energy
    ) -> Trace[MolarEnergy]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[EntitiesPerAmount], other: Entropy
    ) -> Trace[MolarEntropy]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[EntitiesPerAmount], other: HeatCapacity
    ) -> Trace[MolarHeatCapacity]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[EntitiesPerAmount], other: Mass
    ) -> Trace[MolarMass]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[EntitiesPerAmount], other: MolarFlowRate
    ) -> Trace[Frequency]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[EntitiesPerAmount], other: Proportion
    ) -> Trace[EntitiesPerAmount]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[EntitiesPerAmount], other: Volume
    ) -> Trace[MolarVolume]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Entropy], other: EntitiesPerAmount
    ) -> Trace[MolarEntropy]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Entropy], other: Proportion
    ) -> Trace[Entropy]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[EquivalentDose], other: Proportion
    ) -> Trace[EquivalentDose]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[EquivalentDoseRate], other: Proportion
    ) -> Trace[EquivalentDoseRate]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[EquivalentDoseRate], other: Time
    ) -> Trace[EquivalentDose]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Exposure], other: Proportion
    ) -> Trace[Exposure]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[ExposureRate], other: Proportion
    ) -> Trace[ExposureRate]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[ExposureRate], other: Time
    ) -> Trace[Exposure]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[FirstMomentOfMass], other: Acceleration
    ) -> Trace[Energy]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[FirstMomentOfMass], other: AngularVelocity
    ) -> Trace[Momentum]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[FirstMomentOfMass], other: FrequencySquared
    ) -> Trace[Force]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[FirstMomentOfMass], other: Jerk
    ) -> Trace[Power]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[FirstMomentOfMass], other: Length
    ) -> Trace[MomentOfInertia]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[FirstMomentOfMass], other: Proportion
    ) -> Trace[FirstMomentOfMass]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[FirstMomentOfMass], other: SpecificActivity
    ) -> Trace[Velocity]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[FirstMomentOfMass], other: SurfaceActivity
    ) -> Trace[DynamicViscosity]: ...
    @overload
    def __rmul__(self: _TraceOperators[Fluence], other: Area) -> Trace[Energy]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Fluence], other: Proportion
    ) -> Trace[Fluence]: ...
    @overload
    def __rmul__(self: _TraceOperators[Force], other: Length) -> Trace[Energy]: ...
    @overload
    def __rmul__(self: _TraceOperators[Force], other: Proportion) -> Trace[Force]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Force], other: SpecificActivity
    ) -> Trace[Jerk]: ...
    @overload
    def __rmul__(self: _TraceOperators[Force], other: Time) -> Trace[Impulse]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Force], other: TimeSquared
    ) -> Trace[FirstMomentOfMass]: ...
    @overload
    def __rmul__(self: _TraceOperators[Force], other: Velocity) -> Trace[Power]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Frequency], other: Acceleration
    ) -> Trace[Jerk]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Frequency], other: AmountOfSubstance
    ) -> Trace[MolarFlowRate]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Frequency], other: AngularAcceleration
    ) -> Trace[AngularJerk]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Frequency], other: AngularDisplacement
    ) -> Trace[AngularVelocity]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Frequency], other: AngularMomentum
    ) -> Trace[Torque]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Frequency], other: AngularVelocity
    ) -> Trace[AngularAcceleration]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Frequency], other: Area
    ) -> Trace[KinematicViscosity]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Frequency], other: Capacitance
    ) -> Trace[Conductance]: ...
    @overload
    def __rmul__(self: _TraceOperators[Frequency], other: Charge) -> Trace[Current]: ...
    @overload
    def __rmul__(self: _TraceOperators[Frequency], other: Data) -> Trace[DataRate]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Frequency], other: DynamicViscosity
    ) -> Trace[Stress]: ...
    @overload
    def __rmul__(self: _TraceOperators[Frequency], other: Energy) -> Trace[Power]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Frequency], other: Frequency
    ) -> Trace[FrequencySquared]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Frequency], other: HeatCapacity
    ) -> Trace[ThermalConductance]: ...
    @overload
    def __rmul__(self: _TraceOperators[Frequency], other: Impulse) -> Trace[Force]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Frequency], other: Inductance
    ) -> Trace[Resistance]: ...
    @overload
    def __rmul__(self: _TraceOperators[Frequency], other: Jerk) -> Trace[Snap]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Frequency], other: Length
    ) -> Trace[Velocity]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Frequency], other: LinearChargeDensity
    ) -> Trace[MagneticFieldStrength]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Frequency], other: LuminousEnergy
    ) -> Trace[LuminousFlux]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Frequency], other: LuminousExposure
    ) -> Trace[Illuminance]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Frequency], other: MagneticFlux
    ) -> Trace[Voltage]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Frequency], other: Mass
    ) -> Trace[MassFlowRate]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Frequency], other: MassFlowRate
    ) -> Trace[SurfaceTension]: ...
    @overload
    def __rmul__(self: _TraceOperators[Frequency], other: Momentum) -> Trace[Force]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Frequency], other: Permeability
    ) -> Trace[ResistancePerLength]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Frequency], other: Permittivity
    ) -> Trace[ElectricalConductivity]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Frequency], other: Proportion
    ) -> Trace[Frequency]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Frequency], other: ReciprocalArea
    ) -> Trace[SurfaceActivity]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Frequency], other: SpecificCharge
    ) -> Trace[SpecificCurrent]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Frequency], other: SpecificEnergy
    ) -> Trace[SpecificPower]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Frequency], other: SurfaceChargeDensity
    ) -> Trace[CurrentDensity]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Frequency], other: SurfaceTension
    ) -> Trace[HeatFlux]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Frequency], other: TemperatureDelta
    ) -> Trace[HeatingRate]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Frequency], other: TimeCubed
    ) -> Trace[TimeSquared]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Frequency], other: TimeFourthPower
    ) -> Trace[TimeCubed]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Frequency], other: TimeSquared
    ) -> Trace[Time]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Frequency], other: Velocity
    ) -> Trace[Acceleration]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Frequency], other: VelocitySquared
    ) -> Trace[SpecificPower]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Frequency], other: Volume
    ) -> Trace[VolumetricFlowRate]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[FrequencyDrift], other: Length
    ) -> Trace[Acceleration]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[FrequencyDrift], other: Proportion
    ) -> Trace[FrequencyDrift]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[FrequencyDrift], other: Time
    ) -> Trace[Frequency]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[FrequencySquared], other: Acceleration
    ) -> Trace[Snap]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[FrequencySquared], other: AngularDisplacement
    ) -> Trace[AngularAcceleration]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[FrequencySquared], other: AngularVelocity
    ) -> Trace[AngularJerk]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[FrequencySquared], other: FirstMomentOfMass
    ) -> Trace[Force]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[FrequencySquared], other: KinematicViscosity
    ) -> Trace[SpecificPower]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[FrequencySquared], other: Length
    ) -> Trace[Acceleration]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[FrequencySquared], other: Mass
    ) -> Trace[SurfaceTension]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[FrequencySquared], other: MassFlowRate
    ) -> Trace[HeatFlux]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[FrequencySquared], other: Proportion
    ) -> Trace[FrequencySquared]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[FrequencySquared], other: Time
    ) -> Trace[Frequency]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[FrequencySquared], other: TimeCubed
    ) -> Trace[Time]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[FrequencySquared], other: TimeFourthPower
    ) -> Trace[TimeSquared]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[FrequencySquared], other: Velocity
    ) -> Trace[Jerk]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[FuelConsumption], other: Length
    ) -> Trace[Volume]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[FuelConsumption], other: Proportion
    ) -> Trace[FuelConsumption]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[FuelEconomy], other: Proportion
    ) -> Trace[FuelEconomy]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[FuelEconomy], other: Volume
    ) -> Trace[Length]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[HeatCapacity], other: EntitiesPerAmount
    ) -> Trace[MolarHeatCapacity]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[HeatCapacity], other: Frequency
    ) -> Trace[ThermalConductance]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[HeatCapacity], other: HeatingRate
    ) -> Trace[Power]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[HeatCapacity], other: Proportion
    ) -> Trace[HeatCapacity]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[HeatCapacity], other: TemperatureDelta
    ) -> Trace[Energy]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[HeatCapacity], other: TemperatureGradient
    ) -> Trace[Force]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[HeatCapacity], other: ThermalResistance
    ) -> Trace[Time]: ...
    @overload
    def __rmul__(self: _TraceOperators[HeatFlux], other: Area) -> Trace[Power]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[HeatFlux], other: LuminousEfficacy
    ) -> Trace[Illuminance]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[HeatFlux], other: Proportion
    ) -> Trace[HeatFlux]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[HeatFlux], other: Resistance
    ) -> Trace[ElectricFieldStrengthSquared]: ...
    @overload
    def __rmul__(self: _TraceOperators[HeatFlux], other: Time) -> Trace[Fluence]: ...
    @overload
    def __rmul__(self: _TraceOperators[HeatFlux], other: TimeCubed) -> Trace[Mass]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[HeatFlux], other: TimeSquared
    ) -> Trace[MassFlowRate]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[HeatingRate], other: HeatCapacity
    ) -> Trace[Power]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[HeatingRate], other: Proportion
    ) -> Trace[HeatingRate]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[HeatingRate], other: ReciprocalTemperature
    ) -> Trace[Frequency]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[HeatingRate], other: SpecificHeatCapacity
    ) -> Trace[SpecificPower]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[HeatingRate], other: Time
    ) -> Trace[TemperatureDelta]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Illuminance], other: Area
    ) -> Trace[LuminousFlux]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Illuminance], other: Proportion
    ) -> Trace[Illuminance]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Illuminance], other: Time
    ) -> Trace[LuminousExposure]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Impedance], other: Proportion
    ) -> Trace[Impedance]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Impulse], other: Acceleration
    ) -> Trace[Power]: ...
    @overload
    def __rmul__(self: _TraceOperators[Impulse], other: Frequency) -> Trace[Force]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Impulse], other: Proportion
    ) -> Trace[Impulse]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Impulse], other: ReciprocalArea
    ) -> Trace[DynamicViscosity]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Impulse], other: SpecificActivity
    ) -> Trace[Acceleration]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Impulse], other: Time
    ) -> Trace[FirstMomentOfMass]: ...
    @overload
    def __rmul__(self: _TraceOperators[Impulse], other: Velocity) -> Trace[Energy]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Inductance], other: Capacitance
    ) -> Trace[TimeSquared]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Inductance], other: Conductance
    ) -> Trace[Time]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Inductance], other: Current
    ) -> Trace[MagneticFlux]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Inductance], other: CurrentDensity
    ) -> Trace[MagneticFluxDensity]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Inductance], other: CurrentSquared
    ) -> Trace[Energy]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Inductance], other: Frequency
    ) -> Trace[Resistance]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Inductance], other: Proportion
    ) -> Trace[Inductance]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Inductance], other: Velocity
    ) -> Trace[ElectricalResistivity]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Jerk], other: FirstMomentOfMass
    ) -> Trace[Power]: ...
    @overload
    def __rmul__(self: _TraceOperators[Jerk], other: Frequency) -> Trace[Snap]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Jerk], other: Length
    ) -> Trace[SpecificPower]: ...
    @overload
    def __rmul__(self: _TraceOperators[Jerk], other: Proportion) -> Trace[Jerk]: ...
    @overload
    def __rmul__(self: _TraceOperators[Jerk], other: Time) -> Trace[Acceleration]: ...
    @overload
    def __rmul__(self: _TraceOperators[Jerk], other: TimeCubed) -> Trace[Length]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Jerk], other: TimeSquared
    ) -> Trace[Velocity]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[KinematicViscosity], other: Density
    ) -> Trace[DynamicViscosity]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[KinematicViscosity], other: DynamicViscosity
    ) -> Trace[Force]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[KinematicViscosity], other: FrequencySquared
    ) -> Trace[SpecificPower]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[KinematicViscosity], other: Length
    ) -> Trace[VolumetricFlowRate]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[KinematicViscosity], other: LuminousExposure
    ) -> Trace[LuminousFlux]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[KinematicViscosity], other: MagneticFluxDensity
    ) -> Trace[Voltage]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[KinematicViscosity], other: MassFlowRate
    ) -> Trace[Energy]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[KinematicViscosity], other: Permeability
    ) -> Trace[ElectricalResistivity]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[KinematicViscosity], other: Proportion
    ) -> Trace[KinematicViscosity]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[KinematicViscosity], other: ReciprocalArea
    ) -> Trace[Frequency]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[KinematicViscosity], other: SurfaceActivity
    ) -> Trace[FrequencySquared]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[KinematicViscosity], other: SurfaceChargeDensity
    ) -> Trace[Current]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[KinematicViscosity], other: SurfaceTension
    ) -> Trace[Power]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[KinematicViscosity], other: Time
    ) -> Trace[Area]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[KinematicViscosity], other: VolumeChargeDensity
    ) -> Trace[MagneticFieldStrength]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Length], other: Acceleration
    ) -> Trace[SpecificEnergy]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Length], other: ActivityConcentration
    ) -> Trace[SurfaceActivity]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Length], other: AngularAcceleration
    ) -> Trace[Acceleration]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Length], other: AngularDisplacement
    ) -> Trace[Length]: ...
    @overload
    def __rmul__(self: _TraceOperators[Length], other: AngularJerk) -> Trace[Jerk]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Length], other: AngularVelocity
    ) -> Trace[Velocity]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Length], other: AngularVelocitySquared
    ) -> Trace[Acceleration]: ...
    @overload
    def __rmul__(self: _TraceOperators[Length], other: Area) -> Trace[Volume]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Length], other: CurrentDensity
    ) -> Trace[MagneticFieldStrength]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Length], other: DynamicViscosity
    ) -> Trace[MassFlowRate]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Length], other: ElectricFieldStrength
    ) -> Trace[Voltage]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Length], other: ElectricalConductivity
    ) -> Trace[Conductance]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Length], other: EnergyDensity
    ) -> Trace[SurfaceTension]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Length], other: FirstMomentOfMass
    ) -> Trace[MomentOfInertia]: ...
    @overload
    def __rmul__(self: _TraceOperators[Length], other: Force) -> Trace[Energy]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Length], other: Frequency
    ) -> Trace[Velocity]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Length], other: FrequencyDrift
    ) -> Trace[Acceleration]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Length], other: FrequencySquared
    ) -> Trace[Acceleration]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Length], other: FuelConsumption
    ) -> Trace[Volume]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Length], other: Jerk
    ) -> Trace[SpecificPower]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Length], other: KinematicViscosity
    ) -> Trace[VolumetricFlowRate]: ...
    @overload
    def __rmul__(self: _TraceOperators[Length], other: Length) -> Trace[Area]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Length], other: LinearChargeDensity
    ) -> Trace[Charge]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Length], other: MagneticFieldStrength
    ) -> Trace[Current]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Length], other: Mass
    ) -> Trace[FirstMomentOfMass]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Length], other: Permeability
    ) -> Trace[Inductance]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Length], other: Permittivity
    ) -> Trace[Capacitance]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Length], other: Pressure
    ) -> Trace[SurfaceTension]: ...
    @overload
    def __rmul__(self: _TraceOperators[Length], other: Proportion) -> Trace[Length]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Length], other: Resistance
    ) -> Trace[ElectricalResistivity]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Length], other: ResistancePerLength
    ) -> Trace[Resistance]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Length], other: SurfaceChargeDensity
    ) -> Trace[LinearChargeDensity]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Length], other: SurfaceTension
    ) -> Trace[Force]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Length], other: TemperatureDelta
    ) -> Trace[LengthTemperature]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Length], other: TemperatureGradient
    ) -> Trace[TemperatureDelta]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Length], other: ThermalConductivity
    ) -> Trace[ThermalConductance]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Length], other: Velocity
    ) -> Trace[KinematicViscosity]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Length], other: VolumeChargeDensity
    ) -> Trace[SurfaceChargeDensity]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[LengthTemperature], other: Proportion
    ) -> Trace[LengthTemperature]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[LengthTemperature], other: ReciprocalArea
    ) -> Trace[TemperatureGradient]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[LengthTemperature], other: ReciprocalTemperature
    ) -> Trace[Length]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[LengthTemperature], other: ThermalConductivity
    ) -> Trace[Power]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[LinearChargeDensity], other: ElectricFieldStrength
    ) -> Trace[SurfaceTension]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[LinearChargeDensity], other: ElectricalResistivity
    ) -> Trace[MagneticFlux]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[LinearChargeDensity], other: Frequency
    ) -> Trace[MagneticFieldStrength]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[LinearChargeDensity], other: Length
    ) -> Trace[Charge]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[LinearChargeDensity], other: MagneticFluxDensity
    ) -> Trace[DynamicViscosity]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[LinearChargeDensity], other: Proportion
    ) -> Trace[LinearChargeDensity]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[LinearChargeDensity], other: ReciprocalArea
    ) -> Trace[VolumeChargeDensity]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[LinearChargeDensity], other: ResistancePerLength
    ) -> Trace[MagneticFluxDensity]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[LinearChargeDensity], other: Velocity
    ) -> Trace[Current]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[LinearChargeDensity], other: Voltage
    ) -> Trace[Force]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Luminance], other: Area
    ) -> Trace[LuminousIntensity]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Luminance], other: Proportion
    ) -> Trace[Luminance]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Luminance], other: SolidAngle
    ) -> Trace[Illuminance]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[LuminousEfficacy], other: Energy
    ) -> Trace[LuminousEnergy]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[LuminousEfficacy], other: HeatFlux
    ) -> Trace[Illuminance]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[LuminousEfficacy], other: Power
    ) -> Trace[LuminousFlux]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[LuminousEfficacy], other: Proportion
    ) -> Trace[LuminousEfficacy]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[LuminousEfficacy], other: SurfaceTension
    ) -> Trace[LuminousExposure]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[LuminousEnergy], other: Frequency
    ) -> Trace[LuminousFlux]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[LuminousEnergy], other: Proportion
    ) -> Trace[LuminousEnergy]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[LuminousEnergy], other: ReciprocalArea
    ) -> Trace[LuminousExposure]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[LuminousEnergy], other: SurfaceActivity
    ) -> Trace[Illuminance]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[LuminousExposure], other: Area
    ) -> Trace[LuminousEnergy]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[LuminousExposure], other: Frequency
    ) -> Trace[Illuminance]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[LuminousExposure], other: KinematicViscosity
    ) -> Trace[LuminousFlux]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[LuminousExposure], other: Proportion
    ) -> Trace[LuminousExposure]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[LuminousFlux], other: Proportion
    ) -> Trace[LuminousFlux]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[LuminousFlux], other: ReciprocalArea
    ) -> Trace[Illuminance]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[LuminousFlux], other: Time
    ) -> Trace[LuminousEnergy]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[LuminousIntensity], other: Proportion
    ) -> Trace[LuminousIntensity]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[LuminousIntensity], other: ReciprocalArea
    ) -> Trace[Luminance]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[LuminousIntensity], other: SolidAngle
    ) -> Trace[LuminousFlux]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[MagneticFieldStrength], other: ElectricFieldStrength
    ) -> Trace[HeatFlux]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[MagneticFieldStrength], other: ElectricalResistivity
    ) -> Trace[Voltage]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[MagneticFieldStrength], other: Length
    ) -> Trace[Current]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[MagneticFieldStrength], other: MagneticFlux
    ) -> Trace[Force]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[MagneticFieldStrength], other: MagneticFluxDensity
    ) -> Trace[EnergyDensity]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[MagneticFieldStrength], other: Permeability
    ) -> Trace[MagneticFluxDensity]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[MagneticFieldStrength], other: Proportion
    ) -> Trace[MagneticFieldStrength]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[MagneticFieldStrength], other: Resistance
    ) -> Trace[ElectricFieldStrength]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[MagneticFieldStrength], other: Time
    ) -> Trace[LinearChargeDensity]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[MagneticFlux], other: Conductance
    ) -> Trace[Charge]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[MagneticFlux], other: Current
    ) -> Trace[Energy]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[MagneticFlux], other: CurrentDensity
    ) -> Trace[SurfaceTension]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[MagneticFlux], other: ElectricalConductivity
    ) -> Trace[LinearChargeDensity]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[MagneticFlux], other: Frequency
    ) -> Trace[Voltage]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[MagneticFlux], other: MagneticFieldStrength
    ) -> Trace[Force]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[MagneticFlux], other: Proportion
    ) -> Trace[MagneticFlux]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[MagneticFlux], other: ReciprocalArea
    ) -> Trace[MagneticFluxDensity]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[MagneticFlux], other: SpecificCharge
    ) -> Trace[KinematicViscosity]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[MagneticFlux], other: SurfaceChargeDensity
    ) -> Trace[MassFlowRate]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[MagneticFlux], other: VolumeChargeDensity
    ) -> Trace[DynamicViscosity]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[MagneticFluxDensity], other: Area
    ) -> Trace[MagneticFlux]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[MagneticFluxDensity], other: Charge
    ) -> Trace[MassFlowRate]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[MagneticFluxDensity], other: Conductance
    ) -> Trace[SurfaceChargeDensity]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[MagneticFluxDensity], other: Current
    ) -> Trace[SurfaceTension]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[MagneticFluxDensity], other: ElectricalConductivity
    ) -> Trace[VolumeChargeDensity]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[MagneticFluxDensity], other: KinematicViscosity
    ) -> Trace[Voltage]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[MagneticFluxDensity], other: LinearChargeDensity
    ) -> Trace[DynamicViscosity]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[MagneticFluxDensity], other: MagneticFieldStrength
    ) -> Trace[EnergyDensity]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[MagneticFluxDensity], other: Proportion
    ) -> Trace[MagneticFluxDensity]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[MagneticFluxDensity], other: SpecificCharge
    ) -> Trace[Frequency]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[MagneticFluxDensity], other: SpecificCurrent
    ) -> Trace[FrequencySquared]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[MagneticFluxDensity], other: Velocity
    ) -> Trace[ElectricFieldStrength]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Magnetization], other: Proportion
    ) -> Trace[Magnetization]: ...
    @overload
    def __rmul__(self: _TraceOperators[Mass], other: Acceleration) -> Trace[Force]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Mass], other: Area
    ) -> Trace[MomentOfInertia]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Mass], other: EntitiesPerAmount
    ) -> Trace[MolarMass]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Mass], other: Frequency
    ) -> Trace[MassFlowRate]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Mass], other: FrequencySquared
    ) -> Trace[SurfaceTension]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Mass], other: Length
    ) -> Trace[FirstMomentOfMass]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Mass], other: Molality
    ) -> Trace[AmountOfSubstance]: ...
    @overload
    def __rmul__(self: _TraceOperators[Mass], other: Proportion) -> Trace[Mass]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Mass], other: SpecificActivity
    ) -> Trace[Activity]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Mass], other: SpecificCharge
    ) -> Trace[Charge]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Mass], other: SpecificCurrent
    ) -> Trace[Current]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Mass], other: SpecificEnergy
    ) -> Trace[Energy]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Mass], other: SpecificEntropy
    ) -> Trace[Entropy]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Mass], other: SpecificHeatCapacity
    ) -> Trace[HeatCapacity]: ...
    @overload
    def __rmul__(self: _TraceOperators[Mass], other: SpecificPower) -> Trace[Power]: ...
    @overload
    def __rmul__(self: _TraceOperators[Mass], other: Velocity) -> Trace[Momentum]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Mass], other: VelocitySquared
    ) -> Trace[Energy]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[MassFlowRate], other: Frequency
    ) -> Trace[SurfaceTension]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[MassFlowRate], other: FrequencySquared
    ) -> Trace[HeatFlux]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[MassFlowRate], other: KinematicViscosity
    ) -> Trace[Energy]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[MassFlowRate], other: Molality
    ) -> Trace[MolarFlowRate]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[MassFlowRate], other: Proportion
    ) -> Trace[MassFlowRate]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[MassFlowRate], other: SpecificActivity
    ) -> Trace[FrequencySquared]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[MassFlowRate], other: SpecificCharge
    ) -> Trace[Current]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[MassFlowRate], other: SpecificEnergy
    ) -> Trace[Power]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[MassFlowRate], other: SpecificHeatCapacity
    ) -> Trace[ThermalConductance]: ...
    @overload
    def __rmul__(self: _TraceOperators[MassFlowRate], other: Time) -> Trace[Mass]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[MassFlowRate], other: Velocity
    ) -> Trace[Force]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[MassFlowRate], other: VelocitySquared
    ) -> Trace[Power]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Molality], other: Density
    ) -> Trace[MolarConcentration]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Molality], other: Mass
    ) -> Trace[AmountOfSubstance]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Molality], other: MassFlowRate
    ) -> Trace[MolarFlowRate]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Molality], other: MolarCharge
    ) -> Trace[SpecificCharge]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Molality], other: MolarHeatCapacity
    ) -> Trace[SpecificHeatCapacity]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Molality], other: Proportion
    ) -> Trace[Molality]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[MolarCharge], other: AmountOfSubstance
    ) -> Trace[Charge]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[MolarCharge], other: Molality
    ) -> Trace[SpecificCharge]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[MolarCharge], other: MolarConcentration
    ) -> Trace[VolumeChargeDensity]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[MolarCharge], other: MolarFlowRate
    ) -> Trace[Current]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[MolarCharge], other: Proportion
    ) -> Trace[MolarCharge]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[MolarCharge], other: Voltage
    ) -> Trace[MolarEnergy]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[MolarConcentration], other: MolarCharge
    ) -> Trace[VolumeChargeDensity]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[MolarConcentration], other: MolarMass
    ) -> Trace[Density]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[MolarConcentration], other: Proportion
    ) -> Trace[MolarConcentration]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[MolarConcentration], other: Volume
    ) -> Trace[AmountOfSubstance]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[MolarConcentration], other: VolumetricFlowRate
    ) -> Trace[MolarFlowRate]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[MolarEnergy], other: AmountOfSubstance
    ) -> Trace[Energy]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[MolarEnergy], other: MolarFlowRate
    ) -> Trace[Power]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[MolarEnergy], other: Proportion
    ) -> Trace[MolarEnergy]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[MolarEnergy], other: ReciprocalTemperature
    ) -> Trace[MolarHeatCapacity]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[MolarEntropy], other: AmountOfSubstance
    ) -> Trace[Entropy]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[MolarEntropy], other: Proportion
    ) -> Trace[MolarEntropy]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[MolarFlowRate], other: EntitiesPerAmount
    ) -> Trace[Frequency]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[MolarFlowRate], other: MolarCharge
    ) -> Trace[Current]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[MolarFlowRate], other: MolarEnergy
    ) -> Trace[Power]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[MolarFlowRate], other: MolarHeatCapacity
    ) -> Trace[ThermalConductance]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[MolarFlowRate], other: MolarMass
    ) -> Trace[MassFlowRate]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[MolarFlowRate], other: MolarVolume
    ) -> Trace[VolumetricFlowRate]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[MolarFlowRate], other: Proportion
    ) -> Trace[MolarFlowRate]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[MolarFlowRate], other: Time
    ) -> Trace[AmountOfSubstance]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[MolarHeatCapacity], other: AmountOfSubstance
    ) -> Trace[HeatCapacity]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[MolarHeatCapacity], other: Molality
    ) -> Trace[SpecificHeatCapacity]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[MolarHeatCapacity], other: MolarFlowRate
    ) -> Trace[ThermalConductance]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[MolarHeatCapacity], other: Proportion
    ) -> Trace[MolarHeatCapacity]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[MolarHeatCapacity], other: TemperatureDelta
    ) -> Trace[MolarEnergy]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[MolarMass], other: AmountOfSubstance
    ) -> Trace[Mass]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[MolarMass], other: MolarConcentration
    ) -> Trace[Density]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[MolarMass], other: MolarFlowRate
    ) -> Trace[MassFlowRate]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[MolarMass], other: Proportion
    ) -> Trace[MolarMass]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[MolarMass], other: SpecificCharge
    ) -> Trace[MolarCharge]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[MolarMass], other: SpecificEnergy
    ) -> Trace[MolarEnergy]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[MolarMass], other: SpecificHeatCapacity
    ) -> Trace[MolarHeatCapacity]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[MolarMass], other: VelocitySquared
    ) -> Trace[MolarEnergy]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[MolarVolume], other: AmountOfSubstance
    ) -> Trace[Volume]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[MolarVolume], other: Density
    ) -> Trace[MolarMass]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[MolarVolume], other: EnergyDensity
    ) -> Trace[MolarEnergy]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[MolarVolume], other: MolarFlowRate
    ) -> Trace[VolumetricFlowRate]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[MolarVolume], other: Pressure
    ) -> Trace[MolarEnergy]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[MolarVolume], other: Proportion
    ) -> Trace[MolarVolume]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[MolarVolume], other: VolumeChargeDensity
    ) -> Trace[MolarCharge]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[MomentOfInertia], other: AngularAcceleration
    ) -> Trace[Torque]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[MomentOfInertia], other: AngularVelocity
    ) -> Trace[AngularMomentum]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[MomentOfInertia], other: AngularVelocitySquared
    ) -> Trace[Energy]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[MomentOfInertia], other: Proportion
    ) -> Trace[MomentOfInertia]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Momentum], other: Acceleration
    ) -> Trace[Power]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Momentum], other: AngularVelocity
    ) -> Trace[Force]: ...
    @overload
    def __rmul__(self: _TraceOperators[Momentum], other: Frequency) -> Trace[Force]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Momentum], other: Proportion
    ) -> Trace[Momentum]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Momentum], other: ReciprocalArea
    ) -> Trace[DynamicViscosity]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Momentum], other: SpecificActivity
    ) -> Trace[Acceleration]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Momentum], other: Time
    ) -> Trace[FirstMomentOfMass]: ...
    @overload
    def __rmul__(self: _TraceOperators[Momentum], other: Velocity) -> Trace[Energy]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Permeability], other: CurrentSquared
    ) -> Trace[Force]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Permeability], other: Frequency
    ) -> Trace[ResistancePerLength]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Permeability], other: KinematicViscosity
    ) -> Trace[ElectricalResistivity]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Permeability], other: Length
    ) -> Trace[Inductance]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Permeability], other: MagneticFieldStrength
    ) -> Trace[MagneticFluxDensity]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Permeability], other: Proportion
    ) -> Trace[Permeability]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Permeability], other: Velocity
    ) -> Trace[Resistance]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Permittivity], other: ElectricFieldStrength
    ) -> Trace[ElectricFluxDensity]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Permittivity], other: ElectricFieldStrengthSquared
    ) -> Trace[EnergyDensity]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Permittivity], other: ElectricalResistivity
    ) -> Trace[Time]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Permittivity], other: Frequency
    ) -> Trace[ElectricalConductivity]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Permittivity], other: Length
    ) -> Trace[Capacitance]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Permittivity], other: Proportion
    ) -> Trace[Permittivity]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Permittivity], other: Velocity
    ) -> Trace[Conductance]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Permittivity], other: Voltage
    ) -> Trace[LinearChargeDensity]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Permittivity], other: VoltageSquared
    ) -> Trace[Force]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Power], other: Conductance
    ) -> Trace[CurrentSquared]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Power], other: LuminousEfficacy
    ) -> Trace[LuminousFlux]: ...
    @overload
    def __rmul__(self: _TraceOperators[Power], other: Proportion) -> Trace[Power]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Power], other: ReciprocalArea
    ) -> Trace[HeatFlux]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Power], other: ReciprocalTemperature
    ) -> Trace[ThermalConductance]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Power], other: Resistance
    ) -> Trace[VoltageSquared]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Power], other: ThermalResistance
    ) -> Trace[TemperatureDelta]: ...
    @overload
    def __rmul__(self: _TraceOperators[Power], other: Time) -> Trace[Energy]: ...
    @overload
    def __rmul__(self: _TraceOperators[Pressure], other: Area) -> Trace[Force]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Pressure], other: Length
    ) -> Trace[SurfaceTension]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Pressure], other: MolarVolume
    ) -> Trace[MolarEnergy]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Pressure], other: Proportion
    ) -> Trace[Pressure]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Pressure], other: Time
    ) -> Trace[DynamicViscosity]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Pressure], other: Velocity
    ) -> Trace[HeatFlux]: ...
    @overload
    def __rmul__(self: _TraceOperators[Pressure], other: Volume) -> Trace[Energy]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Pressure], other: VolumetricFlowRate
    ) -> Trace[Power]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Proportion], other: AbsorbedDose
    ) -> Trace[AbsorbedDose]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Proportion], other: AbsorbedDoseRate
    ) -> Trace[AbsorbedDoseRate]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Proportion], other: Acceleration
    ) -> Trace[Acceleration]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Proportion], other: Activity
    ) -> Trace[Activity]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Proportion], other: ActivityConcentration
    ) -> Trace[ActivityConcentration]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Proportion], other: AmountOfSubstance
    ) -> Trace[AmountOfSubstance]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Proportion], other: AngularAcceleration
    ) -> Trace[AngularAcceleration]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Proportion], other: AngularDisplacement
    ) -> Trace[AngularDisplacement]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Proportion], other: AngularJerk
    ) -> Trace[AngularJerk]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Proportion], other: AngularMomentum
    ) -> Trace[AngularMomentum]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Proportion], other: AngularVelocity
    ) -> Trace[AngularVelocity]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Proportion], other: AngularVelocitySquared
    ) -> Trace[AngularVelocitySquared]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Proportion], other: ApparentPower
    ) -> Trace[ApparentPower]: ...
    @overload
    def __rmul__(self: _TraceOperators[Proportion], other: Area) -> Trace[Area]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Proportion], other: BaudRate
    ) -> Trace[BaudRate]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Proportion], other: Capacitance
    ) -> Trace[Capacitance]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Proportion], other: CatalyticActivity
    ) -> Trace[CatalyticActivity]: ...
    @overload
    def __rmul__(self: _TraceOperators[Proportion], other: Charge) -> Trace[Charge]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Proportion], other: Conductance
    ) -> Trace[Conductance]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Proportion], other: Current
    ) -> Trace[Current]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Proportion], other: CurrentDensity
    ) -> Trace[CurrentDensity]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Proportion], other: CurrentSquared
    ) -> Trace[CurrentSquared]: ...
    @overload
    def __rmul__(self: _TraceOperators[Proportion], other: Data) -> Trace[Data]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Proportion], other: DataRate
    ) -> Trace[DataRate]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Proportion], other: Density
    ) -> Trace[Density]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Proportion], other: DynamicViscosity
    ) -> Trace[DynamicViscosity]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Proportion], other: ElectricFieldStrength
    ) -> Trace[ElectricFieldStrength]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Proportion], other: ElectricFieldStrengthSquared
    ) -> Trace[ElectricFieldStrengthSquared]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Proportion], other: ElectricFluxDensity
    ) -> Trace[ElectricFluxDensity]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Proportion], other: ElectricalConductivity
    ) -> Trace[ElectricalConductivity]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Proportion], other: ElectricalResistivity
    ) -> Trace[ElectricalResistivity]: ...
    @overload
    def __rmul__(self: _TraceOperators[Proportion], other: Energy) -> Trace[Energy]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Proportion], other: EnergyDensity
    ) -> Trace[EnergyDensity]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Proportion], other: EntitiesPerAmount
    ) -> Trace[EntitiesPerAmount]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Proportion], other: Entropy
    ) -> Trace[Entropy]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Proportion], other: EquivalentDose
    ) -> Trace[EquivalentDose]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Proportion], other: EquivalentDoseRate
    ) -> Trace[EquivalentDoseRate]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Proportion], other: Exposure
    ) -> Trace[Exposure]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Proportion], other: ExposureRate
    ) -> Trace[ExposureRate]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Proportion], other: FirstMomentOfMass
    ) -> Trace[FirstMomentOfMass]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Proportion], other: Fluence
    ) -> Trace[Fluence]: ...
    @overload
    def __rmul__(self: _TraceOperators[Proportion], other: Force) -> Trace[Force]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Proportion], other: Frequency
    ) -> Trace[Frequency]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Proportion], other: FrequencyDrift
    ) -> Trace[FrequencyDrift]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Proportion], other: FrequencySquared
    ) -> Trace[FrequencySquared]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Proportion], other: FuelConsumption
    ) -> Trace[FuelConsumption]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Proportion], other: FuelEconomy
    ) -> Trace[FuelEconomy]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Proportion], other: HeatCapacity
    ) -> Trace[HeatCapacity]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Proportion], other: HeatFlux
    ) -> Trace[HeatFlux]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Proportion], other: HeatingRate
    ) -> Trace[HeatingRate]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Proportion], other: Illuminance
    ) -> Trace[Illuminance]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Proportion], other: Impedance
    ) -> Trace[Impedance]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Proportion], other: Impulse
    ) -> Trace[Impulse]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Proportion], other: Inductance
    ) -> Trace[Inductance]: ...
    @overload
    def __rmul__(self: _TraceOperators[Proportion], other: Jerk) -> Trace[Jerk]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Proportion], other: KinematicViscosity
    ) -> Trace[KinematicViscosity]: ...
    @overload
    def __rmul__(self: _TraceOperators[Proportion], other: Length) -> Trace[Length]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Proportion], other: LengthTemperature
    ) -> Trace[LengthTemperature]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Proportion], other: LinearChargeDensity
    ) -> Trace[LinearChargeDensity]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Proportion], other: Luminance
    ) -> Trace[Luminance]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Proportion], other: LuminousEfficacy
    ) -> Trace[LuminousEfficacy]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Proportion], other: LuminousEnergy
    ) -> Trace[LuminousEnergy]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Proportion], other: LuminousExposure
    ) -> Trace[LuminousExposure]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Proportion], other: LuminousFlux
    ) -> Trace[LuminousFlux]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Proportion], other: LuminousIntensity
    ) -> Trace[LuminousIntensity]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Proportion], other: MagneticFieldStrength
    ) -> Trace[MagneticFieldStrength]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Proportion], other: MagneticFlux
    ) -> Trace[MagneticFlux]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Proportion], other: MagneticFluxDensity
    ) -> Trace[MagneticFluxDensity]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Proportion], other: Magnetization
    ) -> Trace[Magnetization]: ...
    @overload
    def __rmul__(self: _TraceOperators[Proportion], other: Mass) -> Trace[Mass]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Proportion], other: MassFlowRate
    ) -> Trace[MassFlowRate]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Proportion], other: Molality
    ) -> Trace[Molality]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Proportion], other: MolarCharge
    ) -> Trace[MolarCharge]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Proportion], other: MolarConcentration
    ) -> Trace[MolarConcentration]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Proportion], other: MolarEnergy
    ) -> Trace[MolarEnergy]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Proportion], other: MolarEntropy
    ) -> Trace[MolarEntropy]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Proportion], other: MolarFlowRate
    ) -> Trace[MolarFlowRate]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Proportion], other: MolarHeatCapacity
    ) -> Trace[MolarHeatCapacity]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Proportion], other: MolarMass
    ) -> Trace[MolarMass]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Proportion], other: MolarVolume
    ) -> Trace[MolarVolume]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Proportion], other: MomentOfInertia
    ) -> Trace[MomentOfInertia]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Proportion], other: Momentum
    ) -> Trace[Momentum]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Proportion], other: Permeability
    ) -> Trace[Permeability]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Proportion], other: Permittivity
    ) -> Trace[Permittivity]: ...
    @overload
    def __rmul__(self: _TraceOperators[Proportion], other: Power) -> Trace[Power]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Proportion], other: Pressure
    ) -> Trace[Pressure]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Proportion], other: Proportion
    ) -> Trace[Proportion]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Proportion], other: Reactance
    ) -> Trace[Reactance]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Proportion], other: ReactivePower
    ) -> Trace[ReactivePower]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Proportion], other: ReciprocalArea
    ) -> Trace[ReciprocalArea]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Proportion], other: ReciprocalTemperature
    ) -> Trace[ReciprocalTemperature]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Proportion], other: Resistance
    ) -> Trace[Resistance]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Proportion], other: ResistancePerLength
    ) -> Trace[ResistancePerLength]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Proportion], other: SampleRate
    ) -> Trace[SampleRate]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Proportion], other: SamplingPeriod
    ) -> Trace[SamplingPeriod]: ...
    @overload
    def __rmul__(self: _TraceOperators[Proportion], other: Snap) -> Trace[Snap]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Proportion], other: SolidAngle
    ) -> Trace[SolidAngle]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Proportion], other: SpecificActivity
    ) -> Trace[SpecificActivity]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Proportion], other: SpecificCharge
    ) -> Trace[SpecificCharge]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Proportion], other: SpecificCurrent
    ) -> Trace[SpecificCurrent]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Proportion], other: SpecificEnergy
    ) -> Trace[SpecificEnergy]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Proportion], other: SpecificEntropy
    ) -> Trace[SpecificEntropy]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Proportion], other: SpecificHeatCapacity
    ) -> Trace[SpecificHeatCapacity]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Proportion], other: SpecificPower
    ) -> Trace[SpecificPower]: ...
    @overload
    def __rmul__(self: _TraceOperators[Proportion], other: Stress) -> Trace[Stress]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Proportion], other: SurfaceActivity
    ) -> Trace[SurfaceActivity]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Proportion], other: SurfaceChargeDensity
    ) -> Trace[SurfaceChargeDensity]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Proportion], other: SurfaceTension
    ) -> Trace[SurfaceTension]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Proportion], other: TemperatureDelta
    ) -> Trace[TemperatureDelta]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Proportion], other: TemperatureGradient
    ) -> Trace[TemperatureGradient]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Proportion], other: ThermalConductance
    ) -> Trace[ThermalConductance]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Proportion], other: ThermalConductivity
    ) -> Trace[ThermalConductivity]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Proportion], other: ThermalResistance
    ) -> Trace[ThermalResistance]: ...
    @overload
    def __rmul__(self: _TraceOperators[Proportion], other: Time) -> Trace[Time]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Proportion], other: TimeCubed
    ) -> Trace[TimeCubed]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Proportion], other: TimeFourthPower
    ) -> Trace[TimeFourthPower]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Proportion], other: TimeSquared
    ) -> Trace[TimeSquared]: ...
    @overload
    def __rmul__(self: _TraceOperators[Proportion], other: Torque) -> Trace[Torque]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Proportion], other: Velocity
    ) -> Trace[Velocity]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Proportion], other: VelocitySquared
    ) -> Trace[VelocitySquared]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Proportion], other: Voltage
    ) -> Trace[Voltage]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Proportion], other: VoltageSquared
    ) -> Trace[VoltageSquared]: ...
    @overload
    def __rmul__(self: _TraceOperators[Proportion], other: Volume) -> Trace[Volume]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Proportion], other: VolumeChargeDensity
    ) -> Trace[VolumeChargeDensity]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Proportion], other: VolumetricFlowRate
    ) -> Trace[VolumetricFlowRate]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Reactance], other: Proportion
    ) -> Trace[Reactance]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[ReactivePower], other: Proportion
    ) -> Trace[ReactivePower]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[ReciprocalArea], other: Charge
    ) -> Trace[SurfaceChargeDensity]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[ReciprocalArea], other: Current
    ) -> Trace[CurrentDensity]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[ReciprocalArea], other: ElectricalResistivity
    ) -> Trace[ResistancePerLength]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[ReciprocalArea], other: Energy
    ) -> Trace[SurfaceTension]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[ReciprocalArea], other: Frequency
    ) -> Trace[SurfaceActivity]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[ReciprocalArea], other: Impulse
    ) -> Trace[DynamicViscosity]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[ReciprocalArea], other: KinematicViscosity
    ) -> Trace[Frequency]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[ReciprocalArea], other: LengthTemperature
    ) -> Trace[TemperatureGradient]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[ReciprocalArea], other: LinearChargeDensity
    ) -> Trace[VolumeChargeDensity]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[ReciprocalArea], other: LuminousEnergy
    ) -> Trace[LuminousExposure]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[ReciprocalArea], other: LuminousFlux
    ) -> Trace[Illuminance]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[ReciprocalArea], other: LuminousIntensity
    ) -> Trace[Luminance]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[ReciprocalArea], other: MagneticFlux
    ) -> Trace[MagneticFluxDensity]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[ReciprocalArea], other: Momentum
    ) -> Trace[DynamicViscosity]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[ReciprocalArea], other: Power
    ) -> Trace[HeatFlux]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[ReciprocalArea], other: Proportion
    ) -> Trace[ReciprocalArea]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[ReciprocalArea], other: SpecificEnergy
    ) -> Trace[FrequencySquared]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[ReciprocalArea], other: VelocitySquared
    ) -> Trace[FrequencySquared]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[ReciprocalArea], other: VoltageSquared
    ) -> Trace[ElectricFieldStrengthSquared]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[ReciprocalArea], other: Volume
    ) -> Trace[Length]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[ReciprocalArea], other: VolumetricFlowRate
    ) -> Trace[Velocity]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[ReciprocalTemperature], other: Energy
    ) -> Trace[HeatCapacity]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[ReciprocalTemperature], other: HeatingRate
    ) -> Trace[Frequency]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[ReciprocalTemperature], other: LengthTemperature
    ) -> Trace[Length]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[ReciprocalTemperature], other: MolarEnergy
    ) -> Trace[MolarHeatCapacity]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[ReciprocalTemperature], other: Power
    ) -> Trace[ThermalConductance]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[ReciprocalTemperature], other: Proportion
    ) -> Trace[ReciprocalTemperature]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[ReciprocalTemperature], other: SpecificEnergy
    ) -> Trace[SpecificHeatCapacity]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[ReciprocalTemperature], other: VelocitySquared
    ) -> Trace[SpecificHeatCapacity]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Resistance], other: Capacitance
    ) -> Trace[Time]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Resistance], other: Charge
    ) -> Trace[MagneticFlux]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Resistance], other: Current
    ) -> Trace[Voltage]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Resistance], other: CurrentSquared
    ) -> Trace[Power]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Resistance], other: HeatFlux
    ) -> Trace[ElectricFieldStrengthSquared]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Resistance], other: Length
    ) -> Trace[ElectricalResistivity]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Resistance], other: MagneticFieldStrength
    ) -> Trace[ElectricFieldStrength]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Resistance], other: Power
    ) -> Trace[VoltageSquared]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Resistance], other: Proportion
    ) -> Trace[Resistance]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Resistance], other: SurfaceChargeDensity
    ) -> Trace[MagneticFluxDensity]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Resistance], other: Time
    ) -> Trace[Inductance]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[ResistancePerLength], other: Area
    ) -> Trace[ElectricalResistivity]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[ResistancePerLength], other: Current
    ) -> Trace[ElectricFieldStrength]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[ResistancePerLength], other: ElectricalConductivity
    ) -> Trace[ReciprocalArea]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[ResistancePerLength], other: Length
    ) -> Trace[Resistance]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[ResistancePerLength], other: LinearChargeDensity
    ) -> Trace[MagneticFluxDensity]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[ResistancePerLength], other: Proportion
    ) -> Trace[ResistancePerLength]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[ResistancePerLength], other: Time
    ) -> Trace[Permeability]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[SampleRate], other: Proportion
    ) -> Trace[SampleRate]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[SamplingPeriod], other: Proportion
    ) -> Trace[SamplingPeriod]: ...
    @overload
    def __rmul__(self: _TraceOperators[Snap], other: Proportion) -> Trace[Snap]: ...
    @overload
    def __rmul__(self: _TraceOperators[Snap], other: Time) -> Trace[Jerk]: ...
    @overload
    def __rmul__(self: _TraceOperators[Snap], other: TimeCubed) -> Trace[Velocity]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Snap], other: TimeFourthPower
    ) -> Trace[Length]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Snap], other: TimeSquared
    ) -> Trace[Acceleration]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[SolidAngle], other: Luminance
    ) -> Trace[Illuminance]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[SolidAngle], other: LuminousIntensity
    ) -> Trace[LuminousFlux]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[SolidAngle], other: Proportion
    ) -> Trace[SolidAngle]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[SpecificActivity], other: Charge
    ) -> Trace[SpecificCurrent]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[SpecificActivity], other: Density
    ) -> Trace[ActivityConcentration]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[SpecificActivity], other: Energy
    ) -> Trace[SpecificPower]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[SpecificActivity], other: FirstMomentOfMass
    ) -> Trace[Velocity]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[SpecificActivity], other: Force
    ) -> Trace[Jerk]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[SpecificActivity], other: Impulse
    ) -> Trace[Acceleration]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[SpecificActivity], other: Mass
    ) -> Trace[Activity]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[SpecificActivity], other: MassFlowRate
    ) -> Trace[FrequencySquared]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[SpecificActivity], other: Momentum
    ) -> Trace[Acceleration]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[SpecificActivity], other: Proportion
    ) -> Trace[SpecificActivity]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[SpecificCharge], other: Density
    ) -> Trace[VolumeChargeDensity]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[SpecificCharge], other: DynamicViscosity
    ) -> Trace[MagneticFieldStrength]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[SpecificCharge], other: ElectricFieldStrength
    ) -> Trace[Acceleration]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[SpecificCharge], other: Frequency
    ) -> Trace[SpecificCurrent]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[SpecificCharge], other: MagneticFlux
    ) -> Trace[KinematicViscosity]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[SpecificCharge], other: MagneticFluxDensity
    ) -> Trace[Frequency]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[SpecificCharge], other: Mass
    ) -> Trace[Charge]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[SpecificCharge], other: MassFlowRate
    ) -> Trace[Current]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[SpecificCharge], other: MolarMass
    ) -> Trace[MolarCharge]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[SpecificCharge], other: Proportion
    ) -> Trace[SpecificCharge]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[SpecificCurrent], other: ElectricFieldStrength
    ) -> Trace[Jerk]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[SpecificCurrent], other: MagneticFluxDensity
    ) -> Trace[FrequencySquared]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[SpecificCurrent], other: Mass
    ) -> Trace[Current]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[SpecificCurrent], other: Proportion
    ) -> Trace[SpecificCurrent]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[SpecificCurrent], other: Time
    ) -> Trace[SpecificCharge]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[SpecificCurrent], other: Voltage
    ) -> Trace[SpecificPower]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[SpecificEnergy], other: Density
    ) -> Trace[EnergyDensity]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[SpecificEnergy], other: Frequency
    ) -> Trace[SpecificPower]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[SpecificEnergy], other: Mass
    ) -> Trace[Energy]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[SpecificEnergy], other: MassFlowRate
    ) -> Trace[Power]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[SpecificEnergy], other: MolarMass
    ) -> Trace[MolarEnergy]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[SpecificEnergy], other: Proportion
    ) -> Trace[SpecificEnergy]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[SpecificEnergy], other: ReciprocalArea
    ) -> Trace[FrequencySquared]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[SpecificEnergy], other: ReciprocalTemperature
    ) -> Trace[SpecificHeatCapacity]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[SpecificEnergy], other: Time
    ) -> Trace[KinematicViscosity]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[SpecificEnergy], other: TimeSquared
    ) -> Trace[Area]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[SpecificEntropy], other: Mass
    ) -> Trace[Entropy]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[SpecificEntropy], other: Proportion
    ) -> Trace[SpecificEntropy]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[SpecificHeatCapacity], other: DynamicViscosity
    ) -> Trace[ThermalConductivity]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[SpecificHeatCapacity], other: HeatingRate
    ) -> Trace[SpecificPower]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[SpecificHeatCapacity], other: Mass
    ) -> Trace[HeatCapacity]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[SpecificHeatCapacity], other: MassFlowRate
    ) -> Trace[ThermalConductance]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[SpecificHeatCapacity], other: MolarMass
    ) -> Trace[MolarHeatCapacity]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[SpecificHeatCapacity], other: Proportion
    ) -> Trace[SpecificHeatCapacity]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[SpecificHeatCapacity], other: TemperatureDelta
    ) -> Trace[SpecificEnergy]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[SpecificHeatCapacity], other: TemperatureGradient
    ) -> Trace[Acceleration]: ...
    @overload
    def __rmul__(self: _TraceOperators[SpecificPower], other: Mass) -> Trace[Power]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[SpecificPower], other: Proportion
    ) -> Trace[SpecificPower]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[SpecificPower], other: Time
    ) -> Trace[SpecificEnergy]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[SpecificPower], other: TimeCubed
    ) -> Trace[Area]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[SpecificPower], other: TimeSquared
    ) -> Trace[KinematicViscosity]: ...
    @overload
    def __rmul__(self: _TraceOperators[Stress], other: Proportion) -> Trace[Stress]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Stress], other: Time
    ) -> Trace[DynamicViscosity]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[SurfaceActivity], other: Area
    ) -> Trace[Activity]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[SurfaceActivity], other: Charge
    ) -> Trace[CurrentDensity]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[SurfaceActivity], other: Energy
    ) -> Trace[HeatFlux]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[SurfaceActivity], other: FirstMomentOfMass
    ) -> Trace[DynamicViscosity]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[SurfaceActivity], other: KinematicViscosity
    ) -> Trace[FrequencySquared]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[SurfaceActivity], other: LuminousEnergy
    ) -> Trace[Illuminance]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[SurfaceActivity], other: Proportion
    ) -> Trace[SurfaceActivity]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[SurfaceActivity], other: Time
    ) -> Trace[ReciprocalArea]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[SurfaceActivity], other: Volume
    ) -> Trace[Velocity]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[SurfaceActivity], other: VolumetricFlowRate
    ) -> Trace[Acceleration]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[SurfaceChargeDensity], other: Area
    ) -> Trace[Charge]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[SurfaceChargeDensity], other: Frequency
    ) -> Trace[CurrentDensity]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[SurfaceChargeDensity], other: KinematicViscosity
    ) -> Trace[Current]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[SurfaceChargeDensity], other: Length
    ) -> Trace[LinearChargeDensity]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[SurfaceChargeDensity], other: MagneticFlux
    ) -> Trace[MassFlowRate]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[SurfaceChargeDensity], other: Proportion
    ) -> Trace[SurfaceChargeDensity]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[SurfaceChargeDensity], other: Resistance
    ) -> Trace[MagneticFluxDensity]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[SurfaceChargeDensity], other: Velocity
    ) -> Trace[MagneticFieldStrength]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[SurfaceChargeDensity], other: Voltage
    ) -> Trace[SurfaceTension]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[SurfaceTension], other: Area
    ) -> Trace[Energy]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[SurfaceTension], other: Frequency
    ) -> Trace[HeatFlux]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[SurfaceTension], other: KinematicViscosity
    ) -> Trace[Power]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[SurfaceTension], other: Length
    ) -> Trace[Force]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[SurfaceTension], other: LuminousEfficacy
    ) -> Trace[LuminousExposure]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[SurfaceTension], other: Proportion
    ) -> Trace[SurfaceTension]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[SurfaceTension], other: Time
    ) -> Trace[MassFlowRate]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[SurfaceTension], other: TimeSquared
    ) -> Trace[Mass]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[TemperatureDelta], other: Frequency
    ) -> Trace[HeatingRate]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[TemperatureDelta], other: HeatCapacity
    ) -> Trace[Energy]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[TemperatureDelta], other: Length
    ) -> Trace[LengthTemperature]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[TemperatureDelta], other: MolarHeatCapacity
    ) -> Trace[MolarEnergy]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[TemperatureDelta], other: Proportion
    ) -> Trace[TemperatureDelta]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[TemperatureDelta], other: SpecificHeatCapacity
    ) -> Trace[SpecificEnergy]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[TemperatureDelta], other: ThermalConductance
    ) -> Trace[Power]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[TemperatureGradient], other: Area
    ) -> Trace[LengthTemperature]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[TemperatureGradient], other: HeatCapacity
    ) -> Trace[Force]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[TemperatureGradient], other: Length
    ) -> Trace[TemperatureDelta]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[TemperatureGradient], other: Proportion
    ) -> Trace[TemperatureGradient]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[TemperatureGradient], other: SpecificHeatCapacity
    ) -> Trace[Acceleration]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[TemperatureGradient], other: ThermalConductivity
    ) -> Trace[HeatFlux]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[TemperatureGradient], other: Velocity
    ) -> Trace[HeatingRate]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[ThermalConductance], other: Proportion
    ) -> Trace[ThermalConductance]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[ThermalConductance], other: TemperatureDelta
    ) -> Trace[Power]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[ThermalConductance], other: Time
    ) -> Trace[HeatCapacity]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[ThermalConductivity], other: Length
    ) -> Trace[ThermalConductance]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[ThermalConductivity], other: LengthTemperature
    ) -> Trace[Power]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[ThermalConductivity], other: Proportion
    ) -> Trace[ThermalConductivity]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[ThermalConductivity], other: TemperatureGradient
    ) -> Trace[HeatFlux]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[ThermalResistance], other: HeatCapacity
    ) -> Trace[Time]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[ThermalResistance], other: Power
    ) -> Trace[TemperatureDelta]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[ThermalResistance], other: Proportion
    ) -> Trace[ThermalResistance]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Time], other: AbsorbedDoseRate
    ) -> Trace[AbsorbedDose]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Time], other: Acceleration
    ) -> Trace[Velocity]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Time], other: AngularAcceleration
    ) -> Trace[AngularVelocity]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Time], other: AngularJerk
    ) -> Trace[AngularAcceleration]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Time], other: AngularVelocity
    ) -> Trace[AngularDisplacement]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Time], other: Conductance
    ) -> Trace[Capacitance]: ...
    @overload
    def __rmul__(self: _TraceOperators[Time], other: Current) -> Trace[Charge]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Time], other: CurrentDensity
    ) -> Trace[SurfaceChargeDensity]: ...
    @overload
    def __rmul__(self: _TraceOperators[Time], other: DataRate) -> Trace[Data]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Time], other: ElectricalConductivity
    ) -> Trace[Permittivity]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Time], other: EnergyDensity
    ) -> Trace[DynamicViscosity]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Time], other: EquivalentDoseRate
    ) -> Trace[EquivalentDose]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Time], other: ExposureRate
    ) -> Trace[Exposure]: ...
    @overload
    def __rmul__(self: _TraceOperators[Time], other: Force) -> Trace[Impulse]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Time], other: FrequencyDrift
    ) -> Trace[Frequency]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Time], other: FrequencySquared
    ) -> Trace[Frequency]: ...
    @overload
    def __rmul__(self: _TraceOperators[Time], other: HeatFlux) -> Trace[Fluence]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Time], other: HeatingRate
    ) -> Trace[TemperatureDelta]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Time], other: Illuminance
    ) -> Trace[LuminousExposure]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Time], other: Impulse
    ) -> Trace[FirstMomentOfMass]: ...
    @overload
    def __rmul__(self: _TraceOperators[Time], other: Jerk) -> Trace[Acceleration]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Time], other: KinematicViscosity
    ) -> Trace[Area]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Time], other: LuminousFlux
    ) -> Trace[LuminousEnergy]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Time], other: MagneticFieldStrength
    ) -> Trace[LinearChargeDensity]: ...
    @overload
    def __rmul__(self: _TraceOperators[Time], other: MassFlowRate) -> Trace[Mass]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Time], other: MolarFlowRate
    ) -> Trace[AmountOfSubstance]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Time], other: Momentum
    ) -> Trace[FirstMomentOfMass]: ...
    @overload
    def __rmul__(self: _TraceOperators[Time], other: Power) -> Trace[Energy]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Time], other: Pressure
    ) -> Trace[DynamicViscosity]: ...
    @overload
    def __rmul__(self: _TraceOperators[Time], other: Proportion) -> Trace[Time]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Time], other: Resistance
    ) -> Trace[Inductance]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Time], other: ResistancePerLength
    ) -> Trace[Permeability]: ...
    @overload
    def __rmul__(self: _TraceOperators[Time], other: Snap) -> Trace[Jerk]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Time], other: SpecificCurrent
    ) -> Trace[SpecificCharge]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Time], other: SpecificEnergy
    ) -> Trace[KinematicViscosity]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Time], other: SpecificPower
    ) -> Trace[SpecificEnergy]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Time], other: Stress
    ) -> Trace[DynamicViscosity]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Time], other: SurfaceActivity
    ) -> Trace[ReciprocalArea]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Time], other: SurfaceTension
    ) -> Trace[MassFlowRate]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Time], other: ThermalConductance
    ) -> Trace[HeatCapacity]: ...
    @overload
    def __rmul__(self: _TraceOperators[Time], other: Time) -> Trace[TimeSquared]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Time], other: TimeCubed
    ) -> Trace[TimeFourthPower]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Time], other: TimeSquared
    ) -> Trace[TimeCubed]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Time], other: Torque
    ) -> Trace[AngularMomentum]: ...
    @overload
    def __rmul__(self: _TraceOperators[Time], other: Velocity) -> Trace[Length]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Time], other: VelocitySquared
    ) -> Trace[KinematicViscosity]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Time], other: Voltage
    ) -> Trace[MagneticFlux]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Time], other: VolumetricFlowRate
    ) -> Trace[Volume]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[TimeCubed], other: AngularJerk
    ) -> Trace[AngularDisplacement]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[TimeCubed], other: Frequency
    ) -> Trace[TimeSquared]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[TimeCubed], other: FrequencySquared
    ) -> Trace[Time]: ...
    @overload
    def __rmul__(self: _TraceOperators[TimeCubed], other: HeatFlux) -> Trace[Mass]: ...
    @overload
    def __rmul__(self: _TraceOperators[TimeCubed], other: Jerk) -> Trace[Length]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[TimeCubed], other: Proportion
    ) -> Trace[TimeCubed]: ...
    @overload
    def __rmul__(self: _TraceOperators[TimeCubed], other: Snap) -> Trace[Velocity]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[TimeCubed], other: SpecificPower
    ) -> Trace[Area]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[TimeCubed], other: Time
    ) -> Trace[TimeFourthPower]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[TimeFourthPower], other: Frequency
    ) -> Trace[TimeCubed]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[TimeFourthPower], other: FrequencySquared
    ) -> Trace[TimeSquared]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[TimeFourthPower], other: Proportion
    ) -> Trace[TimeFourthPower]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[TimeFourthPower], other: Snap
    ) -> Trace[Length]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[TimeSquared], other: Acceleration
    ) -> Trace[Length]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[TimeSquared], other: AngularAcceleration
    ) -> Trace[AngularDisplacement]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[TimeSquared], other: AngularJerk
    ) -> Trace[AngularVelocity]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[TimeSquared], other: Force
    ) -> Trace[FirstMomentOfMass]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[TimeSquared], other: Frequency
    ) -> Trace[Time]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[TimeSquared], other: HeatFlux
    ) -> Trace[MassFlowRate]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[TimeSquared], other: Jerk
    ) -> Trace[Velocity]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[TimeSquared], other: Proportion
    ) -> Trace[TimeSquared]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[TimeSquared], other: Snap
    ) -> Trace[Acceleration]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[TimeSquared], other: SpecificEnergy
    ) -> Trace[Area]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[TimeSquared], other: SpecificPower
    ) -> Trace[KinematicViscosity]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[TimeSquared], other: SurfaceTension
    ) -> Trace[Mass]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[TimeSquared], other: Time
    ) -> Trace[TimeCubed]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[TimeSquared], other: TimeSquared
    ) -> Trace[TimeFourthPower]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[TimeSquared], other: VelocitySquared
    ) -> Trace[Area]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Torque], other: AngularDisplacement
    ) -> Trace[Energy]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Torque], other: AngularVelocity
    ) -> Trace[Power]: ...
    @overload
    def __rmul__(self: _TraceOperators[Torque], other: Proportion) -> Trace[Torque]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Torque], other: Time
    ) -> Trace[AngularMomentum]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Velocity], other: Acceleration
    ) -> Trace[SpecificPower]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Velocity], other: AngularVelocity
    ) -> Trace[Acceleration]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Velocity], other: Area
    ) -> Trace[VolumetricFlowRate]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Velocity], other: DynamicViscosity
    ) -> Trace[SurfaceTension]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Velocity], other: EnergyDensity
    ) -> Trace[HeatFlux]: ...
    @overload
    def __rmul__(self: _TraceOperators[Velocity], other: Force) -> Trace[Power]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Velocity], other: Frequency
    ) -> Trace[Acceleration]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Velocity], other: FrequencySquared
    ) -> Trace[Jerk]: ...
    @overload
    def __rmul__(self: _TraceOperators[Velocity], other: Impulse) -> Trace[Energy]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Velocity], other: Inductance
    ) -> Trace[ElectricalResistivity]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Velocity], other: Length
    ) -> Trace[KinematicViscosity]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Velocity], other: LinearChargeDensity
    ) -> Trace[Current]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Velocity], other: MagneticFluxDensity
    ) -> Trace[ElectricFieldStrength]: ...
    @overload
    def __rmul__(self: _TraceOperators[Velocity], other: Mass) -> Trace[Momentum]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Velocity], other: MassFlowRate
    ) -> Trace[Force]: ...
    @overload
    def __rmul__(self: _TraceOperators[Velocity], other: Momentum) -> Trace[Energy]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Velocity], other: Permeability
    ) -> Trace[Resistance]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Velocity], other: Permittivity
    ) -> Trace[Conductance]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Velocity], other: Pressure
    ) -> Trace[HeatFlux]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Velocity], other: Proportion
    ) -> Trace[Velocity]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Velocity], other: SurfaceChargeDensity
    ) -> Trace[MagneticFieldStrength]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Velocity], other: TemperatureGradient
    ) -> Trace[HeatingRate]: ...
    @overload
    def __rmul__(self: _TraceOperators[Velocity], other: Time) -> Trace[Length]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Velocity], other: Velocity
    ) -> Trace[VelocitySquared]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Velocity], other: VolumeChargeDensity
    ) -> Trace[CurrentDensity]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[VelocitySquared], other: Density
    ) -> Trace[Pressure]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[VelocitySquared], other: Frequency
    ) -> Trace[SpecificPower]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[VelocitySquared], other: Mass
    ) -> Trace[Energy]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[VelocitySquared], other: MassFlowRate
    ) -> Trace[Power]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[VelocitySquared], other: MolarMass
    ) -> Trace[MolarEnergy]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[VelocitySquared], other: Proportion
    ) -> Trace[VelocitySquared]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[VelocitySquared], other: ReciprocalArea
    ) -> Trace[FrequencySquared]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[VelocitySquared], other: ReciprocalTemperature
    ) -> Trace[SpecificHeatCapacity]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[VelocitySquared], other: Time
    ) -> Trace[KinematicViscosity]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[VelocitySquared], other: TimeSquared
    ) -> Trace[Area]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Voltage], other: Capacitance
    ) -> Trace[Charge]: ...
    @overload
    def __rmul__(self: _TraceOperators[Voltage], other: Charge) -> Trace[Energy]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Voltage], other: Conductance
    ) -> Trace[Current]: ...
    @overload
    def __rmul__(self: _TraceOperators[Voltage], other: Current) -> Trace[Power]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Voltage], other: CurrentDensity
    ) -> Trace[HeatFlux]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Voltage], other: ElectricalConductivity
    ) -> Trace[MagneticFieldStrength]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Voltage], other: LinearChargeDensity
    ) -> Trace[Force]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Voltage], other: MolarCharge
    ) -> Trace[MolarEnergy]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Voltage], other: Permittivity
    ) -> Trace[LinearChargeDensity]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Voltage], other: Proportion
    ) -> Trace[Voltage]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Voltage], other: SpecificCurrent
    ) -> Trace[SpecificPower]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Voltage], other: SurfaceChargeDensity
    ) -> Trace[SurfaceTension]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Voltage], other: Time
    ) -> Trace[MagneticFlux]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Voltage], other: Voltage
    ) -> Trace[VoltageSquared]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[VoltageSquared], other: Capacitance
    ) -> Trace[Energy]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[VoltageSquared], other: Conductance
    ) -> Trace[Power]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[VoltageSquared], other: Permittivity
    ) -> Trace[Force]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[VoltageSquared], other: Proportion
    ) -> Trace[VoltageSquared]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[VoltageSquared], other: ReciprocalArea
    ) -> Trace[ElectricFieldStrengthSquared]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Volume], other: ActivityConcentration
    ) -> Trace[Activity]: ...
    @overload
    def __rmul__(self: _TraceOperators[Volume], other: Density) -> Trace[Mass]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Volume], other: EnergyDensity
    ) -> Trace[Energy]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Volume], other: EntitiesPerAmount
    ) -> Trace[MolarVolume]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Volume], other: Frequency
    ) -> Trace[VolumetricFlowRate]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Volume], other: FuelEconomy
    ) -> Trace[Length]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Volume], other: MolarConcentration
    ) -> Trace[AmountOfSubstance]: ...
    @overload
    def __rmul__(self: _TraceOperators[Volume], other: Pressure) -> Trace[Energy]: ...
    @overload
    def __rmul__(self: _TraceOperators[Volume], other: Proportion) -> Trace[Volume]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Volume], other: ReciprocalArea
    ) -> Trace[Length]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Volume], other: SurfaceActivity
    ) -> Trace[Velocity]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[Volume], other: VolumeChargeDensity
    ) -> Trace[Charge]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[VolumeChargeDensity], other: Area
    ) -> Trace[LinearChargeDensity]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[VolumeChargeDensity], other: ElectricalResistivity
    ) -> Trace[MagneticFluxDensity]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[VolumeChargeDensity], other: KinematicViscosity
    ) -> Trace[MagneticFieldStrength]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[VolumeChargeDensity], other: Length
    ) -> Trace[SurfaceChargeDensity]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[VolumeChargeDensity], other: MagneticFlux
    ) -> Trace[DynamicViscosity]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[VolumeChargeDensity], other: MolarVolume
    ) -> Trace[MolarCharge]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[VolumeChargeDensity], other: Proportion
    ) -> Trace[VolumeChargeDensity]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[VolumeChargeDensity], other: Velocity
    ) -> Trace[CurrentDensity]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[VolumeChargeDensity], other: Volume
    ) -> Trace[Charge]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[VolumeChargeDensity], other: VolumetricFlowRate
    ) -> Trace[Current]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[VolumetricFlowRate], other: ActivityConcentration
    ) -> Trace[FrequencySquared]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[VolumetricFlowRate], other: Density
    ) -> Trace[MassFlowRate]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[VolumetricFlowRate], other: DynamicViscosity
    ) -> Trace[Energy]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[VolumetricFlowRate], other: EnergyDensity
    ) -> Trace[Power]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[VolumetricFlowRate], other: MolarConcentration
    ) -> Trace[MolarFlowRate]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[VolumetricFlowRate], other: Pressure
    ) -> Trace[Power]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[VolumetricFlowRate], other: Proportion
    ) -> Trace[VolumetricFlowRate]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[VolumetricFlowRate], other: ReciprocalArea
    ) -> Trace[Velocity]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[VolumetricFlowRate], other: SurfaceActivity
    ) -> Trace[Acceleration]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[VolumetricFlowRate], other: Time
    ) -> Trace[Volume]: ...
    @overload
    def __rmul__(
        self: _TraceOperators[VolumetricFlowRate], other: VolumeChargeDensity
    ) -> Trace[Current]: ...
    @overload
    def __rmul__(self, other: Numeric | Proportion) -> Self: ...
    def __rmul__(self, other: Any) -> Any:
        return self._operate("__rmul__", other)

    @overload
    def __rtruediv__(
        self: _TraceOperators[AbsorbedDose], other: AbsorbedDose
    ) -> Trace[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[AbsorbedDoseRate], other: AbsorbedDose
    ) -> Trace[Time]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[AbsorbedDoseRate], other: AbsorbedDoseRate
    ) -> Trace[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Acceleration], other: Acceleration
    ) -> Trace[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Acceleration], other: Energy
    ) -> Trace[FirstMomentOfMass]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Acceleration], other: Force
    ) -> Trace[Mass]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Acceleration], other: HeatFlux
    ) -> Trace[DynamicViscosity]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Acceleration], other: Jerk
    ) -> Trace[Frequency]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Acceleration], other: Length
    ) -> Trace[TimeSquared]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Acceleration], other: Snap
    ) -> Trace[FrequencySquared]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Acceleration], other: SpecificEnergy
    ) -> Trace[Length]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Acceleration], other: SpecificPower
    ) -> Trace[Velocity]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Acceleration], other: Velocity
    ) -> Trace[Time]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Acceleration], other: VelocitySquared
    ) -> Trace[Length]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Activity], other: Activity
    ) -> Trace[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[ActivityConcentration], other: Activity
    ) -> Trace[Volume]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[ActivityConcentration], other: ActivityConcentration
    ) -> Trace[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[ActivityConcentration], other: Frequency
    ) -> Trace[Volume]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[ActivityConcentration], other: FrequencySquared
    ) -> Trace[VolumetricFlowRate]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[ActivityConcentration], other: SurfaceActivity
    ) -> Trace[Length]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[AmountOfSubstance], other: AmountOfSubstance
    ) -> Trace[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[AmountOfSubstance], other: Charge
    ) -> Trace[MolarCharge]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[AmountOfSubstance], other: Energy
    ) -> Trace[MolarEnergy]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[AmountOfSubstance], other: Entropy
    ) -> Trace[MolarEntropy]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[AmountOfSubstance], other: HeatCapacity
    ) -> Trace[MolarHeatCapacity]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[AmountOfSubstance], other: Mass
    ) -> Trace[MolarMass]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[AmountOfSubstance], other: MolarFlowRate
    ) -> Trace[Frequency]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[AmountOfSubstance], other: Proportion
    ) -> Trace[EntitiesPerAmount]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[AmountOfSubstance], other: Volume
    ) -> Trace[MolarVolume]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[AngularAcceleration], other: Acceleration
    ) -> Trace[Length]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[AngularAcceleration], other: AngularAcceleration
    ) -> Trace[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[AngularAcceleration], other: AngularDisplacement
    ) -> Trace[TimeSquared]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[AngularAcceleration], other: AngularJerk
    ) -> Trace[Frequency]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[AngularAcceleration], other: AngularVelocity
    ) -> Trace[Time]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[AngularAcceleration], other: AngularVelocitySquared
    ) -> Trace[AngularDisplacement]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[AngularAcceleration], other: Power
    ) -> Trace[AngularMomentum]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[AngularAcceleration], other: Torque
    ) -> Trace[MomentOfInertia]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[AngularDisplacement], other: AngularAcceleration
    ) -> Trace[FrequencySquared]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[AngularDisplacement], other: AngularDisplacement
    ) -> Trace[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[AngularDisplacement], other: AngularVelocity
    ) -> Trace[Frequency]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[AngularDisplacement], other: AngularVelocitySquared
    ) -> Trace[AngularAcceleration]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[AngularDisplacement], other: Energy
    ) -> Trace[Torque]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[AngularDisplacement], other: Length
    ) -> Trace[Length]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[AngularJerk], other: AngularAcceleration
    ) -> Trace[Time]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[AngularJerk], other: AngularDisplacement
    ) -> Trace[TimeCubed]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[AngularJerk], other: AngularJerk
    ) -> Trace[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[AngularJerk], other: AngularVelocity
    ) -> Trace[TimeSquared]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[AngularJerk], other: Jerk
    ) -> Trace[Length]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[AngularMomentum], other: AngularMomentum
    ) -> Trace[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[AngularMomentum], other: Energy
    ) -> Trace[AngularVelocity]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[AngularMomentum], other: Power
    ) -> Trace[AngularAcceleration]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[AngularMomentum], other: Torque
    ) -> Trace[Frequency]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[AngularVelocity], other: Acceleration
    ) -> Trace[Velocity]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[AngularVelocity], other: AngularAcceleration
    ) -> Trace[Frequency]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[AngularVelocity], other: AngularDisplacement
    ) -> Trace[Time]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[AngularVelocity], other: AngularJerk
    ) -> Trace[FrequencySquared]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[AngularVelocity], other: AngularMomentum
    ) -> Trace[MomentOfInertia]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[AngularVelocity], other: AngularVelocity
    ) -> Trace[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[AngularVelocity], other: AngularVelocitySquared
    ) -> Trace[AngularVelocity]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[AngularVelocity], other: Energy
    ) -> Trace[AngularMomentum]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[AngularVelocity], other: Force
    ) -> Trace[Momentum]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[AngularVelocity], other: Momentum
    ) -> Trace[FirstMomentOfMass]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[AngularVelocity], other: Power
    ) -> Trace[Torque]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[AngularVelocity], other: Velocity
    ) -> Trace[Length]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[AngularVelocitySquared], other: Acceleration
    ) -> Trace[Length]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[AngularVelocitySquared], other: AngularVelocitySquared
    ) -> Trace[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[AngularVelocitySquared], other: Energy
    ) -> Trace[MomentOfInertia]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[ApparentPower], other: ApparentPower
    ) -> Trace[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Area], other: Activity
    ) -> Trace[SurfaceActivity]: ...
    @overload
    def __rtruediv__(self: _TraceOperators[Area], other: Area) -> Trace[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Area], other: Charge
    ) -> Trace[SurfaceChargeDensity]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Area], other: Current
    ) -> Trace[CurrentDensity]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Area], other: ElectricalResistivity
    ) -> Trace[ResistancePerLength]: ...
    @overload
    def __rtruediv__(self: _TraceOperators[Area], other: Energy) -> Trace[Fluence]: ...
    @overload
    def __rtruediv__(self: _TraceOperators[Area], other: Force) -> Trace[Pressure]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Area], other: Frequency
    ) -> Trace[SurfaceActivity]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Area], other: Impulse
    ) -> Trace[DynamicViscosity]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Area], other: KinematicViscosity
    ) -> Trace[Frequency]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Area], other: LengthTemperature
    ) -> Trace[TemperatureGradient]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Area], other: LinearChargeDensity
    ) -> Trace[VolumeChargeDensity]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Area], other: LuminousEnergy
    ) -> Trace[LuminousExposure]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Area], other: LuminousFlux
    ) -> Trace[Illuminance]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Area], other: LuminousIntensity
    ) -> Trace[Luminance]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Area], other: MagneticFlux
    ) -> Trace[MagneticFluxDensity]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Area], other: MomentOfInertia
    ) -> Trace[Mass]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Area], other: Momentum
    ) -> Trace[DynamicViscosity]: ...
    @overload
    def __rtruediv__(self: _TraceOperators[Area], other: Power) -> Trace[HeatFlux]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Area], other: Proportion
    ) -> Trace[ReciprocalArea]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Area], other: SpecificEnergy
    ) -> Trace[FrequencySquared]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Area], other: VelocitySquared
    ) -> Trace[FrequencySquared]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Area], other: VoltageSquared
    ) -> Trace[ElectricFieldStrengthSquared]: ...
    @overload
    def __rtruediv__(self: _TraceOperators[Area], other: Volume) -> Trace[Length]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Area], other: VolumetricFlowRate
    ) -> Trace[Velocity]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[BaudRate], other: BaudRate
    ) -> Trace[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Capacitance], other: Capacitance
    ) -> Trace[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Capacitance], other: Charge
    ) -> Trace[Voltage]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Capacitance], other: Conductance
    ) -> Trace[Frequency]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Capacitance], other: Energy
    ) -> Trace[VoltageSquared]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Capacitance], other: LinearChargeDensity
    ) -> Trace[ElectricFieldStrength]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Capacitance], other: SurfaceTension
    ) -> Trace[ElectricFieldStrengthSquared]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Capacitance], other: Time
    ) -> Trace[Resistance]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Capacitance], other: TimeSquared
    ) -> Trace[Inductance]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[CatalyticActivity], other: CatalyticActivity
    ) -> Trace[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Charge], other: Charge
    ) -> Trace[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Charge], other: Current
    ) -> Trace[Frequency]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Charge], other: CurrentDensity
    ) -> Trace[SurfaceActivity]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Charge], other: Energy
    ) -> Trace[Voltage]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Charge], other: Force
    ) -> Trace[ElectricFieldStrength]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Charge], other: MagneticFlux
    ) -> Trace[Resistance]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Charge], other: MassFlowRate
    ) -> Trace[MagneticFluxDensity]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Charge], other: MolarCharge
    ) -> Trace[EntitiesPerAmount]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Charge], other: SpecificCurrent
    ) -> Trace[SpecificActivity]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Charge], other: SurfaceChargeDensity
    ) -> Trace[ReciprocalArea]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Conductance], other: Capacitance
    ) -> Trace[Time]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Conductance], other: Charge
    ) -> Trace[MagneticFlux]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Conductance], other: Conductance
    ) -> Trace[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Conductance], other: Current
    ) -> Trace[Voltage]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Conductance], other: CurrentSquared
    ) -> Trace[Power]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Conductance], other: HeatFlux
    ) -> Trace[ElectricFieldStrengthSquared]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Conductance], other: Length
    ) -> Trace[ElectricalResistivity]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Conductance], other: MagneticFieldStrength
    ) -> Trace[ElectricFieldStrength]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Conductance], other: Power
    ) -> Trace[VoltageSquared]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Conductance], other: Proportion
    ) -> Trace[Resistance]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Conductance], other: SurfaceChargeDensity
    ) -> Trace[MagneticFluxDensity]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Conductance], other: Time
    ) -> Trace[Inductance]: ...
    @overload
    def __rtruediv__(self: _TraceOperators[Current], other: Charge) -> Trace[Time]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Current], other: Current
    ) -> Trace[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Current], other: CurrentDensity
    ) -> Trace[ReciprocalArea]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Current], other: CurrentSquared
    ) -> Trace[Current]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Current], other: ElectricFieldStrength
    ) -> Trace[ResistancePerLength]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Current], other: Energy
    ) -> Trace[MagneticFlux]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Current], other: MagneticFlux
    ) -> Trace[Inductance]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Current], other: Power
    ) -> Trace[Voltage]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Current], other: SurfaceTension
    ) -> Trace[MagneticFluxDensity]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Current], other: Voltage
    ) -> Trace[Resistance]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[CurrentDensity], other: Current
    ) -> Trace[Area]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[CurrentDensity], other: CurrentDensity
    ) -> Trace[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[CurrentDensity], other: ElectricFieldStrength
    ) -> Trace[ElectricalResistivity]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[CurrentDensity], other: HeatFlux
    ) -> Trace[Voltage]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[CurrentDensity], other: MagneticFieldStrength
    ) -> Trace[Length]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[CurrentDensity], other: MagneticFluxDensity
    ) -> Trace[Inductance]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[CurrentDensity], other: SurfaceChargeDensity
    ) -> Trace[Time]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[CurrentDensity], other: SurfaceTension
    ) -> Trace[MagneticFlux]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[CurrentSquared], other: CurrentSquared
    ) -> Trace[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[CurrentSquared], other: Energy
    ) -> Trace[Inductance]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[CurrentSquared], other: Force
    ) -> Trace[Permeability]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[CurrentSquared], other: Power
    ) -> Trace[Resistance]: ...
    @overload
    def __rtruediv__(self: _TraceOperators[Data], other: Data) -> Trace[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Data], other: DataRate
    ) -> Trace[Frequency]: ...
    @overload
    def __rtruediv__(self: _TraceOperators[DataRate], other: Data) -> Trace[Time]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[DataRate], other: DataRate
    ) -> Trace[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Density], other: ActivityConcentration
    ) -> Trace[SpecificActivity]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Density], other: Density
    ) -> Trace[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Density], other: DynamicViscosity
    ) -> Trace[KinematicViscosity]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Density], other: EnergyDensity
    ) -> Trace[SpecificEnergy]: ...
    @overload
    def __rtruediv__(self: _TraceOperators[Density], other: Mass) -> Trace[Volume]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Density], other: MassFlowRate
    ) -> Trace[VolumetricFlowRate]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Density], other: MolarConcentration
    ) -> Trace[Molality]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Density], other: MolarMass
    ) -> Trace[MolarVolume]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Density], other: Pressure
    ) -> Trace[SpecificEnergy]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Density], other: VolumeChargeDensity
    ) -> Trace[SpecificCharge]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[DynamicViscosity], other: DynamicViscosity
    ) -> Trace[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[DynamicViscosity], other: Energy
    ) -> Trace[VolumetricFlowRate]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[DynamicViscosity], other: EnergyDensity
    ) -> Trace[Frequency]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[DynamicViscosity], other: Force
    ) -> Trace[KinematicViscosity]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[DynamicViscosity], other: HeatFlux
    ) -> Trace[Acceleration]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[DynamicViscosity], other: Impulse
    ) -> Trace[Area]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[DynamicViscosity], other: MagneticFieldStrength
    ) -> Trace[SpecificCharge]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[DynamicViscosity], other: MassFlowRate
    ) -> Trace[Length]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[DynamicViscosity], other: Momentum
    ) -> Trace[Area]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[DynamicViscosity], other: Pressure
    ) -> Trace[Frequency]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[DynamicViscosity], other: Stress
    ) -> Trace[Frequency]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[DynamicViscosity], other: SurfaceTension
    ) -> Trace[Velocity]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[DynamicViscosity], other: ThermalConductivity
    ) -> Trace[SpecificHeatCapacity]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[ElectricFieldStrength], other: Acceleration
    ) -> Trace[SpecificCharge]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[ElectricFieldStrength], other: CurrentDensity
    ) -> Trace[ElectricalConductivity]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[ElectricFieldStrength], other: ElectricFieldStrength
    ) -> Trace[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[ElectricFieldStrength],
        other: ElectricFieldStrengthSquared,
    ) -> Trace[ElectricFieldStrength]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[ElectricFieldStrength], other: ElectricFluxDensity
    ) -> Trace[Permittivity]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[ElectricFieldStrength], other: EnergyDensity
    ) -> Trace[SurfaceChargeDensity]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[ElectricFieldStrength], other: Force
    ) -> Trace[Charge]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[ElectricFieldStrength], other: HeatFlux
    ) -> Trace[MagneticFieldStrength]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[ElectricFieldStrength], other: Jerk
    ) -> Trace[SpecificCurrent]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[ElectricFieldStrength], other: LinearChargeDensity
    ) -> Trace[Capacitance]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[ElectricFieldStrength], other: MagneticFieldStrength
    ) -> Trace[Conductance]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[ElectricFieldStrength], other: Pressure
    ) -> Trace[SurfaceChargeDensity]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[ElectricFieldStrength], other: SurfaceChargeDensity
    ) -> Trace[Permittivity]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[ElectricFieldStrength], other: SurfaceTension
    ) -> Trace[LinearChargeDensity]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[ElectricFieldStrength], other: Voltage
    ) -> Trace[Length]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[ElectricFieldStrengthSquared],
        other: ElectricFieldStrengthSquared,
    ) -> Trace[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[ElectricFieldStrengthSquared], other: EnergyDensity
    ) -> Trace[Permittivity]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[ElectricFieldStrengthSquared], other: HeatFlux
    ) -> Trace[Conductance]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[ElectricFieldStrengthSquared], other: Pressure
    ) -> Trace[Permittivity]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[ElectricFieldStrengthSquared], other: SurfaceTension
    ) -> Trace[Capacitance]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[ElectricFieldStrengthSquared], other: VoltageSquared
    ) -> Trace[Area]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[ElectricFluxDensity], other: ElectricFluxDensity
    ) -> Trace[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[ElectricalConductivity], other: Conductance
    ) -> Trace[Length]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[ElectricalConductivity], other: CurrentDensity
    ) -> Trace[ElectricFieldStrength]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[ElectricalConductivity], other: ElectricalConductivity
    ) -> Trace[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[ElectricalConductivity], other: LinearChargeDensity
    ) -> Trace[MagneticFlux]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[ElectricalConductivity], other: MagneticFieldStrength
    ) -> Trace[Voltage]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[ElectricalConductivity], other: Permittivity
    ) -> Trace[Time]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[ElectricalConductivity], other: Proportion
    ) -> Trace[ElectricalResistivity]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[ElectricalConductivity], other: ReciprocalArea
    ) -> Trace[ResistancePerLength]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[ElectricalConductivity], other: VolumeChargeDensity
    ) -> Trace[MagneticFluxDensity]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[ElectricalResistivity], other: ElectricFieldStrength
    ) -> Trace[CurrentDensity]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[ElectricalResistivity], other: ElectricalResistivity
    ) -> Trace[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[ElectricalResistivity], other: Length
    ) -> Trace[Conductance]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[ElectricalResistivity], other: MagneticFlux
    ) -> Trace[LinearChargeDensity]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[ElectricalResistivity], other: MagneticFluxDensity
    ) -> Trace[VolumeChargeDensity]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[ElectricalResistivity], other: Proportion
    ) -> Trace[ElectricalConductivity]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[ElectricalResistivity], other: ResistancePerLength
    ) -> Trace[ReciprocalArea]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[ElectricalResistivity], other: Time
    ) -> Trace[Permittivity]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[ElectricalResistivity], other: Voltage
    ) -> Trace[MagneticFieldStrength]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Energy], other: Energy
    ) -> Trace[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Energy], other: HeatCapacity
    ) -> Trace[ReciprocalTemperature]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Energy], other: HeatFlux
    ) -> Trace[SurfaceActivity]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Energy], other: LuminousEnergy
    ) -> Trace[LuminousEfficacy]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Energy], other: MolarEnergy
    ) -> Trace[EntitiesPerAmount]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Energy], other: Power
    ) -> Trace[Frequency]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Energy], other: SpecificPower
    ) -> Trace[SpecificActivity]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Energy], other: SurfaceTension
    ) -> Trace[ReciprocalArea]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[EnergyDensity], other: DynamicViscosity
    ) -> Trace[Time]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[EnergyDensity], other: Energy
    ) -> Trace[Volume]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[EnergyDensity], other: EnergyDensity
    ) -> Trace[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[EnergyDensity], other: Force
    ) -> Trace[Area]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[EnergyDensity], other: HeatFlux
    ) -> Trace[Velocity]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[EnergyDensity], other: MolarEnergy
    ) -> Trace[MolarVolume]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[EnergyDensity], other: Power
    ) -> Trace[VolumetricFlowRate]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[EnergyDensity], other: Pressure
    ) -> Trace[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[EnergyDensity], other: SurfaceTension
    ) -> Trace[Length]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[EntitiesPerAmount], other: EntitiesPerAmount
    ) -> Trace[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[EntitiesPerAmount], other: Frequency
    ) -> Trace[MolarFlowRate]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[EntitiesPerAmount], other: MolarCharge
    ) -> Trace[Charge]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[EntitiesPerAmount], other: MolarEnergy
    ) -> Trace[Energy]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[EntitiesPerAmount], other: MolarEntropy
    ) -> Trace[Entropy]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[EntitiesPerAmount], other: MolarHeatCapacity
    ) -> Trace[HeatCapacity]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[EntitiesPerAmount], other: MolarMass
    ) -> Trace[Mass]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[EntitiesPerAmount], other: MolarVolume
    ) -> Trace[Volume]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[EntitiesPerAmount], other: Proportion
    ) -> Trace[AmountOfSubstance]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Entropy], other: Entropy
    ) -> Trace[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Entropy], other: MolarEntropy
    ) -> Trace[EntitiesPerAmount]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[EquivalentDose], other: EquivalentDose
    ) -> Trace[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[EquivalentDoseRate], other: EquivalentDose
    ) -> Trace[Time]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[EquivalentDoseRate], other: EquivalentDoseRate
    ) -> Trace[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Exposure], other: Exposure
    ) -> Trace[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[ExposureRate], other: Exposure
    ) -> Trace[Time]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[ExposureRate], other: ExposureRate
    ) -> Trace[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[FirstMomentOfMass], other: DynamicViscosity
    ) -> Trace[SurfaceActivity]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[FirstMomentOfMass], other: Energy
    ) -> Trace[Acceleration]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[FirstMomentOfMass], other: FirstMomentOfMass
    ) -> Trace[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[FirstMomentOfMass], other: Force
    ) -> Trace[FrequencySquared]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[FirstMomentOfMass], other: Impulse
    ) -> Trace[Frequency]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[FirstMomentOfMass], other: MomentOfInertia
    ) -> Trace[Length]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[FirstMomentOfMass], other: Momentum
    ) -> Trace[Frequency]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[FirstMomentOfMass], other: Power
    ) -> Trace[Jerk]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[FirstMomentOfMass], other: Velocity
    ) -> Trace[SpecificActivity]: ...
    @overload
    def __rtruediv__(self: _TraceOperators[Fluence], other: Energy) -> Trace[Area]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Fluence], other: Fluence
    ) -> Trace[Proportion]: ...
    @overload
    def __rtruediv__(self: _TraceOperators[Force], other: Energy) -> Trace[Length]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Force], other: EnergyDensity
    ) -> Trace[ReciprocalArea]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Force], other: FirstMomentOfMass
    ) -> Trace[TimeSquared]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Force], other: Force
    ) -> Trace[Proportion]: ...
    @overload
    def __rtruediv__(self: _TraceOperators[Force], other: Impulse) -> Trace[Time]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Force], other: Jerk
    ) -> Trace[SpecificActivity]: ...
    @overload
    def __rtruediv__(self: _TraceOperators[Force], other: Momentum) -> Trace[Time]: ...
    @overload
    def __rtruediv__(self: _TraceOperators[Force], other: Power) -> Trace[Velocity]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Force], other: Pressure
    ) -> Trace[ReciprocalArea]: ...
    @overload
    def __rtruediv__(self: _TraceOperators[Force], other: Torque) -> Trace[Length]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Frequency], other: Acceleration
    ) -> Trace[Velocity]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Frequency], other: AngularAcceleration
    ) -> Trace[AngularVelocity]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Frequency], other: AngularJerk
    ) -> Trace[AngularAcceleration]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Frequency], other: AngularVelocity
    ) -> Trace[AngularDisplacement]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Frequency], other: Conductance
    ) -> Trace[Capacitance]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Frequency], other: Current
    ) -> Trace[Charge]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Frequency], other: CurrentDensity
    ) -> Trace[SurfaceChargeDensity]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Frequency], other: DataRate
    ) -> Trace[Data]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Frequency], other: ElectricalConductivity
    ) -> Trace[Permittivity]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Frequency], other: EnergyDensity
    ) -> Trace[DynamicViscosity]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Frequency], other: Force
    ) -> Trace[Impulse]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Frequency], other: Frequency
    ) -> Trace[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Frequency], other: FrequencySquared
    ) -> Trace[Frequency]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Frequency], other: HeatFlux
    ) -> Trace[SurfaceTension]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Frequency], other: HeatingRate
    ) -> Trace[TemperatureDelta]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Frequency], other: Illuminance
    ) -> Trace[LuminousExposure]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Frequency], other: Impulse
    ) -> Trace[FirstMomentOfMass]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Frequency], other: Jerk
    ) -> Trace[Acceleration]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Frequency], other: KinematicViscosity
    ) -> Trace[Area]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Frequency], other: LuminousFlux
    ) -> Trace[LuminousEnergy]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Frequency], other: MagneticFieldStrength
    ) -> Trace[LinearChargeDensity]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Frequency], other: MassFlowRate
    ) -> Trace[Mass]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Frequency], other: MolarFlowRate
    ) -> Trace[AmountOfSubstance]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Frequency], other: Momentum
    ) -> Trace[FirstMomentOfMass]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Frequency], other: Power
    ) -> Trace[Energy]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Frequency], other: Pressure
    ) -> Trace[DynamicViscosity]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Frequency], other: Proportion
    ) -> Trace[Time]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Frequency], other: Resistance
    ) -> Trace[Inductance]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Frequency], other: ResistancePerLength
    ) -> Trace[Permeability]: ...
    @overload
    def __rtruediv__(self: _TraceOperators[Frequency], other: Snap) -> Trace[Jerk]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Frequency], other: SpecificCurrent
    ) -> Trace[SpecificCharge]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Frequency], other: SpecificEnergy
    ) -> Trace[KinematicViscosity]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Frequency], other: Stress
    ) -> Trace[DynamicViscosity]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Frequency], other: SurfaceActivity
    ) -> Trace[ReciprocalArea]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Frequency], other: SurfaceTension
    ) -> Trace[MassFlowRate]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Frequency], other: ThermalConductance
    ) -> Trace[HeatCapacity]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Frequency], other: Time
    ) -> Trace[TimeSquared]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Frequency], other: TimeCubed
    ) -> Trace[TimeFourthPower]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Frequency], other: TimeSquared
    ) -> Trace[TimeCubed]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Frequency], other: Torque
    ) -> Trace[AngularMomentum]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Frequency], other: Velocity
    ) -> Trace[Length]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Frequency], other: VelocitySquared
    ) -> Trace[KinematicViscosity]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Frequency], other: Voltage
    ) -> Trace[MagneticFlux]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Frequency], other: VolumetricFlowRate
    ) -> Trace[Volume]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[FrequencyDrift], other: Acceleration
    ) -> Trace[Length]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[FrequencyDrift], other: Frequency
    ) -> Trace[Time]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[FrequencyDrift], other: FrequencyDrift
    ) -> Trace[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[FrequencySquared], other: Acceleration
    ) -> Trace[Length]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[FrequencySquared], other: AngularAcceleration
    ) -> Trace[AngularDisplacement]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[FrequencySquared], other: AngularJerk
    ) -> Trace[AngularVelocity]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[FrequencySquared], other: Force
    ) -> Trace[FirstMomentOfMass]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[FrequencySquared], other: Frequency
    ) -> Trace[Time]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[FrequencySquared], other: FrequencySquared
    ) -> Trace[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[FrequencySquared], other: HeatFlux
    ) -> Trace[MassFlowRate]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[FrequencySquared], other: Jerk
    ) -> Trace[Velocity]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[FrequencySquared], other: Proportion
    ) -> Trace[TimeSquared]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[FrequencySquared], other: Snap
    ) -> Trace[Acceleration]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[FrequencySquared], other: SpecificEnergy
    ) -> Trace[Area]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[FrequencySquared], other: SpecificPower
    ) -> Trace[KinematicViscosity]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[FrequencySquared], other: SurfaceTension
    ) -> Trace[Mass]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[FrequencySquared], other: Time
    ) -> Trace[TimeCubed]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[FrequencySquared], other: TimeSquared
    ) -> Trace[TimeFourthPower]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[FrequencySquared], other: VelocitySquared
    ) -> Trace[Area]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[FuelConsumption], other: FuelConsumption
    ) -> Trace[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[FuelConsumption], other: Proportion
    ) -> Trace[FuelEconomy]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[FuelConsumption], other: Volume
    ) -> Trace[Length]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[FuelEconomy], other: FuelEconomy
    ) -> Trace[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[FuelEconomy], other: Length
    ) -> Trace[Volume]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[FuelEconomy], other: Proportion
    ) -> Trace[FuelConsumption]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[HeatCapacity], other: Energy
    ) -> Trace[TemperatureDelta]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[HeatCapacity], other: Force
    ) -> Trace[TemperatureGradient]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[HeatCapacity], other: HeatCapacity
    ) -> Trace[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[HeatCapacity], other: MolarHeatCapacity
    ) -> Trace[EntitiesPerAmount]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[HeatCapacity], other: Power
    ) -> Trace[HeatingRate]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[HeatCapacity], other: ThermalConductance
    ) -> Trace[Frequency]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[HeatCapacity], other: Time
    ) -> Trace[ThermalResistance]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[HeatFlux], other: ElectricFieldStrengthSquared
    ) -> Trace[Resistance]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[HeatFlux], other: Fluence
    ) -> Trace[Time]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[HeatFlux], other: HeatFlux
    ) -> Trace[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[HeatFlux], other: Illuminance
    ) -> Trace[LuminousEfficacy]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[HeatFlux], other: Mass
    ) -> Trace[TimeCubed]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[HeatFlux], other: MassFlowRate
    ) -> Trace[TimeSquared]: ...
    @overload
    def __rtruediv__(self: _TraceOperators[HeatFlux], other: Power) -> Trace[Area]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[HeatFlux], other: SurfaceTension
    ) -> Trace[Time]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[HeatingRate], other: Frequency
    ) -> Trace[ReciprocalTemperature]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[HeatingRate], other: HeatingRate
    ) -> Trace[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[HeatingRate], other: Power
    ) -> Trace[HeatCapacity]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[HeatingRate], other: SpecificPower
    ) -> Trace[SpecificHeatCapacity]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[HeatingRate], other: TemperatureDelta
    ) -> Trace[Time]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Illuminance], other: Illuminance
    ) -> Trace[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Illuminance], other: LuminousExposure
    ) -> Trace[Time]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Illuminance], other: LuminousFlux
    ) -> Trace[Area]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Impedance], other: Impedance
    ) -> Trace[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Impulse], other: Acceleration
    ) -> Trace[SpecificActivity]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Impulse], other: DynamicViscosity
    ) -> Trace[ReciprocalArea]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Impulse], other: Energy
    ) -> Trace[Velocity]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Impulse], other: EnergyDensity
    ) -> Trace[SurfaceActivity]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Impulse], other: FirstMomentOfMass
    ) -> Trace[Time]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Impulse], other: Force
    ) -> Trace[Frequency]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Impulse], other: Impulse
    ) -> Trace[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Impulse], other: Momentum
    ) -> Trace[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Impulse], other: Power
    ) -> Trace[Acceleration]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Impulse], other: Pressure
    ) -> Trace[SurfaceActivity]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Inductance], other: ElectricalResistivity
    ) -> Trace[Velocity]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Inductance], other: Energy
    ) -> Trace[CurrentSquared]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Inductance], other: Inductance
    ) -> Trace[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Inductance], other: MagneticFlux
    ) -> Trace[Current]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Inductance], other: MagneticFluxDensity
    ) -> Trace[CurrentDensity]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Inductance], other: Resistance
    ) -> Trace[Frequency]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Inductance], other: Time
    ) -> Trace[Conductance]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Inductance], other: TimeSquared
    ) -> Trace[Capacitance]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Jerk], other: Acceleration
    ) -> Trace[Time]: ...
    @overload
    def __rtruediv__(self: _TraceOperators[Jerk], other: Jerk) -> Trace[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Jerk], other: Length
    ) -> Trace[TimeCubed]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Jerk], other: Power
    ) -> Trace[FirstMomentOfMass]: ...
    @overload
    def __rtruediv__(self: _TraceOperators[Jerk], other: Snap) -> Trace[Frequency]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Jerk], other: SpecificPower
    ) -> Trace[Length]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Jerk], other: Velocity
    ) -> Trace[TimeSquared]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[KinematicViscosity], other: Area
    ) -> Trace[Time]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[KinematicViscosity], other: Current
    ) -> Trace[SurfaceChargeDensity]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[KinematicViscosity], other: DynamicViscosity
    ) -> Trace[Density]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[KinematicViscosity], other: ElectricalResistivity
    ) -> Trace[Permeability]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[KinematicViscosity], other: Energy
    ) -> Trace[MassFlowRate]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[KinematicViscosity], other: Force
    ) -> Trace[DynamicViscosity]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[KinematicViscosity], other: Frequency
    ) -> Trace[ReciprocalArea]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[KinematicViscosity], other: FrequencySquared
    ) -> Trace[SurfaceActivity]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[KinematicViscosity], other: KinematicViscosity
    ) -> Trace[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[KinematicViscosity], other: LuminousFlux
    ) -> Trace[LuminousExposure]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[KinematicViscosity], other: MagneticFieldStrength
    ) -> Trace[VolumeChargeDensity]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[KinematicViscosity], other: Power
    ) -> Trace[SurfaceTension]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[KinematicViscosity], other: SpecificEnergy
    ) -> Trace[Frequency]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[KinematicViscosity], other: SpecificPower
    ) -> Trace[FrequencySquared]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[KinematicViscosity], other: VelocitySquared
    ) -> Trace[Frequency]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[KinematicViscosity], other: Voltage
    ) -> Trace[MagneticFluxDensity]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[KinematicViscosity], other: VolumetricFlowRate
    ) -> Trace[Length]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Length], other: Acceleration
    ) -> Trace[FrequencySquared]: ...
    @overload
    def __rtruediv__(self: _TraceOperators[Length], other: Area) -> Trace[Length]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Length], other: Capacitance
    ) -> Trace[Permittivity]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Length], other: Charge
    ) -> Trace[LinearChargeDensity]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Length], other: Conductance
    ) -> Trace[ElectricalConductivity]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Length], other: Current
    ) -> Trace[MagneticFieldStrength]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Length], other: ElectricalResistivity
    ) -> Trace[Resistance]: ...
    @overload
    def __rtruediv__(self: _TraceOperators[Length], other: Energy) -> Trace[Force]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Length], other: FirstMomentOfMass
    ) -> Trace[Mass]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Length], other: Force
    ) -> Trace[SurfaceTension]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Length], other: Impulse
    ) -> Trace[MassFlowRate]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Length], other: Inductance
    ) -> Trace[Permeability]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Length], other: KinematicViscosity
    ) -> Trace[Velocity]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Length], other: Length
    ) -> Trace[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Length], other: LengthTemperature
    ) -> Trace[TemperatureDelta]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Length], other: LinearChargeDensity
    ) -> Trace[SurfaceChargeDensity]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Length], other: MagneticFieldStrength
    ) -> Trace[CurrentDensity]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Length], other: MassFlowRate
    ) -> Trace[DynamicViscosity]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Length], other: MomentOfInertia
    ) -> Trace[FirstMomentOfMass]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Length], other: Momentum
    ) -> Trace[MassFlowRate]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Length], other: Resistance
    ) -> Trace[ResistancePerLength]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Length], other: SpecificEnergy
    ) -> Trace[Acceleration]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Length], other: SpecificPower
    ) -> Trace[Jerk]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Length], other: SurfaceActivity
    ) -> Trace[ActivityConcentration]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Length], other: SurfaceChargeDensity
    ) -> Trace[VolumeChargeDensity]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Length], other: SurfaceTension
    ) -> Trace[Pressure]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Length], other: TemperatureDelta
    ) -> Trace[TemperatureGradient]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Length], other: ThermalConductance
    ) -> Trace[ThermalConductivity]: ...
    @overload
    def __rtruediv__(self: _TraceOperators[Length], other: Torque) -> Trace[Force]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Length], other: Velocity
    ) -> Trace[Frequency]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Length], other: VelocitySquared
    ) -> Trace[Acceleration]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Length], other: Voltage
    ) -> Trace[ElectricFieldStrength]: ...
    @overload
    def __rtruediv__(self: _TraceOperators[Length], other: Volume) -> Trace[Area]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Length], other: VolumetricFlowRate
    ) -> Trace[KinematicViscosity]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[LengthTemperature], other: Length
    ) -> Trace[ReciprocalTemperature]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[LengthTemperature], other: LengthTemperature
    ) -> Trace[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[LengthTemperature], other: Power
    ) -> Trace[ThermalConductivity]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[LengthTemperature], other: TemperatureGradient
    ) -> Trace[ReciprocalArea]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[LinearChargeDensity], other: Charge
    ) -> Trace[Length]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[LinearChargeDensity], other: Current
    ) -> Trace[Velocity]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[LinearChargeDensity], other: DynamicViscosity
    ) -> Trace[MagneticFluxDensity]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[LinearChargeDensity], other: Force
    ) -> Trace[Voltage]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[LinearChargeDensity], other: Impulse
    ) -> Trace[MagneticFlux]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[LinearChargeDensity], other: LinearChargeDensity
    ) -> Trace[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[LinearChargeDensity], other: MagneticFieldStrength
    ) -> Trace[Frequency]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[LinearChargeDensity], other: MagneticFlux
    ) -> Trace[ElectricalResistivity]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[LinearChargeDensity], other: MagneticFluxDensity
    ) -> Trace[ResistancePerLength]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[LinearChargeDensity], other: Momentum
    ) -> Trace[MagneticFlux]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[LinearChargeDensity], other: SurfaceTension
    ) -> Trace[ElectricFieldStrength]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[LinearChargeDensity], other: VolumeChargeDensity
    ) -> Trace[ReciprocalArea]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Luminance], other: Illuminance
    ) -> Trace[SolidAngle]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Luminance], other: Luminance
    ) -> Trace[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Luminance], other: LuminousIntensity
    ) -> Trace[Area]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[LuminousEfficacy], other: Illuminance
    ) -> Trace[HeatFlux]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[LuminousEfficacy], other: LuminousEfficacy
    ) -> Trace[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[LuminousEfficacy], other: LuminousEnergy
    ) -> Trace[Energy]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[LuminousEfficacy], other: LuminousExposure
    ) -> Trace[SurfaceTension]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[LuminousEfficacy], other: LuminousFlux
    ) -> Trace[Power]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[LuminousEnergy], other: Illuminance
    ) -> Trace[SurfaceActivity]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[LuminousEnergy], other: LuminousEnergy
    ) -> Trace[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[LuminousEnergy], other: LuminousExposure
    ) -> Trace[ReciprocalArea]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[LuminousEnergy], other: LuminousFlux
    ) -> Trace[Frequency]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[LuminousExposure], other: Illuminance
    ) -> Trace[Frequency]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[LuminousExposure], other: LuminousEnergy
    ) -> Trace[Area]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[LuminousExposure], other: LuminousExposure
    ) -> Trace[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[LuminousExposure], other: LuminousFlux
    ) -> Trace[KinematicViscosity]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[LuminousFlux], other: Illuminance
    ) -> Trace[ReciprocalArea]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[LuminousFlux], other: LuminousEnergy
    ) -> Trace[Time]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[LuminousFlux], other: LuminousFlux
    ) -> Trace[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[LuminousIntensity], other: Luminance
    ) -> Trace[ReciprocalArea]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[LuminousIntensity], other: LuminousFlux
    ) -> Trace[SolidAngle]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[LuminousIntensity], other: LuminousIntensity
    ) -> Trace[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[MagneticFieldStrength], other: Current
    ) -> Trace[Length]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[MagneticFieldStrength], other: ElectricFieldStrength
    ) -> Trace[Resistance]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[MagneticFieldStrength], other: EnergyDensity
    ) -> Trace[MagneticFluxDensity]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[MagneticFieldStrength], other: Force
    ) -> Trace[MagneticFlux]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[MagneticFieldStrength], other: HeatFlux
    ) -> Trace[ElectricFieldStrength]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[MagneticFieldStrength], other: LinearChargeDensity
    ) -> Trace[Time]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[MagneticFieldStrength], other: MagneticFieldStrength
    ) -> Trace[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[MagneticFieldStrength], other: MagneticFluxDensity
    ) -> Trace[Permeability]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[MagneticFieldStrength], other: Pressure
    ) -> Trace[MagneticFluxDensity]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[MagneticFieldStrength], other: Voltage
    ) -> Trace[ElectricalResistivity]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[MagneticFlux], other: Charge
    ) -> Trace[Conductance]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[MagneticFlux], other: DynamicViscosity
    ) -> Trace[VolumeChargeDensity]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[MagneticFlux], other: Energy
    ) -> Trace[Current]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[MagneticFlux], other: Force
    ) -> Trace[MagneticFieldStrength]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[MagneticFlux], other: Impulse
    ) -> Trace[LinearChargeDensity]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[MagneticFlux], other: KinematicViscosity
    ) -> Trace[SpecificCharge]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[MagneticFlux], other: LinearChargeDensity
    ) -> Trace[ElectricalConductivity]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[MagneticFlux], other: MagneticFlux
    ) -> Trace[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[MagneticFlux], other: MagneticFluxDensity
    ) -> Trace[ReciprocalArea]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[MagneticFlux], other: MassFlowRate
    ) -> Trace[SurfaceChargeDensity]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[MagneticFlux], other: Momentum
    ) -> Trace[LinearChargeDensity]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[MagneticFlux], other: SpecificEnergy
    ) -> Trace[SpecificCurrent]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[MagneticFlux], other: SurfaceTension
    ) -> Trace[CurrentDensity]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[MagneticFlux], other: VelocitySquared
    ) -> Trace[SpecificCurrent]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[MagneticFlux], other: Voltage
    ) -> Trace[Frequency]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[MagneticFluxDensity], other: DynamicViscosity
    ) -> Trace[LinearChargeDensity]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[MagneticFluxDensity], other: ElectricFieldStrength
    ) -> Trace[Velocity]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[MagneticFluxDensity], other: EnergyDensity
    ) -> Trace[MagneticFieldStrength]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[MagneticFluxDensity], other: Frequency
    ) -> Trace[SpecificCharge]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[MagneticFluxDensity], other: FrequencySquared
    ) -> Trace[SpecificCurrent]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[MagneticFluxDensity], other: MagneticFlux
    ) -> Trace[Area]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[MagneticFluxDensity], other: MagneticFluxDensity
    ) -> Trace[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[MagneticFluxDensity], other: MassFlowRate
    ) -> Trace[Charge]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[MagneticFluxDensity], other: Pressure
    ) -> Trace[MagneticFieldStrength]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[MagneticFluxDensity], other: SurfaceChargeDensity
    ) -> Trace[Conductance]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[MagneticFluxDensity], other: SurfaceTension
    ) -> Trace[Current]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[MagneticFluxDensity], other: Voltage
    ) -> Trace[KinematicViscosity]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[MagneticFluxDensity], other: VolumeChargeDensity
    ) -> Trace[ElectricalConductivity]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Magnetization], other: Magnetization
    ) -> Trace[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Mass], other: Activity
    ) -> Trace[SpecificActivity]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Mass], other: AmountOfSubstance
    ) -> Trace[Molality]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Mass], other: Charge
    ) -> Trace[SpecificCharge]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Mass], other: Current
    ) -> Trace[SpecificCurrent]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Mass], other: Energy
    ) -> Trace[SpecificEnergy]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Mass], other: Entropy
    ) -> Trace[SpecificEntropy]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Mass], other: FirstMomentOfMass
    ) -> Trace[Length]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Mass], other: Force
    ) -> Trace[Acceleration]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Mass], other: Frequency
    ) -> Trace[SpecificActivity]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Mass], other: HeatCapacity
    ) -> Trace[SpecificHeatCapacity]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Mass], other: Impulse
    ) -> Trace[Velocity]: ...
    @overload
    def __rtruediv__(self: _TraceOperators[Mass], other: Mass) -> Trace[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Mass], other: MassFlowRate
    ) -> Trace[Frequency]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Mass], other: MolarMass
    ) -> Trace[EntitiesPerAmount]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Mass], other: MomentOfInertia
    ) -> Trace[Area]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Mass], other: Momentum
    ) -> Trace[Velocity]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Mass], other: Power
    ) -> Trace[SpecificPower]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Mass], other: SurfaceTension
    ) -> Trace[FrequencySquared]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[MassFlowRate], other: Current
    ) -> Trace[SpecificCharge]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[MassFlowRate], other: Energy
    ) -> Trace[KinematicViscosity]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[MassFlowRate], other: Force
    ) -> Trace[Velocity]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[MassFlowRate], other: FrequencySquared
    ) -> Trace[SpecificActivity]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[MassFlowRate], other: HeatFlux
    ) -> Trace[FrequencySquared]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[MassFlowRate], other: Impulse
    ) -> Trace[Length]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[MassFlowRate], other: Mass
    ) -> Trace[Time]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[MassFlowRate], other: MassFlowRate
    ) -> Trace[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[MassFlowRate], other: MolarFlowRate
    ) -> Trace[Molality]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[MassFlowRate], other: Momentum
    ) -> Trace[Length]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[MassFlowRate], other: SurfaceTension
    ) -> Trace[Frequency]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[MassFlowRate], other: ThermalConductance
    ) -> Trace[SpecificHeatCapacity]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Molality], other: AmountOfSubstance
    ) -> Trace[Mass]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Molality], other: Molality
    ) -> Trace[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Molality], other: MolarConcentration
    ) -> Trace[Density]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Molality], other: MolarFlowRate
    ) -> Trace[MassFlowRate]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Molality], other: Proportion
    ) -> Trace[MolarMass]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Molality], other: SpecificCharge
    ) -> Trace[MolarCharge]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Molality], other: SpecificEnergy
    ) -> Trace[MolarEnergy]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Molality], other: SpecificHeatCapacity
    ) -> Trace[MolarHeatCapacity]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Molality], other: VelocitySquared
    ) -> Trace[MolarEnergy]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[MolarCharge], other: Charge
    ) -> Trace[AmountOfSubstance]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[MolarCharge], other: Current
    ) -> Trace[MolarFlowRate]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[MolarCharge], other: MolarCharge
    ) -> Trace[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[MolarCharge], other: MolarEnergy
    ) -> Trace[Voltage]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[MolarCharge], other: SpecificCharge
    ) -> Trace[Molality]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[MolarCharge], other: VolumeChargeDensity
    ) -> Trace[MolarConcentration]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[MolarConcentration], other: AmountOfSubstance
    ) -> Trace[Volume]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[MolarConcentration], other: Density
    ) -> Trace[MolarMass]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[MolarConcentration], other: EnergyDensity
    ) -> Trace[MolarEnergy]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[MolarConcentration], other: MolarConcentration
    ) -> Trace[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[MolarConcentration], other: MolarFlowRate
    ) -> Trace[VolumetricFlowRate]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[MolarConcentration], other: Pressure
    ) -> Trace[MolarEnergy]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[MolarConcentration], other: Proportion
    ) -> Trace[MolarVolume]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[MolarConcentration], other: VolumeChargeDensity
    ) -> Trace[MolarCharge]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[MolarEnergy], other: Energy
    ) -> Trace[AmountOfSubstance]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[MolarEnergy], other: EnergyDensity
    ) -> Trace[MolarConcentration]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[MolarEnergy], other: MolarEnergy
    ) -> Trace[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[MolarEnergy], other: MolarHeatCapacity
    ) -> Trace[ReciprocalTemperature]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[MolarEnergy], other: Power
    ) -> Trace[MolarFlowRate]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[MolarEnergy], other: Pressure
    ) -> Trace[MolarConcentration]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[MolarEnergy], other: SpecificEnergy
    ) -> Trace[Molality]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[MolarEnergy], other: VelocitySquared
    ) -> Trace[Molality]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[MolarEntropy], other: Entropy
    ) -> Trace[AmountOfSubstance]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[MolarEntropy], other: MolarEntropy
    ) -> Trace[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[MolarFlowRate], other: AmountOfSubstance
    ) -> Trace[Time]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[MolarFlowRate], other: Current
    ) -> Trace[MolarCharge]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[MolarFlowRate], other: Frequency
    ) -> Trace[EntitiesPerAmount]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[MolarFlowRate], other: MassFlowRate
    ) -> Trace[MolarMass]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[MolarFlowRate], other: MolarFlowRate
    ) -> Trace[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[MolarFlowRate], other: Power
    ) -> Trace[MolarEnergy]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[MolarFlowRate], other: ThermalConductance
    ) -> Trace[MolarHeatCapacity]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[MolarFlowRate], other: VolumetricFlowRate
    ) -> Trace[MolarVolume]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[MolarHeatCapacity], other: HeatCapacity
    ) -> Trace[AmountOfSubstance]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[MolarHeatCapacity], other: MolarEnergy
    ) -> Trace[TemperatureDelta]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[MolarHeatCapacity], other: MolarHeatCapacity
    ) -> Trace[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[MolarHeatCapacity], other: SpecificHeatCapacity
    ) -> Trace[Molality]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[MolarHeatCapacity], other: ThermalConductance
    ) -> Trace[MolarFlowRate]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[MolarMass], other: Density
    ) -> Trace[MolarConcentration]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[MolarMass], other: Mass
    ) -> Trace[AmountOfSubstance]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[MolarMass], other: MassFlowRate
    ) -> Trace[MolarFlowRate]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[MolarMass], other: MolarCharge
    ) -> Trace[SpecificCharge]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[MolarMass], other: MolarHeatCapacity
    ) -> Trace[SpecificHeatCapacity]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[MolarMass], other: MolarMass
    ) -> Trace[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[MolarMass], other: Proportion
    ) -> Trace[Molality]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[MolarVolume], other: MolarCharge
    ) -> Trace[VolumeChargeDensity]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[MolarVolume], other: MolarMass
    ) -> Trace[Density]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[MolarVolume], other: MolarVolume
    ) -> Trace[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[MolarVolume], other: Proportion
    ) -> Trace[MolarConcentration]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[MolarVolume], other: Volume
    ) -> Trace[AmountOfSubstance]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[MolarVolume], other: VolumetricFlowRate
    ) -> Trace[MolarFlowRate]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[MomentOfInertia], other: AngularMomentum
    ) -> Trace[AngularVelocity]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[MomentOfInertia], other: Energy
    ) -> Trace[AngularVelocitySquared]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[MomentOfInertia], other: MomentOfInertia
    ) -> Trace[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[MomentOfInertia], other: Torque
    ) -> Trace[AngularAcceleration]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Momentum], other: Acceleration
    ) -> Trace[SpecificActivity]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Momentum], other: DynamicViscosity
    ) -> Trace[ReciprocalArea]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Momentum], other: Energy
    ) -> Trace[Velocity]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Momentum], other: EnergyDensity
    ) -> Trace[SurfaceActivity]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Momentum], other: FirstMomentOfMass
    ) -> Trace[Time]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Momentum], other: Force
    ) -> Trace[Frequency]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Momentum], other: Impulse
    ) -> Trace[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Momentum], other: Momentum
    ) -> Trace[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Momentum], other: Power
    ) -> Trace[Acceleration]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Momentum], other: Pressure
    ) -> Trace[SurfaceActivity]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Permeability], other: ElectricalResistivity
    ) -> Trace[KinematicViscosity]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Permeability], other: Force
    ) -> Trace[CurrentSquared]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Permeability], other: Inductance
    ) -> Trace[Length]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Permeability], other: MagneticFluxDensity
    ) -> Trace[MagneticFieldStrength]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Permeability], other: Permeability
    ) -> Trace[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Permeability], other: Resistance
    ) -> Trace[Velocity]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Permeability], other: ResistancePerLength
    ) -> Trace[Frequency]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Permittivity], other: Capacitance
    ) -> Trace[Length]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Permittivity], other: Conductance
    ) -> Trace[Velocity]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Permittivity], other: ElectricFluxDensity
    ) -> Trace[ElectricFieldStrength]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Permittivity], other: ElectricalConductivity
    ) -> Trace[Frequency]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Permittivity], other: EnergyDensity
    ) -> Trace[ElectricFieldStrengthSquared]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Permittivity], other: Force
    ) -> Trace[VoltageSquared]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Permittivity], other: LinearChargeDensity
    ) -> Trace[Voltage]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Permittivity], other: Permittivity
    ) -> Trace[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Permittivity], other: Pressure
    ) -> Trace[ElectricFieldStrengthSquared]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Permittivity], other: SurfaceChargeDensity
    ) -> Trace[ElectricFieldStrength]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Permittivity], other: Time
    ) -> Trace[ElectricalResistivity]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Power], other: CurrentSquared
    ) -> Trace[Conductance]: ...
    @overload
    def __rtruediv__(self: _TraceOperators[Power], other: Energy) -> Trace[Time]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Power], other: HeatFlux
    ) -> Trace[ReciprocalArea]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Power], other: LuminousFlux
    ) -> Trace[LuminousEfficacy]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Power], other: Power
    ) -> Trace[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Power], other: TemperatureDelta
    ) -> Trace[ThermalResistance]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Power], other: ThermalConductance
    ) -> Trace[ReciprocalTemperature]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Power], other: VoltageSquared
    ) -> Trace[Resistance]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Pressure], other: DynamicViscosity
    ) -> Trace[Time]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Pressure], other: Energy
    ) -> Trace[Volume]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Pressure], other: EnergyDensity
    ) -> Trace[Proportion]: ...
    @overload
    def __rtruediv__(self: _TraceOperators[Pressure], other: Force) -> Trace[Area]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Pressure], other: HeatFlux
    ) -> Trace[Velocity]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Pressure], other: MolarEnergy
    ) -> Trace[MolarVolume]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Pressure], other: Power
    ) -> Trace[VolumetricFlowRate]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Pressure], other: Pressure
    ) -> Trace[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Pressure], other: SurfaceTension
    ) -> Trace[Length]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Proportion], other: AbsorbedDose
    ) -> Trace[AbsorbedDose]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Proportion], other: AbsorbedDoseRate
    ) -> Trace[AbsorbedDoseRate]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Proportion], other: Acceleration
    ) -> Trace[Acceleration]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Proportion], other: Activity
    ) -> Trace[Activity]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Proportion], other: ActivityConcentration
    ) -> Trace[ActivityConcentration]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Proportion], other: AmountOfSubstance
    ) -> Trace[AmountOfSubstance]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Proportion], other: AngularAcceleration
    ) -> Trace[AngularAcceleration]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Proportion], other: AngularDisplacement
    ) -> Trace[AngularDisplacement]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Proportion], other: AngularJerk
    ) -> Trace[AngularJerk]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Proportion], other: AngularMomentum
    ) -> Trace[AngularMomentum]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Proportion], other: AngularVelocity
    ) -> Trace[AngularVelocity]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Proportion], other: AngularVelocitySquared
    ) -> Trace[AngularVelocitySquared]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Proportion], other: ApparentPower
    ) -> Trace[ApparentPower]: ...
    @overload
    def __rtruediv__(self: _TraceOperators[Proportion], other: Area) -> Trace[Area]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Proportion], other: BaudRate
    ) -> Trace[BaudRate]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Proportion], other: Capacitance
    ) -> Trace[Capacitance]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Proportion], other: CatalyticActivity
    ) -> Trace[CatalyticActivity]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Proportion], other: Charge
    ) -> Trace[Charge]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Proportion], other: Conductance
    ) -> Trace[Conductance]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Proportion], other: Current
    ) -> Trace[Current]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Proportion], other: CurrentDensity
    ) -> Trace[CurrentDensity]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Proportion], other: CurrentSquared
    ) -> Trace[CurrentSquared]: ...
    @overload
    def __rtruediv__(self: _TraceOperators[Proportion], other: Data) -> Trace[Data]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Proportion], other: DataRate
    ) -> Trace[DataRate]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Proportion], other: Density
    ) -> Trace[Density]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Proportion], other: DynamicViscosity
    ) -> Trace[DynamicViscosity]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Proportion], other: ElectricFieldStrength
    ) -> Trace[ElectricFieldStrength]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Proportion], other: ElectricFieldStrengthSquared
    ) -> Trace[ElectricFieldStrengthSquared]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Proportion], other: ElectricFluxDensity
    ) -> Trace[ElectricFluxDensity]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Proportion], other: ElectricalConductivity
    ) -> Trace[ElectricalConductivity]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Proportion], other: ElectricalResistivity
    ) -> Trace[ElectricalResistivity]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Proportion], other: Energy
    ) -> Trace[Energy]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Proportion], other: EnergyDensity
    ) -> Trace[EnergyDensity]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Proportion], other: EntitiesPerAmount
    ) -> Trace[EntitiesPerAmount]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Proportion], other: Entropy
    ) -> Trace[Entropy]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Proportion], other: EquivalentDose
    ) -> Trace[EquivalentDose]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Proportion], other: EquivalentDoseRate
    ) -> Trace[EquivalentDoseRate]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Proportion], other: Exposure
    ) -> Trace[Exposure]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Proportion], other: ExposureRate
    ) -> Trace[ExposureRate]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Proportion], other: FirstMomentOfMass
    ) -> Trace[FirstMomentOfMass]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Proportion], other: Fluence
    ) -> Trace[Fluence]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Proportion], other: Force
    ) -> Trace[Force]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Proportion], other: Frequency
    ) -> Trace[Frequency]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Proportion], other: FrequencyDrift
    ) -> Trace[FrequencyDrift]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Proportion], other: FrequencySquared
    ) -> Trace[FrequencySquared]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Proportion], other: FuelConsumption
    ) -> Trace[FuelConsumption]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Proportion], other: FuelEconomy
    ) -> Trace[FuelEconomy]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Proportion], other: HeatCapacity
    ) -> Trace[HeatCapacity]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Proportion], other: HeatFlux
    ) -> Trace[HeatFlux]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Proportion], other: HeatingRate
    ) -> Trace[HeatingRate]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Proportion], other: Illuminance
    ) -> Trace[Illuminance]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Proportion], other: Impedance
    ) -> Trace[Impedance]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Proportion], other: Impulse
    ) -> Trace[Impulse]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Proportion], other: Inductance
    ) -> Trace[Inductance]: ...
    @overload
    def __rtruediv__(self: _TraceOperators[Proportion], other: Jerk) -> Trace[Jerk]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Proportion], other: KinematicViscosity
    ) -> Trace[KinematicViscosity]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Proportion], other: Length
    ) -> Trace[Length]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Proportion], other: LengthTemperature
    ) -> Trace[LengthTemperature]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Proportion], other: LinearChargeDensity
    ) -> Trace[LinearChargeDensity]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Proportion], other: Luminance
    ) -> Trace[Luminance]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Proportion], other: LuminousEfficacy
    ) -> Trace[LuminousEfficacy]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Proportion], other: LuminousEnergy
    ) -> Trace[LuminousEnergy]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Proportion], other: LuminousExposure
    ) -> Trace[LuminousExposure]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Proportion], other: LuminousFlux
    ) -> Trace[LuminousFlux]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Proportion], other: LuminousIntensity
    ) -> Trace[LuminousIntensity]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Proportion], other: MagneticFieldStrength
    ) -> Trace[MagneticFieldStrength]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Proportion], other: MagneticFlux
    ) -> Trace[MagneticFlux]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Proportion], other: MagneticFluxDensity
    ) -> Trace[MagneticFluxDensity]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Proportion], other: Magnetization
    ) -> Trace[Magnetization]: ...
    @overload
    def __rtruediv__(self: _TraceOperators[Proportion], other: Mass) -> Trace[Mass]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Proportion], other: MassFlowRate
    ) -> Trace[MassFlowRate]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Proportion], other: Molality
    ) -> Trace[Molality]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Proportion], other: MolarCharge
    ) -> Trace[MolarCharge]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Proportion], other: MolarConcentration
    ) -> Trace[MolarConcentration]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Proportion], other: MolarEnergy
    ) -> Trace[MolarEnergy]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Proportion], other: MolarEntropy
    ) -> Trace[MolarEntropy]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Proportion], other: MolarFlowRate
    ) -> Trace[MolarFlowRate]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Proportion], other: MolarHeatCapacity
    ) -> Trace[MolarHeatCapacity]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Proportion], other: MolarMass
    ) -> Trace[MolarMass]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Proportion], other: MolarVolume
    ) -> Trace[MolarVolume]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Proportion], other: MomentOfInertia
    ) -> Trace[MomentOfInertia]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Proportion], other: Momentum
    ) -> Trace[Momentum]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Proportion], other: Permeability
    ) -> Trace[Permeability]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Proportion], other: Permittivity
    ) -> Trace[Permittivity]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Proportion], other: Power
    ) -> Trace[Power]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Proportion], other: Pressure
    ) -> Trace[Pressure]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Proportion], other: Proportion
    ) -> Trace[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Proportion], other: Reactance
    ) -> Trace[Reactance]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Proportion], other: ReactivePower
    ) -> Trace[ReactivePower]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Proportion], other: ReciprocalArea
    ) -> Trace[ReciprocalArea]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Proportion], other: ReciprocalTemperature
    ) -> Trace[ReciprocalTemperature]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Proportion], other: Resistance
    ) -> Trace[Resistance]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Proportion], other: ResistancePerLength
    ) -> Trace[ResistancePerLength]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Proportion], other: SampleRate
    ) -> Trace[SampleRate]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Proportion], other: SamplingPeriod
    ) -> Trace[SamplingPeriod]: ...
    @overload
    def __rtruediv__(self: _TraceOperators[Proportion], other: Snap) -> Trace[Snap]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Proportion], other: SolidAngle
    ) -> Trace[SolidAngle]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Proportion], other: SpecificActivity
    ) -> Trace[SpecificActivity]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Proportion], other: SpecificCharge
    ) -> Trace[SpecificCharge]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Proportion], other: SpecificCurrent
    ) -> Trace[SpecificCurrent]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Proportion], other: SpecificEnergy
    ) -> Trace[SpecificEnergy]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Proportion], other: SpecificEntropy
    ) -> Trace[SpecificEntropy]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Proportion], other: SpecificHeatCapacity
    ) -> Trace[SpecificHeatCapacity]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Proportion], other: SpecificPower
    ) -> Trace[SpecificPower]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Proportion], other: Stress
    ) -> Trace[Stress]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Proportion], other: SurfaceActivity
    ) -> Trace[SurfaceActivity]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Proportion], other: SurfaceChargeDensity
    ) -> Trace[SurfaceChargeDensity]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Proportion], other: SurfaceTension
    ) -> Trace[SurfaceTension]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Proportion], other: TemperatureDelta
    ) -> Trace[TemperatureDelta]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Proportion], other: TemperatureGradient
    ) -> Trace[TemperatureGradient]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Proportion], other: ThermalConductance
    ) -> Trace[ThermalConductance]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Proportion], other: ThermalConductivity
    ) -> Trace[ThermalConductivity]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Proportion], other: ThermalResistance
    ) -> Trace[ThermalResistance]: ...
    @overload
    def __rtruediv__(self: _TraceOperators[Proportion], other: Time) -> Trace[Time]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Proportion], other: TimeCubed
    ) -> Trace[TimeCubed]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Proportion], other: TimeFourthPower
    ) -> Trace[TimeFourthPower]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Proportion], other: TimeSquared
    ) -> Trace[TimeSquared]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Proportion], other: Torque
    ) -> Trace[Torque]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Proportion], other: Velocity
    ) -> Trace[Velocity]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Proportion], other: VelocitySquared
    ) -> Trace[VelocitySquared]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Proportion], other: Voltage
    ) -> Trace[Voltage]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Proportion], other: VoltageSquared
    ) -> Trace[VoltageSquared]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Proportion], other: Volume
    ) -> Trace[Volume]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Proportion], other: VolumeChargeDensity
    ) -> Trace[VolumeChargeDensity]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Proportion], other: VolumetricFlowRate
    ) -> Trace[VolumetricFlowRate]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Reactance], other: Reactance
    ) -> Trace[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[ReactivePower], other: ReactivePower
    ) -> Trace[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[ReciprocalArea], other: CurrentDensity
    ) -> Trace[Current]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[ReciprocalArea], other: ElectricFieldStrengthSquared
    ) -> Trace[VoltageSquared]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[ReciprocalArea], other: EnergyDensity
    ) -> Trace[Force]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[ReciprocalArea], other: Frequency
    ) -> Trace[KinematicViscosity]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[ReciprocalArea], other: HeatFlux
    ) -> Trace[Power]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[ReciprocalArea], other: Illuminance
    ) -> Trace[LuminousFlux]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[ReciprocalArea], other: Length
    ) -> Trace[Volume]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[ReciprocalArea], other: Luminance
    ) -> Trace[LuminousIntensity]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[ReciprocalArea], other: LuminousExposure
    ) -> Trace[LuminousEnergy]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[ReciprocalArea], other: MagneticFluxDensity
    ) -> Trace[MagneticFlux]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[ReciprocalArea], other: Pressure
    ) -> Trace[Force]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[ReciprocalArea], other: Proportion
    ) -> Trace[Area]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[ReciprocalArea], other: ReciprocalArea
    ) -> Trace[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[ReciprocalArea], other: ResistancePerLength
    ) -> Trace[ElectricalResistivity]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[ReciprocalArea], other: SurfaceActivity
    ) -> Trace[Frequency]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[ReciprocalArea], other: SurfaceChargeDensity
    ) -> Trace[Charge]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[ReciprocalArea], other: SurfaceTension
    ) -> Trace[Energy]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[ReciprocalArea], other: TemperatureGradient
    ) -> Trace[LengthTemperature]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[ReciprocalArea], other: Velocity
    ) -> Trace[VolumetricFlowRate]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[ReciprocalArea], other: VolumeChargeDensity
    ) -> Trace[LinearChargeDensity]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[ReciprocalTemperature], other: Frequency
    ) -> Trace[HeatingRate]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[ReciprocalTemperature], other: HeatCapacity
    ) -> Trace[Energy]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[ReciprocalTemperature], other: Length
    ) -> Trace[LengthTemperature]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[ReciprocalTemperature], other: MolarHeatCapacity
    ) -> Trace[MolarEnergy]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[ReciprocalTemperature], other: Proportion
    ) -> Trace[TemperatureDelta]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[ReciprocalTemperature], other: ReciprocalTemperature
    ) -> Trace[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[ReciprocalTemperature], other: ThermalConductance
    ) -> Trace[Power]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Resistance], other: ElectricFieldStrength
    ) -> Trace[MagneticFieldStrength]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Resistance], other: ElectricFieldStrengthSquared
    ) -> Trace[HeatFlux]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Resistance], other: ElectricalResistivity
    ) -> Trace[Length]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Resistance], other: Inductance
    ) -> Trace[Time]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Resistance], other: MagneticFlux
    ) -> Trace[Charge]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Resistance], other: MagneticFluxDensity
    ) -> Trace[SurfaceChargeDensity]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Resistance], other: Power
    ) -> Trace[CurrentSquared]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Resistance], other: Proportion
    ) -> Trace[Conductance]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Resistance], other: Resistance
    ) -> Trace[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Resistance], other: Time
    ) -> Trace[Capacitance]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Resistance], other: Voltage
    ) -> Trace[Current]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Resistance], other: VoltageSquared
    ) -> Trace[Power]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[ResistancePerLength], other: ElectricFieldStrength
    ) -> Trace[Current]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[ResistancePerLength], other: ElectricalResistivity
    ) -> Trace[Area]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[ResistancePerLength], other: MagneticFluxDensity
    ) -> Trace[LinearChargeDensity]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[ResistancePerLength], other: Permeability
    ) -> Trace[Time]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[ResistancePerLength], other: ReciprocalArea
    ) -> Trace[ElectricalConductivity]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[ResistancePerLength], other: Resistance
    ) -> Trace[Length]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[ResistancePerLength], other: ResistancePerLength
    ) -> Trace[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[SampleRate], other: Proportion
    ) -> Trace[SamplingPeriod]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[SampleRate], other: SampleRate
    ) -> Trace[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[SamplingPeriod], other: Proportion
    ) -> Trace[SampleRate]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[SamplingPeriod], other: SamplingPeriod
    ) -> Trace[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Snap], other: Acceleration
    ) -> Trace[TimeSquared]: ...
    @overload
    def __rtruediv__(self: _TraceOperators[Snap], other: Jerk) -> Trace[Time]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Snap], other: Length
    ) -> Trace[TimeFourthPower]: ...
    @overload
    def __rtruediv__(self: _TraceOperators[Snap], other: Snap) -> Trace[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Snap], other: Velocity
    ) -> Trace[TimeCubed]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[SolidAngle], other: Illuminance
    ) -> Trace[Luminance]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[SolidAngle], other: LuminousFlux
    ) -> Trace[LuminousIntensity]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[SolidAngle], other: SolidAngle
    ) -> Trace[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[SpecificActivity], other: Activity
    ) -> Trace[Mass]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[SpecificActivity], other: ActivityConcentration
    ) -> Trace[Density]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[SpecificActivity], other: Frequency
    ) -> Trace[Mass]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[SpecificActivity], other: FrequencySquared
    ) -> Trace[MassFlowRate]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[SpecificActivity], other: Jerk
    ) -> Trace[Force]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[SpecificActivity], other: SpecificActivity
    ) -> Trace[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[SpecificActivity], other: SpecificCurrent
    ) -> Trace[Charge]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[SpecificActivity], other: SpecificPower
    ) -> Trace[Energy]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[SpecificActivity], other: Velocity
    ) -> Trace[FirstMomentOfMass]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[SpecificCharge], other: Acceleration
    ) -> Trace[ElectricFieldStrength]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[SpecificCharge], other: Charge
    ) -> Trace[Mass]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[SpecificCharge], other: Current
    ) -> Trace[MassFlowRate]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[SpecificCharge], other: Frequency
    ) -> Trace[MagneticFluxDensity]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[SpecificCharge], other: KinematicViscosity
    ) -> Trace[MagneticFlux]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[SpecificCharge], other: MagneticFieldStrength
    ) -> Trace[DynamicViscosity]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[SpecificCharge], other: MolarCharge
    ) -> Trace[MolarMass]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[SpecificCharge], other: SpecificCharge
    ) -> Trace[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[SpecificCharge], other: SpecificCurrent
    ) -> Trace[Frequency]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[SpecificCharge], other: SpecificEnergy
    ) -> Trace[Voltage]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[SpecificCharge], other: VelocitySquared
    ) -> Trace[Voltage]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[SpecificCharge], other: VolumeChargeDensity
    ) -> Trace[Density]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[SpecificCurrent], other: Current
    ) -> Trace[Mass]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[SpecificCurrent], other: FrequencySquared
    ) -> Trace[MagneticFluxDensity]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[SpecificCurrent], other: Jerk
    ) -> Trace[ElectricFieldStrength]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[SpecificCurrent], other: SpecificCharge
    ) -> Trace[Time]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[SpecificCurrent], other: SpecificCurrent
    ) -> Trace[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[SpecificCurrent], other: SpecificEnergy
    ) -> Trace[MagneticFlux]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[SpecificCurrent], other: SpecificPower
    ) -> Trace[Voltage]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[SpecificCurrent], other: VelocitySquared
    ) -> Trace[MagneticFlux]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[SpecificEnergy], other: Area
    ) -> Trace[TimeSquared]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[SpecificEnergy], other: Energy
    ) -> Trace[Mass]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[SpecificEnergy], other: EnergyDensity
    ) -> Trace[Density]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[SpecificEnergy], other: FrequencySquared
    ) -> Trace[ReciprocalArea]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[SpecificEnergy], other: KinematicViscosity
    ) -> Trace[Time]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[SpecificEnergy], other: MolarEnergy
    ) -> Trace[MolarMass]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[SpecificEnergy], other: Power
    ) -> Trace[MassFlowRate]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[SpecificEnergy], other: Pressure
    ) -> Trace[Density]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[SpecificEnergy], other: SpecificEnergy
    ) -> Trace[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[SpecificEnergy], other: SpecificHeatCapacity
    ) -> Trace[ReciprocalTemperature]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[SpecificEnergy], other: SpecificPower
    ) -> Trace[Frequency]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[SpecificEnergy], other: VelocitySquared
    ) -> Trace[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[SpecificEntropy], other: Entropy
    ) -> Trace[Mass]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[SpecificEntropy], other: SpecificEntropy
    ) -> Trace[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[SpecificHeatCapacity], other: Acceleration
    ) -> Trace[TemperatureGradient]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[SpecificHeatCapacity], other: HeatCapacity
    ) -> Trace[Mass]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[SpecificHeatCapacity], other: MolarHeatCapacity
    ) -> Trace[MolarMass]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[SpecificHeatCapacity], other: SpecificEnergy
    ) -> Trace[TemperatureDelta]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[SpecificHeatCapacity], other: SpecificHeatCapacity
    ) -> Trace[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[SpecificHeatCapacity], other: SpecificPower
    ) -> Trace[HeatingRate]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[SpecificHeatCapacity], other: ThermalConductance
    ) -> Trace[MassFlowRate]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[SpecificHeatCapacity], other: ThermalConductivity
    ) -> Trace[DynamicViscosity]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[SpecificHeatCapacity], other: VelocitySquared
    ) -> Trace[TemperatureDelta]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[SpecificPower], other: Area
    ) -> Trace[TimeCubed]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[SpecificPower], other: KinematicViscosity
    ) -> Trace[TimeSquared]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[SpecificPower], other: Power
    ) -> Trace[Mass]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[SpecificPower], other: SpecificEnergy
    ) -> Trace[Time]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[SpecificPower], other: SpecificPower
    ) -> Trace[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[SpecificPower], other: VelocitySquared
    ) -> Trace[Time]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Stress], other: Stress
    ) -> Trace[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[SurfaceActivity], other: Acceleration
    ) -> Trace[VolumetricFlowRate]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[SurfaceActivity], other: Activity
    ) -> Trace[Area]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[SurfaceActivity], other: CurrentDensity
    ) -> Trace[Charge]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[SurfaceActivity], other: DynamicViscosity
    ) -> Trace[FirstMomentOfMass]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[SurfaceActivity], other: Frequency
    ) -> Trace[Area]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[SurfaceActivity], other: FrequencySquared
    ) -> Trace[KinematicViscosity]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[SurfaceActivity], other: HeatFlux
    ) -> Trace[Energy]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[SurfaceActivity], other: Illuminance
    ) -> Trace[LuminousEnergy]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[SurfaceActivity], other: ReciprocalArea
    ) -> Trace[Time]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[SurfaceActivity], other: SurfaceActivity
    ) -> Trace[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[SurfaceActivity], other: Velocity
    ) -> Trace[Volume]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[SurfaceChargeDensity], other: Charge
    ) -> Trace[Area]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[SurfaceChargeDensity], other: Current
    ) -> Trace[KinematicViscosity]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[SurfaceChargeDensity], other: CurrentDensity
    ) -> Trace[Frequency]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[SurfaceChargeDensity], other: EnergyDensity
    ) -> Trace[ElectricFieldStrength]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[SurfaceChargeDensity], other: LinearChargeDensity
    ) -> Trace[Length]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[SurfaceChargeDensity], other: MagneticFieldStrength
    ) -> Trace[Velocity]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[SurfaceChargeDensity], other: MagneticFluxDensity
    ) -> Trace[Resistance]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[SurfaceChargeDensity], other: MassFlowRate
    ) -> Trace[MagneticFlux]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[SurfaceChargeDensity], other: Pressure
    ) -> Trace[ElectricFieldStrength]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[SurfaceChargeDensity], other: SurfaceChargeDensity
    ) -> Trace[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[SurfaceChargeDensity], other: SurfaceTension
    ) -> Trace[Voltage]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[SurfaceTension], other: Energy
    ) -> Trace[Area]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[SurfaceTension], other: Force
    ) -> Trace[Length]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[SurfaceTension], other: HeatFlux
    ) -> Trace[Frequency]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[SurfaceTension], other: LuminousExposure
    ) -> Trace[LuminousEfficacy]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[SurfaceTension], other: Mass
    ) -> Trace[TimeSquared]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[SurfaceTension], other: MassFlowRate
    ) -> Trace[Time]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[SurfaceTension], other: Power
    ) -> Trace[KinematicViscosity]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[SurfaceTension], other: SurfaceTension
    ) -> Trace[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[TemperatureDelta], other: Energy
    ) -> Trace[HeatCapacity]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[TemperatureDelta], other: HeatingRate
    ) -> Trace[Frequency]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[TemperatureDelta], other: LengthTemperature
    ) -> Trace[Length]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[TemperatureDelta], other: MolarEnergy
    ) -> Trace[MolarHeatCapacity]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[TemperatureDelta], other: Power
    ) -> Trace[ThermalConductance]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[TemperatureDelta], other: Proportion
    ) -> Trace[ReciprocalTemperature]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[TemperatureDelta], other: SpecificEnergy
    ) -> Trace[SpecificHeatCapacity]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[TemperatureDelta], other: TemperatureDelta
    ) -> Trace[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[TemperatureDelta], other: VelocitySquared
    ) -> Trace[SpecificHeatCapacity]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[TemperatureGradient], other: Acceleration
    ) -> Trace[SpecificHeatCapacity]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[TemperatureGradient], other: Force
    ) -> Trace[HeatCapacity]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[TemperatureGradient], other: HeatFlux
    ) -> Trace[ThermalConductivity]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[TemperatureGradient], other: HeatingRate
    ) -> Trace[Velocity]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[TemperatureGradient], other: LengthTemperature
    ) -> Trace[Area]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[TemperatureGradient], other: TemperatureDelta
    ) -> Trace[Length]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[TemperatureGradient], other: TemperatureGradient
    ) -> Trace[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[ThermalConductance], other: HeatCapacity
    ) -> Trace[Time]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[ThermalConductance], other: Power
    ) -> Trace[TemperatureDelta]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[ThermalConductance], other: Proportion
    ) -> Trace[ThermalResistance]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[ThermalConductance], other: ThermalConductance
    ) -> Trace[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[ThermalConductivity], other: HeatFlux
    ) -> Trace[TemperatureGradient]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[ThermalConductivity], other: Power
    ) -> Trace[LengthTemperature]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[ThermalConductivity], other: ThermalConductance
    ) -> Trace[Length]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[ThermalConductivity], other: ThermalConductivity
    ) -> Trace[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[ThermalResistance], other: Proportion
    ) -> Trace[ThermalConductance]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[ThermalResistance], other: TemperatureDelta
    ) -> Trace[Power]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[ThermalResistance], other: ThermalResistance
    ) -> Trace[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[ThermalResistance], other: Time
    ) -> Trace[HeatCapacity]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Time], other: AbsorbedDose
    ) -> Trace[AbsorbedDoseRate]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Time], other: Acceleration
    ) -> Trace[Jerk]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Time], other: AmountOfSubstance
    ) -> Trace[MolarFlowRate]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Time], other: AngularAcceleration
    ) -> Trace[AngularJerk]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Time], other: AngularDisplacement
    ) -> Trace[AngularVelocity]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Time], other: AngularMomentum
    ) -> Trace[Torque]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Time], other: AngularVelocity
    ) -> Trace[AngularAcceleration]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Time], other: Area
    ) -> Trace[KinematicViscosity]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Time], other: Capacitance
    ) -> Trace[Conductance]: ...
    @overload
    def __rtruediv__(self: _TraceOperators[Time], other: Charge) -> Trace[Current]: ...
    @overload
    def __rtruediv__(self: _TraceOperators[Time], other: Data) -> Trace[DataRate]: ...
    @overload
    def __rtruediv__(self: _TraceOperators[Time], other: Energy) -> Trace[Power]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Time], other: EquivalentDose
    ) -> Trace[EquivalentDoseRate]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Time], other: Exposure
    ) -> Trace[ExposureRate]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Time], other: Fluence
    ) -> Trace[HeatFlux]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Time], other: Frequency
    ) -> Trace[FrequencyDrift]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Time], other: HeatCapacity
    ) -> Trace[ThermalConductance]: ...
    @overload
    def __rtruediv__(self: _TraceOperators[Time], other: Impulse) -> Trace[Force]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Time], other: Inductance
    ) -> Trace[Resistance]: ...
    @overload
    def __rtruediv__(self: _TraceOperators[Time], other: Jerk) -> Trace[Snap]: ...
    @overload
    def __rtruediv__(self: _TraceOperators[Time], other: Length) -> Trace[Velocity]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Time], other: LinearChargeDensity
    ) -> Trace[MagneticFieldStrength]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Time], other: LuminousEnergy
    ) -> Trace[LuminousFlux]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Time], other: LuminousExposure
    ) -> Trace[Illuminance]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Time], other: MagneticFlux
    ) -> Trace[Voltage]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Time], other: Mass
    ) -> Trace[MassFlowRate]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Time], other: MassFlowRate
    ) -> Trace[SurfaceTension]: ...
    @overload
    def __rtruediv__(self: _TraceOperators[Time], other: Momentum) -> Trace[Force]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Time], other: Permeability
    ) -> Trace[ResistancePerLength]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Time], other: Permittivity
    ) -> Trace[ElectricalConductivity]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Time], other: Proportion
    ) -> Trace[Frequency]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Time], other: ReciprocalArea
    ) -> Trace[SurfaceActivity]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Time], other: SpecificCharge
    ) -> Trace[SpecificCurrent]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Time], other: SpecificEnergy
    ) -> Trace[SpecificPower]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Time], other: SurfaceChargeDensity
    ) -> Trace[CurrentDensity]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Time], other: SurfaceTension
    ) -> Trace[HeatFlux]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Time], other: TemperatureDelta
    ) -> Trace[HeatingRate]: ...
    @overload
    def __rtruediv__(self: _TraceOperators[Time], other: Time) -> Trace[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Time], other: TimeCubed
    ) -> Trace[TimeSquared]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Time], other: TimeFourthPower
    ) -> Trace[TimeCubed]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Time], other: TimeSquared
    ) -> Trace[Time]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Time], other: Velocity
    ) -> Trace[Acceleration]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Time], other: VelocitySquared
    ) -> Trace[SpecificPower]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Time], other: Volume
    ) -> Trace[VolumetricFlowRate]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[TimeCubed], other: AngularDisplacement
    ) -> Trace[AngularJerk]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[TimeCubed], other: Area
    ) -> Trace[SpecificPower]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[TimeCubed], other: Length
    ) -> Trace[Jerk]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[TimeCubed], other: Mass
    ) -> Trace[HeatFlux]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[TimeCubed], other: Time
    ) -> Trace[FrequencySquared]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[TimeCubed], other: TimeCubed
    ) -> Trace[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[TimeCubed], other: TimeFourthPower
    ) -> Trace[Time]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[TimeCubed], other: TimeSquared
    ) -> Trace[Frequency]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[TimeCubed], other: Velocity
    ) -> Trace[Snap]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[TimeFourthPower], other: Length
    ) -> Trace[Snap]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[TimeFourthPower], other: TimeCubed
    ) -> Trace[Frequency]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[TimeFourthPower], other: TimeFourthPower
    ) -> Trace[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[TimeFourthPower], other: TimeSquared
    ) -> Trace[FrequencySquared]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[TimeSquared], other: Acceleration
    ) -> Trace[Snap]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[TimeSquared], other: AngularDisplacement
    ) -> Trace[AngularAcceleration]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[TimeSquared], other: AngularVelocity
    ) -> Trace[AngularJerk]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[TimeSquared], other: FirstMomentOfMass
    ) -> Trace[Force]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[TimeSquared], other: KinematicViscosity
    ) -> Trace[SpecificPower]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[TimeSquared], other: Length
    ) -> Trace[Acceleration]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[TimeSquared], other: Mass
    ) -> Trace[SurfaceTension]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[TimeSquared], other: MassFlowRate
    ) -> Trace[HeatFlux]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[TimeSquared], other: Proportion
    ) -> Trace[FrequencySquared]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[TimeSquared], other: Time
    ) -> Trace[Frequency]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[TimeSquared], other: TimeCubed
    ) -> Trace[Time]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[TimeSquared], other: TimeFourthPower
    ) -> Trace[TimeSquared]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[TimeSquared], other: TimeSquared
    ) -> Trace[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[TimeSquared], other: Velocity
    ) -> Trace[Jerk]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Torque], other: AngularMomentum
    ) -> Trace[Time]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Torque], other: Energy
    ) -> Trace[AngularDisplacement]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Torque], other: Power
    ) -> Trace[AngularVelocity]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Torque], other: Torque
    ) -> Trace[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Velocity], other: Acceleration
    ) -> Trace[Frequency]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Velocity], other: Conductance
    ) -> Trace[Permittivity]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Velocity], other: Current
    ) -> Trace[LinearChargeDensity]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Velocity], other: CurrentDensity
    ) -> Trace[VolumeChargeDensity]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Velocity], other: ElectricFieldStrength
    ) -> Trace[MagneticFluxDensity]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Velocity], other: ElectricalResistivity
    ) -> Trace[Inductance]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Velocity], other: Force
    ) -> Trace[MassFlowRate]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Velocity], other: HeatingRate
    ) -> Trace[TemperatureGradient]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Velocity], other: Impulse
    ) -> Trace[Mass]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Velocity], other: Jerk
    ) -> Trace[FrequencySquared]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Velocity], other: KinematicViscosity
    ) -> Trace[Length]: ...
    @overload
    def __rtruediv__(self: _TraceOperators[Velocity], other: Length) -> Trace[Time]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Velocity], other: MagneticFieldStrength
    ) -> Trace[SurfaceChargeDensity]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Velocity], other: Momentum
    ) -> Trace[Mass]: ...
    @overload
    def __rtruediv__(self: _TraceOperators[Velocity], other: Power) -> Trace[Force]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Velocity], other: Resistance
    ) -> Trace[Permeability]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Velocity], other: SpecificEnergy
    ) -> Trace[Velocity]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Velocity], other: SpecificPower
    ) -> Trace[Acceleration]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Velocity], other: SurfaceTension
    ) -> Trace[DynamicViscosity]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Velocity], other: Velocity
    ) -> Trace[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Velocity], other: VelocitySquared
    ) -> Trace[Velocity]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Velocity], other: VolumetricFlowRate
    ) -> Trace[Area]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[VelocitySquared], other: Area
    ) -> Trace[TimeSquared]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[VelocitySquared], other: Energy
    ) -> Trace[Mass]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[VelocitySquared], other: EnergyDensity
    ) -> Trace[Density]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[VelocitySquared], other: FrequencySquared
    ) -> Trace[ReciprocalArea]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[VelocitySquared], other: KinematicViscosity
    ) -> Trace[Time]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[VelocitySquared], other: MolarEnergy
    ) -> Trace[MolarMass]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[VelocitySquared], other: Power
    ) -> Trace[MassFlowRate]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[VelocitySquared], other: Pressure
    ) -> Trace[Density]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[VelocitySquared], other: SpecificEnergy
    ) -> Trace[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[VelocitySquared], other: SpecificHeatCapacity
    ) -> Trace[ReciprocalTemperature]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[VelocitySquared], other: SpecificPower
    ) -> Trace[Frequency]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[VelocitySquared], other: VelocitySquared
    ) -> Trace[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Voltage], other: Charge
    ) -> Trace[Capacitance]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Voltage], other: Current
    ) -> Trace[Conductance]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Voltage], other: Energy
    ) -> Trace[Charge]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Voltage], other: EnergyDensity
    ) -> Trace[VolumeChargeDensity]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Voltage], other: Force
    ) -> Trace[LinearChargeDensity]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Voltage], other: HeatFlux
    ) -> Trace[CurrentDensity]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Voltage], other: LinearChargeDensity
    ) -> Trace[Permittivity]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Voltage], other: MagneticFieldStrength
    ) -> Trace[ElectricalConductivity]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Voltage], other: MagneticFlux
    ) -> Trace[Time]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Voltage], other: MolarEnergy
    ) -> Trace[MolarCharge]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Voltage], other: Power
    ) -> Trace[Current]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Voltage], other: Pressure
    ) -> Trace[VolumeChargeDensity]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Voltage], other: SpecificEnergy
    ) -> Trace[SpecificCharge]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Voltage], other: SpecificPower
    ) -> Trace[SpecificCurrent]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Voltage], other: SurfaceTension
    ) -> Trace[SurfaceChargeDensity]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Voltage], other: VelocitySquared
    ) -> Trace[SpecificCharge]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Voltage], other: Voltage
    ) -> Trace[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Voltage], other: VoltageSquared
    ) -> Trace[Voltage]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[VoltageSquared], other: ElectricFieldStrengthSquared
    ) -> Trace[ReciprocalArea]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[VoltageSquared], other: Energy
    ) -> Trace[Capacitance]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[VoltageSquared], other: Force
    ) -> Trace[Permittivity]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[VoltageSquared], other: Power
    ) -> Trace[Conductance]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[VoltageSquared], other: VoltageSquared
    ) -> Trace[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Volume], other: Activity
    ) -> Trace[ActivityConcentration]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Volume], other: AmountOfSubstance
    ) -> Trace[MolarConcentration]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Volume], other: Charge
    ) -> Trace[VolumeChargeDensity]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Volume], other: Energy
    ) -> Trace[EnergyDensity]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Volume], other: Frequency
    ) -> Trace[ActivityConcentration]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Volume], other: Length
    ) -> Trace[ReciprocalArea]: ...
    @overload
    def __rtruediv__(self: _TraceOperators[Volume], other: Mass) -> Trace[Density]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Volume], other: MolarVolume
    ) -> Trace[EntitiesPerAmount]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Volume], other: Velocity
    ) -> Trace[SurfaceActivity]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Volume], other: Volume
    ) -> Trace[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Volume], other: VolumetricFlowRate
    ) -> Trace[Frequency]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[VolumeChargeDensity], other: Charge
    ) -> Trace[Volume]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[VolumeChargeDensity], other: Current
    ) -> Trace[VolumetricFlowRate]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[VolumeChargeDensity], other: CurrentDensity
    ) -> Trace[Velocity]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[VolumeChargeDensity], other: DynamicViscosity
    ) -> Trace[MagneticFlux]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[VolumeChargeDensity], other: EnergyDensity
    ) -> Trace[Voltage]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[VolumeChargeDensity], other: LinearChargeDensity
    ) -> Trace[Area]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[VolumeChargeDensity], other: MagneticFieldStrength
    ) -> Trace[KinematicViscosity]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[VolumeChargeDensity], other: MagneticFluxDensity
    ) -> Trace[ElectricalResistivity]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[VolumeChargeDensity], other: MolarCharge
    ) -> Trace[MolarVolume]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[VolumeChargeDensity], other: Pressure
    ) -> Trace[Voltage]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[VolumeChargeDensity], other: SurfaceChargeDensity
    ) -> Trace[Length]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[VolumeChargeDensity], other: VolumeChargeDensity
    ) -> Trace[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[VolumetricFlowRate], other: Acceleration
    ) -> Trace[SurfaceActivity]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[VolumetricFlowRate], other: Current
    ) -> Trace[VolumeChargeDensity]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[VolumetricFlowRate], other: Energy
    ) -> Trace[DynamicViscosity]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[VolumetricFlowRate], other: FrequencySquared
    ) -> Trace[ActivityConcentration]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[VolumetricFlowRate], other: MassFlowRate
    ) -> Trace[Density]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[VolumetricFlowRate], other: MolarFlowRate
    ) -> Trace[MolarConcentration]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[VolumetricFlowRate], other: Velocity
    ) -> Trace[ReciprocalArea]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[VolumetricFlowRate], other: Volume
    ) -> Trace[Time]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[VolumetricFlowRate], other: VolumetricFlowRate
    ) -> Trace[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[AmountOfSubstance], other: Numeric
    ) -> Trace[EntitiesPerAmount]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Area], other: Numeric
    ) -> Trace[ReciprocalArea]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Conductance], other: Numeric
    ) -> Trace[Resistance]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[ElectricalConductivity], other: Numeric
    ) -> Trace[ElectricalResistivity]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[ElectricalResistivity], other: Numeric
    ) -> Trace[ElectricalConductivity]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[EntitiesPerAmount], other: Numeric
    ) -> Trace[AmountOfSubstance]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Frequency], other: Numeric
    ) -> Trace[Time]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[FrequencySquared], other: Numeric
    ) -> Trace[TimeSquared]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[FuelConsumption], other: Numeric
    ) -> Trace[FuelEconomy]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[FuelEconomy], other: Numeric
    ) -> Trace[FuelConsumption]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Molality], other: Numeric
    ) -> Trace[MolarMass]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[MolarConcentration], other: Numeric
    ) -> Trace[MolarVolume]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[MolarMass], other: Numeric
    ) -> Trace[Molality]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[MolarVolume], other: Numeric
    ) -> Trace[MolarConcentration]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[ReciprocalArea], other: Numeric
    ) -> Trace[Area]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[ReciprocalTemperature], other: Numeric
    ) -> Trace[TemperatureDelta]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Resistance], other: Numeric
    ) -> Trace[Conductance]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[SampleRate], other: Numeric
    ) -> Trace[SamplingPeriod]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[SamplingPeriod], other: Numeric
    ) -> Trace[SampleRate]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[TemperatureDelta], other: Numeric
    ) -> Trace[ReciprocalTemperature]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[ThermalConductance], other: Numeric
    ) -> Trace[ThermalResistance]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[ThermalResistance], other: Numeric
    ) -> Trace[ThermalConductance]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[Time], other: Numeric
    ) -> Trace[Frequency]: ...
    @overload
    def __rtruediv__(
        self: _TraceOperators[TimeSquared], other: Numeric
    ) -> Trace[FrequencySquared]: ...
    def __rtruediv__(self, other: Any) -> Any:
        return self._operate("__rtruediv__", other)

    @overload
    def __truediv__(
        self: _TraceOperators[AbsorbedDose], other: AbsorbedDose
    ) -> Trace[Proportion]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[AbsorbedDose], other: AbsorbedDoseRate
    ) -> Trace[Time]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[AbsorbedDose], other: Proportion
    ) -> Trace[AbsorbedDose]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[AbsorbedDose], other: Time
    ) -> Trace[AbsorbedDoseRate]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[AbsorbedDoseRate], other: AbsorbedDoseRate
    ) -> Trace[Proportion]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[AbsorbedDoseRate], other: Proportion
    ) -> Trace[AbsorbedDoseRate]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Acceleration], other: Acceleration
    ) -> Trace[Proportion]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Acceleration], other: AngularAcceleration
    ) -> Trace[Length]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Acceleration], other: AngularVelocity
    ) -> Trace[Velocity]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Acceleration], other: AngularVelocitySquared
    ) -> Trace[Length]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Acceleration], other: ElectricFieldStrength
    ) -> Trace[SpecificCharge]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Acceleration], other: Frequency
    ) -> Trace[Velocity]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Acceleration], other: FrequencyDrift
    ) -> Trace[Length]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Acceleration], other: FrequencySquared
    ) -> Trace[Length]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Acceleration], other: Impulse
    ) -> Trace[SpecificActivity]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Acceleration], other: Jerk
    ) -> Trace[Time]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Acceleration], other: Length
    ) -> Trace[FrequencySquared]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Acceleration], other: Momentum
    ) -> Trace[SpecificActivity]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Acceleration], other: Proportion
    ) -> Trace[Acceleration]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Acceleration], other: Snap
    ) -> Trace[TimeSquared]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Acceleration], other: SpecificCharge
    ) -> Trace[ElectricFieldStrength]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Acceleration], other: SpecificHeatCapacity
    ) -> Trace[TemperatureGradient]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Acceleration], other: SurfaceActivity
    ) -> Trace[VolumetricFlowRate]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Acceleration], other: TemperatureGradient
    ) -> Trace[SpecificHeatCapacity]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Acceleration], other: Time
    ) -> Trace[Jerk]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Acceleration], other: TimeSquared
    ) -> Trace[Snap]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Acceleration], other: Velocity
    ) -> Trace[Frequency]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Acceleration], other: VolumetricFlowRate
    ) -> Trace[SurfaceActivity]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Activity], other: Activity
    ) -> Trace[Proportion]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Activity], other: ActivityConcentration
    ) -> Trace[Volume]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Activity], other: Area
    ) -> Trace[SurfaceActivity]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Activity], other: Mass
    ) -> Trace[SpecificActivity]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Activity], other: Proportion
    ) -> Trace[Activity]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Activity], other: SpecificActivity
    ) -> Trace[Mass]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Activity], other: SurfaceActivity
    ) -> Trace[Area]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Activity], other: Volume
    ) -> Trace[ActivityConcentration]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[ActivityConcentration], other: ActivityConcentration
    ) -> Trace[Proportion]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[ActivityConcentration], other: Density
    ) -> Trace[SpecificActivity]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[ActivityConcentration], other: Proportion
    ) -> Trace[ActivityConcentration]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[ActivityConcentration], other: SpecificActivity
    ) -> Trace[Density]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[AmountOfSubstance], other: AmountOfSubstance
    ) -> Trace[Proportion]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[AmountOfSubstance], other: Mass
    ) -> Trace[Molality]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[AmountOfSubstance], other: Molality
    ) -> Trace[Mass]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[AmountOfSubstance], other: MolarConcentration
    ) -> Trace[Volume]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[AmountOfSubstance], other: MolarFlowRate
    ) -> Trace[Time]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[AmountOfSubstance], other: Proportion
    ) -> Trace[AmountOfSubstance]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[AmountOfSubstance], other: Time
    ) -> Trace[MolarFlowRate]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[AmountOfSubstance], other: Volume
    ) -> Trace[MolarConcentration]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[AngularAcceleration], other: AngularAcceleration
    ) -> Trace[Proportion]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[AngularAcceleration], other: AngularDisplacement
    ) -> Trace[FrequencySquared]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[AngularAcceleration], other: AngularJerk
    ) -> Trace[Time]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[AngularAcceleration], other: AngularVelocity
    ) -> Trace[Frequency]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[AngularAcceleration], other: Frequency
    ) -> Trace[AngularVelocity]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[AngularAcceleration], other: FrequencySquared
    ) -> Trace[AngularDisplacement]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[AngularAcceleration], other: Proportion
    ) -> Trace[AngularAcceleration]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[AngularAcceleration], other: Time
    ) -> Trace[AngularJerk]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[AngularDisplacement], other: AngularAcceleration
    ) -> Trace[TimeSquared]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[AngularDisplacement], other: AngularDisplacement
    ) -> Trace[Proportion]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[AngularDisplacement], other: AngularJerk
    ) -> Trace[TimeCubed]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[AngularDisplacement], other: AngularVelocity
    ) -> Trace[Time]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[AngularDisplacement], other: Proportion
    ) -> Trace[AngularDisplacement]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[AngularDisplacement], other: Time
    ) -> Trace[AngularVelocity]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[AngularDisplacement], other: TimeCubed
    ) -> Trace[AngularJerk]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[AngularDisplacement], other: TimeSquared
    ) -> Trace[AngularAcceleration]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[AngularJerk], other: AngularAcceleration
    ) -> Trace[Frequency]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[AngularJerk], other: AngularJerk
    ) -> Trace[Proportion]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[AngularJerk], other: AngularVelocity
    ) -> Trace[FrequencySquared]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[AngularJerk], other: Frequency
    ) -> Trace[AngularAcceleration]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[AngularJerk], other: FrequencySquared
    ) -> Trace[AngularVelocity]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[AngularJerk], other: Proportion
    ) -> Trace[AngularJerk]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[AngularMomentum], other: AngularMomentum
    ) -> Trace[Proportion]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[AngularMomentum], other: AngularVelocity
    ) -> Trace[MomentOfInertia]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[AngularMomentum], other: MomentOfInertia
    ) -> Trace[AngularVelocity]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[AngularMomentum], other: Proportion
    ) -> Trace[AngularMomentum]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[AngularMomentum], other: Time
    ) -> Trace[Torque]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[AngularMomentum], other: Torque
    ) -> Trace[Time]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[AngularVelocity], other: AngularAcceleration
    ) -> Trace[Time]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[AngularVelocity], other: AngularDisplacement
    ) -> Trace[Frequency]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[AngularVelocity], other: AngularJerk
    ) -> Trace[TimeSquared]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[AngularVelocity], other: AngularVelocity
    ) -> Trace[Proportion]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[AngularVelocity], other: Frequency
    ) -> Trace[AngularDisplacement]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[AngularVelocity], other: Proportion
    ) -> Trace[AngularVelocity]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[AngularVelocity], other: Time
    ) -> Trace[AngularAcceleration]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[AngularVelocity], other: TimeSquared
    ) -> Trace[AngularJerk]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[AngularVelocitySquared], other: AngularAcceleration
    ) -> Trace[AngularDisplacement]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[AngularVelocitySquared], other: AngularDisplacement
    ) -> Trace[AngularAcceleration]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[AngularVelocitySquared], other: AngularVelocity
    ) -> Trace[AngularVelocity]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[AngularVelocitySquared], other: AngularVelocitySquared
    ) -> Trace[Proportion]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[AngularVelocitySquared], other: Proportion
    ) -> Trace[AngularVelocitySquared]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[ApparentPower], other: ApparentPower
    ) -> Trace[Proportion]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[ApparentPower], other: Proportion
    ) -> Trace[ApparentPower]: ...
    @overload
    def __truediv__(self: _TraceOperators[Area], other: Area) -> Trace[Proportion]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Area], other: KinematicViscosity
    ) -> Trace[Time]: ...
    @overload
    def __truediv__(self: _TraceOperators[Area], other: Length) -> Trace[Length]: ...
    @overload
    def __truediv__(self: _TraceOperators[Area], other: Proportion) -> Trace[Area]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Area], other: SpecificEnergy
    ) -> Trace[TimeSquared]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Area], other: SpecificPower
    ) -> Trace[TimeCubed]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Area], other: Time
    ) -> Trace[KinematicViscosity]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Area], other: TimeCubed
    ) -> Trace[SpecificPower]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Area], other: VelocitySquared
    ) -> Trace[TimeSquared]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[BaudRate], other: BaudRate
    ) -> Trace[Proportion]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[BaudRate], other: Proportion
    ) -> Trace[BaudRate]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Capacitance], other: Capacitance
    ) -> Trace[Proportion]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Capacitance], other: Conductance
    ) -> Trace[Time]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Capacitance], other: Length
    ) -> Trace[Permittivity]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Capacitance], other: Permittivity
    ) -> Trace[Length]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Capacitance], other: Proportion
    ) -> Trace[Capacitance]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Capacitance], other: Time
    ) -> Trace[Conductance]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[CatalyticActivity], other: CatalyticActivity
    ) -> Trace[Proportion]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[CatalyticActivity], other: Proportion
    ) -> Trace[CatalyticActivity]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Charge], other: AmountOfSubstance
    ) -> Trace[MolarCharge]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Charge], other: Area
    ) -> Trace[SurfaceChargeDensity]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Charge], other: Capacitance
    ) -> Trace[Voltage]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Charge], other: Charge
    ) -> Trace[Proportion]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Charge], other: Conductance
    ) -> Trace[MagneticFlux]: ...
    @overload
    def __truediv__(self: _TraceOperators[Charge], other: Current) -> Trace[Time]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Charge], other: Length
    ) -> Trace[LinearChargeDensity]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Charge], other: LinearChargeDensity
    ) -> Trace[Length]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Charge], other: MagneticFlux
    ) -> Trace[Conductance]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Charge], other: Mass
    ) -> Trace[SpecificCharge]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Charge], other: MolarCharge
    ) -> Trace[AmountOfSubstance]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Charge], other: Proportion
    ) -> Trace[Charge]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Charge], other: SpecificCharge
    ) -> Trace[Mass]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Charge], other: SurfaceChargeDensity
    ) -> Trace[Area]: ...
    @overload
    def __truediv__(self: _TraceOperators[Charge], other: Time) -> Trace[Current]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Charge], other: Voltage
    ) -> Trace[Capacitance]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Charge], other: Volume
    ) -> Trace[VolumeChargeDensity]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Charge], other: VolumeChargeDensity
    ) -> Trace[Volume]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Conductance], other: Capacitance
    ) -> Trace[Frequency]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Conductance], other: Conductance
    ) -> Trace[Proportion]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Conductance], other: ElectricalConductivity
    ) -> Trace[Length]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Conductance], other: Frequency
    ) -> Trace[Capacitance]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Conductance], other: Length
    ) -> Trace[ElectricalConductivity]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Conductance], other: Permittivity
    ) -> Trace[Velocity]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Conductance], other: Proportion
    ) -> Trace[Conductance]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Conductance], other: Velocity
    ) -> Trace[Permittivity]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Current], other: Area
    ) -> Trace[CurrentDensity]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Current], other: Charge
    ) -> Trace[Frequency]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Current], other: Conductance
    ) -> Trace[Voltage]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Current], other: Current
    ) -> Trace[Proportion]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Current], other: CurrentDensity
    ) -> Trace[Area]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Current], other: Frequency
    ) -> Trace[Charge]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Current], other: KinematicViscosity
    ) -> Trace[SurfaceChargeDensity]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Current], other: Length
    ) -> Trace[MagneticFieldStrength]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Current], other: LinearChargeDensity
    ) -> Trace[Velocity]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Current], other: MagneticFieldStrength
    ) -> Trace[Length]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Current], other: Mass
    ) -> Trace[SpecificCurrent]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Current], other: MassFlowRate
    ) -> Trace[SpecificCharge]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Current], other: MolarCharge
    ) -> Trace[MolarFlowRate]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Current], other: MolarFlowRate
    ) -> Trace[MolarCharge]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Current], other: Proportion
    ) -> Trace[Current]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Current], other: SpecificCharge
    ) -> Trace[MassFlowRate]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Current], other: SpecificCurrent
    ) -> Trace[Mass]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Current], other: SurfaceChargeDensity
    ) -> Trace[KinematicViscosity]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Current], other: Velocity
    ) -> Trace[LinearChargeDensity]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Current], other: Voltage
    ) -> Trace[Conductance]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Current], other: VolumeChargeDensity
    ) -> Trace[VolumetricFlowRate]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Current], other: VolumetricFlowRate
    ) -> Trace[VolumeChargeDensity]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[CurrentDensity], other: Charge
    ) -> Trace[SurfaceActivity]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[CurrentDensity], other: Current
    ) -> Trace[ReciprocalArea]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[CurrentDensity], other: CurrentDensity
    ) -> Trace[Proportion]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[CurrentDensity], other: ElectricFieldStrength
    ) -> Trace[ElectricalConductivity]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[CurrentDensity], other: ElectricalConductivity
    ) -> Trace[ElectricFieldStrength]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[CurrentDensity], other: Frequency
    ) -> Trace[SurfaceChargeDensity]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[CurrentDensity], other: Proportion
    ) -> Trace[CurrentDensity]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[CurrentDensity], other: ReciprocalArea
    ) -> Trace[Current]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[CurrentDensity], other: SurfaceActivity
    ) -> Trace[Charge]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[CurrentDensity], other: SurfaceChargeDensity
    ) -> Trace[Frequency]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[CurrentDensity], other: Velocity
    ) -> Trace[VolumeChargeDensity]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[CurrentDensity], other: VolumeChargeDensity
    ) -> Trace[Velocity]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[CurrentSquared], other: Conductance
    ) -> Trace[Power]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[CurrentSquared], other: Current
    ) -> Trace[Current]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[CurrentSquared], other: CurrentSquared
    ) -> Trace[Proportion]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[CurrentSquared], other: Power
    ) -> Trace[Conductance]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[CurrentSquared], other: Proportion
    ) -> Trace[CurrentSquared]: ...
    @overload
    def __truediv__(self: _TraceOperators[Data], other: Data) -> Trace[Proportion]: ...
    @overload
    def __truediv__(self: _TraceOperators[Data], other: DataRate) -> Trace[Time]: ...
    @overload
    def __truediv__(self: _TraceOperators[Data], other: Proportion) -> Trace[Data]: ...
    @overload
    def __truediv__(self: _TraceOperators[Data], other: Time) -> Trace[DataRate]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[DataRate], other: Data
    ) -> Trace[Frequency]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[DataRate], other: DataRate
    ) -> Trace[Proportion]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[DataRate], other: Frequency
    ) -> Trace[Data]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[DataRate], other: Proportion
    ) -> Trace[DataRate]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Density], other: Density
    ) -> Trace[Proportion]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Density], other: MolarConcentration
    ) -> Trace[MolarMass]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Density], other: MolarMass
    ) -> Trace[MolarConcentration]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Density], other: Proportion
    ) -> Trace[Density]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[DynamicViscosity], other: Density
    ) -> Trace[KinematicViscosity]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[DynamicViscosity], other: DynamicViscosity
    ) -> Trace[Proportion]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[DynamicViscosity], other: EnergyDensity
    ) -> Trace[Time]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[DynamicViscosity], other: FirstMomentOfMass
    ) -> Trace[SurfaceActivity]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[DynamicViscosity], other: Impulse
    ) -> Trace[ReciprocalArea]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[DynamicViscosity], other: KinematicViscosity
    ) -> Trace[Density]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[DynamicViscosity], other: LinearChargeDensity
    ) -> Trace[MagneticFluxDensity]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[DynamicViscosity], other: MagneticFlux
    ) -> Trace[VolumeChargeDensity]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[DynamicViscosity], other: MagneticFluxDensity
    ) -> Trace[LinearChargeDensity]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[DynamicViscosity], other: Momentum
    ) -> Trace[ReciprocalArea]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[DynamicViscosity], other: Pressure
    ) -> Trace[Time]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[DynamicViscosity], other: Proportion
    ) -> Trace[DynamicViscosity]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[DynamicViscosity], other: SurfaceActivity
    ) -> Trace[FirstMomentOfMass]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[DynamicViscosity], other: VolumeChargeDensity
    ) -> Trace[MagneticFlux]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[ElectricFieldStrength], other: Current
    ) -> Trace[ResistancePerLength]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[ElectricFieldStrength], other: CurrentDensity
    ) -> Trace[ElectricalResistivity]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[ElectricFieldStrength], other: ElectricFieldStrength
    ) -> Trace[Proportion]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[ElectricFieldStrength], other: ElectricalResistivity
    ) -> Trace[CurrentDensity]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[ElectricFieldStrength], other: MagneticFieldStrength
    ) -> Trace[Resistance]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[ElectricFieldStrength], other: MagneticFluxDensity
    ) -> Trace[Velocity]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[ElectricFieldStrength], other: Proportion
    ) -> Trace[ElectricFieldStrength]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[ElectricFieldStrength], other: Resistance
    ) -> Trace[MagneticFieldStrength]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[ElectricFieldStrength], other: ResistancePerLength
    ) -> Trace[Current]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[ElectricFieldStrength], other: Velocity
    ) -> Trace[MagneticFluxDensity]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[ElectricFieldStrengthSquared],
        other: ElectricFieldStrength,
    ) -> Trace[ElectricFieldStrength]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[ElectricFieldStrengthSquared],
        other: ElectricFieldStrengthSquared,
    ) -> Trace[Proportion]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[ElectricFieldStrengthSquared], other: HeatFlux
    ) -> Trace[Resistance]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[ElectricFieldStrengthSquared], other: Proportion
    ) -> Trace[ElectricFieldStrengthSquared]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[ElectricFieldStrengthSquared], other: ReciprocalArea
    ) -> Trace[VoltageSquared]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[ElectricFieldStrengthSquared], other: Resistance
    ) -> Trace[HeatFlux]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[ElectricFieldStrengthSquared], other: VoltageSquared
    ) -> Trace[ReciprocalArea]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[ElectricFluxDensity], other: ElectricFieldStrength
    ) -> Trace[Permittivity]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[ElectricFluxDensity], other: ElectricFluxDensity
    ) -> Trace[Proportion]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[ElectricFluxDensity], other: Permittivity
    ) -> Trace[ElectricFieldStrength]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[ElectricFluxDensity], other: Proportion
    ) -> Trace[ElectricFluxDensity]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[ElectricalConductivity], other: ElectricalConductivity
    ) -> Trace[Proportion]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[ElectricalConductivity], other: Frequency
    ) -> Trace[Permittivity]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[ElectricalConductivity], other: Permittivity
    ) -> Trace[Frequency]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[ElectricalConductivity], other: Proportion
    ) -> Trace[ElectricalConductivity]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[ElectricalResistivity], other: Area
    ) -> Trace[ResistancePerLength]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[ElectricalResistivity], other: ElectricalResistivity
    ) -> Trace[Proportion]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[ElectricalResistivity], other: Inductance
    ) -> Trace[Velocity]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[ElectricalResistivity], other: KinematicViscosity
    ) -> Trace[Permeability]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[ElectricalResistivity], other: Length
    ) -> Trace[Resistance]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[ElectricalResistivity], other: Permeability
    ) -> Trace[KinematicViscosity]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[ElectricalResistivity], other: Proportion
    ) -> Trace[ElectricalResistivity]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[ElectricalResistivity], other: Resistance
    ) -> Trace[Length]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[ElectricalResistivity], other: ResistancePerLength
    ) -> Trace[Area]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[ElectricalResistivity], other: Velocity
    ) -> Trace[Inductance]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Energy], other: Acceleration
    ) -> Trace[FirstMomentOfMass]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Energy], other: AmountOfSubstance
    ) -> Trace[MolarEnergy]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Energy], other: AngularDisplacement
    ) -> Trace[Torque]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Energy], other: AngularMomentum
    ) -> Trace[AngularVelocity]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Energy], other: AngularVelocity
    ) -> Trace[AngularMomentum]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Energy], other: AngularVelocitySquared
    ) -> Trace[MomentOfInertia]: ...
    @overload
    def __truediv__(self: _TraceOperators[Energy], other: Area) -> Trace[Fluence]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Energy], other: Capacitance
    ) -> Trace[VoltageSquared]: ...
    @overload
    def __truediv__(self: _TraceOperators[Energy], other: Charge) -> Trace[Voltage]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Energy], other: Current
    ) -> Trace[MagneticFlux]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Energy], other: CurrentSquared
    ) -> Trace[Inductance]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Energy], other: DynamicViscosity
    ) -> Trace[VolumetricFlowRate]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Energy], other: Energy
    ) -> Trace[Proportion]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Energy], other: EnergyDensity
    ) -> Trace[Volume]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Energy], other: FirstMomentOfMass
    ) -> Trace[Acceleration]: ...
    @overload
    def __truediv__(self: _TraceOperators[Energy], other: Fluence) -> Trace[Area]: ...
    @overload
    def __truediv__(self: _TraceOperators[Energy], other: Force) -> Trace[Length]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Energy], other: HeatCapacity
    ) -> Trace[TemperatureDelta]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Energy], other: Impulse
    ) -> Trace[Velocity]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Energy], other: Inductance
    ) -> Trace[CurrentSquared]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Energy], other: KinematicViscosity
    ) -> Trace[MassFlowRate]: ...
    @overload
    def __truediv__(self: _TraceOperators[Energy], other: Length) -> Trace[Force]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Energy], other: MagneticFlux
    ) -> Trace[Current]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Energy], other: Mass
    ) -> Trace[SpecificEnergy]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Energy], other: MassFlowRate
    ) -> Trace[KinematicViscosity]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Energy], other: MolarEnergy
    ) -> Trace[AmountOfSubstance]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Energy], other: MomentOfInertia
    ) -> Trace[AngularVelocitySquared]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Energy], other: Momentum
    ) -> Trace[Velocity]: ...
    @overload
    def __truediv__(self: _TraceOperators[Energy], other: Power) -> Trace[Time]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Energy], other: Pressure
    ) -> Trace[Volume]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Energy], other: Proportion
    ) -> Trace[Energy]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Energy], other: SpecificEnergy
    ) -> Trace[Mass]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Energy], other: SurfaceTension
    ) -> Trace[Area]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Energy], other: TemperatureDelta
    ) -> Trace[HeatCapacity]: ...
    @overload
    def __truediv__(self: _TraceOperators[Energy], other: Time) -> Trace[Power]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Energy], other: Torque
    ) -> Trace[AngularDisplacement]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Energy], other: VelocitySquared
    ) -> Trace[Mass]: ...
    @overload
    def __truediv__(self: _TraceOperators[Energy], other: Voltage) -> Trace[Charge]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Energy], other: VoltageSquared
    ) -> Trace[Capacitance]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Energy], other: Volume
    ) -> Trace[EnergyDensity]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Energy], other: VolumetricFlowRate
    ) -> Trace[DynamicViscosity]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[EnergyDensity], other: Density
    ) -> Trace[SpecificEnergy]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[EnergyDensity], other: DynamicViscosity
    ) -> Trace[Frequency]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[EnergyDensity], other: ElectricFieldStrength
    ) -> Trace[SurfaceChargeDensity]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[EnergyDensity], other: ElectricFieldStrengthSquared
    ) -> Trace[Permittivity]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[EnergyDensity], other: EnergyDensity
    ) -> Trace[Proportion]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[EnergyDensity], other: Force
    ) -> Trace[ReciprocalArea]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[EnergyDensity], other: Frequency
    ) -> Trace[DynamicViscosity]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[EnergyDensity], other: Impulse
    ) -> Trace[SurfaceActivity]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[EnergyDensity], other: MagneticFieldStrength
    ) -> Trace[MagneticFluxDensity]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[EnergyDensity], other: MagneticFluxDensity
    ) -> Trace[MagneticFieldStrength]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[EnergyDensity], other: MolarConcentration
    ) -> Trace[MolarEnergy]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[EnergyDensity], other: MolarEnergy
    ) -> Trace[MolarConcentration]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[EnergyDensity], other: Momentum
    ) -> Trace[SurfaceActivity]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[EnergyDensity], other: Permittivity
    ) -> Trace[ElectricFieldStrengthSquared]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[EnergyDensity], other: Pressure
    ) -> Trace[Proportion]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[EnergyDensity], other: Proportion
    ) -> Trace[EnergyDensity]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[EnergyDensity], other: ReciprocalArea
    ) -> Trace[Force]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[EnergyDensity], other: SpecificEnergy
    ) -> Trace[Density]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[EnergyDensity], other: SurfaceChargeDensity
    ) -> Trace[ElectricFieldStrength]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[EnergyDensity], other: VelocitySquared
    ) -> Trace[Density]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[EnergyDensity], other: Voltage
    ) -> Trace[VolumeChargeDensity]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[EnergyDensity], other: VolumeChargeDensity
    ) -> Trace[Voltage]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[EntitiesPerAmount], other: EntitiesPerAmount
    ) -> Trace[Proportion]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[EntitiesPerAmount], other: Proportion
    ) -> Trace[EntitiesPerAmount]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Entropy], other: AmountOfSubstance
    ) -> Trace[MolarEntropy]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Entropy], other: Entropy
    ) -> Trace[Proportion]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Entropy], other: Mass
    ) -> Trace[SpecificEntropy]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Entropy], other: MolarEntropy
    ) -> Trace[AmountOfSubstance]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Entropy], other: Proportion
    ) -> Trace[Entropy]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Entropy], other: SpecificEntropy
    ) -> Trace[Mass]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[EquivalentDose], other: EquivalentDose
    ) -> Trace[Proportion]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[EquivalentDose], other: EquivalentDoseRate
    ) -> Trace[Time]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[EquivalentDose], other: Proportion
    ) -> Trace[EquivalentDose]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[EquivalentDose], other: Time
    ) -> Trace[EquivalentDoseRate]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[EquivalentDoseRate], other: EquivalentDoseRate
    ) -> Trace[Proportion]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[EquivalentDoseRate], other: Proportion
    ) -> Trace[EquivalentDoseRate]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Exposure], other: Exposure
    ) -> Trace[Proportion]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Exposure], other: ExposureRate
    ) -> Trace[Time]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Exposure], other: Proportion
    ) -> Trace[Exposure]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Exposure], other: Time
    ) -> Trace[ExposureRate]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[ExposureRate], other: ExposureRate
    ) -> Trace[Proportion]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[ExposureRate], other: Proportion
    ) -> Trace[ExposureRate]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[FirstMomentOfMass], other: FirstMomentOfMass
    ) -> Trace[Proportion]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[FirstMomentOfMass], other: Force
    ) -> Trace[TimeSquared]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[FirstMomentOfMass], other: Impulse
    ) -> Trace[Time]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[FirstMomentOfMass], other: Length
    ) -> Trace[Mass]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[FirstMomentOfMass], other: Mass
    ) -> Trace[Length]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[FirstMomentOfMass], other: Momentum
    ) -> Trace[Time]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[FirstMomentOfMass], other: Proportion
    ) -> Trace[FirstMomentOfMass]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[FirstMomentOfMass], other: TimeSquared
    ) -> Trace[Force]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Fluence], other: Fluence
    ) -> Trace[Proportion]: ...
    @overload
    def __truediv__(self: _TraceOperators[Fluence], other: HeatFlux) -> Trace[Time]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Fluence], other: Proportion
    ) -> Trace[Fluence]: ...
    @overload
    def __truediv__(self: _TraceOperators[Fluence], other: Time) -> Trace[HeatFlux]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Force], other: Acceleration
    ) -> Trace[Mass]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Force], other: AngularVelocity
    ) -> Trace[Momentum]: ...
    @overload
    def __truediv__(self: _TraceOperators[Force], other: Area) -> Trace[Pressure]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Force], other: Charge
    ) -> Trace[ElectricFieldStrength]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Force], other: CurrentSquared
    ) -> Trace[Permeability]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Force], other: DynamicViscosity
    ) -> Trace[KinematicViscosity]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Force], other: ElectricFieldStrength
    ) -> Trace[Charge]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Force], other: EnergyDensity
    ) -> Trace[Area]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Force], other: FirstMomentOfMass
    ) -> Trace[FrequencySquared]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Force], other: Force
    ) -> Trace[Proportion]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Force], other: Frequency
    ) -> Trace[Impulse]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Force], other: FrequencySquared
    ) -> Trace[FirstMomentOfMass]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Force], other: HeatCapacity
    ) -> Trace[TemperatureGradient]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Force], other: Impulse
    ) -> Trace[Frequency]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Force], other: KinematicViscosity
    ) -> Trace[DynamicViscosity]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Force], other: Length
    ) -> Trace[SurfaceTension]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Force], other: LinearChargeDensity
    ) -> Trace[Voltage]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Force], other: MagneticFieldStrength
    ) -> Trace[MagneticFlux]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Force], other: MagneticFlux
    ) -> Trace[MagneticFieldStrength]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Force], other: Mass
    ) -> Trace[Acceleration]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Force], other: MassFlowRate
    ) -> Trace[Velocity]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Force], other: Momentum
    ) -> Trace[Frequency]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Force], other: Permeability
    ) -> Trace[CurrentSquared]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Force], other: Permittivity
    ) -> Trace[VoltageSquared]: ...
    @overload
    def __truediv__(self: _TraceOperators[Force], other: Pressure) -> Trace[Area]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Force], other: Proportion
    ) -> Trace[Force]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Force], other: SurfaceTension
    ) -> Trace[Length]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Force], other: TemperatureGradient
    ) -> Trace[HeatCapacity]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Force], other: Velocity
    ) -> Trace[MassFlowRate]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Force], other: Voltage
    ) -> Trace[LinearChargeDensity]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Force], other: VoltageSquared
    ) -> Trace[Permittivity]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Frequency], other: ActivityConcentration
    ) -> Trace[Volume]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Frequency], other: Area
    ) -> Trace[SurfaceActivity]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Frequency], other: EntitiesPerAmount
    ) -> Trace[MolarFlowRate]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Frequency], other: Frequency
    ) -> Trace[Proportion]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Frequency], other: FrequencyDrift
    ) -> Trace[Time]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Frequency], other: FrequencySquared
    ) -> Trace[Time]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Frequency], other: HeatingRate
    ) -> Trace[ReciprocalTemperature]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Frequency], other: KinematicViscosity
    ) -> Trace[ReciprocalArea]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Frequency], other: MagneticFluxDensity
    ) -> Trace[SpecificCharge]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Frequency], other: Mass
    ) -> Trace[SpecificActivity]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Frequency], other: MolarFlowRate
    ) -> Trace[EntitiesPerAmount]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Frequency], other: Proportion
    ) -> Trace[Frequency]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Frequency], other: ReciprocalArea
    ) -> Trace[KinematicViscosity]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Frequency], other: ReciprocalTemperature
    ) -> Trace[HeatingRate]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Frequency], other: SpecificActivity
    ) -> Trace[Mass]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Frequency], other: SpecificCharge
    ) -> Trace[MagneticFluxDensity]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Frequency], other: SurfaceActivity
    ) -> Trace[Area]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Frequency], other: Time
    ) -> Trace[FrequencyDrift]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Frequency], other: Volume
    ) -> Trace[ActivityConcentration]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[FrequencyDrift], other: FrequencyDrift
    ) -> Trace[Proportion]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[FrequencyDrift], other: Proportion
    ) -> Trace[FrequencyDrift]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[FrequencySquared], other: ActivityConcentration
    ) -> Trace[VolumetricFlowRate]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[FrequencySquared], other: Frequency
    ) -> Trace[Frequency]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[FrequencySquared], other: FrequencySquared
    ) -> Trace[Proportion]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[FrequencySquared], other: KinematicViscosity
    ) -> Trace[SurfaceActivity]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[FrequencySquared], other: MagneticFluxDensity
    ) -> Trace[SpecificCurrent]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[FrequencySquared], other: MassFlowRate
    ) -> Trace[SpecificActivity]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[FrequencySquared], other: Proportion
    ) -> Trace[FrequencySquared]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[FrequencySquared], other: SpecificActivity
    ) -> Trace[MassFlowRate]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[FrequencySquared], other: SpecificCurrent
    ) -> Trace[MagneticFluxDensity]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[FrequencySquared], other: SpecificEnergy
    ) -> Trace[ReciprocalArea]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[FrequencySquared], other: SurfaceActivity
    ) -> Trace[KinematicViscosity]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[FrequencySquared], other: VelocitySquared
    ) -> Trace[ReciprocalArea]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[FrequencySquared], other: VolumetricFlowRate
    ) -> Trace[ActivityConcentration]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[FuelConsumption], other: FuelConsumption
    ) -> Trace[Proportion]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[FuelConsumption], other: Proportion
    ) -> Trace[FuelConsumption]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[FuelEconomy], other: FuelEconomy
    ) -> Trace[Proportion]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[FuelEconomy], other: Proportion
    ) -> Trace[FuelEconomy]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[HeatCapacity], other: AmountOfSubstance
    ) -> Trace[MolarHeatCapacity]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[HeatCapacity], other: Energy
    ) -> Trace[ReciprocalTemperature]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[HeatCapacity], other: HeatCapacity
    ) -> Trace[Proportion]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[HeatCapacity], other: Mass
    ) -> Trace[SpecificHeatCapacity]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[HeatCapacity], other: MolarHeatCapacity
    ) -> Trace[AmountOfSubstance]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[HeatCapacity], other: Proportion
    ) -> Trace[HeatCapacity]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[HeatCapacity], other: ReciprocalTemperature
    ) -> Trace[Energy]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[HeatCapacity], other: SpecificHeatCapacity
    ) -> Trace[Mass]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[HeatCapacity], other: ThermalConductance
    ) -> Trace[Time]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[HeatCapacity], other: Time
    ) -> Trace[ThermalConductance]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[HeatFlux], other: Acceleration
    ) -> Trace[DynamicViscosity]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[HeatFlux], other: Conductance
    ) -> Trace[ElectricFieldStrengthSquared]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[HeatFlux], other: CurrentDensity
    ) -> Trace[Voltage]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[HeatFlux], other: DynamicViscosity
    ) -> Trace[Acceleration]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[HeatFlux], other: ElectricFieldStrength
    ) -> Trace[MagneticFieldStrength]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[HeatFlux], other: ElectricFieldStrengthSquared
    ) -> Trace[Conductance]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[HeatFlux], other: Energy
    ) -> Trace[SurfaceActivity]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[HeatFlux], other: EnergyDensity
    ) -> Trace[Velocity]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[HeatFlux], other: Frequency
    ) -> Trace[SurfaceTension]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[HeatFlux], other: FrequencySquared
    ) -> Trace[MassFlowRate]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[HeatFlux], other: HeatFlux
    ) -> Trace[Proportion]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[HeatFlux], other: MagneticFieldStrength
    ) -> Trace[ElectricFieldStrength]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[HeatFlux], other: MassFlowRate
    ) -> Trace[FrequencySquared]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[HeatFlux], other: Power
    ) -> Trace[ReciprocalArea]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[HeatFlux], other: Pressure
    ) -> Trace[Velocity]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[HeatFlux], other: Proportion
    ) -> Trace[HeatFlux]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[HeatFlux], other: ReciprocalArea
    ) -> Trace[Power]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[HeatFlux], other: SurfaceActivity
    ) -> Trace[Energy]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[HeatFlux], other: SurfaceTension
    ) -> Trace[Frequency]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[HeatFlux], other: TemperatureGradient
    ) -> Trace[ThermalConductivity]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[HeatFlux], other: ThermalConductivity
    ) -> Trace[TemperatureGradient]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[HeatFlux], other: Voltage
    ) -> Trace[CurrentDensity]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[HeatingRate], other: Frequency
    ) -> Trace[TemperatureDelta]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[HeatingRate], other: HeatingRate
    ) -> Trace[Proportion]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[HeatingRate], other: Proportion
    ) -> Trace[HeatingRate]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[HeatingRate], other: TemperatureDelta
    ) -> Trace[Frequency]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[HeatingRate], other: TemperatureGradient
    ) -> Trace[Velocity]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[HeatingRate], other: Velocity
    ) -> Trace[TemperatureGradient]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Illuminance], other: Frequency
    ) -> Trace[LuminousExposure]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Illuminance], other: HeatFlux
    ) -> Trace[LuminousEfficacy]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Illuminance], other: Illuminance
    ) -> Trace[Proportion]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Illuminance], other: Luminance
    ) -> Trace[SolidAngle]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Illuminance], other: LuminousEfficacy
    ) -> Trace[HeatFlux]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Illuminance], other: LuminousEnergy
    ) -> Trace[SurfaceActivity]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Illuminance], other: LuminousExposure
    ) -> Trace[Frequency]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Illuminance], other: LuminousFlux
    ) -> Trace[ReciprocalArea]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Illuminance], other: Proportion
    ) -> Trace[Illuminance]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Illuminance], other: ReciprocalArea
    ) -> Trace[LuminousFlux]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Illuminance], other: SolidAngle
    ) -> Trace[Luminance]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Illuminance], other: SurfaceActivity
    ) -> Trace[LuminousEnergy]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Impedance], other: Impedance
    ) -> Trace[Proportion]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Impedance], other: Proportion
    ) -> Trace[Impedance]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Impulse], other: Area
    ) -> Trace[DynamicViscosity]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Impulse], other: DynamicViscosity
    ) -> Trace[Area]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Impulse], other: FirstMomentOfMass
    ) -> Trace[Frequency]: ...
    @overload
    def __truediv__(self: _TraceOperators[Impulse], other: Force) -> Trace[Time]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Impulse], other: Frequency
    ) -> Trace[FirstMomentOfMass]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Impulse], other: Impulse
    ) -> Trace[Proportion]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Impulse], other: Length
    ) -> Trace[MassFlowRate]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Impulse], other: LinearChargeDensity
    ) -> Trace[MagneticFlux]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Impulse], other: MagneticFlux
    ) -> Trace[LinearChargeDensity]: ...
    @overload
    def __truediv__(self: _TraceOperators[Impulse], other: Mass) -> Trace[Velocity]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Impulse], other: MassFlowRate
    ) -> Trace[Length]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Impulse], other: Momentum
    ) -> Trace[Proportion]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Impulse], other: Proportion
    ) -> Trace[Impulse]: ...
    @overload
    def __truediv__(self: _TraceOperators[Impulse], other: Time) -> Trace[Force]: ...
    @overload
    def __truediv__(self: _TraceOperators[Impulse], other: Velocity) -> Trace[Mass]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Inductance], other: Inductance
    ) -> Trace[Proportion]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Inductance], other: Length
    ) -> Trace[Permeability]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Inductance], other: Permeability
    ) -> Trace[Length]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Inductance], other: Proportion
    ) -> Trace[Inductance]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Inductance], other: Resistance
    ) -> Trace[Time]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Inductance], other: Time
    ) -> Trace[Resistance]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Jerk], other: Acceleration
    ) -> Trace[Frequency]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Jerk], other: AngularJerk
    ) -> Trace[Length]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Jerk], other: ElectricFieldStrength
    ) -> Trace[SpecificCurrent]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Jerk], other: Force
    ) -> Trace[SpecificActivity]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Jerk], other: Frequency
    ) -> Trace[Acceleration]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Jerk], other: FrequencySquared
    ) -> Trace[Velocity]: ...
    @overload
    def __truediv__(self: _TraceOperators[Jerk], other: Jerk) -> Trace[Proportion]: ...
    @overload
    def __truediv__(self: _TraceOperators[Jerk], other: Proportion) -> Trace[Jerk]: ...
    @overload
    def __truediv__(self: _TraceOperators[Jerk], other: Snap) -> Trace[Time]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Jerk], other: SpecificActivity
    ) -> Trace[Force]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Jerk], other: SpecificCurrent
    ) -> Trace[ElectricFieldStrength]: ...
    @overload
    def __truediv__(self: _TraceOperators[Jerk], other: Time) -> Trace[Snap]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Jerk], other: Velocity
    ) -> Trace[FrequencySquared]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[KinematicViscosity], other: Area
    ) -> Trace[Frequency]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[KinematicViscosity], other: Frequency
    ) -> Trace[Area]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[KinematicViscosity], other: KinematicViscosity
    ) -> Trace[Proportion]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[KinematicViscosity], other: Length
    ) -> Trace[Velocity]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[KinematicViscosity], other: MagneticFlux
    ) -> Trace[SpecificCharge]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[KinematicViscosity], other: Proportion
    ) -> Trace[KinematicViscosity]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[KinematicViscosity], other: SpecificCharge
    ) -> Trace[MagneticFlux]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[KinematicViscosity], other: SpecificEnergy
    ) -> Trace[Time]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[KinematicViscosity], other: SpecificPower
    ) -> Trace[TimeSquared]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[KinematicViscosity], other: TimeSquared
    ) -> Trace[SpecificPower]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[KinematicViscosity], other: Velocity
    ) -> Trace[Length]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[KinematicViscosity], other: VelocitySquared
    ) -> Trace[Time]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Length], other: Acceleration
    ) -> Trace[TimeSquared]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Length], other: AngularDisplacement
    ) -> Trace[Length]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Length], other: Conductance
    ) -> Trace[ElectricalResistivity]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Length], other: ElectricalResistivity
    ) -> Trace[Conductance]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Length], other: FuelEconomy
    ) -> Trace[Volume]: ...
    @overload
    def __truediv__(self: _TraceOperators[Length], other: Jerk) -> Trace[TimeCubed]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Length], other: Length
    ) -> Trace[Proportion]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Length], other: LengthTemperature
    ) -> Trace[ReciprocalTemperature]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Length], other: Proportion
    ) -> Trace[Length]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Length], other: ReciprocalArea
    ) -> Trace[Volume]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Length], other: ReciprocalTemperature
    ) -> Trace[LengthTemperature]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Length], other: Snap
    ) -> Trace[TimeFourthPower]: ...
    @overload
    def __truediv__(self: _TraceOperators[Length], other: Time) -> Trace[Velocity]: ...
    @overload
    def __truediv__(self: _TraceOperators[Length], other: TimeCubed) -> Trace[Jerk]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Length], other: TimeFourthPower
    ) -> Trace[Snap]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Length], other: TimeSquared
    ) -> Trace[Acceleration]: ...
    @overload
    def __truediv__(self: _TraceOperators[Length], other: Velocity) -> Trace[Time]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Length], other: Volume
    ) -> Trace[ReciprocalArea]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[LengthTemperature], other: Area
    ) -> Trace[TemperatureGradient]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[LengthTemperature], other: Length
    ) -> Trace[TemperatureDelta]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[LengthTemperature], other: LengthTemperature
    ) -> Trace[Proportion]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[LengthTemperature], other: Proportion
    ) -> Trace[LengthTemperature]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[LengthTemperature], other: TemperatureDelta
    ) -> Trace[Length]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[LengthTemperature], other: TemperatureGradient
    ) -> Trace[Area]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[LinearChargeDensity], other: Area
    ) -> Trace[VolumeChargeDensity]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[LinearChargeDensity], other: Capacitance
    ) -> Trace[ElectricFieldStrength]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[LinearChargeDensity], other: ElectricFieldStrength
    ) -> Trace[Capacitance]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[LinearChargeDensity], other: ElectricalConductivity
    ) -> Trace[MagneticFlux]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[LinearChargeDensity], other: Length
    ) -> Trace[SurfaceChargeDensity]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[LinearChargeDensity], other: LinearChargeDensity
    ) -> Trace[Proportion]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[LinearChargeDensity], other: MagneticFieldStrength
    ) -> Trace[Time]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[LinearChargeDensity], other: MagneticFlux
    ) -> Trace[ElectricalConductivity]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[LinearChargeDensity], other: Permittivity
    ) -> Trace[Voltage]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[LinearChargeDensity], other: Proportion
    ) -> Trace[LinearChargeDensity]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[LinearChargeDensity], other: SurfaceChargeDensity
    ) -> Trace[Length]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[LinearChargeDensity], other: Time
    ) -> Trace[MagneticFieldStrength]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[LinearChargeDensity], other: Voltage
    ) -> Trace[Permittivity]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[LinearChargeDensity], other: VolumeChargeDensity
    ) -> Trace[Area]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Luminance], other: Luminance
    ) -> Trace[Proportion]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Luminance], other: LuminousIntensity
    ) -> Trace[ReciprocalArea]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Luminance], other: Proportion
    ) -> Trace[Luminance]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Luminance], other: ReciprocalArea
    ) -> Trace[LuminousIntensity]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[LuminousEfficacy], other: LuminousEfficacy
    ) -> Trace[Proportion]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[LuminousEfficacy], other: Proportion
    ) -> Trace[LuminousEfficacy]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[LuminousEnergy], other: Area
    ) -> Trace[LuminousExposure]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[LuminousEnergy], other: Energy
    ) -> Trace[LuminousEfficacy]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[LuminousEnergy], other: LuminousEfficacy
    ) -> Trace[Energy]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[LuminousEnergy], other: LuminousEnergy
    ) -> Trace[Proportion]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[LuminousEnergy], other: LuminousExposure
    ) -> Trace[Area]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[LuminousEnergy], other: LuminousFlux
    ) -> Trace[Time]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[LuminousEnergy], other: Proportion
    ) -> Trace[LuminousEnergy]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[LuminousEnergy], other: Time
    ) -> Trace[LuminousFlux]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[LuminousExposure], other: Illuminance
    ) -> Trace[Time]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[LuminousExposure], other: LuminousEfficacy
    ) -> Trace[SurfaceTension]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[LuminousExposure], other: LuminousEnergy
    ) -> Trace[ReciprocalArea]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[LuminousExposure], other: LuminousExposure
    ) -> Trace[Proportion]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[LuminousExposure], other: Proportion
    ) -> Trace[LuminousExposure]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[LuminousExposure], other: ReciprocalArea
    ) -> Trace[LuminousEnergy]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[LuminousExposure], other: SurfaceTension
    ) -> Trace[LuminousEfficacy]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[LuminousExposure], other: Time
    ) -> Trace[Illuminance]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[LuminousFlux], other: Area
    ) -> Trace[Illuminance]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[LuminousFlux], other: Frequency
    ) -> Trace[LuminousEnergy]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[LuminousFlux], other: Illuminance
    ) -> Trace[Area]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[LuminousFlux], other: KinematicViscosity
    ) -> Trace[LuminousExposure]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[LuminousFlux], other: LuminousEfficacy
    ) -> Trace[Power]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[LuminousFlux], other: LuminousEnergy
    ) -> Trace[Frequency]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[LuminousFlux], other: LuminousExposure
    ) -> Trace[KinematicViscosity]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[LuminousFlux], other: LuminousFlux
    ) -> Trace[Proportion]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[LuminousFlux], other: LuminousIntensity
    ) -> Trace[SolidAngle]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[LuminousFlux], other: Power
    ) -> Trace[LuminousEfficacy]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[LuminousFlux], other: Proportion
    ) -> Trace[LuminousFlux]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[LuminousFlux], other: SolidAngle
    ) -> Trace[LuminousIntensity]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[LuminousIntensity], other: Area
    ) -> Trace[Luminance]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[LuminousIntensity], other: Luminance
    ) -> Trace[Area]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[LuminousIntensity], other: LuminousIntensity
    ) -> Trace[Proportion]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[LuminousIntensity], other: Proportion
    ) -> Trace[LuminousIntensity]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[MagneticFieldStrength], other: Conductance
    ) -> Trace[ElectricFieldStrength]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[MagneticFieldStrength], other: CurrentDensity
    ) -> Trace[Length]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[MagneticFieldStrength], other: DynamicViscosity
    ) -> Trace[SpecificCharge]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[MagneticFieldStrength], other: ElectricFieldStrength
    ) -> Trace[Conductance]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[MagneticFieldStrength], other: ElectricalConductivity
    ) -> Trace[Voltage]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[MagneticFieldStrength], other: Frequency
    ) -> Trace[LinearChargeDensity]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[MagneticFieldStrength], other: KinematicViscosity
    ) -> Trace[VolumeChargeDensity]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[MagneticFieldStrength], other: Length
    ) -> Trace[CurrentDensity]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[MagneticFieldStrength], other: LinearChargeDensity
    ) -> Trace[Frequency]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[MagneticFieldStrength], other: MagneticFieldStrength
    ) -> Trace[Proportion]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[MagneticFieldStrength], other: Proportion
    ) -> Trace[MagneticFieldStrength]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[MagneticFieldStrength], other: SpecificCharge
    ) -> Trace[DynamicViscosity]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[MagneticFieldStrength], other: SurfaceChargeDensity
    ) -> Trace[Velocity]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[MagneticFieldStrength], other: Velocity
    ) -> Trace[SurfaceChargeDensity]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[MagneticFieldStrength], other: Voltage
    ) -> Trace[ElectricalConductivity]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[MagneticFieldStrength], other: VolumeChargeDensity
    ) -> Trace[KinematicViscosity]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[MagneticFlux], other: Area
    ) -> Trace[MagneticFluxDensity]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[MagneticFlux], other: Charge
    ) -> Trace[Resistance]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[MagneticFlux], other: Current
    ) -> Trace[Inductance]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[MagneticFlux], other: ElectricalResistivity
    ) -> Trace[LinearChargeDensity]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[MagneticFlux], other: Inductance
    ) -> Trace[Current]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[MagneticFlux], other: LinearChargeDensity
    ) -> Trace[ElectricalResistivity]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[MagneticFlux], other: MagneticFlux
    ) -> Trace[Proportion]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[MagneticFlux], other: MagneticFluxDensity
    ) -> Trace[Area]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[MagneticFlux], other: Proportion
    ) -> Trace[MagneticFlux]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[MagneticFlux], other: Resistance
    ) -> Trace[Charge]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[MagneticFlux], other: Time
    ) -> Trace[Voltage]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[MagneticFlux], other: Voltage
    ) -> Trace[Time]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[MagneticFluxDensity], other: CurrentDensity
    ) -> Trace[Inductance]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[MagneticFluxDensity], other: ElectricalResistivity
    ) -> Trace[VolumeChargeDensity]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[MagneticFluxDensity], other: Inductance
    ) -> Trace[CurrentDensity]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[MagneticFluxDensity], other: LinearChargeDensity
    ) -> Trace[ResistancePerLength]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[MagneticFluxDensity], other: MagneticFieldStrength
    ) -> Trace[Permeability]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[MagneticFluxDensity], other: MagneticFlux
    ) -> Trace[ReciprocalArea]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[MagneticFluxDensity], other: MagneticFluxDensity
    ) -> Trace[Proportion]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[MagneticFluxDensity], other: Permeability
    ) -> Trace[MagneticFieldStrength]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[MagneticFluxDensity], other: Proportion
    ) -> Trace[MagneticFluxDensity]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[MagneticFluxDensity], other: ReciprocalArea
    ) -> Trace[MagneticFlux]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[MagneticFluxDensity], other: Resistance
    ) -> Trace[SurfaceChargeDensity]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[MagneticFluxDensity], other: ResistancePerLength
    ) -> Trace[LinearChargeDensity]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[MagneticFluxDensity], other: SurfaceChargeDensity
    ) -> Trace[Resistance]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[MagneticFluxDensity], other: VolumeChargeDensity
    ) -> Trace[ElectricalResistivity]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Magnetization], other: Magnetization
    ) -> Trace[Proportion]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Magnetization], other: Proportion
    ) -> Trace[Magnetization]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Mass], other: AmountOfSubstance
    ) -> Trace[MolarMass]: ...
    @overload
    def __truediv__(self: _TraceOperators[Mass], other: Density) -> Trace[Volume]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Mass], other: HeatFlux
    ) -> Trace[TimeCubed]: ...
    @overload
    def __truediv__(self: _TraceOperators[Mass], other: Mass) -> Trace[Proportion]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Mass], other: MassFlowRate
    ) -> Trace[Time]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Mass], other: MolarMass
    ) -> Trace[AmountOfSubstance]: ...
    @overload
    def __truediv__(self: _TraceOperators[Mass], other: Proportion) -> Trace[Mass]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Mass], other: SurfaceTension
    ) -> Trace[TimeSquared]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Mass], other: Time
    ) -> Trace[MassFlowRate]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Mass], other: TimeCubed
    ) -> Trace[HeatFlux]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Mass], other: TimeSquared
    ) -> Trace[SurfaceTension]: ...
    @overload
    def __truediv__(self: _TraceOperators[Mass], other: Volume) -> Trace[Density]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[MassFlowRate], other: Charge
    ) -> Trace[MagneticFluxDensity]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[MassFlowRate], other: Density
    ) -> Trace[VolumetricFlowRate]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[MassFlowRate], other: DynamicViscosity
    ) -> Trace[Length]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[MassFlowRate], other: Frequency
    ) -> Trace[Mass]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[MassFlowRate], other: HeatFlux
    ) -> Trace[TimeSquared]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[MassFlowRate], other: Length
    ) -> Trace[DynamicViscosity]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[MassFlowRate], other: MagneticFlux
    ) -> Trace[SurfaceChargeDensity]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[MassFlowRate], other: MagneticFluxDensity
    ) -> Trace[Charge]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[MassFlowRate], other: Mass
    ) -> Trace[Frequency]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[MassFlowRate], other: MassFlowRate
    ) -> Trace[Proportion]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[MassFlowRate], other: MolarFlowRate
    ) -> Trace[MolarMass]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[MassFlowRate], other: MolarMass
    ) -> Trace[MolarFlowRate]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[MassFlowRate], other: Proportion
    ) -> Trace[MassFlowRate]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[MassFlowRate], other: SurfaceChargeDensity
    ) -> Trace[MagneticFlux]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[MassFlowRate], other: SurfaceTension
    ) -> Trace[Time]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[MassFlowRate], other: Time
    ) -> Trace[SurfaceTension]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[MassFlowRate], other: TimeSquared
    ) -> Trace[HeatFlux]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[MassFlowRate], other: VolumetricFlowRate
    ) -> Trace[Density]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Molality], other: Molality
    ) -> Trace[Proportion]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Molality], other: Proportion
    ) -> Trace[Molality]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[MolarCharge], other: Charge
    ) -> Trace[EntitiesPerAmount]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[MolarCharge], other: EntitiesPerAmount
    ) -> Trace[Charge]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[MolarCharge], other: MolarCharge
    ) -> Trace[Proportion]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[MolarCharge], other: MolarMass
    ) -> Trace[SpecificCharge]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[MolarCharge], other: MolarVolume
    ) -> Trace[VolumeChargeDensity]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[MolarCharge], other: Proportion
    ) -> Trace[MolarCharge]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[MolarCharge], other: SpecificCharge
    ) -> Trace[MolarMass]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[MolarCharge], other: VolumeChargeDensity
    ) -> Trace[MolarVolume]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[MolarConcentration], other: Density
    ) -> Trace[Molality]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[MolarConcentration], other: Molality
    ) -> Trace[Density]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[MolarConcentration], other: MolarConcentration
    ) -> Trace[Proportion]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[MolarConcentration], other: Proportion
    ) -> Trace[MolarConcentration]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[MolarEnergy], other: Energy
    ) -> Trace[EntitiesPerAmount]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[MolarEnergy], other: EnergyDensity
    ) -> Trace[MolarVolume]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[MolarEnergy], other: EntitiesPerAmount
    ) -> Trace[Energy]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[MolarEnergy], other: MolarCharge
    ) -> Trace[Voltage]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[MolarEnergy], other: MolarEnergy
    ) -> Trace[Proportion]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[MolarEnergy], other: MolarHeatCapacity
    ) -> Trace[TemperatureDelta]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[MolarEnergy], other: Pressure
    ) -> Trace[MolarVolume]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[MolarEnergy], other: Proportion
    ) -> Trace[MolarEnergy]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[MolarEnergy], other: SpecificEnergy
    ) -> Trace[MolarMass]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[MolarEnergy], other: TemperatureDelta
    ) -> Trace[MolarHeatCapacity]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[MolarEnergy], other: VelocitySquared
    ) -> Trace[MolarMass]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[MolarEnergy], other: Voltage
    ) -> Trace[MolarCharge]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[MolarEntropy], other: EntitiesPerAmount
    ) -> Trace[Entropy]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[MolarEntropy], other: Entropy
    ) -> Trace[EntitiesPerAmount]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[MolarEntropy], other: MolarEntropy
    ) -> Trace[Proportion]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[MolarEntropy], other: Proportion
    ) -> Trace[MolarEntropy]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[MolarFlowRate], other: AmountOfSubstance
    ) -> Trace[Frequency]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[MolarFlowRate], other: Frequency
    ) -> Trace[AmountOfSubstance]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[MolarFlowRate], other: MassFlowRate
    ) -> Trace[Molality]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[MolarFlowRate], other: Molality
    ) -> Trace[MassFlowRate]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[MolarFlowRate], other: MolarConcentration
    ) -> Trace[VolumetricFlowRate]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[MolarFlowRate], other: MolarFlowRate
    ) -> Trace[Proportion]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[MolarFlowRate], other: Proportion
    ) -> Trace[MolarFlowRate]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[MolarFlowRate], other: VolumetricFlowRate
    ) -> Trace[MolarConcentration]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[MolarHeatCapacity], other: EntitiesPerAmount
    ) -> Trace[HeatCapacity]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[MolarHeatCapacity], other: HeatCapacity
    ) -> Trace[EntitiesPerAmount]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[MolarHeatCapacity], other: MolarEnergy
    ) -> Trace[ReciprocalTemperature]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[MolarHeatCapacity], other: MolarHeatCapacity
    ) -> Trace[Proportion]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[MolarHeatCapacity], other: MolarMass
    ) -> Trace[SpecificHeatCapacity]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[MolarHeatCapacity], other: Proportion
    ) -> Trace[MolarHeatCapacity]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[MolarHeatCapacity], other: ReciprocalTemperature
    ) -> Trace[MolarEnergy]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[MolarHeatCapacity], other: SpecificHeatCapacity
    ) -> Trace[MolarMass]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[MolarMass], other: Density
    ) -> Trace[MolarVolume]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[MolarMass], other: EntitiesPerAmount
    ) -> Trace[Mass]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[MolarMass], other: Mass
    ) -> Trace[EntitiesPerAmount]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[MolarMass], other: MolarMass
    ) -> Trace[Proportion]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[MolarMass], other: MolarVolume
    ) -> Trace[Density]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[MolarMass], other: Proportion
    ) -> Trace[MolarMass]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[MolarVolume], other: EntitiesPerAmount
    ) -> Trace[Volume]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[MolarVolume], other: MolarVolume
    ) -> Trace[Proportion]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[MolarVolume], other: Proportion
    ) -> Trace[MolarVolume]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[MolarVolume], other: Volume
    ) -> Trace[EntitiesPerAmount]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[MomentOfInertia], other: Area
    ) -> Trace[Mass]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[MomentOfInertia], other: FirstMomentOfMass
    ) -> Trace[Length]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[MomentOfInertia], other: Length
    ) -> Trace[FirstMomentOfMass]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[MomentOfInertia], other: Mass
    ) -> Trace[Area]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[MomentOfInertia], other: MomentOfInertia
    ) -> Trace[Proportion]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[MomentOfInertia], other: Proportion
    ) -> Trace[MomentOfInertia]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Momentum], other: AngularVelocity
    ) -> Trace[FirstMomentOfMass]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Momentum], other: Area
    ) -> Trace[DynamicViscosity]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Momentum], other: DynamicViscosity
    ) -> Trace[Area]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Momentum], other: FirstMomentOfMass
    ) -> Trace[Frequency]: ...
    @overload
    def __truediv__(self: _TraceOperators[Momentum], other: Force) -> Trace[Time]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Momentum], other: Frequency
    ) -> Trace[FirstMomentOfMass]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Momentum], other: Impulse
    ) -> Trace[Proportion]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Momentum], other: Length
    ) -> Trace[MassFlowRate]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Momentum], other: LinearChargeDensity
    ) -> Trace[MagneticFlux]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Momentum], other: MagneticFlux
    ) -> Trace[LinearChargeDensity]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Momentum], other: Mass
    ) -> Trace[Velocity]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Momentum], other: MassFlowRate
    ) -> Trace[Length]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Momentum], other: Momentum
    ) -> Trace[Proportion]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Momentum], other: Proportion
    ) -> Trace[Momentum]: ...
    @overload
    def __truediv__(self: _TraceOperators[Momentum], other: Time) -> Trace[Force]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Momentum], other: Velocity
    ) -> Trace[Mass]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Permeability], other: Permeability
    ) -> Trace[Proportion]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Permeability], other: Proportion
    ) -> Trace[Permeability]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Permeability], other: ResistancePerLength
    ) -> Trace[Time]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Permeability], other: Time
    ) -> Trace[ResistancePerLength]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Permittivity], other: ElectricalConductivity
    ) -> Trace[Time]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Permittivity], other: Permittivity
    ) -> Trace[Proportion]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Permittivity], other: Proportion
    ) -> Trace[Permittivity]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Permittivity], other: Time
    ) -> Trace[ElectricalConductivity]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Power], other: AngularAcceleration
    ) -> Trace[AngularMomentum]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Power], other: AngularMomentum
    ) -> Trace[AngularAcceleration]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Power], other: AngularVelocity
    ) -> Trace[Torque]: ...
    @overload
    def __truediv__(self: _TraceOperators[Power], other: Area) -> Trace[HeatFlux]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Power], other: Conductance
    ) -> Trace[VoltageSquared]: ...
    @overload
    def __truediv__(self: _TraceOperators[Power], other: Current) -> Trace[Voltage]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Power], other: CurrentSquared
    ) -> Trace[Resistance]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Power], other: Energy
    ) -> Trace[Frequency]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Power], other: EnergyDensity
    ) -> Trace[VolumetricFlowRate]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Power], other: FirstMomentOfMass
    ) -> Trace[Jerk]: ...
    @overload
    def __truediv__(self: _TraceOperators[Power], other: Force) -> Trace[Velocity]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Power], other: Frequency
    ) -> Trace[Energy]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Power], other: HeatCapacity
    ) -> Trace[HeatingRate]: ...
    @overload
    def __truediv__(self: _TraceOperators[Power], other: HeatFlux) -> Trace[Area]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Power], other: HeatingRate
    ) -> Trace[HeatCapacity]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Power], other: Impulse
    ) -> Trace[Acceleration]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Power], other: Jerk
    ) -> Trace[FirstMomentOfMass]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Power], other: KinematicViscosity
    ) -> Trace[SurfaceTension]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Power], other: LengthTemperature
    ) -> Trace[ThermalConductivity]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Power], other: Mass
    ) -> Trace[SpecificPower]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Power], other: MolarEnergy
    ) -> Trace[MolarFlowRate]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Power], other: MolarFlowRate
    ) -> Trace[MolarEnergy]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Power], other: Momentum
    ) -> Trace[Acceleration]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Power], other: Power
    ) -> Trace[Proportion]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Power], other: Pressure
    ) -> Trace[VolumetricFlowRate]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Power], other: Proportion
    ) -> Trace[Power]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Power], other: Resistance
    ) -> Trace[CurrentSquared]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Power], other: SpecificEnergy
    ) -> Trace[MassFlowRate]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Power], other: SpecificPower
    ) -> Trace[Mass]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Power], other: SurfaceTension
    ) -> Trace[KinematicViscosity]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Power], other: TemperatureDelta
    ) -> Trace[ThermalConductance]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Power], other: ThermalConductance
    ) -> Trace[TemperatureDelta]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Power], other: ThermalConductivity
    ) -> Trace[LengthTemperature]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Power], other: Torque
    ) -> Trace[AngularVelocity]: ...
    @overload
    def __truediv__(self: _TraceOperators[Power], other: Velocity) -> Trace[Force]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Power], other: VelocitySquared
    ) -> Trace[MassFlowRate]: ...
    @overload
    def __truediv__(self: _TraceOperators[Power], other: Voltage) -> Trace[Current]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Power], other: VoltageSquared
    ) -> Trace[Conductance]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Pressure], other: Density
    ) -> Trace[SpecificEnergy]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Pressure], other: DynamicViscosity
    ) -> Trace[Frequency]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Pressure], other: ElectricFieldStrength
    ) -> Trace[SurfaceChargeDensity]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Pressure], other: ElectricFieldStrengthSquared
    ) -> Trace[Permittivity]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Pressure], other: EnergyDensity
    ) -> Trace[Proportion]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Pressure], other: Force
    ) -> Trace[ReciprocalArea]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Pressure], other: Frequency
    ) -> Trace[DynamicViscosity]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Pressure], other: Impulse
    ) -> Trace[SurfaceActivity]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Pressure], other: MagneticFieldStrength
    ) -> Trace[MagneticFluxDensity]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Pressure], other: MagneticFluxDensity
    ) -> Trace[MagneticFieldStrength]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Pressure], other: MolarConcentration
    ) -> Trace[MolarEnergy]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Pressure], other: MolarEnergy
    ) -> Trace[MolarConcentration]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Pressure], other: Momentum
    ) -> Trace[SurfaceActivity]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Pressure], other: Permittivity
    ) -> Trace[ElectricFieldStrengthSquared]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Pressure], other: Pressure
    ) -> Trace[Proportion]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Pressure], other: Proportion
    ) -> Trace[Pressure]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Pressure], other: ReciprocalArea
    ) -> Trace[Force]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Pressure], other: SpecificEnergy
    ) -> Trace[Density]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Pressure], other: SurfaceChargeDensity
    ) -> Trace[ElectricFieldStrength]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Pressure], other: VelocitySquared
    ) -> Trace[Density]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Pressure], other: Voltage
    ) -> Trace[VolumeChargeDensity]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Pressure], other: VolumeChargeDensity
    ) -> Trace[Voltage]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Proportion], other: AmountOfSubstance
    ) -> Trace[EntitiesPerAmount]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Proportion], other: Area
    ) -> Trace[ReciprocalArea]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Proportion], other: Conductance
    ) -> Trace[Resistance]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Proportion], other: ElectricalConductivity
    ) -> Trace[ElectricalResistivity]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Proportion], other: ElectricalResistivity
    ) -> Trace[ElectricalConductivity]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Proportion], other: EntitiesPerAmount
    ) -> Trace[AmountOfSubstance]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Proportion], other: Frequency
    ) -> Trace[Time]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Proportion], other: FrequencySquared
    ) -> Trace[TimeSquared]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Proportion], other: FuelConsumption
    ) -> Trace[FuelEconomy]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Proportion], other: FuelEconomy
    ) -> Trace[FuelConsumption]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Proportion], other: Molality
    ) -> Trace[MolarMass]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Proportion], other: MolarConcentration
    ) -> Trace[MolarVolume]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Proportion], other: MolarMass
    ) -> Trace[Molality]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Proportion], other: MolarVolume
    ) -> Trace[MolarConcentration]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Proportion], other: Proportion
    ) -> Trace[Proportion]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Proportion], other: ReciprocalArea
    ) -> Trace[Area]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Proportion], other: ReciprocalTemperature
    ) -> Trace[TemperatureDelta]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Proportion], other: Resistance
    ) -> Trace[Conductance]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Proportion], other: SampleRate
    ) -> Trace[SamplingPeriod]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Proportion], other: SamplingPeriod
    ) -> Trace[SampleRate]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Proportion], other: TemperatureDelta
    ) -> Trace[ReciprocalTemperature]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Proportion], other: ThermalConductance
    ) -> Trace[ThermalResistance]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Proportion], other: ThermalResistance
    ) -> Trace[ThermalConductance]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Proportion], other: Time
    ) -> Trace[Frequency]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Proportion], other: TimeSquared
    ) -> Trace[FrequencySquared]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Reactance], other: Proportion
    ) -> Trace[Reactance]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Reactance], other: Reactance
    ) -> Trace[Proportion]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[ReactivePower], other: Proportion
    ) -> Trace[ReactivePower]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[ReactivePower], other: ReactivePower
    ) -> Trace[Proportion]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[ReciprocalArea], other: ElectricalConductivity
    ) -> Trace[ResistancePerLength]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[ReciprocalArea], other: Proportion
    ) -> Trace[ReciprocalArea]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[ReciprocalArea], other: ReciprocalArea
    ) -> Trace[Proportion]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[ReciprocalArea], other: ResistancePerLength
    ) -> Trace[ElectricalConductivity]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[ReciprocalArea], other: SurfaceActivity
    ) -> Trace[Time]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[ReciprocalArea], other: Time
    ) -> Trace[SurfaceActivity]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[ReciprocalTemperature], other: Proportion
    ) -> Trace[ReciprocalTemperature]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[ReciprocalTemperature], other: ReciprocalTemperature
    ) -> Trace[Proportion]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Resistance], other: Frequency
    ) -> Trace[Inductance]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Resistance], other: Inductance
    ) -> Trace[Frequency]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Resistance], other: Length
    ) -> Trace[ResistancePerLength]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Resistance], other: Permeability
    ) -> Trace[Velocity]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Resistance], other: Proportion
    ) -> Trace[Resistance]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Resistance], other: Resistance
    ) -> Trace[Proportion]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Resistance], other: ResistancePerLength
    ) -> Trace[Length]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Resistance], other: Velocity
    ) -> Trace[Permeability]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[ResistancePerLength], other: ElectricalResistivity
    ) -> Trace[ReciprocalArea]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[ResistancePerLength], other: Frequency
    ) -> Trace[Permeability]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[ResistancePerLength], other: Permeability
    ) -> Trace[Frequency]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[ResistancePerLength], other: Proportion
    ) -> Trace[ResistancePerLength]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[ResistancePerLength], other: ReciprocalArea
    ) -> Trace[ElectricalResistivity]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[ResistancePerLength], other: ResistancePerLength
    ) -> Trace[Proportion]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[SampleRate], other: Proportion
    ) -> Trace[SampleRate]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[SampleRate], other: SampleRate
    ) -> Trace[Proportion]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[SamplingPeriod], other: Proportion
    ) -> Trace[SamplingPeriod]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[SamplingPeriod], other: SamplingPeriod
    ) -> Trace[Proportion]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Snap], other: Acceleration
    ) -> Trace[FrequencySquared]: ...
    @overload
    def __truediv__(self: _TraceOperators[Snap], other: Frequency) -> Trace[Jerk]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Snap], other: FrequencySquared
    ) -> Trace[Acceleration]: ...
    @overload
    def __truediv__(self: _TraceOperators[Snap], other: Jerk) -> Trace[Frequency]: ...
    @overload
    def __truediv__(self: _TraceOperators[Snap], other: Proportion) -> Trace[Snap]: ...
    @overload
    def __truediv__(self: _TraceOperators[Snap], other: Snap) -> Trace[Proportion]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[SolidAngle], other: Proportion
    ) -> Trace[SolidAngle]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[SolidAngle], other: SolidAngle
    ) -> Trace[Proportion]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[SpecificActivity], other: Proportion
    ) -> Trace[SpecificActivity]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[SpecificActivity], other: SpecificActivity
    ) -> Trace[Proportion]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[SpecificCharge], other: Molality
    ) -> Trace[MolarCharge]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[SpecificCharge], other: MolarCharge
    ) -> Trace[Molality]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[SpecificCharge], other: Proportion
    ) -> Trace[SpecificCharge]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[SpecificCharge], other: SpecificCharge
    ) -> Trace[Proportion]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[SpecificCharge], other: SpecificCurrent
    ) -> Trace[Time]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[SpecificCharge], other: Time
    ) -> Trace[SpecificCurrent]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[SpecificCurrent], other: Charge
    ) -> Trace[SpecificActivity]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[SpecificCurrent], other: Frequency
    ) -> Trace[SpecificCharge]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[SpecificCurrent], other: Proportion
    ) -> Trace[SpecificCurrent]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[SpecificCurrent], other: SpecificActivity
    ) -> Trace[Charge]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[SpecificCurrent], other: SpecificCharge
    ) -> Trace[Frequency]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[SpecificCurrent], other: SpecificCurrent
    ) -> Trace[Proportion]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[SpecificEnergy], other: Acceleration
    ) -> Trace[Length]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[SpecificEnergy], other: Area
    ) -> Trace[FrequencySquared]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[SpecificEnergy], other: Frequency
    ) -> Trace[KinematicViscosity]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[SpecificEnergy], other: FrequencySquared
    ) -> Trace[Area]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[SpecificEnergy], other: KinematicViscosity
    ) -> Trace[Frequency]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[SpecificEnergy], other: Length
    ) -> Trace[Acceleration]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[SpecificEnergy], other: MagneticFlux
    ) -> Trace[SpecificCurrent]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[SpecificEnergy], other: Molality
    ) -> Trace[MolarEnergy]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[SpecificEnergy], other: MolarEnergy
    ) -> Trace[Molality]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[SpecificEnergy], other: Proportion
    ) -> Trace[SpecificEnergy]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[SpecificEnergy], other: SpecificCharge
    ) -> Trace[Voltage]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[SpecificEnergy], other: SpecificCurrent
    ) -> Trace[MagneticFlux]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[SpecificEnergy], other: SpecificEnergy
    ) -> Trace[Proportion]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[SpecificEnergy], other: SpecificHeatCapacity
    ) -> Trace[TemperatureDelta]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[SpecificEnergy], other: SpecificPower
    ) -> Trace[Time]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[SpecificEnergy], other: TemperatureDelta
    ) -> Trace[SpecificHeatCapacity]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[SpecificEnergy], other: Time
    ) -> Trace[SpecificPower]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[SpecificEnergy], other: Velocity
    ) -> Trace[Velocity]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[SpecificEnergy], other: VelocitySquared
    ) -> Trace[Proportion]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[SpecificEnergy], other: Voltage
    ) -> Trace[SpecificCharge]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[SpecificEntropy], other: Proportion
    ) -> Trace[SpecificEntropy]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[SpecificEntropy], other: SpecificEntropy
    ) -> Trace[Proportion]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[SpecificHeatCapacity], other: Molality
    ) -> Trace[MolarHeatCapacity]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[SpecificHeatCapacity], other: MolarHeatCapacity
    ) -> Trace[Molality]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[SpecificHeatCapacity], other: Proportion
    ) -> Trace[SpecificHeatCapacity]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[SpecificHeatCapacity], other: SpecificEnergy
    ) -> Trace[ReciprocalTemperature]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[SpecificHeatCapacity], other: SpecificHeatCapacity
    ) -> Trace[Proportion]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[SpecificHeatCapacity], other: VelocitySquared
    ) -> Trace[ReciprocalTemperature]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[SpecificPower], other: Acceleration
    ) -> Trace[Velocity]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[SpecificPower], other: Energy
    ) -> Trace[SpecificActivity]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[SpecificPower], other: FrequencySquared
    ) -> Trace[KinematicViscosity]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[SpecificPower], other: HeatingRate
    ) -> Trace[SpecificHeatCapacity]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[SpecificPower], other: Jerk
    ) -> Trace[Length]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[SpecificPower], other: KinematicViscosity
    ) -> Trace[FrequencySquared]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[SpecificPower], other: Length
    ) -> Trace[Jerk]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[SpecificPower], other: Proportion
    ) -> Trace[SpecificPower]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[SpecificPower], other: SpecificActivity
    ) -> Trace[Energy]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[SpecificPower], other: SpecificCurrent
    ) -> Trace[Voltage]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[SpecificPower], other: SpecificEnergy
    ) -> Trace[Frequency]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[SpecificPower], other: SpecificHeatCapacity
    ) -> Trace[HeatingRate]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[SpecificPower], other: SpecificPower
    ) -> Trace[Proportion]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[SpecificPower], other: Velocity
    ) -> Trace[Acceleration]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[SpecificPower], other: VelocitySquared
    ) -> Trace[Frequency]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[SpecificPower], other: Voltage
    ) -> Trace[SpecificCurrent]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Stress], other: DynamicViscosity
    ) -> Trace[Frequency]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Stress], other: Frequency
    ) -> Trace[DynamicViscosity]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Stress], other: Proportion
    ) -> Trace[Stress]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Stress], other: Stress
    ) -> Trace[Proportion]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[SurfaceActivity], other: ActivityConcentration
    ) -> Trace[Length]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[SurfaceActivity], other: Frequency
    ) -> Trace[ReciprocalArea]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[SurfaceActivity], other: Length
    ) -> Trace[ActivityConcentration]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[SurfaceActivity], other: Proportion
    ) -> Trace[SurfaceActivity]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[SurfaceActivity], other: ReciprocalArea
    ) -> Trace[Frequency]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[SurfaceActivity], other: SurfaceActivity
    ) -> Trace[Proportion]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[SurfaceChargeDensity], other: Charge
    ) -> Trace[ReciprocalArea]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[SurfaceChargeDensity], other: Conductance
    ) -> Trace[MagneticFluxDensity]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[SurfaceChargeDensity], other: CurrentDensity
    ) -> Trace[Time]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[SurfaceChargeDensity], other: ElectricFieldStrength
    ) -> Trace[Permittivity]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[SurfaceChargeDensity], other: Length
    ) -> Trace[VolumeChargeDensity]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[SurfaceChargeDensity], other: MagneticFluxDensity
    ) -> Trace[Conductance]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[SurfaceChargeDensity], other: Permittivity
    ) -> Trace[ElectricFieldStrength]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[SurfaceChargeDensity], other: Proportion
    ) -> Trace[SurfaceChargeDensity]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[SurfaceChargeDensity], other: ReciprocalArea
    ) -> Trace[Charge]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[SurfaceChargeDensity], other: SurfaceChargeDensity
    ) -> Trace[Proportion]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[SurfaceChargeDensity], other: Time
    ) -> Trace[CurrentDensity]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[SurfaceChargeDensity], other: VolumeChargeDensity
    ) -> Trace[Length]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[SurfaceTension], other: Capacitance
    ) -> Trace[ElectricFieldStrengthSquared]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[SurfaceTension], other: Current
    ) -> Trace[MagneticFluxDensity]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[SurfaceTension], other: CurrentDensity
    ) -> Trace[MagneticFlux]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[SurfaceTension], other: DynamicViscosity
    ) -> Trace[Velocity]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[SurfaceTension], other: ElectricFieldStrength
    ) -> Trace[LinearChargeDensity]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[SurfaceTension], other: ElectricFieldStrengthSquared
    ) -> Trace[Capacitance]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[SurfaceTension], other: Energy
    ) -> Trace[ReciprocalArea]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[SurfaceTension], other: EnergyDensity
    ) -> Trace[Length]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[SurfaceTension], other: Frequency
    ) -> Trace[MassFlowRate]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[SurfaceTension], other: FrequencySquared
    ) -> Trace[Mass]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[SurfaceTension], other: HeatFlux
    ) -> Trace[Time]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[SurfaceTension], other: Length
    ) -> Trace[Pressure]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[SurfaceTension], other: LinearChargeDensity
    ) -> Trace[ElectricFieldStrength]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[SurfaceTension], other: MagneticFlux
    ) -> Trace[CurrentDensity]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[SurfaceTension], other: MagneticFluxDensity
    ) -> Trace[Current]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[SurfaceTension], other: Mass
    ) -> Trace[FrequencySquared]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[SurfaceTension], other: MassFlowRate
    ) -> Trace[Frequency]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[SurfaceTension], other: Pressure
    ) -> Trace[Length]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[SurfaceTension], other: Proportion
    ) -> Trace[SurfaceTension]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[SurfaceTension], other: ReciprocalArea
    ) -> Trace[Energy]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[SurfaceTension], other: SurfaceChargeDensity
    ) -> Trace[Voltage]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[SurfaceTension], other: SurfaceTension
    ) -> Trace[Proportion]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[SurfaceTension], other: Time
    ) -> Trace[HeatFlux]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[SurfaceTension], other: Velocity
    ) -> Trace[DynamicViscosity]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[SurfaceTension], other: Voltage
    ) -> Trace[SurfaceChargeDensity]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[TemperatureDelta], other: HeatingRate
    ) -> Trace[Time]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[TemperatureDelta], other: Length
    ) -> Trace[TemperatureGradient]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[TemperatureDelta], other: Power
    ) -> Trace[ThermalResistance]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[TemperatureDelta], other: Proportion
    ) -> Trace[TemperatureDelta]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[TemperatureDelta], other: TemperatureDelta
    ) -> Trace[Proportion]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[TemperatureDelta], other: TemperatureGradient
    ) -> Trace[Length]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[TemperatureDelta], other: ThermalResistance
    ) -> Trace[Power]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[TemperatureDelta], other: Time
    ) -> Trace[HeatingRate]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[TemperatureGradient], other: LengthTemperature
    ) -> Trace[ReciprocalArea]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[TemperatureGradient], other: Proportion
    ) -> Trace[TemperatureGradient]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[TemperatureGradient], other: ReciprocalArea
    ) -> Trace[LengthTemperature]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[TemperatureGradient], other: TemperatureGradient
    ) -> Trace[Proportion]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[ThermalConductance], other: Frequency
    ) -> Trace[HeatCapacity]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[ThermalConductance], other: HeatCapacity
    ) -> Trace[Frequency]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[ThermalConductance], other: Length
    ) -> Trace[ThermalConductivity]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[ThermalConductance], other: MassFlowRate
    ) -> Trace[SpecificHeatCapacity]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[ThermalConductance], other: MolarFlowRate
    ) -> Trace[MolarHeatCapacity]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[ThermalConductance], other: MolarHeatCapacity
    ) -> Trace[MolarFlowRate]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[ThermalConductance], other: Power
    ) -> Trace[ReciprocalTemperature]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[ThermalConductance], other: Proportion
    ) -> Trace[ThermalConductance]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[ThermalConductance], other: ReciprocalTemperature
    ) -> Trace[Power]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[ThermalConductance], other: SpecificHeatCapacity
    ) -> Trace[MassFlowRate]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[ThermalConductance], other: ThermalConductance
    ) -> Trace[Proportion]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[ThermalConductance], other: ThermalConductivity
    ) -> Trace[Length]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[ThermalConductivity], other: DynamicViscosity
    ) -> Trace[SpecificHeatCapacity]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[ThermalConductivity], other: Proportion
    ) -> Trace[ThermalConductivity]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[ThermalConductivity], other: SpecificHeatCapacity
    ) -> Trace[DynamicViscosity]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[ThermalConductivity], other: ThermalConductivity
    ) -> Trace[Proportion]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[ThermalResistance], other: Proportion
    ) -> Trace[ThermalResistance]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[ThermalResistance], other: ThermalResistance
    ) -> Trace[Proportion]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Time], other: Capacitance
    ) -> Trace[Resistance]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Time], other: Conductance
    ) -> Trace[Inductance]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Time], other: ElectricalResistivity
    ) -> Trace[Permittivity]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Time], other: Frequency
    ) -> Trace[TimeSquared]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Time], other: FrequencySquared
    ) -> Trace[TimeCubed]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Time], other: HeatCapacity
    ) -> Trace[ThermalResistance]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Time], other: Inductance
    ) -> Trace[Conductance]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Time], other: Permittivity
    ) -> Trace[ElectricalResistivity]: ...
    @overload
    def __truediv__(self: _TraceOperators[Time], other: Proportion) -> Trace[Time]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Time], other: Resistance
    ) -> Trace[Capacitance]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Time], other: ThermalResistance
    ) -> Trace[HeatCapacity]: ...
    @overload
    def __truediv__(self: _TraceOperators[Time], other: Time) -> Trace[Proportion]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Time], other: TimeCubed
    ) -> Trace[FrequencySquared]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Time], other: TimeSquared
    ) -> Trace[Frequency]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[TimeCubed], other: Frequency
    ) -> Trace[TimeFourthPower]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[TimeCubed], other: Proportion
    ) -> Trace[TimeCubed]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[TimeCubed], other: Time
    ) -> Trace[TimeSquared]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[TimeCubed], other: TimeCubed
    ) -> Trace[Proportion]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[TimeCubed], other: TimeFourthPower
    ) -> Trace[Frequency]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[TimeCubed], other: TimeSquared
    ) -> Trace[Time]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[TimeFourthPower], other: Proportion
    ) -> Trace[TimeFourthPower]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[TimeFourthPower], other: Time
    ) -> Trace[TimeCubed]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[TimeFourthPower], other: TimeCubed
    ) -> Trace[Time]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[TimeFourthPower], other: TimeFourthPower
    ) -> Trace[Proportion]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[TimeFourthPower], other: TimeSquared
    ) -> Trace[TimeSquared]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[TimeSquared], other: Capacitance
    ) -> Trace[Inductance]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[TimeSquared], other: Frequency
    ) -> Trace[TimeCubed]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[TimeSquared], other: FrequencySquared
    ) -> Trace[TimeFourthPower]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[TimeSquared], other: Inductance
    ) -> Trace[Capacitance]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[TimeSquared], other: Proportion
    ) -> Trace[TimeSquared]: ...
    @overload
    def __truediv__(self: _TraceOperators[TimeSquared], other: Time) -> Trace[Time]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[TimeSquared], other: TimeCubed
    ) -> Trace[Frequency]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[TimeSquared], other: TimeFourthPower
    ) -> Trace[FrequencySquared]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[TimeSquared], other: TimeSquared
    ) -> Trace[Proportion]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Torque], other: AngularAcceleration
    ) -> Trace[MomentOfInertia]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Torque], other: AngularMomentum
    ) -> Trace[Frequency]: ...
    @overload
    def __truediv__(self: _TraceOperators[Torque], other: Force) -> Trace[Length]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Torque], other: Frequency
    ) -> Trace[AngularMomentum]: ...
    @overload
    def __truediv__(self: _TraceOperators[Torque], other: Length) -> Trace[Force]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Torque], other: MomentOfInertia
    ) -> Trace[AngularAcceleration]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Torque], other: Proportion
    ) -> Trace[Torque]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Torque], other: Torque
    ) -> Trace[Proportion]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Velocity], other: Acceleration
    ) -> Trace[Time]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Velocity], other: AngularVelocity
    ) -> Trace[Length]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Velocity], other: FirstMomentOfMass
    ) -> Trace[SpecificActivity]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Velocity], other: Frequency
    ) -> Trace[Length]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Velocity], other: Jerk
    ) -> Trace[TimeSquared]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Velocity], other: Length
    ) -> Trace[Frequency]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Velocity], other: Proportion
    ) -> Trace[Velocity]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Velocity], other: ReciprocalArea
    ) -> Trace[VolumetricFlowRate]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Velocity], other: Snap
    ) -> Trace[TimeCubed]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Velocity], other: SpecificActivity
    ) -> Trace[FirstMomentOfMass]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Velocity], other: SurfaceActivity
    ) -> Trace[Volume]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Velocity], other: Time
    ) -> Trace[Acceleration]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Velocity], other: TimeCubed
    ) -> Trace[Snap]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Velocity], other: TimeSquared
    ) -> Trace[Jerk]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Velocity], other: Velocity
    ) -> Trace[Proportion]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Velocity], other: Volume
    ) -> Trace[SurfaceActivity]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Velocity], other: VolumetricFlowRate
    ) -> Trace[ReciprocalArea]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[VelocitySquared], other: Acceleration
    ) -> Trace[Length]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[VelocitySquared], other: Area
    ) -> Trace[FrequencySquared]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[VelocitySquared], other: Frequency
    ) -> Trace[KinematicViscosity]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[VelocitySquared], other: FrequencySquared
    ) -> Trace[Area]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[VelocitySquared], other: KinematicViscosity
    ) -> Trace[Frequency]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[VelocitySquared], other: Length
    ) -> Trace[Acceleration]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[VelocitySquared], other: MagneticFlux
    ) -> Trace[SpecificCurrent]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[VelocitySquared], other: Molality
    ) -> Trace[MolarEnergy]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[VelocitySquared], other: MolarEnergy
    ) -> Trace[Molality]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[VelocitySquared], other: Proportion
    ) -> Trace[VelocitySquared]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[VelocitySquared], other: SpecificCharge
    ) -> Trace[Voltage]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[VelocitySquared], other: SpecificCurrent
    ) -> Trace[MagneticFlux]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[VelocitySquared], other: SpecificEnergy
    ) -> Trace[Proportion]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[VelocitySquared], other: SpecificHeatCapacity
    ) -> Trace[TemperatureDelta]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[VelocitySquared], other: SpecificPower
    ) -> Trace[Time]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[VelocitySquared], other: TemperatureDelta
    ) -> Trace[SpecificHeatCapacity]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[VelocitySquared], other: Time
    ) -> Trace[SpecificPower]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[VelocitySquared], other: Velocity
    ) -> Trace[Velocity]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[VelocitySquared], other: VelocitySquared
    ) -> Trace[Proportion]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[VelocitySquared], other: Voltage
    ) -> Trace[SpecificCharge]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Voltage], other: Current
    ) -> Trace[Resistance]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Voltage], other: ElectricFieldStrength
    ) -> Trace[Length]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Voltage], other: ElectricalResistivity
    ) -> Trace[MagneticFieldStrength]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Voltage], other: Frequency
    ) -> Trace[MagneticFlux]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Voltage], other: KinematicViscosity
    ) -> Trace[MagneticFluxDensity]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Voltage], other: Length
    ) -> Trace[ElectricFieldStrength]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Voltage], other: MagneticFieldStrength
    ) -> Trace[ElectricalResistivity]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Voltage], other: MagneticFlux
    ) -> Trace[Frequency]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Voltage], other: MagneticFluxDensity
    ) -> Trace[KinematicViscosity]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Voltage], other: Proportion
    ) -> Trace[Voltage]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Voltage], other: Resistance
    ) -> Trace[Current]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Voltage], other: Voltage
    ) -> Trace[Proportion]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[VoltageSquared], other: Area
    ) -> Trace[ElectricFieldStrengthSquared]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[VoltageSquared], other: ElectricFieldStrengthSquared
    ) -> Trace[Area]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[VoltageSquared], other: Power
    ) -> Trace[Resistance]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[VoltageSquared], other: Proportion
    ) -> Trace[VoltageSquared]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[VoltageSquared], other: Resistance
    ) -> Trace[Power]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[VoltageSquared], other: Voltage
    ) -> Trace[Voltage]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[VoltageSquared], other: VoltageSquared
    ) -> Trace[Proportion]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Volume], other: AmountOfSubstance
    ) -> Trace[MolarVolume]: ...
    @overload
    def __truediv__(self: _TraceOperators[Volume], other: Area) -> Trace[Length]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Volume], other: FuelConsumption
    ) -> Trace[Length]: ...
    @overload
    def __truediv__(self: _TraceOperators[Volume], other: Length) -> Trace[Area]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Volume], other: MolarVolume
    ) -> Trace[AmountOfSubstance]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Volume], other: Proportion
    ) -> Trace[Volume]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Volume], other: Time
    ) -> Trace[VolumetricFlowRate]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Volume], other: Volume
    ) -> Trace[Proportion]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[Volume], other: VolumetricFlowRate
    ) -> Trace[Time]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[VolumeChargeDensity], other: Density
    ) -> Trace[SpecificCharge]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[VolumeChargeDensity], other: ElectricalConductivity
    ) -> Trace[MagneticFluxDensity]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[VolumeChargeDensity], other: LinearChargeDensity
    ) -> Trace[ReciprocalArea]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[VolumeChargeDensity], other: MagneticFluxDensity
    ) -> Trace[ElectricalConductivity]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[VolumeChargeDensity], other: MolarCharge
    ) -> Trace[MolarConcentration]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[VolumeChargeDensity], other: MolarConcentration
    ) -> Trace[MolarCharge]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[VolumeChargeDensity], other: Proportion
    ) -> Trace[VolumeChargeDensity]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[VolumeChargeDensity], other: ReciprocalArea
    ) -> Trace[LinearChargeDensity]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[VolumeChargeDensity], other: SpecificCharge
    ) -> Trace[Density]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[VolumeChargeDensity], other: VolumeChargeDensity
    ) -> Trace[Proportion]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[VolumetricFlowRate], other: Area
    ) -> Trace[Velocity]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[VolumetricFlowRate], other: Frequency
    ) -> Trace[Volume]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[VolumetricFlowRate], other: KinematicViscosity
    ) -> Trace[Length]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[VolumetricFlowRate], other: Length
    ) -> Trace[KinematicViscosity]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[VolumetricFlowRate], other: MolarFlowRate
    ) -> Trace[MolarVolume]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[VolumetricFlowRate], other: MolarVolume
    ) -> Trace[MolarFlowRate]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[VolumetricFlowRate], other: Proportion
    ) -> Trace[VolumetricFlowRate]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[VolumetricFlowRate], other: Velocity
    ) -> Trace[Area]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[VolumetricFlowRate], other: Volume
    ) -> Trace[Frequency]: ...
    @overload
    def __truediv__(
        self: _TraceOperators[VolumetricFlowRate], other: VolumetricFlowRate
    ) -> Trace[Proportion]: ...
    @overload
    def __truediv__(self, other: Numeric | Proportion) -> Self: ...
    def __truediv__(self, other: Any) -> Any:
        return self._operate("__truediv__", other)
