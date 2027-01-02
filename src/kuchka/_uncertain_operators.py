"""The operators of `Uncertain`, with the type of what each returns.

Written by `tools/generate_overloads.py` from the registry: edit the generator, not
this module.
`Uncertain` derives from `_UncertainOperators` and implements `_operate`, which each
operator calls.
"""
# ruff: noqa: ANN401
# A literal exponent has its own result beside the fallback for any `int`.
# pyright: reportOverlappingOverload=false

from __future__ import annotations

from typing import TYPE_CHECKING
from typing import Any
from typing import Generic
from typing import Literal
from typing import TypeVar
from typing import overload

if TYPE_CHECKING:
    from kuchka.numeric import Numeric
    from kuchka.quantities.amount import AmountOfSubstance
    from kuchka.quantities.angular import Angle
    from kuchka.quantities.angular import AngularDisplacement
    from kuchka.quantities.base import LinearQuantity
    from kuchka.quantities.base import ScalarQuantity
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
    from kuchka.quantities.electromagnetics.voltage_level import VoltageLevel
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
    from kuchka.quantities.logarithmic import LogarithmicRatio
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
    from kuchka.quantities.mechanics.power_level import PowerLevel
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
    from kuchka.quantities.temporal import Instant
    from kuchka.quantities.temporal import SampleRate
    from kuchka.quantities.temporal import SamplingPeriod
    from kuchka.quantities.temporal import Time
    from kuchka.quantities.thermal import Temperature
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
    from kuchka.uncertainty import Uncertain

_Q = TypeVar("_Q", bound="ScalarQuantity[Any]")


class _UncertainOperators(Generic[_Q]):
    """The operators of `Uncertain`, implemented by its `_operate`."""

    __slots__ = ()

    def _operate(self, method: str, other: object) -> Any:
        """Return what the operator `method` gives with `other`."""
        raise NotImplementedError

    @overload
    def __add__(
        self: _UncertainOperators[AbsorbedDose],
        other: Uncertain[AbsorbedDose] | AbsorbedDose,
    ) -> Uncertain[AbsorbedDose]: ...
    @overload
    def __add__(
        self: _UncertainOperators[AbsorbedDoseRate],
        other: Uncertain[AbsorbedDoseRate] | AbsorbedDoseRate,
    ) -> Uncertain[AbsorbedDoseRate]: ...
    @overload
    def __add__(
        self: _UncertainOperators[Acceleration],
        other: Uncertain[Acceleration] | Acceleration,
    ) -> Uncertain[Acceleration]: ...
    @overload
    def __add__(
        self: _UncertainOperators[Activity], other: Uncertain[Activity] | Activity
    ) -> Uncertain[Activity]: ...
    @overload
    def __add__(
        self: _UncertainOperators[ActivityConcentration],
        other: Uncertain[ActivityConcentration] | ActivityConcentration,
    ) -> Uncertain[ActivityConcentration]: ...
    @overload
    def __add__(
        self: _UncertainOperators[AmountOfSubstance],
        other: Uncertain[AmountOfSubstance] | AmountOfSubstance,
    ) -> Uncertain[AmountOfSubstance]: ...
    @overload
    def __add__(
        self: _UncertainOperators[Angle], other: Uncertain[Angle] | Angle
    ) -> Uncertain[Angle]: ...
    @overload
    def __add__(
        self: _UncertainOperators[AngularAcceleration],
        other: Uncertain[AngularAcceleration] | AngularAcceleration,
    ) -> Uncertain[AngularAcceleration]: ...
    @overload
    def __add__(
        self: _UncertainOperators[AngularDisplacement],
        other: Uncertain[AngularDisplacement] | AngularDisplacement,
    ) -> Uncertain[AngularDisplacement]: ...
    @overload
    def __add__(
        self: _UncertainOperators[AngularJerk],
        other: Uncertain[AngularJerk] | AngularJerk,
    ) -> Uncertain[AngularJerk]: ...
    @overload
    def __add__(
        self: _UncertainOperators[AngularMomentum],
        other: Uncertain[AngularMomentum] | AngularMomentum,
    ) -> Uncertain[AngularMomentum]: ...
    @overload
    def __add__(
        self: _UncertainOperators[AngularVelocity],
        other: Uncertain[AngularVelocity] | AngularVelocity,
    ) -> Uncertain[AngularVelocity]: ...
    @overload
    def __add__(
        self: _UncertainOperators[AngularVelocitySquared],
        other: Uncertain[AngularVelocitySquared] | AngularVelocitySquared,
    ) -> Uncertain[AngularVelocitySquared]: ...
    @overload
    def __add__(
        self: _UncertainOperators[ApparentPower],
        other: Uncertain[ApparentPower] | ApparentPower,
    ) -> Uncertain[ApparentPower]: ...
    @overload
    def __add__(
        self: _UncertainOperators[Area], other: Uncertain[Area] | Area
    ) -> Uncertain[Area]: ...
    @overload
    def __add__(
        self: _UncertainOperators[BaudRate], other: Uncertain[BaudRate] | BaudRate
    ) -> Uncertain[BaudRate]: ...
    @overload
    def __add__(
        self: _UncertainOperators[Capacitance],
        other: Uncertain[Capacitance] | Capacitance,
    ) -> Uncertain[Capacitance]: ...
    @overload
    def __add__(
        self: _UncertainOperators[CatalyticActivity],
        other: Uncertain[CatalyticActivity] | CatalyticActivity,
    ) -> Uncertain[CatalyticActivity]: ...
    @overload
    def __add__(
        self: _UncertainOperators[Charge], other: Uncertain[Charge] | Charge
    ) -> Uncertain[Charge]: ...
    @overload
    def __add__(
        self: _UncertainOperators[Conductance],
        other: Uncertain[Conductance] | Conductance,
    ) -> Uncertain[Conductance]: ...
    @overload
    def __add__(
        self: _UncertainOperators[Current], other: Uncertain[Current] | Current
    ) -> Uncertain[Current]: ...
    @overload
    def __add__(
        self: _UncertainOperators[CurrentDensity],
        other: Uncertain[CurrentDensity] | CurrentDensity,
    ) -> Uncertain[CurrentDensity]: ...
    @overload
    def __add__(
        self: _UncertainOperators[CurrentSquared],
        other: Uncertain[CurrentSquared] | CurrentSquared,
    ) -> Uncertain[CurrentSquared]: ...
    @overload
    def __add__(
        self: _UncertainOperators[Data], other: Uncertain[Data] | Data
    ) -> Uncertain[Data]: ...
    @overload
    def __add__(
        self: _UncertainOperators[DataRate], other: Uncertain[DataRate] | DataRate
    ) -> Uncertain[DataRate]: ...
    @overload
    def __add__(
        self: _UncertainOperators[Density], other: Uncertain[Density] | Density
    ) -> Uncertain[Density]: ...
    @overload
    def __add__(
        self: _UncertainOperators[DynamicViscosity],
        other: Uncertain[DynamicViscosity] | DynamicViscosity,
    ) -> Uncertain[DynamicViscosity]: ...
    @overload
    def __add__(
        self: _UncertainOperators[ElectricFieldStrength],
        other: Uncertain[ElectricFieldStrength] | ElectricFieldStrength,
    ) -> Uncertain[ElectricFieldStrength]: ...
    @overload
    def __add__(
        self: _UncertainOperators[ElectricFieldStrengthSquared],
        other: Uncertain[ElectricFieldStrengthSquared] | ElectricFieldStrengthSquared,
    ) -> Uncertain[ElectricFieldStrengthSquared]: ...
    @overload
    def __add__(
        self: _UncertainOperators[ElectricFluxDensity],
        other: Uncertain[ElectricFluxDensity] | ElectricFluxDensity,
    ) -> Uncertain[ElectricFluxDensity]: ...
    @overload
    def __add__(
        self: _UncertainOperators[ElectricalConductivity],
        other: Uncertain[ElectricalConductivity] | ElectricalConductivity,
    ) -> Uncertain[ElectricalConductivity]: ...
    @overload
    def __add__(
        self: _UncertainOperators[ElectricalResistivity],
        other: Uncertain[ElectricalResistivity] | ElectricalResistivity,
    ) -> Uncertain[ElectricalResistivity]: ...
    @overload
    def __add__(
        self: _UncertainOperators[Energy], other: Uncertain[Energy] | Energy
    ) -> Uncertain[Energy]: ...
    @overload
    def __add__(
        self: _UncertainOperators[EnergyDensity],
        other: Uncertain[EnergyDensity] | EnergyDensity,
    ) -> Uncertain[EnergyDensity]: ...
    @overload
    def __add__(
        self: _UncertainOperators[EntitiesPerAmount],
        other: Uncertain[EntitiesPerAmount] | EntitiesPerAmount,
    ) -> Uncertain[EntitiesPerAmount]: ...
    @overload
    def __add__(
        self: _UncertainOperators[Entropy], other: Uncertain[Entropy] | Entropy
    ) -> Uncertain[Entropy]: ...
    @overload
    def __add__(
        self: _UncertainOperators[EquivalentDose],
        other: Uncertain[EquivalentDose] | EquivalentDose,
    ) -> Uncertain[EquivalentDose]: ...
    @overload
    def __add__(
        self: _UncertainOperators[EquivalentDoseRate],
        other: Uncertain[EquivalentDoseRate] | EquivalentDoseRate,
    ) -> Uncertain[EquivalentDoseRate]: ...
    @overload
    def __add__(
        self: _UncertainOperators[Exposure], other: Uncertain[Exposure] | Exposure
    ) -> Uncertain[Exposure]: ...
    @overload
    def __add__(
        self: _UncertainOperators[ExposureRate],
        other: Uncertain[ExposureRate] | ExposureRate,
    ) -> Uncertain[ExposureRate]: ...
    @overload
    def __add__(
        self: _UncertainOperators[FirstMomentOfMass],
        other: Uncertain[FirstMomentOfMass] | FirstMomentOfMass,
    ) -> Uncertain[FirstMomentOfMass]: ...
    @overload
    def __add__(
        self: _UncertainOperators[Fluence], other: Uncertain[Fluence] | Fluence
    ) -> Uncertain[Fluence]: ...
    @overload
    def __add__(
        self: _UncertainOperators[Force], other: Uncertain[Force] | Force
    ) -> Uncertain[Force]: ...
    @overload
    def __add__(
        self: _UncertainOperators[Frequency], other: Uncertain[Frequency] | Frequency
    ) -> Uncertain[Frequency]: ...
    @overload
    def __add__(
        self: _UncertainOperators[FrequencyDrift],
        other: Uncertain[FrequencyDrift] | FrequencyDrift,
    ) -> Uncertain[FrequencyDrift]: ...
    @overload
    def __add__(
        self: _UncertainOperators[FrequencySquared],
        other: Uncertain[FrequencySquared] | FrequencySquared,
    ) -> Uncertain[FrequencySquared]: ...
    @overload
    def __add__(
        self: _UncertainOperators[FuelConsumption],
        other: Uncertain[FuelConsumption] | FuelConsumption,
    ) -> Uncertain[FuelConsumption]: ...
    @overload
    def __add__(
        self: _UncertainOperators[FuelEconomy],
        other: Uncertain[FuelEconomy] | FuelEconomy,
    ) -> Uncertain[FuelEconomy]: ...
    @overload
    def __add__(
        self: _UncertainOperators[HeatCapacity],
        other: Uncertain[HeatCapacity] | HeatCapacity,
    ) -> Uncertain[HeatCapacity]: ...
    @overload
    def __add__(
        self: _UncertainOperators[HeatFlux], other: Uncertain[HeatFlux] | HeatFlux
    ) -> Uncertain[HeatFlux]: ...
    @overload
    def __add__(
        self: _UncertainOperators[HeatingRate],
        other: Uncertain[HeatingRate] | HeatingRate,
    ) -> Uncertain[HeatingRate]: ...
    @overload
    def __add__(
        self: _UncertainOperators[Illuminance],
        other: Uncertain[Illuminance] | Illuminance,
    ) -> Uncertain[Illuminance]: ...
    @overload
    def __add__(
        self: _UncertainOperators[Impedance], other: Uncertain[Impedance] | Impedance
    ) -> Uncertain[Impedance]: ...
    @overload
    def __add__(
        self: _UncertainOperators[Impulse], other: Uncertain[Impulse] | Impulse
    ) -> Uncertain[Impulse]: ...
    @overload
    def __add__(
        self: _UncertainOperators[Inductance], other: Uncertain[Inductance] | Inductance
    ) -> Uncertain[Inductance]: ...
    @overload
    def __add__(
        self: _UncertainOperators[Jerk], other: Uncertain[Jerk] | Jerk
    ) -> Uncertain[Jerk]: ...
    @overload
    def __add__(
        self: _UncertainOperators[KinematicViscosity],
        other: Uncertain[KinematicViscosity] | KinematicViscosity,
    ) -> Uncertain[KinematicViscosity]: ...
    @overload
    def __add__(
        self: _UncertainOperators[Length], other: Uncertain[Length] | Length
    ) -> Uncertain[Length]: ...
    @overload
    def __add__(
        self: _UncertainOperators[LengthTemperature],
        other: Uncertain[LengthTemperature] | LengthTemperature,
    ) -> Uncertain[LengthTemperature]: ...
    @overload
    def __add__(
        self: _UncertainOperators[LinearChargeDensity],
        other: Uncertain[LinearChargeDensity] | LinearChargeDensity,
    ) -> Uncertain[LinearChargeDensity]: ...
    @overload
    def __add__(
        self: _UncertainOperators[LogarithmicRatio],
        other: Uncertain[LogarithmicRatio] | LogarithmicRatio,
    ) -> Uncertain[LogarithmicRatio]: ...
    @overload
    def __add__(
        self: _UncertainOperators[Luminance], other: Uncertain[Luminance] | Luminance
    ) -> Uncertain[Luminance]: ...
    @overload
    def __add__(
        self: _UncertainOperators[LuminousEfficacy],
        other: Uncertain[LuminousEfficacy] | LuminousEfficacy,
    ) -> Uncertain[LuminousEfficacy]: ...
    @overload
    def __add__(
        self: _UncertainOperators[LuminousEnergy],
        other: Uncertain[LuminousEnergy] | LuminousEnergy,
    ) -> Uncertain[LuminousEnergy]: ...
    @overload
    def __add__(
        self: _UncertainOperators[LuminousExposure],
        other: Uncertain[LuminousExposure] | LuminousExposure,
    ) -> Uncertain[LuminousExposure]: ...
    @overload
    def __add__(
        self: _UncertainOperators[LuminousFlux],
        other: Uncertain[LuminousFlux] | LuminousFlux,
    ) -> Uncertain[LuminousFlux]: ...
    @overload
    def __add__(
        self: _UncertainOperators[LuminousIntensity],
        other: Uncertain[LuminousIntensity] | LuminousIntensity,
    ) -> Uncertain[LuminousIntensity]: ...
    @overload
    def __add__(
        self: _UncertainOperators[MagneticFieldStrength],
        other: Uncertain[MagneticFieldStrength] | MagneticFieldStrength,
    ) -> Uncertain[MagneticFieldStrength]: ...
    @overload
    def __add__(
        self: _UncertainOperators[MagneticFlux],
        other: Uncertain[MagneticFlux] | MagneticFlux,
    ) -> Uncertain[MagneticFlux]: ...
    @overload
    def __add__(
        self: _UncertainOperators[MagneticFluxDensity],
        other: Uncertain[MagneticFluxDensity] | MagneticFluxDensity,
    ) -> Uncertain[MagneticFluxDensity]: ...
    @overload
    def __add__(
        self: _UncertainOperators[Magnetization],
        other: Uncertain[Magnetization] | Magnetization,
    ) -> Uncertain[Magnetization]: ...
    @overload
    def __add__(
        self: _UncertainOperators[Mass], other: Uncertain[Mass] | Mass
    ) -> Uncertain[Mass]: ...
    @overload
    def __add__(
        self: _UncertainOperators[MassFlowRate],
        other: Uncertain[MassFlowRate] | MassFlowRate,
    ) -> Uncertain[MassFlowRate]: ...
    @overload
    def __add__(
        self: _UncertainOperators[Molality], other: Uncertain[Molality] | Molality
    ) -> Uncertain[Molality]: ...
    @overload
    def __add__(
        self: _UncertainOperators[MolarCharge],
        other: Uncertain[MolarCharge] | MolarCharge,
    ) -> Uncertain[MolarCharge]: ...
    @overload
    def __add__(
        self: _UncertainOperators[MolarConcentration],
        other: Uncertain[MolarConcentration] | MolarConcentration,
    ) -> Uncertain[MolarConcentration]: ...
    @overload
    def __add__(
        self: _UncertainOperators[MolarEnergy],
        other: Uncertain[MolarEnergy] | MolarEnergy,
    ) -> Uncertain[MolarEnergy]: ...
    @overload
    def __add__(
        self: _UncertainOperators[MolarEntropy],
        other: Uncertain[MolarEntropy] | MolarEntropy,
    ) -> Uncertain[MolarEntropy]: ...
    @overload
    def __add__(
        self: _UncertainOperators[MolarFlowRate],
        other: Uncertain[MolarFlowRate] | MolarFlowRate,
    ) -> Uncertain[MolarFlowRate]: ...
    @overload
    def __add__(
        self: _UncertainOperators[MolarHeatCapacity],
        other: Uncertain[MolarHeatCapacity] | MolarHeatCapacity,
    ) -> Uncertain[MolarHeatCapacity]: ...
    @overload
    def __add__(
        self: _UncertainOperators[MolarMass], other: Uncertain[MolarMass] | MolarMass
    ) -> Uncertain[MolarMass]: ...
    @overload
    def __add__(
        self: _UncertainOperators[MolarVolume],
        other: Uncertain[MolarVolume] | MolarVolume,
    ) -> Uncertain[MolarVolume]: ...
    @overload
    def __add__(
        self: _UncertainOperators[MomentOfInertia],
        other: Uncertain[MomentOfInertia] | MomentOfInertia,
    ) -> Uncertain[MomentOfInertia]: ...
    @overload
    def __add__(
        self: _UncertainOperators[Momentum], other: Uncertain[Momentum] | Momentum
    ) -> Uncertain[Momentum]: ...
    @overload
    def __add__(
        self: _UncertainOperators[Permeability],
        other: Uncertain[Permeability] | Permeability,
    ) -> Uncertain[Permeability]: ...
    @overload
    def __add__(
        self: _UncertainOperators[Permittivity],
        other: Uncertain[Permittivity] | Permittivity,
    ) -> Uncertain[Permittivity]: ...
    @overload
    def __add__(
        self: _UncertainOperators[Power], other: Uncertain[Power] | Power
    ) -> Uncertain[Power]: ...
    @overload
    def __add__(
        self: _UncertainOperators[Pressure], other: Uncertain[Pressure] | Pressure
    ) -> Uncertain[Pressure]: ...
    @overload
    def __add__(
        self: _UncertainOperators[Proportion], other: Uncertain[Proportion] | Proportion
    ) -> Uncertain[Proportion]: ...
    @overload
    def __add__(
        self: _UncertainOperators[Reactance], other: Uncertain[Reactance] | Reactance
    ) -> Uncertain[Reactance]: ...
    @overload
    def __add__(
        self: _UncertainOperators[ReactivePower],
        other: Uncertain[ReactivePower] | ReactivePower,
    ) -> Uncertain[ReactivePower]: ...
    @overload
    def __add__(
        self: _UncertainOperators[ReciprocalArea],
        other: Uncertain[ReciprocalArea] | ReciprocalArea,
    ) -> Uncertain[ReciprocalArea]: ...
    @overload
    def __add__(
        self: _UncertainOperators[ReciprocalTemperature],
        other: Uncertain[ReciprocalTemperature] | ReciprocalTemperature,
    ) -> Uncertain[ReciprocalTemperature]: ...
    @overload
    def __add__(
        self: _UncertainOperators[Resistance], other: Uncertain[Resistance] | Resistance
    ) -> Uncertain[Resistance]: ...
    @overload
    def __add__(
        self: _UncertainOperators[ResistancePerLength],
        other: Uncertain[ResistancePerLength] | ResistancePerLength,
    ) -> Uncertain[ResistancePerLength]: ...
    @overload
    def __add__(
        self: _UncertainOperators[SampleRate], other: Uncertain[SampleRate] | SampleRate
    ) -> Uncertain[SampleRate]: ...
    @overload
    def __add__(
        self: _UncertainOperators[SamplingPeriod],
        other: Uncertain[SamplingPeriod] | SamplingPeriod,
    ) -> Uncertain[SamplingPeriod]: ...
    @overload
    def __add__(
        self: _UncertainOperators[Snap], other: Uncertain[Snap] | Snap
    ) -> Uncertain[Snap]: ...
    @overload
    def __add__(
        self: _UncertainOperators[SolidAngle], other: Uncertain[SolidAngle] | SolidAngle
    ) -> Uncertain[SolidAngle]: ...
    @overload
    def __add__(
        self: _UncertainOperators[SpecificActivity],
        other: Uncertain[SpecificActivity] | SpecificActivity,
    ) -> Uncertain[SpecificActivity]: ...
    @overload
    def __add__(
        self: _UncertainOperators[SpecificCharge],
        other: Uncertain[SpecificCharge] | SpecificCharge,
    ) -> Uncertain[SpecificCharge]: ...
    @overload
    def __add__(
        self: _UncertainOperators[SpecificCurrent],
        other: Uncertain[SpecificCurrent] | SpecificCurrent,
    ) -> Uncertain[SpecificCurrent]: ...
    @overload
    def __add__(
        self: _UncertainOperators[SpecificEnergy],
        other: Uncertain[SpecificEnergy] | SpecificEnergy,
    ) -> Uncertain[SpecificEnergy]: ...
    @overload
    def __add__(
        self: _UncertainOperators[SpecificEntropy],
        other: Uncertain[SpecificEntropy] | SpecificEntropy,
    ) -> Uncertain[SpecificEntropy]: ...
    @overload
    def __add__(
        self: _UncertainOperators[SpecificHeatCapacity],
        other: Uncertain[SpecificHeatCapacity] | SpecificHeatCapacity,
    ) -> Uncertain[SpecificHeatCapacity]: ...
    @overload
    def __add__(
        self: _UncertainOperators[SpecificPower],
        other: Uncertain[SpecificPower] | SpecificPower,
    ) -> Uncertain[SpecificPower]: ...
    @overload
    def __add__(
        self: _UncertainOperators[Stress], other: Uncertain[Stress] | Stress
    ) -> Uncertain[Stress]: ...
    @overload
    def __add__(
        self: _UncertainOperators[SurfaceActivity],
        other: Uncertain[SurfaceActivity] | SurfaceActivity,
    ) -> Uncertain[SurfaceActivity]: ...
    @overload
    def __add__(
        self: _UncertainOperators[SurfaceChargeDensity],
        other: Uncertain[SurfaceChargeDensity] | SurfaceChargeDensity,
    ) -> Uncertain[SurfaceChargeDensity]: ...
    @overload
    def __add__(
        self: _UncertainOperators[SurfaceTension],
        other: Uncertain[SurfaceTension] | SurfaceTension,
    ) -> Uncertain[SurfaceTension]: ...
    @overload
    def __add__(
        self: _UncertainOperators[TemperatureDelta],
        other: Uncertain[TemperatureDelta] | TemperatureDelta,
    ) -> Uncertain[TemperatureDelta]: ...
    @overload
    def __add__(
        self: _UncertainOperators[TemperatureGradient],
        other: Uncertain[TemperatureGradient] | TemperatureGradient,
    ) -> Uncertain[TemperatureGradient]: ...
    @overload
    def __add__(
        self: _UncertainOperators[ThermalConductance],
        other: Uncertain[ThermalConductance] | ThermalConductance,
    ) -> Uncertain[ThermalConductance]: ...
    @overload
    def __add__(
        self: _UncertainOperators[ThermalConductivity],
        other: Uncertain[ThermalConductivity] | ThermalConductivity,
    ) -> Uncertain[ThermalConductivity]: ...
    @overload
    def __add__(
        self: _UncertainOperators[ThermalResistance],
        other: Uncertain[ThermalResistance] | ThermalResistance,
    ) -> Uncertain[ThermalResistance]: ...
    @overload
    def __add__(
        self: _UncertainOperators[Time], other: Uncertain[Time] | Time
    ) -> Uncertain[Time]: ...
    @overload
    def __add__(
        self: _UncertainOperators[TimeCubed], other: Uncertain[TimeCubed] | TimeCubed
    ) -> Uncertain[TimeCubed]: ...
    @overload
    def __add__(
        self: _UncertainOperators[TimeFourthPower],
        other: Uncertain[TimeFourthPower] | TimeFourthPower,
    ) -> Uncertain[TimeFourthPower]: ...
    @overload
    def __add__(
        self: _UncertainOperators[TimeSquared],
        other: Uncertain[TimeSquared] | TimeSquared,
    ) -> Uncertain[TimeSquared]: ...
    @overload
    def __add__(
        self: _UncertainOperators[Torque], other: Uncertain[Torque] | Torque
    ) -> Uncertain[Torque]: ...
    @overload
    def __add__(
        self: _UncertainOperators[Velocity], other: Uncertain[Velocity] | Velocity
    ) -> Uncertain[Velocity]: ...
    @overload
    def __add__(
        self: _UncertainOperators[VelocitySquared],
        other: Uncertain[VelocitySquared] | VelocitySquared,
    ) -> Uncertain[VelocitySquared]: ...
    @overload
    def __add__(
        self: _UncertainOperators[Voltage], other: Uncertain[Voltage] | Voltage
    ) -> Uncertain[Voltage]: ...
    @overload
    def __add__(
        self: _UncertainOperators[VoltageSquared],
        other: Uncertain[VoltageSquared] | VoltageSquared,
    ) -> Uncertain[VoltageSquared]: ...
    @overload
    def __add__(
        self: _UncertainOperators[Volume], other: Uncertain[Volume] | Volume
    ) -> Uncertain[Volume]: ...
    @overload
    def __add__(
        self: _UncertainOperators[VolumeChargeDensity],
        other: Uncertain[VolumeChargeDensity] | VolumeChargeDensity,
    ) -> Uncertain[VolumeChargeDensity]: ...
    @overload
    def __add__(
        self: _UncertainOperators[VolumetricFlowRate],
        other: Uncertain[VolumetricFlowRate] | VolumetricFlowRate,
    ) -> Uncertain[VolumetricFlowRate]: ...
    @overload
    def __add__(
        self: _UncertainOperators[LinearQuantity],
        other: Uncertain[LinearQuantity] | LinearQuantity,
    ) -> Uncertain[LinearQuantity]: ...
    @overload
    def __add__(
        self: _UncertainOperators[Instant], other: Uncertain[Time] | Time
    ) -> Uncertain[Instant]: ...
    @overload
    def __add__(
        self: _UncertainOperators[PowerLevel],
        other: Uncertain[LogarithmicRatio] | LogarithmicRatio,
    ) -> Uncertain[PowerLevel]: ...
    @overload
    def __add__(
        self: _UncertainOperators[Temperature],
        other: Uncertain[TemperatureDelta] | TemperatureDelta,
    ) -> Uncertain[Temperature]: ...
    @overload
    def __add__(
        self: _UncertainOperators[VoltageLevel],
        other: Uncertain[LogarithmicRatio] | LogarithmicRatio,
    ) -> Uncertain[VoltageLevel]: ...
    @overload
    def __add__(
        self: _UncertainOperators[Time], other: Uncertain[Instant] | Instant
    ) -> Uncertain[Instant]: ...
    @overload
    def __add__(
        self: _UncertainOperators[LogarithmicRatio],
        other: Uncertain[PowerLevel] | PowerLevel,
    ) -> Uncertain[PowerLevel]: ...
    @overload
    def __add__(
        self: _UncertainOperators[TemperatureDelta],
        other: Uncertain[Temperature] | Temperature,
    ) -> Uncertain[Temperature]: ...
    @overload
    def __add__(
        self: _UncertainOperators[LogarithmicRatio],
        other: Uncertain[VoltageLevel] | VoltageLevel,
    ) -> Uncertain[VoltageLevel]: ...
    def __add__(self, other: Any) -> Any:
        return self._operate("__add__", other)

    @overload
    def __radd__(
        self: _UncertainOperators[AbsorbedDose], other: AbsorbedDose
    ) -> Uncertain[AbsorbedDose]: ...
    @overload
    def __radd__(
        self: _UncertainOperators[AbsorbedDoseRate], other: AbsorbedDoseRate
    ) -> Uncertain[AbsorbedDoseRate]: ...
    @overload
    def __radd__(
        self: _UncertainOperators[Acceleration], other: Acceleration
    ) -> Uncertain[Acceleration]: ...
    @overload
    def __radd__(
        self: _UncertainOperators[Activity], other: Activity
    ) -> Uncertain[Activity]: ...
    @overload
    def __radd__(
        self: _UncertainOperators[ActivityConcentration], other: ActivityConcentration
    ) -> Uncertain[ActivityConcentration]: ...
    @overload
    def __radd__(
        self: _UncertainOperators[AmountOfSubstance], other: AmountOfSubstance
    ) -> Uncertain[AmountOfSubstance]: ...
    @overload
    def __radd__(
        self: _UncertainOperators[Angle], other: Angle
    ) -> Uncertain[Angle]: ...
    @overload
    def __radd__(
        self: _UncertainOperators[AngularAcceleration], other: AngularAcceleration
    ) -> Uncertain[AngularAcceleration]: ...
    @overload
    def __radd__(
        self: _UncertainOperators[AngularDisplacement], other: AngularDisplacement
    ) -> Uncertain[AngularDisplacement]: ...
    @overload
    def __radd__(
        self: _UncertainOperators[AngularJerk], other: AngularJerk
    ) -> Uncertain[AngularJerk]: ...
    @overload
    def __radd__(
        self: _UncertainOperators[AngularMomentum], other: AngularMomentum
    ) -> Uncertain[AngularMomentum]: ...
    @overload
    def __radd__(
        self: _UncertainOperators[AngularVelocity], other: AngularVelocity
    ) -> Uncertain[AngularVelocity]: ...
    @overload
    def __radd__(
        self: _UncertainOperators[AngularVelocitySquared], other: AngularVelocitySquared
    ) -> Uncertain[AngularVelocitySquared]: ...
    @overload
    def __radd__(
        self: _UncertainOperators[ApparentPower], other: ApparentPower
    ) -> Uncertain[ApparentPower]: ...
    @overload
    def __radd__(self: _UncertainOperators[Area], other: Area) -> Uncertain[Area]: ...
    @overload
    def __radd__(
        self: _UncertainOperators[BaudRate], other: BaudRate
    ) -> Uncertain[BaudRate]: ...
    @overload
    def __radd__(
        self: _UncertainOperators[Capacitance], other: Capacitance
    ) -> Uncertain[Capacitance]: ...
    @overload
    def __radd__(
        self: _UncertainOperators[CatalyticActivity], other: CatalyticActivity
    ) -> Uncertain[CatalyticActivity]: ...
    @overload
    def __radd__(
        self: _UncertainOperators[Charge], other: Charge
    ) -> Uncertain[Charge]: ...
    @overload
    def __radd__(
        self: _UncertainOperators[Conductance], other: Conductance
    ) -> Uncertain[Conductance]: ...
    @overload
    def __radd__(
        self: _UncertainOperators[Current], other: Current
    ) -> Uncertain[Current]: ...
    @overload
    def __radd__(
        self: _UncertainOperators[CurrentDensity], other: CurrentDensity
    ) -> Uncertain[CurrentDensity]: ...
    @overload
    def __radd__(
        self: _UncertainOperators[CurrentSquared], other: CurrentSquared
    ) -> Uncertain[CurrentSquared]: ...
    @overload
    def __radd__(self: _UncertainOperators[Data], other: Data) -> Uncertain[Data]: ...
    @overload
    def __radd__(
        self: _UncertainOperators[DataRate], other: DataRate
    ) -> Uncertain[DataRate]: ...
    @overload
    def __radd__(
        self: _UncertainOperators[Density], other: Density
    ) -> Uncertain[Density]: ...
    @overload
    def __radd__(
        self: _UncertainOperators[DynamicViscosity], other: DynamicViscosity
    ) -> Uncertain[DynamicViscosity]: ...
    @overload
    def __radd__(
        self: _UncertainOperators[ElectricFieldStrength], other: ElectricFieldStrength
    ) -> Uncertain[ElectricFieldStrength]: ...
    @overload
    def __radd__(
        self: _UncertainOperators[ElectricFieldStrengthSquared],
        other: ElectricFieldStrengthSquared,
    ) -> Uncertain[ElectricFieldStrengthSquared]: ...
    @overload
    def __radd__(
        self: _UncertainOperators[ElectricFluxDensity], other: ElectricFluxDensity
    ) -> Uncertain[ElectricFluxDensity]: ...
    @overload
    def __radd__(
        self: _UncertainOperators[ElectricalConductivity], other: ElectricalConductivity
    ) -> Uncertain[ElectricalConductivity]: ...
    @overload
    def __radd__(
        self: _UncertainOperators[ElectricalResistivity], other: ElectricalResistivity
    ) -> Uncertain[ElectricalResistivity]: ...
    @overload
    def __radd__(
        self: _UncertainOperators[Energy], other: Energy
    ) -> Uncertain[Energy]: ...
    @overload
    def __radd__(
        self: _UncertainOperators[EnergyDensity], other: EnergyDensity
    ) -> Uncertain[EnergyDensity]: ...
    @overload
    def __radd__(
        self: _UncertainOperators[EntitiesPerAmount], other: EntitiesPerAmount
    ) -> Uncertain[EntitiesPerAmount]: ...
    @overload
    def __radd__(
        self: _UncertainOperators[Entropy], other: Entropy
    ) -> Uncertain[Entropy]: ...
    @overload
    def __radd__(
        self: _UncertainOperators[EquivalentDose], other: EquivalentDose
    ) -> Uncertain[EquivalentDose]: ...
    @overload
    def __radd__(
        self: _UncertainOperators[EquivalentDoseRate], other: EquivalentDoseRate
    ) -> Uncertain[EquivalentDoseRate]: ...
    @overload
    def __radd__(
        self: _UncertainOperators[Exposure], other: Exposure
    ) -> Uncertain[Exposure]: ...
    @overload
    def __radd__(
        self: _UncertainOperators[ExposureRate], other: ExposureRate
    ) -> Uncertain[ExposureRate]: ...
    @overload
    def __radd__(
        self: _UncertainOperators[FirstMomentOfMass], other: FirstMomentOfMass
    ) -> Uncertain[FirstMomentOfMass]: ...
    @overload
    def __radd__(
        self: _UncertainOperators[Fluence], other: Fluence
    ) -> Uncertain[Fluence]: ...
    @overload
    def __radd__(
        self: _UncertainOperators[Force], other: Force
    ) -> Uncertain[Force]: ...
    @overload
    def __radd__(
        self: _UncertainOperators[Frequency], other: Frequency
    ) -> Uncertain[Frequency]: ...
    @overload
    def __radd__(
        self: _UncertainOperators[FrequencyDrift], other: FrequencyDrift
    ) -> Uncertain[FrequencyDrift]: ...
    @overload
    def __radd__(
        self: _UncertainOperators[FrequencySquared], other: FrequencySquared
    ) -> Uncertain[FrequencySquared]: ...
    @overload
    def __radd__(
        self: _UncertainOperators[FuelConsumption], other: FuelConsumption
    ) -> Uncertain[FuelConsumption]: ...
    @overload
    def __radd__(
        self: _UncertainOperators[FuelEconomy], other: FuelEconomy
    ) -> Uncertain[FuelEconomy]: ...
    @overload
    def __radd__(
        self: _UncertainOperators[HeatCapacity], other: HeatCapacity
    ) -> Uncertain[HeatCapacity]: ...
    @overload
    def __radd__(
        self: _UncertainOperators[HeatFlux], other: HeatFlux
    ) -> Uncertain[HeatFlux]: ...
    @overload
    def __radd__(
        self: _UncertainOperators[HeatingRate], other: HeatingRate
    ) -> Uncertain[HeatingRate]: ...
    @overload
    def __radd__(
        self: _UncertainOperators[Illuminance], other: Illuminance
    ) -> Uncertain[Illuminance]: ...
    @overload
    def __radd__(
        self: _UncertainOperators[Impedance], other: Impedance
    ) -> Uncertain[Impedance]: ...
    @overload
    def __radd__(
        self: _UncertainOperators[Impulse], other: Impulse
    ) -> Uncertain[Impulse]: ...
    @overload
    def __radd__(
        self: _UncertainOperators[Inductance], other: Inductance
    ) -> Uncertain[Inductance]: ...
    @overload
    def __radd__(self: _UncertainOperators[Jerk], other: Jerk) -> Uncertain[Jerk]: ...
    @overload
    def __radd__(
        self: _UncertainOperators[KinematicViscosity], other: KinematicViscosity
    ) -> Uncertain[KinematicViscosity]: ...
    @overload
    def __radd__(
        self: _UncertainOperators[Length], other: Length
    ) -> Uncertain[Length]: ...
    @overload
    def __radd__(
        self: _UncertainOperators[LengthTemperature], other: LengthTemperature
    ) -> Uncertain[LengthTemperature]: ...
    @overload
    def __radd__(
        self: _UncertainOperators[LinearChargeDensity], other: LinearChargeDensity
    ) -> Uncertain[LinearChargeDensity]: ...
    @overload
    def __radd__(
        self: _UncertainOperators[LogarithmicRatio], other: LogarithmicRatio
    ) -> Uncertain[LogarithmicRatio]: ...
    @overload
    def __radd__(
        self: _UncertainOperators[Luminance], other: Luminance
    ) -> Uncertain[Luminance]: ...
    @overload
    def __radd__(
        self: _UncertainOperators[LuminousEfficacy], other: LuminousEfficacy
    ) -> Uncertain[LuminousEfficacy]: ...
    @overload
    def __radd__(
        self: _UncertainOperators[LuminousEnergy], other: LuminousEnergy
    ) -> Uncertain[LuminousEnergy]: ...
    @overload
    def __radd__(
        self: _UncertainOperators[LuminousExposure], other: LuminousExposure
    ) -> Uncertain[LuminousExposure]: ...
    @overload
    def __radd__(
        self: _UncertainOperators[LuminousFlux], other: LuminousFlux
    ) -> Uncertain[LuminousFlux]: ...
    @overload
    def __radd__(
        self: _UncertainOperators[LuminousIntensity], other: LuminousIntensity
    ) -> Uncertain[LuminousIntensity]: ...
    @overload
    def __radd__(
        self: _UncertainOperators[MagneticFieldStrength], other: MagneticFieldStrength
    ) -> Uncertain[MagneticFieldStrength]: ...
    @overload
    def __radd__(
        self: _UncertainOperators[MagneticFlux], other: MagneticFlux
    ) -> Uncertain[MagneticFlux]: ...
    @overload
    def __radd__(
        self: _UncertainOperators[MagneticFluxDensity], other: MagneticFluxDensity
    ) -> Uncertain[MagneticFluxDensity]: ...
    @overload
    def __radd__(
        self: _UncertainOperators[Magnetization], other: Magnetization
    ) -> Uncertain[Magnetization]: ...
    @overload
    def __radd__(self: _UncertainOperators[Mass], other: Mass) -> Uncertain[Mass]: ...
    @overload
    def __radd__(
        self: _UncertainOperators[MassFlowRate], other: MassFlowRate
    ) -> Uncertain[MassFlowRate]: ...
    @overload
    def __radd__(
        self: _UncertainOperators[Molality], other: Molality
    ) -> Uncertain[Molality]: ...
    @overload
    def __radd__(
        self: _UncertainOperators[MolarCharge], other: MolarCharge
    ) -> Uncertain[MolarCharge]: ...
    @overload
    def __radd__(
        self: _UncertainOperators[MolarConcentration], other: MolarConcentration
    ) -> Uncertain[MolarConcentration]: ...
    @overload
    def __radd__(
        self: _UncertainOperators[MolarEnergy], other: MolarEnergy
    ) -> Uncertain[MolarEnergy]: ...
    @overload
    def __radd__(
        self: _UncertainOperators[MolarEntropy], other: MolarEntropy
    ) -> Uncertain[MolarEntropy]: ...
    @overload
    def __radd__(
        self: _UncertainOperators[MolarFlowRate], other: MolarFlowRate
    ) -> Uncertain[MolarFlowRate]: ...
    @overload
    def __radd__(
        self: _UncertainOperators[MolarHeatCapacity], other: MolarHeatCapacity
    ) -> Uncertain[MolarHeatCapacity]: ...
    @overload
    def __radd__(
        self: _UncertainOperators[MolarMass], other: MolarMass
    ) -> Uncertain[MolarMass]: ...
    @overload
    def __radd__(
        self: _UncertainOperators[MolarVolume], other: MolarVolume
    ) -> Uncertain[MolarVolume]: ...
    @overload
    def __radd__(
        self: _UncertainOperators[MomentOfInertia], other: MomentOfInertia
    ) -> Uncertain[MomentOfInertia]: ...
    @overload
    def __radd__(
        self: _UncertainOperators[Momentum], other: Momentum
    ) -> Uncertain[Momentum]: ...
    @overload
    def __radd__(
        self: _UncertainOperators[Permeability], other: Permeability
    ) -> Uncertain[Permeability]: ...
    @overload
    def __radd__(
        self: _UncertainOperators[Permittivity], other: Permittivity
    ) -> Uncertain[Permittivity]: ...
    @overload
    def __radd__(
        self: _UncertainOperators[Power], other: Power
    ) -> Uncertain[Power]: ...
    @overload
    def __radd__(
        self: _UncertainOperators[Pressure], other: Pressure
    ) -> Uncertain[Pressure]: ...
    @overload
    def __radd__(
        self: _UncertainOperators[Proportion], other: Proportion
    ) -> Uncertain[Proportion]: ...
    @overload
    def __radd__(
        self: _UncertainOperators[Reactance], other: Reactance
    ) -> Uncertain[Reactance]: ...
    @overload
    def __radd__(
        self: _UncertainOperators[ReactivePower], other: ReactivePower
    ) -> Uncertain[ReactivePower]: ...
    @overload
    def __radd__(
        self: _UncertainOperators[ReciprocalArea], other: ReciprocalArea
    ) -> Uncertain[ReciprocalArea]: ...
    @overload
    def __radd__(
        self: _UncertainOperators[ReciprocalTemperature], other: ReciprocalTemperature
    ) -> Uncertain[ReciprocalTemperature]: ...
    @overload
    def __radd__(
        self: _UncertainOperators[Resistance], other: Resistance
    ) -> Uncertain[Resistance]: ...
    @overload
    def __radd__(
        self: _UncertainOperators[ResistancePerLength], other: ResistancePerLength
    ) -> Uncertain[ResistancePerLength]: ...
    @overload
    def __radd__(
        self: _UncertainOperators[SampleRate], other: SampleRate
    ) -> Uncertain[SampleRate]: ...
    @overload
    def __radd__(
        self: _UncertainOperators[SamplingPeriod], other: SamplingPeriod
    ) -> Uncertain[SamplingPeriod]: ...
    @overload
    def __radd__(self: _UncertainOperators[Snap], other: Snap) -> Uncertain[Snap]: ...
    @overload
    def __radd__(
        self: _UncertainOperators[SolidAngle], other: SolidAngle
    ) -> Uncertain[SolidAngle]: ...
    @overload
    def __radd__(
        self: _UncertainOperators[SpecificActivity], other: SpecificActivity
    ) -> Uncertain[SpecificActivity]: ...
    @overload
    def __radd__(
        self: _UncertainOperators[SpecificCharge], other: SpecificCharge
    ) -> Uncertain[SpecificCharge]: ...
    @overload
    def __radd__(
        self: _UncertainOperators[SpecificCurrent], other: SpecificCurrent
    ) -> Uncertain[SpecificCurrent]: ...
    @overload
    def __radd__(
        self: _UncertainOperators[SpecificEnergy], other: SpecificEnergy
    ) -> Uncertain[SpecificEnergy]: ...
    @overload
    def __radd__(
        self: _UncertainOperators[SpecificEntropy], other: SpecificEntropy
    ) -> Uncertain[SpecificEntropy]: ...
    @overload
    def __radd__(
        self: _UncertainOperators[SpecificHeatCapacity], other: SpecificHeatCapacity
    ) -> Uncertain[SpecificHeatCapacity]: ...
    @overload
    def __radd__(
        self: _UncertainOperators[SpecificPower], other: SpecificPower
    ) -> Uncertain[SpecificPower]: ...
    @overload
    def __radd__(
        self: _UncertainOperators[Stress], other: Stress
    ) -> Uncertain[Stress]: ...
    @overload
    def __radd__(
        self: _UncertainOperators[SurfaceActivity], other: SurfaceActivity
    ) -> Uncertain[SurfaceActivity]: ...
    @overload
    def __radd__(
        self: _UncertainOperators[SurfaceChargeDensity], other: SurfaceChargeDensity
    ) -> Uncertain[SurfaceChargeDensity]: ...
    @overload
    def __radd__(
        self: _UncertainOperators[SurfaceTension], other: SurfaceTension
    ) -> Uncertain[SurfaceTension]: ...
    @overload
    def __radd__(
        self: _UncertainOperators[TemperatureDelta], other: TemperatureDelta
    ) -> Uncertain[TemperatureDelta]: ...
    @overload
    def __radd__(
        self: _UncertainOperators[TemperatureGradient], other: TemperatureGradient
    ) -> Uncertain[TemperatureGradient]: ...
    @overload
    def __radd__(
        self: _UncertainOperators[ThermalConductance], other: ThermalConductance
    ) -> Uncertain[ThermalConductance]: ...
    @overload
    def __radd__(
        self: _UncertainOperators[ThermalConductivity], other: ThermalConductivity
    ) -> Uncertain[ThermalConductivity]: ...
    @overload
    def __radd__(
        self: _UncertainOperators[ThermalResistance], other: ThermalResistance
    ) -> Uncertain[ThermalResistance]: ...
    @overload
    def __radd__(self: _UncertainOperators[Time], other: Time) -> Uncertain[Time]: ...
    @overload
    def __radd__(
        self: _UncertainOperators[TimeCubed], other: TimeCubed
    ) -> Uncertain[TimeCubed]: ...
    @overload
    def __radd__(
        self: _UncertainOperators[TimeFourthPower], other: TimeFourthPower
    ) -> Uncertain[TimeFourthPower]: ...
    @overload
    def __radd__(
        self: _UncertainOperators[TimeSquared], other: TimeSquared
    ) -> Uncertain[TimeSquared]: ...
    @overload
    def __radd__(
        self: _UncertainOperators[Torque], other: Torque
    ) -> Uncertain[Torque]: ...
    @overload
    def __radd__(
        self: _UncertainOperators[Velocity], other: Velocity
    ) -> Uncertain[Velocity]: ...
    @overload
    def __radd__(
        self: _UncertainOperators[VelocitySquared], other: VelocitySquared
    ) -> Uncertain[VelocitySquared]: ...
    @overload
    def __radd__(
        self: _UncertainOperators[Voltage], other: Voltage
    ) -> Uncertain[Voltage]: ...
    @overload
    def __radd__(
        self: _UncertainOperators[VoltageSquared], other: VoltageSquared
    ) -> Uncertain[VoltageSquared]: ...
    @overload
    def __radd__(
        self: _UncertainOperators[Volume], other: Volume
    ) -> Uncertain[Volume]: ...
    @overload
    def __radd__(
        self: _UncertainOperators[VolumeChargeDensity], other: VolumeChargeDensity
    ) -> Uncertain[VolumeChargeDensity]: ...
    @overload
    def __radd__(
        self: _UncertainOperators[VolumetricFlowRate], other: VolumetricFlowRate
    ) -> Uncertain[VolumetricFlowRate]: ...
    @overload
    def __radd__(
        self: _UncertainOperators[LinearQuantity], other: LinearQuantity
    ) -> Uncertain[LinearQuantity]: ...
    @overload
    def __radd__(
        self: _UncertainOperators[Instant], other: Time
    ) -> Uncertain[Instant]: ...
    @overload
    def __radd__(
        self: _UncertainOperators[PowerLevel], other: LogarithmicRatio
    ) -> Uncertain[PowerLevel]: ...
    @overload
    def __radd__(
        self: _UncertainOperators[Temperature], other: TemperatureDelta
    ) -> Uncertain[Temperature]: ...
    @overload
    def __radd__(
        self: _UncertainOperators[VoltageLevel], other: LogarithmicRatio
    ) -> Uncertain[VoltageLevel]: ...
    @overload
    def __radd__(
        self: _UncertainOperators[Time], other: Instant
    ) -> Uncertain[Instant]: ...
    @overload
    def __radd__(
        self: _UncertainOperators[LogarithmicRatio], other: PowerLevel
    ) -> Uncertain[PowerLevel]: ...
    @overload
    def __radd__(
        self: _UncertainOperators[TemperatureDelta], other: Temperature
    ) -> Uncertain[Temperature]: ...
    @overload
    def __radd__(
        self: _UncertainOperators[LogarithmicRatio], other: VoltageLevel
    ) -> Uncertain[VoltageLevel]: ...
    def __radd__(self, other: Any) -> Any:
        return self._operate("__radd__", other)

    @overload
    def __sub__(
        self: _UncertainOperators[AbsorbedDose],
        other: Uncertain[AbsorbedDose] | AbsorbedDose,
    ) -> Uncertain[AbsorbedDose]: ...
    @overload
    def __sub__(
        self: _UncertainOperators[AbsorbedDoseRate],
        other: Uncertain[AbsorbedDoseRate] | AbsorbedDoseRate,
    ) -> Uncertain[AbsorbedDoseRate]: ...
    @overload
    def __sub__(
        self: _UncertainOperators[Acceleration],
        other: Uncertain[Acceleration] | Acceleration,
    ) -> Uncertain[Acceleration]: ...
    @overload
    def __sub__(
        self: _UncertainOperators[Activity], other: Uncertain[Activity] | Activity
    ) -> Uncertain[Activity]: ...
    @overload
    def __sub__(
        self: _UncertainOperators[ActivityConcentration],
        other: Uncertain[ActivityConcentration] | ActivityConcentration,
    ) -> Uncertain[ActivityConcentration]: ...
    @overload
    def __sub__(
        self: _UncertainOperators[AmountOfSubstance],
        other: Uncertain[AmountOfSubstance] | AmountOfSubstance,
    ) -> Uncertain[AmountOfSubstance]: ...
    @overload
    def __sub__(
        self: _UncertainOperators[Angle], other: Uncertain[Angle] | Angle
    ) -> Uncertain[Angle]: ...
    @overload
    def __sub__(
        self: _UncertainOperators[AngularAcceleration],
        other: Uncertain[AngularAcceleration] | AngularAcceleration,
    ) -> Uncertain[AngularAcceleration]: ...
    @overload
    def __sub__(
        self: _UncertainOperators[AngularDisplacement],
        other: Uncertain[AngularDisplacement] | AngularDisplacement,
    ) -> Uncertain[AngularDisplacement]: ...
    @overload
    def __sub__(
        self: _UncertainOperators[AngularJerk],
        other: Uncertain[AngularJerk] | AngularJerk,
    ) -> Uncertain[AngularJerk]: ...
    @overload
    def __sub__(
        self: _UncertainOperators[AngularMomentum],
        other: Uncertain[AngularMomentum] | AngularMomentum,
    ) -> Uncertain[AngularMomentum]: ...
    @overload
    def __sub__(
        self: _UncertainOperators[AngularVelocity],
        other: Uncertain[AngularVelocity] | AngularVelocity,
    ) -> Uncertain[AngularVelocity]: ...
    @overload
    def __sub__(
        self: _UncertainOperators[AngularVelocitySquared],
        other: Uncertain[AngularVelocitySquared] | AngularVelocitySquared,
    ) -> Uncertain[AngularVelocitySquared]: ...
    @overload
    def __sub__(
        self: _UncertainOperators[ApparentPower],
        other: Uncertain[ApparentPower] | ApparentPower,
    ) -> Uncertain[ApparentPower]: ...
    @overload
    def __sub__(
        self: _UncertainOperators[Area], other: Uncertain[Area] | Area
    ) -> Uncertain[Area]: ...
    @overload
    def __sub__(
        self: _UncertainOperators[BaudRate], other: Uncertain[BaudRate] | BaudRate
    ) -> Uncertain[BaudRate]: ...
    @overload
    def __sub__(
        self: _UncertainOperators[Capacitance],
        other: Uncertain[Capacitance] | Capacitance,
    ) -> Uncertain[Capacitance]: ...
    @overload
    def __sub__(
        self: _UncertainOperators[CatalyticActivity],
        other: Uncertain[CatalyticActivity] | CatalyticActivity,
    ) -> Uncertain[CatalyticActivity]: ...
    @overload
    def __sub__(
        self: _UncertainOperators[Charge], other: Uncertain[Charge] | Charge
    ) -> Uncertain[Charge]: ...
    @overload
    def __sub__(
        self: _UncertainOperators[Conductance],
        other: Uncertain[Conductance] | Conductance,
    ) -> Uncertain[Conductance]: ...
    @overload
    def __sub__(
        self: _UncertainOperators[Current], other: Uncertain[Current] | Current
    ) -> Uncertain[Current]: ...
    @overload
    def __sub__(
        self: _UncertainOperators[CurrentDensity],
        other: Uncertain[CurrentDensity] | CurrentDensity,
    ) -> Uncertain[CurrentDensity]: ...
    @overload
    def __sub__(
        self: _UncertainOperators[CurrentSquared],
        other: Uncertain[CurrentSquared] | CurrentSquared,
    ) -> Uncertain[CurrentSquared]: ...
    @overload
    def __sub__(
        self: _UncertainOperators[Data], other: Uncertain[Data] | Data
    ) -> Uncertain[Data]: ...
    @overload
    def __sub__(
        self: _UncertainOperators[DataRate], other: Uncertain[DataRate] | DataRate
    ) -> Uncertain[DataRate]: ...
    @overload
    def __sub__(
        self: _UncertainOperators[Density], other: Uncertain[Density] | Density
    ) -> Uncertain[Density]: ...
    @overload
    def __sub__(
        self: _UncertainOperators[DynamicViscosity],
        other: Uncertain[DynamicViscosity] | DynamicViscosity,
    ) -> Uncertain[DynamicViscosity]: ...
    @overload
    def __sub__(
        self: _UncertainOperators[ElectricFieldStrength],
        other: Uncertain[ElectricFieldStrength] | ElectricFieldStrength,
    ) -> Uncertain[ElectricFieldStrength]: ...
    @overload
    def __sub__(
        self: _UncertainOperators[ElectricFieldStrengthSquared],
        other: Uncertain[ElectricFieldStrengthSquared] | ElectricFieldStrengthSquared,
    ) -> Uncertain[ElectricFieldStrengthSquared]: ...
    @overload
    def __sub__(
        self: _UncertainOperators[ElectricFluxDensity],
        other: Uncertain[ElectricFluxDensity] | ElectricFluxDensity,
    ) -> Uncertain[ElectricFluxDensity]: ...
    @overload
    def __sub__(
        self: _UncertainOperators[ElectricalConductivity],
        other: Uncertain[ElectricalConductivity] | ElectricalConductivity,
    ) -> Uncertain[ElectricalConductivity]: ...
    @overload
    def __sub__(
        self: _UncertainOperators[ElectricalResistivity],
        other: Uncertain[ElectricalResistivity] | ElectricalResistivity,
    ) -> Uncertain[ElectricalResistivity]: ...
    @overload
    def __sub__(
        self: _UncertainOperators[Energy], other: Uncertain[Energy] | Energy
    ) -> Uncertain[Energy]: ...
    @overload
    def __sub__(
        self: _UncertainOperators[EnergyDensity],
        other: Uncertain[EnergyDensity] | EnergyDensity,
    ) -> Uncertain[EnergyDensity]: ...
    @overload
    def __sub__(
        self: _UncertainOperators[EntitiesPerAmount],
        other: Uncertain[EntitiesPerAmount] | EntitiesPerAmount,
    ) -> Uncertain[EntitiesPerAmount]: ...
    @overload
    def __sub__(
        self: _UncertainOperators[Entropy], other: Uncertain[Entropy] | Entropy
    ) -> Uncertain[Entropy]: ...
    @overload
    def __sub__(
        self: _UncertainOperators[EquivalentDose],
        other: Uncertain[EquivalentDose] | EquivalentDose,
    ) -> Uncertain[EquivalentDose]: ...
    @overload
    def __sub__(
        self: _UncertainOperators[EquivalentDoseRate],
        other: Uncertain[EquivalentDoseRate] | EquivalentDoseRate,
    ) -> Uncertain[EquivalentDoseRate]: ...
    @overload
    def __sub__(
        self: _UncertainOperators[Exposure], other: Uncertain[Exposure] | Exposure
    ) -> Uncertain[Exposure]: ...
    @overload
    def __sub__(
        self: _UncertainOperators[ExposureRate],
        other: Uncertain[ExposureRate] | ExposureRate,
    ) -> Uncertain[ExposureRate]: ...
    @overload
    def __sub__(
        self: _UncertainOperators[FirstMomentOfMass],
        other: Uncertain[FirstMomentOfMass] | FirstMomentOfMass,
    ) -> Uncertain[FirstMomentOfMass]: ...
    @overload
    def __sub__(
        self: _UncertainOperators[Fluence], other: Uncertain[Fluence] | Fluence
    ) -> Uncertain[Fluence]: ...
    @overload
    def __sub__(
        self: _UncertainOperators[Force], other: Uncertain[Force] | Force
    ) -> Uncertain[Force]: ...
    @overload
    def __sub__(
        self: _UncertainOperators[Frequency], other: Uncertain[Frequency] | Frequency
    ) -> Uncertain[Frequency]: ...
    @overload
    def __sub__(
        self: _UncertainOperators[FrequencyDrift],
        other: Uncertain[FrequencyDrift] | FrequencyDrift,
    ) -> Uncertain[FrequencyDrift]: ...
    @overload
    def __sub__(
        self: _UncertainOperators[FrequencySquared],
        other: Uncertain[FrequencySquared] | FrequencySquared,
    ) -> Uncertain[FrequencySquared]: ...
    @overload
    def __sub__(
        self: _UncertainOperators[FuelConsumption],
        other: Uncertain[FuelConsumption] | FuelConsumption,
    ) -> Uncertain[FuelConsumption]: ...
    @overload
    def __sub__(
        self: _UncertainOperators[FuelEconomy],
        other: Uncertain[FuelEconomy] | FuelEconomy,
    ) -> Uncertain[FuelEconomy]: ...
    @overload
    def __sub__(
        self: _UncertainOperators[HeatCapacity],
        other: Uncertain[HeatCapacity] | HeatCapacity,
    ) -> Uncertain[HeatCapacity]: ...
    @overload
    def __sub__(
        self: _UncertainOperators[HeatFlux], other: Uncertain[HeatFlux] | HeatFlux
    ) -> Uncertain[HeatFlux]: ...
    @overload
    def __sub__(
        self: _UncertainOperators[HeatingRate],
        other: Uncertain[HeatingRate] | HeatingRate,
    ) -> Uncertain[HeatingRate]: ...
    @overload
    def __sub__(
        self: _UncertainOperators[Illuminance],
        other: Uncertain[Illuminance] | Illuminance,
    ) -> Uncertain[Illuminance]: ...
    @overload
    def __sub__(
        self: _UncertainOperators[Impedance], other: Uncertain[Impedance] | Impedance
    ) -> Uncertain[Impedance]: ...
    @overload
    def __sub__(
        self: _UncertainOperators[Impulse], other: Uncertain[Impulse] | Impulse
    ) -> Uncertain[Impulse]: ...
    @overload
    def __sub__(
        self: _UncertainOperators[Inductance], other: Uncertain[Inductance] | Inductance
    ) -> Uncertain[Inductance]: ...
    @overload
    def __sub__(
        self: _UncertainOperators[Jerk], other: Uncertain[Jerk] | Jerk
    ) -> Uncertain[Jerk]: ...
    @overload
    def __sub__(
        self: _UncertainOperators[KinematicViscosity],
        other: Uncertain[KinematicViscosity] | KinematicViscosity,
    ) -> Uncertain[KinematicViscosity]: ...
    @overload
    def __sub__(
        self: _UncertainOperators[Length], other: Uncertain[Length] | Length
    ) -> Uncertain[Length]: ...
    @overload
    def __sub__(
        self: _UncertainOperators[LengthTemperature],
        other: Uncertain[LengthTemperature] | LengthTemperature,
    ) -> Uncertain[LengthTemperature]: ...
    @overload
    def __sub__(
        self: _UncertainOperators[LinearChargeDensity],
        other: Uncertain[LinearChargeDensity] | LinearChargeDensity,
    ) -> Uncertain[LinearChargeDensity]: ...
    @overload
    def __sub__(
        self: _UncertainOperators[LogarithmicRatio],
        other: Uncertain[LogarithmicRatio] | LogarithmicRatio,
    ) -> Uncertain[LogarithmicRatio]: ...
    @overload
    def __sub__(
        self: _UncertainOperators[Luminance], other: Uncertain[Luminance] | Luminance
    ) -> Uncertain[Luminance]: ...
    @overload
    def __sub__(
        self: _UncertainOperators[LuminousEfficacy],
        other: Uncertain[LuminousEfficacy] | LuminousEfficacy,
    ) -> Uncertain[LuminousEfficacy]: ...
    @overload
    def __sub__(
        self: _UncertainOperators[LuminousEnergy],
        other: Uncertain[LuminousEnergy] | LuminousEnergy,
    ) -> Uncertain[LuminousEnergy]: ...
    @overload
    def __sub__(
        self: _UncertainOperators[LuminousExposure],
        other: Uncertain[LuminousExposure] | LuminousExposure,
    ) -> Uncertain[LuminousExposure]: ...
    @overload
    def __sub__(
        self: _UncertainOperators[LuminousFlux],
        other: Uncertain[LuminousFlux] | LuminousFlux,
    ) -> Uncertain[LuminousFlux]: ...
    @overload
    def __sub__(
        self: _UncertainOperators[LuminousIntensity],
        other: Uncertain[LuminousIntensity] | LuminousIntensity,
    ) -> Uncertain[LuminousIntensity]: ...
    @overload
    def __sub__(
        self: _UncertainOperators[MagneticFieldStrength],
        other: Uncertain[MagneticFieldStrength] | MagneticFieldStrength,
    ) -> Uncertain[MagneticFieldStrength]: ...
    @overload
    def __sub__(
        self: _UncertainOperators[MagneticFlux],
        other: Uncertain[MagneticFlux] | MagneticFlux,
    ) -> Uncertain[MagneticFlux]: ...
    @overload
    def __sub__(
        self: _UncertainOperators[MagneticFluxDensity],
        other: Uncertain[MagneticFluxDensity] | MagneticFluxDensity,
    ) -> Uncertain[MagneticFluxDensity]: ...
    @overload
    def __sub__(
        self: _UncertainOperators[Magnetization],
        other: Uncertain[Magnetization] | Magnetization,
    ) -> Uncertain[Magnetization]: ...
    @overload
    def __sub__(
        self: _UncertainOperators[Mass], other: Uncertain[Mass] | Mass
    ) -> Uncertain[Mass]: ...
    @overload
    def __sub__(
        self: _UncertainOperators[MassFlowRate],
        other: Uncertain[MassFlowRate] | MassFlowRate,
    ) -> Uncertain[MassFlowRate]: ...
    @overload
    def __sub__(
        self: _UncertainOperators[Molality], other: Uncertain[Molality] | Molality
    ) -> Uncertain[Molality]: ...
    @overload
    def __sub__(
        self: _UncertainOperators[MolarCharge],
        other: Uncertain[MolarCharge] | MolarCharge,
    ) -> Uncertain[MolarCharge]: ...
    @overload
    def __sub__(
        self: _UncertainOperators[MolarConcentration],
        other: Uncertain[MolarConcentration] | MolarConcentration,
    ) -> Uncertain[MolarConcentration]: ...
    @overload
    def __sub__(
        self: _UncertainOperators[MolarEnergy],
        other: Uncertain[MolarEnergy] | MolarEnergy,
    ) -> Uncertain[MolarEnergy]: ...
    @overload
    def __sub__(
        self: _UncertainOperators[MolarEntropy],
        other: Uncertain[MolarEntropy] | MolarEntropy,
    ) -> Uncertain[MolarEntropy]: ...
    @overload
    def __sub__(
        self: _UncertainOperators[MolarFlowRate],
        other: Uncertain[MolarFlowRate] | MolarFlowRate,
    ) -> Uncertain[MolarFlowRate]: ...
    @overload
    def __sub__(
        self: _UncertainOperators[MolarHeatCapacity],
        other: Uncertain[MolarHeatCapacity] | MolarHeatCapacity,
    ) -> Uncertain[MolarHeatCapacity]: ...
    @overload
    def __sub__(
        self: _UncertainOperators[MolarMass], other: Uncertain[MolarMass] | MolarMass
    ) -> Uncertain[MolarMass]: ...
    @overload
    def __sub__(
        self: _UncertainOperators[MolarVolume],
        other: Uncertain[MolarVolume] | MolarVolume,
    ) -> Uncertain[MolarVolume]: ...
    @overload
    def __sub__(
        self: _UncertainOperators[MomentOfInertia],
        other: Uncertain[MomentOfInertia] | MomentOfInertia,
    ) -> Uncertain[MomentOfInertia]: ...
    @overload
    def __sub__(
        self: _UncertainOperators[Momentum], other: Uncertain[Momentum] | Momentum
    ) -> Uncertain[Momentum]: ...
    @overload
    def __sub__(
        self: _UncertainOperators[Permeability],
        other: Uncertain[Permeability] | Permeability,
    ) -> Uncertain[Permeability]: ...
    @overload
    def __sub__(
        self: _UncertainOperators[Permittivity],
        other: Uncertain[Permittivity] | Permittivity,
    ) -> Uncertain[Permittivity]: ...
    @overload
    def __sub__(
        self: _UncertainOperators[Power], other: Uncertain[Power] | Power
    ) -> Uncertain[Power]: ...
    @overload
    def __sub__(
        self: _UncertainOperators[Pressure], other: Uncertain[Pressure] | Pressure
    ) -> Uncertain[Pressure]: ...
    @overload
    def __sub__(
        self: _UncertainOperators[Proportion], other: Uncertain[Proportion] | Proportion
    ) -> Uncertain[Proportion]: ...
    @overload
    def __sub__(
        self: _UncertainOperators[Reactance], other: Uncertain[Reactance] | Reactance
    ) -> Uncertain[Reactance]: ...
    @overload
    def __sub__(
        self: _UncertainOperators[ReactivePower],
        other: Uncertain[ReactivePower] | ReactivePower,
    ) -> Uncertain[ReactivePower]: ...
    @overload
    def __sub__(
        self: _UncertainOperators[ReciprocalArea],
        other: Uncertain[ReciprocalArea] | ReciprocalArea,
    ) -> Uncertain[ReciprocalArea]: ...
    @overload
    def __sub__(
        self: _UncertainOperators[ReciprocalTemperature],
        other: Uncertain[ReciprocalTemperature] | ReciprocalTemperature,
    ) -> Uncertain[ReciprocalTemperature]: ...
    @overload
    def __sub__(
        self: _UncertainOperators[Resistance], other: Uncertain[Resistance] | Resistance
    ) -> Uncertain[Resistance]: ...
    @overload
    def __sub__(
        self: _UncertainOperators[ResistancePerLength],
        other: Uncertain[ResistancePerLength] | ResistancePerLength,
    ) -> Uncertain[ResistancePerLength]: ...
    @overload
    def __sub__(
        self: _UncertainOperators[SampleRate], other: Uncertain[SampleRate] | SampleRate
    ) -> Uncertain[SampleRate]: ...
    @overload
    def __sub__(
        self: _UncertainOperators[SamplingPeriod],
        other: Uncertain[SamplingPeriod] | SamplingPeriod,
    ) -> Uncertain[SamplingPeriod]: ...
    @overload
    def __sub__(
        self: _UncertainOperators[Snap], other: Uncertain[Snap] | Snap
    ) -> Uncertain[Snap]: ...
    @overload
    def __sub__(
        self: _UncertainOperators[SolidAngle], other: Uncertain[SolidAngle] | SolidAngle
    ) -> Uncertain[SolidAngle]: ...
    @overload
    def __sub__(
        self: _UncertainOperators[SpecificActivity],
        other: Uncertain[SpecificActivity] | SpecificActivity,
    ) -> Uncertain[SpecificActivity]: ...
    @overload
    def __sub__(
        self: _UncertainOperators[SpecificCharge],
        other: Uncertain[SpecificCharge] | SpecificCharge,
    ) -> Uncertain[SpecificCharge]: ...
    @overload
    def __sub__(
        self: _UncertainOperators[SpecificCurrent],
        other: Uncertain[SpecificCurrent] | SpecificCurrent,
    ) -> Uncertain[SpecificCurrent]: ...
    @overload
    def __sub__(
        self: _UncertainOperators[SpecificEnergy],
        other: Uncertain[SpecificEnergy] | SpecificEnergy,
    ) -> Uncertain[SpecificEnergy]: ...
    @overload
    def __sub__(
        self: _UncertainOperators[SpecificEntropy],
        other: Uncertain[SpecificEntropy] | SpecificEntropy,
    ) -> Uncertain[SpecificEntropy]: ...
    @overload
    def __sub__(
        self: _UncertainOperators[SpecificHeatCapacity],
        other: Uncertain[SpecificHeatCapacity] | SpecificHeatCapacity,
    ) -> Uncertain[SpecificHeatCapacity]: ...
    @overload
    def __sub__(
        self: _UncertainOperators[SpecificPower],
        other: Uncertain[SpecificPower] | SpecificPower,
    ) -> Uncertain[SpecificPower]: ...
    @overload
    def __sub__(
        self: _UncertainOperators[Stress], other: Uncertain[Stress] | Stress
    ) -> Uncertain[Stress]: ...
    @overload
    def __sub__(
        self: _UncertainOperators[SurfaceActivity],
        other: Uncertain[SurfaceActivity] | SurfaceActivity,
    ) -> Uncertain[SurfaceActivity]: ...
    @overload
    def __sub__(
        self: _UncertainOperators[SurfaceChargeDensity],
        other: Uncertain[SurfaceChargeDensity] | SurfaceChargeDensity,
    ) -> Uncertain[SurfaceChargeDensity]: ...
    @overload
    def __sub__(
        self: _UncertainOperators[SurfaceTension],
        other: Uncertain[SurfaceTension] | SurfaceTension,
    ) -> Uncertain[SurfaceTension]: ...
    @overload
    def __sub__(
        self: _UncertainOperators[TemperatureDelta],
        other: Uncertain[TemperatureDelta] | TemperatureDelta,
    ) -> Uncertain[TemperatureDelta]: ...
    @overload
    def __sub__(
        self: _UncertainOperators[TemperatureGradient],
        other: Uncertain[TemperatureGradient] | TemperatureGradient,
    ) -> Uncertain[TemperatureGradient]: ...
    @overload
    def __sub__(
        self: _UncertainOperators[ThermalConductance],
        other: Uncertain[ThermalConductance] | ThermalConductance,
    ) -> Uncertain[ThermalConductance]: ...
    @overload
    def __sub__(
        self: _UncertainOperators[ThermalConductivity],
        other: Uncertain[ThermalConductivity] | ThermalConductivity,
    ) -> Uncertain[ThermalConductivity]: ...
    @overload
    def __sub__(
        self: _UncertainOperators[ThermalResistance],
        other: Uncertain[ThermalResistance] | ThermalResistance,
    ) -> Uncertain[ThermalResistance]: ...
    @overload
    def __sub__(
        self: _UncertainOperators[Time], other: Uncertain[Time] | Time
    ) -> Uncertain[Time]: ...
    @overload
    def __sub__(
        self: _UncertainOperators[TimeCubed], other: Uncertain[TimeCubed] | TimeCubed
    ) -> Uncertain[TimeCubed]: ...
    @overload
    def __sub__(
        self: _UncertainOperators[TimeFourthPower],
        other: Uncertain[TimeFourthPower] | TimeFourthPower,
    ) -> Uncertain[TimeFourthPower]: ...
    @overload
    def __sub__(
        self: _UncertainOperators[TimeSquared],
        other: Uncertain[TimeSquared] | TimeSquared,
    ) -> Uncertain[TimeSquared]: ...
    @overload
    def __sub__(
        self: _UncertainOperators[Torque], other: Uncertain[Torque] | Torque
    ) -> Uncertain[Torque]: ...
    @overload
    def __sub__(
        self: _UncertainOperators[Velocity], other: Uncertain[Velocity] | Velocity
    ) -> Uncertain[Velocity]: ...
    @overload
    def __sub__(
        self: _UncertainOperators[VelocitySquared],
        other: Uncertain[VelocitySquared] | VelocitySquared,
    ) -> Uncertain[VelocitySquared]: ...
    @overload
    def __sub__(
        self: _UncertainOperators[Voltage], other: Uncertain[Voltage] | Voltage
    ) -> Uncertain[Voltage]: ...
    @overload
    def __sub__(
        self: _UncertainOperators[VoltageSquared],
        other: Uncertain[VoltageSquared] | VoltageSquared,
    ) -> Uncertain[VoltageSquared]: ...
    @overload
    def __sub__(
        self: _UncertainOperators[Volume], other: Uncertain[Volume] | Volume
    ) -> Uncertain[Volume]: ...
    @overload
    def __sub__(
        self: _UncertainOperators[VolumeChargeDensity],
        other: Uncertain[VolumeChargeDensity] | VolumeChargeDensity,
    ) -> Uncertain[VolumeChargeDensity]: ...
    @overload
    def __sub__(
        self: _UncertainOperators[VolumetricFlowRate],
        other: Uncertain[VolumetricFlowRate] | VolumetricFlowRate,
    ) -> Uncertain[VolumetricFlowRate]: ...
    @overload
    def __sub__(
        self: _UncertainOperators[LinearQuantity],
        other: Uncertain[LinearQuantity] | LinearQuantity,
    ) -> Uncertain[LinearQuantity]: ...
    @overload
    def __sub__(
        self: _UncertainOperators[Instant], other: Uncertain[Time] | Time
    ) -> Uncertain[Instant]: ...
    @overload
    def __sub__(
        self: _UncertainOperators[Instant], other: Uncertain[Instant] | Instant
    ) -> Uncertain[Time]: ...
    @overload
    def __sub__(
        self: _UncertainOperators[PowerLevel],
        other: Uncertain[LogarithmicRatio] | LogarithmicRatio,
    ) -> Uncertain[PowerLevel]: ...
    @overload
    def __sub__(
        self: _UncertainOperators[PowerLevel], other: Uncertain[PowerLevel] | PowerLevel
    ) -> Uncertain[LogarithmicRatio]: ...
    @overload
    def __sub__(
        self: _UncertainOperators[Temperature],
        other: Uncertain[TemperatureDelta] | TemperatureDelta,
    ) -> Uncertain[Temperature]: ...
    @overload
    def __sub__(
        self: _UncertainOperators[Temperature],
        other: Uncertain[Temperature] | Temperature,
    ) -> Uncertain[TemperatureDelta]: ...
    @overload
    def __sub__(
        self: _UncertainOperators[VoltageLevel],
        other: Uncertain[LogarithmicRatio] | LogarithmicRatio,
    ) -> Uncertain[VoltageLevel]: ...
    @overload
    def __sub__(
        self: _UncertainOperators[VoltageLevel],
        other: Uncertain[VoltageLevel] | VoltageLevel,
    ) -> Uncertain[LogarithmicRatio]: ...
    def __sub__(self, other: Any) -> Any:
        return self._operate("__sub__", other)

    @overload
    def __rsub__(
        self: _UncertainOperators[AbsorbedDose], other: AbsorbedDose
    ) -> Uncertain[AbsorbedDose]: ...
    @overload
    def __rsub__(
        self: _UncertainOperators[AbsorbedDoseRate], other: AbsorbedDoseRate
    ) -> Uncertain[AbsorbedDoseRate]: ...
    @overload
    def __rsub__(
        self: _UncertainOperators[Acceleration], other: Acceleration
    ) -> Uncertain[Acceleration]: ...
    @overload
    def __rsub__(
        self: _UncertainOperators[Activity], other: Activity
    ) -> Uncertain[Activity]: ...
    @overload
    def __rsub__(
        self: _UncertainOperators[ActivityConcentration], other: ActivityConcentration
    ) -> Uncertain[ActivityConcentration]: ...
    @overload
    def __rsub__(
        self: _UncertainOperators[AmountOfSubstance], other: AmountOfSubstance
    ) -> Uncertain[AmountOfSubstance]: ...
    @overload
    def __rsub__(
        self: _UncertainOperators[Angle], other: Angle
    ) -> Uncertain[Angle]: ...
    @overload
    def __rsub__(
        self: _UncertainOperators[AngularAcceleration], other: AngularAcceleration
    ) -> Uncertain[AngularAcceleration]: ...
    @overload
    def __rsub__(
        self: _UncertainOperators[AngularDisplacement], other: AngularDisplacement
    ) -> Uncertain[AngularDisplacement]: ...
    @overload
    def __rsub__(
        self: _UncertainOperators[AngularJerk], other: AngularJerk
    ) -> Uncertain[AngularJerk]: ...
    @overload
    def __rsub__(
        self: _UncertainOperators[AngularMomentum], other: AngularMomentum
    ) -> Uncertain[AngularMomentum]: ...
    @overload
    def __rsub__(
        self: _UncertainOperators[AngularVelocity], other: AngularVelocity
    ) -> Uncertain[AngularVelocity]: ...
    @overload
    def __rsub__(
        self: _UncertainOperators[AngularVelocitySquared], other: AngularVelocitySquared
    ) -> Uncertain[AngularVelocitySquared]: ...
    @overload
    def __rsub__(
        self: _UncertainOperators[ApparentPower], other: ApparentPower
    ) -> Uncertain[ApparentPower]: ...
    @overload
    def __rsub__(self: _UncertainOperators[Area], other: Area) -> Uncertain[Area]: ...
    @overload
    def __rsub__(
        self: _UncertainOperators[BaudRate], other: BaudRate
    ) -> Uncertain[BaudRate]: ...
    @overload
    def __rsub__(
        self: _UncertainOperators[Capacitance], other: Capacitance
    ) -> Uncertain[Capacitance]: ...
    @overload
    def __rsub__(
        self: _UncertainOperators[CatalyticActivity], other: CatalyticActivity
    ) -> Uncertain[CatalyticActivity]: ...
    @overload
    def __rsub__(
        self: _UncertainOperators[Charge], other: Charge
    ) -> Uncertain[Charge]: ...
    @overload
    def __rsub__(
        self: _UncertainOperators[Conductance], other: Conductance
    ) -> Uncertain[Conductance]: ...
    @overload
    def __rsub__(
        self: _UncertainOperators[Current], other: Current
    ) -> Uncertain[Current]: ...
    @overload
    def __rsub__(
        self: _UncertainOperators[CurrentDensity], other: CurrentDensity
    ) -> Uncertain[CurrentDensity]: ...
    @overload
    def __rsub__(
        self: _UncertainOperators[CurrentSquared], other: CurrentSquared
    ) -> Uncertain[CurrentSquared]: ...
    @overload
    def __rsub__(self: _UncertainOperators[Data], other: Data) -> Uncertain[Data]: ...
    @overload
    def __rsub__(
        self: _UncertainOperators[DataRate], other: DataRate
    ) -> Uncertain[DataRate]: ...
    @overload
    def __rsub__(
        self: _UncertainOperators[Density], other: Density
    ) -> Uncertain[Density]: ...
    @overload
    def __rsub__(
        self: _UncertainOperators[DynamicViscosity], other: DynamicViscosity
    ) -> Uncertain[DynamicViscosity]: ...
    @overload
    def __rsub__(
        self: _UncertainOperators[ElectricFieldStrength], other: ElectricFieldStrength
    ) -> Uncertain[ElectricFieldStrength]: ...
    @overload
    def __rsub__(
        self: _UncertainOperators[ElectricFieldStrengthSquared],
        other: ElectricFieldStrengthSquared,
    ) -> Uncertain[ElectricFieldStrengthSquared]: ...
    @overload
    def __rsub__(
        self: _UncertainOperators[ElectricFluxDensity], other: ElectricFluxDensity
    ) -> Uncertain[ElectricFluxDensity]: ...
    @overload
    def __rsub__(
        self: _UncertainOperators[ElectricalConductivity], other: ElectricalConductivity
    ) -> Uncertain[ElectricalConductivity]: ...
    @overload
    def __rsub__(
        self: _UncertainOperators[ElectricalResistivity], other: ElectricalResistivity
    ) -> Uncertain[ElectricalResistivity]: ...
    @overload
    def __rsub__(
        self: _UncertainOperators[Energy], other: Energy
    ) -> Uncertain[Energy]: ...
    @overload
    def __rsub__(
        self: _UncertainOperators[EnergyDensity], other: EnergyDensity
    ) -> Uncertain[EnergyDensity]: ...
    @overload
    def __rsub__(
        self: _UncertainOperators[EntitiesPerAmount], other: EntitiesPerAmount
    ) -> Uncertain[EntitiesPerAmount]: ...
    @overload
    def __rsub__(
        self: _UncertainOperators[Entropy], other: Entropy
    ) -> Uncertain[Entropy]: ...
    @overload
    def __rsub__(
        self: _UncertainOperators[EquivalentDose], other: EquivalentDose
    ) -> Uncertain[EquivalentDose]: ...
    @overload
    def __rsub__(
        self: _UncertainOperators[EquivalentDoseRate], other: EquivalentDoseRate
    ) -> Uncertain[EquivalentDoseRate]: ...
    @overload
    def __rsub__(
        self: _UncertainOperators[Exposure], other: Exposure
    ) -> Uncertain[Exposure]: ...
    @overload
    def __rsub__(
        self: _UncertainOperators[ExposureRate], other: ExposureRate
    ) -> Uncertain[ExposureRate]: ...
    @overload
    def __rsub__(
        self: _UncertainOperators[FirstMomentOfMass], other: FirstMomentOfMass
    ) -> Uncertain[FirstMomentOfMass]: ...
    @overload
    def __rsub__(
        self: _UncertainOperators[Fluence], other: Fluence
    ) -> Uncertain[Fluence]: ...
    @overload
    def __rsub__(
        self: _UncertainOperators[Force], other: Force
    ) -> Uncertain[Force]: ...
    @overload
    def __rsub__(
        self: _UncertainOperators[Frequency], other: Frequency
    ) -> Uncertain[Frequency]: ...
    @overload
    def __rsub__(
        self: _UncertainOperators[FrequencyDrift], other: FrequencyDrift
    ) -> Uncertain[FrequencyDrift]: ...
    @overload
    def __rsub__(
        self: _UncertainOperators[FrequencySquared], other: FrequencySquared
    ) -> Uncertain[FrequencySquared]: ...
    @overload
    def __rsub__(
        self: _UncertainOperators[FuelConsumption], other: FuelConsumption
    ) -> Uncertain[FuelConsumption]: ...
    @overload
    def __rsub__(
        self: _UncertainOperators[FuelEconomy], other: FuelEconomy
    ) -> Uncertain[FuelEconomy]: ...
    @overload
    def __rsub__(
        self: _UncertainOperators[HeatCapacity], other: HeatCapacity
    ) -> Uncertain[HeatCapacity]: ...
    @overload
    def __rsub__(
        self: _UncertainOperators[HeatFlux], other: HeatFlux
    ) -> Uncertain[HeatFlux]: ...
    @overload
    def __rsub__(
        self: _UncertainOperators[HeatingRate], other: HeatingRate
    ) -> Uncertain[HeatingRate]: ...
    @overload
    def __rsub__(
        self: _UncertainOperators[Illuminance], other: Illuminance
    ) -> Uncertain[Illuminance]: ...
    @overload
    def __rsub__(
        self: _UncertainOperators[Impedance], other: Impedance
    ) -> Uncertain[Impedance]: ...
    @overload
    def __rsub__(
        self: _UncertainOperators[Impulse], other: Impulse
    ) -> Uncertain[Impulse]: ...
    @overload
    def __rsub__(
        self: _UncertainOperators[Inductance], other: Inductance
    ) -> Uncertain[Inductance]: ...
    @overload
    def __rsub__(self: _UncertainOperators[Jerk], other: Jerk) -> Uncertain[Jerk]: ...
    @overload
    def __rsub__(
        self: _UncertainOperators[KinematicViscosity], other: KinematicViscosity
    ) -> Uncertain[KinematicViscosity]: ...
    @overload
    def __rsub__(
        self: _UncertainOperators[Length], other: Length
    ) -> Uncertain[Length]: ...
    @overload
    def __rsub__(
        self: _UncertainOperators[LengthTemperature], other: LengthTemperature
    ) -> Uncertain[LengthTemperature]: ...
    @overload
    def __rsub__(
        self: _UncertainOperators[LinearChargeDensity], other: LinearChargeDensity
    ) -> Uncertain[LinearChargeDensity]: ...
    @overload
    def __rsub__(
        self: _UncertainOperators[LogarithmicRatio], other: LogarithmicRatio
    ) -> Uncertain[LogarithmicRatio]: ...
    @overload
    def __rsub__(
        self: _UncertainOperators[Luminance], other: Luminance
    ) -> Uncertain[Luminance]: ...
    @overload
    def __rsub__(
        self: _UncertainOperators[LuminousEfficacy], other: LuminousEfficacy
    ) -> Uncertain[LuminousEfficacy]: ...
    @overload
    def __rsub__(
        self: _UncertainOperators[LuminousEnergy], other: LuminousEnergy
    ) -> Uncertain[LuminousEnergy]: ...
    @overload
    def __rsub__(
        self: _UncertainOperators[LuminousExposure], other: LuminousExposure
    ) -> Uncertain[LuminousExposure]: ...
    @overload
    def __rsub__(
        self: _UncertainOperators[LuminousFlux], other: LuminousFlux
    ) -> Uncertain[LuminousFlux]: ...
    @overload
    def __rsub__(
        self: _UncertainOperators[LuminousIntensity], other: LuminousIntensity
    ) -> Uncertain[LuminousIntensity]: ...
    @overload
    def __rsub__(
        self: _UncertainOperators[MagneticFieldStrength], other: MagneticFieldStrength
    ) -> Uncertain[MagneticFieldStrength]: ...
    @overload
    def __rsub__(
        self: _UncertainOperators[MagneticFlux], other: MagneticFlux
    ) -> Uncertain[MagneticFlux]: ...
    @overload
    def __rsub__(
        self: _UncertainOperators[MagneticFluxDensity], other: MagneticFluxDensity
    ) -> Uncertain[MagneticFluxDensity]: ...
    @overload
    def __rsub__(
        self: _UncertainOperators[Magnetization], other: Magnetization
    ) -> Uncertain[Magnetization]: ...
    @overload
    def __rsub__(self: _UncertainOperators[Mass], other: Mass) -> Uncertain[Mass]: ...
    @overload
    def __rsub__(
        self: _UncertainOperators[MassFlowRate], other: MassFlowRate
    ) -> Uncertain[MassFlowRate]: ...
    @overload
    def __rsub__(
        self: _UncertainOperators[Molality], other: Molality
    ) -> Uncertain[Molality]: ...
    @overload
    def __rsub__(
        self: _UncertainOperators[MolarCharge], other: MolarCharge
    ) -> Uncertain[MolarCharge]: ...
    @overload
    def __rsub__(
        self: _UncertainOperators[MolarConcentration], other: MolarConcentration
    ) -> Uncertain[MolarConcentration]: ...
    @overload
    def __rsub__(
        self: _UncertainOperators[MolarEnergy], other: MolarEnergy
    ) -> Uncertain[MolarEnergy]: ...
    @overload
    def __rsub__(
        self: _UncertainOperators[MolarEntropy], other: MolarEntropy
    ) -> Uncertain[MolarEntropy]: ...
    @overload
    def __rsub__(
        self: _UncertainOperators[MolarFlowRate], other: MolarFlowRate
    ) -> Uncertain[MolarFlowRate]: ...
    @overload
    def __rsub__(
        self: _UncertainOperators[MolarHeatCapacity], other: MolarHeatCapacity
    ) -> Uncertain[MolarHeatCapacity]: ...
    @overload
    def __rsub__(
        self: _UncertainOperators[MolarMass], other: MolarMass
    ) -> Uncertain[MolarMass]: ...
    @overload
    def __rsub__(
        self: _UncertainOperators[MolarVolume], other: MolarVolume
    ) -> Uncertain[MolarVolume]: ...
    @overload
    def __rsub__(
        self: _UncertainOperators[MomentOfInertia], other: MomentOfInertia
    ) -> Uncertain[MomentOfInertia]: ...
    @overload
    def __rsub__(
        self: _UncertainOperators[Momentum], other: Momentum
    ) -> Uncertain[Momentum]: ...
    @overload
    def __rsub__(
        self: _UncertainOperators[Permeability], other: Permeability
    ) -> Uncertain[Permeability]: ...
    @overload
    def __rsub__(
        self: _UncertainOperators[Permittivity], other: Permittivity
    ) -> Uncertain[Permittivity]: ...
    @overload
    def __rsub__(
        self: _UncertainOperators[Power], other: Power
    ) -> Uncertain[Power]: ...
    @overload
    def __rsub__(
        self: _UncertainOperators[Pressure], other: Pressure
    ) -> Uncertain[Pressure]: ...
    @overload
    def __rsub__(
        self: _UncertainOperators[Proportion], other: Proportion
    ) -> Uncertain[Proportion]: ...
    @overload
    def __rsub__(
        self: _UncertainOperators[Reactance], other: Reactance
    ) -> Uncertain[Reactance]: ...
    @overload
    def __rsub__(
        self: _UncertainOperators[ReactivePower], other: ReactivePower
    ) -> Uncertain[ReactivePower]: ...
    @overload
    def __rsub__(
        self: _UncertainOperators[ReciprocalArea], other: ReciprocalArea
    ) -> Uncertain[ReciprocalArea]: ...
    @overload
    def __rsub__(
        self: _UncertainOperators[ReciprocalTemperature], other: ReciprocalTemperature
    ) -> Uncertain[ReciprocalTemperature]: ...
    @overload
    def __rsub__(
        self: _UncertainOperators[Resistance], other: Resistance
    ) -> Uncertain[Resistance]: ...
    @overload
    def __rsub__(
        self: _UncertainOperators[ResistancePerLength], other: ResistancePerLength
    ) -> Uncertain[ResistancePerLength]: ...
    @overload
    def __rsub__(
        self: _UncertainOperators[SampleRate], other: SampleRate
    ) -> Uncertain[SampleRate]: ...
    @overload
    def __rsub__(
        self: _UncertainOperators[SamplingPeriod], other: SamplingPeriod
    ) -> Uncertain[SamplingPeriod]: ...
    @overload
    def __rsub__(self: _UncertainOperators[Snap], other: Snap) -> Uncertain[Snap]: ...
    @overload
    def __rsub__(
        self: _UncertainOperators[SolidAngle], other: SolidAngle
    ) -> Uncertain[SolidAngle]: ...
    @overload
    def __rsub__(
        self: _UncertainOperators[SpecificActivity], other: SpecificActivity
    ) -> Uncertain[SpecificActivity]: ...
    @overload
    def __rsub__(
        self: _UncertainOperators[SpecificCharge], other: SpecificCharge
    ) -> Uncertain[SpecificCharge]: ...
    @overload
    def __rsub__(
        self: _UncertainOperators[SpecificCurrent], other: SpecificCurrent
    ) -> Uncertain[SpecificCurrent]: ...
    @overload
    def __rsub__(
        self: _UncertainOperators[SpecificEnergy], other: SpecificEnergy
    ) -> Uncertain[SpecificEnergy]: ...
    @overload
    def __rsub__(
        self: _UncertainOperators[SpecificEntropy], other: SpecificEntropy
    ) -> Uncertain[SpecificEntropy]: ...
    @overload
    def __rsub__(
        self: _UncertainOperators[SpecificHeatCapacity], other: SpecificHeatCapacity
    ) -> Uncertain[SpecificHeatCapacity]: ...
    @overload
    def __rsub__(
        self: _UncertainOperators[SpecificPower], other: SpecificPower
    ) -> Uncertain[SpecificPower]: ...
    @overload
    def __rsub__(
        self: _UncertainOperators[Stress], other: Stress
    ) -> Uncertain[Stress]: ...
    @overload
    def __rsub__(
        self: _UncertainOperators[SurfaceActivity], other: SurfaceActivity
    ) -> Uncertain[SurfaceActivity]: ...
    @overload
    def __rsub__(
        self: _UncertainOperators[SurfaceChargeDensity], other: SurfaceChargeDensity
    ) -> Uncertain[SurfaceChargeDensity]: ...
    @overload
    def __rsub__(
        self: _UncertainOperators[SurfaceTension], other: SurfaceTension
    ) -> Uncertain[SurfaceTension]: ...
    @overload
    def __rsub__(
        self: _UncertainOperators[TemperatureDelta], other: TemperatureDelta
    ) -> Uncertain[TemperatureDelta]: ...
    @overload
    def __rsub__(
        self: _UncertainOperators[TemperatureGradient], other: TemperatureGradient
    ) -> Uncertain[TemperatureGradient]: ...
    @overload
    def __rsub__(
        self: _UncertainOperators[ThermalConductance], other: ThermalConductance
    ) -> Uncertain[ThermalConductance]: ...
    @overload
    def __rsub__(
        self: _UncertainOperators[ThermalConductivity], other: ThermalConductivity
    ) -> Uncertain[ThermalConductivity]: ...
    @overload
    def __rsub__(
        self: _UncertainOperators[ThermalResistance], other: ThermalResistance
    ) -> Uncertain[ThermalResistance]: ...
    @overload
    def __rsub__(self: _UncertainOperators[Time], other: Time) -> Uncertain[Time]: ...
    @overload
    def __rsub__(
        self: _UncertainOperators[TimeCubed], other: TimeCubed
    ) -> Uncertain[TimeCubed]: ...
    @overload
    def __rsub__(
        self: _UncertainOperators[TimeFourthPower], other: TimeFourthPower
    ) -> Uncertain[TimeFourthPower]: ...
    @overload
    def __rsub__(
        self: _UncertainOperators[TimeSquared], other: TimeSquared
    ) -> Uncertain[TimeSquared]: ...
    @overload
    def __rsub__(
        self: _UncertainOperators[Torque], other: Torque
    ) -> Uncertain[Torque]: ...
    @overload
    def __rsub__(
        self: _UncertainOperators[Velocity], other: Velocity
    ) -> Uncertain[Velocity]: ...
    @overload
    def __rsub__(
        self: _UncertainOperators[VelocitySquared], other: VelocitySquared
    ) -> Uncertain[VelocitySquared]: ...
    @overload
    def __rsub__(
        self: _UncertainOperators[Voltage], other: Voltage
    ) -> Uncertain[Voltage]: ...
    @overload
    def __rsub__(
        self: _UncertainOperators[VoltageSquared], other: VoltageSquared
    ) -> Uncertain[VoltageSquared]: ...
    @overload
    def __rsub__(
        self: _UncertainOperators[Volume], other: Volume
    ) -> Uncertain[Volume]: ...
    @overload
    def __rsub__(
        self: _UncertainOperators[VolumeChargeDensity], other: VolumeChargeDensity
    ) -> Uncertain[VolumeChargeDensity]: ...
    @overload
    def __rsub__(
        self: _UncertainOperators[VolumetricFlowRate], other: VolumetricFlowRate
    ) -> Uncertain[VolumetricFlowRate]: ...
    @overload
    def __rsub__(
        self: _UncertainOperators[LinearQuantity], other: LinearQuantity
    ) -> Uncertain[LinearQuantity]: ...
    @overload
    def __rsub__(
        self: _UncertainOperators[Time], other: Instant
    ) -> Uncertain[Instant]: ...
    @overload
    def __rsub__(
        self: _UncertainOperators[Instant], other: Instant
    ) -> Uncertain[Time]: ...
    @overload
    def __rsub__(
        self: _UncertainOperators[LogarithmicRatio], other: PowerLevel
    ) -> Uncertain[PowerLevel]: ...
    @overload
    def __rsub__(
        self: _UncertainOperators[PowerLevel], other: PowerLevel
    ) -> Uncertain[LogarithmicRatio]: ...
    @overload
    def __rsub__(
        self: _UncertainOperators[TemperatureDelta], other: Temperature
    ) -> Uncertain[Temperature]: ...
    @overload
    def __rsub__(
        self: _UncertainOperators[Temperature], other: Temperature
    ) -> Uncertain[TemperatureDelta]: ...
    @overload
    def __rsub__(
        self: _UncertainOperators[LogarithmicRatio], other: VoltageLevel
    ) -> Uncertain[VoltageLevel]: ...
    @overload
    def __rsub__(
        self: _UncertainOperators[VoltageLevel], other: VoltageLevel
    ) -> Uncertain[LogarithmicRatio]: ...
    def __rsub__(self, other: Any) -> Any:
        return self._operate("__rsub__", other)

    @overload
    def __neg__(self: _UncertainOperators[AbsorbedDose]) -> Uncertain[AbsorbedDose]: ...
    @overload
    def __neg__(
        self: _UncertainOperators[AbsorbedDoseRate],
    ) -> Uncertain[AbsorbedDoseRate]: ...
    @overload
    def __neg__(self: _UncertainOperators[Acceleration]) -> Uncertain[Acceleration]: ...
    @overload
    def __neg__(self: _UncertainOperators[Activity]) -> Uncertain[Activity]: ...
    @overload
    def __neg__(
        self: _UncertainOperators[ActivityConcentration],
    ) -> Uncertain[ActivityConcentration]: ...
    @overload
    def __neg__(
        self: _UncertainOperators[AmountOfSubstance],
    ) -> Uncertain[AmountOfSubstance]: ...
    @overload
    def __neg__(self: _UncertainOperators[Angle]) -> Uncertain[Angle]: ...
    @overload
    def __neg__(
        self: _UncertainOperators[AngularAcceleration],
    ) -> Uncertain[AngularAcceleration]: ...
    @overload
    def __neg__(
        self: _UncertainOperators[AngularDisplacement],
    ) -> Uncertain[AngularDisplacement]: ...
    @overload
    def __neg__(self: _UncertainOperators[AngularJerk]) -> Uncertain[AngularJerk]: ...
    @overload
    def __neg__(
        self: _UncertainOperators[AngularMomentum],
    ) -> Uncertain[AngularMomentum]: ...
    @overload
    def __neg__(
        self: _UncertainOperators[AngularVelocity],
    ) -> Uncertain[AngularVelocity]: ...
    @overload
    def __neg__(
        self: _UncertainOperators[AngularVelocitySquared],
    ) -> Uncertain[AngularVelocitySquared]: ...
    @overload
    def __neg__(
        self: _UncertainOperators[ApparentPower],
    ) -> Uncertain[ApparentPower]: ...
    @overload
    def __neg__(self: _UncertainOperators[Area]) -> Uncertain[Area]: ...
    @overload
    def __neg__(self: _UncertainOperators[BaudRate]) -> Uncertain[BaudRate]: ...
    @overload
    def __neg__(self: _UncertainOperators[Capacitance]) -> Uncertain[Capacitance]: ...
    @overload
    def __neg__(
        self: _UncertainOperators[CatalyticActivity],
    ) -> Uncertain[CatalyticActivity]: ...
    @overload
    def __neg__(self: _UncertainOperators[Charge]) -> Uncertain[Charge]: ...
    @overload
    def __neg__(self: _UncertainOperators[Conductance]) -> Uncertain[Conductance]: ...
    @overload
    def __neg__(self: _UncertainOperators[Current]) -> Uncertain[Current]: ...
    @overload
    def __neg__(
        self: _UncertainOperators[CurrentDensity],
    ) -> Uncertain[CurrentDensity]: ...
    @overload
    def __neg__(
        self: _UncertainOperators[CurrentSquared],
    ) -> Uncertain[CurrentSquared]: ...
    @overload
    def __neg__(self: _UncertainOperators[Data]) -> Uncertain[Data]: ...
    @overload
    def __neg__(self: _UncertainOperators[DataRate]) -> Uncertain[DataRate]: ...
    @overload
    def __neg__(self: _UncertainOperators[Density]) -> Uncertain[Density]: ...
    @overload
    def __neg__(
        self: _UncertainOperators[DynamicViscosity],
    ) -> Uncertain[DynamicViscosity]: ...
    @overload
    def __neg__(
        self: _UncertainOperators[ElectricFieldStrength],
    ) -> Uncertain[ElectricFieldStrength]: ...
    @overload
    def __neg__(
        self: _UncertainOperators[ElectricFieldStrengthSquared],
    ) -> Uncertain[ElectricFieldStrengthSquared]: ...
    @overload
    def __neg__(
        self: _UncertainOperators[ElectricFluxDensity],
    ) -> Uncertain[ElectricFluxDensity]: ...
    @overload
    def __neg__(
        self: _UncertainOperators[ElectricalConductivity],
    ) -> Uncertain[ElectricalConductivity]: ...
    @overload
    def __neg__(
        self: _UncertainOperators[ElectricalResistivity],
    ) -> Uncertain[ElectricalResistivity]: ...
    @overload
    def __neg__(self: _UncertainOperators[Energy]) -> Uncertain[Energy]: ...
    @overload
    def __neg__(
        self: _UncertainOperators[EnergyDensity],
    ) -> Uncertain[EnergyDensity]: ...
    @overload
    def __neg__(
        self: _UncertainOperators[EntitiesPerAmount],
    ) -> Uncertain[EntitiesPerAmount]: ...
    @overload
    def __neg__(self: _UncertainOperators[Entropy]) -> Uncertain[Entropy]: ...
    @overload
    def __neg__(
        self: _UncertainOperators[EquivalentDose],
    ) -> Uncertain[EquivalentDose]: ...
    @overload
    def __neg__(
        self: _UncertainOperators[EquivalentDoseRate],
    ) -> Uncertain[EquivalentDoseRate]: ...
    @overload
    def __neg__(self: _UncertainOperators[Exposure]) -> Uncertain[Exposure]: ...
    @overload
    def __neg__(self: _UncertainOperators[ExposureRate]) -> Uncertain[ExposureRate]: ...
    @overload
    def __neg__(
        self: _UncertainOperators[FirstMomentOfMass],
    ) -> Uncertain[FirstMomentOfMass]: ...
    @overload
    def __neg__(self: _UncertainOperators[Fluence]) -> Uncertain[Fluence]: ...
    @overload
    def __neg__(self: _UncertainOperators[Force]) -> Uncertain[Force]: ...
    @overload
    def __neg__(self: _UncertainOperators[Frequency]) -> Uncertain[Frequency]: ...
    @overload
    def __neg__(
        self: _UncertainOperators[FrequencyDrift],
    ) -> Uncertain[FrequencyDrift]: ...
    @overload
    def __neg__(
        self: _UncertainOperators[FrequencySquared],
    ) -> Uncertain[FrequencySquared]: ...
    @overload
    def __neg__(
        self: _UncertainOperators[FuelConsumption],
    ) -> Uncertain[FuelConsumption]: ...
    @overload
    def __neg__(self: _UncertainOperators[FuelEconomy]) -> Uncertain[FuelEconomy]: ...
    @overload
    def __neg__(self: _UncertainOperators[HeatCapacity]) -> Uncertain[HeatCapacity]: ...
    @overload
    def __neg__(self: _UncertainOperators[HeatFlux]) -> Uncertain[HeatFlux]: ...
    @overload
    def __neg__(self: _UncertainOperators[HeatingRate]) -> Uncertain[HeatingRate]: ...
    @overload
    def __neg__(self: _UncertainOperators[Illuminance]) -> Uncertain[Illuminance]: ...
    @overload
    def __neg__(self: _UncertainOperators[Impedance]) -> Uncertain[Impedance]: ...
    @overload
    def __neg__(self: _UncertainOperators[Impulse]) -> Uncertain[Impulse]: ...
    @overload
    def __neg__(self: _UncertainOperators[Inductance]) -> Uncertain[Inductance]: ...
    @overload
    def __neg__(self: _UncertainOperators[Jerk]) -> Uncertain[Jerk]: ...
    @overload
    def __neg__(
        self: _UncertainOperators[KinematicViscosity],
    ) -> Uncertain[KinematicViscosity]: ...
    @overload
    def __neg__(self: _UncertainOperators[Length]) -> Uncertain[Length]: ...
    @overload
    def __neg__(
        self: _UncertainOperators[LengthTemperature],
    ) -> Uncertain[LengthTemperature]: ...
    @overload
    def __neg__(
        self: _UncertainOperators[LinearChargeDensity],
    ) -> Uncertain[LinearChargeDensity]: ...
    @overload
    def __neg__(
        self: _UncertainOperators[LogarithmicRatio],
    ) -> Uncertain[LogarithmicRatio]: ...
    @overload
    def __neg__(self: _UncertainOperators[Luminance]) -> Uncertain[Luminance]: ...
    @overload
    def __neg__(
        self: _UncertainOperators[LuminousEfficacy],
    ) -> Uncertain[LuminousEfficacy]: ...
    @overload
    def __neg__(
        self: _UncertainOperators[LuminousEnergy],
    ) -> Uncertain[LuminousEnergy]: ...
    @overload
    def __neg__(
        self: _UncertainOperators[LuminousExposure],
    ) -> Uncertain[LuminousExposure]: ...
    @overload
    def __neg__(self: _UncertainOperators[LuminousFlux]) -> Uncertain[LuminousFlux]: ...
    @overload
    def __neg__(
        self: _UncertainOperators[LuminousIntensity],
    ) -> Uncertain[LuminousIntensity]: ...
    @overload
    def __neg__(
        self: _UncertainOperators[MagneticFieldStrength],
    ) -> Uncertain[MagneticFieldStrength]: ...
    @overload
    def __neg__(self: _UncertainOperators[MagneticFlux]) -> Uncertain[MagneticFlux]: ...
    @overload
    def __neg__(
        self: _UncertainOperators[MagneticFluxDensity],
    ) -> Uncertain[MagneticFluxDensity]: ...
    @overload
    def __neg__(
        self: _UncertainOperators[Magnetization],
    ) -> Uncertain[Magnetization]: ...
    @overload
    def __neg__(self: _UncertainOperators[Mass]) -> Uncertain[Mass]: ...
    @overload
    def __neg__(self: _UncertainOperators[MassFlowRate]) -> Uncertain[MassFlowRate]: ...
    @overload
    def __neg__(self: _UncertainOperators[Molality]) -> Uncertain[Molality]: ...
    @overload
    def __neg__(self: _UncertainOperators[MolarCharge]) -> Uncertain[MolarCharge]: ...
    @overload
    def __neg__(
        self: _UncertainOperators[MolarConcentration],
    ) -> Uncertain[MolarConcentration]: ...
    @overload
    def __neg__(self: _UncertainOperators[MolarEnergy]) -> Uncertain[MolarEnergy]: ...
    @overload
    def __neg__(self: _UncertainOperators[MolarEntropy]) -> Uncertain[MolarEntropy]: ...
    @overload
    def __neg__(
        self: _UncertainOperators[MolarFlowRate],
    ) -> Uncertain[MolarFlowRate]: ...
    @overload
    def __neg__(
        self: _UncertainOperators[MolarHeatCapacity],
    ) -> Uncertain[MolarHeatCapacity]: ...
    @overload
    def __neg__(self: _UncertainOperators[MolarMass]) -> Uncertain[MolarMass]: ...
    @overload
    def __neg__(self: _UncertainOperators[MolarVolume]) -> Uncertain[MolarVolume]: ...
    @overload
    def __neg__(
        self: _UncertainOperators[MomentOfInertia],
    ) -> Uncertain[MomentOfInertia]: ...
    @overload
    def __neg__(self: _UncertainOperators[Momentum]) -> Uncertain[Momentum]: ...
    @overload
    def __neg__(self: _UncertainOperators[Permeability]) -> Uncertain[Permeability]: ...
    @overload
    def __neg__(self: _UncertainOperators[Permittivity]) -> Uncertain[Permittivity]: ...
    @overload
    def __neg__(self: _UncertainOperators[Power]) -> Uncertain[Power]: ...
    @overload
    def __neg__(self: _UncertainOperators[Pressure]) -> Uncertain[Pressure]: ...
    @overload
    def __neg__(self: _UncertainOperators[Proportion]) -> Uncertain[Proportion]: ...
    @overload
    def __neg__(self: _UncertainOperators[Reactance]) -> Uncertain[Reactance]: ...
    @overload
    def __neg__(
        self: _UncertainOperators[ReactivePower],
    ) -> Uncertain[ReactivePower]: ...
    @overload
    def __neg__(
        self: _UncertainOperators[ReciprocalArea],
    ) -> Uncertain[ReciprocalArea]: ...
    @overload
    def __neg__(
        self: _UncertainOperators[ReciprocalTemperature],
    ) -> Uncertain[ReciprocalTemperature]: ...
    @overload
    def __neg__(self: _UncertainOperators[Resistance]) -> Uncertain[Resistance]: ...
    @overload
    def __neg__(
        self: _UncertainOperators[ResistancePerLength],
    ) -> Uncertain[ResistancePerLength]: ...
    @overload
    def __neg__(self: _UncertainOperators[SampleRate]) -> Uncertain[SampleRate]: ...
    @overload
    def __neg__(
        self: _UncertainOperators[SamplingPeriod],
    ) -> Uncertain[SamplingPeriod]: ...
    @overload
    def __neg__(self: _UncertainOperators[Snap]) -> Uncertain[Snap]: ...
    @overload
    def __neg__(self: _UncertainOperators[SolidAngle]) -> Uncertain[SolidAngle]: ...
    @overload
    def __neg__(
        self: _UncertainOperators[SpecificActivity],
    ) -> Uncertain[SpecificActivity]: ...
    @overload
    def __neg__(
        self: _UncertainOperators[SpecificCharge],
    ) -> Uncertain[SpecificCharge]: ...
    @overload
    def __neg__(
        self: _UncertainOperators[SpecificCurrent],
    ) -> Uncertain[SpecificCurrent]: ...
    @overload
    def __neg__(
        self: _UncertainOperators[SpecificEnergy],
    ) -> Uncertain[SpecificEnergy]: ...
    @overload
    def __neg__(
        self: _UncertainOperators[SpecificEntropy],
    ) -> Uncertain[SpecificEntropy]: ...
    @overload
    def __neg__(
        self: _UncertainOperators[SpecificHeatCapacity],
    ) -> Uncertain[SpecificHeatCapacity]: ...
    @overload
    def __neg__(
        self: _UncertainOperators[SpecificPower],
    ) -> Uncertain[SpecificPower]: ...
    @overload
    def __neg__(self: _UncertainOperators[Stress]) -> Uncertain[Stress]: ...
    @overload
    def __neg__(
        self: _UncertainOperators[SurfaceActivity],
    ) -> Uncertain[SurfaceActivity]: ...
    @overload
    def __neg__(
        self: _UncertainOperators[SurfaceChargeDensity],
    ) -> Uncertain[SurfaceChargeDensity]: ...
    @overload
    def __neg__(
        self: _UncertainOperators[SurfaceTension],
    ) -> Uncertain[SurfaceTension]: ...
    @overload
    def __neg__(
        self: _UncertainOperators[TemperatureDelta],
    ) -> Uncertain[TemperatureDelta]: ...
    @overload
    def __neg__(
        self: _UncertainOperators[TemperatureGradient],
    ) -> Uncertain[TemperatureGradient]: ...
    @overload
    def __neg__(
        self: _UncertainOperators[ThermalConductance],
    ) -> Uncertain[ThermalConductance]: ...
    @overload
    def __neg__(
        self: _UncertainOperators[ThermalConductivity],
    ) -> Uncertain[ThermalConductivity]: ...
    @overload
    def __neg__(
        self: _UncertainOperators[ThermalResistance],
    ) -> Uncertain[ThermalResistance]: ...
    @overload
    def __neg__(self: _UncertainOperators[Time]) -> Uncertain[Time]: ...
    @overload
    def __neg__(self: _UncertainOperators[TimeCubed]) -> Uncertain[TimeCubed]: ...
    @overload
    def __neg__(
        self: _UncertainOperators[TimeFourthPower],
    ) -> Uncertain[TimeFourthPower]: ...
    @overload
    def __neg__(self: _UncertainOperators[TimeSquared]) -> Uncertain[TimeSquared]: ...
    @overload
    def __neg__(self: _UncertainOperators[Torque]) -> Uncertain[Torque]: ...
    @overload
    def __neg__(self: _UncertainOperators[Velocity]) -> Uncertain[Velocity]: ...
    @overload
    def __neg__(
        self: _UncertainOperators[VelocitySquared],
    ) -> Uncertain[VelocitySquared]: ...
    @overload
    def __neg__(self: _UncertainOperators[Voltage]) -> Uncertain[Voltage]: ...
    @overload
    def __neg__(
        self: _UncertainOperators[VoltageSquared],
    ) -> Uncertain[VoltageSquared]: ...
    @overload
    def __neg__(self: _UncertainOperators[Volume]) -> Uncertain[Volume]: ...
    @overload
    def __neg__(
        self: _UncertainOperators[VolumeChargeDensity],
    ) -> Uncertain[VolumeChargeDensity]: ...
    @overload
    def __neg__(
        self: _UncertainOperators[VolumetricFlowRate],
    ) -> Uncertain[VolumetricFlowRate]: ...
    @overload
    def __neg__(
        self: _UncertainOperators[LinearQuantity],
    ) -> Uncertain[LinearQuantity]: ...
    def __neg__(self) -> Any:
        return self._operate("__neg__", None)

    @overload
    def __mul__(
        self: _UncertainOperators[AbsorbedDose],
        other: Uncertain[Proportion] | Proportion,
    ) -> Uncertain[AbsorbedDose]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[AbsorbedDoseRate],
        other: Uncertain[Proportion] | Proportion,
    ) -> Uncertain[AbsorbedDoseRate]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[AbsorbedDoseRate], other: Uncertain[Time] | Time
    ) -> Uncertain[AbsorbedDose]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Acceleration],
        other: Uncertain[DynamicViscosity] | DynamicViscosity,
    ) -> Uncertain[HeatFlux]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Acceleration],
        other: Uncertain[FirstMomentOfMass] | FirstMomentOfMass,
    ) -> Uncertain[Energy]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Acceleration], other: Uncertain[Frequency] | Frequency
    ) -> Uncertain[Jerk]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Acceleration],
        other: Uncertain[FrequencySquared] | FrequencySquared,
    ) -> Uncertain[Snap]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Acceleration], other: Uncertain[Impulse] | Impulse
    ) -> Uncertain[Power]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Acceleration], other: Uncertain[Length] | Length
    ) -> Uncertain[SpecificEnergy]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Acceleration], other: Uncertain[Mass] | Mass
    ) -> Uncertain[Force]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Acceleration], other: Uncertain[Momentum] | Momentum
    ) -> Uncertain[Power]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Acceleration],
        other: Uncertain[Proportion] | Proportion,
    ) -> Uncertain[Acceleration]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Acceleration], other: Uncertain[Time] | Time
    ) -> Uncertain[Velocity]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Acceleration],
        other: Uncertain[TimeSquared] | TimeSquared,
    ) -> Uncertain[Length]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Acceleration], other: Uncertain[Velocity] | Velocity
    ) -> Uncertain[SpecificPower]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Activity], other: Uncertain[Proportion] | Proportion
    ) -> Uncertain[Activity]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[ActivityConcentration],
        other: Uncertain[Length] | Length,
    ) -> Uncertain[SurfaceActivity]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[ActivityConcentration],
        other: Uncertain[Proportion] | Proportion,
    ) -> Uncertain[ActivityConcentration]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[ActivityConcentration],
        other: Uncertain[Volume] | Volume,
    ) -> Uncertain[Activity]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[ActivityConcentration],
        other: Uncertain[VolumetricFlowRate] | VolumetricFlowRate,
    ) -> Uncertain[FrequencySquared]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[AmountOfSubstance],
        other: Uncertain[Frequency] | Frequency,
    ) -> Uncertain[MolarFlowRate]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[AmountOfSubstance],
        other: Uncertain[MolarCharge] | MolarCharge,
    ) -> Uncertain[Charge]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[AmountOfSubstance],
        other: Uncertain[MolarEnergy] | MolarEnergy,
    ) -> Uncertain[Energy]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[AmountOfSubstance],
        other: Uncertain[MolarEntropy] | MolarEntropy,
    ) -> Uncertain[Entropy]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[AmountOfSubstance],
        other: Uncertain[MolarHeatCapacity] | MolarHeatCapacity,
    ) -> Uncertain[HeatCapacity]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[AmountOfSubstance],
        other: Uncertain[MolarMass] | MolarMass,
    ) -> Uncertain[Mass]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[AmountOfSubstance],
        other: Uncertain[MolarVolume] | MolarVolume,
    ) -> Uncertain[Volume]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[AmountOfSubstance],
        other: Uncertain[Proportion] | Proportion,
    ) -> Uncertain[AmountOfSubstance]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[AngularAcceleration],
        other: Uncertain[AngularDisplacement] | AngularDisplacement,
    ) -> Uncertain[AngularVelocitySquared]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[AngularAcceleration],
        other: Uncertain[AngularMomentum] | AngularMomentum,
    ) -> Uncertain[Power]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[AngularAcceleration],
        other: Uncertain[Frequency] | Frequency,
    ) -> Uncertain[AngularJerk]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[AngularAcceleration],
        other: Uncertain[Length] | Length,
    ) -> Uncertain[Acceleration]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[AngularAcceleration],
        other: Uncertain[MomentOfInertia] | MomentOfInertia,
    ) -> Uncertain[Torque]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[AngularAcceleration],
        other: Uncertain[Proportion] | Proportion,
    ) -> Uncertain[AngularAcceleration]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[AngularAcceleration], other: Uncertain[Time] | Time
    ) -> Uncertain[AngularVelocity]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[AngularAcceleration],
        other: Uncertain[TimeSquared] | TimeSquared,
    ) -> Uncertain[AngularDisplacement]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[AngularDisplacement],
        other: Uncertain[AngularAcceleration] | AngularAcceleration,
    ) -> Uncertain[AngularVelocitySquared]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[AngularDisplacement],
        other: Uncertain[Frequency] | Frequency,
    ) -> Uncertain[AngularVelocity]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[AngularDisplacement],
        other: Uncertain[FrequencySquared] | FrequencySquared,
    ) -> Uncertain[AngularAcceleration]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[AngularDisplacement],
        other: Uncertain[Length] | Length,
    ) -> Uncertain[Length]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[AngularDisplacement],
        other: Uncertain[Proportion] | Proportion,
    ) -> Uncertain[AngularDisplacement]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[AngularDisplacement],
        other: Uncertain[Torque] | Torque,
    ) -> Uncertain[Energy]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[AngularJerk], other: Uncertain[Length] | Length
    ) -> Uncertain[Jerk]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[AngularJerk],
        other: Uncertain[Proportion] | Proportion,
    ) -> Uncertain[AngularJerk]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[AngularJerk], other: Uncertain[Time] | Time
    ) -> Uncertain[AngularAcceleration]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[AngularJerk], other: Uncertain[TimeCubed] | TimeCubed
    ) -> Uncertain[AngularDisplacement]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[AngularJerk],
        other: Uncertain[TimeSquared] | TimeSquared,
    ) -> Uncertain[AngularVelocity]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[AngularMomentum],
        other: Uncertain[AngularAcceleration] | AngularAcceleration,
    ) -> Uncertain[Power]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[AngularMomentum],
        other: Uncertain[AngularVelocity] | AngularVelocity,
    ) -> Uncertain[Energy]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[AngularMomentum],
        other: Uncertain[Frequency] | Frequency,
    ) -> Uncertain[Torque]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[AngularMomentum],
        other: Uncertain[Proportion] | Proportion,
    ) -> Uncertain[AngularMomentum]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[AngularVelocity],
        other: Uncertain[AngularMomentum] | AngularMomentum,
    ) -> Uncertain[Energy]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[AngularVelocity],
        other: Uncertain[AngularVelocity] | AngularVelocity,
    ) -> Uncertain[AngularVelocitySquared]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[AngularVelocity],
        other: Uncertain[FirstMomentOfMass] | FirstMomentOfMass,
    ) -> Uncertain[Momentum]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[AngularVelocity],
        other: Uncertain[Frequency] | Frequency,
    ) -> Uncertain[AngularAcceleration]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[AngularVelocity],
        other: Uncertain[FrequencySquared] | FrequencySquared,
    ) -> Uncertain[AngularJerk]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[AngularVelocity], other: Uncertain[Length] | Length
    ) -> Uncertain[Velocity]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[AngularVelocity],
        other: Uncertain[MomentOfInertia] | MomentOfInertia,
    ) -> Uncertain[AngularMomentum]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[AngularVelocity],
        other: Uncertain[Momentum] | Momentum,
    ) -> Uncertain[Force]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[AngularVelocity],
        other: Uncertain[Proportion] | Proportion,
    ) -> Uncertain[AngularVelocity]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[AngularVelocity], other: Uncertain[Time] | Time
    ) -> Uncertain[AngularDisplacement]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[AngularVelocity], other: Uncertain[Torque] | Torque
    ) -> Uncertain[Power]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[AngularVelocity],
        other: Uncertain[Velocity] | Velocity,
    ) -> Uncertain[Acceleration]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[AngularVelocitySquared],
        other: Uncertain[Length] | Length,
    ) -> Uncertain[Acceleration]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[AngularVelocitySquared],
        other: Uncertain[MomentOfInertia] | MomentOfInertia,
    ) -> Uncertain[Energy]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[AngularVelocitySquared],
        other: Uncertain[Proportion] | Proportion,
    ) -> Uncertain[AngularVelocitySquared]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[ApparentPower],
        other: Uncertain[Proportion] | Proportion,
    ) -> Uncertain[ApparentPower]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Area],
        other: Uncertain[CurrentDensity] | CurrentDensity,
    ) -> Uncertain[Current]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Area],
        other: Uncertain[ElectricFieldStrengthSquared] | ElectricFieldStrengthSquared,
    ) -> Uncertain[VoltageSquared]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Area],
        other: Uncertain[ElectricFluxDensity] | ElectricFluxDensity,
    ) -> Uncertain[Charge]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Area], other: Uncertain[EnergyDensity] | EnergyDensity
    ) -> Uncertain[Force]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Area], other: Uncertain[Fluence] | Fluence
    ) -> Uncertain[Energy]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Area], other: Uncertain[Frequency] | Frequency
    ) -> Uncertain[KinematicViscosity]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Area], other: Uncertain[HeatFlux] | HeatFlux
    ) -> Uncertain[Power]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Area], other: Uncertain[Illuminance] | Illuminance
    ) -> Uncertain[LuminousFlux]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Area], other: Uncertain[Length] | Length
    ) -> Uncertain[Volume]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Area], other: Uncertain[Luminance] | Luminance
    ) -> Uncertain[LuminousIntensity]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Area],
        other: Uncertain[LuminousExposure] | LuminousExposure,
    ) -> Uncertain[LuminousEnergy]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Area],
        other: Uncertain[MagneticFluxDensity] | MagneticFluxDensity,
    ) -> Uncertain[MagneticFlux]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Area], other: Uncertain[Mass] | Mass
    ) -> Uncertain[MomentOfInertia]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Area], other: Uncertain[Pressure] | Pressure
    ) -> Uncertain[Force]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Area], other: Uncertain[Proportion] | Proportion
    ) -> Uncertain[Area]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Area],
        other: Uncertain[ResistancePerLength] | ResistancePerLength,
    ) -> Uncertain[ElectricalResistivity]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Area],
        other: Uncertain[SurfaceActivity] | SurfaceActivity,
    ) -> Uncertain[Activity]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Area],
        other: Uncertain[SurfaceChargeDensity] | SurfaceChargeDensity,
    ) -> Uncertain[Charge]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Area],
        other: Uncertain[SurfaceTension] | SurfaceTension,
    ) -> Uncertain[Energy]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Area],
        other: Uncertain[TemperatureGradient] | TemperatureGradient,
    ) -> Uncertain[LengthTemperature]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Area], other: Uncertain[Velocity] | Velocity
    ) -> Uncertain[VolumetricFlowRate]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Area],
        other: Uncertain[VolumeChargeDensity] | VolumeChargeDensity,
    ) -> Uncertain[LinearChargeDensity]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[BaudRate], other: Uncertain[Proportion] | Proportion
    ) -> Uncertain[BaudRate]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Capacitance],
        other: Uncertain[ElectricFieldStrength] | ElectricFieldStrength,
    ) -> Uncertain[LinearChargeDensity]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Capacitance],
        other: Uncertain[ElectricFieldStrengthSquared] | ElectricFieldStrengthSquared,
    ) -> Uncertain[SurfaceTension]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Capacitance], other: Uncertain[Frequency] | Frequency
    ) -> Uncertain[Conductance]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Capacitance],
        other: Uncertain[Inductance] | Inductance,
    ) -> Uncertain[TimeSquared]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Capacitance],
        other: Uncertain[Proportion] | Proportion,
    ) -> Uncertain[Capacitance]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Capacitance],
        other: Uncertain[Resistance] | Resistance,
    ) -> Uncertain[Time]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Capacitance], other: Uncertain[Voltage] | Voltage
    ) -> Uncertain[Charge]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Capacitance],
        other: Uncertain[VoltageSquared] | VoltageSquared,
    ) -> Uncertain[Energy]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[CatalyticActivity],
        other: Uncertain[Proportion] | Proportion,
    ) -> Uncertain[CatalyticActivity]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Charge],
        other: Uncertain[ElectricFieldStrength] | ElectricFieldStrength,
    ) -> Uncertain[Force]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Charge],
        other: Uncertain[EntitiesPerAmount] | EntitiesPerAmount,
    ) -> Uncertain[MolarCharge]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Charge], other: Uncertain[Frequency] | Frequency
    ) -> Uncertain[Current]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Charge],
        other: Uncertain[MagneticFluxDensity] | MagneticFluxDensity,
    ) -> Uncertain[MassFlowRate]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Charge], other: Uncertain[Proportion] | Proportion
    ) -> Uncertain[Charge]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Charge],
        other: Uncertain[ReciprocalArea] | ReciprocalArea,
    ) -> Uncertain[SurfaceChargeDensity]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Charge], other: Uncertain[Resistance] | Resistance
    ) -> Uncertain[MagneticFlux]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Charge],
        other: Uncertain[SpecificActivity] | SpecificActivity,
    ) -> Uncertain[SpecificCurrent]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Charge],
        other: Uncertain[SurfaceActivity] | SurfaceActivity,
    ) -> Uncertain[CurrentDensity]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Charge], other: Uncertain[Voltage] | Voltage
    ) -> Uncertain[Energy]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Conductance],
        other: Uncertain[ElectricFieldStrength] | ElectricFieldStrength,
    ) -> Uncertain[MagneticFieldStrength]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Conductance],
        other: Uncertain[ElectricFieldStrengthSquared] | ElectricFieldStrengthSquared,
    ) -> Uncertain[HeatFlux]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Conductance],
        other: Uncertain[ElectricalResistivity] | ElectricalResistivity,
    ) -> Uncertain[Length]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Conductance],
        other: Uncertain[Inductance] | Inductance,
    ) -> Uncertain[Time]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Conductance],
        other: Uncertain[MagneticFlux] | MagneticFlux,
    ) -> Uncertain[Charge]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Conductance],
        other: Uncertain[MagneticFluxDensity] | MagneticFluxDensity,
    ) -> Uncertain[SurfaceChargeDensity]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Conductance], other: Uncertain[Power] | Power
    ) -> Uncertain[CurrentSquared]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Conductance],
        other: Uncertain[Proportion] | Proportion,
    ) -> Uncertain[Conductance]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Conductance], other: Uncertain[Time] | Time
    ) -> Uncertain[Capacitance]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Conductance], other: Uncertain[Voltage] | Voltage
    ) -> Uncertain[Current]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Conductance],
        other: Uncertain[VoltageSquared] | VoltageSquared,
    ) -> Uncertain[Power]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Current], other: Uncertain[Current] | Current
    ) -> Uncertain[CurrentSquared]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Current], other: Uncertain[Inductance] | Inductance
    ) -> Uncertain[MagneticFlux]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Current],
        other: Uncertain[MagneticFlux] | MagneticFlux,
    ) -> Uncertain[Energy]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Current],
        other: Uncertain[MagneticFluxDensity] | MagneticFluxDensity,
    ) -> Uncertain[SurfaceTension]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Current], other: Uncertain[Proportion] | Proportion
    ) -> Uncertain[Current]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Current],
        other: Uncertain[ReciprocalArea] | ReciprocalArea,
    ) -> Uncertain[CurrentDensity]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Current], other: Uncertain[Resistance] | Resistance
    ) -> Uncertain[Voltage]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Current],
        other: Uncertain[ResistancePerLength] | ResistancePerLength,
    ) -> Uncertain[ElectricFieldStrength]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Current], other: Uncertain[Time] | Time
    ) -> Uncertain[Charge]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Current], other: Uncertain[Voltage] | Voltage
    ) -> Uncertain[Power]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[CurrentDensity], other: Uncertain[Area] | Area
    ) -> Uncertain[Current]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[CurrentDensity],
        other: Uncertain[ElectricalResistivity] | ElectricalResistivity,
    ) -> Uncertain[ElectricFieldStrength]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[CurrentDensity],
        other: Uncertain[Inductance] | Inductance,
    ) -> Uncertain[MagneticFluxDensity]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[CurrentDensity], other: Uncertain[Length] | Length
    ) -> Uncertain[MagneticFieldStrength]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[CurrentDensity],
        other: Uncertain[MagneticFlux] | MagneticFlux,
    ) -> Uncertain[SurfaceTension]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[CurrentDensity],
        other: Uncertain[Proportion] | Proportion,
    ) -> Uncertain[CurrentDensity]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[CurrentDensity], other: Uncertain[Time] | Time
    ) -> Uncertain[SurfaceChargeDensity]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[CurrentDensity], other: Uncertain[Voltage] | Voltage
    ) -> Uncertain[HeatFlux]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[CurrentSquared],
        other: Uncertain[Inductance] | Inductance,
    ) -> Uncertain[Energy]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[CurrentSquared],
        other: Uncertain[Permeability] | Permeability,
    ) -> Uncertain[Force]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[CurrentSquared],
        other: Uncertain[Proportion] | Proportion,
    ) -> Uncertain[CurrentSquared]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[CurrentSquared],
        other: Uncertain[Resistance] | Resistance,
    ) -> Uncertain[Power]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Data], other: Uncertain[Frequency] | Frequency
    ) -> Uncertain[DataRate]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Data], other: Uncertain[Proportion] | Proportion
    ) -> Uncertain[Data]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[DataRate], other: Uncertain[Proportion] | Proportion
    ) -> Uncertain[DataRate]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[DataRate], other: Uncertain[Time] | Time
    ) -> Uncertain[Data]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Density],
        other: Uncertain[KinematicViscosity] | KinematicViscosity,
    ) -> Uncertain[DynamicViscosity]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Density], other: Uncertain[Molality] | Molality
    ) -> Uncertain[MolarConcentration]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Density], other: Uncertain[MolarVolume] | MolarVolume
    ) -> Uncertain[MolarMass]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Density], other: Uncertain[Proportion] | Proportion
    ) -> Uncertain[Density]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Density],
        other: Uncertain[SpecificActivity] | SpecificActivity,
    ) -> Uncertain[ActivityConcentration]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Density],
        other: Uncertain[SpecificCharge] | SpecificCharge,
    ) -> Uncertain[VolumeChargeDensity]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Density],
        other: Uncertain[SpecificEnergy] | SpecificEnergy,
    ) -> Uncertain[EnergyDensity]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Density],
        other: Uncertain[VelocitySquared] | VelocitySquared,
    ) -> Uncertain[Pressure]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Density], other: Uncertain[Volume] | Volume
    ) -> Uncertain[Mass]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Density],
        other: Uncertain[VolumetricFlowRate] | VolumetricFlowRate,
    ) -> Uncertain[MassFlowRate]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[DynamicViscosity],
        other: Uncertain[Acceleration] | Acceleration,
    ) -> Uncertain[HeatFlux]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[DynamicViscosity],
        other: Uncertain[Frequency] | Frequency,
    ) -> Uncertain[Stress]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[DynamicViscosity],
        other: Uncertain[KinematicViscosity] | KinematicViscosity,
    ) -> Uncertain[Force]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[DynamicViscosity], other: Uncertain[Length] | Length
    ) -> Uncertain[MassFlowRate]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[DynamicViscosity],
        other: Uncertain[Proportion] | Proportion,
    ) -> Uncertain[DynamicViscosity]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[DynamicViscosity],
        other: Uncertain[SpecificCharge] | SpecificCharge,
    ) -> Uncertain[MagneticFieldStrength]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[DynamicViscosity],
        other: Uncertain[SpecificHeatCapacity] | SpecificHeatCapacity,
    ) -> Uncertain[ThermalConductivity]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[DynamicViscosity],
        other: Uncertain[Velocity] | Velocity,
    ) -> Uncertain[SurfaceTension]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[DynamicViscosity],
        other: Uncertain[VolumetricFlowRate] | VolumetricFlowRate,
    ) -> Uncertain[Energy]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[ElectricFieldStrength],
        other: Uncertain[Capacitance] | Capacitance,
    ) -> Uncertain[LinearChargeDensity]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[ElectricFieldStrength],
        other: Uncertain[Charge] | Charge,
    ) -> Uncertain[Force]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[ElectricFieldStrength],
        other: Uncertain[Conductance] | Conductance,
    ) -> Uncertain[MagneticFieldStrength]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[ElectricFieldStrength],
        other: Uncertain[ElectricFieldStrength] | ElectricFieldStrength,
    ) -> Uncertain[ElectricFieldStrengthSquared]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[ElectricFieldStrength],
        other: Uncertain[ElectricFluxDensity] | ElectricFluxDensity,
    ) -> Uncertain[EnergyDensity]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[ElectricFieldStrength],
        other: Uncertain[ElectricalConductivity] | ElectricalConductivity,
    ) -> Uncertain[CurrentDensity]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[ElectricFieldStrength],
        other: Uncertain[Length] | Length,
    ) -> Uncertain[Voltage]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[ElectricFieldStrength],
        other: Uncertain[LinearChargeDensity] | LinearChargeDensity,
    ) -> Uncertain[SurfaceTension]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[ElectricFieldStrength],
        other: Uncertain[MagneticFieldStrength] | MagneticFieldStrength,
    ) -> Uncertain[HeatFlux]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[ElectricFieldStrength],
        other: Uncertain[Permittivity] | Permittivity,
    ) -> Uncertain[ElectricFluxDensity]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[ElectricFieldStrength],
        other: Uncertain[Proportion] | Proportion,
    ) -> Uncertain[ElectricFieldStrength]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[ElectricFieldStrength],
        other: Uncertain[SpecificCharge] | SpecificCharge,
    ) -> Uncertain[Acceleration]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[ElectricFieldStrength],
        other: Uncertain[SpecificCurrent] | SpecificCurrent,
    ) -> Uncertain[Jerk]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[ElectricFieldStrengthSquared],
        other: Uncertain[Area] | Area,
    ) -> Uncertain[VoltageSquared]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[ElectricFieldStrengthSquared],
        other: Uncertain[Capacitance] | Capacitance,
    ) -> Uncertain[SurfaceTension]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[ElectricFieldStrengthSquared],
        other: Uncertain[Conductance] | Conductance,
    ) -> Uncertain[HeatFlux]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[ElectricFieldStrengthSquared],
        other: Uncertain[Permittivity] | Permittivity,
    ) -> Uncertain[EnergyDensity]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[ElectricFieldStrengthSquared],
        other: Uncertain[Proportion] | Proportion,
    ) -> Uncertain[ElectricFieldStrengthSquared]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[ElectricFluxDensity], other: Uncertain[Area] | Area
    ) -> Uncertain[Charge]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[ElectricFluxDensity],
        other: Uncertain[ElectricFieldStrength] | ElectricFieldStrength,
    ) -> Uncertain[EnergyDensity]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[ElectricFluxDensity],
        other: Uncertain[Proportion] | Proportion,
    ) -> Uncertain[ElectricFluxDensity]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[ElectricalConductivity],
        other: Uncertain[ElectricFieldStrength] | ElectricFieldStrength,
    ) -> Uncertain[CurrentDensity]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[ElectricalConductivity],
        other: Uncertain[Length] | Length,
    ) -> Uncertain[Conductance]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[ElectricalConductivity],
        other: Uncertain[MagneticFlux] | MagneticFlux,
    ) -> Uncertain[LinearChargeDensity]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[ElectricalConductivity],
        other: Uncertain[MagneticFluxDensity] | MagneticFluxDensity,
    ) -> Uncertain[VolumeChargeDensity]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[ElectricalConductivity],
        other: Uncertain[Proportion] | Proportion,
    ) -> Uncertain[ElectricalConductivity]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[ElectricalConductivity],
        other: Uncertain[ResistancePerLength] | ResistancePerLength,
    ) -> Uncertain[ReciprocalArea]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[ElectricalConductivity], other: Uncertain[Time] | Time
    ) -> Uncertain[Permittivity]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[ElectricalConductivity],
        other: Uncertain[Voltage] | Voltage,
    ) -> Uncertain[MagneticFieldStrength]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[ElectricalResistivity],
        other: Uncertain[Conductance] | Conductance,
    ) -> Uncertain[Length]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[ElectricalResistivity],
        other: Uncertain[CurrentDensity] | CurrentDensity,
    ) -> Uncertain[ElectricFieldStrength]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[ElectricalResistivity],
        other: Uncertain[LinearChargeDensity] | LinearChargeDensity,
    ) -> Uncertain[MagneticFlux]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[ElectricalResistivity],
        other: Uncertain[MagneticFieldStrength] | MagneticFieldStrength,
    ) -> Uncertain[Voltage]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[ElectricalResistivity],
        other: Uncertain[Permittivity] | Permittivity,
    ) -> Uncertain[Time]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[ElectricalResistivity],
        other: Uncertain[Proportion] | Proportion,
    ) -> Uncertain[ElectricalResistivity]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[ElectricalResistivity],
        other: Uncertain[ReciprocalArea] | ReciprocalArea,
    ) -> Uncertain[ResistancePerLength]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[ElectricalResistivity],
        other: Uncertain[VolumeChargeDensity] | VolumeChargeDensity,
    ) -> Uncertain[MagneticFluxDensity]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Energy],
        other: Uncertain[EntitiesPerAmount] | EntitiesPerAmount,
    ) -> Uncertain[MolarEnergy]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Energy], other: Uncertain[Frequency] | Frequency
    ) -> Uncertain[Power]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Energy],
        other: Uncertain[LuminousEfficacy] | LuminousEfficacy,
    ) -> Uncertain[LuminousEnergy]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Energy], other: Uncertain[Proportion] | Proportion
    ) -> Uncertain[Energy]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Energy],
        other: Uncertain[ReciprocalArea] | ReciprocalArea,
    ) -> Uncertain[SurfaceTension]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Energy],
        other: Uncertain[ReciprocalTemperature] | ReciprocalTemperature,
    ) -> Uncertain[HeatCapacity]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Energy],
        other: Uncertain[SpecificActivity] | SpecificActivity,
    ) -> Uncertain[SpecificPower]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Energy],
        other: Uncertain[SurfaceActivity] | SurfaceActivity,
    ) -> Uncertain[HeatFlux]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[EnergyDensity], other: Uncertain[Area] | Area
    ) -> Uncertain[Force]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[EnergyDensity], other: Uncertain[Length] | Length
    ) -> Uncertain[SurfaceTension]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[EnergyDensity],
        other: Uncertain[MolarVolume] | MolarVolume,
    ) -> Uncertain[MolarEnergy]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[EnergyDensity],
        other: Uncertain[Proportion] | Proportion,
    ) -> Uncertain[EnergyDensity]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[EnergyDensity], other: Uncertain[Time] | Time
    ) -> Uncertain[DynamicViscosity]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[EnergyDensity], other: Uncertain[Velocity] | Velocity
    ) -> Uncertain[HeatFlux]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[EnergyDensity], other: Uncertain[Volume] | Volume
    ) -> Uncertain[Energy]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[EnergyDensity],
        other: Uncertain[VolumetricFlowRate] | VolumetricFlowRate,
    ) -> Uncertain[Power]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[EntitiesPerAmount], other: Uncertain[Charge] | Charge
    ) -> Uncertain[MolarCharge]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[EntitiesPerAmount], other: Uncertain[Energy] | Energy
    ) -> Uncertain[MolarEnergy]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[EntitiesPerAmount],
        other: Uncertain[Entropy] | Entropy,
    ) -> Uncertain[MolarEntropy]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[EntitiesPerAmount],
        other: Uncertain[HeatCapacity] | HeatCapacity,
    ) -> Uncertain[MolarHeatCapacity]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[EntitiesPerAmount], other: Uncertain[Mass] | Mass
    ) -> Uncertain[MolarMass]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[EntitiesPerAmount],
        other: Uncertain[MolarFlowRate] | MolarFlowRate,
    ) -> Uncertain[Frequency]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[EntitiesPerAmount],
        other: Uncertain[Proportion] | Proportion,
    ) -> Uncertain[EntitiesPerAmount]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[EntitiesPerAmount], other: Uncertain[Volume] | Volume
    ) -> Uncertain[MolarVolume]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Entropy],
        other: Uncertain[EntitiesPerAmount] | EntitiesPerAmount,
    ) -> Uncertain[MolarEntropy]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Entropy], other: Uncertain[Proportion] | Proportion
    ) -> Uncertain[Entropy]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[EquivalentDose],
        other: Uncertain[Proportion] | Proportion,
    ) -> Uncertain[EquivalentDose]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[EquivalentDoseRate],
        other: Uncertain[Proportion] | Proportion,
    ) -> Uncertain[EquivalentDoseRate]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[EquivalentDoseRate], other: Uncertain[Time] | Time
    ) -> Uncertain[EquivalentDose]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Exposure], other: Uncertain[Proportion] | Proportion
    ) -> Uncertain[Exposure]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[ExposureRate],
        other: Uncertain[Proportion] | Proportion,
    ) -> Uncertain[ExposureRate]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[ExposureRate], other: Uncertain[Time] | Time
    ) -> Uncertain[Exposure]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[FirstMomentOfMass],
        other: Uncertain[Acceleration] | Acceleration,
    ) -> Uncertain[Energy]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[FirstMomentOfMass],
        other: Uncertain[AngularVelocity] | AngularVelocity,
    ) -> Uncertain[Momentum]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[FirstMomentOfMass],
        other: Uncertain[FrequencySquared] | FrequencySquared,
    ) -> Uncertain[Force]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[FirstMomentOfMass], other: Uncertain[Jerk] | Jerk
    ) -> Uncertain[Power]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[FirstMomentOfMass], other: Uncertain[Length] | Length
    ) -> Uncertain[MomentOfInertia]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[FirstMomentOfMass],
        other: Uncertain[Proportion] | Proportion,
    ) -> Uncertain[FirstMomentOfMass]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[FirstMomentOfMass],
        other: Uncertain[SpecificActivity] | SpecificActivity,
    ) -> Uncertain[Velocity]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[FirstMomentOfMass],
        other: Uncertain[SurfaceActivity] | SurfaceActivity,
    ) -> Uncertain[DynamicViscosity]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Fluence], other: Uncertain[Area] | Area
    ) -> Uncertain[Energy]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Fluence], other: Uncertain[Proportion] | Proportion
    ) -> Uncertain[Fluence]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Force], other: Uncertain[Length] | Length
    ) -> Uncertain[Energy]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Force], other: Uncertain[Proportion] | Proportion
    ) -> Uncertain[Force]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Force],
        other: Uncertain[SpecificActivity] | SpecificActivity,
    ) -> Uncertain[Jerk]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Force], other: Uncertain[Time] | Time
    ) -> Uncertain[Impulse]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Force], other: Uncertain[TimeSquared] | TimeSquared
    ) -> Uncertain[FirstMomentOfMass]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Force], other: Uncertain[Velocity] | Velocity
    ) -> Uncertain[Power]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Frequency],
        other: Uncertain[Acceleration] | Acceleration,
    ) -> Uncertain[Jerk]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Frequency],
        other: Uncertain[AmountOfSubstance] | AmountOfSubstance,
    ) -> Uncertain[MolarFlowRate]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Frequency],
        other: Uncertain[AngularAcceleration] | AngularAcceleration,
    ) -> Uncertain[AngularJerk]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Frequency],
        other: Uncertain[AngularDisplacement] | AngularDisplacement,
    ) -> Uncertain[AngularVelocity]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Frequency],
        other: Uncertain[AngularMomentum] | AngularMomentum,
    ) -> Uncertain[Torque]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Frequency],
        other: Uncertain[AngularVelocity] | AngularVelocity,
    ) -> Uncertain[AngularAcceleration]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Frequency], other: Uncertain[Area] | Area
    ) -> Uncertain[KinematicViscosity]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Frequency],
        other: Uncertain[Capacitance] | Capacitance,
    ) -> Uncertain[Conductance]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Frequency], other: Uncertain[Charge] | Charge
    ) -> Uncertain[Current]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Frequency], other: Uncertain[Data] | Data
    ) -> Uncertain[DataRate]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Frequency],
        other: Uncertain[DynamicViscosity] | DynamicViscosity,
    ) -> Uncertain[Stress]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Frequency], other: Uncertain[Energy] | Energy
    ) -> Uncertain[Power]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Frequency], other: Uncertain[Frequency] | Frequency
    ) -> Uncertain[FrequencySquared]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Frequency],
        other: Uncertain[HeatCapacity] | HeatCapacity,
    ) -> Uncertain[ThermalConductance]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Frequency], other: Uncertain[Impulse] | Impulse
    ) -> Uncertain[Force]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Frequency], other: Uncertain[Inductance] | Inductance
    ) -> Uncertain[Resistance]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Frequency], other: Uncertain[Jerk] | Jerk
    ) -> Uncertain[Snap]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Frequency], other: Uncertain[Length] | Length
    ) -> Uncertain[Velocity]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Frequency],
        other: Uncertain[LinearChargeDensity] | LinearChargeDensity,
    ) -> Uncertain[MagneticFieldStrength]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Frequency],
        other: Uncertain[LuminousEnergy] | LuminousEnergy,
    ) -> Uncertain[LuminousFlux]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Frequency],
        other: Uncertain[LuminousExposure] | LuminousExposure,
    ) -> Uncertain[Illuminance]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Frequency],
        other: Uncertain[MagneticFlux] | MagneticFlux,
    ) -> Uncertain[Voltage]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Frequency], other: Uncertain[Mass] | Mass
    ) -> Uncertain[MassFlowRate]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Frequency],
        other: Uncertain[MassFlowRate] | MassFlowRate,
    ) -> Uncertain[SurfaceTension]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Frequency], other: Uncertain[Momentum] | Momentum
    ) -> Uncertain[Force]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Frequency],
        other: Uncertain[Permeability] | Permeability,
    ) -> Uncertain[ResistancePerLength]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Frequency],
        other: Uncertain[Permittivity] | Permittivity,
    ) -> Uncertain[ElectricalConductivity]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Frequency], other: Uncertain[Proportion] | Proportion
    ) -> Uncertain[Frequency]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Frequency],
        other: Uncertain[ReciprocalArea] | ReciprocalArea,
    ) -> Uncertain[SurfaceActivity]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Frequency],
        other: Uncertain[SpecificCharge] | SpecificCharge,
    ) -> Uncertain[SpecificCurrent]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Frequency],
        other: Uncertain[SpecificEnergy] | SpecificEnergy,
    ) -> Uncertain[SpecificPower]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Frequency],
        other: Uncertain[SurfaceChargeDensity] | SurfaceChargeDensity,
    ) -> Uncertain[CurrentDensity]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Frequency],
        other: Uncertain[SurfaceTension] | SurfaceTension,
    ) -> Uncertain[HeatFlux]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Frequency],
        other: Uncertain[TemperatureDelta] | TemperatureDelta,
    ) -> Uncertain[HeatingRate]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Frequency], other: Uncertain[TimeCubed] | TimeCubed
    ) -> Uncertain[TimeSquared]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Frequency],
        other: Uncertain[TimeFourthPower] | TimeFourthPower,
    ) -> Uncertain[TimeCubed]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Frequency],
        other: Uncertain[TimeSquared] | TimeSquared,
    ) -> Uncertain[Time]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Frequency], other: Uncertain[Velocity] | Velocity
    ) -> Uncertain[Acceleration]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Frequency],
        other: Uncertain[VelocitySquared] | VelocitySquared,
    ) -> Uncertain[SpecificPower]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Frequency], other: Uncertain[Volume] | Volume
    ) -> Uncertain[VolumetricFlowRate]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[FrequencyDrift], other: Uncertain[Length] | Length
    ) -> Uncertain[Acceleration]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[FrequencyDrift],
        other: Uncertain[Proportion] | Proportion,
    ) -> Uncertain[FrequencyDrift]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[FrequencyDrift], other: Uncertain[Time] | Time
    ) -> Uncertain[Frequency]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[FrequencySquared],
        other: Uncertain[Acceleration] | Acceleration,
    ) -> Uncertain[Snap]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[FrequencySquared],
        other: Uncertain[AngularDisplacement] | AngularDisplacement,
    ) -> Uncertain[AngularAcceleration]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[FrequencySquared],
        other: Uncertain[AngularVelocity] | AngularVelocity,
    ) -> Uncertain[AngularJerk]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[FrequencySquared],
        other: Uncertain[FirstMomentOfMass] | FirstMomentOfMass,
    ) -> Uncertain[Force]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[FrequencySquared],
        other: Uncertain[KinematicViscosity] | KinematicViscosity,
    ) -> Uncertain[SpecificPower]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[FrequencySquared], other: Uncertain[Length] | Length
    ) -> Uncertain[Acceleration]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[FrequencySquared], other: Uncertain[Mass] | Mass
    ) -> Uncertain[SurfaceTension]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[FrequencySquared],
        other: Uncertain[MassFlowRate] | MassFlowRate,
    ) -> Uncertain[HeatFlux]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[FrequencySquared],
        other: Uncertain[Proportion] | Proportion,
    ) -> Uncertain[FrequencySquared]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[FrequencySquared], other: Uncertain[Time] | Time
    ) -> Uncertain[Frequency]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[FrequencySquared],
        other: Uncertain[TimeCubed] | TimeCubed,
    ) -> Uncertain[Time]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[FrequencySquared],
        other: Uncertain[TimeFourthPower] | TimeFourthPower,
    ) -> Uncertain[TimeSquared]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[FrequencySquared],
        other: Uncertain[Velocity] | Velocity,
    ) -> Uncertain[Jerk]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[FuelConsumption], other: Uncertain[Length] | Length
    ) -> Uncertain[Volume]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[FuelConsumption],
        other: Uncertain[Proportion] | Proportion,
    ) -> Uncertain[FuelConsumption]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[FuelEconomy],
        other: Uncertain[Proportion] | Proportion,
    ) -> Uncertain[FuelEconomy]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[FuelEconomy], other: Uncertain[Volume] | Volume
    ) -> Uncertain[Length]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[HeatCapacity],
        other: Uncertain[EntitiesPerAmount] | EntitiesPerAmount,
    ) -> Uncertain[MolarHeatCapacity]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[HeatCapacity], other: Uncertain[Frequency] | Frequency
    ) -> Uncertain[ThermalConductance]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[HeatCapacity],
        other: Uncertain[HeatingRate] | HeatingRate,
    ) -> Uncertain[Power]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[HeatCapacity],
        other: Uncertain[Proportion] | Proportion,
    ) -> Uncertain[HeatCapacity]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[HeatCapacity],
        other: Uncertain[TemperatureDelta] | TemperatureDelta,
    ) -> Uncertain[Energy]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[HeatCapacity],
        other: Uncertain[TemperatureGradient] | TemperatureGradient,
    ) -> Uncertain[Force]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[HeatCapacity],
        other: Uncertain[ThermalResistance] | ThermalResistance,
    ) -> Uncertain[Time]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[HeatFlux], other: Uncertain[Area] | Area
    ) -> Uncertain[Power]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[HeatFlux],
        other: Uncertain[LuminousEfficacy] | LuminousEfficacy,
    ) -> Uncertain[Illuminance]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[HeatFlux], other: Uncertain[Proportion] | Proportion
    ) -> Uncertain[HeatFlux]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[HeatFlux], other: Uncertain[Resistance] | Resistance
    ) -> Uncertain[ElectricFieldStrengthSquared]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[HeatFlux], other: Uncertain[Time] | Time
    ) -> Uncertain[Fluence]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[HeatFlux], other: Uncertain[TimeCubed] | TimeCubed
    ) -> Uncertain[Mass]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[HeatFlux], other: Uncertain[TimeSquared] | TimeSquared
    ) -> Uncertain[MassFlowRate]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[HeatingRate],
        other: Uncertain[HeatCapacity] | HeatCapacity,
    ) -> Uncertain[Power]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[HeatingRate],
        other: Uncertain[Proportion] | Proportion,
    ) -> Uncertain[HeatingRate]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[HeatingRate],
        other: Uncertain[ReciprocalTemperature] | ReciprocalTemperature,
    ) -> Uncertain[Frequency]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[HeatingRate],
        other: Uncertain[SpecificHeatCapacity] | SpecificHeatCapacity,
    ) -> Uncertain[SpecificPower]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[HeatingRate], other: Uncertain[Time] | Time
    ) -> Uncertain[TemperatureDelta]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Illuminance], other: Uncertain[Area] | Area
    ) -> Uncertain[LuminousFlux]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Illuminance],
        other: Uncertain[Proportion] | Proportion,
    ) -> Uncertain[Illuminance]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Illuminance], other: Uncertain[Time] | Time
    ) -> Uncertain[LuminousExposure]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Impedance], other: Uncertain[Proportion] | Proportion
    ) -> Uncertain[Impedance]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Impulse],
        other: Uncertain[Acceleration] | Acceleration,
    ) -> Uncertain[Power]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Impulse], other: Uncertain[Frequency] | Frequency
    ) -> Uncertain[Force]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Impulse], other: Uncertain[Proportion] | Proportion
    ) -> Uncertain[Impulse]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Impulse],
        other: Uncertain[ReciprocalArea] | ReciprocalArea,
    ) -> Uncertain[DynamicViscosity]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Impulse],
        other: Uncertain[SpecificActivity] | SpecificActivity,
    ) -> Uncertain[Acceleration]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Impulse], other: Uncertain[Time] | Time
    ) -> Uncertain[FirstMomentOfMass]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Impulse], other: Uncertain[Velocity] | Velocity
    ) -> Uncertain[Energy]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Inductance],
        other: Uncertain[Capacitance] | Capacitance,
    ) -> Uncertain[TimeSquared]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Inductance],
        other: Uncertain[Conductance] | Conductance,
    ) -> Uncertain[Time]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Inductance], other: Uncertain[Current] | Current
    ) -> Uncertain[MagneticFlux]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Inductance],
        other: Uncertain[CurrentDensity] | CurrentDensity,
    ) -> Uncertain[MagneticFluxDensity]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Inductance],
        other: Uncertain[CurrentSquared] | CurrentSquared,
    ) -> Uncertain[Energy]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Inductance], other: Uncertain[Frequency] | Frequency
    ) -> Uncertain[Resistance]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Inductance], other: Uncertain[Proportion] | Proportion
    ) -> Uncertain[Inductance]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Inductance], other: Uncertain[Velocity] | Velocity
    ) -> Uncertain[ElectricalResistivity]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Jerk],
        other: Uncertain[FirstMomentOfMass] | FirstMomentOfMass,
    ) -> Uncertain[Power]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Jerk], other: Uncertain[Frequency] | Frequency
    ) -> Uncertain[Snap]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Jerk], other: Uncertain[Length] | Length
    ) -> Uncertain[SpecificPower]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Jerk], other: Uncertain[Proportion] | Proportion
    ) -> Uncertain[Jerk]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Jerk], other: Uncertain[Time] | Time
    ) -> Uncertain[Acceleration]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Jerk], other: Uncertain[TimeCubed] | TimeCubed
    ) -> Uncertain[Length]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Jerk], other: Uncertain[TimeSquared] | TimeSquared
    ) -> Uncertain[Velocity]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[KinematicViscosity],
        other: Uncertain[Density] | Density,
    ) -> Uncertain[DynamicViscosity]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[KinematicViscosity],
        other: Uncertain[DynamicViscosity] | DynamicViscosity,
    ) -> Uncertain[Force]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[KinematicViscosity],
        other: Uncertain[FrequencySquared] | FrequencySquared,
    ) -> Uncertain[SpecificPower]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[KinematicViscosity], other: Uncertain[Length] | Length
    ) -> Uncertain[VolumetricFlowRate]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[KinematicViscosity],
        other: Uncertain[LuminousExposure] | LuminousExposure,
    ) -> Uncertain[LuminousFlux]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[KinematicViscosity],
        other: Uncertain[MagneticFluxDensity] | MagneticFluxDensity,
    ) -> Uncertain[Voltage]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[KinematicViscosity],
        other: Uncertain[MassFlowRate] | MassFlowRate,
    ) -> Uncertain[Energy]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[KinematicViscosity],
        other: Uncertain[Permeability] | Permeability,
    ) -> Uncertain[ElectricalResistivity]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[KinematicViscosity],
        other: Uncertain[Proportion] | Proportion,
    ) -> Uncertain[KinematicViscosity]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[KinematicViscosity],
        other: Uncertain[ReciprocalArea] | ReciprocalArea,
    ) -> Uncertain[Frequency]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[KinematicViscosity],
        other: Uncertain[SurfaceActivity] | SurfaceActivity,
    ) -> Uncertain[FrequencySquared]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[KinematicViscosity],
        other: Uncertain[SurfaceChargeDensity] | SurfaceChargeDensity,
    ) -> Uncertain[Current]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[KinematicViscosity],
        other: Uncertain[SurfaceTension] | SurfaceTension,
    ) -> Uncertain[Power]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[KinematicViscosity], other: Uncertain[Time] | Time
    ) -> Uncertain[Area]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[KinematicViscosity],
        other: Uncertain[VolumeChargeDensity] | VolumeChargeDensity,
    ) -> Uncertain[MagneticFieldStrength]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Length], other: Uncertain[Acceleration] | Acceleration
    ) -> Uncertain[SpecificEnergy]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Length],
        other: Uncertain[ActivityConcentration] | ActivityConcentration,
    ) -> Uncertain[SurfaceActivity]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Length],
        other: Uncertain[AngularAcceleration] | AngularAcceleration,
    ) -> Uncertain[Acceleration]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Length],
        other: Uncertain[AngularDisplacement] | AngularDisplacement,
    ) -> Uncertain[Length]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Length], other: Uncertain[AngularJerk] | AngularJerk
    ) -> Uncertain[Jerk]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Length],
        other: Uncertain[AngularVelocity] | AngularVelocity,
    ) -> Uncertain[Velocity]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Length],
        other: Uncertain[AngularVelocitySquared] | AngularVelocitySquared,
    ) -> Uncertain[Acceleration]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Length], other: Uncertain[Area] | Area
    ) -> Uncertain[Volume]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Length],
        other: Uncertain[CurrentDensity] | CurrentDensity,
    ) -> Uncertain[MagneticFieldStrength]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Length],
        other: Uncertain[DynamicViscosity] | DynamicViscosity,
    ) -> Uncertain[MassFlowRate]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Length],
        other: Uncertain[ElectricFieldStrength] | ElectricFieldStrength,
    ) -> Uncertain[Voltage]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Length],
        other: Uncertain[ElectricalConductivity] | ElectricalConductivity,
    ) -> Uncertain[Conductance]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Length],
        other: Uncertain[EnergyDensity] | EnergyDensity,
    ) -> Uncertain[SurfaceTension]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Length],
        other: Uncertain[FirstMomentOfMass] | FirstMomentOfMass,
    ) -> Uncertain[MomentOfInertia]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Length], other: Uncertain[Force] | Force
    ) -> Uncertain[Energy]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Length], other: Uncertain[Frequency] | Frequency
    ) -> Uncertain[Velocity]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Length],
        other: Uncertain[FrequencyDrift] | FrequencyDrift,
    ) -> Uncertain[Acceleration]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Length],
        other: Uncertain[FrequencySquared] | FrequencySquared,
    ) -> Uncertain[Acceleration]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Length],
        other: Uncertain[FuelConsumption] | FuelConsumption,
    ) -> Uncertain[Volume]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Length], other: Uncertain[Jerk] | Jerk
    ) -> Uncertain[SpecificPower]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Length],
        other: Uncertain[KinematicViscosity] | KinematicViscosity,
    ) -> Uncertain[VolumetricFlowRate]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Length], other: Uncertain[Length] | Length
    ) -> Uncertain[Area]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Length],
        other: Uncertain[LinearChargeDensity] | LinearChargeDensity,
    ) -> Uncertain[Charge]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Length],
        other: Uncertain[MagneticFieldStrength] | MagneticFieldStrength,
    ) -> Uncertain[Current]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Length], other: Uncertain[Mass] | Mass
    ) -> Uncertain[FirstMomentOfMass]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Length], other: Uncertain[Permeability] | Permeability
    ) -> Uncertain[Inductance]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Length], other: Uncertain[Permittivity] | Permittivity
    ) -> Uncertain[Capacitance]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Length], other: Uncertain[Pressure] | Pressure
    ) -> Uncertain[SurfaceTension]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Length], other: Uncertain[Proportion] | Proportion
    ) -> Uncertain[Length]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Length], other: Uncertain[Resistance] | Resistance
    ) -> Uncertain[ElectricalResistivity]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Length],
        other: Uncertain[ResistancePerLength] | ResistancePerLength,
    ) -> Uncertain[Resistance]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Length],
        other: Uncertain[SurfaceChargeDensity] | SurfaceChargeDensity,
    ) -> Uncertain[LinearChargeDensity]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Length],
        other: Uncertain[SurfaceTension] | SurfaceTension,
    ) -> Uncertain[Force]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Length],
        other: Uncertain[TemperatureDelta] | TemperatureDelta,
    ) -> Uncertain[LengthTemperature]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Length],
        other: Uncertain[TemperatureGradient] | TemperatureGradient,
    ) -> Uncertain[TemperatureDelta]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Length],
        other: Uncertain[ThermalConductivity] | ThermalConductivity,
    ) -> Uncertain[ThermalConductance]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Length], other: Uncertain[Velocity] | Velocity
    ) -> Uncertain[KinematicViscosity]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Length],
        other: Uncertain[VolumeChargeDensity] | VolumeChargeDensity,
    ) -> Uncertain[SurfaceChargeDensity]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[LengthTemperature],
        other: Uncertain[Proportion] | Proportion,
    ) -> Uncertain[LengthTemperature]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[LengthTemperature],
        other: Uncertain[ReciprocalArea] | ReciprocalArea,
    ) -> Uncertain[TemperatureGradient]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[LengthTemperature],
        other: Uncertain[ReciprocalTemperature] | ReciprocalTemperature,
    ) -> Uncertain[Length]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[LengthTemperature],
        other: Uncertain[ThermalConductivity] | ThermalConductivity,
    ) -> Uncertain[Power]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[LinearChargeDensity],
        other: Uncertain[ElectricFieldStrength] | ElectricFieldStrength,
    ) -> Uncertain[SurfaceTension]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[LinearChargeDensity],
        other: Uncertain[ElectricalResistivity] | ElectricalResistivity,
    ) -> Uncertain[MagneticFlux]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[LinearChargeDensity],
        other: Uncertain[Frequency] | Frequency,
    ) -> Uncertain[MagneticFieldStrength]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[LinearChargeDensity],
        other: Uncertain[Length] | Length,
    ) -> Uncertain[Charge]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[LinearChargeDensity],
        other: Uncertain[MagneticFluxDensity] | MagneticFluxDensity,
    ) -> Uncertain[DynamicViscosity]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[LinearChargeDensity],
        other: Uncertain[Proportion] | Proportion,
    ) -> Uncertain[LinearChargeDensity]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[LinearChargeDensity],
        other: Uncertain[ReciprocalArea] | ReciprocalArea,
    ) -> Uncertain[VolumeChargeDensity]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[LinearChargeDensity],
        other: Uncertain[ResistancePerLength] | ResistancePerLength,
    ) -> Uncertain[MagneticFluxDensity]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[LinearChargeDensity],
        other: Uncertain[Velocity] | Velocity,
    ) -> Uncertain[Current]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[LinearChargeDensity],
        other: Uncertain[Voltage] | Voltage,
    ) -> Uncertain[Force]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Luminance], other: Uncertain[Area] | Area
    ) -> Uncertain[LuminousIntensity]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Luminance], other: Uncertain[Proportion] | Proportion
    ) -> Uncertain[Luminance]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Luminance], other: Uncertain[SolidAngle] | SolidAngle
    ) -> Uncertain[Illuminance]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[LuminousEfficacy], other: Uncertain[Energy] | Energy
    ) -> Uncertain[LuminousEnergy]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[LuminousEfficacy],
        other: Uncertain[HeatFlux] | HeatFlux,
    ) -> Uncertain[Illuminance]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[LuminousEfficacy], other: Uncertain[Power] | Power
    ) -> Uncertain[LuminousFlux]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[LuminousEfficacy],
        other: Uncertain[Proportion] | Proportion,
    ) -> Uncertain[LuminousEfficacy]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[LuminousEfficacy],
        other: Uncertain[SurfaceTension] | SurfaceTension,
    ) -> Uncertain[LuminousExposure]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[LuminousEnergy],
        other: Uncertain[Frequency] | Frequency,
    ) -> Uncertain[LuminousFlux]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[LuminousEnergy],
        other: Uncertain[Proportion] | Proportion,
    ) -> Uncertain[LuminousEnergy]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[LuminousEnergy],
        other: Uncertain[ReciprocalArea] | ReciprocalArea,
    ) -> Uncertain[LuminousExposure]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[LuminousEnergy],
        other: Uncertain[SurfaceActivity] | SurfaceActivity,
    ) -> Uncertain[Illuminance]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[LuminousExposure], other: Uncertain[Area] | Area
    ) -> Uncertain[LuminousEnergy]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[LuminousExposure],
        other: Uncertain[Frequency] | Frequency,
    ) -> Uncertain[Illuminance]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[LuminousExposure],
        other: Uncertain[KinematicViscosity] | KinematicViscosity,
    ) -> Uncertain[LuminousFlux]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[LuminousExposure],
        other: Uncertain[Proportion] | Proportion,
    ) -> Uncertain[LuminousExposure]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[LuminousFlux],
        other: Uncertain[Proportion] | Proportion,
    ) -> Uncertain[LuminousFlux]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[LuminousFlux],
        other: Uncertain[ReciprocalArea] | ReciprocalArea,
    ) -> Uncertain[Illuminance]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[LuminousFlux], other: Uncertain[Time] | Time
    ) -> Uncertain[LuminousEnergy]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[LuminousIntensity],
        other: Uncertain[Proportion] | Proportion,
    ) -> Uncertain[LuminousIntensity]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[LuminousIntensity],
        other: Uncertain[ReciprocalArea] | ReciprocalArea,
    ) -> Uncertain[Luminance]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[LuminousIntensity],
        other: Uncertain[SolidAngle] | SolidAngle,
    ) -> Uncertain[LuminousFlux]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[MagneticFieldStrength],
        other: Uncertain[ElectricFieldStrength] | ElectricFieldStrength,
    ) -> Uncertain[HeatFlux]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[MagneticFieldStrength],
        other: Uncertain[ElectricalResistivity] | ElectricalResistivity,
    ) -> Uncertain[Voltage]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[MagneticFieldStrength],
        other: Uncertain[Length] | Length,
    ) -> Uncertain[Current]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[MagneticFieldStrength],
        other: Uncertain[MagneticFlux] | MagneticFlux,
    ) -> Uncertain[Force]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[MagneticFieldStrength],
        other: Uncertain[MagneticFluxDensity] | MagneticFluxDensity,
    ) -> Uncertain[EnergyDensity]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[MagneticFieldStrength],
        other: Uncertain[Permeability] | Permeability,
    ) -> Uncertain[MagneticFluxDensity]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[MagneticFieldStrength],
        other: Uncertain[Proportion] | Proportion,
    ) -> Uncertain[MagneticFieldStrength]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[MagneticFieldStrength],
        other: Uncertain[Resistance] | Resistance,
    ) -> Uncertain[ElectricFieldStrength]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[MagneticFieldStrength], other: Uncertain[Time] | Time
    ) -> Uncertain[LinearChargeDensity]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[MagneticFlux],
        other: Uncertain[Conductance] | Conductance,
    ) -> Uncertain[Charge]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[MagneticFlux], other: Uncertain[Current] | Current
    ) -> Uncertain[Energy]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[MagneticFlux],
        other: Uncertain[CurrentDensity] | CurrentDensity,
    ) -> Uncertain[SurfaceTension]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[MagneticFlux],
        other: Uncertain[ElectricalConductivity] | ElectricalConductivity,
    ) -> Uncertain[LinearChargeDensity]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[MagneticFlux], other: Uncertain[Frequency] | Frequency
    ) -> Uncertain[Voltage]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[MagneticFlux],
        other: Uncertain[MagneticFieldStrength] | MagneticFieldStrength,
    ) -> Uncertain[Force]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[MagneticFlux],
        other: Uncertain[Proportion] | Proportion,
    ) -> Uncertain[MagneticFlux]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[MagneticFlux],
        other: Uncertain[ReciprocalArea] | ReciprocalArea,
    ) -> Uncertain[MagneticFluxDensity]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[MagneticFlux],
        other: Uncertain[SpecificCharge] | SpecificCharge,
    ) -> Uncertain[KinematicViscosity]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[MagneticFlux],
        other: Uncertain[SurfaceChargeDensity] | SurfaceChargeDensity,
    ) -> Uncertain[MassFlowRate]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[MagneticFlux],
        other: Uncertain[VolumeChargeDensity] | VolumeChargeDensity,
    ) -> Uncertain[DynamicViscosity]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[MagneticFluxDensity], other: Uncertain[Area] | Area
    ) -> Uncertain[MagneticFlux]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[MagneticFluxDensity],
        other: Uncertain[Charge] | Charge,
    ) -> Uncertain[MassFlowRate]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[MagneticFluxDensity],
        other: Uncertain[Conductance] | Conductance,
    ) -> Uncertain[SurfaceChargeDensity]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[MagneticFluxDensity],
        other: Uncertain[Current] | Current,
    ) -> Uncertain[SurfaceTension]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[MagneticFluxDensity],
        other: Uncertain[ElectricalConductivity] | ElectricalConductivity,
    ) -> Uncertain[VolumeChargeDensity]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[MagneticFluxDensity],
        other: Uncertain[KinematicViscosity] | KinematicViscosity,
    ) -> Uncertain[Voltage]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[MagneticFluxDensity],
        other: Uncertain[LinearChargeDensity] | LinearChargeDensity,
    ) -> Uncertain[DynamicViscosity]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[MagneticFluxDensity],
        other: Uncertain[MagneticFieldStrength] | MagneticFieldStrength,
    ) -> Uncertain[EnergyDensity]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[MagneticFluxDensity],
        other: Uncertain[Proportion] | Proportion,
    ) -> Uncertain[MagneticFluxDensity]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[MagneticFluxDensity],
        other: Uncertain[SpecificCharge] | SpecificCharge,
    ) -> Uncertain[Frequency]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[MagneticFluxDensity],
        other: Uncertain[SpecificCurrent] | SpecificCurrent,
    ) -> Uncertain[FrequencySquared]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[MagneticFluxDensity],
        other: Uncertain[Velocity] | Velocity,
    ) -> Uncertain[ElectricFieldStrength]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Magnetization],
        other: Uncertain[Proportion] | Proportion,
    ) -> Uncertain[Magnetization]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Mass], other: Uncertain[Acceleration] | Acceleration
    ) -> Uncertain[Force]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Mass], other: Uncertain[Area] | Area
    ) -> Uncertain[MomentOfInertia]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Mass],
        other: Uncertain[EntitiesPerAmount] | EntitiesPerAmount,
    ) -> Uncertain[MolarMass]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Mass], other: Uncertain[Frequency] | Frequency
    ) -> Uncertain[MassFlowRate]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Mass],
        other: Uncertain[FrequencySquared] | FrequencySquared,
    ) -> Uncertain[SurfaceTension]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Mass], other: Uncertain[Length] | Length
    ) -> Uncertain[FirstMomentOfMass]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Mass], other: Uncertain[Molality] | Molality
    ) -> Uncertain[AmountOfSubstance]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Mass], other: Uncertain[Proportion] | Proportion
    ) -> Uncertain[Mass]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Mass],
        other: Uncertain[SpecificActivity] | SpecificActivity,
    ) -> Uncertain[Activity]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Mass],
        other: Uncertain[SpecificCharge] | SpecificCharge,
    ) -> Uncertain[Charge]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Mass],
        other: Uncertain[SpecificCurrent] | SpecificCurrent,
    ) -> Uncertain[Current]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Mass],
        other: Uncertain[SpecificEnergy] | SpecificEnergy,
    ) -> Uncertain[Energy]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Mass],
        other: Uncertain[SpecificEntropy] | SpecificEntropy,
    ) -> Uncertain[Entropy]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Mass],
        other: Uncertain[SpecificHeatCapacity] | SpecificHeatCapacity,
    ) -> Uncertain[HeatCapacity]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Mass], other: Uncertain[SpecificPower] | SpecificPower
    ) -> Uncertain[Power]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Mass], other: Uncertain[Velocity] | Velocity
    ) -> Uncertain[Momentum]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Mass],
        other: Uncertain[VelocitySquared] | VelocitySquared,
    ) -> Uncertain[Energy]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[MassFlowRate], other: Uncertain[Frequency] | Frequency
    ) -> Uncertain[SurfaceTension]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[MassFlowRate],
        other: Uncertain[FrequencySquared] | FrequencySquared,
    ) -> Uncertain[HeatFlux]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[MassFlowRate],
        other: Uncertain[KinematicViscosity] | KinematicViscosity,
    ) -> Uncertain[Energy]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[MassFlowRate], other: Uncertain[Molality] | Molality
    ) -> Uncertain[MolarFlowRate]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[MassFlowRate],
        other: Uncertain[Proportion] | Proportion,
    ) -> Uncertain[MassFlowRate]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[MassFlowRate],
        other: Uncertain[SpecificActivity] | SpecificActivity,
    ) -> Uncertain[FrequencySquared]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[MassFlowRate],
        other: Uncertain[SpecificCharge] | SpecificCharge,
    ) -> Uncertain[Current]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[MassFlowRate],
        other: Uncertain[SpecificEnergy] | SpecificEnergy,
    ) -> Uncertain[Power]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[MassFlowRate],
        other: Uncertain[SpecificHeatCapacity] | SpecificHeatCapacity,
    ) -> Uncertain[ThermalConductance]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[MassFlowRate], other: Uncertain[Time] | Time
    ) -> Uncertain[Mass]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[MassFlowRate], other: Uncertain[Velocity] | Velocity
    ) -> Uncertain[Force]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[MassFlowRate],
        other: Uncertain[VelocitySquared] | VelocitySquared,
    ) -> Uncertain[Power]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Molality], other: Uncertain[Density] | Density
    ) -> Uncertain[MolarConcentration]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Molality], other: Uncertain[Mass] | Mass
    ) -> Uncertain[AmountOfSubstance]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Molality],
        other: Uncertain[MassFlowRate] | MassFlowRate,
    ) -> Uncertain[MolarFlowRate]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Molality], other: Uncertain[MolarCharge] | MolarCharge
    ) -> Uncertain[SpecificCharge]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Molality],
        other: Uncertain[MolarHeatCapacity] | MolarHeatCapacity,
    ) -> Uncertain[SpecificHeatCapacity]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Molality], other: Uncertain[Proportion] | Proportion
    ) -> Uncertain[Molality]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[MolarCharge],
        other: Uncertain[AmountOfSubstance] | AmountOfSubstance,
    ) -> Uncertain[Charge]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[MolarCharge], other: Uncertain[Molality] | Molality
    ) -> Uncertain[SpecificCharge]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[MolarCharge],
        other: Uncertain[MolarConcentration] | MolarConcentration,
    ) -> Uncertain[VolumeChargeDensity]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[MolarCharge],
        other: Uncertain[MolarFlowRate] | MolarFlowRate,
    ) -> Uncertain[Current]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[MolarCharge],
        other: Uncertain[Proportion] | Proportion,
    ) -> Uncertain[MolarCharge]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[MolarCharge], other: Uncertain[Voltage] | Voltage
    ) -> Uncertain[MolarEnergy]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[MolarConcentration],
        other: Uncertain[MolarCharge] | MolarCharge,
    ) -> Uncertain[VolumeChargeDensity]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[MolarConcentration],
        other: Uncertain[MolarMass] | MolarMass,
    ) -> Uncertain[Density]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[MolarConcentration],
        other: Uncertain[Proportion] | Proportion,
    ) -> Uncertain[MolarConcentration]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[MolarConcentration], other: Uncertain[Volume] | Volume
    ) -> Uncertain[AmountOfSubstance]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[MolarConcentration],
        other: Uncertain[VolumetricFlowRate] | VolumetricFlowRate,
    ) -> Uncertain[MolarFlowRate]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[MolarEnergy],
        other: Uncertain[AmountOfSubstance] | AmountOfSubstance,
    ) -> Uncertain[Energy]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[MolarEnergy],
        other: Uncertain[MolarFlowRate] | MolarFlowRate,
    ) -> Uncertain[Power]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[MolarEnergy],
        other: Uncertain[Proportion] | Proportion,
    ) -> Uncertain[MolarEnergy]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[MolarEnergy],
        other: Uncertain[ReciprocalTemperature] | ReciprocalTemperature,
    ) -> Uncertain[MolarHeatCapacity]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[MolarEntropy],
        other: Uncertain[AmountOfSubstance] | AmountOfSubstance,
    ) -> Uncertain[Entropy]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[MolarEntropy],
        other: Uncertain[Proportion] | Proportion,
    ) -> Uncertain[MolarEntropy]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[MolarFlowRate],
        other: Uncertain[EntitiesPerAmount] | EntitiesPerAmount,
    ) -> Uncertain[Frequency]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[MolarFlowRate],
        other: Uncertain[MolarCharge] | MolarCharge,
    ) -> Uncertain[Current]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[MolarFlowRate],
        other: Uncertain[MolarEnergy] | MolarEnergy,
    ) -> Uncertain[Power]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[MolarFlowRate],
        other: Uncertain[MolarHeatCapacity] | MolarHeatCapacity,
    ) -> Uncertain[ThermalConductance]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[MolarFlowRate],
        other: Uncertain[MolarMass] | MolarMass,
    ) -> Uncertain[MassFlowRate]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[MolarFlowRate],
        other: Uncertain[MolarVolume] | MolarVolume,
    ) -> Uncertain[VolumetricFlowRate]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[MolarFlowRate],
        other: Uncertain[Proportion] | Proportion,
    ) -> Uncertain[MolarFlowRate]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[MolarFlowRate], other: Uncertain[Time] | Time
    ) -> Uncertain[AmountOfSubstance]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[MolarHeatCapacity],
        other: Uncertain[AmountOfSubstance] | AmountOfSubstance,
    ) -> Uncertain[HeatCapacity]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[MolarHeatCapacity],
        other: Uncertain[Molality] | Molality,
    ) -> Uncertain[SpecificHeatCapacity]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[MolarHeatCapacity],
        other: Uncertain[MolarFlowRate] | MolarFlowRate,
    ) -> Uncertain[ThermalConductance]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[MolarHeatCapacity],
        other: Uncertain[Proportion] | Proportion,
    ) -> Uncertain[MolarHeatCapacity]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[MolarHeatCapacity],
        other: Uncertain[TemperatureDelta] | TemperatureDelta,
    ) -> Uncertain[MolarEnergy]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[MolarMass],
        other: Uncertain[AmountOfSubstance] | AmountOfSubstance,
    ) -> Uncertain[Mass]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[MolarMass],
        other: Uncertain[MolarConcentration] | MolarConcentration,
    ) -> Uncertain[Density]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[MolarMass],
        other: Uncertain[MolarFlowRate] | MolarFlowRate,
    ) -> Uncertain[MassFlowRate]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[MolarMass], other: Uncertain[Proportion] | Proportion
    ) -> Uncertain[MolarMass]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[MolarMass],
        other: Uncertain[SpecificCharge] | SpecificCharge,
    ) -> Uncertain[MolarCharge]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[MolarMass],
        other: Uncertain[SpecificEnergy] | SpecificEnergy,
    ) -> Uncertain[MolarEnergy]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[MolarMass],
        other: Uncertain[SpecificHeatCapacity] | SpecificHeatCapacity,
    ) -> Uncertain[MolarHeatCapacity]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[MolarMass],
        other: Uncertain[VelocitySquared] | VelocitySquared,
    ) -> Uncertain[MolarEnergy]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[MolarVolume],
        other: Uncertain[AmountOfSubstance] | AmountOfSubstance,
    ) -> Uncertain[Volume]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[MolarVolume], other: Uncertain[Density] | Density
    ) -> Uncertain[MolarMass]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[MolarVolume],
        other: Uncertain[EnergyDensity] | EnergyDensity,
    ) -> Uncertain[MolarEnergy]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[MolarVolume],
        other: Uncertain[MolarFlowRate] | MolarFlowRate,
    ) -> Uncertain[VolumetricFlowRate]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[MolarVolume], other: Uncertain[Pressure] | Pressure
    ) -> Uncertain[MolarEnergy]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[MolarVolume],
        other: Uncertain[Proportion] | Proportion,
    ) -> Uncertain[MolarVolume]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[MolarVolume],
        other: Uncertain[VolumeChargeDensity] | VolumeChargeDensity,
    ) -> Uncertain[MolarCharge]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[MomentOfInertia],
        other: Uncertain[AngularAcceleration] | AngularAcceleration,
    ) -> Uncertain[Torque]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[MomentOfInertia],
        other: Uncertain[AngularVelocity] | AngularVelocity,
    ) -> Uncertain[AngularMomentum]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[MomentOfInertia],
        other: Uncertain[AngularVelocitySquared] | AngularVelocitySquared,
    ) -> Uncertain[Energy]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[MomentOfInertia],
        other: Uncertain[Proportion] | Proportion,
    ) -> Uncertain[MomentOfInertia]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Momentum],
        other: Uncertain[Acceleration] | Acceleration,
    ) -> Uncertain[Power]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Momentum],
        other: Uncertain[AngularVelocity] | AngularVelocity,
    ) -> Uncertain[Force]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Momentum], other: Uncertain[Frequency] | Frequency
    ) -> Uncertain[Force]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Momentum], other: Uncertain[Proportion] | Proportion
    ) -> Uncertain[Momentum]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Momentum],
        other: Uncertain[ReciprocalArea] | ReciprocalArea,
    ) -> Uncertain[DynamicViscosity]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Momentum],
        other: Uncertain[SpecificActivity] | SpecificActivity,
    ) -> Uncertain[Acceleration]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Momentum], other: Uncertain[Time] | Time
    ) -> Uncertain[FirstMomentOfMass]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Momentum], other: Uncertain[Velocity] | Velocity
    ) -> Uncertain[Energy]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Permeability],
        other: Uncertain[CurrentSquared] | CurrentSquared,
    ) -> Uncertain[Force]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Permeability], other: Uncertain[Frequency] | Frequency
    ) -> Uncertain[ResistancePerLength]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Permeability],
        other: Uncertain[KinematicViscosity] | KinematicViscosity,
    ) -> Uncertain[ElectricalResistivity]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Permeability], other: Uncertain[Length] | Length
    ) -> Uncertain[Inductance]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Permeability],
        other: Uncertain[MagneticFieldStrength] | MagneticFieldStrength,
    ) -> Uncertain[MagneticFluxDensity]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Permeability],
        other: Uncertain[Proportion] | Proportion,
    ) -> Uncertain[Permeability]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Permeability], other: Uncertain[Velocity] | Velocity
    ) -> Uncertain[Resistance]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Permittivity],
        other: Uncertain[ElectricFieldStrength] | ElectricFieldStrength,
    ) -> Uncertain[ElectricFluxDensity]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Permittivity],
        other: Uncertain[ElectricFieldStrengthSquared] | ElectricFieldStrengthSquared,
    ) -> Uncertain[EnergyDensity]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Permittivity],
        other: Uncertain[ElectricalResistivity] | ElectricalResistivity,
    ) -> Uncertain[Time]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Permittivity], other: Uncertain[Frequency] | Frequency
    ) -> Uncertain[ElectricalConductivity]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Permittivity], other: Uncertain[Length] | Length
    ) -> Uncertain[Capacitance]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Permittivity],
        other: Uncertain[Proportion] | Proportion,
    ) -> Uncertain[Permittivity]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Permittivity], other: Uncertain[Velocity] | Velocity
    ) -> Uncertain[Conductance]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Permittivity], other: Uncertain[Voltage] | Voltage
    ) -> Uncertain[LinearChargeDensity]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Permittivity],
        other: Uncertain[VoltageSquared] | VoltageSquared,
    ) -> Uncertain[Force]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Power], other: Uncertain[Conductance] | Conductance
    ) -> Uncertain[CurrentSquared]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Power],
        other: Uncertain[LuminousEfficacy] | LuminousEfficacy,
    ) -> Uncertain[LuminousFlux]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Power], other: Uncertain[Proportion] | Proportion
    ) -> Uncertain[Power]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Power],
        other: Uncertain[ReciprocalArea] | ReciprocalArea,
    ) -> Uncertain[HeatFlux]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Power],
        other: Uncertain[ReciprocalTemperature] | ReciprocalTemperature,
    ) -> Uncertain[ThermalConductance]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Power], other: Uncertain[Resistance] | Resistance
    ) -> Uncertain[VoltageSquared]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Power],
        other: Uncertain[ThermalResistance] | ThermalResistance,
    ) -> Uncertain[TemperatureDelta]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Power], other: Uncertain[Time] | Time
    ) -> Uncertain[Energy]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Pressure], other: Uncertain[Area] | Area
    ) -> Uncertain[Force]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Pressure], other: Uncertain[Length] | Length
    ) -> Uncertain[SurfaceTension]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Pressure], other: Uncertain[MolarVolume] | MolarVolume
    ) -> Uncertain[MolarEnergy]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Pressure], other: Uncertain[Proportion] | Proportion
    ) -> Uncertain[Pressure]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Pressure], other: Uncertain[Time] | Time
    ) -> Uncertain[DynamicViscosity]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Pressure], other: Uncertain[Velocity] | Velocity
    ) -> Uncertain[HeatFlux]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Pressure], other: Uncertain[Volume] | Volume
    ) -> Uncertain[Energy]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Pressure],
        other: Uncertain[VolumetricFlowRate] | VolumetricFlowRate,
    ) -> Uncertain[Power]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Proportion],
        other: Uncertain[AbsorbedDose] | AbsorbedDose,
    ) -> Uncertain[AbsorbedDose]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Proportion],
        other: Uncertain[AbsorbedDoseRate] | AbsorbedDoseRate,
    ) -> Uncertain[AbsorbedDoseRate]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Proportion],
        other: Uncertain[Acceleration] | Acceleration,
    ) -> Uncertain[Acceleration]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Proportion], other: Uncertain[Activity] | Activity
    ) -> Uncertain[Activity]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Proportion],
        other: Uncertain[ActivityConcentration] | ActivityConcentration,
    ) -> Uncertain[ActivityConcentration]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Proportion],
        other: Uncertain[AmountOfSubstance] | AmountOfSubstance,
    ) -> Uncertain[AmountOfSubstance]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Proportion],
        other: Uncertain[AngularAcceleration] | AngularAcceleration,
    ) -> Uncertain[AngularAcceleration]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Proportion],
        other: Uncertain[AngularDisplacement] | AngularDisplacement,
    ) -> Uncertain[AngularDisplacement]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Proportion],
        other: Uncertain[AngularJerk] | AngularJerk,
    ) -> Uncertain[AngularJerk]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Proportion],
        other: Uncertain[AngularMomentum] | AngularMomentum,
    ) -> Uncertain[AngularMomentum]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Proportion],
        other: Uncertain[AngularVelocity] | AngularVelocity,
    ) -> Uncertain[AngularVelocity]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Proportion],
        other: Uncertain[AngularVelocitySquared] | AngularVelocitySquared,
    ) -> Uncertain[AngularVelocitySquared]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Proportion],
        other: Uncertain[ApparentPower] | ApparentPower,
    ) -> Uncertain[ApparentPower]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Proportion], other: Uncertain[Area] | Area
    ) -> Uncertain[Area]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Proportion], other: Uncertain[BaudRate] | BaudRate
    ) -> Uncertain[BaudRate]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Proportion],
        other: Uncertain[Capacitance] | Capacitance,
    ) -> Uncertain[Capacitance]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Proportion],
        other: Uncertain[CatalyticActivity] | CatalyticActivity,
    ) -> Uncertain[CatalyticActivity]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Proportion], other: Uncertain[Charge] | Charge
    ) -> Uncertain[Charge]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Proportion],
        other: Uncertain[Conductance] | Conductance,
    ) -> Uncertain[Conductance]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Proportion], other: Uncertain[Current] | Current
    ) -> Uncertain[Current]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Proportion],
        other: Uncertain[CurrentDensity] | CurrentDensity,
    ) -> Uncertain[CurrentDensity]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Proportion],
        other: Uncertain[CurrentSquared] | CurrentSquared,
    ) -> Uncertain[CurrentSquared]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Proportion], other: Uncertain[Data] | Data
    ) -> Uncertain[Data]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Proportion], other: Uncertain[DataRate] | DataRate
    ) -> Uncertain[DataRate]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Proportion], other: Uncertain[Density] | Density
    ) -> Uncertain[Density]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Proportion],
        other: Uncertain[DynamicViscosity] | DynamicViscosity,
    ) -> Uncertain[DynamicViscosity]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Proportion],
        other: Uncertain[ElectricFieldStrength] | ElectricFieldStrength,
    ) -> Uncertain[ElectricFieldStrength]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Proportion],
        other: Uncertain[ElectricFieldStrengthSquared] | ElectricFieldStrengthSquared,
    ) -> Uncertain[ElectricFieldStrengthSquared]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Proportion],
        other: Uncertain[ElectricFluxDensity] | ElectricFluxDensity,
    ) -> Uncertain[ElectricFluxDensity]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Proportion],
        other: Uncertain[ElectricalConductivity] | ElectricalConductivity,
    ) -> Uncertain[ElectricalConductivity]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Proportion],
        other: Uncertain[ElectricalResistivity] | ElectricalResistivity,
    ) -> Uncertain[ElectricalResistivity]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Proportion], other: Uncertain[Energy] | Energy
    ) -> Uncertain[Energy]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Proportion],
        other: Uncertain[EnergyDensity] | EnergyDensity,
    ) -> Uncertain[EnergyDensity]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Proportion],
        other: Uncertain[EntitiesPerAmount] | EntitiesPerAmount,
    ) -> Uncertain[EntitiesPerAmount]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Proportion], other: Uncertain[Entropy] | Entropy
    ) -> Uncertain[Entropy]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Proportion],
        other: Uncertain[EquivalentDose] | EquivalentDose,
    ) -> Uncertain[EquivalentDose]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Proportion],
        other: Uncertain[EquivalentDoseRate] | EquivalentDoseRate,
    ) -> Uncertain[EquivalentDoseRate]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Proportion], other: Uncertain[Exposure] | Exposure
    ) -> Uncertain[Exposure]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Proportion],
        other: Uncertain[ExposureRate] | ExposureRate,
    ) -> Uncertain[ExposureRate]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Proportion],
        other: Uncertain[FirstMomentOfMass] | FirstMomentOfMass,
    ) -> Uncertain[FirstMomentOfMass]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Proportion], other: Uncertain[Fluence] | Fluence
    ) -> Uncertain[Fluence]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Proportion], other: Uncertain[Force] | Force
    ) -> Uncertain[Force]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Proportion], other: Uncertain[Frequency] | Frequency
    ) -> Uncertain[Frequency]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Proportion],
        other: Uncertain[FrequencyDrift] | FrequencyDrift,
    ) -> Uncertain[FrequencyDrift]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Proportion],
        other: Uncertain[FrequencySquared] | FrequencySquared,
    ) -> Uncertain[FrequencySquared]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Proportion],
        other: Uncertain[FuelConsumption] | FuelConsumption,
    ) -> Uncertain[FuelConsumption]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Proportion],
        other: Uncertain[FuelEconomy] | FuelEconomy,
    ) -> Uncertain[FuelEconomy]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Proportion],
        other: Uncertain[HeatCapacity] | HeatCapacity,
    ) -> Uncertain[HeatCapacity]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Proportion], other: Uncertain[HeatFlux] | HeatFlux
    ) -> Uncertain[HeatFlux]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Proportion],
        other: Uncertain[HeatingRate] | HeatingRate,
    ) -> Uncertain[HeatingRate]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Proportion],
        other: Uncertain[Illuminance] | Illuminance,
    ) -> Uncertain[Illuminance]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Proportion], other: Uncertain[Impedance] | Impedance
    ) -> Uncertain[Impedance]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Proportion], other: Uncertain[Impulse] | Impulse
    ) -> Uncertain[Impulse]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Proportion], other: Uncertain[Inductance] | Inductance
    ) -> Uncertain[Inductance]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Proportion], other: Uncertain[Jerk] | Jerk
    ) -> Uncertain[Jerk]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Proportion],
        other: Uncertain[KinematicViscosity] | KinematicViscosity,
    ) -> Uncertain[KinematicViscosity]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Proportion], other: Uncertain[Length] | Length
    ) -> Uncertain[Length]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Proportion],
        other: Uncertain[LengthTemperature] | LengthTemperature,
    ) -> Uncertain[LengthTemperature]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Proportion],
        other: Uncertain[LinearChargeDensity] | LinearChargeDensity,
    ) -> Uncertain[LinearChargeDensity]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Proportion], other: Uncertain[Luminance] | Luminance
    ) -> Uncertain[Luminance]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Proportion],
        other: Uncertain[LuminousEfficacy] | LuminousEfficacy,
    ) -> Uncertain[LuminousEfficacy]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Proportion],
        other: Uncertain[LuminousEnergy] | LuminousEnergy,
    ) -> Uncertain[LuminousEnergy]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Proportion],
        other: Uncertain[LuminousExposure] | LuminousExposure,
    ) -> Uncertain[LuminousExposure]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Proportion],
        other: Uncertain[LuminousFlux] | LuminousFlux,
    ) -> Uncertain[LuminousFlux]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Proportion],
        other: Uncertain[LuminousIntensity] | LuminousIntensity,
    ) -> Uncertain[LuminousIntensity]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Proportion],
        other: Uncertain[MagneticFieldStrength] | MagneticFieldStrength,
    ) -> Uncertain[MagneticFieldStrength]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Proportion],
        other: Uncertain[MagneticFlux] | MagneticFlux,
    ) -> Uncertain[MagneticFlux]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Proportion],
        other: Uncertain[MagneticFluxDensity] | MagneticFluxDensity,
    ) -> Uncertain[MagneticFluxDensity]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Proportion],
        other: Uncertain[Magnetization] | Magnetization,
    ) -> Uncertain[Magnetization]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Proportion], other: Uncertain[Mass] | Mass
    ) -> Uncertain[Mass]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Proportion],
        other: Uncertain[MassFlowRate] | MassFlowRate,
    ) -> Uncertain[MassFlowRate]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Proportion], other: Uncertain[Molality] | Molality
    ) -> Uncertain[Molality]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Proportion],
        other: Uncertain[MolarCharge] | MolarCharge,
    ) -> Uncertain[MolarCharge]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Proportion],
        other: Uncertain[MolarConcentration] | MolarConcentration,
    ) -> Uncertain[MolarConcentration]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Proportion],
        other: Uncertain[MolarEnergy] | MolarEnergy,
    ) -> Uncertain[MolarEnergy]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Proportion],
        other: Uncertain[MolarEntropy] | MolarEntropy,
    ) -> Uncertain[MolarEntropy]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Proportion],
        other: Uncertain[MolarFlowRate] | MolarFlowRate,
    ) -> Uncertain[MolarFlowRate]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Proportion],
        other: Uncertain[MolarHeatCapacity] | MolarHeatCapacity,
    ) -> Uncertain[MolarHeatCapacity]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Proportion], other: Uncertain[MolarMass] | MolarMass
    ) -> Uncertain[MolarMass]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Proportion],
        other: Uncertain[MolarVolume] | MolarVolume,
    ) -> Uncertain[MolarVolume]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Proportion],
        other: Uncertain[MomentOfInertia] | MomentOfInertia,
    ) -> Uncertain[MomentOfInertia]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Proportion], other: Uncertain[Momentum] | Momentum
    ) -> Uncertain[Momentum]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Proportion],
        other: Uncertain[Permeability] | Permeability,
    ) -> Uncertain[Permeability]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Proportion],
        other: Uncertain[Permittivity] | Permittivity,
    ) -> Uncertain[Permittivity]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Proportion], other: Uncertain[Power] | Power
    ) -> Uncertain[Power]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Proportion], other: Uncertain[Pressure] | Pressure
    ) -> Uncertain[Pressure]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Proportion], other: Uncertain[Proportion] | Proportion
    ) -> Uncertain[Proportion]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Proportion], other: Uncertain[Reactance] | Reactance
    ) -> Uncertain[Reactance]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Proportion],
        other: Uncertain[ReactivePower] | ReactivePower,
    ) -> Uncertain[ReactivePower]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Proportion],
        other: Uncertain[ReciprocalArea] | ReciprocalArea,
    ) -> Uncertain[ReciprocalArea]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Proportion],
        other: Uncertain[ReciprocalTemperature] | ReciprocalTemperature,
    ) -> Uncertain[ReciprocalTemperature]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Proportion], other: Uncertain[Resistance] | Resistance
    ) -> Uncertain[Resistance]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Proportion],
        other: Uncertain[ResistancePerLength] | ResistancePerLength,
    ) -> Uncertain[ResistancePerLength]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Proportion], other: Uncertain[SampleRate] | SampleRate
    ) -> Uncertain[SampleRate]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Proportion],
        other: Uncertain[SamplingPeriod] | SamplingPeriod,
    ) -> Uncertain[SamplingPeriod]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Proportion], other: Uncertain[Snap] | Snap
    ) -> Uncertain[Snap]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Proportion], other: Uncertain[SolidAngle] | SolidAngle
    ) -> Uncertain[SolidAngle]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Proportion],
        other: Uncertain[SpecificActivity] | SpecificActivity,
    ) -> Uncertain[SpecificActivity]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Proportion],
        other: Uncertain[SpecificCharge] | SpecificCharge,
    ) -> Uncertain[SpecificCharge]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Proportion],
        other: Uncertain[SpecificCurrent] | SpecificCurrent,
    ) -> Uncertain[SpecificCurrent]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Proportion],
        other: Uncertain[SpecificEnergy] | SpecificEnergy,
    ) -> Uncertain[SpecificEnergy]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Proportion],
        other: Uncertain[SpecificEntropy] | SpecificEntropy,
    ) -> Uncertain[SpecificEntropy]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Proportion],
        other: Uncertain[SpecificHeatCapacity] | SpecificHeatCapacity,
    ) -> Uncertain[SpecificHeatCapacity]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Proportion],
        other: Uncertain[SpecificPower] | SpecificPower,
    ) -> Uncertain[SpecificPower]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Proportion], other: Uncertain[Stress] | Stress
    ) -> Uncertain[Stress]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Proportion],
        other: Uncertain[SurfaceActivity] | SurfaceActivity,
    ) -> Uncertain[SurfaceActivity]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Proportion],
        other: Uncertain[SurfaceChargeDensity] | SurfaceChargeDensity,
    ) -> Uncertain[SurfaceChargeDensity]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Proportion],
        other: Uncertain[SurfaceTension] | SurfaceTension,
    ) -> Uncertain[SurfaceTension]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Proportion],
        other: Uncertain[TemperatureDelta] | TemperatureDelta,
    ) -> Uncertain[TemperatureDelta]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Proportion],
        other: Uncertain[TemperatureGradient] | TemperatureGradient,
    ) -> Uncertain[TemperatureGradient]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Proportion],
        other: Uncertain[ThermalConductance] | ThermalConductance,
    ) -> Uncertain[ThermalConductance]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Proportion],
        other: Uncertain[ThermalConductivity] | ThermalConductivity,
    ) -> Uncertain[ThermalConductivity]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Proportion],
        other: Uncertain[ThermalResistance] | ThermalResistance,
    ) -> Uncertain[ThermalResistance]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Proportion], other: Uncertain[Time] | Time
    ) -> Uncertain[Time]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Proportion], other: Uncertain[TimeCubed] | TimeCubed
    ) -> Uncertain[TimeCubed]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Proportion],
        other: Uncertain[TimeFourthPower] | TimeFourthPower,
    ) -> Uncertain[TimeFourthPower]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Proportion],
        other: Uncertain[TimeSquared] | TimeSquared,
    ) -> Uncertain[TimeSquared]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Proportion], other: Uncertain[Torque] | Torque
    ) -> Uncertain[Torque]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Proportion], other: Uncertain[Velocity] | Velocity
    ) -> Uncertain[Velocity]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Proportion],
        other: Uncertain[VelocitySquared] | VelocitySquared,
    ) -> Uncertain[VelocitySquared]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Proportion], other: Uncertain[Voltage] | Voltage
    ) -> Uncertain[Voltage]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Proportion],
        other: Uncertain[VoltageSquared] | VoltageSquared,
    ) -> Uncertain[VoltageSquared]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Proportion], other: Uncertain[Volume] | Volume
    ) -> Uncertain[Volume]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Proportion],
        other: Uncertain[VolumeChargeDensity] | VolumeChargeDensity,
    ) -> Uncertain[VolumeChargeDensity]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Proportion],
        other: Uncertain[VolumetricFlowRate] | VolumetricFlowRate,
    ) -> Uncertain[VolumetricFlowRate]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Reactance], other: Uncertain[Proportion] | Proportion
    ) -> Uncertain[Reactance]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[ReactivePower],
        other: Uncertain[Proportion] | Proportion,
    ) -> Uncertain[ReactivePower]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[ReciprocalArea], other: Uncertain[Charge] | Charge
    ) -> Uncertain[SurfaceChargeDensity]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[ReciprocalArea], other: Uncertain[Current] | Current
    ) -> Uncertain[CurrentDensity]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[ReciprocalArea],
        other: Uncertain[ElectricalResistivity] | ElectricalResistivity,
    ) -> Uncertain[ResistancePerLength]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[ReciprocalArea], other: Uncertain[Energy] | Energy
    ) -> Uncertain[SurfaceTension]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[ReciprocalArea],
        other: Uncertain[Frequency] | Frequency,
    ) -> Uncertain[SurfaceActivity]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[ReciprocalArea], other: Uncertain[Impulse] | Impulse
    ) -> Uncertain[DynamicViscosity]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[ReciprocalArea],
        other: Uncertain[KinematicViscosity] | KinematicViscosity,
    ) -> Uncertain[Frequency]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[ReciprocalArea],
        other: Uncertain[LengthTemperature] | LengthTemperature,
    ) -> Uncertain[TemperatureGradient]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[ReciprocalArea],
        other: Uncertain[LinearChargeDensity] | LinearChargeDensity,
    ) -> Uncertain[VolumeChargeDensity]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[ReciprocalArea],
        other: Uncertain[LuminousEnergy] | LuminousEnergy,
    ) -> Uncertain[LuminousExposure]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[ReciprocalArea],
        other: Uncertain[LuminousFlux] | LuminousFlux,
    ) -> Uncertain[Illuminance]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[ReciprocalArea],
        other: Uncertain[LuminousIntensity] | LuminousIntensity,
    ) -> Uncertain[Luminance]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[ReciprocalArea],
        other: Uncertain[MagneticFlux] | MagneticFlux,
    ) -> Uncertain[MagneticFluxDensity]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[ReciprocalArea], other: Uncertain[Momentum] | Momentum
    ) -> Uncertain[DynamicViscosity]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[ReciprocalArea], other: Uncertain[Power] | Power
    ) -> Uncertain[HeatFlux]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[ReciprocalArea],
        other: Uncertain[Proportion] | Proportion,
    ) -> Uncertain[ReciprocalArea]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[ReciprocalArea],
        other: Uncertain[SpecificEnergy] | SpecificEnergy,
    ) -> Uncertain[FrequencySquared]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[ReciprocalArea],
        other: Uncertain[VelocitySquared] | VelocitySquared,
    ) -> Uncertain[FrequencySquared]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[ReciprocalArea],
        other: Uncertain[VoltageSquared] | VoltageSquared,
    ) -> Uncertain[ElectricFieldStrengthSquared]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[ReciprocalArea], other: Uncertain[Volume] | Volume
    ) -> Uncertain[Length]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[ReciprocalArea],
        other: Uncertain[VolumetricFlowRate] | VolumetricFlowRate,
    ) -> Uncertain[Velocity]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[ReciprocalTemperature],
        other: Uncertain[Energy] | Energy,
    ) -> Uncertain[HeatCapacity]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[ReciprocalTemperature],
        other: Uncertain[HeatingRate] | HeatingRate,
    ) -> Uncertain[Frequency]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[ReciprocalTemperature],
        other: Uncertain[LengthTemperature] | LengthTemperature,
    ) -> Uncertain[Length]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[ReciprocalTemperature],
        other: Uncertain[MolarEnergy] | MolarEnergy,
    ) -> Uncertain[MolarHeatCapacity]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[ReciprocalTemperature],
        other: Uncertain[Power] | Power,
    ) -> Uncertain[ThermalConductance]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[ReciprocalTemperature],
        other: Uncertain[Proportion] | Proportion,
    ) -> Uncertain[ReciprocalTemperature]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[ReciprocalTemperature],
        other: Uncertain[SpecificEnergy] | SpecificEnergy,
    ) -> Uncertain[SpecificHeatCapacity]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[ReciprocalTemperature],
        other: Uncertain[VelocitySquared] | VelocitySquared,
    ) -> Uncertain[SpecificHeatCapacity]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Resistance],
        other: Uncertain[Capacitance] | Capacitance,
    ) -> Uncertain[Time]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Resistance], other: Uncertain[Charge] | Charge
    ) -> Uncertain[MagneticFlux]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Resistance], other: Uncertain[Current] | Current
    ) -> Uncertain[Voltage]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Resistance],
        other: Uncertain[CurrentSquared] | CurrentSquared,
    ) -> Uncertain[Power]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Resistance], other: Uncertain[HeatFlux] | HeatFlux
    ) -> Uncertain[ElectricFieldStrengthSquared]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Resistance], other: Uncertain[Length] | Length
    ) -> Uncertain[ElectricalResistivity]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Resistance],
        other: Uncertain[MagneticFieldStrength] | MagneticFieldStrength,
    ) -> Uncertain[ElectricFieldStrength]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Resistance], other: Uncertain[Power] | Power
    ) -> Uncertain[VoltageSquared]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Resistance], other: Uncertain[Proportion] | Proportion
    ) -> Uncertain[Resistance]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Resistance],
        other: Uncertain[SurfaceChargeDensity] | SurfaceChargeDensity,
    ) -> Uncertain[MagneticFluxDensity]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Resistance], other: Uncertain[Time] | Time
    ) -> Uncertain[Inductance]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[ResistancePerLength], other: Uncertain[Area] | Area
    ) -> Uncertain[ElectricalResistivity]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[ResistancePerLength],
        other: Uncertain[Current] | Current,
    ) -> Uncertain[ElectricFieldStrength]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[ResistancePerLength],
        other: Uncertain[ElectricalConductivity] | ElectricalConductivity,
    ) -> Uncertain[ReciprocalArea]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[ResistancePerLength],
        other: Uncertain[Length] | Length,
    ) -> Uncertain[Resistance]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[ResistancePerLength],
        other: Uncertain[LinearChargeDensity] | LinearChargeDensity,
    ) -> Uncertain[MagneticFluxDensity]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[ResistancePerLength],
        other: Uncertain[Proportion] | Proportion,
    ) -> Uncertain[ResistancePerLength]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[ResistancePerLength], other: Uncertain[Time] | Time
    ) -> Uncertain[Permeability]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[SampleRate], other: Uncertain[Proportion] | Proportion
    ) -> Uncertain[SampleRate]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[SamplingPeriod],
        other: Uncertain[Proportion] | Proportion,
    ) -> Uncertain[SamplingPeriod]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Snap], other: Uncertain[Proportion] | Proportion
    ) -> Uncertain[Snap]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Snap], other: Uncertain[Time] | Time
    ) -> Uncertain[Jerk]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Snap], other: Uncertain[TimeCubed] | TimeCubed
    ) -> Uncertain[Velocity]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Snap],
        other: Uncertain[TimeFourthPower] | TimeFourthPower,
    ) -> Uncertain[Length]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Snap], other: Uncertain[TimeSquared] | TimeSquared
    ) -> Uncertain[Acceleration]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[SolidAngle], other: Uncertain[Luminance] | Luminance
    ) -> Uncertain[Illuminance]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[SolidAngle],
        other: Uncertain[LuminousIntensity] | LuminousIntensity,
    ) -> Uncertain[LuminousFlux]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[SolidAngle], other: Uncertain[Proportion] | Proportion
    ) -> Uncertain[SolidAngle]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[SpecificActivity], other: Uncertain[Charge] | Charge
    ) -> Uncertain[SpecificCurrent]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[SpecificActivity], other: Uncertain[Density] | Density
    ) -> Uncertain[ActivityConcentration]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[SpecificActivity], other: Uncertain[Energy] | Energy
    ) -> Uncertain[SpecificPower]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[SpecificActivity],
        other: Uncertain[FirstMomentOfMass] | FirstMomentOfMass,
    ) -> Uncertain[Velocity]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[SpecificActivity], other: Uncertain[Force] | Force
    ) -> Uncertain[Jerk]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[SpecificActivity], other: Uncertain[Impulse] | Impulse
    ) -> Uncertain[Acceleration]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[SpecificActivity], other: Uncertain[Mass] | Mass
    ) -> Uncertain[Activity]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[SpecificActivity],
        other: Uncertain[MassFlowRate] | MassFlowRate,
    ) -> Uncertain[FrequencySquared]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[SpecificActivity],
        other: Uncertain[Momentum] | Momentum,
    ) -> Uncertain[Acceleration]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[SpecificActivity],
        other: Uncertain[Proportion] | Proportion,
    ) -> Uncertain[SpecificActivity]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[SpecificCharge], other: Uncertain[Density] | Density
    ) -> Uncertain[VolumeChargeDensity]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[SpecificCharge],
        other: Uncertain[DynamicViscosity] | DynamicViscosity,
    ) -> Uncertain[MagneticFieldStrength]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[SpecificCharge],
        other: Uncertain[ElectricFieldStrength] | ElectricFieldStrength,
    ) -> Uncertain[Acceleration]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[SpecificCharge],
        other: Uncertain[Frequency] | Frequency,
    ) -> Uncertain[SpecificCurrent]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[SpecificCharge],
        other: Uncertain[MagneticFlux] | MagneticFlux,
    ) -> Uncertain[KinematicViscosity]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[SpecificCharge],
        other: Uncertain[MagneticFluxDensity] | MagneticFluxDensity,
    ) -> Uncertain[Frequency]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[SpecificCharge], other: Uncertain[Mass] | Mass
    ) -> Uncertain[Charge]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[SpecificCharge],
        other: Uncertain[MassFlowRate] | MassFlowRate,
    ) -> Uncertain[Current]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[SpecificCharge],
        other: Uncertain[MolarMass] | MolarMass,
    ) -> Uncertain[MolarCharge]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[SpecificCharge],
        other: Uncertain[Proportion] | Proportion,
    ) -> Uncertain[SpecificCharge]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[SpecificCurrent],
        other: Uncertain[ElectricFieldStrength] | ElectricFieldStrength,
    ) -> Uncertain[Jerk]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[SpecificCurrent],
        other: Uncertain[MagneticFluxDensity] | MagneticFluxDensity,
    ) -> Uncertain[FrequencySquared]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[SpecificCurrent], other: Uncertain[Mass] | Mass
    ) -> Uncertain[Current]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[SpecificCurrent],
        other: Uncertain[Proportion] | Proportion,
    ) -> Uncertain[SpecificCurrent]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[SpecificCurrent], other: Uncertain[Time] | Time
    ) -> Uncertain[SpecificCharge]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[SpecificCurrent], other: Uncertain[Voltage] | Voltage
    ) -> Uncertain[SpecificPower]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[SpecificEnergy], other: Uncertain[Density] | Density
    ) -> Uncertain[EnergyDensity]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[SpecificEnergy],
        other: Uncertain[Frequency] | Frequency,
    ) -> Uncertain[SpecificPower]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[SpecificEnergy], other: Uncertain[Mass] | Mass
    ) -> Uncertain[Energy]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[SpecificEnergy],
        other: Uncertain[MassFlowRate] | MassFlowRate,
    ) -> Uncertain[Power]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[SpecificEnergy],
        other: Uncertain[MolarMass] | MolarMass,
    ) -> Uncertain[MolarEnergy]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[SpecificEnergy],
        other: Uncertain[Proportion] | Proportion,
    ) -> Uncertain[SpecificEnergy]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[SpecificEnergy],
        other: Uncertain[ReciprocalArea] | ReciprocalArea,
    ) -> Uncertain[FrequencySquared]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[SpecificEnergy],
        other: Uncertain[ReciprocalTemperature] | ReciprocalTemperature,
    ) -> Uncertain[SpecificHeatCapacity]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[SpecificEnergy], other: Uncertain[Time] | Time
    ) -> Uncertain[KinematicViscosity]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[SpecificEnergy],
        other: Uncertain[TimeSquared] | TimeSquared,
    ) -> Uncertain[Area]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[SpecificEntropy], other: Uncertain[Mass] | Mass
    ) -> Uncertain[Entropy]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[SpecificEntropy],
        other: Uncertain[Proportion] | Proportion,
    ) -> Uncertain[SpecificEntropy]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[SpecificHeatCapacity],
        other: Uncertain[DynamicViscosity] | DynamicViscosity,
    ) -> Uncertain[ThermalConductivity]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[SpecificHeatCapacity],
        other: Uncertain[HeatingRate] | HeatingRate,
    ) -> Uncertain[SpecificPower]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[SpecificHeatCapacity], other: Uncertain[Mass] | Mass
    ) -> Uncertain[HeatCapacity]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[SpecificHeatCapacity],
        other: Uncertain[MassFlowRate] | MassFlowRate,
    ) -> Uncertain[ThermalConductance]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[SpecificHeatCapacity],
        other: Uncertain[MolarMass] | MolarMass,
    ) -> Uncertain[MolarHeatCapacity]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[SpecificHeatCapacity],
        other: Uncertain[Proportion] | Proportion,
    ) -> Uncertain[SpecificHeatCapacity]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[SpecificHeatCapacity],
        other: Uncertain[TemperatureDelta] | TemperatureDelta,
    ) -> Uncertain[SpecificEnergy]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[SpecificHeatCapacity],
        other: Uncertain[TemperatureGradient] | TemperatureGradient,
    ) -> Uncertain[Acceleration]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[SpecificPower], other: Uncertain[Mass] | Mass
    ) -> Uncertain[Power]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[SpecificPower],
        other: Uncertain[Proportion] | Proportion,
    ) -> Uncertain[SpecificPower]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[SpecificPower], other: Uncertain[Time] | Time
    ) -> Uncertain[SpecificEnergy]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[SpecificPower],
        other: Uncertain[TimeCubed] | TimeCubed,
    ) -> Uncertain[Area]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[SpecificPower],
        other: Uncertain[TimeSquared] | TimeSquared,
    ) -> Uncertain[KinematicViscosity]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Stress], other: Uncertain[Proportion] | Proportion
    ) -> Uncertain[Stress]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Stress], other: Uncertain[Time] | Time
    ) -> Uncertain[DynamicViscosity]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[SurfaceActivity], other: Uncertain[Area] | Area
    ) -> Uncertain[Activity]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[SurfaceActivity], other: Uncertain[Charge] | Charge
    ) -> Uncertain[CurrentDensity]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[SurfaceActivity], other: Uncertain[Energy] | Energy
    ) -> Uncertain[HeatFlux]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[SurfaceActivity],
        other: Uncertain[FirstMomentOfMass] | FirstMomentOfMass,
    ) -> Uncertain[DynamicViscosity]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[SurfaceActivity],
        other: Uncertain[KinematicViscosity] | KinematicViscosity,
    ) -> Uncertain[FrequencySquared]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[SurfaceActivity],
        other: Uncertain[LuminousEnergy] | LuminousEnergy,
    ) -> Uncertain[Illuminance]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[SurfaceActivity],
        other: Uncertain[Proportion] | Proportion,
    ) -> Uncertain[SurfaceActivity]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[SurfaceActivity], other: Uncertain[Time] | Time
    ) -> Uncertain[ReciprocalArea]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[SurfaceActivity], other: Uncertain[Volume] | Volume
    ) -> Uncertain[Velocity]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[SurfaceActivity],
        other: Uncertain[VolumetricFlowRate] | VolumetricFlowRate,
    ) -> Uncertain[Acceleration]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[SurfaceChargeDensity], other: Uncertain[Area] | Area
    ) -> Uncertain[Charge]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[SurfaceChargeDensity],
        other: Uncertain[Frequency] | Frequency,
    ) -> Uncertain[CurrentDensity]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[SurfaceChargeDensity],
        other: Uncertain[KinematicViscosity] | KinematicViscosity,
    ) -> Uncertain[Current]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[SurfaceChargeDensity],
        other: Uncertain[Length] | Length,
    ) -> Uncertain[LinearChargeDensity]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[SurfaceChargeDensity],
        other: Uncertain[MagneticFlux] | MagneticFlux,
    ) -> Uncertain[MassFlowRate]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[SurfaceChargeDensity],
        other: Uncertain[Proportion] | Proportion,
    ) -> Uncertain[SurfaceChargeDensity]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[SurfaceChargeDensity],
        other: Uncertain[Resistance] | Resistance,
    ) -> Uncertain[MagneticFluxDensity]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[SurfaceChargeDensity],
        other: Uncertain[Velocity] | Velocity,
    ) -> Uncertain[MagneticFieldStrength]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[SurfaceChargeDensity],
        other: Uncertain[Voltage] | Voltage,
    ) -> Uncertain[SurfaceTension]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[SurfaceTension], other: Uncertain[Area] | Area
    ) -> Uncertain[Energy]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[SurfaceTension],
        other: Uncertain[Frequency] | Frequency,
    ) -> Uncertain[HeatFlux]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[SurfaceTension],
        other: Uncertain[KinematicViscosity] | KinematicViscosity,
    ) -> Uncertain[Power]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[SurfaceTension], other: Uncertain[Length] | Length
    ) -> Uncertain[Force]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[SurfaceTension],
        other: Uncertain[LuminousEfficacy] | LuminousEfficacy,
    ) -> Uncertain[LuminousExposure]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[SurfaceTension],
        other: Uncertain[Proportion] | Proportion,
    ) -> Uncertain[SurfaceTension]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[SurfaceTension], other: Uncertain[Time] | Time
    ) -> Uncertain[MassFlowRate]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[SurfaceTension],
        other: Uncertain[TimeSquared] | TimeSquared,
    ) -> Uncertain[Mass]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[TemperatureDelta],
        other: Uncertain[Frequency] | Frequency,
    ) -> Uncertain[HeatingRate]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[TemperatureDelta],
        other: Uncertain[HeatCapacity] | HeatCapacity,
    ) -> Uncertain[Energy]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[TemperatureDelta], other: Uncertain[Length] | Length
    ) -> Uncertain[LengthTemperature]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[TemperatureDelta],
        other: Uncertain[MolarHeatCapacity] | MolarHeatCapacity,
    ) -> Uncertain[MolarEnergy]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[TemperatureDelta],
        other: Uncertain[Proportion] | Proportion,
    ) -> Uncertain[TemperatureDelta]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[TemperatureDelta],
        other: Uncertain[SpecificHeatCapacity] | SpecificHeatCapacity,
    ) -> Uncertain[SpecificEnergy]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[TemperatureDelta],
        other: Uncertain[ThermalConductance] | ThermalConductance,
    ) -> Uncertain[Power]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[TemperatureGradient], other: Uncertain[Area] | Area
    ) -> Uncertain[LengthTemperature]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[TemperatureGradient],
        other: Uncertain[HeatCapacity] | HeatCapacity,
    ) -> Uncertain[Force]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[TemperatureGradient],
        other: Uncertain[Length] | Length,
    ) -> Uncertain[TemperatureDelta]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[TemperatureGradient],
        other: Uncertain[Proportion] | Proportion,
    ) -> Uncertain[TemperatureGradient]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[TemperatureGradient],
        other: Uncertain[SpecificHeatCapacity] | SpecificHeatCapacity,
    ) -> Uncertain[Acceleration]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[TemperatureGradient],
        other: Uncertain[ThermalConductivity] | ThermalConductivity,
    ) -> Uncertain[HeatFlux]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[TemperatureGradient],
        other: Uncertain[Velocity] | Velocity,
    ) -> Uncertain[HeatingRate]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[ThermalConductance],
        other: Uncertain[Proportion] | Proportion,
    ) -> Uncertain[ThermalConductance]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[ThermalConductance],
        other: Uncertain[TemperatureDelta] | TemperatureDelta,
    ) -> Uncertain[Power]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[ThermalConductance], other: Uncertain[Time] | Time
    ) -> Uncertain[HeatCapacity]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[ThermalConductivity],
        other: Uncertain[Length] | Length,
    ) -> Uncertain[ThermalConductance]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[ThermalConductivity],
        other: Uncertain[LengthTemperature] | LengthTemperature,
    ) -> Uncertain[Power]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[ThermalConductivity],
        other: Uncertain[Proportion] | Proportion,
    ) -> Uncertain[ThermalConductivity]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[ThermalConductivity],
        other: Uncertain[TemperatureGradient] | TemperatureGradient,
    ) -> Uncertain[HeatFlux]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[ThermalResistance],
        other: Uncertain[HeatCapacity] | HeatCapacity,
    ) -> Uncertain[Time]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[ThermalResistance], other: Uncertain[Power] | Power
    ) -> Uncertain[TemperatureDelta]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[ThermalResistance],
        other: Uncertain[Proportion] | Proportion,
    ) -> Uncertain[ThermalResistance]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Time],
        other: Uncertain[AbsorbedDoseRate] | AbsorbedDoseRate,
    ) -> Uncertain[AbsorbedDose]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Time], other: Uncertain[Acceleration] | Acceleration
    ) -> Uncertain[Velocity]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Time],
        other: Uncertain[AngularAcceleration] | AngularAcceleration,
    ) -> Uncertain[AngularVelocity]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Time], other: Uncertain[AngularJerk] | AngularJerk
    ) -> Uncertain[AngularAcceleration]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Time],
        other: Uncertain[AngularVelocity] | AngularVelocity,
    ) -> Uncertain[AngularDisplacement]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Time], other: Uncertain[Conductance] | Conductance
    ) -> Uncertain[Capacitance]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Time], other: Uncertain[Current] | Current
    ) -> Uncertain[Charge]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Time],
        other: Uncertain[CurrentDensity] | CurrentDensity,
    ) -> Uncertain[SurfaceChargeDensity]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Time], other: Uncertain[DataRate] | DataRate
    ) -> Uncertain[Data]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Time],
        other: Uncertain[ElectricalConductivity] | ElectricalConductivity,
    ) -> Uncertain[Permittivity]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Time], other: Uncertain[EnergyDensity] | EnergyDensity
    ) -> Uncertain[DynamicViscosity]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Time],
        other: Uncertain[EquivalentDoseRate] | EquivalentDoseRate,
    ) -> Uncertain[EquivalentDose]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Time], other: Uncertain[ExposureRate] | ExposureRate
    ) -> Uncertain[Exposure]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Time], other: Uncertain[Force] | Force
    ) -> Uncertain[Impulse]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Time],
        other: Uncertain[FrequencyDrift] | FrequencyDrift,
    ) -> Uncertain[Frequency]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Time],
        other: Uncertain[FrequencySquared] | FrequencySquared,
    ) -> Uncertain[Frequency]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Time], other: Uncertain[HeatFlux] | HeatFlux
    ) -> Uncertain[Fluence]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Time], other: Uncertain[HeatingRate] | HeatingRate
    ) -> Uncertain[TemperatureDelta]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Time], other: Uncertain[Illuminance] | Illuminance
    ) -> Uncertain[LuminousExposure]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Time], other: Uncertain[Impulse] | Impulse
    ) -> Uncertain[FirstMomentOfMass]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Time], other: Uncertain[Jerk] | Jerk
    ) -> Uncertain[Acceleration]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Time],
        other: Uncertain[KinematicViscosity] | KinematicViscosity,
    ) -> Uncertain[Area]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Time], other: Uncertain[LuminousFlux] | LuminousFlux
    ) -> Uncertain[LuminousEnergy]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Time],
        other: Uncertain[MagneticFieldStrength] | MagneticFieldStrength,
    ) -> Uncertain[LinearChargeDensity]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Time], other: Uncertain[MassFlowRate] | MassFlowRate
    ) -> Uncertain[Mass]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Time], other: Uncertain[MolarFlowRate] | MolarFlowRate
    ) -> Uncertain[AmountOfSubstance]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Time], other: Uncertain[Momentum] | Momentum
    ) -> Uncertain[FirstMomentOfMass]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Time], other: Uncertain[Power] | Power
    ) -> Uncertain[Energy]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Time], other: Uncertain[Pressure] | Pressure
    ) -> Uncertain[DynamicViscosity]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Time], other: Uncertain[Proportion] | Proportion
    ) -> Uncertain[Time]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Time], other: Uncertain[Resistance] | Resistance
    ) -> Uncertain[Inductance]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Time],
        other: Uncertain[ResistancePerLength] | ResistancePerLength,
    ) -> Uncertain[Permeability]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Time], other: Uncertain[Snap] | Snap
    ) -> Uncertain[Jerk]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Time],
        other: Uncertain[SpecificCurrent] | SpecificCurrent,
    ) -> Uncertain[SpecificCharge]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Time],
        other: Uncertain[SpecificEnergy] | SpecificEnergy,
    ) -> Uncertain[KinematicViscosity]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Time], other: Uncertain[SpecificPower] | SpecificPower
    ) -> Uncertain[SpecificEnergy]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Time], other: Uncertain[Stress] | Stress
    ) -> Uncertain[DynamicViscosity]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Time],
        other: Uncertain[SurfaceActivity] | SurfaceActivity,
    ) -> Uncertain[ReciprocalArea]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Time],
        other: Uncertain[SurfaceTension] | SurfaceTension,
    ) -> Uncertain[MassFlowRate]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Time],
        other: Uncertain[ThermalConductance] | ThermalConductance,
    ) -> Uncertain[HeatCapacity]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Time], other: Uncertain[Time] | Time
    ) -> Uncertain[TimeSquared]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Time], other: Uncertain[TimeCubed] | TimeCubed
    ) -> Uncertain[TimeFourthPower]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Time], other: Uncertain[TimeSquared] | TimeSquared
    ) -> Uncertain[TimeCubed]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Time], other: Uncertain[Torque] | Torque
    ) -> Uncertain[AngularMomentum]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Time], other: Uncertain[Velocity] | Velocity
    ) -> Uncertain[Length]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Time],
        other: Uncertain[VelocitySquared] | VelocitySquared,
    ) -> Uncertain[KinematicViscosity]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Time], other: Uncertain[Voltage] | Voltage
    ) -> Uncertain[MagneticFlux]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Time],
        other: Uncertain[VolumetricFlowRate] | VolumetricFlowRate,
    ) -> Uncertain[Volume]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[TimeCubed],
        other: Uncertain[AngularJerk] | AngularJerk,
    ) -> Uncertain[AngularDisplacement]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[TimeCubed], other: Uncertain[Frequency] | Frequency
    ) -> Uncertain[TimeSquared]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[TimeCubed],
        other: Uncertain[FrequencySquared] | FrequencySquared,
    ) -> Uncertain[Time]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[TimeCubed], other: Uncertain[HeatFlux] | HeatFlux
    ) -> Uncertain[Mass]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[TimeCubed], other: Uncertain[Jerk] | Jerk
    ) -> Uncertain[Length]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[TimeCubed], other: Uncertain[Proportion] | Proportion
    ) -> Uncertain[TimeCubed]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[TimeCubed], other: Uncertain[Snap] | Snap
    ) -> Uncertain[Velocity]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[TimeCubed],
        other: Uncertain[SpecificPower] | SpecificPower,
    ) -> Uncertain[Area]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[TimeCubed], other: Uncertain[Time] | Time
    ) -> Uncertain[TimeFourthPower]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[TimeFourthPower],
        other: Uncertain[Frequency] | Frequency,
    ) -> Uncertain[TimeCubed]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[TimeFourthPower],
        other: Uncertain[FrequencySquared] | FrequencySquared,
    ) -> Uncertain[TimeSquared]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[TimeFourthPower],
        other: Uncertain[Proportion] | Proportion,
    ) -> Uncertain[TimeFourthPower]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[TimeFourthPower], other: Uncertain[Snap] | Snap
    ) -> Uncertain[Length]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[TimeSquared],
        other: Uncertain[Acceleration] | Acceleration,
    ) -> Uncertain[Length]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[TimeSquared],
        other: Uncertain[AngularAcceleration] | AngularAcceleration,
    ) -> Uncertain[AngularDisplacement]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[TimeSquared],
        other: Uncertain[AngularJerk] | AngularJerk,
    ) -> Uncertain[AngularVelocity]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[TimeSquared], other: Uncertain[Force] | Force
    ) -> Uncertain[FirstMomentOfMass]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[TimeSquared], other: Uncertain[Frequency] | Frequency
    ) -> Uncertain[Time]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[TimeSquared], other: Uncertain[HeatFlux] | HeatFlux
    ) -> Uncertain[MassFlowRate]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[TimeSquared], other: Uncertain[Jerk] | Jerk
    ) -> Uncertain[Velocity]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[TimeSquared],
        other: Uncertain[Proportion] | Proportion,
    ) -> Uncertain[TimeSquared]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[TimeSquared], other: Uncertain[Snap] | Snap
    ) -> Uncertain[Acceleration]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[TimeSquared],
        other: Uncertain[SpecificEnergy] | SpecificEnergy,
    ) -> Uncertain[Area]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[TimeSquared],
        other: Uncertain[SpecificPower] | SpecificPower,
    ) -> Uncertain[KinematicViscosity]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[TimeSquared],
        other: Uncertain[SurfaceTension] | SurfaceTension,
    ) -> Uncertain[Mass]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[TimeSquared], other: Uncertain[Time] | Time
    ) -> Uncertain[TimeCubed]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[TimeSquared],
        other: Uncertain[TimeSquared] | TimeSquared,
    ) -> Uncertain[TimeFourthPower]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[TimeSquared],
        other: Uncertain[VelocitySquared] | VelocitySquared,
    ) -> Uncertain[Area]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Torque],
        other: Uncertain[AngularDisplacement] | AngularDisplacement,
    ) -> Uncertain[Energy]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Torque],
        other: Uncertain[AngularVelocity] | AngularVelocity,
    ) -> Uncertain[Power]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Torque], other: Uncertain[Proportion] | Proportion
    ) -> Uncertain[Torque]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Torque], other: Uncertain[Time] | Time
    ) -> Uncertain[AngularMomentum]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Velocity],
        other: Uncertain[Acceleration] | Acceleration,
    ) -> Uncertain[SpecificPower]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Velocity],
        other: Uncertain[AngularVelocity] | AngularVelocity,
    ) -> Uncertain[Acceleration]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Velocity], other: Uncertain[Area] | Area
    ) -> Uncertain[VolumetricFlowRate]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Velocity],
        other: Uncertain[DynamicViscosity] | DynamicViscosity,
    ) -> Uncertain[SurfaceTension]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Velocity],
        other: Uncertain[EnergyDensity] | EnergyDensity,
    ) -> Uncertain[HeatFlux]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Velocity], other: Uncertain[Force] | Force
    ) -> Uncertain[Power]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Velocity], other: Uncertain[Frequency] | Frequency
    ) -> Uncertain[Acceleration]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Velocity],
        other: Uncertain[FrequencySquared] | FrequencySquared,
    ) -> Uncertain[Jerk]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Velocity], other: Uncertain[Impulse] | Impulse
    ) -> Uncertain[Energy]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Velocity], other: Uncertain[Inductance] | Inductance
    ) -> Uncertain[ElectricalResistivity]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Velocity], other: Uncertain[Length] | Length
    ) -> Uncertain[KinematicViscosity]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Velocity],
        other: Uncertain[LinearChargeDensity] | LinearChargeDensity,
    ) -> Uncertain[Current]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Velocity],
        other: Uncertain[MagneticFluxDensity] | MagneticFluxDensity,
    ) -> Uncertain[ElectricFieldStrength]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Velocity], other: Uncertain[Mass] | Mass
    ) -> Uncertain[Momentum]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Velocity],
        other: Uncertain[MassFlowRate] | MassFlowRate,
    ) -> Uncertain[Force]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Velocity], other: Uncertain[Momentum] | Momentum
    ) -> Uncertain[Energy]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Velocity],
        other: Uncertain[Permeability] | Permeability,
    ) -> Uncertain[Resistance]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Velocity],
        other: Uncertain[Permittivity] | Permittivity,
    ) -> Uncertain[Conductance]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Velocity], other: Uncertain[Pressure] | Pressure
    ) -> Uncertain[HeatFlux]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Velocity], other: Uncertain[Proportion] | Proportion
    ) -> Uncertain[Velocity]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Velocity],
        other: Uncertain[SurfaceChargeDensity] | SurfaceChargeDensity,
    ) -> Uncertain[MagneticFieldStrength]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Velocity],
        other: Uncertain[TemperatureGradient] | TemperatureGradient,
    ) -> Uncertain[HeatingRate]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Velocity], other: Uncertain[Time] | Time
    ) -> Uncertain[Length]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Velocity], other: Uncertain[Velocity] | Velocity
    ) -> Uncertain[VelocitySquared]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Velocity],
        other: Uncertain[VolumeChargeDensity] | VolumeChargeDensity,
    ) -> Uncertain[CurrentDensity]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[VelocitySquared], other: Uncertain[Density] | Density
    ) -> Uncertain[Pressure]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[VelocitySquared],
        other: Uncertain[Frequency] | Frequency,
    ) -> Uncertain[SpecificPower]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[VelocitySquared], other: Uncertain[Mass] | Mass
    ) -> Uncertain[Energy]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[VelocitySquared],
        other: Uncertain[MassFlowRate] | MassFlowRate,
    ) -> Uncertain[Power]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[VelocitySquared],
        other: Uncertain[MolarMass] | MolarMass,
    ) -> Uncertain[MolarEnergy]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[VelocitySquared],
        other: Uncertain[Proportion] | Proportion,
    ) -> Uncertain[VelocitySquared]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[VelocitySquared],
        other: Uncertain[ReciprocalArea] | ReciprocalArea,
    ) -> Uncertain[FrequencySquared]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[VelocitySquared],
        other: Uncertain[ReciprocalTemperature] | ReciprocalTemperature,
    ) -> Uncertain[SpecificHeatCapacity]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[VelocitySquared], other: Uncertain[Time] | Time
    ) -> Uncertain[KinematicViscosity]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[VelocitySquared],
        other: Uncertain[TimeSquared] | TimeSquared,
    ) -> Uncertain[Area]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Voltage], other: Uncertain[Capacitance] | Capacitance
    ) -> Uncertain[Charge]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Voltage], other: Uncertain[Charge] | Charge
    ) -> Uncertain[Energy]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Voltage], other: Uncertain[Conductance] | Conductance
    ) -> Uncertain[Current]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Voltage], other: Uncertain[Current] | Current
    ) -> Uncertain[Power]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Voltage],
        other: Uncertain[CurrentDensity] | CurrentDensity,
    ) -> Uncertain[HeatFlux]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Voltage],
        other: Uncertain[ElectricalConductivity] | ElectricalConductivity,
    ) -> Uncertain[MagneticFieldStrength]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Voltage],
        other: Uncertain[LinearChargeDensity] | LinearChargeDensity,
    ) -> Uncertain[Force]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Voltage], other: Uncertain[MolarCharge] | MolarCharge
    ) -> Uncertain[MolarEnergy]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Voltage],
        other: Uncertain[Permittivity] | Permittivity,
    ) -> Uncertain[LinearChargeDensity]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Voltage], other: Uncertain[Proportion] | Proportion
    ) -> Uncertain[Voltage]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Voltage],
        other: Uncertain[SpecificCurrent] | SpecificCurrent,
    ) -> Uncertain[SpecificPower]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Voltage],
        other: Uncertain[SurfaceChargeDensity] | SurfaceChargeDensity,
    ) -> Uncertain[SurfaceTension]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Voltage], other: Uncertain[Time] | Time
    ) -> Uncertain[MagneticFlux]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Voltage], other: Uncertain[Voltage] | Voltage
    ) -> Uncertain[VoltageSquared]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[VoltageSquared],
        other: Uncertain[Capacitance] | Capacitance,
    ) -> Uncertain[Energy]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[VoltageSquared],
        other: Uncertain[Conductance] | Conductance,
    ) -> Uncertain[Power]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[VoltageSquared],
        other: Uncertain[Permittivity] | Permittivity,
    ) -> Uncertain[Force]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[VoltageSquared],
        other: Uncertain[Proportion] | Proportion,
    ) -> Uncertain[VoltageSquared]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[VoltageSquared],
        other: Uncertain[ReciprocalArea] | ReciprocalArea,
    ) -> Uncertain[ElectricFieldStrengthSquared]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Volume],
        other: Uncertain[ActivityConcentration] | ActivityConcentration,
    ) -> Uncertain[Activity]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Volume], other: Uncertain[Density] | Density
    ) -> Uncertain[Mass]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Volume],
        other: Uncertain[EnergyDensity] | EnergyDensity,
    ) -> Uncertain[Energy]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Volume],
        other: Uncertain[EntitiesPerAmount] | EntitiesPerAmount,
    ) -> Uncertain[MolarVolume]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Volume], other: Uncertain[Frequency] | Frequency
    ) -> Uncertain[VolumetricFlowRate]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Volume], other: Uncertain[FuelEconomy] | FuelEconomy
    ) -> Uncertain[Length]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Volume],
        other: Uncertain[MolarConcentration] | MolarConcentration,
    ) -> Uncertain[AmountOfSubstance]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Volume], other: Uncertain[Pressure] | Pressure
    ) -> Uncertain[Energy]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Volume], other: Uncertain[Proportion] | Proportion
    ) -> Uncertain[Volume]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Volume],
        other: Uncertain[ReciprocalArea] | ReciprocalArea,
    ) -> Uncertain[Length]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Volume],
        other: Uncertain[SurfaceActivity] | SurfaceActivity,
    ) -> Uncertain[Velocity]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Volume],
        other: Uncertain[VolumeChargeDensity] | VolumeChargeDensity,
    ) -> Uncertain[Charge]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[VolumeChargeDensity], other: Uncertain[Area] | Area
    ) -> Uncertain[LinearChargeDensity]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[VolumeChargeDensity],
        other: Uncertain[ElectricalResistivity] | ElectricalResistivity,
    ) -> Uncertain[MagneticFluxDensity]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[VolumeChargeDensity],
        other: Uncertain[KinematicViscosity] | KinematicViscosity,
    ) -> Uncertain[MagneticFieldStrength]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[VolumeChargeDensity],
        other: Uncertain[Length] | Length,
    ) -> Uncertain[SurfaceChargeDensity]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[VolumeChargeDensity],
        other: Uncertain[MagneticFlux] | MagneticFlux,
    ) -> Uncertain[DynamicViscosity]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[VolumeChargeDensity],
        other: Uncertain[MolarVolume] | MolarVolume,
    ) -> Uncertain[MolarCharge]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[VolumeChargeDensity],
        other: Uncertain[Proportion] | Proportion,
    ) -> Uncertain[VolumeChargeDensity]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[VolumeChargeDensity],
        other: Uncertain[Velocity] | Velocity,
    ) -> Uncertain[CurrentDensity]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[VolumeChargeDensity],
        other: Uncertain[Volume] | Volume,
    ) -> Uncertain[Charge]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[VolumeChargeDensity],
        other: Uncertain[VolumetricFlowRate] | VolumetricFlowRate,
    ) -> Uncertain[Current]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[VolumetricFlowRate],
        other: Uncertain[ActivityConcentration] | ActivityConcentration,
    ) -> Uncertain[FrequencySquared]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[VolumetricFlowRate],
        other: Uncertain[Density] | Density,
    ) -> Uncertain[MassFlowRate]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[VolumetricFlowRate],
        other: Uncertain[DynamicViscosity] | DynamicViscosity,
    ) -> Uncertain[Energy]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[VolumetricFlowRate],
        other: Uncertain[EnergyDensity] | EnergyDensity,
    ) -> Uncertain[Power]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[VolumetricFlowRate],
        other: Uncertain[MolarConcentration] | MolarConcentration,
    ) -> Uncertain[MolarFlowRate]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[VolumetricFlowRate],
        other: Uncertain[Pressure] | Pressure,
    ) -> Uncertain[Power]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[VolumetricFlowRate],
        other: Uncertain[Proportion] | Proportion,
    ) -> Uncertain[VolumetricFlowRate]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[VolumetricFlowRate],
        other: Uncertain[ReciprocalArea] | ReciprocalArea,
    ) -> Uncertain[Velocity]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[VolumetricFlowRate],
        other: Uncertain[SurfaceActivity] | SurfaceActivity,
    ) -> Uncertain[Acceleration]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[VolumetricFlowRate], other: Uncertain[Time] | Time
    ) -> Uncertain[Volume]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[VolumetricFlowRate],
        other: Uncertain[VolumeChargeDensity] | VolumeChargeDensity,
    ) -> Uncertain[Current]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[AbsorbedDose], other: Numeric
    ) -> Uncertain[AbsorbedDose]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[AbsorbedDoseRate], other: Numeric
    ) -> Uncertain[AbsorbedDoseRate]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Acceleration], other: Numeric
    ) -> Uncertain[Acceleration]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Activity], other: Numeric
    ) -> Uncertain[Activity]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[ActivityConcentration], other: Numeric
    ) -> Uncertain[ActivityConcentration]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[AmountOfSubstance], other: Numeric
    ) -> Uncertain[AmountOfSubstance]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Angle], other: Numeric
    ) -> Uncertain[Angle]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[AngularAcceleration], other: Numeric
    ) -> Uncertain[AngularAcceleration]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[AngularDisplacement], other: Numeric
    ) -> Uncertain[AngularDisplacement]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[AngularJerk], other: Numeric
    ) -> Uncertain[AngularJerk]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[AngularMomentum], other: Numeric
    ) -> Uncertain[AngularMomentum]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[AngularVelocity], other: Numeric
    ) -> Uncertain[AngularVelocity]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[AngularVelocitySquared], other: Numeric
    ) -> Uncertain[AngularVelocitySquared]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[ApparentPower], other: Numeric
    ) -> Uncertain[ApparentPower]: ...
    @overload
    def __mul__(self: _UncertainOperators[Area], other: Numeric) -> Uncertain[Area]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[BaudRate], other: Numeric
    ) -> Uncertain[BaudRate]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Capacitance], other: Numeric
    ) -> Uncertain[Capacitance]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[CatalyticActivity], other: Numeric
    ) -> Uncertain[CatalyticActivity]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Charge], other: Numeric
    ) -> Uncertain[Charge]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Conductance], other: Numeric
    ) -> Uncertain[Conductance]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Current], other: Numeric
    ) -> Uncertain[Current]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[CurrentDensity], other: Numeric
    ) -> Uncertain[CurrentDensity]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[CurrentSquared], other: Numeric
    ) -> Uncertain[CurrentSquared]: ...
    @overload
    def __mul__(self: _UncertainOperators[Data], other: Numeric) -> Uncertain[Data]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[DataRate], other: Numeric
    ) -> Uncertain[DataRate]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Density], other: Numeric
    ) -> Uncertain[Density]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[DynamicViscosity], other: Numeric
    ) -> Uncertain[DynamicViscosity]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[ElectricFieldStrength], other: Numeric
    ) -> Uncertain[ElectricFieldStrength]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[ElectricFieldStrengthSquared], other: Numeric
    ) -> Uncertain[ElectricFieldStrengthSquared]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[ElectricFluxDensity], other: Numeric
    ) -> Uncertain[ElectricFluxDensity]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[ElectricalConductivity], other: Numeric
    ) -> Uncertain[ElectricalConductivity]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[ElectricalResistivity], other: Numeric
    ) -> Uncertain[ElectricalResistivity]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Energy], other: Numeric
    ) -> Uncertain[Energy]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[EnergyDensity], other: Numeric
    ) -> Uncertain[EnergyDensity]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[EntitiesPerAmount], other: Numeric
    ) -> Uncertain[EntitiesPerAmount]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Entropy], other: Numeric
    ) -> Uncertain[Entropy]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[EquivalentDose], other: Numeric
    ) -> Uncertain[EquivalentDose]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[EquivalentDoseRate], other: Numeric
    ) -> Uncertain[EquivalentDoseRate]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Exposure], other: Numeric
    ) -> Uncertain[Exposure]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[ExposureRate], other: Numeric
    ) -> Uncertain[ExposureRate]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[FirstMomentOfMass], other: Numeric
    ) -> Uncertain[FirstMomentOfMass]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Fluence], other: Numeric
    ) -> Uncertain[Fluence]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Force], other: Numeric
    ) -> Uncertain[Force]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Frequency], other: Numeric
    ) -> Uncertain[Frequency]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[FrequencyDrift], other: Numeric
    ) -> Uncertain[FrequencyDrift]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[FrequencySquared], other: Numeric
    ) -> Uncertain[FrequencySquared]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[FuelConsumption], other: Numeric
    ) -> Uncertain[FuelConsumption]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[FuelEconomy], other: Numeric
    ) -> Uncertain[FuelEconomy]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[HeatCapacity], other: Numeric
    ) -> Uncertain[HeatCapacity]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[HeatFlux], other: Numeric
    ) -> Uncertain[HeatFlux]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[HeatingRate], other: Numeric
    ) -> Uncertain[HeatingRate]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Illuminance], other: Numeric
    ) -> Uncertain[Illuminance]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Impedance], other: Numeric
    ) -> Uncertain[Impedance]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Impulse], other: Numeric
    ) -> Uncertain[Impulse]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Inductance], other: Numeric
    ) -> Uncertain[Inductance]: ...
    @overload
    def __mul__(self: _UncertainOperators[Jerk], other: Numeric) -> Uncertain[Jerk]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[KinematicViscosity], other: Numeric
    ) -> Uncertain[KinematicViscosity]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Length], other: Numeric
    ) -> Uncertain[Length]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[LengthTemperature], other: Numeric
    ) -> Uncertain[LengthTemperature]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[LinearChargeDensity], other: Numeric
    ) -> Uncertain[LinearChargeDensity]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[LogarithmicRatio], other: Numeric
    ) -> Uncertain[LogarithmicRatio]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Luminance], other: Numeric
    ) -> Uncertain[Luminance]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[LuminousEfficacy], other: Numeric
    ) -> Uncertain[LuminousEfficacy]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[LuminousEnergy], other: Numeric
    ) -> Uncertain[LuminousEnergy]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[LuminousExposure], other: Numeric
    ) -> Uncertain[LuminousExposure]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[LuminousFlux], other: Numeric
    ) -> Uncertain[LuminousFlux]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[LuminousIntensity], other: Numeric
    ) -> Uncertain[LuminousIntensity]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[MagneticFieldStrength], other: Numeric
    ) -> Uncertain[MagneticFieldStrength]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[MagneticFlux], other: Numeric
    ) -> Uncertain[MagneticFlux]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[MagneticFluxDensity], other: Numeric
    ) -> Uncertain[MagneticFluxDensity]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Magnetization], other: Numeric
    ) -> Uncertain[Magnetization]: ...
    @overload
    def __mul__(self: _UncertainOperators[Mass], other: Numeric) -> Uncertain[Mass]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[MassFlowRate], other: Numeric
    ) -> Uncertain[MassFlowRate]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Molality], other: Numeric
    ) -> Uncertain[Molality]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[MolarCharge], other: Numeric
    ) -> Uncertain[MolarCharge]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[MolarConcentration], other: Numeric
    ) -> Uncertain[MolarConcentration]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[MolarEnergy], other: Numeric
    ) -> Uncertain[MolarEnergy]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[MolarEntropy], other: Numeric
    ) -> Uncertain[MolarEntropy]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[MolarFlowRate], other: Numeric
    ) -> Uncertain[MolarFlowRate]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[MolarHeatCapacity], other: Numeric
    ) -> Uncertain[MolarHeatCapacity]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[MolarMass], other: Numeric
    ) -> Uncertain[MolarMass]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[MolarVolume], other: Numeric
    ) -> Uncertain[MolarVolume]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[MomentOfInertia], other: Numeric
    ) -> Uncertain[MomentOfInertia]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Momentum], other: Numeric
    ) -> Uncertain[Momentum]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Permeability], other: Numeric
    ) -> Uncertain[Permeability]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Permittivity], other: Numeric
    ) -> Uncertain[Permittivity]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Power], other: Numeric
    ) -> Uncertain[Power]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Pressure], other: Numeric
    ) -> Uncertain[Pressure]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Proportion], other: Numeric
    ) -> Uncertain[Proportion]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Reactance], other: Numeric
    ) -> Uncertain[Reactance]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[ReactivePower], other: Numeric
    ) -> Uncertain[ReactivePower]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[ReciprocalArea], other: Numeric
    ) -> Uncertain[ReciprocalArea]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[ReciprocalTemperature], other: Numeric
    ) -> Uncertain[ReciprocalTemperature]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Resistance], other: Numeric
    ) -> Uncertain[Resistance]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[ResistancePerLength], other: Numeric
    ) -> Uncertain[ResistancePerLength]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[SampleRate], other: Numeric
    ) -> Uncertain[SampleRate]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[SamplingPeriod], other: Numeric
    ) -> Uncertain[SamplingPeriod]: ...
    @overload
    def __mul__(self: _UncertainOperators[Snap], other: Numeric) -> Uncertain[Snap]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[SolidAngle], other: Numeric
    ) -> Uncertain[SolidAngle]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[SpecificActivity], other: Numeric
    ) -> Uncertain[SpecificActivity]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[SpecificCharge], other: Numeric
    ) -> Uncertain[SpecificCharge]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[SpecificCurrent], other: Numeric
    ) -> Uncertain[SpecificCurrent]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[SpecificEnergy], other: Numeric
    ) -> Uncertain[SpecificEnergy]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[SpecificEntropy], other: Numeric
    ) -> Uncertain[SpecificEntropy]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[SpecificHeatCapacity], other: Numeric
    ) -> Uncertain[SpecificHeatCapacity]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[SpecificPower], other: Numeric
    ) -> Uncertain[SpecificPower]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Stress], other: Numeric
    ) -> Uncertain[Stress]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[SurfaceActivity], other: Numeric
    ) -> Uncertain[SurfaceActivity]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[SurfaceChargeDensity], other: Numeric
    ) -> Uncertain[SurfaceChargeDensity]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[SurfaceTension], other: Numeric
    ) -> Uncertain[SurfaceTension]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[TemperatureDelta], other: Numeric
    ) -> Uncertain[TemperatureDelta]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[TemperatureGradient], other: Numeric
    ) -> Uncertain[TemperatureGradient]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[ThermalConductance], other: Numeric
    ) -> Uncertain[ThermalConductance]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[ThermalConductivity], other: Numeric
    ) -> Uncertain[ThermalConductivity]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[ThermalResistance], other: Numeric
    ) -> Uncertain[ThermalResistance]: ...
    @overload
    def __mul__(self: _UncertainOperators[Time], other: Numeric) -> Uncertain[Time]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[TimeCubed], other: Numeric
    ) -> Uncertain[TimeCubed]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[TimeFourthPower], other: Numeric
    ) -> Uncertain[TimeFourthPower]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[TimeSquared], other: Numeric
    ) -> Uncertain[TimeSquared]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Torque], other: Numeric
    ) -> Uncertain[Torque]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Velocity], other: Numeric
    ) -> Uncertain[Velocity]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[VelocitySquared], other: Numeric
    ) -> Uncertain[VelocitySquared]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Voltage], other: Numeric
    ) -> Uncertain[Voltage]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[VoltageSquared], other: Numeric
    ) -> Uncertain[VoltageSquared]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[Volume], other: Numeric
    ) -> Uncertain[Volume]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[VolumeChargeDensity], other: Numeric
    ) -> Uncertain[VolumeChargeDensity]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[VolumetricFlowRate], other: Numeric
    ) -> Uncertain[VolumetricFlowRate]: ...
    @overload
    def __mul__(
        self: _UncertainOperators[LinearQuantity],
        other: Uncertain[Any] | LinearQuantity | Numeric,
    ) -> Uncertain[LinearQuantity]: ...
    def __mul__(self, other: Any) -> Any:
        return self._operate("__mul__", other)

    __rmul__ = __mul__

    @overload
    def __truediv__(
        self: _UncertainOperators[AbsorbedDose],
        other: Uncertain[AbsorbedDose] | AbsorbedDose,
    ) -> Uncertain[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[AbsorbedDose],
        other: Uncertain[AbsorbedDoseRate] | AbsorbedDoseRate,
    ) -> Uncertain[Time]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[AbsorbedDose],
        other: Uncertain[Proportion] | Proportion,
    ) -> Uncertain[AbsorbedDose]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[AbsorbedDose], other: Uncertain[Time] | Time
    ) -> Uncertain[AbsorbedDoseRate]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[AbsorbedDoseRate],
        other: Uncertain[AbsorbedDoseRate] | AbsorbedDoseRate,
    ) -> Uncertain[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[AbsorbedDoseRate],
        other: Uncertain[Proportion] | Proportion,
    ) -> Uncertain[AbsorbedDoseRate]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Acceleration],
        other: Uncertain[Acceleration] | Acceleration,
    ) -> Uncertain[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Acceleration],
        other: Uncertain[AngularAcceleration] | AngularAcceleration,
    ) -> Uncertain[Length]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Acceleration],
        other: Uncertain[AngularVelocity] | AngularVelocity,
    ) -> Uncertain[Velocity]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Acceleration],
        other: Uncertain[AngularVelocitySquared] | AngularVelocitySquared,
    ) -> Uncertain[Length]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Acceleration],
        other: Uncertain[ElectricFieldStrength] | ElectricFieldStrength,
    ) -> Uncertain[SpecificCharge]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Acceleration], other: Uncertain[Frequency] | Frequency
    ) -> Uncertain[Velocity]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Acceleration],
        other: Uncertain[FrequencyDrift] | FrequencyDrift,
    ) -> Uncertain[Length]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Acceleration],
        other: Uncertain[FrequencySquared] | FrequencySquared,
    ) -> Uncertain[Length]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Acceleration], other: Uncertain[Impulse] | Impulse
    ) -> Uncertain[SpecificActivity]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Acceleration], other: Uncertain[Jerk] | Jerk
    ) -> Uncertain[Time]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Acceleration], other: Uncertain[Length] | Length
    ) -> Uncertain[FrequencySquared]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Acceleration], other: Uncertain[Momentum] | Momentum
    ) -> Uncertain[SpecificActivity]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Acceleration],
        other: Uncertain[Proportion] | Proportion,
    ) -> Uncertain[Acceleration]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Acceleration], other: Uncertain[Snap] | Snap
    ) -> Uncertain[TimeSquared]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Acceleration],
        other: Uncertain[SpecificCharge] | SpecificCharge,
    ) -> Uncertain[ElectricFieldStrength]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Acceleration],
        other: Uncertain[SpecificHeatCapacity] | SpecificHeatCapacity,
    ) -> Uncertain[TemperatureGradient]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Acceleration],
        other: Uncertain[SurfaceActivity] | SurfaceActivity,
    ) -> Uncertain[VolumetricFlowRate]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Acceleration],
        other: Uncertain[TemperatureGradient] | TemperatureGradient,
    ) -> Uncertain[SpecificHeatCapacity]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Acceleration], other: Uncertain[Time] | Time
    ) -> Uncertain[Jerk]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Acceleration],
        other: Uncertain[TimeSquared] | TimeSquared,
    ) -> Uncertain[Snap]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Acceleration], other: Uncertain[Velocity] | Velocity
    ) -> Uncertain[Frequency]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Acceleration],
        other: Uncertain[VolumetricFlowRate] | VolumetricFlowRate,
    ) -> Uncertain[SurfaceActivity]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Activity], other: Uncertain[Activity] | Activity
    ) -> Uncertain[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Activity],
        other: Uncertain[ActivityConcentration] | ActivityConcentration,
    ) -> Uncertain[Volume]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Activity], other: Uncertain[Area] | Area
    ) -> Uncertain[SurfaceActivity]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Activity], other: Uncertain[Mass] | Mass
    ) -> Uncertain[SpecificActivity]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Activity], other: Uncertain[Proportion] | Proportion
    ) -> Uncertain[Activity]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Activity],
        other: Uncertain[SpecificActivity] | SpecificActivity,
    ) -> Uncertain[Mass]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Activity],
        other: Uncertain[SurfaceActivity] | SurfaceActivity,
    ) -> Uncertain[Area]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Activity], other: Uncertain[Volume] | Volume
    ) -> Uncertain[ActivityConcentration]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[ActivityConcentration],
        other: Uncertain[ActivityConcentration] | ActivityConcentration,
    ) -> Uncertain[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[ActivityConcentration],
        other: Uncertain[Density] | Density,
    ) -> Uncertain[SpecificActivity]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[ActivityConcentration],
        other: Uncertain[Proportion] | Proportion,
    ) -> Uncertain[ActivityConcentration]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[ActivityConcentration],
        other: Uncertain[SpecificActivity] | SpecificActivity,
    ) -> Uncertain[Density]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[AmountOfSubstance],
        other: Uncertain[AmountOfSubstance] | AmountOfSubstance,
    ) -> Uncertain[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[AmountOfSubstance], other: Uncertain[Mass] | Mass
    ) -> Uncertain[Molality]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[AmountOfSubstance],
        other: Uncertain[Molality] | Molality,
    ) -> Uncertain[Mass]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[AmountOfSubstance],
        other: Uncertain[MolarConcentration] | MolarConcentration,
    ) -> Uncertain[Volume]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[AmountOfSubstance],
        other: Uncertain[MolarFlowRate] | MolarFlowRate,
    ) -> Uncertain[Time]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[AmountOfSubstance],
        other: Uncertain[Proportion] | Proportion,
    ) -> Uncertain[AmountOfSubstance]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[AmountOfSubstance], other: Uncertain[Time] | Time
    ) -> Uncertain[MolarFlowRate]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[AmountOfSubstance], other: Uncertain[Volume] | Volume
    ) -> Uncertain[MolarConcentration]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[AngularAcceleration],
        other: Uncertain[AngularAcceleration] | AngularAcceleration,
    ) -> Uncertain[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[AngularAcceleration],
        other: Uncertain[AngularDisplacement] | AngularDisplacement,
    ) -> Uncertain[FrequencySquared]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[AngularAcceleration],
        other: Uncertain[AngularJerk] | AngularJerk,
    ) -> Uncertain[Time]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[AngularAcceleration],
        other: Uncertain[AngularVelocity] | AngularVelocity,
    ) -> Uncertain[Frequency]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[AngularAcceleration],
        other: Uncertain[Frequency] | Frequency,
    ) -> Uncertain[AngularVelocity]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[AngularAcceleration],
        other: Uncertain[FrequencySquared] | FrequencySquared,
    ) -> Uncertain[AngularDisplacement]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[AngularAcceleration],
        other: Uncertain[Proportion] | Proportion,
    ) -> Uncertain[AngularAcceleration]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[AngularAcceleration], other: Uncertain[Time] | Time
    ) -> Uncertain[AngularJerk]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[AngularDisplacement],
        other: Uncertain[AngularAcceleration] | AngularAcceleration,
    ) -> Uncertain[TimeSquared]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[AngularDisplacement],
        other: Uncertain[AngularDisplacement] | AngularDisplacement,
    ) -> Uncertain[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[AngularDisplacement],
        other: Uncertain[AngularJerk] | AngularJerk,
    ) -> Uncertain[TimeCubed]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[AngularDisplacement],
        other: Uncertain[AngularVelocity] | AngularVelocity,
    ) -> Uncertain[Time]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[AngularDisplacement],
        other: Uncertain[Proportion] | Proportion,
    ) -> Uncertain[AngularDisplacement]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[AngularDisplacement], other: Uncertain[Time] | Time
    ) -> Uncertain[AngularVelocity]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[AngularDisplacement],
        other: Uncertain[TimeCubed] | TimeCubed,
    ) -> Uncertain[AngularJerk]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[AngularDisplacement],
        other: Uncertain[TimeSquared] | TimeSquared,
    ) -> Uncertain[AngularAcceleration]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[AngularJerk],
        other: Uncertain[AngularAcceleration] | AngularAcceleration,
    ) -> Uncertain[Frequency]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[AngularJerk],
        other: Uncertain[AngularJerk] | AngularJerk,
    ) -> Uncertain[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[AngularJerk],
        other: Uncertain[AngularVelocity] | AngularVelocity,
    ) -> Uncertain[FrequencySquared]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[AngularJerk], other: Uncertain[Frequency] | Frequency
    ) -> Uncertain[AngularAcceleration]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[AngularJerk],
        other: Uncertain[FrequencySquared] | FrequencySquared,
    ) -> Uncertain[AngularVelocity]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[AngularJerk],
        other: Uncertain[Proportion] | Proportion,
    ) -> Uncertain[AngularJerk]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[AngularMomentum],
        other: Uncertain[AngularMomentum] | AngularMomentum,
    ) -> Uncertain[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[AngularMomentum],
        other: Uncertain[AngularVelocity] | AngularVelocity,
    ) -> Uncertain[MomentOfInertia]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[AngularMomentum],
        other: Uncertain[MomentOfInertia] | MomentOfInertia,
    ) -> Uncertain[AngularVelocity]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[AngularMomentum],
        other: Uncertain[Proportion] | Proportion,
    ) -> Uncertain[AngularMomentum]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[AngularMomentum], other: Uncertain[Time] | Time
    ) -> Uncertain[Torque]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[AngularMomentum], other: Uncertain[Torque] | Torque
    ) -> Uncertain[Time]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[AngularVelocity],
        other: Uncertain[AngularAcceleration] | AngularAcceleration,
    ) -> Uncertain[Time]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[AngularVelocity],
        other: Uncertain[AngularDisplacement] | AngularDisplacement,
    ) -> Uncertain[Frequency]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[AngularVelocity],
        other: Uncertain[AngularJerk] | AngularJerk,
    ) -> Uncertain[TimeSquared]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[AngularVelocity],
        other: Uncertain[AngularVelocity] | AngularVelocity,
    ) -> Uncertain[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[AngularVelocity],
        other: Uncertain[Frequency] | Frequency,
    ) -> Uncertain[AngularDisplacement]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[AngularVelocity],
        other: Uncertain[Proportion] | Proportion,
    ) -> Uncertain[AngularVelocity]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[AngularVelocity], other: Uncertain[Time] | Time
    ) -> Uncertain[AngularAcceleration]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[AngularVelocity],
        other: Uncertain[TimeSquared] | TimeSquared,
    ) -> Uncertain[AngularJerk]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[AngularVelocitySquared],
        other: Uncertain[AngularAcceleration] | AngularAcceleration,
    ) -> Uncertain[AngularDisplacement]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[AngularVelocitySquared],
        other: Uncertain[AngularDisplacement] | AngularDisplacement,
    ) -> Uncertain[AngularAcceleration]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[AngularVelocitySquared],
        other: Uncertain[AngularVelocity] | AngularVelocity,
    ) -> Uncertain[AngularVelocity]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[AngularVelocitySquared],
        other: Uncertain[AngularVelocitySquared] | AngularVelocitySquared,
    ) -> Uncertain[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[AngularVelocitySquared],
        other: Uncertain[Proportion] | Proportion,
    ) -> Uncertain[AngularVelocitySquared]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[ApparentPower],
        other: Uncertain[ApparentPower] | ApparentPower,
    ) -> Uncertain[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[ApparentPower],
        other: Uncertain[Proportion] | Proportion,
    ) -> Uncertain[ApparentPower]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Area], other: Uncertain[Area] | Area
    ) -> Uncertain[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Area],
        other: Uncertain[KinematicViscosity] | KinematicViscosity,
    ) -> Uncertain[Time]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Area], other: Uncertain[Length] | Length
    ) -> Uncertain[Length]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Area], other: Uncertain[Proportion] | Proportion
    ) -> Uncertain[Area]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Area],
        other: Uncertain[SpecificEnergy] | SpecificEnergy,
    ) -> Uncertain[TimeSquared]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Area], other: Uncertain[SpecificPower] | SpecificPower
    ) -> Uncertain[TimeCubed]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Area], other: Uncertain[Time] | Time
    ) -> Uncertain[KinematicViscosity]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Area], other: Uncertain[TimeCubed] | TimeCubed
    ) -> Uncertain[SpecificPower]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Area],
        other: Uncertain[VelocitySquared] | VelocitySquared,
    ) -> Uncertain[TimeSquared]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[BaudRate], other: Uncertain[BaudRate] | BaudRate
    ) -> Uncertain[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[BaudRate], other: Uncertain[Proportion] | Proportion
    ) -> Uncertain[BaudRate]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Capacitance],
        other: Uncertain[Capacitance] | Capacitance,
    ) -> Uncertain[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Capacitance],
        other: Uncertain[Conductance] | Conductance,
    ) -> Uncertain[Time]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Capacitance], other: Uncertain[Length] | Length
    ) -> Uncertain[Permittivity]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Capacitance],
        other: Uncertain[Permittivity] | Permittivity,
    ) -> Uncertain[Length]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Capacitance],
        other: Uncertain[Proportion] | Proportion,
    ) -> Uncertain[Capacitance]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Capacitance], other: Uncertain[Time] | Time
    ) -> Uncertain[Conductance]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[CatalyticActivity],
        other: Uncertain[CatalyticActivity] | CatalyticActivity,
    ) -> Uncertain[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[CatalyticActivity],
        other: Uncertain[Proportion] | Proportion,
    ) -> Uncertain[CatalyticActivity]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Charge],
        other: Uncertain[AmountOfSubstance] | AmountOfSubstance,
    ) -> Uncertain[MolarCharge]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Charge], other: Uncertain[Area] | Area
    ) -> Uncertain[SurfaceChargeDensity]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Charge], other: Uncertain[Capacitance] | Capacitance
    ) -> Uncertain[Voltage]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Charge], other: Uncertain[Charge] | Charge
    ) -> Uncertain[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Charge], other: Uncertain[Conductance] | Conductance
    ) -> Uncertain[MagneticFlux]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Charge], other: Uncertain[Current] | Current
    ) -> Uncertain[Time]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Charge], other: Uncertain[Length] | Length
    ) -> Uncertain[LinearChargeDensity]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Charge],
        other: Uncertain[LinearChargeDensity] | LinearChargeDensity,
    ) -> Uncertain[Length]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Charge], other: Uncertain[MagneticFlux] | MagneticFlux
    ) -> Uncertain[Conductance]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Charge], other: Uncertain[Mass] | Mass
    ) -> Uncertain[SpecificCharge]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Charge], other: Uncertain[MolarCharge] | MolarCharge
    ) -> Uncertain[AmountOfSubstance]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Charge], other: Uncertain[Proportion] | Proportion
    ) -> Uncertain[Charge]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Charge],
        other: Uncertain[SpecificCharge] | SpecificCharge,
    ) -> Uncertain[Mass]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Charge],
        other: Uncertain[SurfaceChargeDensity] | SurfaceChargeDensity,
    ) -> Uncertain[Area]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Charge], other: Uncertain[Time] | Time
    ) -> Uncertain[Current]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Charge], other: Uncertain[Voltage] | Voltage
    ) -> Uncertain[Capacitance]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Charge], other: Uncertain[Volume] | Volume
    ) -> Uncertain[VolumeChargeDensity]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Charge],
        other: Uncertain[VolumeChargeDensity] | VolumeChargeDensity,
    ) -> Uncertain[Volume]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Conductance],
        other: Uncertain[Capacitance] | Capacitance,
    ) -> Uncertain[Frequency]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Conductance],
        other: Uncertain[Conductance] | Conductance,
    ) -> Uncertain[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Conductance],
        other: Uncertain[ElectricalConductivity] | ElectricalConductivity,
    ) -> Uncertain[Length]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Conductance], other: Uncertain[Frequency] | Frequency
    ) -> Uncertain[Capacitance]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Conductance], other: Uncertain[Length] | Length
    ) -> Uncertain[ElectricalConductivity]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Conductance],
        other: Uncertain[Permittivity] | Permittivity,
    ) -> Uncertain[Velocity]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Conductance],
        other: Uncertain[Proportion] | Proportion,
    ) -> Uncertain[Conductance]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Conductance], other: Uncertain[Velocity] | Velocity
    ) -> Uncertain[Permittivity]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Current], other: Uncertain[Area] | Area
    ) -> Uncertain[CurrentDensity]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Current], other: Uncertain[Charge] | Charge
    ) -> Uncertain[Frequency]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Current], other: Uncertain[Conductance] | Conductance
    ) -> Uncertain[Voltage]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Current], other: Uncertain[Current] | Current
    ) -> Uncertain[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Current],
        other: Uncertain[CurrentDensity] | CurrentDensity,
    ) -> Uncertain[Area]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Current], other: Uncertain[Frequency] | Frequency
    ) -> Uncertain[Charge]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Current],
        other: Uncertain[KinematicViscosity] | KinematicViscosity,
    ) -> Uncertain[SurfaceChargeDensity]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Current], other: Uncertain[Length] | Length
    ) -> Uncertain[MagneticFieldStrength]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Current],
        other: Uncertain[LinearChargeDensity] | LinearChargeDensity,
    ) -> Uncertain[Velocity]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Current],
        other: Uncertain[MagneticFieldStrength] | MagneticFieldStrength,
    ) -> Uncertain[Length]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Current], other: Uncertain[Mass] | Mass
    ) -> Uncertain[SpecificCurrent]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Current],
        other: Uncertain[MassFlowRate] | MassFlowRate,
    ) -> Uncertain[SpecificCharge]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Current], other: Uncertain[MolarCharge] | MolarCharge
    ) -> Uncertain[MolarFlowRate]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Current],
        other: Uncertain[MolarFlowRate] | MolarFlowRate,
    ) -> Uncertain[MolarCharge]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Current], other: Uncertain[Proportion] | Proportion
    ) -> Uncertain[Current]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Current],
        other: Uncertain[SpecificCharge] | SpecificCharge,
    ) -> Uncertain[MassFlowRate]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Current],
        other: Uncertain[SpecificCurrent] | SpecificCurrent,
    ) -> Uncertain[Mass]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Current],
        other: Uncertain[SurfaceChargeDensity] | SurfaceChargeDensity,
    ) -> Uncertain[KinematicViscosity]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Current], other: Uncertain[Velocity] | Velocity
    ) -> Uncertain[LinearChargeDensity]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Current], other: Uncertain[Voltage] | Voltage
    ) -> Uncertain[Conductance]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Current],
        other: Uncertain[VolumeChargeDensity] | VolumeChargeDensity,
    ) -> Uncertain[VolumetricFlowRate]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Current],
        other: Uncertain[VolumetricFlowRate] | VolumetricFlowRate,
    ) -> Uncertain[VolumeChargeDensity]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[CurrentDensity], other: Uncertain[Charge] | Charge
    ) -> Uncertain[SurfaceActivity]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[CurrentDensity], other: Uncertain[Current] | Current
    ) -> Uncertain[ReciprocalArea]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[CurrentDensity],
        other: Uncertain[CurrentDensity] | CurrentDensity,
    ) -> Uncertain[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[CurrentDensity],
        other: Uncertain[ElectricFieldStrength] | ElectricFieldStrength,
    ) -> Uncertain[ElectricalConductivity]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[CurrentDensity],
        other: Uncertain[ElectricalConductivity] | ElectricalConductivity,
    ) -> Uncertain[ElectricFieldStrength]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[CurrentDensity],
        other: Uncertain[Frequency] | Frequency,
    ) -> Uncertain[SurfaceChargeDensity]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[CurrentDensity],
        other: Uncertain[Proportion] | Proportion,
    ) -> Uncertain[CurrentDensity]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[CurrentDensity],
        other: Uncertain[ReciprocalArea] | ReciprocalArea,
    ) -> Uncertain[Current]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[CurrentDensity],
        other: Uncertain[SurfaceActivity] | SurfaceActivity,
    ) -> Uncertain[Charge]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[CurrentDensity],
        other: Uncertain[SurfaceChargeDensity] | SurfaceChargeDensity,
    ) -> Uncertain[Frequency]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[CurrentDensity], other: Uncertain[Velocity] | Velocity
    ) -> Uncertain[VolumeChargeDensity]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[CurrentDensity],
        other: Uncertain[VolumeChargeDensity] | VolumeChargeDensity,
    ) -> Uncertain[Velocity]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[CurrentSquared],
        other: Uncertain[Conductance] | Conductance,
    ) -> Uncertain[Power]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[CurrentSquared], other: Uncertain[Current] | Current
    ) -> Uncertain[Current]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[CurrentSquared],
        other: Uncertain[CurrentSquared] | CurrentSquared,
    ) -> Uncertain[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[CurrentSquared], other: Uncertain[Power] | Power
    ) -> Uncertain[Conductance]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[CurrentSquared],
        other: Uncertain[Proportion] | Proportion,
    ) -> Uncertain[CurrentSquared]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Data], other: Uncertain[Data] | Data
    ) -> Uncertain[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Data], other: Uncertain[DataRate] | DataRate
    ) -> Uncertain[Time]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Data], other: Uncertain[Proportion] | Proportion
    ) -> Uncertain[Data]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Data], other: Uncertain[Time] | Time
    ) -> Uncertain[DataRate]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[DataRate], other: Uncertain[Data] | Data
    ) -> Uncertain[Frequency]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[DataRate], other: Uncertain[DataRate] | DataRate
    ) -> Uncertain[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[DataRate], other: Uncertain[Frequency] | Frequency
    ) -> Uncertain[Data]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[DataRate], other: Uncertain[Proportion] | Proportion
    ) -> Uncertain[DataRate]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Density], other: Uncertain[Density] | Density
    ) -> Uncertain[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Density],
        other: Uncertain[MolarConcentration] | MolarConcentration,
    ) -> Uncertain[MolarMass]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Density], other: Uncertain[MolarMass] | MolarMass
    ) -> Uncertain[MolarConcentration]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Density], other: Uncertain[Proportion] | Proportion
    ) -> Uncertain[Density]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[DynamicViscosity], other: Uncertain[Density] | Density
    ) -> Uncertain[KinematicViscosity]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[DynamicViscosity],
        other: Uncertain[DynamicViscosity] | DynamicViscosity,
    ) -> Uncertain[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[DynamicViscosity],
        other: Uncertain[EnergyDensity] | EnergyDensity,
    ) -> Uncertain[Time]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[DynamicViscosity],
        other: Uncertain[FirstMomentOfMass] | FirstMomentOfMass,
    ) -> Uncertain[SurfaceActivity]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[DynamicViscosity], other: Uncertain[Impulse] | Impulse
    ) -> Uncertain[ReciprocalArea]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[DynamicViscosity],
        other: Uncertain[KinematicViscosity] | KinematicViscosity,
    ) -> Uncertain[Density]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[DynamicViscosity],
        other: Uncertain[LinearChargeDensity] | LinearChargeDensity,
    ) -> Uncertain[MagneticFluxDensity]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[DynamicViscosity],
        other: Uncertain[MagneticFlux] | MagneticFlux,
    ) -> Uncertain[VolumeChargeDensity]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[DynamicViscosity],
        other: Uncertain[MagneticFluxDensity] | MagneticFluxDensity,
    ) -> Uncertain[LinearChargeDensity]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[DynamicViscosity],
        other: Uncertain[Momentum] | Momentum,
    ) -> Uncertain[ReciprocalArea]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[DynamicViscosity],
        other: Uncertain[Pressure] | Pressure,
    ) -> Uncertain[Time]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[DynamicViscosity],
        other: Uncertain[Proportion] | Proportion,
    ) -> Uncertain[DynamicViscosity]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[DynamicViscosity],
        other: Uncertain[SurfaceActivity] | SurfaceActivity,
    ) -> Uncertain[FirstMomentOfMass]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[DynamicViscosity],
        other: Uncertain[VolumeChargeDensity] | VolumeChargeDensity,
    ) -> Uncertain[MagneticFlux]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[ElectricFieldStrength],
        other: Uncertain[Current] | Current,
    ) -> Uncertain[ResistancePerLength]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[ElectricFieldStrength],
        other: Uncertain[CurrentDensity] | CurrentDensity,
    ) -> Uncertain[ElectricalResistivity]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[ElectricFieldStrength],
        other: Uncertain[ElectricFieldStrength] | ElectricFieldStrength,
    ) -> Uncertain[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[ElectricFieldStrength],
        other: Uncertain[ElectricalResistivity] | ElectricalResistivity,
    ) -> Uncertain[CurrentDensity]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[ElectricFieldStrength],
        other: Uncertain[MagneticFieldStrength] | MagneticFieldStrength,
    ) -> Uncertain[Resistance]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[ElectricFieldStrength],
        other: Uncertain[MagneticFluxDensity] | MagneticFluxDensity,
    ) -> Uncertain[Velocity]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[ElectricFieldStrength],
        other: Uncertain[Proportion] | Proportion,
    ) -> Uncertain[ElectricFieldStrength]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[ElectricFieldStrength],
        other: Uncertain[Resistance] | Resistance,
    ) -> Uncertain[MagneticFieldStrength]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[ElectricFieldStrength],
        other: Uncertain[ResistancePerLength] | ResistancePerLength,
    ) -> Uncertain[Current]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[ElectricFieldStrength],
        other: Uncertain[Velocity] | Velocity,
    ) -> Uncertain[MagneticFluxDensity]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[ElectricFieldStrengthSquared],
        other: Uncertain[ElectricFieldStrength] | ElectricFieldStrength,
    ) -> Uncertain[ElectricFieldStrength]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[ElectricFieldStrengthSquared],
        other: Uncertain[ElectricFieldStrengthSquared] | ElectricFieldStrengthSquared,
    ) -> Uncertain[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[ElectricFieldStrengthSquared],
        other: Uncertain[HeatFlux] | HeatFlux,
    ) -> Uncertain[Resistance]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[ElectricFieldStrengthSquared],
        other: Uncertain[Proportion] | Proportion,
    ) -> Uncertain[ElectricFieldStrengthSquared]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[ElectricFieldStrengthSquared],
        other: Uncertain[ReciprocalArea] | ReciprocalArea,
    ) -> Uncertain[VoltageSquared]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[ElectricFieldStrengthSquared],
        other: Uncertain[Resistance] | Resistance,
    ) -> Uncertain[HeatFlux]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[ElectricFieldStrengthSquared],
        other: Uncertain[VoltageSquared] | VoltageSquared,
    ) -> Uncertain[ReciprocalArea]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[ElectricFluxDensity],
        other: Uncertain[ElectricFieldStrength] | ElectricFieldStrength,
    ) -> Uncertain[Permittivity]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[ElectricFluxDensity],
        other: Uncertain[ElectricFluxDensity] | ElectricFluxDensity,
    ) -> Uncertain[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[ElectricFluxDensity],
        other: Uncertain[Permittivity] | Permittivity,
    ) -> Uncertain[ElectricFieldStrength]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[ElectricFluxDensity],
        other: Uncertain[Proportion] | Proportion,
    ) -> Uncertain[ElectricFluxDensity]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[ElectricalConductivity],
        other: Uncertain[ElectricalConductivity] | ElectricalConductivity,
    ) -> Uncertain[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[ElectricalConductivity],
        other: Uncertain[Frequency] | Frequency,
    ) -> Uncertain[Permittivity]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[ElectricalConductivity],
        other: Uncertain[Permittivity] | Permittivity,
    ) -> Uncertain[Frequency]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[ElectricalConductivity],
        other: Uncertain[Proportion] | Proportion,
    ) -> Uncertain[ElectricalConductivity]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[ElectricalResistivity], other: Uncertain[Area] | Area
    ) -> Uncertain[ResistancePerLength]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[ElectricalResistivity],
        other: Uncertain[ElectricalResistivity] | ElectricalResistivity,
    ) -> Uncertain[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[ElectricalResistivity],
        other: Uncertain[Inductance] | Inductance,
    ) -> Uncertain[Velocity]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[ElectricalResistivity],
        other: Uncertain[KinematicViscosity] | KinematicViscosity,
    ) -> Uncertain[Permeability]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[ElectricalResistivity],
        other: Uncertain[Length] | Length,
    ) -> Uncertain[Resistance]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[ElectricalResistivity],
        other: Uncertain[Permeability] | Permeability,
    ) -> Uncertain[KinematicViscosity]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[ElectricalResistivity],
        other: Uncertain[Proportion] | Proportion,
    ) -> Uncertain[ElectricalResistivity]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[ElectricalResistivity],
        other: Uncertain[Resistance] | Resistance,
    ) -> Uncertain[Length]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[ElectricalResistivity],
        other: Uncertain[ResistancePerLength] | ResistancePerLength,
    ) -> Uncertain[Area]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[ElectricalResistivity],
        other: Uncertain[Velocity] | Velocity,
    ) -> Uncertain[Inductance]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Energy], other: Uncertain[Acceleration] | Acceleration
    ) -> Uncertain[FirstMomentOfMass]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Energy],
        other: Uncertain[AmountOfSubstance] | AmountOfSubstance,
    ) -> Uncertain[MolarEnergy]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Energy],
        other: Uncertain[AngularDisplacement] | AngularDisplacement,
    ) -> Uncertain[Torque]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Energy],
        other: Uncertain[AngularMomentum] | AngularMomentum,
    ) -> Uncertain[AngularVelocity]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Energy],
        other: Uncertain[AngularVelocity] | AngularVelocity,
    ) -> Uncertain[AngularMomentum]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Energy],
        other: Uncertain[AngularVelocitySquared] | AngularVelocitySquared,
    ) -> Uncertain[MomentOfInertia]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Energy], other: Uncertain[Area] | Area
    ) -> Uncertain[Fluence]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Energy], other: Uncertain[Capacitance] | Capacitance
    ) -> Uncertain[VoltageSquared]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Energy], other: Uncertain[Charge] | Charge
    ) -> Uncertain[Voltage]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Energy], other: Uncertain[Current] | Current
    ) -> Uncertain[MagneticFlux]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Energy],
        other: Uncertain[CurrentSquared] | CurrentSquared,
    ) -> Uncertain[Inductance]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Energy],
        other: Uncertain[DynamicViscosity] | DynamicViscosity,
    ) -> Uncertain[VolumetricFlowRate]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Energy], other: Uncertain[Energy] | Energy
    ) -> Uncertain[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Energy],
        other: Uncertain[EnergyDensity] | EnergyDensity,
    ) -> Uncertain[Volume]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Energy],
        other: Uncertain[FirstMomentOfMass] | FirstMomentOfMass,
    ) -> Uncertain[Acceleration]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Energy], other: Uncertain[Fluence] | Fluence
    ) -> Uncertain[Area]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Energy], other: Uncertain[Force] | Force
    ) -> Uncertain[Length]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Energy], other: Uncertain[HeatCapacity] | HeatCapacity
    ) -> Uncertain[TemperatureDelta]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Energy], other: Uncertain[Impulse] | Impulse
    ) -> Uncertain[Velocity]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Energy], other: Uncertain[Inductance] | Inductance
    ) -> Uncertain[CurrentSquared]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Energy],
        other: Uncertain[KinematicViscosity] | KinematicViscosity,
    ) -> Uncertain[MassFlowRate]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Energy], other: Uncertain[Length] | Length
    ) -> Uncertain[Force]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Energy], other: Uncertain[MagneticFlux] | MagneticFlux
    ) -> Uncertain[Current]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Energy], other: Uncertain[Mass] | Mass
    ) -> Uncertain[SpecificEnergy]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Energy], other: Uncertain[MassFlowRate] | MassFlowRate
    ) -> Uncertain[KinematicViscosity]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Energy], other: Uncertain[MolarEnergy] | MolarEnergy
    ) -> Uncertain[AmountOfSubstance]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Energy],
        other: Uncertain[MomentOfInertia] | MomentOfInertia,
    ) -> Uncertain[AngularVelocitySquared]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Energy], other: Uncertain[Momentum] | Momentum
    ) -> Uncertain[Velocity]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Energy], other: Uncertain[Power] | Power
    ) -> Uncertain[Time]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Energy], other: Uncertain[Pressure] | Pressure
    ) -> Uncertain[Volume]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Energy], other: Uncertain[Proportion] | Proportion
    ) -> Uncertain[Energy]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Energy],
        other: Uncertain[SpecificEnergy] | SpecificEnergy,
    ) -> Uncertain[Mass]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Energy],
        other: Uncertain[SurfaceTension] | SurfaceTension,
    ) -> Uncertain[Area]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Energy],
        other: Uncertain[TemperatureDelta] | TemperatureDelta,
    ) -> Uncertain[HeatCapacity]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Energy], other: Uncertain[Time] | Time
    ) -> Uncertain[Power]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Energy], other: Uncertain[Torque] | Torque
    ) -> Uncertain[AngularDisplacement]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Energy],
        other: Uncertain[VelocitySquared] | VelocitySquared,
    ) -> Uncertain[Mass]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Energy], other: Uncertain[Voltage] | Voltage
    ) -> Uncertain[Charge]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Energy],
        other: Uncertain[VoltageSquared] | VoltageSquared,
    ) -> Uncertain[Capacitance]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Energy], other: Uncertain[Volume] | Volume
    ) -> Uncertain[EnergyDensity]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Energy],
        other: Uncertain[VolumetricFlowRate] | VolumetricFlowRate,
    ) -> Uncertain[DynamicViscosity]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[EnergyDensity], other: Uncertain[Density] | Density
    ) -> Uncertain[SpecificEnergy]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[EnergyDensity],
        other: Uncertain[DynamicViscosity] | DynamicViscosity,
    ) -> Uncertain[Frequency]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[EnergyDensity],
        other: Uncertain[ElectricFieldStrength] | ElectricFieldStrength,
    ) -> Uncertain[SurfaceChargeDensity]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[EnergyDensity],
        other: Uncertain[ElectricFieldStrengthSquared] | ElectricFieldStrengthSquared,
    ) -> Uncertain[Permittivity]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[EnergyDensity],
        other: Uncertain[EnergyDensity] | EnergyDensity,
    ) -> Uncertain[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[EnergyDensity], other: Uncertain[Force] | Force
    ) -> Uncertain[ReciprocalArea]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[EnergyDensity],
        other: Uncertain[Frequency] | Frequency,
    ) -> Uncertain[DynamicViscosity]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[EnergyDensity], other: Uncertain[Impulse] | Impulse
    ) -> Uncertain[SurfaceActivity]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[EnergyDensity],
        other: Uncertain[MagneticFieldStrength] | MagneticFieldStrength,
    ) -> Uncertain[MagneticFluxDensity]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[EnergyDensity],
        other: Uncertain[MagneticFluxDensity] | MagneticFluxDensity,
    ) -> Uncertain[MagneticFieldStrength]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[EnergyDensity],
        other: Uncertain[MolarConcentration] | MolarConcentration,
    ) -> Uncertain[MolarEnergy]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[EnergyDensity],
        other: Uncertain[MolarEnergy] | MolarEnergy,
    ) -> Uncertain[MolarConcentration]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[EnergyDensity], other: Uncertain[Momentum] | Momentum
    ) -> Uncertain[SurfaceActivity]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[EnergyDensity],
        other: Uncertain[Permittivity] | Permittivity,
    ) -> Uncertain[ElectricFieldStrengthSquared]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[EnergyDensity], other: Uncertain[Pressure] | Pressure
    ) -> Uncertain[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[EnergyDensity],
        other: Uncertain[Proportion] | Proportion,
    ) -> Uncertain[EnergyDensity]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[EnergyDensity],
        other: Uncertain[ReciprocalArea] | ReciprocalArea,
    ) -> Uncertain[Force]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[EnergyDensity],
        other: Uncertain[SpecificEnergy] | SpecificEnergy,
    ) -> Uncertain[Density]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[EnergyDensity],
        other: Uncertain[SurfaceChargeDensity] | SurfaceChargeDensity,
    ) -> Uncertain[ElectricFieldStrength]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[EnergyDensity],
        other: Uncertain[VelocitySquared] | VelocitySquared,
    ) -> Uncertain[Density]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[EnergyDensity], other: Uncertain[Voltage] | Voltage
    ) -> Uncertain[VolumeChargeDensity]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[EnergyDensity],
        other: Uncertain[VolumeChargeDensity] | VolumeChargeDensity,
    ) -> Uncertain[Voltage]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[EntitiesPerAmount],
        other: Uncertain[EntitiesPerAmount] | EntitiesPerAmount,
    ) -> Uncertain[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[EntitiesPerAmount],
        other: Uncertain[Proportion] | Proportion,
    ) -> Uncertain[EntitiesPerAmount]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Entropy],
        other: Uncertain[AmountOfSubstance] | AmountOfSubstance,
    ) -> Uncertain[MolarEntropy]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Entropy], other: Uncertain[Entropy] | Entropy
    ) -> Uncertain[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Entropy], other: Uncertain[Mass] | Mass
    ) -> Uncertain[SpecificEntropy]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Entropy],
        other: Uncertain[MolarEntropy] | MolarEntropy,
    ) -> Uncertain[AmountOfSubstance]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Entropy], other: Uncertain[Proportion] | Proportion
    ) -> Uncertain[Entropy]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Entropy],
        other: Uncertain[SpecificEntropy] | SpecificEntropy,
    ) -> Uncertain[Mass]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[EquivalentDose],
        other: Uncertain[EquivalentDose] | EquivalentDose,
    ) -> Uncertain[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[EquivalentDose],
        other: Uncertain[EquivalentDoseRate] | EquivalentDoseRate,
    ) -> Uncertain[Time]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[EquivalentDose],
        other: Uncertain[Proportion] | Proportion,
    ) -> Uncertain[EquivalentDose]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[EquivalentDose], other: Uncertain[Time] | Time
    ) -> Uncertain[EquivalentDoseRate]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[EquivalentDoseRate],
        other: Uncertain[EquivalentDoseRate] | EquivalentDoseRate,
    ) -> Uncertain[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[EquivalentDoseRate],
        other: Uncertain[Proportion] | Proportion,
    ) -> Uncertain[EquivalentDoseRate]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Exposure], other: Uncertain[Exposure] | Exposure
    ) -> Uncertain[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Exposure],
        other: Uncertain[ExposureRate] | ExposureRate,
    ) -> Uncertain[Time]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Exposure], other: Uncertain[Proportion] | Proportion
    ) -> Uncertain[Exposure]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Exposure], other: Uncertain[Time] | Time
    ) -> Uncertain[ExposureRate]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[ExposureRate],
        other: Uncertain[ExposureRate] | ExposureRate,
    ) -> Uncertain[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[ExposureRate],
        other: Uncertain[Proportion] | Proportion,
    ) -> Uncertain[ExposureRate]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[FirstMomentOfMass],
        other: Uncertain[FirstMomentOfMass] | FirstMomentOfMass,
    ) -> Uncertain[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[FirstMomentOfMass], other: Uncertain[Force] | Force
    ) -> Uncertain[TimeSquared]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[FirstMomentOfMass],
        other: Uncertain[Impulse] | Impulse,
    ) -> Uncertain[Time]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[FirstMomentOfMass], other: Uncertain[Length] | Length
    ) -> Uncertain[Mass]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[FirstMomentOfMass], other: Uncertain[Mass] | Mass
    ) -> Uncertain[Length]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[FirstMomentOfMass],
        other: Uncertain[Momentum] | Momentum,
    ) -> Uncertain[Time]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[FirstMomentOfMass],
        other: Uncertain[Proportion] | Proportion,
    ) -> Uncertain[FirstMomentOfMass]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[FirstMomentOfMass],
        other: Uncertain[TimeSquared] | TimeSquared,
    ) -> Uncertain[Force]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Fluence], other: Uncertain[Fluence] | Fluence
    ) -> Uncertain[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Fluence], other: Uncertain[HeatFlux] | HeatFlux
    ) -> Uncertain[Time]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Fluence], other: Uncertain[Proportion] | Proportion
    ) -> Uncertain[Fluence]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Fluence], other: Uncertain[Time] | Time
    ) -> Uncertain[HeatFlux]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Force], other: Uncertain[Acceleration] | Acceleration
    ) -> Uncertain[Mass]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Force],
        other: Uncertain[AngularVelocity] | AngularVelocity,
    ) -> Uncertain[Momentum]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Force], other: Uncertain[Area] | Area
    ) -> Uncertain[Pressure]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Force], other: Uncertain[Charge] | Charge
    ) -> Uncertain[ElectricFieldStrength]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Force],
        other: Uncertain[CurrentSquared] | CurrentSquared,
    ) -> Uncertain[Permeability]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Force],
        other: Uncertain[DynamicViscosity] | DynamicViscosity,
    ) -> Uncertain[KinematicViscosity]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Force],
        other: Uncertain[ElectricFieldStrength] | ElectricFieldStrength,
    ) -> Uncertain[Charge]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Force],
        other: Uncertain[EnergyDensity] | EnergyDensity,
    ) -> Uncertain[Area]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Force],
        other: Uncertain[FirstMomentOfMass] | FirstMomentOfMass,
    ) -> Uncertain[FrequencySquared]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Force], other: Uncertain[Force] | Force
    ) -> Uncertain[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Force], other: Uncertain[Frequency] | Frequency
    ) -> Uncertain[Impulse]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Force],
        other: Uncertain[FrequencySquared] | FrequencySquared,
    ) -> Uncertain[FirstMomentOfMass]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Force], other: Uncertain[HeatCapacity] | HeatCapacity
    ) -> Uncertain[TemperatureGradient]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Force], other: Uncertain[Impulse] | Impulse
    ) -> Uncertain[Frequency]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Force],
        other: Uncertain[KinematicViscosity] | KinematicViscosity,
    ) -> Uncertain[DynamicViscosity]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Force], other: Uncertain[Length] | Length
    ) -> Uncertain[SurfaceTension]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Force],
        other: Uncertain[LinearChargeDensity] | LinearChargeDensity,
    ) -> Uncertain[Voltage]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Force],
        other: Uncertain[MagneticFieldStrength] | MagneticFieldStrength,
    ) -> Uncertain[MagneticFlux]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Force], other: Uncertain[MagneticFlux] | MagneticFlux
    ) -> Uncertain[MagneticFieldStrength]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Force], other: Uncertain[Mass] | Mass
    ) -> Uncertain[Acceleration]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Force], other: Uncertain[MassFlowRate] | MassFlowRate
    ) -> Uncertain[Velocity]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Force], other: Uncertain[Momentum] | Momentum
    ) -> Uncertain[Frequency]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Force], other: Uncertain[Permeability] | Permeability
    ) -> Uncertain[CurrentSquared]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Force], other: Uncertain[Permittivity] | Permittivity
    ) -> Uncertain[VoltageSquared]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Force], other: Uncertain[Pressure] | Pressure
    ) -> Uncertain[Area]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Force], other: Uncertain[Proportion] | Proportion
    ) -> Uncertain[Force]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Force],
        other: Uncertain[SurfaceTension] | SurfaceTension,
    ) -> Uncertain[Length]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Force],
        other: Uncertain[TemperatureGradient] | TemperatureGradient,
    ) -> Uncertain[HeatCapacity]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Force], other: Uncertain[Velocity] | Velocity
    ) -> Uncertain[MassFlowRate]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Force], other: Uncertain[Voltage] | Voltage
    ) -> Uncertain[LinearChargeDensity]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Force],
        other: Uncertain[VoltageSquared] | VoltageSquared,
    ) -> Uncertain[Permittivity]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Frequency],
        other: Uncertain[ActivityConcentration] | ActivityConcentration,
    ) -> Uncertain[Volume]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Frequency], other: Uncertain[Area] | Area
    ) -> Uncertain[SurfaceActivity]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Frequency],
        other: Uncertain[EntitiesPerAmount] | EntitiesPerAmount,
    ) -> Uncertain[MolarFlowRate]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Frequency], other: Uncertain[Frequency] | Frequency
    ) -> Uncertain[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Frequency],
        other: Uncertain[FrequencyDrift] | FrequencyDrift,
    ) -> Uncertain[Time]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Frequency],
        other: Uncertain[FrequencySquared] | FrequencySquared,
    ) -> Uncertain[Time]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Frequency],
        other: Uncertain[HeatingRate] | HeatingRate,
    ) -> Uncertain[ReciprocalTemperature]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Frequency],
        other: Uncertain[KinematicViscosity] | KinematicViscosity,
    ) -> Uncertain[ReciprocalArea]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Frequency],
        other: Uncertain[MagneticFluxDensity] | MagneticFluxDensity,
    ) -> Uncertain[SpecificCharge]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Frequency], other: Uncertain[Mass] | Mass
    ) -> Uncertain[SpecificActivity]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Frequency],
        other: Uncertain[MolarFlowRate] | MolarFlowRate,
    ) -> Uncertain[EntitiesPerAmount]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Frequency], other: Uncertain[Proportion] | Proportion
    ) -> Uncertain[Frequency]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Frequency],
        other: Uncertain[ReciprocalArea] | ReciprocalArea,
    ) -> Uncertain[KinematicViscosity]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Frequency],
        other: Uncertain[ReciprocalTemperature] | ReciprocalTemperature,
    ) -> Uncertain[HeatingRate]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Frequency],
        other: Uncertain[SpecificActivity] | SpecificActivity,
    ) -> Uncertain[Mass]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Frequency],
        other: Uncertain[SpecificCharge] | SpecificCharge,
    ) -> Uncertain[MagneticFluxDensity]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Frequency],
        other: Uncertain[SurfaceActivity] | SurfaceActivity,
    ) -> Uncertain[Area]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Frequency], other: Uncertain[Time] | Time
    ) -> Uncertain[FrequencyDrift]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Frequency], other: Uncertain[Volume] | Volume
    ) -> Uncertain[ActivityConcentration]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[FrequencyDrift],
        other: Uncertain[FrequencyDrift] | FrequencyDrift,
    ) -> Uncertain[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[FrequencyDrift],
        other: Uncertain[Proportion] | Proportion,
    ) -> Uncertain[FrequencyDrift]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[FrequencySquared],
        other: Uncertain[ActivityConcentration] | ActivityConcentration,
    ) -> Uncertain[VolumetricFlowRate]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[FrequencySquared],
        other: Uncertain[Frequency] | Frequency,
    ) -> Uncertain[Frequency]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[FrequencySquared],
        other: Uncertain[FrequencySquared] | FrequencySquared,
    ) -> Uncertain[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[FrequencySquared],
        other: Uncertain[KinematicViscosity] | KinematicViscosity,
    ) -> Uncertain[SurfaceActivity]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[FrequencySquared],
        other: Uncertain[MagneticFluxDensity] | MagneticFluxDensity,
    ) -> Uncertain[SpecificCurrent]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[FrequencySquared],
        other: Uncertain[MassFlowRate] | MassFlowRate,
    ) -> Uncertain[SpecificActivity]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[FrequencySquared],
        other: Uncertain[Proportion] | Proportion,
    ) -> Uncertain[FrequencySquared]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[FrequencySquared],
        other: Uncertain[SpecificActivity] | SpecificActivity,
    ) -> Uncertain[MassFlowRate]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[FrequencySquared],
        other: Uncertain[SpecificCurrent] | SpecificCurrent,
    ) -> Uncertain[MagneticFluxDensity]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[FrequencySquared],
        other: Uncertain[SpecificEnergy] | SpecificEnergy,
    ) -> Uncertain[ReciprocalArea]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[FrequencySquared],
        other: Uncertain[SurfaceActivity] | SurfaceActivity,
    ) -> Uncertain[KinematicViscosity]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[FrequencySquared],
        other: Uncertain[VelocitySquared] | VelocitySquared,
    ) -> Uncertain[ReciprocalArea]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[FrequencySquared],
        other: Uncertain[VolumetricFlowRate] | VolumetricFlowRate,
    ) -> Uncertain[ActivityConcentration]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[FuelConsumption],
        other: Uncertain[FuelConsumption] | FuelConsumption,
    ) -> Uncertain[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[FuelConsumption],
        other: Uncertain[Proportion] | Proportion,
    ) -> Uncertain[FuelConsumption]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[FuelEconomy],
        other: Uncertain[FuelEconomy] | FuelEconomy,
    ) -> Uncertain[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[FuelEconomy],
        other: Uncertain[Proportion] | Proportion,
    ) -> Uncertain[FuelEconomy]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[HeatCapacity],
        other: Uncertain[AmountOfSubstance] | AmountOfSubstance,
    ) -> Uncertain[MolarHeatCapacity]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[HeatCapacity], other: Uncertain[Energy] | Energy
    ) -> Uncertain[ReciprocalTemperature]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[HeatCapacity],
        other: Uncertain[HeatCapacity] | HeatCapacity,
    ) -> Uncertain[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[HeatCapacity], other: Uncertain[Mass] | Mass
    ) -> Uncertain[SpecificHeatCapacity]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[HeatCapacity],
        other: Uncertain[MolarHeatCapacity] | MolarHeatCapacity,
    ) -> Uncertain[AmountOfSubstance]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[HeatCapacity],
        other: Uncertain[Proportion] | Proportion,
    ) -> Uncertain[HeatCapacity]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[HeatCapacity],
        other: Uncertain[ReciprocalTemperature] | ReciprocalTemperature,
    ) -> Uncertain[Energy]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[HeatCapacity],
        other: Uncertain[SpecificHeatCapacity] | SpecificHeatCapacity,
    ) -> Uncertain[Mass]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[HeatCapacity],
        other: Uncertain[ThermalConductance] | ThermalConductance,
    ) -> Uncertain[Time]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[HeatCapacity], other: Uncertain[Time] | Time
    ) -> Uncertain[ThermalConductance]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[HeatFlux],
        other: Uncertain[Acceleration] | Acceleration,
    ) -> Uncertain[DynamicViscosity]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[HeatFlux], other: Uncertain[Conductance] | Conductance
    ) -> Uncertain[ElectricFieldStrengthSquared]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[HeatFlux],
        other: Uncertain[CurrentDensity] | CurrentDensity,
    ) -> Uncertain[Voltage]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[HeatFlux],
        other: Uncertain[DynamicViscosity] | DynamicViscosity,
    ) -> Uncertain[Acceleration]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[HeatFlux],
        other: Uncertain[ElectricFieldStrength] | ElectricFieldStrength,
    ) -> Uncertain[MagneticFieldStrength]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[HeatFlux],
        other: Uncertain[ElectricFieldStrengthSquared] | ElectricFieldStrengthSquared,
    ) -> Uncertain[Conductance]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[HeatFlux], other: Uncertain[Energy] | Energy
    ) -> Uncertain[SurfaceActivity]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[HeatFlux],
        other: Uncertain[EnergyDensity] | EnergyDensity,
    ) -> Uncertain[Velocity]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[HeatFlux], other: Uncertain[Frequency] | Frequency
    ) -> Uncertain[SurfaceTension]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[HeatFlux],
        other: Uncertain[FrequencySquared] | FrequencySquared,
    ) -> Uncertain[MassFlowRate]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[HeatFlux], other: Uncertain[HeatFlux] | HeatFlux
    ) -> Uncertain[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[HeatFlux],
        other: Uncertain[MagneticFieldStrength] | MagneticFieldStrength,
    ) -> Uncertain[ElectricFieldStrength]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[HeatFlux],
        other: Uncertain[MassFlowRate] | MassFlowRate,
    ) -> Uncertain[FrequencySquared]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[HeatFlux], other: Uncertain[Power] | Power
    ) -> Uncertain[ReciprocalArea]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[HeatFlux], other: Uncertain[Pressure] | Pressure
    ) -> Uncertain[Velocity]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[HeatFlux], other: Uncertain[Proportion] | Proportion
    ) -> Uncertain[HeatFlux]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[HeatFlux],
        other: Uncertain[ReciprocalArea] | ReciprocalArea,
    ) -> Uncertain[Power]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[HeatFlux],
        other: Uncertain[SurfaceActivity] | SurfaceActivity,
    ) -> Uncertain[Energy]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[HeatFlux],
        other: Uncertain[SurfaceTension] | SurfaceTension,
    ) -> Uncertain[Frequency]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[HeatFlux],
        other: Uncertain[TemperatureGradient] | TemperatureGradient,
    ) -> Uncertain[ThermalConductivity]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[HeatFlux],
        other: Uncertain[ThermalConductivity] | ThermalConductivity,
    ) -> Uncertain[TemperatureGradient]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[HeatFlux], other: Uncertain[Voltage] | Voltage
    ) -> Uncertain[CurrentDensity]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[HeatingRate], other: Uncertain[Frequency] | Frequency
    ) -> Uncertain[TemperatureDelta]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[HeatingRate],
        other: Uncertain[HeatingRate] | HeatingRate,
    ) -> Uncertain[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[HeatingRate],
        other: Uncertain[Proportion] | Proportion,
    ) -> Uncertain[HeatingRate]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[HeatingRate],
        other: Uncertain[TemperatureDelta] | TemperatureDelta,
    ) -> Uncertain[Frequency]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[HeatingRate],
        other: Uncertain[TemperatureGradient] | TemperatureGradient,
    ) -> Uncertain[Velocity]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[HeatingRate], other: Uncertain[Velocity] | Velocity
    ) -> Uncertain[TemperatureGradient]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Illuminance], other: Uncertain[Frequency] | Frequency
    ) -> Uncertain[LuminousExposure]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Illuminance], other: Uncertain[HeatFlux] | HeatFlux
    ) -> Uncertain[LuminousEfficacy]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Illuminance],
        other: Uncertain[Illuminance] | Illuminance,
    ) -> Uncertain[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Illuminance], other: Uncertain[Luminance] | Luminance
    ) -> Uncertain[SolidAngle]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Illuminance],
        other: Uncertain[LuminousEfficacy] | LuminousEfficacy,
    ) -> Uncertain[HeatFlux]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Illuminance],
        other: Uncertain[LuminousEnergy] | LuminousEnergy,
    ) -> Uncertain[SurfaceActivity]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Illuminance],
        other: Uncertain[LuminousExposure] | LuminousExposure,
    ) -> Uncertain[Frequency]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Illuminance],
        other: Uncertain[LuminousFlux] | LuminousFlux,
    ) -> Uncertain[ReciprocalArea]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Illuminance],
        other: Uncertain[Proportion] | Proportion,
    ) -> Uncertain[Illuminance]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Illuminance],
        other: Uncertain[ReciprocalArea] | ReciprocalArea,
    ) -> Uncertain[LuminousFlux]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Illuminance],
        other: Uncertain[SolidAngle] | SolidAngle,
    ) -> Uncertain[Luminance]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Illuminance],
        other: Uncertain[SurfaceActivity] | SurfaceActivity,
    ) -> Uncertain[LuminousEnergy]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Impedance], other: Uncertain[Impedance] | Impedance
    ) -> Uncertain[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Impedance], other: Uncertain[Proportion] | Proportion
    ) -> Uncertain[Impedance]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Impulse], other: Uncertain[Area] | Area
    ) -> Uncertain[DynamicViscosity]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Impulse],
        other: Uncertain[DynamicViscosity] | DynamicViscosity,
    ) -> Uncertain[Area]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Impulse],
        other: Uncertain[FirstMomentOfMass] | FirstMomentOfMass,
    ) -> Uncertain[Frequency]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Impulse], other: Uncertain[Force] | Force
    ) -> Uncertain[Time]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Impulse], other: Uncertain[Frequency] | Frequency
    ) -> Uncertain[FirstMomentOfMass]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Impulse], other: Uncertain[Impulse] | Impulse
    ) -> Uncertain[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Impulse], other: Uncertain[Length] | Length
    ) -> Uncertain[MassFlowRate]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Impulse],
        other: Uncertain[LinearChargeDensity] | LinearChargeDensity,
    ) -> Uncertain[MagneticFlux]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Impulse],
        other: Uncertain[MagneticFlux] | MagneticFlux,
    ) -> Uncertain[LinearChargeDensity]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Impulse], other: Uncertain[Mass] | Mass
    ) -> Uncertain[Velocity]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Impulse],
        other: Uncertain[MassFlowRate] | MassFlowRate,
    ) -> Uncertain[Length]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Impulse], other: Uncertain[Momentum] | Momentum
    ) -> Uncertain[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Impulse], other: Uncertain[Proportion] | Proportion
    ) -> Uncertain[Impulse]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Impulse], other: Uncertain[Time] | Time
    ) -> Uncertain[Force]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Impulse], other: Uncertain[Velocity] | Velocity
    ) -> Uncertain[Mass]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Inductance], other: Uncertain[Inductance] | Inductance
    ) -> Uncertain[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Inductance], other: Uncertain[Length] | Length
    ) -> Uncertain[Permeability]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Inductance],
        other: Uncertain[Permeability] | Permeability,
    ) -> Uncertain[Length]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Inductance], other: Uncertain[Proportion] | Proportion
    ) -> Uncertain[Inductance]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Inductance], other: Uncertain[Resistance] | Resistance
    ) -> Uncertain[Time]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Inductance], other: Uncertain[Time] | Time
    ) -> Uncertain[Resistance]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Jerk], other: Uncertain[Acceleration] | Acceleration
    ) -> Uncertain[Frequency]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Jerk], other: Uncertain[AngularJerk] | AngularJerk
    ) -> Uncertain[Length]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Jerk],
        other: Uncertain[ElectricFieldStrength] | ElectricFieldStrength,
    ) -> Uncertain[SpecificCurrent]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Jerk], other: Uncertain[Force] | Force
    ) -> Uncertain[SpecificActivity]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Jerk], other: Uncertain[Frequency] | Frequency
    ) -> Uncertain[Acceleration]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Jerk],
        other: Uncertain[FrequencySquared] | FrequencySquared,
    ) -> Uncertain[Velocity]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Jerk], other: Uncertain[Jerk] | Jerk
    ) -> Uncertain[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Jerk], other: Uncertain[Proportion] | Proportion
    ) -> Uncertain[Jerk]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Jerk], other: Uncertain[Snap] | Snap
    ) -> Uncertain[Time]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Jerk],
        other: Uncertain[SpecificActivity] | SpecificActivity,
    ) -> Uncertain[Force]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Jerk],
        other: Uncertain[SpecificCurrent] | SpecificCurrent,
    ) -> Uncertain[ElectricFieldStrength]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Jerk], other: Uncertain[Time] | Time
    ) -> Uncertain[Snap]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Jerk], other: Uncertain[Velocity] | Velocity
    ) -> Uncertain[FrequencySquared]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[KinematicViscosity], other: Uncertain[Area] | Area
    ) -> Uncertain[Frequency]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[KinematicViscosity],
        other: Uncertain[Frequency] | Frequency,
    ) -> Uncertain[Area]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[KinematicViscosity],
        other: Uncertain[KinematicViscosity] | KinematicViscosity,
    ) -> Uncertain[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[KinematicViscosity], other: Uncertain[Length] | Length
    ) -> Uncertain[Velocity]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[KinematicViscosity],
        other: Uncertain[MagneticFlux] | MagneticFlux,
    ) -> Uncertain[SpecificCharge]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[KinematicViscosity],
        other: Uncertain[Proportion] | Proportion,
    ) -> Uncertain[KinematicViscosity]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[KinematicViscosity],
        other: Uncertain[SpecificCharge] | SpecificCharge,
    ) -> Uncertain[MagneticFlux]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[KinematicViscosity],
        other: Uncertain[SpecificEnergy] | SpecificEnergy,
    ) -> Uncertain[Time]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[KinematicViscosity],
        other: Uncertain[SpecificPower] | SpecificPower,
    ) -> Uncertain[TimeSquared]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[KinematicViscosity],
        other: Uncertain[TimeSquared] | TimeSquared,
    ) -> Uncertain[SpecificPower]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[KinematicViscosity],
        other: Uncertain[Velocity] | Velocity,
    ) -> Uncertain[Length]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[KinematicViscosity],
        other: Uncertain[VelocitySquared] | VelocitySquared,
    ) -> Uncertain[Time]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Length], other: Uncertain[Acceleration] | Acceleration
    ) -> Uncertain[TimeSquared]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Length],
        other: Uncertain[AngularDisplacement] | AngularDisplacement,
    ) -> Uncertain[Length]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Length], other: Uncertain[Conductance] | Conductance
    ) -> Uncertain[ElectricalResistivity]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Length],
        other: Uncertain[ElectricalResistivity] | ElectricalResistivity,
    ) -> Uncertain[Conductance]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Length], other: Uncertain[FuelEconomy] | FuelEconomy
    ) -> Uncertain[Volume]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Length], other: Uncertain[Jerk] | Jerk
    ) -> Uncertain[TimeCubed]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Length], other: Uncertain[Length] | Length
    ) -> Uncertain[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Length],
        other: Uncertain[LengthTemperature] | LengthTemperature,
    ) -> Uncertain[ReciprocalTemperature]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Length], other: Uncertain[Proportion] | Proportion
    ) -> Uncertain[Length]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Length],
        other: Uncertain[ReciprocalArea] | ReciprocalArea,
    ) -> Uncertain[Volume]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Length],
        other: Uncertain[ReciprocalTemperature] | ReciprocalTemperature,
    ) -> Uncertain[LengthTemperature]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Length], other: Uncertain[Snap] | Snap
    ) -> Uncertain[TimeFourthPower]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Length], other: Uncertain[Time] | Time
    ) -> Uncertain[Velocity]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Length], other: Uncertain[TimeCubed] | TimeCubed
    ) -> Uncertain[Jerk]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Length],
        other: Uncertain[TimeFourthPower] | TimeFourthPower,
    ) -> Uncertain[Snap]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Length], other: Uncertain[TimeSquared] | TimeSquared
    ) -> Uncertain[Acceleration]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Length], other: Uncertain[Velocity] | Velocity
    ) -> Uncertain[Time]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Length], other: Uncertain[Volume] | Volume
    ) -> Uncertain[ReciprocalArea]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[LengthTemperature], other: Uncertain[Area] | Area
    ) -> Uncertain[TemperatureGradient]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[LengthTemperature], other: Uncertain[Length] | Length
    ) -> Uncertain[TemperatureDelta]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[LengthTemperature],
        other: Uncertain[LengthTemperature] | LengthTemperature,
    ) -> Uncertain[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[LengthTemperature],
        other: Uncertain[Proportion] | Proportion,
    ) -> Uncertain[LengthTemperature]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[LengthTemperature],
        other: Uncertain[TemperatureDelta] | TemperatureDelta,
    ) -> Uncertain[Length]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[LengthTemperature],
        other: Uncertain[TemperatureGradient] | TemperatureGradient,
    ) -> Uncertain[Area]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[LinearChargeDensity], other: Uncertain[Area] | Area
    ) -> Uncertain[VolumeChargeDensity]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[LinearChargeDensity],
        other: Uncertain[Capacitance] | Capacitance,
    ) -> Uncertain[ElectricFieldStrength]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[LinearChargeDensity],
        other: Uncertain[ElectricFieldStrength] | ElectricFieldStrength,
    ) -> Uncertain[Capacitance]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[LinearChargeDensity],
        other: Uncertain[ElectricalConductivity] | ElectricalConductivity,
    ) -> Uncertain[MagneticFlux]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[LinearChargeDensity],
        other: Uncertain[Length] | Length,
    ) -> Uncertain[SurfaceChargeDensity]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[LinearChargeDensity],
        other: Uncertain[LinearChargeDensity] | LinearChargeDensity,
    ) -> Uncertain[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[LinearChargeDensity],
        other: Uncertain[MagneticFieldStrength] | MagneticFieldStrength,
    ) -> Uncertain[Time]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[LinearChargeDensity],
        other: Uncertain[MagneticFlux] | MagneticFlux,
    ) -> Uncertain[ElectricalConductivity]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[LinearChargeDensity],
        other: Uncertain[Permittivity] | Permittivity,
    ) -> Uncertain[Voltage]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[LinearChargeDensity],
        other: Uncertain[Proportion] | Proportion,
    ) -> Uncertain[LinearChargeDensity]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[LinearChargeDensity],
        other: Uncertain[SurfaceChargeDensity] | SurfaceChargeDensity,
    ) -> Uncertain[Length]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[LinearChargeDensity], other: Uncertain[Time] | Time
    ) -> Uncertain[MagneticFieldStrength]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[LinearChargeDensity],
        other: Uncertain[Voltage] | Voltage,
    ) -> Uncertain[Permittivity]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[LinearChargeDensity],
        other: Uncertain[VolumeChargeDensity] | VolumeChargeDensity,
    ) -> Uncertain[Area]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[LogarithmicRatio],
        other: Uncertain[LogarithmicRatio] | LogarithmicRatio,
    ) -> Uncertain[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Luminance], other: Uncertain[Luminance] | Luminance
    ) -> Uncertain[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Luminance],
        other: Uncertain[LuminousIntensity] | LuminousIntensity,
    ) -> Uncertain[ReciprocalArea]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Luminance], other: Uncertain[Proportion] | Proportion
    ) -> Uncertain[Luminance]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Luminance],
        other: Uncertain[ReciprocalArea] | ReciprocalArea,
    ) -> Uncertain[LuminousIntensity]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[LuminousEfficacy],
        other: Uncertain[LuminousEfficacy] | LuminousEfficacy,
    ) -> Uncertain[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[LuminousEfficacy],
        other: Uncertain[Proportion] | Proportion,
    ) -> Uncertain[LuminousEfficacy]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[LuminousEnergy], other: Uncertain[Area] | Area
    ) -> Uncertain[LuminousExposure]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[LuminousEnergy], other: Uncertain[Energy] | Energy
    ) -> Uncertain[LuminousEfficacy]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[LuminousEnergy],
        other: Uncertain[LuminousEfficacy] | LuminousEfficacy,
    ) -> Uncertain[Energy]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[LuminousEnergy],
        other: Uncertain[LuminousEnergy] | LuminousEnergy,
    ) -> Uncertain[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[LuminousEnergy],
        other: Uncertain[LuminousExposure] | LuminousExposure,
    ) -> Uncertain[Area]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[LuminousEnergy],
        other: Uncertain[LuminousFlux] | LuminousFlux,
    ) -> Uncertain[Time]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[LuminousEnergy],
        other: Uncertain[Proportion] | Proportion,
    ) -> Uncertain[LuminousEnergy]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[LuminousEnergy], other: Uncertain[Time] | Time
    ) -> Uncertain[LuminousFlux]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[LuminousExposure],
        other: Uncertain[Illuminance] | Illuminance,
    ) -> Uncertain[Time]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[LuminousExposure],
        other: Uncertain[LuminousEfficacy] | LuminousEfficacy,
    ) -> Uncertain[SurfaceTension]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[LuminousExposure],
        other: Uncertain[LuminousEnergy] | LuminousEnergy,
    ) -> Uncertain[ReciprocalArea]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[LuminousExposure],
        other: Uncertain[LuminousExposure] | LuminousExposure,
    ) -> Uncertain[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[LuminousExposure],
        other: Uncertain[Proportion] | Proportion,
    ) -> Uncertain[LuminousExposure]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[LuminousExposure],
        other: Uncertain[ReciprocalArea] | ReciprocalArea,
    ) -> Uncertain[LuminousEnergy]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[LuminousExposure],
        other: Uncertain[SurfaceTension] | SurfaceTension,
    ) -> Uncertain[LuminousEfficacy]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[LuminousExposure], other: Uncertain[Time] | Time
    ) -> Uncertain[Illuminance]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[LuminousFlux], other: Uncertain[Area] | Area
    ) -> Uncertain[Illuminance]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[LuminousFlux], other: Uncertain[Frequency] | Frequency
    ) -> Uncertain[LuminousEnergy]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[LuminousFlux],
        other: Uncertain[Illuminance] | Illuminance,
    ) -> Uncertain[Area]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[LuminousFlux],
        other: Uncertain[KinematicViscosity] | KinematicViscosity,
    ) -> Uncertain[LuminousExposure]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[LuminousFlux],
        other: Uncertain[LuminousEfficacy] | LuminousEfficacy,
    ) -> Uncertain[Power]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[LuminousFlux],
        other: Uncertain[LuminousEnergy] | LuminousEnergy,
    ) -> Uncertain[Frequency]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[LuminousFlux],
        other: Uncertain[LuminousExposure] | LuminousExposure,
    ) -> Uncertain[KinematicViscosity]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[LuminousFlux],
        other: Uncertain[LuminousFlux] | LuminousFlux,
    ) -> Uncertain[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[LuminousFlux],
        other: Uncertain[LuminousIntensity] | LuminousIntensity,
    ) -> Uncertain[SolidAngle]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[LuminousFlux], other: Uncertain[Power] | Power
    ) -> Uncertain[LuminousEfficacy]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[LuminousFlux],
        other: Uncertain[Proportion] | Proportion,
    ) -> Uncertain[LuminousFlux]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[LuminousFlux],
        other: Uncertain[SolidAngle] | SolidAngle,
    ) -> Uncertain[LuminousIntensity]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[LuminousIntensity], other: Uncertain[Area] | Area
    ) -> Uncertain[Luminance]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[LuminousIntensity],
        other: Uncertain[Luminance] | Luminance,
    ) -> Uncertain[Area]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[LuminousIntensity],
        other: Uncertain[LuminousIntensity] | LuminousIntensity,
    ) -> Uncertain[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[LuminousIntensity],
        other: Uncertain[Proportion] | Proportion,
    ) -> Uncertain[LuminousIntensity]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[MagneticFieldStrength],
        other: Uncertain[Conductance] | Conductance,
    ) -> Uncertain[ElectricFieldStrength]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[MagneticFieldStrength],
        other: Uncertain[CurrentDensity] | CurrentDensity,
    ) -> Uncertain[Length]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[MagneticFieldStrength],
        other: Uncertain[DynamicViscosity] | DynamicViscosity,
    ) -> Uncertain[SpecificCharge]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[MagneticFieldStrength],
        other: Uncertain[ElectricFieldStrength] | ElectricFieldStrength,
    ) -> Uncertain[Conductance]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[MagneticFieldStrength],
        other: Uncertain[ElectricalConductivity] | ElectricalConductivity,
    ) -> Uncertain[Voltage]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[MagneticFieldStrength],
        other: Uncertain[Frequency] | Frequency,
    ) -> Uncertain[LinearChargeDensity]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[MagneticFieldStrength],
        other: Uncertain[KinematicViscosity] | KinematicViscosity,
    ) -> Uncertain[VolumeChargeDensity]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[MagneticFieldStrength],
        other: Uncertain[Length] | Length,
    ) -> Uncertain[CurrentDensity]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[MagneticFieldStrength],
        other: Uncertain[LinearChargeDensity] | LinearChargeDensity,
    ) -> Uncertain[Frequency]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[MagneticFieldStrength],
        other: Uncertain[MagneticFieldStrength] | MagneticFieldStrength,
    ) -> Uncertain[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[MagneticFieldStrength],
        other: Uncertain[Proportion] | Proportion,
    ) -> Uncertain[MagneticFieldStrength]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[MagneticFieldStrength],
        other: Uncertain[SpecificCharge] | SpecificCharge,
    ) -> Uncertain[DynamicViscosity]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[MagneticFieldStrength],
        other: Uncertain[SurfaceChargeDensity] | SurfaceChargeDensity,
    ) -> Uncertain[Velocity]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[MagneticFieldStrength],
        other: Uncertain[Velocity] | Velocity,
    ) -> Uncertain[SurfaceChargeDensity]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[MagneticFieldStrength],
        other: Uncertain[Voltage] | Voltage,
    ) -> Uncertain[ElectricalConductivity]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[MagneticFieldStrength],
        other: Uncertain[VolumeChargeDensity] | VolumeChargeDensity,
    ) -> Uncertain[KinematicViscosity]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[MagneticFlux], other: Uncertain[Area] | Area
    ) -> Uncertain[MagneticFluxDensity]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[MagneticFlux], other: Uncertain[Charge] | Charge
    ) -> Uncertain[Resistance]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[MagneticFlux], other: Uncertain[Current] | Current
    ) -> Uncertain[Inductance]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[MagneticFlux],
        other: Uncertain[ElectricalResistivity] | ElectricalResistivity,
    ) -> Uncertain[LinearChargeDensity]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[MagneticFlux],
        other: Uncertain[Inductance] | Inductance,
    ) -> Uncertain[Current]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[MagneticFlux],
        other: Uncertain[LinearChargeDensity] | LinearChargeDensity,
    ) -> Uncertain[ElectricalResistivity]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[MagneticFlux],
        other: Uncertain[MagneticFlux] | MagneticFlux,
    ) -> Uncertain[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[MagneticFlux],
        other: Uncertain[MagneticFluxDensity] | MagneticFluxDensity,
    ) -> Uncertain[Area]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[MagneticFlux],
        other: Uncertain[Proportion] | Proportion,
    ) -> Uncertain[MagneticFlux]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[MagneticFlux],
        other: Uncertain[Resistance] | Resistance,
    ) -> Uncertain[Charge]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[MagneticFlux], other: Uncertain[Time] | Time
    ) -> Uncertain[Voltage]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[MagneticFlux], other: Uncertain[Voltage] | Voltage
    ) -> Uncertain[Time]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[MagneticFluxDensity],
        other: Uncertain[CurrentDensity] | CurrentDensity,
    ) -> Uncertain[Inductance]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[MagneticFluxDensity],
        other: Uncertain[ElectricalResistivity] | ElectricalResistivity,
    ) -> Uncertain[VolumeChargeDensity]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[MagneticFluxDensity],
        other: Uncertain[Inductance] | Inductance,
    ) -> Uncertain[CurrentDensity]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[MagneticFluxDensity],
        other: Uncertain[LinearChargeDensity] | LinearChargeDensity,
    ) -> Uncertain[ResistancePerLength]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[MagneticFluxDensity],
        other: Uncertain[MagneticFieldStrength] | MagneticFieldStrength,
    ) -> Uncertain[Permeability]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[MagneticFluxDensity],
        other: Uncertain[MagneticFlux] | MagneticFlux,
    ) -> Uncertain[ReciprocalArea]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[MagneticFluxDensity],
        other: Uncertain[MagneticFluxDensity] | MagneticFluxDensity,
    ) -> Uncertain[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[MagneticFluxDensity],
        other: Uncertain[Permeability] | Permeability,
    ) -> Uncertain[MagneticFieldStrength]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[MagneticFluxDensity],
        other: Uncertain[Proportion] | Proportion,
    ) -> Uncertain[MagneticFluxDensity]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[MagneticFluxDensity],
        other: Uncertain[ReciprocalArea] | ReciprocalArea,
    ) -> Uncertain[MagneticFlux]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[MagneticFluxDensity],
        other: Uncertain[Resistance] | Resistance,
    ) -> Uncertain[SurfaceChargeDensity]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[MagneticFluxDensity],
        other: Uncertain[ResistancePerLength] | ResistancePerLength,
    ) -> Uncertain[LinearChargeDensity]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[MagneticFluxDensity],
        other: Uncertain[SurfaceChargeDensity] | SurfaceChargeDensity,
    ) -> Uncertain[Resistance]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[MagneticFluxDensity],
        other: Uncertain[VolumeChargeDensity] | VolumeChargeDensity,
    ) -> Uncertain[ElectricalResistivity]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Magnetization],
        other: Uncertain[Magnetization] | Magnetization,
    ) -> Uncertain[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Magnetization],
        other: Uncertain[Proportion] | Proportion,
    ) -> Uncertain[Magnetization]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Mass],
        other: Uncertain[AmountOfSubstance] | AmountOfSubstance,
    ) -> Uncertain[MolarMass]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Mass], other: Uncertain[Density] | Density
    ) -> Uncertain[Volume]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Mass], other: Uncertain[HeatFlux] | HeatFlux
    ) -> Uncertain[TimeCubed]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Mass], other: Uncertain[Mass] | Mass
    ) -> Uncertain[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Mass], other: Uncertain[MassFlowRate] | MassFlowRate
    ) -> Uncertain[Time]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Mass], other: Uncertain[MolarMass] | MolarMass
    ) -> Uncertain[AmountOfSubstance]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Mass], other: Uncertain[Proportion] | Proportion
    ) -> Uncertain[Mass]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Mass],
        other: Uncertain[SurfaceTension] | SurfaceTension,
    ) -> Uncertain[TimeSquared]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Mass], other: Uncertain[Time] | Time
    ) -> Uncertain[MassFlowRate]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Mass], other: Uncertain[TimeCubed] | TimeCubed
    ) -> Uncertain[HeatFlux]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Mass], other: Uncertain[TimeSquared] | TimeSquared
    ) -> Uncertain[SurfaceTension]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Mass], other: Uncertain[Volume] | Volume
    ) -> Uncertain[Density]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[MassFlowRate], other: Uncertain[Charge] | Charge
    ) -> Uncertain[MagneticFluxDensity]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[MassFlowRate], other: Uncertain[Density] | Density
    ) -> Uncertain[VolumetricFlowRate]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[MassFlowRate],
        other: Uncertain[DynamicViscosity] | DynamicViscosity,
    ) -> Uncertain[Length]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[MassFlowRate], other: Uncertain[Frequency] | Frequency
    ) -> Uncertain[Mass]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[MassFlowRate], other: Uncertain[HeatFlux] | HeatFlux
    ) -> Uncertain[TimeSquared]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[MassFlowRate], other: Uncertain[Length] | Length
    ) -> Uncertain[DynamicViscosity]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[MassFlowRate],
        other: Uncertain[MagneticFlux] | MagneticFlux,
    ) -> Uncertain[SurfaceChargeDensity]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[MassFlowRate],
        other: Uncertain[MagneticFluxDensity] | MagneticFluxDensity,
    ) -> Uncertain[Charge]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[MassFlowRate], other: Uncertain[Mass] | Mass
    ) -> Uncertain[Frequency]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[MassFlowRate],
        other: Uncertain[MassFlowRate] | MassFlowRate,
    ) -> Uncertain[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[MassFlowRate],
        other: Uncertain[MolarFlowRate] | MolarFlowRate,
    ) -> Uncertain[MolarMass]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[MassFlowRate], other: Uncertain[MolarMass] | MolarMass
    ) -> Uncertain[MolarFlowRate]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[MassFlowRate],
        other: Uncertain[Proportion] | Proportion,
    ) -> Uncertain[MassFlowRate]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[MassFlowRate],
        other: Uncertain[SurfaceChargeDensity] | SurfaceChargeDensity,
    ) -> Uncertain[MagneticFlux]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[MassFlowRate],
        other: Uncertain[SurfaceTension] | SurfaceTension,
    ) -> Uncertain[Time]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[MassFlowRate], other: Uncertain[Time] | Time
    ) -> Uncertain[SurfaceTension]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[MassFlowRate],
        other: Uncertain[TimeSquared] | TimeSquared,
    ) -> Uncertain[HeatFlux]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[MassFlowRate],
        other: Uncertain[VolumetricFlowRate] | VolumetricFlowRate,
    ) -> Uncertain[Density]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Molality], other: Uncertain[Molality] | Molality
    ) -> Uncertain[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Molality], other: Uncertain[Proportion] | Proportion
    ) -> Uncertain[Molality]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[MolarCharge], other: Uncertain[Charge] | Charge
    ) -> Uncertain[EntitiesPerAmount]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[MolarCharge],
        other: Uncertain[EntitiesPerAmount] | EntitiesPerAmount,
    ) -> Uncertain[Charge]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[MolarCharge],
        other: Uncertain[MolarCharge] | MolarCharge,
    ) -> Uncertain[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[MolarCharge], other: Uncertain[MolarMass] | MolarMass
    ) -> Uncertain[SpecificCharge]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[MolarCharge],
        other: Uncertain[MolarVolume] | MolarVolume,
    ) -> Uncertain[VolumeChargeDensity]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[MolarCharge],
        other: Uncertain[Proportion] | Proportion,
    ) -> Uncertain[MolarCharge]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[MolarCharge],
        other: Uncertain[SpecificCharge] | SpecificCharge,
    ) -> Uncertain[MolarMass]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[MolarCharge],
        other: Uncertain[VolumeChargeDensity] | VolumeChargeDensity,
    ) -> Uncertain[MolarVolume]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[MolarConcentration],
        other: Uncertain[Density] | Density,
    ) -> Uncertain[Molality]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[MolarConcentration],
        other: Uncertain[Molality] | Molality,
    ) -> Uncertain[Density]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[MolarConcentration],
        other: Uncertain[MolarConcentration] | MolarConcentration,
    ) -> Uncertain[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[MolarConcentration],
        other: Uncertain[Proportion] | Proportion,
    ) -> Uncertain[MolarConcentration]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[MolarEnergy], other: Uncertain[Energy] | Energy
    ) -> Uncertain[EntitiesPerAmount]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[MolarEnergy],
        other: Uncertain[EnergyDensity] | EnergyDensity,
    ) -> Uncertain[MolarVolume]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[MolarEnergy],
        other: Uncertain[EntitiesPerAmount] | EntitiesPerAmount,
    ) -> Uncertain[Energy]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[MolarEnergy],
        other: Uncertain[MolarCharge] | MolarCharge,
    ) -> Uncertain[Voltage]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[MolarEnergy],
        other: Uncertain[MolarEnergy] | MolarEnergy,
    ) -> Uncertain[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[MolarEnergy],
        other: Uncertain[MolarHeatCapacity] | MolarHeatCapacity,
    ) -> Uncertain[TemperatureDelta]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[MolarEnergy], other: Uncertain[Pressure] | Pressure
    ) -> Uncertain[MolarVolume]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[MolarEnergy],
        other: Uncertain[Proportion] | Proportion,
    ) -> Uncertain[MolarEnergy]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[MolarEnergy],
        other: Uncertain[SpecificEnergy] | SpecificEnergy,
    ) -> Uncertain[MolarMass]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[MolarEnergy],
        other: Uncertain[TemperatureDelta] | TemperatureDelta,
    ) -> Uncertain[MolarHeatCapacity]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[MolarEnergy],
        other: Uncertain[VelocitySquared] | VelocitySquared,
    ) -> Uncertain[MolarMass]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[MolarEnergy], other: Uncertain[Voltage] | Voltage
    ) -> Uncertain[MolarCharge]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[MolarEntropy],
        other: Uncertain[EntitiesPerAmount] | EntitiesPerAmount,
    ) -> Uncertain[Entropy]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[MolarEntropy], other: Uncertain[Entropy] | Entropy
    ) -> Uncertain[EntitiesPerAmount]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[MolarEntropy],
        other: Uncertain[MolarEntropy] | MolarEntropy,
    ) -> Uncertain[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[MolarEntropy],
        other: Uncertain[Proportion] | Proportion,
    ) -> Uncertain[MolarEntropy]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[MolarFlowRate],
        other: Uncertain[AmountOfSubstance] | AmountOfSubstance,
    ) -> Uncertain[Frequency]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[MolarFlowRate],
        other: Uncertain[Frequency] | Frequency,
    ) -> Uncertain[AmountOfSubstance]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[MolarFlowRate],
        other: Uncertain[MassFlowRate] | MassFlowRate,
    ) -> Uncertain[Molality]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[MolarFlowRate], other: Uncertain[Molality] | Molality
    ) -> Uncertain[MassFlowRate]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[MolarFlowRate],
        other: Uncertain[MolarConcentration] | MolarConcentration,
    ) -> Uncertain[VolumetricFlowRate]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[MolarFlowRate],
        other: Uncertain[MolarFlowRate] | MolarFlowRate,
    ) -> Uncertain[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[MolarFlowRate],
        other: Uncertain[Proportion] | Proportion,
    ) -> Uncertain[MolarFlowRate]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[MolarFlowRate],
        other: Uncertain[VolumetricFlowRate] | VolumetricFlowRate,
    ) -> Uncertain[MolarConcentration]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[MolarHeatCapacity],
        other: Uncertain[EntitiesPerAmount] | EntitiesPerAmount,
    ) -> Uncertain[HeatCapacity]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[MolarHeatCapacity],
        other: Uncertain[HeatCapacity] | HeatCapacity,
    ) -> Uncertain[EntitiesPerAmount]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[MolarHeatCapacity],
        other: Uncertain[MolarEnergy] | MolarEnergy,
    ) -> Uncertain[ReciprocalTemperature]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[MolarHeatCapacity],
        other: Uncertain[MolarHeatCapacity] | MolarHeatCapacity,
    ) -> Uncertain[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[MolarHeatCapacity],
        other: Uncertain[MolarMass] | MolarMass,
    ) -> Uncertain[SpecificHeatCapacity]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[MolarHeatCapacity],
        other: Uncertain[Proportion] | Proportion,
    ) -> Uncertain[MolarHeatCapacity]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[MolarHeatCapacity],
        other: Uncertain[ReciprocalTemperature] | ReciprocalTemperature,
    ) -> Uncertain[MolarEnergy]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[MolarHeatCapacity],
        other: Uncertain[SpecificHeatCapacity] | SpecificHeatCapacity,
    ) -> Uncertain[MolarMass]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[MolarMass], other: Uncertain[Density] | Density
    ) -> Uncertain[MolarVolume]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[MolarMass],
        other: Uncertain[EntitiesPerAmount] | EntitiesPerAmount,
    ) -> Uncertain[Mass]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[MolarMass], other: Uncertain[Mass] | Mass
    ) -> Uncertain[EntitiesPerAmount]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[MolarMass], other: Uncertain[MolarMass] | MolarMass
    ) -> Uncertain[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[MolarMass],
        other: Uncertain[MolarVolume] | MolarVolume,
    ) -> Uncertain[Density]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[MolarMass], other: Uncertain[Proportion] | Proportion
    ) -> Uncertain[MolarMass]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[MolarVolume],
        other: Uncertain[EntitiesPerAmount] | EntitiesPerAmount,
    ) -> Uncertain[Volume]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[MolarVolume],
        other: Uncertain[MolarVolume] | MolarVolume,
    ) -> Uncertain[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[MolarVolume],
        other: Uncertain[Proportion] | Proportion,
    ) -> Uncertain[MolarVolume]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[MolarVolume], other: Uncertain[Volume] | Volume
    ) -> Uncertain[EntitiesPerAmount]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[MomentOfInertia], other: Uncertain[Area] | Area
    ) -> Uncertain[Mass]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[MomentOfInertia],
        other: Uncertain[FirstMomentOfMass] | FirstMomentOfMass,
    ) -> Uncertain[Length]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[MomentOfInertia], other: Uncertain[Length] | Length
    ) -> Uncertain[FirstMomentOfMass]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[MomentOfInertia], other: Uncertain[Mass] | Mass
    ) -> Uncertain[Area]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[MomentOfInertia],
        other: Uncertain[MomentOfInertia] | MomentOfInertia,
    ) -> Uncertain[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[MomentOfInertia],
        other: Uncertain[Proportion] | Proportion,
    ) -> Uncertain[MomentOfInertia]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Momentum],
        other: Uncertain[AngularVelocity] | AngularVelocity,
    ) -> Uncertain[FirstMomentOfMass]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Momentum], other: Uncertain[Area] | Area
    ) -> Uncertain[DynamicViscosity]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Momentum],
        other: Uncertain[DynamicViscosity] | DynamicViscosity,
    ) -> Uncertain[Area]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Momentum],
        other: Uncertain[FirstMomentOfMass] | FirstMomentOfMass,
    ) -> Uncertain[Frequency]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Momentum], other: Uncertain[Force] | Force
    ) -> Uncertain[Time]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Momentum], other: Uncertain[Frequency] | Frequency
    ) -> Uncertain[FirstMomentOfMass]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Momentum], other: Uncertain[Impulse] | Impulse
    ) -> Uncertain[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Momentum], other: Uncertain[Length] | Length
    ) -> Uncertain[MassFlowRate]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Momentum],
        other: Uncertain[LinearChargeDensity] | LinearChargeDensity,
    ) -> Uncertain[MagneticFlux]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Momentum],
        other: Uncertain[MagneticFlux] | MagneticFlux,
    ) -> Uncertain[LinearChargeDensity]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Momentum], other: Uncertain[Mass] | Mass
    ) -> Uncertain[Velocity]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Momentum],
        other: Uncertain[MassFlowRate] | MassFlowRate,
    ) -> Uncertain[Length]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Momentum], other: Uncertain[Momentum] | Momentum
    ) -> Uncertain[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Momentum], other: Uncertain[Proportion] | Proportion
    ) -> Uncertain[Momentum]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Momentum], other: Uncertain[Time] | Time
    ) -> Uncertain[Force]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Momentum], other: Uncertain[Velocity] | Velocity
    ) -> Uncertain[Mass]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Permeability],
        other: Uncertain[Permeability] | Permeability,
    ) -> Uncertain[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Permeability],
        other: Uncertain[Proportion] | Proportion,
    ) -> Uncertain[Permeability]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Permeability],
        other: Uncertain[ResistancePerLength] | ResistancePerLength,
    ) -> Uncertain[Time]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Permeability], other: Uncertain[Time] | Time
    ) -> Uncertain[ResistancePerLength]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Permittivity],
        other: Uncertain[ElectricalConductivity] | ElectricalConductivity,
    ) -> Uncertain[Time]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Permittivity],
        other: Uncertain[Permittivity] | Permittivity,
    ) -> Uncertain[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Permittivity],
        other: Uncertain[Proportion] | Proportion,
    ) -> Uncertain[Permittivity]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Permittivity], other: Uncertain[Time] | Time
    ) -> Uncertain[ElectricalConductivity]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Power],
        other: Uncertain[AngularAcceleration] | AngularAcceleration,
    ) -> Uncertain[AngularMomentum]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Power],
        other: Uncertain[AngularMomentum] | AngularMomentum,
    ) -> Uncertain[AngularAcceleration]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Power],
        other: Uncertain[AngularVelocity] | AngularVelocity,
    ) -> Uncertain[Torque]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Power], other: Uncertain[Area] | Area
    ) -> Uncertain[HeatFlux]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Power], other: Uncertain[Conductance] | Conductance
    ) -> Uncertain[VoltageSquared]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Power], other: Uncertain[Current] | Current
    ) -> Uncertain[Voltage]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Power],
        other: Uncertain[CurrentSquared] | CurrentSquared,
    ) -> Uncertain[Resistance]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Power], other: Uncertain[Energy] | Energy
    ) -> Uncertain[Frequency]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Power],
        other: Uncertain[EnergyDensity] | EnergyDensity,
    ) -> Uncertain[VolumetricFlowRate]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Power],
        other: Uncertain[FirstMomentOfMass] | FirstMomentOfMass,
    ) -> Uncertain[Jerk]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Power], other: Uncertain[Force] | Force
    ) -> Uncertain[Velocity]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Power], other: Uncertain[Frequency] | Frequency
    ) -> Uncertain[Energy]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Power], other: Uncertain[HeatCapacity] | HeatCapacity
    ) -> Uncertain[HeatingRate]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Power], other: Uncertain[HeatFlux] | HeatFlux
    ) -> Uncertain[Area]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Power], other: Uncertain[HeatingRate] | HeatingRate
    ) -> Uncertain[HeatCapacity]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Power], other: Uncertain[Impulse] | Impulse
    ) -> Uncertain[Acceleration]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Power], other: Uncertain[Jerk] | Jerk
    ) -> Uncertain[FirstMomentOfMass]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Power],
        other: Uncertain[KinematicViscosity] | KinematicViscosity,
    ) -> Uncertain[SurfaceTension]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Power],
        other: Uncertain[LengthTemperature] | LengthTemperature,
    ) -> Uncertain[ThermalConductivity]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Power], other: Uncertain[Mass] | Mass
    ) -> Uncertain[SpecificPower]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Power], other: Uncertain[MolarEnergy] | MolarEnergy
    ) -> Uncertain[MolarFlowRate]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Power],
        other: Uncertain[MolarFlowRate] | MolarFlowRate,
    ) -> Uncertain[MolarEnergy]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Power], other: Uncertain[Momentum] | Momentum
    ) -> Uncertain[Acceleration]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Power], other: Uncertain[Power] | Power
    ) -> Uncertain[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Power], other: Uncertain[Pressure] | Pressure
    ) -> Uncertain[VolumetricFlowRate]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Power], other: Uncertain[Proportion] | Proportion
    ) -> Uncertain[Power]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Power], other: Uncertain[Resistance] | Resistance
    ) -> Uncertain[CurrentSquared]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Power],
        other: Uncertain[SpecificEnergy] | SpecificEnergy,
    ) -> Uncertain[MassFlowRate]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Power],
        other: Uncertain[SpecificPower] | SpecificPower,
    ) -> Uncertain[Mass]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Power],
        other: Uncertain[SurfaceTension] | SurfaceTension,
    ) -> Uncertain[KinematicViscosity]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Power],
        other: Uncertain[TemperatureDelta] | TemperatureDelta,
    ) -> Uncertain[ThermalConductance]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Power],
        other: Uncertain[ThermalConductance] | ThermalConductance,
    ) -> Uncertain[TemperatureDelta]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Power],
        other: Uncertain[ThermalConductivity] | ThermalConductivity,
    ) -> Uncertain[LengthTemperature]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Power], other: Uncertain[Torque] | Torque
    ) -> Uncertain[AngularVelocity]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Power], other: Uncertain[Velocity] | Velocity
    ) -> Uncertain[Force]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Power],
        other: Uncertain[VelocitySquared] | VelocitySquared,
    ) -> Uncertain[MassFlowRate]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Power], other: Uncertain[Voltage] | Voltage
    ) -> Uncertain[Current]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Power],
        other: Uncertain[VoltageSquared] | VoltageSquared,
    ) -> Uncertain[Conductance]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Pressure], other: Uncertain[Density] | Density
    ) -> Uncertain[SpecificEnergy]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Pressure],
        other: Uncertain[DynamicViscosity] | DynamicViscosity,
    ) -> Uncertain[Frequency]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Pressure],
        other: Uncertain[ElectricFieldStrength] | ElectricFieldStrength,
    ) -> Uncertain[SurfaceChargeDensity]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Pressure],
        other: Uncertain[ElectricFieldStrengthSquared] | ElectricFieldStrengthSquared,
    ) -> Uncertain[Permittivity]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Pressure],
        other: Uncertain[EnergyDensity] | EnergyDensity,
    ) -> Uncertain[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Pressure], other: Uncertain[Force] | Force
    ) -> Uncertain[ReciprocalArea]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Pressure], other: Uncertain[Frequency] | Frequency
    ) -> Uncertain[DynamicViscosity]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Pressure], other: Uncertain[Impulse] | Impulse
    ) -> Uncertain[SurfaceActivity]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Pressure],
        other: Uncertain[MagneticFieldStrength] | MagneticFieldStrength,
    ) -> Uncertain[MagneticFluxDensity]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Pressure],
        other: Uncertain[MagneticFluxDensity] | MagneticFluxDensity,
    ) -> Uncertain[MagneticFieldStrength]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Pressure],
        other: Uncertain[MolarConcentration] | MolarConcentration,
    ) -> Uncertain[MolarEnergy]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Pressure], other: Uncertain[MolarEnergy] | MolarEnergy
    ) -> Uncertain[MolarConcentration]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Pressure], other: Uncertain[Momentum] | Momentum
    ) -> Uncertain[SurfaceActivity]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Pressure],
        other: Uncertain[Permittivity] | Permittivity,
    ) -> Uncertain[ElectricFieldStrengthSquared]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Pressure], other: Uncertain[Pressure] | Pressure
    ) -> Uncertain[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Pressure], other: Uncertain[Proportion] | Proportion
    ) -> Uncertain[Pressure]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Pressure],
        other: Uncertain[ReciprocalArea] | ReciprocalArea,
    ) -> Uncertain[Force]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Pressure],
        other: Uncertain[SpecificEnergy] | SpecificEnergy,
    ) -> Uncertain[Density]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Pressure],
        other: Uncertain[SurfaceChargeDensity] | SurfaceChargeDensity,
    ) -> Uncertain[ElectricFieldStrength]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Pressure],
        other: Uncertain[VelocitySquared] | VelocitySquared,
    ) -> Uncertain[Density]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Pressure], other: Uncertain[Voltage] | Voltage
    ) -> Uncertain[VolumeChargeDensity]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Pressure],
        other: Uncertain[VolumeChargeDensity] | VolumeChargeDensity,
    ) -> Uncertain[Voltage]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Proportion],
        other: Uncertain[AmountOfSubstance] | AmountOfSubstance,
    ) -> Uncertain[EntitiesPerAmount]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Proportion], other: Uncertain[Area] | Area
    ) -> Uncertain[ReciprocalArea]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Proportion],
        other: Uncertain[Conductance] | Conductance,
    ) -> Uncertain[Resistance]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Proportion],
        other: Uncertain[ElectricalConductivity] | ElectricalConductivity,
    ) -> Uncertain[ElectricalResistivity]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Proportion],
        other: Uncertain[ElectricalResistivity] | ElectricalResistivity,
    ) -> Uncertain[ElectricalConductivity]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Proportion],
        other: Uncertain[EntitiesPerAmount] | EntitiesPerAmount,
    ) -> Uncertain[AmountOfSubstance]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Proportion], other: Uncertain[Frequency] | Frequency
    ) -> Uncertain[Time]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Proportion],
        other: Uncertain[FrequencySquared] | FrequencySquared,
    ) -> Uncertain[TimeSquared]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Proportion],
        other: Uncertain[FuelConsumption] | FuelConsumption,
    ) -> Uncertain[FuelEconomy]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Proportion],
        other: Uncertain[FuelEconomy] | FuelEconomy,
    ) -> Uncertain[FuelConsumption]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Proportion], other: Uncertain[Molality] | Molality
    ) -> Uncertain[MolarMass]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Proportion],
        other: Uncertain[MolarConcentration] | MolarConcentration,
    ) -> Uncertain[MolarVolume]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Proportion], other: Uncertain[MolarMass] | MolarMass
    ) -> Uncertain[Molality]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Proportion],
        other: Uncertain[MolarVolume] | MolarVolume,
    ) -> Uncertain[MolarConcentration]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Proportion], other: Uncertain[Proportion] | Proportion
    ) -> Uncertain[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Proportion],
        other: Uncertain[ReciprocalArea] | ReciprocalArea,
    ) -> Uncertain[Area]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Proportion],
        other: Uncertain[ReciprocalTemperature] | ReciprocalTemperature,
    ) -> Uncertain[TemperatureDelta]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Proportion], other: Uncertain[Resistance] | Resistance
    ) -> Uncertain[Conductance]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Proportion], other: Uncertain[SampleRate] | SampleRate
    ) -> Uncertain[SamplingPeriod]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Proportion],
        other: Uncertain[SamplingPeriod] | SamplingPeriod,
    ) -> Uncertain[SampleRate]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Proportion],
        other: Uncertain[TemperatureDelta] | TemperatureDelta,
    ) -> Uncertain[ReciprocalTemperature]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Proportion],
        other: Uncertain[ThermalConductance] | ThermalConductance,
    ) -> Uncertain[ThermalResistance]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Proportion],
        other: Uncertain[ThermalResistance] | ThermalResistance,
    ) -> Uncertain[ThermalConductance]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Proportion], other: Uncertain[Time] | Time
    ) -> Uncertain[Frequency]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Proportion],
        other: Uncertain[TimeSquared] | TimeSquared,
    ) -> Uncertain[FrequencySquared]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Reactance], other: Uncertain[Proportion] | Proportion
    ) -> Uncertain[Reactance]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Reactance], other: Uncertain[Reactance] | Reactance
    ) -> Uncertain[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[ReactivePower],
        other: Uncertain[Proportion] | Proportion,
    ) -> Uncertain[ReactivePower]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[ReactivePower],
        other: Uncertain[ReactivePower] | ReactivePower,
    ) -> Uncertain[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[ReciprocalArea],
        other: Uncertain[ElectricalConductivity] | ElectricalConductivity,
    ) -> Uncertain[ResistancePerLength]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[ReciprocalArea],
        other: Uncertain[Proportion] | Proportion,
    ) -> Uncertain[ReciprocalArea]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[ReciprocalArea],
        other: Uncertain[ReciprocalArea] | ReciprocalArea,
    ) -> Uncertain[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[ReciprocalArea],
        other: Uncertain[ResistancePerLength] | ResistancePerLength,
    ) -> Uncertain[ElectricalConductivity]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[ReciprocalArea],
        other: Uncertain[SurfaceActivity] | SurfaceActivity,
    ) -> Uncertain[Time]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[ReciprocalArea], other: Uncertain[Time] | Time
    ) -> Uncertain[SurfaceActivity]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[ReciprocalTemperature],
        other: Uncertain[Proportion] | Proportion,
    ) -> Uncertain[ReciprocalTemperature]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[ReciprocalTemperature],
        other: Uncertain[ReciprocalTemperature] | ReciprocalTemperature,
    ) -> Uncertain[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Resistance], other: Uncertain[Frequency] | Frequency
    ) -> Uncertain[Inductance]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Resistance], other: Uncertain[Inductance] | Inductance
    ) -> Uncertain[Frequency]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Resistance], other: Uncertain[Length] | Length
    ) -> Uncertain[ResistancePerLength]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Resistance],
        other: Uncertain[Permeability] | Permeability,
    ) -> Uncertain[Velocity]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Resistance], other: Uncertain[Proportion] | Proportion
    ) -> Uncertain[Resistance]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Resistance], other: Uncertain[Resistance] | Resistance
    ) -> Uncertain[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Resistance],
        other: Uncertain[ResistancePerLength] | ResistancePerLength,
    ) -> Uncertain[Length]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Resistance], other: Uncertain[Velocity] | Velocity
    ) -> Uncertain[Permeability]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[ResistancePerLength],
        other: Uncertain[ElectricalResistivity] | ElectricalResistivity,
    ) -> Uncertain[ReciprocalArea]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[ResistancePerLength],
        other: Uncertain[Frequency] | Frequency,
    ) -> Uncertain[Permeability]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[ResistancePerLength],
        other: Uncertain[Permeability] | Permeability,
    ) -> Uncertain[Frequency]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[ResistancePerLength],
        other: Uncertain[Proportion] | Proportion,
    ) -> Uncertain[ResistancePerLength]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[ResistancePerLength],
        other: Uncertain[ReciprocalArea] | ReciprocalArea,
    ) -> Uncertain[ElectricalResistivity]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[ResistancePerLength],
        other: Uncertain[ResistancePerLength] | ResistancePerLength,
    ) -> Uncertain[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[SampleRate], other: Uncertain[Proportion] | Proportion
    ) -> Uncertain[SampleRate]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[SampleRate], other: Uncertain[SampleRate] | SampleRate
    ) -> Uncertain[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[SamplingPeriod],
        other: Uncertain[Proportion] | Proportion,
    ) -> Uncertain[SamplingPeriod]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[SamplingPeriod],
        other: Uncertain[SamplingPeriod] | SamplingPeriod,
    ) -> Uncertain[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Snap], other: Uncertain[Acceleration] | Acceleration
    ) -> Uncertain[FrequencySquared]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Snap], other: Uncertain[Frequency] | Frequency
    ) -> Uncertain[Jerk]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Snap],
        other: Uncertain[FrequencySquared] | FrequencySquared,
    ) -> Uncertain[Acceleration]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Snap], other: Uncertain[Jerk] | Jerk
    ) -> Uncertain[Frequency]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Snap], other: Uncertain[Proportion] | Proportion
    ) -> Uncertain[Snap]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Snap], other: Uncertain[Snap] | Snap
    ) -> Uncertain[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[SolidAngle], other: Uncertain[Proportion] | Proportion
    ) -> Uncertain[SolidAngle]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[SolidAngle], other: Uncertain[SolidAngle] | SolidAngle
    ) -> Uncertain[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[SpecificActivity],
        other: Uncertain[Proportion] | Proportion,
    ) -> Uncertain[SpecificActivity]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[SpecificActivity],
        other: Uncertain[SpecificActivity] | SpecificActivity,
    ) -> Uncertain[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[SpecificCharge], other: Uncertain[Molality] | Molality
    ) -> Uncertain[MolarCharge]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[SpecificCharge],
        other: Uncertain[MolarCharge] | MolarCharge,
    ) -> Uncertain[Molality]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[SpecificCharge],
        other: Uncertain[Proportion] | Proportion,
    ) -> Uncertain[SpecificCharge]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[SpecificCharge],
        other: Uncertain[SpecificCharge] | SpecificCharge,
    ) -> Uncertain[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[SpecificCharge],
        other: Uncertain[SpecificCurrent] | SpecificCurrent,
    ) -> Uncertain[Time]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[SpecificCharge], other: Uncertain[Time] | Time
    ) -> Uncertain[SpecificCurrent]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[SpecificCurrent], other: Uncertain[Charge] | Charge
    ) -> Uncertain[SpecificActivity]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[SpecificCurrent],
        other: Uncertain[Frequency] | Frequency,
    ) -> Uncertain[SpecificCharge]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[SpecificCurrent],
        other: Uncertain[Proportion] | Proportion,
    ) -> Uncertain[SpecificCurrent]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[SpecificCurrent],
        other: Uncertain[SpecificActivity] | SpecificActivity,
    ) -> Uncertain[Charge]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[SpecificCurrent],
        other: Uncertain[SpecificCharge] | SpecificCharge,
    ) -> Uncertain[Frequency]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[SpecificCurrent],
        other: Uncertain[SpecificCurrent] | SpecificCurrent,
    ) -> Uncertain[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[SpecificEnergy],
        other: Uncertain[Acceleration] | Acceleration,
    ) -> Uncertain[Length]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[SpecificEnergy], other: Uncertain[Area] | Area
    ) -> Uncertain[FrequencySquared]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[SpecificEnergy],
        other: Uncertain[Frequency] | Frequency,
    ) -> Uncertain[KinematicViscosity]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[SpecificEnergy],
        other: Uncertain[FrequencySquared] | FrequencySquared,
    ) -> Uncertain[Area]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[SpecificEnergy],
        other: Uncertain[KinematicViscosity] | KinematicViscosity,
    ) -> Uncertain[Frequency]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[SpecificEnergy], other: Uncertain[Length] | Length
    ) -> Uncertain[Acceleration]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[SpecificEnergy],
        other: Uncertain[MagneticFlux] | MagneticFlux,
    ) -> Uncertain[SpecificCurrent]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[SpecificEnergy], other: Uncertain[Molality] | Molality
    ) -> Uncertain[MolarEnergy]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[SpecificEnergy],
        other: Uncertain[MolarEnergy] | MolarEnergy,
    ) -> Uncertain[Molality]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[SpecificEnergy],
        other: Uncertain[Proportion] | Proportion,
    ) -> Uncertain[SpecificEnergy]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[SpecificEnergy],
        other: Uncertain[SpecificCharge] | SpecificCharge,
    ) -> Uncertain[Voltage]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[SpecificEnergy],
        other: Uncertain[SpecificCurrent] | SpecificCurrent,
    ) -> Uncertain[MagneticFlux]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[SpecificEnergy],
        other: Uncertain[SpecificEnergy] | SpecificEnergy,
    ) -> Uncertain[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[SpecificEnergy],
        other: Uncertain[SpecificHeatCapacity] | SpecificHeatCapacity,
    ) -> Uncertain[TemperatureDelta]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[SpecificEnergy],
        other: Uncertain[SpecificPower] | SpecificPower,
    ) -> Uncertain[Time]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[SpecificEnergy],
        other: Uncertain[TemperatureDelta] | TemperatureDelta,
    ) -> Uncertain[SpecificHeatCapacity]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[SpecificEnergy], other: Uncertain[Time] | Time
    ) -> Uncertain[SpecificPower]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[SpecificEnergy], other: Uncertain[Velocity] | Velocity
    ) -> Uncertain[Velocity]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[SpecificEnergy],
        other: Uncertain[VelocitySquared] | VelocitySquared,
    ) -> Uncertain[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[SpecificEnergy], other: Uncertain[Voltage] | Voltage
    ) -> Uncertain[SpecificCharge]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[SpecificEntropy],
        other: Uncertain[Proportion] | Proportion,
    ) -> Uncertain[SpecificEntropy]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[SpecificEntropy],
        other: Uncertain[SpecificEntropy] | SpecificEntropy,
    ) -> Uncertain[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[SpecificHeatCapacity],
        other: Uncertain[Molality] | Molality,
    ) -> Uncertain[MolarHeatCapacity]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[SpecificHeatCapacity],
        other: Uncertain[MolarHeatCapacity] | MolarHeatCapacity,
    ) -> Uncertain[Molality]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[SpecificHeatCapacity],
        other: Uncertain[Proportion] | Proportion,
    ) -> Uncertain[SpecificHeatCapacity]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[SpecificHeatCapacity],
        other: Uncertain[SpecificEnergy] | SpecificEnergy,
    ) -> Uncertain[ReciprocalTemperature]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[SpecificHeatCapacity],
        other: Uncertain[SpecificHeatCapacity] | SpecificHeatCapacity,
    ) -> Uncertain[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[SpecificHeatCapacity],
        other: Uncertain[VelocitySquared] | VelocitySquared,
    ) -> Uncertain[ReciprocalTemperature]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[SpecificPower],
        other: Uncertain[Acceleration] | Acceleration,
    ) -> Uncertain[Velocity]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[SpecificPower], other: Uncertain[Energy] | Energy
    ) -> Uncertain[SpecificActivity]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[SpecificPower],
        other: Uncertain[FrequencySquared] | FrequencySquared,
    ) -> Uncertain[KinematicViscosity]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[SpecificPower],
        other: Uncertain[HeatingRate] | HeatingRate,
    ) -> Uncertain[SpecificHeatCapacity]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[SpecificPower], other: Uncertain[Jerk] | Jerk
    ) -> Uncertain[Length]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[SpecificPower],
        other: Uncertain[KinematicViscosity] | KinematicViscosity,
    ) -> Uncertain[FrequencySquared]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[SpecificPower], other: Uncertain[Length] | Length
    ) -> Uncertain[Jerk]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[SpecificPower],
        other: Uncertain[Proportion] | Proportion,
    ) -> Uncertain[SpecificPower]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[SpecificPower],
        other: Uncertain[SpecificActivity] | SpecificActivity,
    ) -> Uncertain[Energy]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[SpecificPower],
        other: Uncertain[SpecificCurrent] | SpecificCurrent,
    ) -> Uncertain[Voltage]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[SpecificPower],
        other: Uncertain[SpecificEnergy] | SpecificEnergy,
    ) -> Uncertain[Frequency]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[SpecificPower],
        other: Uncertain[SpecificHeatCapacity] | SpecificHeatCapacity,
    ) -> Uncertain[HeatingRate]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[SpecificPower],
        other: Uncertain[SpecificPower] | SpecificPower,
    ) -> Uncertain[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[SpecificPower], other: Uncertain[Velocity] | Velocity
    ) -> Uncertain[Acceleration]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[SpecificPower],
        other: Uncertain[VelocitySquared] | VelocitySquared,
    ) -> Uncertain[Frequency]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[SpecificPower], other: Uncertain[Voltage] | Voltage
    ) -> Uncertain[SpecificCurrent]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Stress],
        other: Uncertain[DynamicViscosity] | DynamicViscosity,
    ) -> Uncertain[Frequency]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Stress], other: Uncertain[Frequency] | Frequency
    ) -> Uncertain[DynamicViscosity]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Stress], other: Uncertain[Proportion] | Proportion
    ) -> Uncertain[Stress]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Stress], other: Uncertain[Stress] | Stress
    ) -> Uncertain[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[SurfaceActivity],
        other: Uncertain[ActivityConcentration] | ActivityConcentration,
    ) -> Uncertain[Length]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[SurfaceActivity],
        other: Uncertain[Frequency] | Frequency,
    ) -> Uncertain[ReciprocalArea]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[SurfaceActivity], other: Uncertain[Length] | Length
    ) -> Uncertain[ActivityConcentration]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[SurfaceActivity],
        other: Uncertain[Proportion] | Proportion,
    ) -> Uncertain[SurfaceActivity]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[SurfaceActivity],
        other: Uncertain[ReciprocalArea] | ReciprocalArea,
    ) -> Uncertain[Frequency]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[SurfaceActivity],
        other: Uncertain[SurfaceActivity] | SurfaceActivity,
    ) -> Uncertain[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[SurfaceChargeDensity],
        other: Uncertain[Charge] | Charge,
    ) -> Uncertain[ReciprocalArea]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[SurfaceChargeDensity],
        other: Uncertain[Conductance] | Conductance,
    ) -> Uncertain[MagneticFluxDensity]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[SurfaceChargeDensity],
        other: Uncertain[CurrentDensity] | CurrentDensity,
    ) -> Uncertain[Time]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[SurfaceChargeDensity],
        other: Uncertain[ElectricFieldStrength] | ElectricFieldStrength,
    ) -> Uncertain[Permittivity]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[SurfaceChargeDensity],
        other: Uncertain[Length] | Length,
    ) -> Uncertain[VolumeChargeDensity]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[SurfaceChargeDensity],
        other: Uncertain[MagneticFluxDensity] | MagneticFluxDensity,
    ) -> Uncertain[Conductance]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[SurfaceChargeDensity],
        other: Uncertain[Permittivity] | Permittivity,
    ) -> Uncertain[ElectricFieldStrength]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[SurfaceChargeDensity],
        other: Uncertain[Proportion] | Proportion,
    ) -> Uncertain[SurfaceChargeDensity]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[SurfaceChargeDensity],
        other: Uncertain[ReciprocalArea] | ReciprocalArea,
    ) -> Uncertain[Charge]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[SurfaceChargeDensity],
        other: Uncertain[SurfaceChargeDensity] | SurfaceChargeDensity,
    ) -> Uncertain[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[SurfaceChargeDensity], other: Uncertain[Time] | Time
    ) -> Uncertain[CurrentDensity]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[SurfaceChargeDensity],
        other: Uncertain[VolumeChargeDensity] | VolumeChargeDensity,
    ) -> Uncertain[Length]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[SurfaceTension],
        other: Uncertain[Capacitance] | Capacitance,
    ) -> Uncertain[ElectricFieldStrengthSquared]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[SurfaceTension], other: Uncertain[Current] | Current
    ) -> Uncertain[MagneticFluxDensity]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[SurfaceTension],
        other: Uncertain[CurrentDensity] | CurrentDensity,
    ) -> Uncertain[MagneticFlux]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[SurfaceTension],
        other: Uncertain[DynamicViscosity] | DynamicViscosity,
    ) -> Uncertain[Velocity]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[SurfaceTension],
        other: Uncertain[ElectricFieldStrength] | ElectricFieldStrength,
    ) -> Uncertain[LinearChargeDensity]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[SurfaceTension],
        other: Uncertain[ElectricFieldStrengthSquared] | ElectricFieldStrengthSquared,
    ) -> Uncertain[Capacitance]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[SurfaceTension], other: Uncertain[Energy] | Energy
    ) -> Uncertain[ReciprocalArea]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[SurfaceTension],
        other: Uncertain[EnergyDensity] | EnergyDensity,
    ) -> Uncertain[Length]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[SurfaceTension],
        other: Uncertain[Frequency] | Frequency,
    ) -> Uncertain[MassFlowRate]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[SurfaceTension],
        other: Uncertain[FrequencySquared] | FrequencySquared,
    ) -> Uncertain[Mass]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[SurfaceTension], other: Uncertain[HeatFlux] | HeatFlux
    ) -> Uncertain[Time]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[SurfaceTension], other: Uncertain[Length] | Length
    ) -> Uncertain[Pressure]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[SurfaceTension],
        other: Uncertain[LinearChargeDensity] | LinearChargeDensity,
    ) -> Uncertain[ElectricFieldStrength]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[SurfaceTension],
        other: Uncertain[MagneticFlux] | MagneticFlux,
    ) -> Uncertain[CurrentDensity]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[SurfaceTension],
        other: Uncertain[MagneticFluxDensity] | MagneticFluxDensity,
    ) -> Uncertain[Current]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[SurfaceTension], other: Uncertain[Mass] | Mass
    ) -> Uncertain[FrequencySquared]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[SurfaceTension],
        other: Uncertain[MassFlowRate] | MassFlowRate,
    ) -> Uncertain[Frequency]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[SurfaceTension], other: Uncertain[Pressure] | Pressure
    ) -> Uncertain[Length]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[SurfaceTension],
        other: Uncertain[Proportion] | Proportion,
    ) -> Uncertain[SurfaceTension]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[SurfaceTension],
        other: Uncertain[ReciprocalArea] | ReciprocalArea,
    ) -> Uncertain[Energy]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[SurfaceTension],
        other: Uncertain[SurfaceChargeDensity] | SurfaceChargeDensity,
    ) -> Uncertain[Voltage]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[SurfaceTension],
        other: Uncertain[SurfaceTension] | SurfaceTension,
    ) -> Uncertain[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[SurfaceTension], other: Uncertain[Time] | Time
    ) -> Uncertain[HeatFlux]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[SurfaceTension], other: Uncertain[Velocity] | Velocity
    ) -> Uncertain[DynamicViscosity]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[SurfaceTension], other: Uncertain[Voltage] | Voltage
    ) -> Uncertain[SurfaceChargeDensity]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[TemperatureDelta],
        other: Uncertain[HeatingRate] | HeatingRate,
    ) -> Uncertain[Time]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[TemperatureDelta], other: Uncertain[Length] | Length
    ) -> Uncertain[TemperatureGradient]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[TemperatureDelta], other: Uncertain[Power] | Power
    ) -> Uncertain[ThermalResistance]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[TemperatureDelta],
        other: Uncertain[Proportion] | Proportion,
    ) -> Uncertain[TemperatureDelta]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[TemperatureDelta],
        other: Uncertain[TemperatureDelta] | TemperatureDelta,
    ) -> Uncertain[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[TemperatureDelta],
        other: Uncertain[TemperatureGradient] | TemperatureGradient,
    ) -> Uncertain[Length]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[TemperatureDelta],
        other: Uncertain[ThermalResistance] | ThermalResistance,
    ) -> Uncertain[Power]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[TemperatureDelta], other: Uncertain[Time] | Time
    ) -> Uncertain[HeatingRate]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[TemperatureGradient],
        other: Uncertain[LengthTemperature] | LengthTemperature,
    ) -> Uncertain[ReciprocalArea]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[TemperatureGradient],
        other: Uncertain[Proportion] | Proportion,
    ) -> Uncertain[TemperatureGradient]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[TemperatureGradient],
        other: Uncertain[ReciprocalArea] | ReciprocalArea,
    ) -> Uncertain[LengthTemperature]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[TemperatureGradient],
        other: Uncertain[TemperatureGradient] | TemperatureGradient,
    ) -> Uncertain[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[ThermalConductance],
        other: Uncertain[Frequency] | Frequency,
    ) -> Uncertain[HeatCapacity]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[ThermalConductance],
        other: Uncertain[HeatCapacity] | HeatCapacity,
    ) -> Uncertain[Frequency]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[ThermalConductance], other: Uncertain[Length] | Length
    ) -> Uncertain[ThermalConductivity]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[ThermalConductance],
        other: Uncertain[MassFlowRate] | MassFlowRate,
    ) -> Uncertain[SpecificHeatCapacity]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[ThermalConductance],
        other: Uncertain[MolarFlowRate] | MolarFlowRate,
    ) -> Uncertain[MolarHeatCapacity]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[ThermalConductance],
        other: Uncertain[MolarHeatCapacity] | MolarHeatCapacity,
    ) -> Uncertain[MolarFlowRate]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[ThermalConductance], other: Uncertain[Power] | Power
    ) -> Uncertain[ReciprocalTemperature]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[ThermalConductance],
        other: Uncertain[Proportion] | Proportion,
    ) -> Uncertain[ThermalConductance]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[ThermalConductance],
        other: Uncertain[ReciprocalTemperature] | ReciprocalTemperature,
    ) -> Uncertain[Power]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[ThermalConductance],
        other: Uncertain[SpecificHeatCapacity] | SpecificHeatCapacity,
    ) -> Uncertain[MassFlowRate]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[ThermalConductance],
        other: Uncertain[ThermalConductance] | ThermalConductance,
    ) -> Uncertain[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[ThermalConductance],
        other: Uncertain[ThermalConductivity] | ThermalConductivity,
    ) -> Uncertain[Length]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[ThermalConductivity],
        other: Uncertain[DynamicViscosity] | DynamicViscosity,
    ) -> Uncertain[SpecificHeatCapacity]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[ThermalConductivity],
        other: Uncertain[Proportion] | Proportion,
    ) -> Uncertain[ThermalConductivity]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[ThermalConductivity],
        other: Uncertain[SpecificHeatCapacity] | SpecificHeatCapacity,
    ) -> Uncertain[DynamicViscosity]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[ThermalConductivity],
        other: Uncertain[ThermalConductivity] | ThermalConductivity,
    ) -> Uncertain[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[ThermalResistance],
        other: Uncertain[Proportion] | Proportion,
    ) -> Uncertain[ThermalResistance]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[ThermalResistance],
        other: Uncertain[ThermalResistance] | ThermalResistance,
    ) -> Uncertain[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Time], other: Uncertain[Capacitance] | Capacitance
    ) -> Uncertain[Resistance]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Time], other: Uncertain[Conductance] | Conductance
    ) -> Uncertain[Inductance]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Time],
        other: Uncertain[ElectricalResistivity] | ElectricalResistivity,
    ) -> Uncertain[Permittivity]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Time], other: Uncertain[Frequency] | Frequency
    ) -> Uncertain[TimeSquared]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Time],
        other: Uncertain[FrequencySquared] | FrequencySquared,
    ) -> Uncertain[TimeCubed]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Time], other: Uncertain[HeatCapacity] | HeatCapacity
    ) -> Uncertain[ThermalResistance]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Time], other: Uncertain[Inductance] | Inductance
    ) -> Uncertain[Conductance]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Time], other: Uncertain[Permittivity] | Permittivity
    ) -> Uncertain[ElectricalResistivity]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Time], other: Uncertain[Proportion] | Proportion
    ) -> Uncertain[Time]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Time], other: Uncertain[Resistance] | Resistance
    ) -> Uncertain[Capacitance]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Time],
        other: Uncertain[ThermalResistance] | ThermalResistance,
    ) -> Uncertain[HeatCapacity]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Time], other: Uncertain[Time] | Time
    ) -> Uncertain[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Time], other: Uncertain[TimeCubed] | TimeCubed
    ) -> Uncertain[FrequencySquared]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Time], other: Uncertain[TimeSquared] | TimeSquared
    ) -> Uncertain[Frequency]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[TimeCubed], other: Uncertain[Frequency] | Frequency
    ) -> Uncertain[TimeFourthPower]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[TimeCubed], other: Uncertain[Proportion] | Proportion
    ) -> Uncertain[TimeCubed]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[TimeCubed], other: Uncertain[Time] | Time
    ) -> Uncertain[TimeSquared]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[TimeCubed], other: Uncertain[TimeCubed] | TimeCubed
    ) -> Uncertain[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[TimeCubed],
        other: Uncertain[TimeFourthPower] | TimeFourthPower,
    ) -> Uncertain[Frequency]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[TimeCubed],
        other: Uncertain[TimeSquared] | TimeSquared,
    ) -> Uncertain[Time]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[TimeFourthPower],
        other: Uncertain[Proportion] | Proportion,
    ) -> Uncertain[TimeFourthPower]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[TimeFourthPower], other: Uncertain[Time] | Time
    ) -> Uncertain[TimeCubed]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[TimeFourthPower],
        other: Uncertain[TimeCubed] | TimeCubed,
    ) -> Uncertain[Time]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[TimeFourthPower],
        other: Uncertain[TimeFourthPower] | TimeFourthPower,
    ) -> Uncertain[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[TimeFourthPower],
        other: Uncertain[TimeSquared] | TimeSquared,
    ) -> Uncertain[TimeSquared]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[TimeSquared],
        other: Uncertain[Capacitance] | Capacitance,
    ) -> Uncertain[Inductance]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[TimeSquared], other: Uncertain[Frequency] | Frequency
    ) -> Uncertain[TimeCubed]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[TimeSquared],
        other: Uncertain[FrequencySquared] | FrequencySquared,
    ) -> Uncertain[TimeFourthPower]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[TimeSquared],
        other: Uncertain[Inductance] | Inductance,
    ) -> Uncertain[Capacitance]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[TimeSquared],
        other: Uncertain[Proportion] | Proportion,
    ) -> Uncertain[TimeSquared]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[TimeSquared], other: Uncertain[Time] | Time
    ) -> Uncertain[Time]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[TimeSquared], other: Uncertain[TimeCubed] | TimeCubed
    ) -> Uncertain[Frequency]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[TimeSquared],
        other: Uncertain[TimeFourthPower] | TimeFourthPower,
    ) -> Uncertain[FrequencySquared]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[TimeSquared],
        other: Uncertain[TimeSquared] | TimeSquared,
    ) -> Uncertain[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Torque],
        other: Uncertain[AngularAcceleration] | AngularAcceleration,
    ) -> Uncertain[MomentOfInertia]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Torque],
        other: Uncertain[AngularMomentum] | AngularMomentum,
    ) -> Uncertain[Frequency]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Torque], other: Uncertain[Force] | Force
    ) -> Uncertain[Length]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Torque], other: Uncertain[Frequency] | Frequency
    ) -> Uncertain[AngularMomentum]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Torque], other: Uncertain[Length] | Length
    ) -> Uncertain[Force]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Torque],
        other: Uncertain[MomentOfInertia] | MomentOfInertia,
    ) -> Uncertain[AngularAcceleration]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Torque], other: Uncertain[Proportion] | Proportion
    ) -> Uncertain[Torque]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Torque], other: Uncertain[Torque] | Torque
    ) -> Uncertain[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Velocity],
        other: Uncertain[Acceleration] | Acceleration,
    ) -> Uncertain[Time]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Velocity],
        other: Uncertain[AngularVelocity] | AngularVelocity,
    ) -> Uncertain[Length]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Velocity],
        other: Uncertain[FirstMomentOfMass] | FirstMomentOfMass,
    ) -> Uncertain[SpecificActivity]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Velocity], other: Uncertain[Frequency] | Frequency
    ) -> Uncertain[Length]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Velocity], other: Uncertain[Jerk] | Jerk
    ) -> Uncertain[TimeSquared]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Velocity], other: Uncertain[Length] | Length
    ) -> Uncertain[Frequency]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Velocity], other: Uncertain[Proportion] | Proportion
    ) -> Uncertain[Velocity]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Velocity],
        other: Uncertain[ReciprocalArea] | ReciprocalArea,
    ) -> Uncertain[VolumetricFlowRate]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Velocity], other: Uncertain[Snap] | Snap
    ) -> Uncertain[TimeCubed]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Velocity],
        other: Uncertain[SpecificActivity] | SpecificActivity,
    ) -> Uncertain[FirstMomentOfMass]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Velocity],
        other: Uncertain[SurfaceActivity] | SurfaceActivity,
    ) -> Uncertain[Volume]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Velocity], other: Uncertain[Time] | Time
    ) -> Uncertain[Acceleration]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Velocity], other: Uncertain[TimeCubed] | TimeCubed
    ) -> Uncertain[Snap]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Velocity], other: Uncertain[TimeSquared] | TimeSquared
    ) -> Uncertain[Jerk]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Velocity], other: Uncertain[Velocity] | Velocity
    ) -> Uncertain[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Velocity], other: Uncertain[Volume] | Volume
    ) -> Uncertain[SurfaceActivity]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Velocity],
        other: Uncertain[VolumetricFlowRate] | VolumetricFlowRate,
    ) -> Uncertain[ReciprocalArea]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[VelocitySquared],
        other: Uncertain[Acceleration] | Acceleration,
    ) -> Uncertain[Length]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[VelocitySquared], other: Uncertain[Area] | Area
    ) -> Uncertain[FrequencySquared]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[VelocitySquared],
        other: Uncertain[Frequency] | Frequency,
    ) -> Uncertain[KinematicViscosity]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[VelocitySquared],
        other: Uncertain[FrequencySquared] | FrequencySquared,
    ) -> Uncertain[Area]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[VelocitySquared],
        other: Uncertain[KinematicViscosity] | KinematicViscosity,
    ) -> Uncertain[Frequency]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[VelocitySquared], other: Uncertain[Length] | Length
    ) -> Uncertain[Acceleration]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[VelocitySquared],
        other: Uncertain[MagneticFlux] | MagneticFlux,
    ) -> Uncertain[SpecificCurrent]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[VelocitySquared],
        other: Uncertain[Molality] | Molality,
    ) -> Uncertain[MolarEnergy]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[VelocitySquared],
        other: Uncertain[MolarEnergy] | MolarEnergy,
    ) -> Uncertain[Molality]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[VelocitySquared],
        other: Uncertain[Proportion] | Proportion,
    ) -> Uncertain[VelocitySquared]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[VelocitySquared],
        other: Uncertain[SpecificCharge] | SpecificCharge,
    ) -> Uncertain[Voltage]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[VelocitySquared],
        other: Uncertain[SpecificCurrent] | SpecificCurrent,
    ) -> Uncertain[MagneticFlux]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[VelocitySquared],
        other: Uncertain[SpecificEnergy] | SpecificEnergy,
    ) -> Uncertain[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[VelocitySquared],
        other: Uncertain[SpecificHeatCapacity] | SpecificHeatCapacity,
    ) -> Uncertain[TemperatureDelta]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[VelocitySquared],
        other: Uncertain[SpecificPower] | SpecificPower,
    ) -> Uncertain[Time]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[VelocitySquared],
        other: Uncertain[TemperatureDelta] | TemperatureDelta,
    ) -> Uncertain[SpecificHeatCapacity]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[VelocitySquared], other: Uncertain[Time] | Time
    ) -> Uncertain[SpecificPower]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[VelocitySquared],
        other: Uncertain[Velocity] | Velocity,
    ) -> Uncertain[Velocity]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[VelocitySquared],
        other: Uncertain[VelocitySquared] | VelocitySquared,
    ) -> Uncertain[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[VelocitySquared], other: Uncertain[Voltage] | Voltage
    ) -> Uncertain[SpecificCharge]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Voltage], other: Uncertain[Current] | Current
    ) -> Uncertain[Resistance]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Voltage],
        other: Uncertain[ElectricFieldStrength] | ElectricFieldStrength,
    ) -> Uncertain[Length]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Voltage],
        other: Uncertain[ElectricalResistivity] | ElectricalResistivity,
    ) -> Uncertain[MagneticFieldStrength]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Voltage], other: Uncertain[Frequency] | Frequency
    ) -> Uncertain[MagneticFlux]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Voltage],
        other: Uncertain[KinematicViscosity] | KinematicViscosity,
    ) -> Uncertain[MagneticFluxDensity]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Voltage], other: Uncertain[Length] | Length
    ) -> Uncertain[ElectricFieldStrength]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Voltage],
        other: Uncertain[MagneticFieldStrength] | MagneticFieldStrength,
    ) -> Uncertain[ElectricalResistivity]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Voltage],
        other: Uncertain[MagneticFlux] | MagneticFlux,
    ) -> Uncertain[Frequency]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Voltage],
        other: Uncertain[MagneticFluxDensity] | MagneticFluxDensity,
    ) -> Uncertain[KinematicViscosity]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Voltage], other: Uncertain[Proportion] | Proportion
    ) -> Uncertain[Voltage]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Voltage], other: Uncertain[Resistance] | Resistance
    ) -> Uncertain[Current]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Voltage], other: Uncertain[Voltage] | Voltage
    ) -> Uncertain[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[VoltageSquared], other: Uncertain[Area] | Area
    ) -> Uncertain[ElectricFieldStrengthSquared]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[VoltageSquared],
        other: Uncertain[ElectricFieldStrengthSquared] | ElectricFieldStrengthSquared,
    ) -> Uncertain[Area]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[VoltageSquared], other: Uncertain[Power] | Power
    ) -> Uncertain[Resistance]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[VoltageSquared],
        other: Uncertain[Proportion] | Proportion,
    ) -> Uncertain[VoltageSquared]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[VoltageSquared],
        other: Uncertain[Resistance] | Resistance,
    ) -> Uncertain[Power]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[VoltageSquared], other: Uncertain[Voltage] | Voltage
    ) -> Uncertain[Voltage]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[VoltageSquared],
        other: Uncertain[VoltageSquared] | VoltageSquared,
    ) -> Uncertain[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Volume],
        other: Uncertain[AmountOfSubstance] | AmountOfSubstance,
    ) -> Uncertain[MolarVolume]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Volume], other: Uncertain[Area] | Area
    ) -> Uncertain[Length]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Volume],
        other: Uncertain[FuelConsumption] | FuelConsumption,
    ) -> Uncertain[Length]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Volume], other: Uncertain[Length] | Length
    ) -> Uncertain[Area]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Volume], other: Uncertain[MolarVolume] | MolarVolume
    ) -> Uncertain[AmountOfSubstance]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Volume], other: Uncertain[Proportion] | Proportion
    ) -> Uncertain[Volume]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Volume], other: Uncertain[Time] | Time
    ) -> Uncertain[VolumetricFlowRate]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Volume], other: Uncertain[Volume] | Volume
    ) -> Uncertain[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Volume],
        other: Uncertain[VolumetricFlowRate] | VolumetricFlowRate,
    ) -> Uncertain[Time]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[VolumeChargeDensity],
        other: Uncertain[Density] | Density,
    ) -> Uncertain[SpecificCharge]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[VolumeChargeDensity],
        other: Uncertain[ElectricalConductivity] | ElectricalConductivity,
    ) -> Uncertain[MagneticFluxDensity]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[VolumeChargeDensity],
        other: Uncertain[LinearChargeDensity] | LinearChargeDensity,
    ) -> Uncertain[ReciprocalArea]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[VolumeChargeDensity],
        other: Uncertain[MagneticFluxDensity] | MagneticFluxDensity,
    ) -> Uncertain[ElectricalConductivity]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[VolumeChargeDensity],
        other: Uncertain[MolarCharge] | MolarCharge,
    ) -> Uncertain[MolarConcentration]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[VolumeChargeDensity],
        other: Uncertain[MolarConcentration] | MolarConcentration,
    ) -> Uncertain[MolarCharge]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[VolumeChargeDensity],
        other: Uncertain[Proportion] | Proportion,
    ) -> Uncertain[VolumeChargeDensity]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[VolumeChargeDensity],
        other: Uncertain[ReciprocalArea] | ReciprocalArea,
    ) -> Uncertain[LinearChargeDensity]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[VolumeChargeDensity],
        other: Uncertain[SpecificCharge] | SpecificCharge,
    ) -> Uncertain[Density]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[VolumeChargeDensity],
        other: Uncertain[VolumeChargeDensity] | VolumeChargeDensity,
    ) -> Uncertain[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[VolumetricFlowRate], other: Uncertain[Area] | Area
    ) -> Uncertain[Velocity]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[VolumetricFlowRate],
        other: Uncertain[Frequency] | Frequency,
    ) -> Uncertain[Volume]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[VolumetricFlowRate],
        other: Uncertain[KinematicViscosity] | KinematicViscosity,
    ) -> Uncertain[Length]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[VolumetricFlowRate], other: Uncertain[Length] | Length
    ) -> Uncertain[KinematicViscosity]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[VolumetricFlowRate],
        other: Uncertain[MolarFlowRate] | MolarFlowRate,
    ) -> Uncertain[MolarVolume]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[VolumetricFlowRate],
        other: Uncertain[MolarVolume] | MolarVolume,
    ) -> Uncertain[MolarFlowRate]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[VolumetricFlowRate],
        other: Uncertain[Proportion] | Proportion,
    ) -> Uncertain[VolumetricFlowRate]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[VolumetricFlowRate],
        other: Uncertain[Velocity] | Velocity,
    ) -> Uncertain[Area]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[VolumetricFlowRate], other: Uncertain[Volume] | Volume
    ) -> Uncertain[Frequency]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[VolumetricFlowRate],
        other: Uncertain[VolumetricFlowRate] | VolumetricFlowRate,
    ) -> Uncertain[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[AbsorbedDose], other: Numeric
    ) -> Uncertain[AbsorbedDose]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[AbsorbedDoseRate], other: Numeric
    ) -> Uncertain[AbsorbedDoseRate]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Acceleration], other: Numeric
    ) -> Uncertain[Acceleration]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Activity], other: Numeric
    ) -> Uncertain[Activity]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[ActivityConcentration], other: Numeric
    ) -> Uncertain[ActivityConcentration]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[AmountOfSubstance], other: Numeric
    ) -> Uncertain[AmountOfSubstance]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Angle], other: Numeric
    ) -> Uncertain[Angle]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[AngularAcceleration], other: Numeric
    ) -> Uncertain[AngularAcceleration]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[AngularDisplacement], other: Numeric
    ) -> Uncertain[AngularDisplacement]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[AngularJerk], other: Numeric
    ) -> Uncertain[AngularJerk]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[AngularMomentum], other: Numeric
    ) -> Uncertain[AngularMomentum]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[AngularVelocity], other: Numeric
    ) -> Uncertain[AngularVelocity]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[AngularVelocitySquared], other: Numeric
    ) -> Uncertain[AngularVelocitySquared]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[ApparentPower], other: Numeric
    ) -> Uncertain[ApparentPower]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Area], other: Numeric
    ) -> Uncertain[Area]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[BaudRate], other: Numeric
    ) -> Uncertain[BaudRate]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Capacitance], other: Numeric
    ) -> Uncertain[Capacitance]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[CatalyticActivity], other: Numeric
    ) -> Uncertain[CatalyticActivity]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Charge], other: Numeric
    ) -> Uncertain[Charge]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Conductance], other: Numeric
    ) -> Uncertain[Conductance]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Current], other: Numeric
    ) -> Uncertain[Current]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[CurrentDensity], other: Numeric
    ) -> Uncertain[CurrentDensity]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[CurrentSquared], other: Numeric
    ) -> Uncertain[CurrentSquared]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Data], other: Numeric
    ) -> Uncertain[Data]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[DataRate], other: Numeric
    ) -> Uncertain[DataRate]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Density], other: Numeric
    ) -> Uncertain[Density]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[DynamicViscosity], other: Numeric
    ) -> Uncertain[DynamicViscosity]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[ElectricFieldStrength], other: Numeric
    ) -> Uncertain[ElectricFieldStrength]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[ElectricFieldStrengthSquared], other: Numeric
    ) -> Uncertain[ElectricFieldStrengthSquared]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[ElectricFluxDensity], other: Numeric
    ) -> Uncertain[ElectricFluxDensity]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[ElectricalConductivity], other: Numeric
    ) -> Uncertain[ElectricalConductivity]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[ElectricalResistivity], other: Numeric
    ) -> Uncertain[ElectricalResistivity]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Energy], other: Numeric
    ) -> Uncertain[Energy]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[EnergyDensity], other: Numeric
    ) -> Uncertain[EnergyDensity]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[EntitiesPerAmount], other: Numeric
    ) -> Uncertain[EntitiesPerAmount]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Entropy], other: Numeric
    ) -> Uncertain[Entropy]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[EquivalentDose], other: Numeric
    ) -> Uncertain[EquivalentDose]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[EquivalentDoseRate], other: Numeric
    ) -> Uncertain[EquivalentDoseRate]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Exposure], other: Numeric
    ) -> Uncertain[Exposure]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[ExposureRate], other: Numeric
    ) -> Uncertain[ExposureRate]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[FirstMomentOfMass], other: Numeric
    ) -> Uncertain[FirstMomentOfMass]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Fluence], other: Numeric
    ) -> Uncertain[Fluence]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Force], other: Numeric
    ) -> Uncertain[Force]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Frequency], other: Numeric
    ) -> Uncertain[Frequency]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[FrequencyDrift], other: Numeric
    ) -> Uncertain[FrequencyDrift]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[FrequencySquared], other: Numeric
    ) -> Uncertain[FrequencySquared]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[FuelConsumption], other: Numeric
    ) -> Uncertain[FuelConsumption]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[FuelEconomy], other: Numeric
    ) -> Uncertain[FuelEconomy]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[HeatCapacity], other: Numeric
    ) -> Uncertain[HeatCapacity]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[HeatFlux], other: Numeric
    ) -> Uncertain[HeatFlux]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[HeatingRate], other: Numeric
    ) -> Uncertain[HeatingRate]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Illuminance], other: Numeric
    ) -> Uncertain[Illuminance]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Impedance], other: Numeric
    ) -> Uncertain[Impedance]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Impulse], other: Numeric
    ) -> Uncertain[Impulse]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Inductance], other: Numeric
    ) -> Uncertain[Inductance]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Jerk], other: Numeric
    ) -> Uncertain[Jerk]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[KinematicViscosity], other: Numeric
    ) -> Uncertain[KinematicViscosity]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Length], other: Numeric
    ) -> Uncertain[Length]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[LengthTemperature], other: Numeric
    ) -> Uncertain[LengthTemperature]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[LinearChargeDensity], other: Numeric
    ) -> Uncertain[LinearChargeDensity]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[LogarithmicRatio], other: Numeric
    ) -> Uncertain[LogarithmicRatio]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Luminance], other: Numeric
    ) -> Uncertain[Luminance]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[LuminousEfficacy], other: Numeric
    ) -> Uncertain[LuminousEfficacy]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[LuminousEnergy], other: Numeric
    ) -> Uncertain[LuminousEnergy]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[LuminousExposure], other: Numeric
    ) -> Uncertain[LuminousExposure]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[LuminousFlux], other: Numeric
    ) -> Uncertain[LuminousFlux]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[LuminousIntensity], other: Numeric
    ) -> Uncertain[LuminousIntensity]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[MagneticFieldStrength], other: Numeric
    ) -> Uncertain[MagneticFieldStrength]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[MagneticFlux], other: Numeric
    ) -> Uncertain[MagneticFlux]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[MagneticFluxDensity], other: Numeric
    ) -> Uncertain[MagneticFluxDensity]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Magnetization], other: Numeric
    ) -> Uncertain[Magnetization]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Mass], other: Numeric
    ) -> Uncertain[Mass]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[MassFlowRate], other: Numeric
    ) -> Uncertain[MassFlowRate]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Molality], other: Numeric
    ) -> Uncertain[Molality]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[MolarCharge], other: Numeric
    ) -> Uncertain[MolarCharge]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[MolarConcentration], other: Numeric
    ) -> Uncertain[MolarConcentration]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[MolarEnergy], other: Numeric
    ) -> Uncertain[MolarEnergy]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[MolarEntropy], other: Numeric
    ) -> Uncertain[MolarEntropy]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[MolarFlowRate], other: Numeric
    ) -> Uncertain[MolarFlowRate]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[MolarHeatCapacity], other: Numeric
    ) -> Uncertain[MolarHeatCapacity]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[MolarMass], other: Numeric
    ) -> Uncertain[MolarMass]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[MolarVolume], other: Numeric
    ) -> Uncertain[MolarVolume]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[MomentOfInertia], other: Numeric
    ) -> Uncertain[MomentOfInertia]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Momentum], other: Numeric
    ) -> Uncertain[Momentum]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Permeability], other: Numeric
    ) -> Uncertain[Permeability]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Permittivity], other: Numeric
    ) -> Uncertain[Permittivity]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Power], other: Numeric
    ) -> Uncertain[Power]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Pressure], other: Numeric
    ) -> Uncertain[Pressure]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Proportion], other: Numeric
    ) -> Uncertain[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Reactance], other: Numeric
    ) -> Uncertain[Reactance]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[ReactivePower], other: Numeric
    ) -> Uncertain[ReactivePower]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[ReciprocalArea], other: Numeric
    ) -> Uncertain[ReciprocalArea]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[ReciprocalTemperature], other: Numeric
    ) -> Uncertain[ReciprocalTemperature]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Resistance], other: Numeric
    ) -> Uncertain[Resistance]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[ResistancePerLength], other: Numeric
    ) -> Uncertain[ResistancePerLength]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[SampleRate], other: Numeric
    ) -> Uncertain[SampleRate]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[SamplingPeriod], other: Numeric
    ) -> Uncertain[SamplingPeriod]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Snap], other: Numeric
    ) -> Uncertain[Snap]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[SolidAngle], other: Numeric
    ) -> Uncertain[SolidAngle]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[SpecificActivity], other: Numeric
    ) -> Uncertain[SpecificActivity]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[SpecificCharge], other: Numeric
    ) -> Uncertain[SpecificCharge]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[SpecificCurrent], other: Numeric
    ) -> Uncertain[SpecificCurrent]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[SpecificEnergy], other: Numeric
    ) -> Uncertain[SpecificEnergy]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[SpecificEntropy], other: Numeric
    ) -> Uncertain[SpecificEntropy]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[SpecificHeatCapacity], other: Numeric
    ) -> Uncertain[SpecificHeatCapacity]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[SpecificPower], other: Numeric
    ) -> Uncertain[SpecificPower]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Stress], other: Numeric
    ) -> Uncertain[Stress]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[SurfaceActivity], other: Numeric
    ) -> Uncertain[SurfaceActivity]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[SurfaceChargeDensity], other: Numeric
    ) -> Uncertain[SurfaceChargeDensity]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[SurfaceTension], other: Numeric
    ) -> Uncertain[SurfaceTension]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[TemperatureDelta], other: Numeric
    ) -> Uncertain[TemperatureDelta]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[TemperatureGradient], other: Numeric
    ) -> Uncertain[TemperatureGradient]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[ThermalConductance], other: Numeric
    ) -> Uncertain[ThermalConductance]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[ThermalConductivity], other: Numeric
    ) -> Uncertain[ThermalConductivity]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[ThermalResistance], other: Numeric
    ) -> Uncertain[ThermalResistance]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Time], other: Numeric
    ) -> Uncertain[Time]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[TimeCubed], other: Numeric
    ) -> Uncertain[TimeCubed]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[TimeFourthPower], other: Numeric
    ) -> Uncertain[TimeFourthPower]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[TimeSquared], other: Numeric
    ) -> Uncertain[TimeSquared]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Torque], other: Numeric
    ) -> Uncertain[Torque]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Velocity], other: Numeric
    ) -> Uncertain[Velocity]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[VelocitySquared], other: Numeric
    ) -> Uncertain[VelocitySquared]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Voltage], other: Numeric
    ) -> Uncertain[Voltage]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[VoltageSquared], other: Numeric
    ) -> Uncertain[VoltageSquared]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[Volume], other: Numeric
    ) -> Uncertain[Volume]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[VolumeChargeDensity], other: Numeric
    ) -> Uncertain[VolumeChargeDensity]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[VolumetricFlowRate], other: Numeric
    ) -> Uncertain[VolumetricFlowRate]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[LinearQuantity],
        other: Uncertain[Any] | LinearQuantity | Numeric,
    ) -> Uncertain[LinearQuantity]: ...
    def __truediv__(self, other: Any) -> Any:
        return self._operate("__truediv__", other)

    @overload
    def __rtruediv__(
        self: _UncertainOperators[AbsorbedDose], other: AbsorbedDose
    ) -> Uncertain[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[AbsorbedDoseRate], other: AbsorbedDose
    ) -> Uncertain[Time]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Proportion], other: AbsorbedDose
    ) -> Uncertain[AbsorbedDose]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Time], other: AbsorbedDose
    ) -> Uncertain[AbsorbedDoseRate]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[AbsorbedDoseRate], other: AbsorbedDoseRate
    ) -> Uncertain[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Proportion], other: AbsorbedDoseRate
    ) -> Uncertain[AbsorbedDoseRate]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Acceleration], other: Acceleration
    ) -> Uncertain[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[AngularAcceleration], other: Acceleration
    ) -> Uncertain[Length]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[AngularVelocity], other: Acceleration
    ) -> Uncertain[Velocity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[AngularVelocitySquared], other: Acceleration
    ) -> Uncertain[Length]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[ElectricFieldStrength], other: Acceleration
    ) -> Uncertain[SpecificCharge]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Frequency], other: Acceleration
    ) -> Uncertain[Velocity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[FrequencyDrift], other: Acceleration
    ) -> Uncertain[Length]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[FrequencySquared], other: Acceleration
    ) -> Uncertain[Length]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Impulse], other: Acceleration
    ) -> Uncertain[SpecificActivity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Jerk], other: Acceleration
    ) -> Uncertain[Time]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Length], other: Acceleration
    ) -> Uncertain[FrequencySquared]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Momentum], other: Acceleration
    ) -> Uncertain[SpecificActivity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Proportion], other: Acceleration
    ) -> Uncertain[Acceleration]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Snap], other: Acceleration
    ) -> Uncertain[TimeSquared]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[SpecificCharge], other: Acceleration
    ) -> Uncertain[ElectricFieldStrength]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[SpecificHeatCapacity], other: Acceleration
    ) -> Uncertain[TemperatureGradient]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[SurfaceActivity], other: Acceleration
    ) -> Uncertain[VolumetricFlowRate]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[TemperatureGradient], other: Acceleration
    ) -> Uncertain[SpecificHeatCapacity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Time], other: Acceleration
    ) -> Uncertain[Jerk]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[TimeSquared], other: Acceleration
    ) -> Uncertain[Snap]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Velocity], other: Acceleration
    ) -> Uncertain[Frequency]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[VolumetricFlowRate], other: Acceleration
    ) -> Uncertain[SurfaceActivity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Activity], other: Activity
    ) -> Uncertain[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[ActivityConcentration], other: Activity
    ) -> Uncertain[Volume]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Area], other: Activity
    ) -> Uncertain[SurfaceActivity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Mass], other: Activity
    ) -> Uncertain[SpecificActivity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Proportion], other: Activity
    ) -> Uncertain[Activity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[SpecificActivity], other: Activity
    ) -> Uncertain[Mass]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[SurfaceActivity], other: Activity
    ) -> Uncertain[Area]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Volume], other: Activity
    ) -> Uncertain[ActivityConcentration]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[ActivityConcentration], other: ActivityConcentration
    ) -> Uncertain[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Density], other: ActivityConcentration
    ) -> Uncertain[SpecificActivity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Proportion], other: ActivityConcentration
    ) -> Uncertain[ActivityConcentration]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[SpecificActivity], other: ActivityConcentration
    ) -> Uncertain[Density]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[AmountOfSubstance], other: AmountOfSubstance
    ) -> Uncertain[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Mass], other: AmountOfSubstance
    ) -> Uncertain[Molality]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Molality], other: AmountOfSubstance
    ) -> Uncertain[Mass]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[MolarConcentration], other: AmountOfSubstance
    ) -> Uncertain[Volume]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[MolarFlowRate], other: AmountOfSubstance
    ) -> Uncertain[Time]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Proportion], other: AmountOfSubstance
    ) -> Uncertain[AmountOfSubstance]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Time], other: AmountOfSubstance
    ) -> Uncertain[MolarFlowRate]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Volume], other: AmountOfSubstance
    ) -> Uncertain[MolarConcentration]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[AngularAcceleration], other: AngularAcceleration
    ) -> Uncertain[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[AngularDisplacement], other: AngularAcceleration
    ) -> Uncertain[FrequencySquared]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[AngularJerk], other: AngularAcceleration
    ) -> Uncertain[Time]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[AngularVelocity], other: AngularAcceleration
    ) -> Uncertain[Frequency]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Frequency], other: AngularAcceleration
    ) -> Uncertain[AngularVelocity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[FrequencySquared], other: AngularAcceleration
    ) -> Uncertain[AngularDisplacement]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Proportion], other: AngularAcceleration
    ) -> Uncertain[AngularAcceleration]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Time], other: AngularAcceleration
    ) -> Uncertain[AngularJerk]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[AngularAcceleration], other: AngularDisplacement
    ) -> Uncertain[TimeSquared]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[AngularDisplacement], other: AngularDisplacement
    ) -> Uncertain[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[AngularJerk], other: AngularDisplacement
    ) -> Uncertain[TimeCubed]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[AngularVelocity], other: AngularDisplacement
    ) -> Uncertain[Time]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Proportion], other: AngularDisplacement
    ) -> Uncertain[AngularDisplacement]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Time], other: AngularDisplacement
    ) -> Uncertain[AngularVelocity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[TimeCubed], other: AngularDisplacement
    ) -> Uncertain[AngularJerk]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[TimeSquared], other: AngularDisplacement
    ) -> Uncertain[AngularAcceleration]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[AngularAcceleration], other: AngularJerk
    ) -> Uncertain[Frequency]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[AngularJerk], other: AngularJerk
    ) -> Uncertain[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[AngularVelocity], other: AngularJerk
    ) -> Uncertain[FrequencySquared]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Frequency], other: AngularJerk
    ) -> Uncertain[AngularAcceleration]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[FrequencySquared], other: AngularJerk
    ) -> Uncertain[AngularVelocity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Proportion], other: AngularJerk
    ) -> Uncertain[AngularJerk]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[AngularMomentum], other: AngularMomentum
    ) -> Uncertain[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[AngularVelocity], other: AngularMomentum
    ) -> Uncertain[MomentOfInertia]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[MomentOfInertia], other: AngularMomentum
    ) -> Uncertain[AngularVelocity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Proportion], other: AngularMomentum
    ) -> Uncertain[AngularMomentum]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Time], other: AngularMomentum
    ) -> Uncertain[Torque]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Torque], other: AngularMomentum
    ) -> Uncertain[Time]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[AngularAcceleration], other: AngularVelocity
    ) -> Uncertain[Time]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[AngularDisplacement], other: AngularVelocity
    ) -> Uncertain[Frequency]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[AngularJerk], other: AngularVelocity
    ) -> Uncertain[TimeSquared]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[AngularVelocity], other: AngularVelocity
    ) -> Uncertain[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Frequency], other: AngularVelocity
    ) -> Uncertain[AngularDisplacement]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Proportion], other: AngularVelocity
    ) -> Uncertain[AngularVelocity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Time], other: AngularVelocity
    ) -> Uncertain[AngularAcceleration]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[TimeSquared], other: AngularVelocity
    ) -> Uncertain[AngularJerk]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[AngularAcceleration], other: AngularVelocitySquared
    ) -> Uncertain[AngularDisplacement]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[AngularDisplacement], other: AngularVelocitySquared
    ) -> Uncertain[AngularAcceleration]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[AngularVelocity], other: AngularVelocitySquared
    ) -> Uncertain[AngularVelocity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[AngularVelocitySquared], other: AngularVelocitySquared
    ) -> Uncertain[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Proportion], other: AngularVelocitySquared
    ) -> Uncertain[AngularVelocitySquared]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[ApparentPower], other: ApparentPower
    ) -> Uncertain[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Proportion], other: ApparentPower
    ) -> Uncertain[ApparentPower]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Area], other: Area
    ) -> Uncertain[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[KinematicViscosity], other: Area
    ) -> Uncertain[Time]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Length], other: Area
    ) -> Uncertain[Length]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Proportion], other: Area
    ) -> Uncertain[Area]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[SpecificEnergy], other: Area
    ) -> Uncertain[TimeSquared]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[SpecificPower], other: Area
    ) -> Uncertain[TimeCubed]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Time], other: Area
    ) -> Uncertain[KinematicViscosity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[TimeCubed], other: Area
    ) -> Uncertain[SpecificPower]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[VelocitySquared], other: Area
    ) -> Uncertain[TimeSquared]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[BaudRate], other: BaudRate
    ) -> Uncertain[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Proportion], other: BaudRate
    ) -> Uncertain[BaudRate]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Capacitance], other: Capacitance
    ) -> Uncertain[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Conductance], other: Capacitance
    ) -> Uncertain[Time]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Length], other: Capacitance
    ) -> Uncertain[Permittivity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Permittivity], other: Capacitance
    ) -> Uncertain[Length]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Proportion], other: Capacitance
    ) -> Uncertain[Capacitance]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Time], other: Capacitance
    ) -> Uncertain[Conductance]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[CatalyticActivity], other: CatalyticActivity
    ) -> Uncertain[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Proportion], other: CatalyticActivity
    ) -> Uncertain[CatalyticActivity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[AmountOfSubstance], other: Charge
    ) -> Uncertain[MolarCharge]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Area], other: Charge
    ) -> Uncertain[SurfaceChargeDensity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Capacitance], other: Charge
    ) -> Uncertain[Voltage]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Charge], other: Charge
    ) -> Uncertain[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Conductance], other: Charge
    ) -> Uncertain[MagneticFlux]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Current], other: Charge
    ) -> Uncertain[Time]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Length], other: Charge
    ) -> Uncertain[LinearChargeDensity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[LinearChargeDensity], other: Charge
    ) -> Uncertain[Length]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[MagneticFlux], other: Charge
    ) -> Uncertain[Conductance]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Mass], other: Charge
    ) -> Uncertain[SpecificCharge]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[MolarCharge], other: Charge
    ) -> Uncertain[AmountOfSubstance]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Proportion], other: Charge
    ) -> Uncertain[Charge]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[SpecificCharge], other: Charge
    ) -> Uncertain[Mass]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[SurfaceChargeDensity], other: Charge
    ) -> Uncertain[Area]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Time], other: Charge
    ) -> Uncertain[Current]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Voltage], other: Charge
    ) -> Uncertain[Capacitance]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Volume], other: Charge
    ) -> Uncertain[VolumeChargeDensity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[VolumeChargeDensity], other: Charge
    ) -> Uncertain[Volume]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Capacitance], other: Conductance
    ) -> Uncertain[Frequency]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Conductance], other: Conductance
    ) -> Uncertain[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[ElectricalConductivity], other: Conductance
    ) -> Uncertain[Length]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Frequency], other: Conductance
    ) -> Uncertain[Capacitance]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Length], other: Conductance
    ) -> Uncertain[ElectricalConductivity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Permittivity], other: Conductance
    ) -> Uncertain[Velocity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Proportion], other: Conductance
    ) -> Uncertain[Conductance]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Velocity], other: Conductance
    ) -> Uncertain[Permittivity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Area], other: Current
    ) -> Uncertain[CurrentDensity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Charge], other: Current
    ) -> Uncertain[Frequency]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Conductance], other: Current
    ) -> Uncertain[Voltage]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Current], other: Current
    ) -> Uncertain[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[CurrentDensity], other: Current
    ) -> Uncertain[Area]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Frequency], other: Current
    ) -> Uncertain[Charge]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[KinematicViscosity], other: Current
    ) -> Uncertain[SurfaceChargeDensity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Length], other: Current
    ) -> Uncertain[MagneticFieldStrength]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[LinearChargeDensity], other: Current
    ) -> Uncertain[Velocity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[MagneticFieldStrength], other: Current
    ) -> Uncertain[Length]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Mass], other: Current
    ) -> Uncertain[SpecificCurrent]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[MassFlowRate], other: Current
    ) -> Uncertain[SpecificCharge]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[MolarCharge], other: Current
    ) -> Uncertain[MolarFlowRate]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[MolarFlowRate], other: Current
    ) -> Uncertain[MolarCharge]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Proportion], other: Current
    ) -> Uncertain[Current]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[SpecificCharge], other: Current
    ) -> Uncertain[MassFlowRate]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[SpecificCurrent], other: Current
    ) -> Uncertain[Mass]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[SurfaceChargeDensity], other: Current
    ) -> Uncertain[KinematicViscosity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Velocity], other: Current
    ) -> Uncertain[LinearChargeDensity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Voltage], other: Current
    ) -> Uncertain[Conductance]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[VolumeChargeDensity], other: Current
    ) -> Uncertain[VolumetricFlowRate]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[VolumetricFlowRate], other: Current
    ) -> Uncertain[VolumeChargeDensity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Charge], other: CurrentDensity
    ) -> Uncertain[SurfaceActivity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Current], other: CurrentDensity
    ) -> Uncertain[ReciprocalArea]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[CurrentDensity], other: CurrentDensity
    ) -> Uncertain[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[ElectricFieldStrength], other: CurrentDensity
    ) -> Uncertain[ElectricalConductivity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[ElectricalConductivity], other: CurrentDensity
    ) -> Uncertain[ElectricFieldStrength]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Frequency], other: CurrentDensity
    ) -> Uncertain[SurfaceChargeDensity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Proportion], other: CurrentDensity
    ) -> Uncertain[CurrentDensity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[ReciprocalArea], other: CurrentDensity
    ) -> Uncertain[Current]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[SurfaceActivity], other: CurrentDensity
    ) -> Uncertain[Charge]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[SurfaceChargeDensity], other: CurrentDensity
    ) -> Uncertain[Frequency]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Velocity], other: CurrentDensity
    ) -> Uncertain[VolumeChargeDensity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[VolumeChargeDensity], other: CurrentDensity
    ) -> Uncertain[Velocity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Conductance], other: CurrentSquared
    ) -> Uncertain[Power]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Current], other: CurrentSquared
    ) -> Uncertain[Current]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[CurrentSquared], other: CurrentSquared
    ) -> Uncertain[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Power], other: CurrentSquared
    ) -> Uncertain[Conductance]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Proportion], other: CurrentSquared
    ) -> Uncertain[CurrentSquared]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Data], other: Data
    ) -> Uncertain[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[DataRate], other: Data
    ) -> Uncertain[Time]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Proportion], other: Data
    ) -> Uncertain[Data]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Time], other: Data
    ) -> Uncertain[DataRate]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Data], other: DataRate
    ) -> Uncertain[Frequency]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[DataRate], other: DataRate
    ) -> Uncertain[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Frequency], other: DataRate
    ) -> Uncertain[Data]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Proportion], other: DataRate
    ) -> Uncertain[DataRate]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Density], other: Density
    ) -> Uncertain[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[MolarConcentration], other: Density
    ) -> Uncertain[MolarMass]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[MolarMass], other: Density
    ) -> Uncertain[MolarConcentration]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Proportion], other: Density
    ) -> Uncertain[Density]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Density], other: DynamicViscosity
    ) -> Uncertain[KinematicViscosity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[DynamicViscosity], other: DynamicViscosity
    ) -> Uncertain[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[EnergyDensity], other: DynamicViscosity
    ) -> Uncertain[Time]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[FirstMomentOfMass], other: DynamicViscosity
    ) -> Uncertain[SurfaceActivity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Impulse], other: DynamicViscosity
    ) -> Uncertain[ReciprocalArea]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[KinematicViscosity], other: DynamicViscosity
    ) -> Uncertain[Density]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[LinearChargeDensity], other: DynamicViscosity
    ) -> Uncertain[MagneticFluxDensity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[MagneticFlux], other: DynamicViscosity
    ) -> Uncertain[VolumeChargeDensity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[MagneticFluxDensity], other: DynamicViscosity
    ) -> Uncertain[LinearChargeDensity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Momentum], other: DynamicViscosity
    ) -> Uncertain[ReciprocalArea]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Pressure], other: DynamicViscosity
    ) -> Uncertain[Time]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Proportion], other: DynamicViscosity
    ) -> Uncertain[DynamicViscosity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[SurfaceActivity], other: DynamicViscosity
    ) -> Uncertain[FirstMomentOfMass]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[VolumeChargeDensity], other: DynamicViscosity
    ) -> Uncertain[MagneticFlux]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Current], other: ElectricFieldStrength
    ) -> Uncertain[ResistancePerLength]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[CurrentDensity], other: ElectricFieldStrength
    ) -> Uncertain[ElectricalResistivity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[ElectricFieldStrength], other: ElectricFieldStrength
    ) -> Uncertain[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[ElectricalResistivity], other: ElectricFieldStrength
    ) -> Uncertain[CurrentDensity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[MagneticFieldStrength], other: ElectricFieldStrength
    ) -> Uncertain[Resistance]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[MagneticFluxDensity], other: ElectricFieldStrength
    ) -> Uncertain[Velocity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Proportion], other: ElectricFieldStrength
    ) -> Uncertain[ElectricFieldStrength]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Resistance], other: ElectricFieldStrength
    ) -> Uncertain[MagneticFieldStrength]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[ResistancePerLength], other: ElectricFieldStrength
    ) -> Uncertain[Current]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Velocity], other: ElectricFieldStrength
    ) -> Uncertain[MagneticFluxDensity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[ElectricFieldStrength],
        other: ElectricFieldStrengthSquared,
    ) -> Uncertain[ElectricFieldStrength]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[ElectricFieldStrengthSquared],
        other: ElectricFieldStrengthSquared,
    ) -> Uncertain[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[HeatFlux], other: ElectricFieldStrengthSquared
    ) -> Uncertain[Resistance]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Proportion], other: ElectricFieldStrengthSquared
    ) -> Uncertain[ElectricFieldStrengthSquared]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[ReciprocalArea], other: ElectricFieldStrengthSquared
    ) -> Uncertain[VoltageSquared]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Resistance], other: ElectricFieldStrengthSquared
    ) -> Uncertain[HeatFlux]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[VoltageSquared], other: ElectricFieldStrengthSquared
    ) -> Uncertain[ReciprocalArea]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[ElectricFieldStrength], other: ElectricFluxDensity
    ) -> Uncertain[Permittivity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[ElectricFluxDensity], other: ElectricFluxDensity
    ) -> Uncertain[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Permittivity], other: ElectricFluxDensity
    ) -> Uncertain[ElectricFieldStrength]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Proportion], other: ElectricFluxDensity
    ) -> Uncertain[ElectricFluxDensity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[ElectricalConductivity], other: ElectricalConductivity
    ) -> Uncertain[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Frequency], other: ElectricalConductivity
    ) -> Uncertain[Permittivity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Permittivity], other: ElectricalConductivity
    ) -> Uncertain[Frequency]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Proportion], other: ElectricalConductivity
    ) -> Uncertain[ElectricalConductivity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Area], other: ElectricalResistivity
    ) -> Uncertain[ResistancePerLength]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[ElectricalResistivity], other: ElectricalResistivity
    ) -> Uncertain[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Inductance], other: ElectricalResistivity
    ) -> Uncertain[Velocity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[KinematicViscosity], other: ElectricalResistivity
    ) -> Uncertain[Permeability]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Length], other: ElectricalResistivity
    ) -> Uncertain[Resistance]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Permeability], other: ElectricalResistivity
    ) -> Uncertain[KinematicViscosity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Proportion], other: ElectricalResistivity
    ) -> Uncertain[ElectricalResistivity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Resistance], other: ElectricalResistivity
    ) -> Uncertain[Length]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[ResistancePerLength], other: ElectricalResistivity
    ) -> Uncertain[Area]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Velocity], other: ElectricalResistivity
    ) -> Uncertain[Inductance]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Acceleration], other: Energy
    ) -> Uncertain[FirstMomentOfMass]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[AmountOfSubstance], other: Energy
    ) -> Uncertain[MolarEnergy]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[AngularDisplacement], other: Energy
    ) -> Uncertain[Torque]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[AngularMomentum], other: Energy
    ) -> Uncertain[AngularVelocity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[AngularVelocity], other: Energy
    ) -> Uncertain[AngularMomentum]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[AngularVelocitySquared], other: Energy
    ) -> Uncertain[MomentOfInertia]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Area], other: Energy
    ) -> Uncertain[Fluence]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Capacitance], other: Energy
    ) -> Uncertain[VoltageSquared]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Charge], other: Energy
    ) -> Uncertain[Voltage]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Current], other: Energy
    ) -> Uncertain[MagneticFlux]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[CurrentSquared], other: Energy
    ) -> Uncertain[Inductance]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[DynamicViscosity], other: Energy
    ) -> Uncertain[VolumetricFlowRate]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Energy], other: Energy
    ) -> Uncertain[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[EnergyDensity], other: Energy
    ) -> Uncertain[Volume]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[FirstMomentOfMass], other: Energy
    ) -> Uncertain[Acceleration]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Fluence], other: Energy
    ) -> Uncertain[Area]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Force], other: Energy
    ) -> Uncertain[Length]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[HeatCapacity], other: Energy
    ) -> Uncertain[TemperatureDelta]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Impulse], other: Energy
    ) -> Uncertain[Velocity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Inductance], other: Energy
    ) -> Uncertain[CurrentSquared]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[KinematicViscosity], other: Energy
    ) -> Uncertain[MassFlowRate]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Length], other: Energy
    ) -> Uncertain[Force]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[MagneticFlux], other: Energy
    ) -> Uncertain[Current]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Mass], other: Energy
    ) -> Uncertain[SpecificEnergy]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[MassFlowRate], other: Energy
    ) -> Uncertain[KinematicViscosity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[MolarEnergy], other: Energy
    ) -> Uncertain[AmountOfSubstance]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[MomentOfInertia], other: Energy
    ) -> Uncertain[AngularVelocitySquared]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Momentum], other: Energy
    ) -> Uncertain[Velocity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Power], other: Energy
    ) -> Uncertain[Time]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Pressure], other: Energy
    ) -> Uncertain[Volume]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Proportion], other: Energy
    ) -> Uncertain[Energy]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[SpecificEnergy], other: Energy
    ) -> Uncertain[Mass]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[SurfaceTension], other: Energy
    ) -> Uncertain[Area]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[TemperatureDelta], other: Energy
    ) -> Uncertain[HeatCapacity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Time], other: Energy
    ) -> Uncertain[Power]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Torque], other: Energy
    ) -> Uncertain[AngularDisplacement]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[VelocitySquared], other: Energy
    ) -> Uncertain[Mass]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Voltage], other: Energy
    ) -> Uncertain[Charge]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[VoltageSquared], other: Energy
    ) -> Uncertain[Capacitance]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Volume], other: Energy
    ) -> Uncertain[EnergyDensity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[VolumetricFlowRate], other: Energy
    ) -> Uncertain[DynamicViscosity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Density], other: EnergyDensity
    ) -> Uncertain[SpecificEnergy]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[DynamicViscosity], other: EnergyDensity
    ) -> Uncertain[Frequency]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[ElectricFieldStrength], other: EnergyDensity
    ) -> Uncertain[SurfaceChargeDensity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[ElectricFieldStrengthSquared], other: EnergyDensity
    ) -> Uncertain[Permittivity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[EnergyDensity], other: EnergyDensity
    ) -> Uncertain[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Force], other: EnergyDensity
    ) -> Uncertain[ReciprocalArea]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Frequency], other: EnergyDensity
    ) -> Uncertain[DynamicViscosity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Impulse], other: EnergyDensity
    ) -> Uncertain[SurfaceActivity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[MagneticFieldStrength], other: EnergyDensity
    ) -> Uncertain[MagneticFluxDensity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[MagneticFluxDensity], other: EnergyDensity
    ) -> Uncertain[MagneticFieldStrength]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[MolarConcentration], other: EnergyDensity
    ) -> Uncertain[MolarEnergy]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[MolarEnergy], other: EnergyDensity
    ) -> Uncertain[MolarConcentration]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Momentum], other: EnergyDensity
    ) -> Uncertain[SurfaceActivity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Permittivity], other: EnergyDensity
    ) -> Uncertain[ElectricFieldStrengthSquared]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Pressure], other: EnergyDensity
    ) -> Uncertain[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Proportion], other: EnergyDensity
    ) -> Uncertain[EnergyDensity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[ReciprocalArea], other: EnergyDensity
    ) -> Uncertain[Force]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[SpecificEnergy], other: EnergyDensity
    ) -> Uncertain[Density]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[SurfaceChargeDensity], other: EnergyDensity
    ) -> Uncertain[ElectricFieldStrength]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[VelocitySquared], other: EnergyDensity
    ) -> Uncertain[Density]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Voltage], other: EnergyDensity
    ) -> Uncertain[VolumeChargeDensity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[VolumeChargeDensity], other: EnergyDensity
    ) -> Uncertain[Voltage]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[EntitiesPerAmount], other: EntitiesPerAmount
    ) -> Uncertain[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Proportion], other: EntitiesPerAmount
    ) -> Uncertain[EntitiesPerAmount]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[AmountOfSubstance], other: Entropy
    ) -> Uncertain[MolarEntropy]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Entropy], other: Entropy
    ) -> Uncertain[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Mass], other: Entropy
    ) -> Uncertain[SpecificEntropy]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[MolarEntropy], other: Entropy
    ) -> Uncertain[AmountOfSubstance]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Proportion], other: Entropy
    ) -> Uncertain[Entropy]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[SpecificEntropy], other: Entropy
    ) -> Uncertain[Mass]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[EquivalentDose], other: EquivalentDose
    ) -> Uncertain[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[EquivalentDoseRate], other: EquivalentDose
    ) -> Uncertain[Time]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Proportion], other: EquivalentDose
    ) -> Uncertain[EquivalentDose]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Time], other: EquivalentDose
    ) -> Uncertain[EquivalentDoseRate]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[EquivalentDoseRate], other: EquivalentDoseRate
    ) -> Uncertain[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Proportion], other: EquivalentDoseRate
    ) -> Uncertain[EquivalentDoseRate]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Exposure], other: Exposure
    ) -> Uncertain[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[ExposureRate], other: Exposure
    ) -> Uncertain[Time]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Proportion], other: Exposure
    ) -> Uncertain[Exposure]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Time], other: Exposure
    ) -> Uncertain[ExposureRate]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[ExposureRate], other: ExposureRate
    ) -> Uncertain[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Proportion], other: ExposureRate
    ) -> Uncertain[ExposureRate]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[FirstMomentOfMass], other: FirstMomentOfMass
    ) -> Uncertain[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Force], other: FirstMomentOfMass
    ) -> Uncertain[TimeSquared]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Impulse], other: FirstMomentOfMass
    ) -> Uncertain[Time]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Length], other: FirstMomentOfMass
    ) -> Uncertain[Mass]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Mass], other: FirstMomentOfMass
    ) -> Uncertain[Length]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Momentum], other: FirstMomentOfMass
    ) -> Uncertain[Time]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Proportion], other: FirstMomentOfMass
    ) -> Uncertain[FirstMomentOfMass]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[TimeSquared], other: FirstMomentOfMass
    ) -> Uncertain[Force]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Fluence], other: Fluence
    ) -> Uncertain[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[HeatFlux], other: Fluence
    ) -> Uncertain[Time]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Proportion], other: Fluence
    ) -> Uncertain[Fluence]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Time], other: Fluence
    ) -> Uncertain[HeatFlux]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Acceleration], other: Force
    ) -> Uncertain[Mass]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[AngularVelocity], other: Force
    ) -> Uncertain[Momentum]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Area], other: Force
    ) -> Uncertain[Pressure]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Charge], other: Force
    ) -> Uncertain[ElectricFieldStrength]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[CurrentSquared], other: Force
    ) -> Uncertain[Permeability]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[DynamicViscosity], other: Force
    ) -> Uncertain[KinematicViscosity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[ElectricFieldStrength], other: Force
    ) -> Uncertain[Charge]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[EnergyDensity], other: Force
    ) -> Uncertain[Area]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[FirstMomentOfMass], other: Force
    ) -> Uncertain[FrequencySquared]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Force], other: Force
    ) -> Uncertain[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Frequency], other: Force
    ) -> Uncertain[Impulse]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[FrequencySquared], other: Force
    ) -> Uncertain[FirstMomentOfMass]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[HeatCapacity], other: Force
    ) -> Uncertain[TemperatureGradient]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Impulse], other: Force
    ) -> Uncertain[Frequency]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[KinematicViscosity], other: Force
    ) -> Uncertain[DynamicViscosity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Length], other: Force
    ) -> Uncertain[SurfaceTension]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[LinearChargeDensity], other: Force
    ) -> Uncertain[Voltage]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[MagneticFieldStrength], other: Force
    ) -> Uncertain[MagneticFlux]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[MagneticFlux], other: Force
    ) -> Uncertain[MagneticFieldStrength]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Mass], other: Force
    ) -> Uncertain[Acceleration]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[MassFlowRate], other: Force
    ) -> Uncertain[Velocity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Momentum], other: Force
    ) -> Uncertain[Frequency]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Permeability], other: Force
    ) -> Uncertain[CurrentSquared]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Permittivity], other: Force
    ) -> Uncertain[VoltageSquared]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Pressure], other: Force
    ) -> Uncertain[Area]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Proportion], other: Force
    ) -> Uncertain[Force]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[SurfaceTension], other: Force
    ) -> Uncertain[Length]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[TemperatureGradient], other: Force
    ) -> Uncertain[HeatCapacity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Velocity], other: Force
    ) -> Uncertain[MassFlowRate]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Voltage], other: Force
    ) -> Uncertain[LinearChargeDensity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[VoltageSquared], other: Force
    ) -> Uncertain[Permittivity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[ActivityConcentration], other: Frequency
    ) -> Uncertain[Volume]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Area], other: Frequency
    ) -> Uncertain[SurfaceActivity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[EntitiesPerAmount], other: Frequency
    ) -> Uncertain[MolarFlowRate]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Frequency], other: Frequency
    ) -> Uncertain[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[FrequencyDrift], other: Frequency
    ) -> Uncertain[Time]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[FrequencySquared], other: Frequency
    ) -> Uncertain[Time]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[HeatingRate], other: Frequency
    ) -> Uncertain[ReciprocalTemperature]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[KinematicViscosity], other: Frequency
    ) -> Uncertain[ReciprocalArea]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[MagneticFluxDensity], other: Frequency
    ) -> Uncertain[SpecificCharge]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Mass], other: Frequency
    ) -> Uncertain[SpecificActivity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[MolarFlowRate], other: Frequency
    ) -> Uncertain[EntitiesPerAmount]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Proportion], other: Frequency
    ) -> Uncertain[Frequency]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[ReciprocalArea], other: Frequency
    ) -> Uncertain[KinematicViscosity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[ReciprocalTemperature], other: Frequency
    ) -> Uncertain[HeatingRate]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[SpecificActivity], other: Frequency
    ) -> Uncertain[Mass]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[SpecificCharge], other: Frequency
    ) -> Uncertain[MagneticFluxDensity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[SurfaceActivity], other: Frequency
    ) -> Uncertain[Area]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Time], other: Frequency
    ) -> Uncertain[FrequencyDrift]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Volume], other: Frequency
    ) -> Uncertain[ActivityConcentration]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[FrequencyDrift], other: FrequencyDrift
    ) -> Uncertain[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Proportion], other: FrequencyDrift
    ) -> Uncertain[FrequencyDrift]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[ActivityConcentration], other: FrequencySquared
    ) -> Uncertain[VolumetricFlowRate]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Frequency], other: FrequencySquared
    ) -> Uncertain[Frequency]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[FrequencySquared], other: FrequencySquared
    ) -> Uncertain[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[KinematicViscosity], other: FrequencySquared
    ) -> Uncertain[SurfaceActivity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[MagneticFluxDensity], other: FrequencySquared
    ) -> Uncertain[SpecificCurrent]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[MassFlowRate], other: FrequencySquared
    ) -> Uncertain[SpecificActivity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Proportion], other: FrequencySquared
    ) -> Uncertain[FrequencySquared]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[SpecificActivity], other: FrequencySquared
    ) -> Uncertain[MassFlowRate]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[SpecificCurrent], other: FrequencySquared
    ) -> Uncertain[MagneticFluxDensity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[SpecificEnergy], other: FrequencySquared
    ) -> Uncertain[ReciprocalArea]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[SurfaceActivity], other: FrequencySquared
    ) -> Uncertain[KinematicViscosity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[VelocitySquared], other: FrequencySquared
    ) -> Uncertain[ReciprocalArea]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[VolumetricFlowRate], other: FrequencySquared
    ) -> Uncertain[ActivityConcentration]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[FuelConsumption], other: FuelConsumption
    ) -> Uncertain[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Proportion], other: FuelConsumption
    ) -> Uncertain[FuelConsumption]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[FuelEconomy], other: FuelEconomy
    ) -> Uncertain[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Proportion], other: FuelEconomy
    ) -> Uncertain[FuelEconomy]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[AmountOfSubstance], other: HeatCapacity
    ) -> Uncertain[MolarHeatCapacity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Energy], other: HeatCapacity
    ) -> Uncertain[ReciprocalTemperature]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[HeatCapacity], other: HeatCapacity
    ) -> Uncertain[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Mass], other: HeatCapacity
    ) -> Uncertain[SpecificHeatCapacity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[MolarHeatCapacity], other: HeatCapacity
    ) -> Uncertain[AmountOfSubstance]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Proportion], other: HeatCapacity
    ) -> Uncertain[HeatCapacity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[ReciprocalTemperature], other: HeatCapacity
    ) -> Uncertain[Energy]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[SpecificHeatCapacity], other: HeatCapacity
    ) -> Uncertain[Mass]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[ThermalConductance], other: HeatCapacity
    ) -> Uncertain[Time]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Time], other: HeatCapacity
    ) -> Uncertain[ThermalConductance]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Acceleration], other: HeatFlux
    ) -> Uncertain[DynamicViscosity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Conductance], other: HeatFlux
    ) -> Uncertain[ElectricFieldStrengthSquared]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[CurrentDensity], other: HeatFlux
    ) -> Uncertain[Voltage]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[DynamicViscosity], other: HeatFlux
    ) -> Uncertain[Acceleration]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[ElectricFieldStrength], other: HeatFlux
    ) -> Uncertain[MagneticFieldStrength]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[ElectricFieldStrengthSquared], other: HeatFlux
    ) -> Uncertain[Conductance]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Energy], other: HeatFlux
    ) -> Uncertain[SurfaceActivity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[EnergyDensity], other: HeatFlux
    ) -> Uncertain[Velocity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Frequency], other: HeatFlux
    ) -> Uncertain[SurfaceTension]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[FrequencySquared], other: HeatFlux
    ) -> Uncertain[MassFlowRate]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[HeatFlux], other: HeatFlux
    ) -> Uncertain[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[MagneticFieldStrength], other: HeatFlux
    ) -> Uncertain[ElectricFieldStrength]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[MassFlowRate], other: HeatFlux
    ) -> Uncertain[FrequencySquared]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Power], other: HeatFlux
    ) -> Uncertain[ReciprocalArea]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Pressure], other: HeatFlux
    ) -> Uncertain[Velocity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Proportion], other: HeatFlux
    ) -> Uncertain[HeatFlux]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[ReciprocalArea], other: HeatFlux
    ) -> Uncertain[Power]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[SurfaceActivity], other: HeatFlux
    ) -> Uncertain[Energy]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[SurfaceTension], other: HeatFlux
    ) -> Uncertain[Frequency]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[TemperatureGradient], other: HeatFlux
    ) -> Uncertain[ThermalConductivity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[ThermalConductivity], other: HeatFlux
    ) -> Uncertain[TemperatureGradient]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Voltage], other: HeatFlux
    ) -> Uncertain[CurrentDensity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Frequency], other: HeatingRate
    ) -> Uncertain[TemperatureDelta]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[HeatingRate], other: HeatingRate
    ) -> Uncertain[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Proportion], other: HeatingRate
    ) -> Uncertain[HeatingRate]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[TemperatureDelta], other: HeatingRate
    ) -> Uncertain[Frequency]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[TemperatureGradient], other: HeatingRate
    ) -> Uncertain[Velocity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Velocity], other: HeatingRate
    ) -> Uncertain[TemperatureGradient]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Frequency], other: Illuminance
    ) -> Uncertain[LuminousExposure]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[HeatFlux], other: Illuminance
    ) -> Uncertain[LuminousEfficacy]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Illuminance], other: Illuminance
    ) -> Uncertain[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Luminance], other: Illuminance
    ) -> Uncertain[SolidAngle]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[LuminousEfficacy], other: Illuminance
    ) -> Uncertain[HeatFlux]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[LuminousEnergy], other: Illuminance
    ) -> Uncertain[SurfaceActivity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[LuminousExposure], other: Illuminance
    ) -> Uncertain[Frequency]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[LuminousFlux], other: Illuminance
    ) -> Uncertain[ReciprocalArea]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Proportion], other: Illuminance
    ) -> Uncertain[Illuminance]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[ReciprocalArea], other: Illuminance
    ) -> Uncertain[LuminousFlux]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[SolidAngle], other: Illuminance
    ) -> Uncertain[Luminance]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[SurfaceActivity], other: Illuminance
    ) -> Uncertain[LuminousEnergy]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Impedance], other: Impedance
    ) -> Uncertain[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Proportion], other: Impedance
    ) -> Uncertain[Impedance]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Area], other: Impulse
    ) -> Uncertain[DynamicViscosity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[DynamicViscosity], other: Impulse
    ) -> Uncertain[Area]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[FirstMomentOfMass], other: Impulse
    ) -> Uncertain[Frequency]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Force], other: Impulse
    ) -> Uncertain[Time]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Frequency], other: Impulse
    ) -> Uncertain[FirstMomentOfMass]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Impulse], other: Impulse
    ) -> Uncertain[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Length], other: Impulse
    ) -> Uncertain[MassFlowRate]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[LinearChargeDensity], other: Impulse
    ) -> Uncertain[MagneticFlux]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[MagneticFlux], other: Impulse
    ) -> Uncertain[LinearChargeDensity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Mass], other: Impulse
    ) -> Uncertain[Velocity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[MassFlowRate], other: Impulse
    ) -> Uncertain[Length]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Momentum], other: Impulse
    ) -> Uncertain[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Proportion], other: Impulse
    ) -> Uncertain[Impulse]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Time], other: Impulse
    ) -> Uncertain[Force]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Velocity], other: Impulse
    ) -> Uncertain[Mass]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Inductance], other: Inductance
    ) -> Uncertain[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Length], other: Inductance
    ) -> Uncertain[Permeability]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Permeability], other: Inductance
    ) -> Uncertain[Length]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Proportion], other: Inductance
    ) -> Uncertain[Inductance]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Resistance], other: Inductance
    ) -> Uncertain[Time]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Time], other: Inductance
    ) -> Uncertain[Resistance]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Acceleration], other: Jerk
    ) -> Uncertain[Frequency]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[AngularJerk], other: Jerk
    ) -> Uncertain[Length]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[ElectricFieldStrength], other: Jerk
    ) -> Uncertain[SpecificCurrent]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Force], other: Jerk
    ) -> Uncertain[SpecificActivity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Frequency], other: Jerk
    ) -> Uncertain[Acceleration]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[FrequencySquared], other: Jerk
    ) -> Uncertain[Velocity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Jerk], other: Jerk
    ) -> Uncertain[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Proportion], other: Jerk
    ) -> Uncertain[Jerk]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Snap], other: Jerk
    ) -> Uncertain[Time]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[SpecificActivity], other: Jerk
    ) -> Uncertain[Force]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[SpecificCurrent], other: Jerk
    ) -> Uncertain[ElectricFieldStrength]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Time], other: Jerk
    ) -> Uncertain[Snap]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Velocity], other: Jerk
    ) -> Uncertain[FrequencySquared]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Area], other: KinematicViscosity
    ) -> Uncertain[Frequency]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Frequency], other: KinematicViscosity
    ) -> Uncertain[Area]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[KinematicViscosity], other: KinematicViscosity
    ) -> Uncertain[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Length], other: KinematicViscosity
    ) -> Uncertain[Velocity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[MagneticFlux], other: KinematicViscosity
    ) -> Uncertain[SpecificCharge]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Proportion], other: KinematicViscosity
    ) -> Uncertain[KinematicViscosity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[SpecificCharge], other: KinematicViscosity
    ) -> Uncertain[MagneticFlux]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[SpecificEnergy], other: KinematicViscosity
    ) -> Uncertain[Time]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[SpecificPower], other: KinematicViscosity
    ) -> Uncertain[TimeSquared]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[TimeSquared], other: KinematicViscosity
    ) -> Uncertain[SpecificPower]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Velocity], other: KinematicViscosity
    ) -> Uncertain[Length]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[VelocitySquared], other: KinematicViscosity
    ) -> Uncertain[Time]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Acceleration], other: Length
    ) -> Uncertain[TimeSquared]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[AngularDisplacement], other: Length
    ) -> Uncertain[Length]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Conductance], other: Length
    ) -> Uncertain[ElectricalResistivity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[ElectricalResistivity], other: Length
    ) -> Uncertain[Conductance]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[FuelEconomy], other: Length
    ) -> Uncertain[Volume]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Jerk], other: Length
    ) -> Uncertain[TimeCubed]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Length], other: Length
    ) -> Uncertain[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[LengthTemperature], other: Length
    ) -> Uncertain[ReciprocalTemperature]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Proportion], other: Length
    ) -> Uncertain[Length]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[ReciprocalArea], other: Length
    ) -> Uncertain[Volume]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[ReciprocalTemperature], other: Length
    ) -> Uncertain[LengthTemperature]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Snap], other: Length
    ) -> Uncertain[TimeFourthPower]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Time], other: Length
    ) -> Uncertain[Velocity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[TimeCubed], other: Length
    ) -> Uncertain[Jerk]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[TimeFourthPower], other: Length
    ) -> Uncertain[Snap]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[TimeSquared], other: Length
    ) -> Uncertain[Acceleration]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Velocity], other: Length
    ) -> Uncertain[Time]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Volume], other: Length
    ) -> Uncertain[ReciprocalArea]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Area], other: LengthTemperature
    ) -> Uncertain[TemperatureGradient]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Length], other: LengthTemperature
    ) -> Uncertain[TemperatureDelta]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[LengthTemperature], other: LengthTemperature
    ) -> Uncertain[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Proportion], other: LengthTemperature
    ) -> Uncertain[LengthTemperature]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[TemperatureDelta], other: LengthTemperature
    ) -> Uncertain[Length]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[TemperatureGradient], other: LengthTemperature
    ) -> Uncertain[Area]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Area], other: LinearChargeDensity
    ) -> Uncertain[VolumeChargeDensity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Capacitance], other: LinearChargeDensity
    ) -> Uncertain[ElectricFieldStrength]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[ElectricFieldStrength], other: LinearChargeDensity
    ) -> Uncertain[Capacitance]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[ElectricalConductivity], other: LinearChargeDensity
    ) -> Uncertain[MagneticFlux]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Length], other: LinearChargeDensity
    ) -> Uncertain[SurfaceChargeDensity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[LinearChargeDensity], other: LinearChargeDensity
    ) -> Uncertain[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[MagneticFieldStrength], other: LinearChargeDensity
    ) -> Uncertain[Time]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[MagneticFlux], other: LinearChargeDensity
    ) -> Uncertain[ElectricalConductivity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Permittivity], other: LinearChargeDensity
    ) -> Uncertain[Voltage]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Proportion], other: LinearChargeDensity
    ) -> Uncertain[LinearChargeDensity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[SurfaceChargeDensity], other: LinearChargeDensity
    ) -> Uncertain[Length]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Time], other: LinearChargeDensity
    ) -> Uncertain[MagneticFieldStrength]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Voltage], other: LinearChargeDensity
    ) -> Uncertain[Permittivity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[VolumeChargeDensity], other: LinearChargeDensity
    ) -> Uncertain[Area]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[LogarithmicRatio], other: LogarithmicRatio
    ) -> Uncertain[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Luminance], other: Luminance
    ) -> Uncertain[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[LuminousIntensity], other: Luminance
    ) -> Uncertain[ReciprocalArea]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Proportion], other: Luminance
    ) -> Uncertain[Luminance]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[ReciprocalArea], other: Luminance
    ) -> Uncertain[LuminousIntensity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[LuminousEfficacy], other: LuminousEfficacy
    ) -> Uncertain[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Proportion], other: LuminousEfficacy
    ) -> Uncertain[LuminousEfficacy]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Area], other: LuminousEnergy
    ) -> Uncertain[LuminousExposure]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Energy], other: LuminousEnergy
    ) -> Uncertain[LuminousEfficacy]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[LuminousEfficacy], other: LuminousEnergy
    ) -> Uncertain[Energy]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[LuminousEnergy], other: LuminousEnergy
    ) -> Uncertain[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[LuminousExposure], other: LuminousEnergy
    ) -> Uncertain[Area]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[LuminousFlux], other: LuminousEnergy
    ) -> Uncertain[Time]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Proportion], other: LuminousEnergy
    ) -> Uncertain[LuminousEnergy]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Time], other: LuminousEnergy
    ) -> Uncertain[LuminousFlux]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Illuminance], other: LuminousExposure
    ) -> Uncertain[Time]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[LuminousEfficacy], other: LuminousExposure
    ) -> Uncertain[SurfaceTension]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[LuminousEnergy], other: LuminousExposure
    ) -> Uncertain[ReciprocalArea]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[LuminousExposure], other: LuminousExposure
    ) -> Uncertain[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Proportion], other: LuminousExposure
    ) -> Uncertain[LuminousExposure]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[ReciprocalArea], other: LuminousExposure
    ) -> Uncertain[LuminousEnergy]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[SurfaceTension], other: LuminousExposure
    ) -> Uncertain[LuminousEfficacy]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Time], other: LuminousExposure
    ) -> Uncertain[Illuminance]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Area], other: LuminousFlux
    ) -> Uncertain[Illuminance]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Frequency], other: LuminousFlux
    ) -> Uncertain[LuminousEnergy]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Illuminance], other: LuminousFlux
    ) -> Uncertain[Area]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[KinematicViscosity], other: LuminousFlux
    ) -> Uncertain[LuminousExposure]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[LuminousEfficacy], other: LuminousFlux
    ) -> Uncertain[Power]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[LuminousEnergy], other: LuminousFlux
    ) -> Uncertain[Frequency]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[LuminousExposure], other: LuminousFlux
    ) -> Uncertain[KinematicViscosity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[LuminousFlux], other: LuminousFlux
    ) -> Uncertain[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[LuminousIntensity], other: LuminousFlux
    ) -> Uncertain[SolidAngle]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Power], other: LuminousFlux
    ) -> Uncertain[LuminousEfficacy]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Proportion], other: LuminousFlux
    ) -> Uncertain[LuminousFlux]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[SolidAngle], other: LuminousFlux
    ) -> Uncertain[LuminousIntensity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Area], other: LuminousIntensity
    ) -> Uncertain[Luminance]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Luminance], other: LuminousIntensity
    ) -> Uncertain[Area]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[LuminousIntensity], other: LuminousIntensity
    ) -> Uncertain[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Proportion], other: LuminousIntensity
    ) -> Uncertain[LuminousIntensity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Conductance], other: MagneticFieldStrength
    ) -> Uncertain[ElectricFieldStrength]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[CurrentDensity], other: MagneticFieldStrength
    ) -> Uncertain[Length]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[DynamicViscosity], other: MagneticFieldStrength
    ) -> Uncertain[SpecificCharge]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[ElectricFieldStrength], other: MagneticFieldStrength
    ) -> Uncertain[Conductance]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[ElectricalConductivity], other: MagneticFieldStrength
    ) -> Uncertain[Voltage]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Frequency], other: MagneticFieldStrength
    ) -> Uncertain[LinearChargeDensity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[KinematicViscosity], other: MagneticFieldStrength
    ) -> Uncertain[VolumeChargeDensity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Length], other: MagneticFieldStrength
    ) -> Uncertain[CurrentDensity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[LinearChargeDensity], other: MagneticFieldStrength
    ) -> Uncertain[Frequency]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[MagneticFieldStrength], other: MagneticFieldStrength
    ) -> Uncertain[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Proportion], other: MagneticFieldStrength
    ) -> Uncertain[MagneticFieldStrength]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[SpecificCharge], other: MagneticFieldStrength
    ) -> Uncertain[DynamicViscosity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[SurfaceChargeDensity], other: MagneticFieldStrength
    ) -> Uncertain[Velocity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Velocity], other: MagneticFieldStrength
    ) -> Uncertain[SurfaceChargeDensity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Voltage], other: MagneticFieldStrength
    ) -> Uncertain[ElectricalConductivity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[VolumeChargeDensity], other: MagneticFieldStrength
    ) -> Uncertain[KinematicViscosity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Area], other: MagneticFlux
    ) -> Uncertain[MagneticFluxDensity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Charge], other: MagneticFlux
    ) -> Uncertain[Resistance]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Current], other: MagneticFlux
    ) -> Uncertain[Inductance]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[ElectricalResistivity], other: MagneticFlux
    ) -> Uncertain[LinearChargeDensity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Inductance], other: MagneticFlux
    ) -> Uncertain[Current]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[LinearChargeDensity], other: MagneticFlux
    ) -> Uncertain[ElectricalResistivity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[MagneticFlux], other: MagneticFlux
    ) -> Uncertain[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[MagneticFluxDensity], other: MagneticFlux
    ) -> Uncertain[Area]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Proportion], other: MagneticFlux
    ) -> Uncertain[MagneticFlux]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Resistance], other: MagneticFlux
    ) -> Uncertain[Charge]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Time], other: MagneticFlux
    ) -> Uncertain[Voltage]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Voltage], other: MagneticFlux
    ) -> Uncertain[Time]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[CurrentDensity], other: MagneticFluxDensity
    ) -> Uncertain[Inductance]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[ElectricalResistivity], other: MagneticFluxDensity
    ) -> Uncertain[VolumeChargeDensity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Inductance], other: MagneticFluxDensity
    ) -> Uncertain[CurrentDensity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[LinearChargeDensity], other: MagneticFluxDensity
    ) -> Uncertain[ResistancePerLength]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[MagneticFieldStrength], other: MagneticFluxDensity
    ) -> Uncertain[Permeability]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[MagneticFlux], other: MagneticFluxDensity
    ) -> Uncertain[ReciprocalArea]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[MagneticFluxDensity], other: MagneticFluxDensity
    ) -> Uncertain[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Permeability], other: MagneticFluxDensity
    ) -> Uncertain[MagneticFieldStrength]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Proportion], other: MagneticFluxDensity
    ) -> Uncertain[MagneticFluxDensity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[ReciprocalArea], other: MagneticFluxDensity
    ) -> Uncertain[MagneticFlux]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Resistance], other: MagneticFluxDensity
    ) -> Uncertain[SurfaceChargeDensity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[ResistancePerLength], other: MagneticFluxDensity
    ) -> Uncertain[LinearChargeDensity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[SurfaceChargeDensity], other: MagneticFluxDensity
    ) -> Uncertain[Resistance]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[VolumeChargeDensity], other: MagneticFluxDensity
    ) -> Uncertain[ElectricalResistivity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Magnetization], other: Magnetization
    ) -> Uncertain[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Proportion], other: Magnetization
    ) -> Uncertain[Magnetization]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[AmountOfSubstance], other: Mass
    ) -> Uncertain[MolarMass]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Density], other: Mass
    ) -> Uncertain[Volume]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[HeatFlux], other: Mass
    ) -> Uncertain[TimeCubed]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Mass], other: Mass
    ) -> Uncertain[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[MassFlowRate], other: Mass
    ) -> Uncertain[Time]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[MolarMass], other: Mass
    ) -> Uncertain[AmountOfSubstance]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Proportion], other: Mass
    ) -> Uncertain[Mass]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[SurfaceTension], other: Mass
    ) -> Uncertain[TimeSquared]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Time], other: Mass
    ) -> Uncertain[MassFlowRate]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[TimeCubed], other: Mass
    ) -> Uncertain[HeatFlux]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[TimeSquared], other: Mass
    ) -> Uncertain[SurfaceTension]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Volume], other: Mass
    ) -> Uncertain[Density]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Charge], other: MassFlowRate
    ) -> Uncertain[MagneticFluxDensity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Density], other: MassFlowRate
    ) -> Uncertain[VolumetricFlowRate]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[DynamicViscosity], other: MassFlowRate
    ) -> Uncertain[Length]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Frequency], other: MassFlowRate
    ) -> Uncertain[Mass]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[HeatFlux], other: MassFlowRate
    ) -> Uncertain[TimeSquared]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Length], other: MassFlowRate
    ) -> Uncertain[DynamicViscosity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[MagneticFlux], other: MassFlowRate
    ) -> Uncertain[SurfaceChargeDensity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[MagneticFluxDensity], other: MassFlowRate
    ) -> Uncertain[Charge]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Mass], other: MassFlowRate
    ) -> Uncertain[Frequency]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[MassFlowRate], other: MassFlowRate
    ) -> Uncertain[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[MolarFlowRate], other: MassFlowRate
    ) -> Uncertain[MolarMass]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[MolarMass], other: MassFlowRate
    ) -> Uncertain[MolarFlowRate]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Proportion], other: MassFlowRate
    ) -> Uncertain[MassFlowRate]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[SurfaceChargeDensity], other: MassFlowRate
    ) -> Uncertain[MagneticFlux]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[SurfaceTension], other: MassFlowRate
    ) -> Uncertain[Time]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Time], other: MassFlowRate
    ) -> Uncertain[SurfaceTension]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[TimeSquared], other: MassFlowRate
    ) -> Uncertain[HeatFlux]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[VolumetricFlowRate], other: MassFlowRate
    ) -> Uncertain[Density]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Molality], other: Molality
    ) -> Uncertain[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Proportion], other: Molality
    ) -> Uncertain[Molality]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Charge], other: MolarCharge
    ) -> Uncertain[EntitiesPerAmount]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[EntitiesPerAmount], other: MolarCharge
    ) -> Uncertain[Charge]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[MolarCharge], other: MolarCharge
    ) -> Uncertain[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[MolarMass], other: MolarCharge
    ) -> Uncertain[SpecificCharge]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[MolarVolume], other: MolarCharge
    ) -> Uncertain[VolumeChargeDensity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Proportion], other: MolarCharge
    ) -> Uncertain[MolarCharge]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[SpecificCharge], other: MolarCharge
    ) -> Uncertain[MolarMass]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[VolumeChargeDensity], other: MolarCharge
    ) -> Uncertain[MolarVolume]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Density], other: MolarConcentration
    ) -> Uncertain[Molality]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Molality], other: MolarConcentration
    ) -> Uncertain[Density]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[MolarConcentration], other: MolarConcentration
    ) -> Uncertain[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Proportion], other: MolarConcentration
    ) -> Uncertain[MolarConcentration]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Energy], other: MolarEnergy
    ) -> Uncertain[EntitiesPerAmount]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[EnergyDensity], other: MolarEnergy
    ) -> Uncertain[MolarVolume]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[EntitiesPerAmount], other: MolarEnergy
    ) -> Uncertain[Energy]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[MolarCharge], other: MolarEnergy
    ) -> Uncertain[Voltage]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[MolarEnergy], other: MolarEnergy
    ) -> Uncertain[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[MolarHeatCapacity], other: MolarEnergy
    ) -> Uncertain[TemperatureDelta]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Pressure], other: MolarEnergy
    ) -> Uncertain[MolarVolume]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Proportion], other: MolarEnergy
    ) -> Uncertain[MolarEnergy]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[SpecificEnergy], other: MolarEnergy
    ) -> Uncertain[MolarMass]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[TemperatureDelta], other: MolarEnergy
    ) -> Uncertain[MolarHeatCapacity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[VelocitySquared], other: MolarEnergy
    ) -> Uncertain[MolarMass]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Voltage], other: MolarEnergy
    ) -> Uncertain[MolarCharge]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[EntitiesPerAmount], other: MolarEntropy
    ) -> Uncertain[Entropy]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Entropy], other: MolarEntropy
    ) -> Uncertain[EntitiesPerAmount]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[MolarEntropy], other: MolarEntropy
    ) -> Uncertain[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Proportion], other: MolarEntropy
    ) -> Uncertain[MolarEntropy]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[AmountOfSubstance], other: MolarFlowRate
    ) -> Uncertain[Frequency]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Frequency], other: MolarFlowRate
    ) -> Uncertain[AmountOfSubstance]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[MassFlowRate], other: MolarFlowRate
    ) -> Uncertain[Molality]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Molality], other: MolarFlowRate
    ) -> Uncertain[MassFlowRate]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[MolarConcentration], other: MolarFlowRate
    ) -> Uncertain[VolumetricFlowRate]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[MolarFlowRate], other: MolarFlowRate
    ) -> Uncertain[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Proportion], other: MolarFlowRate
    ) -> Uncertain[MolarFlowRate]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[VolumetricFlowRate], other: MolarFlowRate
    ) -> Uncertain[MolarConcentration]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[EntitiesPerAmount], other: MolarHeatCapacity
    ) -> Uncertain[HeatCapacity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[HeatCapacity], other: MolarHeatCapacity
    ) -> Uncertain[EntitiesPerAmount]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[MolarEnergy], other: MolarHeatCapacity
    ) -> Uncertain[ReciprocalTemperature]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[MolarHeatCapacity], other: MolarHeatCapacity
    ) -> Uncertain[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[MolarMass], other: MolarHeatCapacity
    ) -> Uncertain[SpecificHeatCapacity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Proportion], other: MolarHeatCapacity
    ) -> Uncertain[MolarHeatCapacity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[ReciprocalTemperature], other: MolarHeatCapacity
    ) -> Uncertain[MolarEnergy]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[SpecificHeatCapacity], other: MolarHeatCapacity
    ) -> Uncertain[MolarMass]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Density], other: MolarMass
    ) -> Uncertain[MolarVolume]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[EntitiesPerAmount], other: MolarMass
    ) -> Uncertain[Mass]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Mass], other: MolarMass
    ) -> Uncertain[EntitiesPerAmount]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[MolarMass], other: MolarMass
    ) -> Uncertain[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[MolarVolume], other: MolarMass
    ) -> Uncertain[Density]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Proportion], other: MolarMass
    ) -> Uncertain[MolarMass]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[EntitiesPerAmount], other: MolarVolume
    ) -> Uncertain[Volume]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[MolarVolume], other: MolarVolume
    ) -> Uncertain[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Proportion], other: MolarVolume
    ) -> Uncertain[MolarVolume]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Volume], other: MolarVolume
    ) -> Uncertain[EntitiesPerAmount]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Area], other: MomentOfInertia
    ) -> Uncertain[Mass]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[FirstMomentOfMass], other: MomentOfInertia
    ) -> Uncertain[Length]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Length], other: MomentOfInertia
    ) -> Uncertain[FirstMomentOfMass]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Mass], other: MomentOfInertia
    ) -> Uncertain[Area]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[MomentOfInertia], other: MomentOfInertia
    ) -> Uncertain[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Proportion], other: MomentOfInertia
    ) -> Uncertain[MomentOfInertia]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[AngularVelocity], other: Momentum
    ) -> Uncertain[FirstMomentOfMass]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Area], other: Momentum
    ) -> Uncertain[DynamicViscosity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[DynamicViscosity], other: Momentum
    ) -> Uncertain[Area]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[FirstMomentOfMass], other: Momentum
    ) -> Uncertain[Frequency]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Force], other: Momentum
    ) -> Uncertain[Time]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Frequency], other: Momentum
    ) -> Uncertain[FirstMomentOfMass]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Impulse], other: Momentum
    ) -> Uncertain[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Length], other: Momentum
    ) -> Uncertain[MassFlowRate]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[LinearChargeDensity], other: Momentum
    ) -> Uncertain[MagneticFlux]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[MagneticFlux], other: Momentum
    ) -> Uncertain[LinearChargeDensity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Mass], other: Momentum
    ) -> Uncertain[Velocity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[MassFlowRate], other: Momentum
    ) -> Uncertain[Length]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Momentum], other: Momentum
    ) -> Uncertain[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Proportion], other: Momentum
    ) -> Uncertain[Momentum]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Time], other: Momentum
    ) -> Uncertain[Force]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Velocity], other: Momentum
    ) -> Uncertain[Mass]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Permeability], other: Permeability
    ) -> Uncertain[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Proportion], other: Permeability
    ) -> Uncertain[Permeability]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[ResistancePerLength], other: Permeability
    ) -> Uncertain[Time]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Time], other: Permeability
    ) -> Uncertain[ResistancePerLength]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[ElectricalConductivity], other: Permittivity
    ) -> Uncertain[Time]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Permittivity], other: Permittivity
    ) -> Uncertain[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Proportion], other: Permittivity
    ) -> Uncertain[Permittivity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Time], other: Permittivity
    ) -> Uncertain[ElectricalConductivity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[AngularAcceleration], other: Power
    ) -> Uncertain[AngularMomentum]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[AngularMomentum], other: Power
    ) -> Uncertain[AngularAcceleration]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[AngularVelocity], other: Power
    ) -> Uncertain[Torque]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Area], other: Power
    ) -> Uncertain[HeatFlux]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Conductance], other: Power
    ) -> Uncertain[VoltageSquared]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Current], other: Power
    ) -> Uncertain[Voltage]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[CurrentSquared], other: Power
    ) -> Uncertain[Resistance]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Energy], other: Power
    ) -> Uncertain[Frequency]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[EnergyDensity], other: Power
    ) -> Uncertain[VolumetricFlowRate]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[FirstMomentOfMass], other: Power
    ) -> Uncertain[Jerk]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Force], other: Power
    ) -> Uncertain[Velocity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Frequency], other: Power
    ) -> Uncertain[Energy]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[HeatCapacity], other: Power
    ) -> Uncertain[HeatingRate]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[HeatFlux], other: Power
    ) -> Uncertain[Area]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[HeatingRate], other: Power
    ) -> Uncertain[HeatCapacity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Impulse], other: Power
    ) -> Uncertain[Acceleration]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Jerk], other: Power
    ) -> Uncertain[FirstMomentOfMass]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[KinematicViscosity], other: Power
    ) -> Uncertain[SurfaceTension]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[LengthTemperature], other: Power
    ) -> Uncertain[ThermalConductivity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Mass], other: Power
    ) -> Uncertain[SpecificPower]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[MolarEnergy], other: Power
    ) -> Uncertain[MolarFlowRate]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[MolarFlowRate], other: Power
    ) -> Uncertain[MolarEnergy]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Momentum], other: Power
    ) -> Uncertain[Acceleration]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Power], other: Power
    ) -> Uncertain[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Pressure], other: Power
    ) -> Uncertain[VolumetricFlowRate]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Proportion], other: Power
    ) -> Uncertain[Power]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Resistance], other: Power
    ) -> Uncertain[CurrentSquared]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[SpecificEnergy], other: Power
    ) -> Uncertain[MassFlowRate]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[SpecificPower], other: Power
    ) -> Uncertain[Mass]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[SurfaceTension], other: Power
    ) -> Uncertain[KinematicViscosity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[TemperatureDelta], other: Power
    ) -> Uncertain[ThermalConductance]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[ThermalConductance], other: Power
    ) -> Uncertain[TemperatureDelta]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[ThermalConductivity], other: Power
    ) -> Uncertain[LengthTemperature]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Torque], other: Power
    ) -> Uncertain[AngularVelocity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Velocity], other: Power
    ) -> Uncertain[Force]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[VelocitySquared], other: Power
    ) -> Uncertain[MassFlowRate]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Voltage], other: Power
    ) -> Uncertain[Current]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[VoltageSquared], other: Power
    ) -> Uncertain[Conductance]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Density], other: Pressure
    ) -> Uncertain[SpecificEnergy]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[DynamicViscosity], other: Pressure
    ) -> Uncertain[Frequency]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[ElectricFieldStrength], other: Pressure
    ) -> Uncertain[SurfaceChargeDensity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[ElectricFieldStrengthSquared], other: Pressure
    ) -> Uncertain[Permittivity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[EnergyDensity], other: Pressure
    ) -> Uncertain[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Force], other: Pressure
    ) -> Uncertain[ReciprocalArea]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Frequency], other: Pressure
    ) -> Uncertain[DynamicViscosity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Impulse], other: Pressure
    ) -> Uncertain[SurfaceActivity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[MagneticFieldStrength], other: Pressure
    ) -> Uncertain[MagneticFluxDensity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[MagneticFluxDensity], other: Pressure
    ) -> Uncertain[MagneticFieldStrength]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[MolarConcentration], other: Pressure
    ) -> Uncertain[MolarEnergy]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[MolarEnergy], other: Pressure
    ) -> Uncertain[MolarConcentration]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Momentum], other: Pressure
    ) -> Uncertain[SurfaceActivity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Permittivity], other: Pressure
    ) -> Uncertain[ElectricFieldStrengthSquared]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Pressure], other: Pressure
    ) -> Uncertain[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Proportion], other: Pressure
    ) -> Uncertain[Pressure]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[ReciprocalArea], other: Pressure
    ) -> Uncertain[Force]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[SpecificEnergy], other: Pressure
    ) -> Uncertain[Density]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[SurfaceChargeDensity], other: Pressure
    ) -> Uncertain[ElectricFieldStrength]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[VelocitySquared], other: Pressure
    ) -> Uncertain[Density]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Voltage], other: Pressure
    ) -> Uncertain[VolumeChargeDensity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[VolumeChargeDensity], other: Pressure
    ) -> Uncertain[Voltage]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[AmountOfSubstance], other: Proportion
    ) -> Uncertain[EntitiesPerAmount]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Area], other: Proportion
    ) -> Uncertain[ReciprocalArea]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Conductance], other: Proportion
    ) -> Uncertain[Resistance]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[ElectricalConductivity], other: Proportion
    ) -> Uncertain[ElectricalResistivity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[ElectricalResistivity], other: Proportion
    ) -> Uncertain[ElectricalConductivity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[EntitiesPerAmount], other: Proportion
    ) -> Uncertain[AmountOfSubstance]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Frequency], other: Proportion
    ) -> Uncertain[Time]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[FrequencySquared], other: Proportion
    ) -> Uncertain[TimeSquared]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[FuelConsumption], other: Proportion
    ) -> Uncertain[FuelEconomy]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[FuelEconomy], other: Proportion
    ) -> Uncertain[FuelConsumption]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Molality], other: Proportion
    ) -> Uncertain[MolarMass]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[MolarConcentration], other: Proportion
    ) -> Uncertain[MolarVolume]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[MolarMass], other: Proportion
    ) -> Uncertain[Molality]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[MolarVolume], other: Proportion
    ) -> Uncertain[MolarConcentration]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Proportion], other: Proportion
    ) -> Uncertain[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[ReciprocalArea], other: Proportion
    ) -> Uncertain[Area]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[ReciprocalTemperature], other: Proportion
    ) -> Uncertain[TemperatureDelta]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Resistance], other: Proportion
    ) -> Uncertain[Conductance]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[SampleRate], other: Proportion
    ) -> Uncertain[SamplingPeriod]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[SamplingPeriod], other: Proportion
    ) -> Uncertain[SampleRate]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[TemperatureDelta], other: Proportion
    ) -> Uncertain[ReciprocalTemperature]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[ThermalConductance], other: Proportion
    ) -> Uncertain[ThermalResistance]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[ThermalResistance], other: Proportion
    ) -> Uncertain[ThermalConductance]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Time], other: Proportion
    ) -> Uncertain[Frequency]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[TimeSquared], other: Proportion
    ) -> Uncertain[FrequencySquared]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Proportion], other: Reactance
    ) -> Uncertain[Reactance]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Reactance], other: Reactance
    ) -> Uncertain[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Proportion], other: ReactivePower
    ) -> Uncertain[ReactivePower]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[ReactivePower], other: ReactivePower
    ) -> Uncertain[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[ElectricalConductivity], other: ReciprocalArea
    ) -> Uncertain[ResistancePerLength]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Proportion], other: ReciprocalArea
    ) -> Uncertain[ReciprocalArea]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[ReciprocalArea], other: ReciprocalArea
    ) -> Uncertain[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[ResistancePerLength], other: ReciprocalArea
    ) -> Uncertain[ElectricalConductivity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[SurfaceActivity], other: ReciprocalArea
    ) -> Uncertain[Time]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Time], other: ReciprocalArea
    ) -> Uncertain[SurfaceActivity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Proportion], other: ReciprocalTemperature
    ) -> Uncertain[ReciprocalTemperature]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[ReciprocalTemperature], other: ReciprocalTemperature
    ) -> Uncertain[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Frequency], other: Resistance
    ) -> Uncertain[Inductance]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Inductance], other: Resistance
    ) -> Uncertain[Frequency]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Length], other: Resistance
    ) -> Uncertain[ResistancePerLength]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Permeability], other: Resistance
    ) -> Uncertain[Velocity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Proportion], other: Resistance
    ) -> Uncertain[Resistance]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Resistance], other: Resistance
    ) -> Uncertain[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[ResistancePerLength], other: Resistance
    ) -> Uncertain[Length]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Velocity], other: Resistance
    ) -> Uncertain[Permeability]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[ElectricalResistivity], other: ResistancePerLength
    ) -> Uncertain[ReciprocalArea]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Frequency], other: ResistancePerLength
    ) -> Uncertain[Permeability]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Permeability], other: ResistancePerLength
    ) -> Uncertain[Frequency]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Proportion], other: ResistancePerLength
    ) -> Uncertain[ResistancePerLength]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[ReciprocalArea], other: ResistancePerLength
    ) -> Uncertain[ElectricalResistivity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[ResistancePerLength], other: ResistancePerLength
    ) -> Uncertain[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Proportion], other: SampleRate
    ) -> Uncertain[SampleRate]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[SampleRate], other: SampleRate
    ) -> Uncertain[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Proportion], other: SamplingPeriod
    ) -> Uncertain[SamplingPeriod]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[SamplingPeriod], other: SamplingPeriod
    ) -> Uncertain[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Acceleration], other: Snap
    ) -> Uncertain[FrequencySquared]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Frequency], other: Snap
    ) -> Uncertain[Jerk]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[FrequencySquared], other: Snap
    ) -> Uncertain[Acceleration]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Jerk], other: Snap
    ) -> Uncertain[Frequency]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Proportion], other: Snap
    ) -> Uncertain[Snap]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Snap], other: Snap
    ) -> Uncertain[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Proportion], other: SolidAngle
    ) -> Uncertain[SolidAngle]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[SolidAngle], other: SolidAngle
    ) -> Uncertain[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Proportion], other: SpecificActivity
    ) -> Uncertain[SpecificActivity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[SpecificActivity], other: SpecificActivity
    ) -> Uncertain[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Molality], other: SpecificCharge
    ) -> Uncertain[MolarCharge]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[MolarCharge], other: SpecificCharge
    ) -> Uncertain[Molality]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Proportion], other: SpecificCharge
    ) -> Uncertain[SpecificCharge]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[SpecificCharge], other: SpecificCharge
    ) -> Uncertain[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[SpecificCurrent], other: SpecificCharge
    ) -> Uncertain[Time]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Time], other: SpecificCharge
    ) -> Uncertain[SpecificCurrent]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Charge], other: SpecificCurrent
    ) -> Uncertain[SpecificActivity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Frequency], other: SpecificCurrent
    ) -> Uncertain[SpecificCharge]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Proportion], other: SpecificCurrent
    ) -> Uncertain[SpecificCurrent]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[SpecificActivity], other: SpecificCurrent
    ) -> Uncertain[Charge]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[SpecificCharge], other: SpecificCurrent
    ) -> Uncertain[Frequency]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[SpecificCurrent], other: SpecificCurrent
    ) -> Uncertain[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Acceleration], other: SpecificEnergy
    ) -> Uncertain[Length]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Area], other: SpecificEnergy
    ) -> Uncertain[FrequencySquared]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Frequency], other: SpecificEnergy
    ) -> Uncertain[KinematicViscosity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[FrequencySquared], other: SpecificEnergy
    ) -> Uncertain[Area]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[KinematicViscosity], other: SpecificEnergy
    ) -> Uncertain[Frequency]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Length], other: SpecificEnergy
    ) -> Uncertain[Acceleration]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[MagneticFlux], other: SpecificEnergy
    ) -> Uncertain[SpecificCurrent]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Molality], other: SpecificEnergy
    ) -> Uncertain[MolarEnergy]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[MolarEnergy], other: SpecificEnergy
    ) -> Uncertain[Molality]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Proportion], other: SpecificEnergy
    ) -> Uncertain[SpecificEnergy]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[SpecificCharge], other: SpecificEnergy
    ) -> Uncertain[Voltage]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[SpecificCurrent], other: SpecificEnergy
    ) -> Uncertain[MagneticFlux]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[SpecificEnergy], other: SpecificEnergy
    ) -> Uncertain[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[SpecificHeatCapacity], other: SpecificEnergy
    ) -> Uncertain[TemperatureDelta]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[SpecificPower], other: SpecificEnergy
    ) -> Uncertain[Time]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[TemperatureDelta], other: SpecificEnergy
    ) -> Uncertain[SpecificHeatCapacity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Time], other: SpecificEnergy
    ) -> Uncertain[SpecificPower]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Velocity], other: SpecificEnergy
    ) -> Uncertain[Velocity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[VelocitySquared], other: SpecificEnergy
    ) -> Uncertain[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Voltage], other: SpecificEnergy
    ) -> Uncertain[SpecificCharge]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Proportion], other: SpecificEntropy
    ) -> Uncertain[SpecificEntropy]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[SpecificEntropy], other: SpecificEntropy
    ) -> Uncertain[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Molality], other: SpecificHeatCapacity
    ) -> Uncertain[MolarHeatCapacity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[MolarHeatCapacity], other: SpecificHeatCapacity
    ) -> Uncertain[Molality]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Proportion], other: SpecificHeatCapacity
    ) -> Uncertain[SpecificHeatCapacity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[SpecificEnergy], other: SpecificHeatCapacity
    ) -> Uncertain[ReciprocalTemperature]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[SpecificHeatCapacity], other: SpecificHeatCapacity
    ) -> Uncertain[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[VelocitySquared], other: SpecificHeatCapacity
    ) -> Uncertain[ReciprocalTemperature]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Acceleration], other: SpecificPower
    ) -> Uncertain[Velocity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Energy], other: SpecificPower
    ) -> Uncertain[SpecificActivity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[FrequencySquared], other: SpecificPower
    ) -> Uncertain[KinematicViscosity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[HeatingRate], other: SpecificPower
    ) -> Uncertain[SpecificHeatCapacity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Jerk], other: SpecificPower
    ) -> Uncertain[Length]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[KinematicViscosity], other: SpecificPower
    ) -> Uncertain[FrequencySquared]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Length], other: SpecificPower
    ) -> Uncertain[Jerk]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Proportion], other: SpecificPower
    ) -> Uncertain[SpecificPower]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[SpecificActivity], other: SpecificPower
    ) -> Uncertain[Energy]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[SpecificCurrent], other: SpecificPower
    ) -> Uncertain[Voltage]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[SpecificEnergy], other: SpecificPower
    ) -> Uncertain[Frequency]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[SpecificHeatCapacity], other: SpecificPower
    ) -> Uncertain[HeatingRate]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[SpecificPower], other: SpecificPower
    ) -> Uncertain[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Velocity], other: SpecificPower
    ) -> Uncertain[Acceleration]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[VelocitySquared], other: SpecificPower
    ) -> Uncertain[Frequency]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Voltage], other: SpecificPower
    ) -> Uncertain[SpecificCurrent]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[DynamicViscosity], other: Stress
    ) -> Uncertain[Frequency]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Frequency], other: Stress
    ) -> Uncertain[DynamicViscosity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Proportion], other: Stress
    ) -> Uncertain[Stress]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Stress], other: Stress
    ) -> Uncertain[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[ActivityConcentration], other: SurfaceActivity
    ) -> Uncertain[Length]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Frequency], other: SurfaceActivity
    ) -> Uncertain[ReciprocalArea]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Length], other: SurfaceActivity
    ) -> Uncertain[ActivityConcentration]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Proportion], other: SurfaceActivity
    ) -> Uncertain[SurfaceActivity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[ReciprocalArea], other: SurfaceActivity
    ) -> Uncertain[Frequency]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[SurfaceActivity], other: SurfaceActivity
    ) -> Uncertain[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Charge], other: SurfaceChargeDensity
    ) -> Uncertain[ReciprocalArea]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Conductance], other: SurfaceChargeDensity
    ) -> Uncertain[MagneticFluxDensity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[CurrentDensity], other: SurfaceChargeDensity
    ) -> Uncertain[Time]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[ElectricFieldStrength], other: SurfaceChargeDensity
    ) -> Uncertain[Permittivity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Length], other: SurfaceChargeDensity
    ) -> Uncertain[VolumeChargeDensity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[MagneticFluxDensity], other: SurfaceChargeDensity
    ) -> Uncertain[Conductance]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Permittivity], other: SurfaceChargeDensity
    ) -> Uncertain[ElectricFieldStrength]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Proportion], other: SurfaceChargeDensity
    ) -> Uncertain[SurfaceChargeDensity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[ReciprocalArea], other: SurfaceChargeDensity
    ) -> Uncertain[Charge]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[SurfaceChargeDensity], other: SurfaceChargeDensity
    ) -> Uncertain[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Time], other: SurfaceChargeDensity
    ) -> Uncertain[CurrentDensity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[VolumeChargeDensity], other: SurfaceChargeDensity
    ) -> Uncertain[Length]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Capacitance], other: SurfaceTension
    ) -> Uncertain[ElectricFieldStrengthSquared]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Current], other: SurfaceTension
    ) -> Uncertain[MagneticFluxDensity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[CurrentDensity], other: SurfaceTension
    ) -> Uncertain[MagneticFlux]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[DynamicViscosity], other: SurfaceTension
    ) -> Uncertain[Velocity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[ElectricFieldStrength], other: SurfaceTension
    ) -> Uncertain[LinearChargeDensity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[ElectricFieldStrengthSquared], other: SurfaceTension
    ) -> Uncertain[Capacitance]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Energy], other: SurfaceTension
    ) -> Uncertain[ReciprocalArea]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[EnergyDensity], other: SurfaceTension
    ) -> Uncertain[Length]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Frequency], other: SurfaceTension
    ) -> Uncertain[MassFlowRate]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[FrequencySquared], other: SurfaceTension
    ) -> Uncertain[Mass]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[HeatFlux], other: SurfaceTension
    ) -> Uncertain[Time]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Length], other: SurfaceTension
    ) -> Uncertain[Pressure]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[LinearChargeDensity], other: SurfaceTension
    ) -> Uncertain[ElectricFieldStrength]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[MagneticFlux], other: SurfaceTension
    ) -> Uncertain[CurrentDensity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[MagneticFluxDensity], other: SurfaceTension
    ) -> Uncertain[Current]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Mass], other: SurfaceTension
    ) -> Uncertain[FrequencySquared]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[MassFlowRate], other: SurfaceTension
    ) -> Uncertain[Frequency]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Pressure], other: SurfaceTension
    ) -> Uncertain[Length]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Proportion], other: SurfaceTension
    ) -> Uncertain[SurfaceTension]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[ReciprocalArea], other: SurfaceTension
    ) -> Uncertain[Energy]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[SurfaceChargeDensity], other: SurfaceTension
    ) -> Uncertain[Voltage]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[SurfaceTension], other: SurfaceTension
    ) -> Uncertain[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Time], other: SurfaceTension
    ) -> Uncertain[HeatFlux]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Velocity], other: SurfaceTension
    ) -> Uncertain[DynamicViscosity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Voltage], other: SurfaceTension
    ) -> Uncertain[SurfaceChargeDensity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[HeatingRate], other: TemperatureDelta
    ) -> Uncertain[Time]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Length], other: TemperatureDelta
    ) -> Uncertain[TemperatureGradient]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Power], other: TemperatureDelta
    ) -> Uncertain[ThermalResistance]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Proportion], other: TemperatureDelta
    ) -> Uncertain[TemperatureDelta]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[TemperatureDelta], other: TemperatureDelta
    ) -> Uncertain[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[TemperatureGradient], other: TemperatureDelta
    ) -> Uncertain[Length]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[ThermalResistance], other: TemperatureDelta
    ) -> Uncertain[Power]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Time], other: TemperatureDelta
    ) -> Uncertain[HeatingRate]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[LengthTemperature], other: TemperatureGradient
    ) -> Uncertain[ReciprocalArea]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Proportion], other: TemperatureGradient
    ) -> Uncertain[TemperatureGradient]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[ReciprocalArea], other: TemperatureGradient
    ) -> Uncertain[LengthTemperature]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[TemperatureGradient], other: TemperatureGradient
    ) -> Uncertain[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Frequency], other: ThermalConductance
    ) -> Uncertain[HeatCapacity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[HeatCapacity], other: ThermalConductance
    ) -> Uncertain[Frequency]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Length], other: ThermalConductance
    ) -> Uncertain[ThermalConductivity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[MassFlowRate], other: ThermalConductance
    ) -> Uncertain[SpecificHeatCapacity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[MolarFlowRate], other: ThermalConductance
    ) -> Uncertain[MolarHeatCapacity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[MolarHeatCapacity], other: ThermalConductance
    ) -> Uncertain[MolarFlowRate]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Power], other: ThermalConductance
    ) -> Uncertain[ReciprocalTemperature]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Proportion], other: ThermalConductance
    ) -> Uncertain[ThermalConductance]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[ReciprocalTemperature], other: ThermalConductance
    ) -> Uncertain[Power]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[SpecificHeatCapacity], other: ThermalConductance
    ) -> Uncertain[MassFlowRate]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[ThermalConductance], other: ThermalConductance
    ) -> Uncertain[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[ThermalConductivity], other: ThermalConductance
    ) -> Uncertain[Length]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[DynamicViscosity], other: ThermalConductivity
    ) -> Uncertain[SpecificHeatCapacity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Proportion], other: ThermalConductivity
    ) -> Uncertain[ThermalConductivity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[SpecificHeatCapacity], other: ThermalConductivity
    ) -> Uncertain[DynamicViscosity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[ThermalConductivity], other: ThermalConductivity
    ) -> Uncertain[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Proportion], other: ThermalResistance
    ) -> Uncertain[ThermalResistance]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[ThermalResistance], other: ThermalResistance
    ) -> Uncertain[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Capacitance], other: Time
    ) -> Uncertain[Resistance]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Conductance], other: Time
    ) -> Uncertain[Inductance]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[ElectricalResistivity], other: Time
    ) -> Uncertain[Permittivity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Frequency], other: Time
    ) -> Uncertain[TimeSquared]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[FrequencySquared], other: Time
    ) -> Uncertain[TimeCubed]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[HeatCapacity], other: Time
    ) -> Uncertain[ThermalResistance]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Inductance], other: Time
    ) -> Uncertain[Conductance]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Permittivity], other: Time
    ) -> Uncertain[ElectricalResistivity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Proportion], other: Time
    ) -> Uncertain[Time]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Resistance], other: Time
    ) -> Uncertain[Capacitance]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[ThermalResistance], other: Time
    ) -> Uncertain[HeatCapacity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Time], other: Time
    ) -> Uncertain[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[TimeCubed], other: Time
    ) -> Uncertain[FrequencySquared]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[TimeSquared], other: Time
    ) -> Uncertain[Frequency]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Frequency], other: TimeCubed
    ) -> Uncertain[TimeFourthPower]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Proportion], other: TimeCubed
    ) -> Uncertain[TimeCubed]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Time], other: TimeCubed
    ) -> Uncertain[TimeSquared]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[TimeCubed], other: TimeCubed
    ) -> Uncertain[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[TimeFourthPower], other: TimeCubed
    ) -> Uncertain[Frequency]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[TimeSquared], other: TimeCubed
    ) -> Uncertain[Time]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Proportion], other: TimeFourthPower
    ) -> Uncertain[TimeFourthPower]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Time], other: TimeFourthPower
    ) -> Uncertain[TimeCubed]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[TimeCubed], other: TimeFourthPower
    ) -> Uncertain[Time]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[TimeFourthPower], other: TimeFourthPower
    ) -> Uncertain[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[TimeSquared], other: TimeFourthPower
    ) -> Uncertain[TimeSquared]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Capacitance], other: TimeSquared
    ) -> Uncertain[Inductance]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Frequency], other: TimeSquared
    ) -> Uncertain[TimeCubed]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[FrequencySquared], other: TimeSquared
    ) -> Uncertain[TimeFourthPower]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Inductance], other: TimeSquared
    ) -> Uncertain[Capacitance]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Proportion], other: TimeSquared
    ) -> Uncertain[TimeSquared]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Time], other: TimeSquared
    ) -> Uncertain[Time]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[TimeCubed], other: TimeSquared
    ) -> Uncertain[Frequency]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[TimeFourthPower], other: TimeSquared
    ) -> Uncertain[FrequencySquared]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[TimeSquared], other: TimeSquared
    ) -> Uncertain[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[AngularAcceleration], other: Torque
    ) -> Uncertain[MomentOfInertia]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[AngularMomentum], other: Torque
    ) -> Uncertain[Frequency]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Force], other: Torque
    ) -> Uncertain[Length]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Frequency], other: Torque
    ) -> Uncertain[AngularMomentum]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Length], other: Torque
    ) -> Uncertain[Force]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[MomentOfInertia], other: Torque
    ) -> Uncertain[AngularAcceleration]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Proportion], other: Torque
    ) -> Uncertain[Torque]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Torque], other: Torque
    ) -> Uncertain[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Acceleration], other: Velocity
    ) -> Uncertain[Time]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[AngularVelocity], other: Velocity
    ) -> Uncertain[Length]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[FirstMomentOfMass], other: Velocity
    ) -> Uncertain[SpecificActivity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Frequency], other: Velocity
    ) -> Uncertain[Length]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Jerk], other: Velocity
    ) -> Uncertain[TimeSquared]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Length], other: Velocity
    ) -> Uncertain[Frequency]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Proportion], other: Velocity
    ) -> Uncertain[Velocity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[ReciprocalArea], other: Velocity
    ) -> Uncertain[VolumetricFlowRate]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Snap], other: Velocity
    ) -> Uncertain[TimeCubed]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[SpecificActivity], other: Velocity
    ) -> Uncertain[FirstMomentOfMass]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[SurfaceActivity], other: Velocity
    ) -> Uncertain[Volume]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Time], other: Velocity
    ) -> Uncertain[Acceleration]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[TimeCubed], other: Velocity
    ) -> Uncertain[Snap]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[TimeSquared], other: Velocity
    ) -> Uncertain[Jerk]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Velocity], other: Velocity
    ) -> Uncertain[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Volume], other: Velocity
    ) -> Uncertain[SurfaceActivity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[VolumetricFlowRate], other: Velocity
    ) -> Uncertain[ReciprocalArea]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Acceleration], other: VelocitySquared
    ) -> Uncertain[Length]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Area], other: VelocitySquared
    ) -> Uncertain[FrequencySquared]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Frequency], other: VelocitySquared
    ) -> Uncertain[KinematicViscosity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[FrequencySquared], other: VelocitySquared
    ) -> Uncertain[Area]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[KinematicViscosity], other: VelocitySquared
    ) -> Uncertain[Frequency]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Length], other: VelocitySquared
    ) -> Uncertain[Acceleration]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[MagneticFlux], other: VelocitySquared
    ) -> Uncertain[SpecificCurrent]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Molality], other: VelocitySquared
    ) -> Uncertain[MolarEnergy]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[MolarEnergy], other: VelocitySquared
    ) -> Uncertain[Molality]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Proportion], other: VelocitySquared
    ) -> Uncertain[VelocitySquared]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[SpecificCharge], other: VelocitySquared
    ) -> Uncertain[Voltage]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[SpecificCurrent], other: VelocitySquared
    ) -> Uncertain[MagneticFlux]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[SpecificEnergy], other: VelocitySquared
    ) -> Uncertain[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[SpecificHeatCapacity], other: VelocitySquared
    ) -> Uncertain[TemperatureDelta]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[SpecificPower], other: VelocitySquared
    ) -> Uncertain[Time]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[TemperatureDelta], other: VelocitySquared
    ) -> Uncertain[SpecificHeatCapacity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Time], other: VelocitySquared
    ) -> Uncertain[SpecificPower]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Velocity], other: VelocitySquared
    ) -> Uncertain[Velocity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[VelocitySquared], other: VelocitySquared
    ) -> Uncertain[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Voltage], other: VelocitySquared
    ) -> Uncertain[SpecificCharge]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Current], other: Voltage
    ) -> Uncertain[Resistance]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[ElectricFieldStrength], other: Voltage
    ) -> Uncertain[Length]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[ElectricalResistivity], other: Voltage
    ) -> Uncertain[MagneticFieldStrength]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Frequency], other: Voltage
    ) -> Uncertain[MagneticFlux]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[KinematicViscosity], other: Voltage
    ) -> Uncertain[MagneticFluxDensity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Length], other: Voltage
    ) -> Uncertain[ElectricFieldStrength]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[MagneticFieldStrength], other: Voltage
    ) -> Uncertain[ElectricalResistivity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[MagneticFlux], other: Voltage
    ) -> Uncertain[Frequency]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[MagneticFluxDensity], other: Voltage
    ) -> Uncertain[KinematicViscosity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Proportion], other: Voltage
    ) -> Uncertain[Voltage]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Resistance], other: Voltage
    ) -> Uncertain[Current]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Voltage], other: Voltage
    ) -> Uncertain[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Area], other: VoltageSquared
    ) -> Uncertain[ElectricFieldStrengthSquared]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[ElectricFieldStrengthSquared], other: VoltageSquared
    ) -> Uncertain[Area]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Power], other: VoltageSquared
    ) -> Uncertain[Resistance]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Proportion], other: VoltageSquared
    ) -> Uncertain[VoltageSquared]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Resistance], other: VoltageSquared
    ) -> Uncertain[Power]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Voltage], other: VoltageSquared
    ) -> Uncertain[Voltage]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[VoltageSquared], other: VoltageSquared
    ) -> Uncertain[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[AmountOfSubstance], other: Volume
    ) -> Uncertain[MolarVolume]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Area], other: Volume
    ) -> Uncertain[Length]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[FuelConsumption], other: Volume
    ) -> Uncertain[Length]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Length], other: Volume
    ) -> Uncertain[Area]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[MolarVolume], other: Volume
    ) -> Uncertain[AmountOfSubstance]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Proportion], other: Volume
    ) -> Uncertain[Volume]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Time], other: Volume
    ) -> Uncertain[VolumetricFlowRate]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Volume], other: Volume
    ) -> Uncertain[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[VolumetricFlowRate], other: Volume
    ) -> Uncertain[Time]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Density], other: VolumeChargeDensity
    ) -> Uncertain[SpecificCharge]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[ElectricalConductivity], other: VolumeChargeDensity
    ) -> Uncertain[MagneticFluxDensity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[LinearChargeDensity], other: VolumeChargeDensity
    ) -> Uncertain[ReciprocalArea]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[MagneticFluxDensity], other: VolumeChargeDensity
    ) -> Uncertain[ElectricalConductivity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[MolarCharge], other: VolumeChargeDensity
    ) -> Uncertain[MolarConcentration]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[MolarConcentration], other: VolumeChargeDensity
    ) -> Uncertain[MolarCharge]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Proportion], other: VolumeChargeDensity
    ) -> Uncertain[VolumeChargeDensity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[ReciprocalArea], other: VolumeChargeDensity
    ) -> Uncertain[LinearChargeDensity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[SpecificCharge], other: VolumeChargeDensity
    ) -> Uncertain[Density]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[VolumeChargeDensity], other: VolumeChargeDensity
    ) -> Uncertain[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Area], other: VolumetricFlowRate
    ) -> Uncertain[Velocity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Frequency], other: VolumetricFlowRate
    ) -> Uncertain[Volume]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[KinematicViscosity], other: VolumetricFlowRate
    ) -> Uncertain[Length]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Length], other: VolumetricFlowRate
    ) -> Uncertain[KinematicViscosity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[MolarFlowRate], other: VolumetricFlowRate
    ) -> Uncertain[MolarVolume]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[MolarVolume], other: VolumetricFlowRate
    ) -> Uncertain[MolarFlowRate]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Proportion], other: VolumetricFlowRate
    ) -> Uncertain[VolumetricFlowRate]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Velocity], other: VolumetricFlowRate
    ) -> Uncertain[Area]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Volume], other: VolumetricFlowRate
    ) -> Uncertain[Frequency]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[VolumetricFlowRate], other: VolumetricFlowRate
    ) -> Uncertain[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[AmountOfSubstance], other: Numeric
    ) -> Uncertain[EntitiesPerAmount]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Area], other: Numeric
    ) -> Uncertain[ReciprocalArea]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Conductance], other: Numeric
    ) -> Uncertain[Resistance]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[ElectricalConductivity], other: Numeric
    ) -> Uncertain[ElectricalResistivity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[ElectricalResistivity], other: Numeric
    ) -> Uncertain[ElectricalConductivity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[EntitiesPerAmount], other: Numeric
    ) -> Uncertain[AmountOfSubstance]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Frequency], other: Numeric
    ) -> Uncertain[Time]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[FrequencySquared], other: Numeric
    ) -> Uncertain[TimeSquared]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[FuelConsumption], other: Numeric
    ) -> Uncertain[FuelEconomy]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[FuelEconomy], other: Numeric
    ) -> Uncertain[FuelConsumption]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Molality], other: Numeric
    ) -> Uncertain[MolarMass]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[MolarConcentration], other: Numeric
    ) -> Uncertain[MolarVolume]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[MolarMass], other: Numeric
    ) -> Uncertain[Molality]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[MolarVolume], other: Numeric
    ) -> Uncertain[MolarConcentration]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[ReciprocalArea], other: Numeric
    ) -> Uncertain[Area]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[ReciprocalTemperature], other: Numeric
    ) -> Uncertain[TemperatureDelta]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Resistance], other: Numeric
    ) -> Uncertain[Conductance]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[SampleRate], other: Numeric
    ) -> Uncertain[SamplingPeriod]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[SamplingPeriod], other: Numeric
    ) -> Uncertain[SampleRate]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[TemperatureDelta], other: Numeric
    ) -> Uncertain[ReciprocalTemperature]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[ThermalConductance], other: Numeric
    ) -> Uncertain[ThermalResistance]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[ThermalResistance], other: Numeric
    ) -> Uncertain[ThermalConductance]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[Time], other: Numeric
    ) -> Uncertain[Frequency]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[TimeSquared], other: Numeric
    ) -> Uncertain[FrequencySquared]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[LinearQuantity], other: LinearQuantity | Numeric
    ) -> Uncertain[LinearQuantity]: ...
    def __rtruediv__(self, other: Any) -> Any:
        return self._operate("__rtruediv__", other)

    @overload
    def __pow__(
        self: _UncertainOperators[AbsorbedDose], exponent: Literal[0]
    ) -> Uncertain[Proportion]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[AbsorbedDose], exponent: Literal[1]
    ) -> Uncertain[AbsorbedDose]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[AbsorbedDose], exponent: int
    ) -> Uncertain[LinearQuantity]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[AbsorbedDoseRate], exponent: Literal[0]
    ) -> Uncertain[Proportion]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[AbsorbedDoseRate], exponent: Literal[1]
    ) -> Uncertain[AbsorbedDoseRate]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[AbsorbedDoseRate], exponent: int
    ) -> Uncertain[LinearQuantity]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[Acceleration], exponent: Literal[0]
    ) -> Uncertain[Proportion]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[Acceleration], exponent: Literal[1]
    ) -> Uncertain[Acceleration]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[Acceleration], exponent: int
    ) -> Uncertain[LinearQuantity]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[Activity], exponent: Literal[0]
    ) -> Uncertain[Proportion]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[Activity], exponent: Literal[1]
    ) -> Uncertain[Activity]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[Activity], exponent: int
    ) -> Uncertain[LinearQuantity]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[ActivityConcentration], exponent: Literal[0]
    ) -> Uncertain[Proportion]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[ActivityConcentration], exponent: Literal[1]
    ) -> Uncertain[ActivityConcentration]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[ActivityConcentration], exponent: int
    ) -> Uncertain[LinearQuantity]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[AmountOfSubstance], exponent: Literal[-1]
    ) -> Uncertain[EntitiesPerAmount]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[AmountOfSubstance], exponent: Literal[0]
    ) -> Uncertain[Proportion]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[AmountOfSubstance], exponent: Literal[1]
    ) -> Uncertain[AmountOfSubstance]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[AmountOfSubstance], exponent: int
    ) -> Uncertain[LinearQuantity]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[AngularAcceleration], exponent: Literal[0]
    ) -> Uncertain[Proportion]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[AngularAcceleration], exponent: Literal[1]
    ) -> Uncertain[AngularAcceleration]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[AngularAcceleration], exponent: int
    ) -> Uncertain[LinearQuantity]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[AngularDisplacement], exponent: Literal[0]
    ) -> Uncertain[Proportion]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[AngularDisplacement], exponent: Literal[1]
    ) -> Uncertain[AngularDisplacement]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[AngularDisplacement], exponent: int
    ) -> Uncertain[LinearQuantity]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[AngularJerk], exponent: Literal[0]
    ) -> Uncertain[Proportion]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[AngularJerk], exponent: Literal[1]
    ) -> Uncertain[AngularJerk]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[AngularJerk], exponent: int
    ) -> Uncertain[LinearQuantity]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[AngularMomentum], exponent: Literal[0]
    ) -> Uncertain[Proportion]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[AngularMomentum], exponent: Literal[1]
    ) -> Uncertain[AngularMomentum]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[AngularMomentum], exponent: int
    ) -> Uncertain[LinearQuantity]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[AngularVelocity], exponent: Literal[0]
    ) -> Uncertain[Proportion]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[AngularVelocity], exponent: Literal[1]
    ) -> Uncertain[AngularVelocity]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[AngularVelocity], exponent: Literal[2]
    ) -> Uncertain[AngularVelocitySquared]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[AngularVelocity], exponent: int
    ) -> Uncertain[LinearQuantity]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[AngularVelocitySquared], exponent: Literal[0]
    ) -> Uncertain[Proportion]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[AngularVelocitySquared], exponent: Literal[1]
    ) -> Uncertain[AngularVelocitySquared]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[AngularVelocitySquared], exponent: int
    ) -> Uncertain[LinearQuantity]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[ApparentPower], exponent: Literal[0]
    ) -> Uncertain[Proportion]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[ApparentPower], exponent: Literal[1]
    ) -> Uncertain[ApparentPower]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[ApparentPower], exponent: int
    ) -> Uncertain[LinearQuantity]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[Area], exponent: Literal[-1]
    ) -> Uncertain[ReciprocalArea]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[Area], exponent: Literal[0]
    ) -> Uncertain[Proportion]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[Area], exponent: Literal[1]
    ) -> Uncertain[Area]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[Area], exponent: int
    ) -> Uncertain[LinearQuantity]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[BaudRate], exponent: Literal[0]
    ) -> Uncertain[Proportion]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[BaudRate], exponent: Literal[1]
    ) -> Uncertain[BaudRate]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[BaudRate], exponent: int
    ) -> Uncertain[LinearQuantity]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[Capacitance], exponent: Literal[0]
    ) -> Uncertain[Proportion]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[Capacitance], exponent: Literal[1]
    ) -> Uncertain[Capacitance]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[Capacitance], exponent: int
    ) -> Uncertain[LinearQuantity]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[CatalyticActivity], exponent: Literal[0]
    ) -> Uncertain[Proportion]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[CatalyticActivity], exponent: Literal[1]
    ) -> Uncertain[CatalyticActivity]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[CatalyticActivity], exponent: int
    ) -> Uncertain[LinearQuantity]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[Charge], exponent: Literal[0]
    ) -> Uncertain[Proportion]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[Charge], exponent: Literal[1]
    ) -> Uncertain[Charge]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[Charge], exponent: int
    ) -> Uncertain[LinearQuantity]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[Conductance], exponent: Literal[-1]
    ) -> Uncertain[Resistance]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[Conductance], exponent: Literal[0]
    ) -> Uncertain[Proportion]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[Conductance], exponent: Literal[1]
    ) -> Uncertain[Conductance]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[Conductance], exponent: int
    ) -> Uncertain[LinearQuantity]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[Current], exponent: Literal[0]
    ) -> Uncertain[Proportion]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[Current], exponent: Literal[1]
    ) -> Uncertain[Current]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[Current], exponent: Literal[2]
    ) -> Uncertain[CurrentSquared]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[Current], exponent: int
    ) -> Uncertain[LinearQuantity]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[CurrentDensity], exponent: Literal[0]
    ) -> Uncertain[Proportion]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[CurrentDensity], exponent: Literal[1]
    ) -> Uncertain[CurrentDensity]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[CurrentDensity], exponent: int
    ) -> Uncertain[LinearQuantity]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[CurrentSquared], exponent: Literal[0]
    ) -> Uncertain[Proportion]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[CurrentSquared], exponent: Literal[1]
    ) -> Uncertain[CurrentSquared]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[CurrentSquared], exponent: int
    ) -> Uncertain[LinearQuantity]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[Data], exponent: Literal[0]
    ) -> Uncertain[Proportion]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[Data], exponent: Literal[1]
    ) -> Uncertain[Data]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[Data], exponent: int
    ) -> Uncertain[LinearQuantity]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[DataRate], exponent: Literal[0]
    ) -> Uncertain[Proportion]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[DataRate], exponent: Literal[1]
    ) -> Uncertain[DataRate]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[DataRate], exponent: int
    ) -> Uncertain[LinearQuantity]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[Density], exponent: Literal[0]
    ) -> Uncertain[Proportion]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[Density], exponent: Literal[1]
    ) -> Uncertain[Density]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[Density], exponent: int
    ) -> Uncertain[LinearQuantity]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[DynamicViscosity], exponent: Literal[0]
    ) -> Uncertain[Proportion]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[DynamicViscosity], exponent: Literal[1]
    ) -> Uncertain[DynamicViscosity]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[DynamicViscosity], exponent: int
    ) -> Uncertain[LinearQuantity]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[ElectricFieldStrength], exponent: Literal[0]
    ) -> Uncertain[Proportion]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[ElectricFieldStrength], exponent: Literal[1]
    ) -> Uncertain[ElectricFieldStrength]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[ElectricFieldStrength], exponent: Literal[2]
    ) -> Uncertain[ElectricFieldStrengthSquared]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[ElectricFieldStrength], exponent: int
    ) -> Uncertain[LinearQuantity]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[ElectricFieldStrengthSquared], exponent: Literal[0]
    ) -> Uncertain[Proportion]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[ElectricFieldStrengthSquared], exponent: Literal[1]
    ) -> Uncertain[ElectricFieldStrengthSquared]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[ElectricFieldStrengthSquared], exponent: int
    ) -> Uncertain[LinearQuantity]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[ElectricFluxDensity], exponent: Literal[0]
    ) -> Uncertain[Proportion]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[ElectricFluxDensity], exponent: Literal[1]
    ) -> Uncertain[ElectricFluxDensity]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[ElectricFluxDensity], exponent: int
    ) -> Uncertain[LinearQuantity]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[ElectricalConductivity], exponent: Literal[-1]
    ) -> Uncertain[ElectricalResistivity]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[ElectricalConductivity], exponent: Literal[0]
    ) -> Uncertain[Proportion]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[ElectricalConductivity], exponent: Literal[1]
    ) -> Uncertain[ElectricalConductivity]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[ElectricalConductivity], exponent: int
    ) -> Uncertain[LinearQuantity]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[ElectricalResistivity], exponent: Literal[-1]
    ) -> Uncertain[ElectricalConductivity]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[ElectricalResistivity], exponent: Literal[0]
    ) -> Uncertain[Proportion]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[ElectricalResistivity], exponent: Literal[1]
    ) -> Uncertain[ElectricalResistivity]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[ElectricalResistivity], exponent: int
    ) -> Uncertain[LinearQuantity]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[Energy], exponent: Literal[0]
    ) -> Uncertain[Proportion]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[Energy], exponent: Literal[1]
    ) -> Uncertain[Energy]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[Energy], exponent: int
    ) -> Uncertain[LinearQuantity]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[EnergyDensity], exponent: Literal[0]
    ) -> Uncertain[Proportion]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[EnergyDensity], exponent: Literal[1]
    ) -> Uncertain[EnergyDensity]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[EnergyDensity], exponent: int
    ) -> Uncertain[LinearQuantity]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[EntitiesPerAmount], exponent: Literal[-1]
    ) -> Uncertain[AmountOfSubstance]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[EntitiesPerAmount], exponent: Literal[0]
    ) -> Uncertain[Proportion]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[EntitiesPerAmount], exponent: Literal[1]
    ) -> Uncertain[EntitiesPerAmount]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[EntitiesPerAmount], exponent: int
    ) -> Uncertain[LinearQuantity]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[Entropy], exponent: Literal[0]
    ) -> Uncertain[Proportion]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[Entropy], exponent: Literal[1]
    ) -> Uncertain[Entropy]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[Entropy], exponent: int
    ) -> Uncertain[LinearQuantity]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[EquivalentDose], exponent: Literal[0]
    ) -> Uncertain[Proportion]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[EquivalentDose], exponent: Literal[1]
    ) -> Uncertain[EquivalentDose]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[EquivalentDose], exponent: int
    ) -> Uncertain[LinearQuantity]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[EquivalentDoseRate], exponent: Literal[0]
    ) -> Uncertain[Proportion]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[EquivalentDoseRate], exponent: Literal[1]
    ) -> Uncertain[EquivalentDoseRate]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[EquivalentDoseRate], exponent: int
    ) -> Uncertain[LinearQuantity]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[Exposure], exponent: Literal[0]
    ) -> Uncertain[Proportion]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[Exposure], exponent: Literal[1]
    ) -> Uncertain[Exposure]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[Exposure], exponent: int
    ) -> Uncertain[LinearQuantity]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[ExposureRate], exponent: Literal[0]
    ) -> Uncertain[Proportion]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[ExposureRate], exponent: Literal[1]
    ) -> Uncertain[ExposureRate]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[ExposureRate], exponent: int
    ) -> Uncertain[LinearQuantity]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[FirstMomentOfMass], exponent: Literal[0]
    ) -> Uncertain[Proportion]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[FirstMomentOfMass], exponent: Literal[1]
    ) -> Uncertain[FirstMomentOfMass]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[FirstMomentOfMass], exponent: int
    ) -> Uncertain[LinearQuantity]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[Fluence], exponent: Literal[0]
    ) -> Uncertain[Proportion]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[Fluence], exponent: Literal[1]
    ) -> Uncertain[Fluence]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[Fluence], exponent: int
    ) -> Uncertain[LinearQuantity]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[Force], exponent: Literal[0]
    ) -> Uncertain[Proportion]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[Force], exponent: Literal[1]
    ) -> Uncertain[Force]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[Force], exponent: int
    ) -> Uncertain[LinearQuantity]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[Frequency], exponent: Literal[-1]
    ) -> Uncertain[Time]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[Frequency], exponent: Literal[0]
    ) -> Uncertain[Proportion]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[Frequency], exponent: Literal[1]
    ) -> Uncertain[Frequency]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[Frequency], exponent: Literal[2]
    ) -> Uncertain[FrequencySquared]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[Frequency], exponent: int
    ) -> Uncertain[LinearQuantity]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[FrequencyDrift], exponent: Literal[0]
    ) -> Uncertain[Proportion]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[FrequencyDrift], exponent: Literal[1]
    ) -> Uncertain[FrequencyDrift]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[FrequencyDrift], exponent: int
    ) -> Uncertain[LinearQuantity]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[FrequencySquared], exponent: Literal[-1]
    ) -> Uncertain[TimeSquared]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[FrequencySquared], exponent: Literal[0]
    ) -> Uncertain[Proportion]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[FrequencySquared], exponent: Literal[1]
    ) -> Uncertain[FrequencySquared]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[FrequencySquared], exponent: int
    ) -> Uncertain[LinearQuantity]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[FuelConsumption], exponent: Literal[-1]
    ) -> Uncertain[FuelEconomy]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[FuelConsumption], exponent: Literal[0]
    ) -> Uncertain[Proportion]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[FuelConsumption], exponent: Literal[1]
    ) -> Uncertain[FuelConsumption]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[FuelConsumption], exponent: int
    ) -> Uncertain[LinearQuantity]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[FuelEconomy], exponent: Literal[-1]
    ) -> Uncertain[FuelConsumption]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[FuelEconomy], exponent: Literal[0]
    ) -> Uncertain[Proportion]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[FuelEconomy], exponent: Literal[1]
    ) -> Uncertain[FuelEconomy]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[FuelEconomy], exponent: int
    ) -> Uncertain[LinearQuantity]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[HeatCapacity], exponent: Literal[0]
    ) -> Uncertain[Proportion]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[HeatCapacity], exponent: Literal[1]
    ) -> Uncertain[HeatCapacity]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[HeatCapacity], exponent: int
    ) -> Uncertain[LinearQuantity]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[HeatFlux], exponent: Literal[0]
    ) -> Uncertain[Proportion]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[HeatFlux], exponent: Literal[1]
    ) -> Uncertain[HeatFlux]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[HeatFlux], exponent: int
    ) -> Uncertain[LinearQuantity]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[HeatingRate], exponent: Literal[0]
    ) -> Uncertain[Proportion]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[HeatingRate], exponent: Literal[1]
    ) -> Uncertain[HeatingRate]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[HeatingRate], exponent: int
    ) -> Uncertain[LinearQuantity]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[Illuminance], exponent: Literal[0]
    ) -> Uncertain[Proportion]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[Illuminance], exponent: Literal[1]
    ) -> Uncertain[Illuminance]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[Illuminance], exponent: int
    ) -> Uncertain[LinearQuantity]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[Impedance], exponent: Literal[0]
    ) -> Uncertain[Proportion]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[Impedance], exponent: Literal[1]
    ) -> Uncertain[Impedance]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[Impedance], exponent: int
    ) -> Uncertain[LinearQuantity]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[Impulse], exponent: Literal[0]
    ) -> Uncertain[Proportion]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[Impulse], exponent: Literal[1]
    ) -> Uncertain[Impulse]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[Impulse], exponent: int
    ) -> Uncertain[LinearQuantity]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[Inductance], exponent: Literal[0]
    ) -> Uncertain[Proportion]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[Inductance], exponent: Literal[1]
    ) -> Uncertain[Inductance]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[Inductance], exponent: int
    ) -> Uncertain[LinearQuantity]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[Jerk], exponent: Literal[0]
    ) -> Uncertain[Proportion]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[Jerk], exponent: Literal[1]
    ) -> Uncertain[Jerk]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[Jerk], exponent: int
    ) -> Uncertain[LinearQuantity]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[KinematicViscosity], exponent: Literal[0]
    ) -> Uncertain[Proportion]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[KinematicViscosity], exponent: Literal[1]
    ) -> Uncertain[KinematicViscosity]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[KinematicViscosity], exponent: int
    ) -> Uncertain[LinearQuantity]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[Length], exponent: Literal[0]
    ) -> Uncertain[Proportion]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[Length], exponent: Literal[1]
    ) -> Uncertain[Length]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[Length], exponent: Literal[2]
    ) -> Uncertain[Area]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[Length], exponent: Literal[3]
    ) -> Uncertain[Volume]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[Length], exponent: int
    ) -> Uncertain[LinearQuantity]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[LengthTemperature], exponent: Literal[0]
    ) -> Uncertain[Proportion]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[LengthTemperature], exponent: Literal[1]
    ) -> Uncertain[LengthTemperature]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[LengthTemperature], exponent: int
    ) -> Uncertain[LinearQuantity]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[LinearChargeDensity], exponent: Literal[0]
    ) -> Uncertain[Proportion]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[LinearChargeDensity], exponent: Literal[1]
    ) -> Uncertain[LinearChargeDensity]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[LinearChargeDensity], exponent: int
    ) -> Uncertain[LinearQuantity]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[Luminance], exponent: Literal[0]
    ) -> Uncertain[Proportion]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[Luminance], exponent: Literal[1]
    ) -> Uncertain[Luminance]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[Luminance], exponent: int
    ) -> Uncertain[LinearQuantity]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[LuminousEfficacy], exponent: Literal[0]
    ) -> Uncertain[Proportion]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[LuminousEfficacy], exponent: Literal[1]
    ) -> Uncertain[LuminousEfficacy]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[LuminousEfficacy], exponent: int
    ) -> Uncertain[LinearQuantity]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[LuminousEnergy], exponent: Literal[0]
    ) -> Uncertain[Proportion]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[LuminousEnergy], exponent: Literal[1]
    ) -> Uncertain[LuminousEnergy]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[LuminousEnergy], exponent: int
    ) -> Uncertain[LinearQuantity]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[LuminousExposure], exponent: Literal[0]
    ) -> Uncertain[Proportion]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[LuminousExposure], exponent: Literal[1]
    ) -> Uncertain[LuminousExposure]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[LuminousExposure], exponent: int
    ) -> Uncertain[LinearQuantity]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[LuminousFlux], exponent: Literal[0]
    ) -> Uncertain[Proportion]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[LuminousFlux], exponent: Literal[1]
    ) -> Uncertain[LuminousFlux]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[LuminousFlux], exponent: int
    ) -> Uncertain[LinearQuantity]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[LuminousIntensity], exponent: Literal[0]
    ) -> Uncertain[Proportion]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[LuminousIntensity], exponent: Literal[1]
    ) -> Uncertain[LuminousIntensity]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[LuminousIntensity], exponent: int
    ) -> Uncertain[LinearQuantity]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[MagneticFieldStrength], exponent: Literal[0]
    ) -> Uncertain[Proportion]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[MagneticFieldStrength], exponent: Literal[1]
    ) -> Uncertain[MagneticFieldStrength]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[MagneticFieldStrength], exponent: int
    ) -> Uncertain[LinearQuantity]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[MagneticFlux], exponent: Literal[0]
    ) -> Uncertain[Proportion]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[MagneticFlux], exponent: Literal[1]
    ) -> Uncertain[MagneticFlux]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[MagneticFlux], exponent: int
    ) -> Uncertain[LinearQuantity]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[MagneticFluxDensity], exponent: Literal[0]
    ) -> Uncertain[Proportion]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[MagneticFluxDensity], exponent: Literal[1]
    ) -> Uncertain[MagneticFluxDensity]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[MagneticFluxDensity], exponent: int
    ) -> Uncertain[LinearQuantity]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[Magnetization], exponent: Literal[0]
    ) -> Uncertain[Proportion]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[Magnetization], exponent: Literal[1]
    ) -> Uncertain[Magnetization]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[Magnetization], exponent: int
    ) -> Uncertain[LinearQuantity]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[Mass], exponent: Literal[0]
    ) -> Uncertain[Proportion]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[Mass], exponent: Literal[1]
    ) -> Uncertain[Mass]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[Mass], exponent: int
    ) -> Uncertain[LinearQuantity]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[MassFlowRate], exponent: Literal[0]
    ) -> Uncertain[Proportion]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[MassFlowRate], exponent: Literal[1]
    ) -> Uncertain[MassFlowRate]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[MassFlowRate], exponent: int
    ) -> Uncertain[LinearQuantity]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[Molality], exponent: Literal[-1]
    ) -> Uncertain[MolarMass]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[Molality], exponent: Literal[0]
    ) -> Uncertain[Proportion]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[Molality], exponent: Literal[1]
    ) -> Uncertain[Molality]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[Molality], exponent: int
    ) -> Uncertain[LinearQuantity]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[MolarCharge], exponent: Literal[0]
    ) -> Uncertain[Proportion]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[MolarCharge], exponent: Literal[1]
    ) -> Uncertain[MolarCharge]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[MolarCharge], exponent: int
    ) -> Uncertain[LinearQuantity]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[MolarConcentration], exponent: Literal[-1]
    ) -> Uncertain[MolarVolume]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[MolarConcentration], exponent: Literal[0]
    ) -> Uncertain[Proportion]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[MolarConcentration], exponent: Literal[1]
    ) -> Uncertain[MolarConcentration]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[MolarConcentration], exponent: int
    ) -> Uncertain[LinearQuantity]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[MolarEnergy], exponent: Literal[0]
    ) -> Uncertain[Proportion]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[MolarEnergy], exponent: Literal[1]
    ) -> Uncertain[MolarEnergy]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[MolarEnergy], exponent: int
    ) -> Uncertain[LinearQuantity]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[MolarEntropy], exponent: Literal[0]
    ) -> Uncertain[Proportion]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[MolarEntropy], exponent: Literal[1]
    ) -> Uncertain[MolarEntropy]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[MolarEntropy], exponent: int
    ) -> Uncertain[LinearQuantity]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[MolarFlowRate], exponent: Literal[0]
    ) -> Uncertain[Proportion]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[MolarFlowRate], exponent: Literal[1]
    ) -> Uncertain[MolarFlowRate]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[MolarFlowRate], exponent: int
    ) -> Uncertain[LinearQuantity]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[MolarHeatCapacity], exponent: Literal[0]
    ) -> Uncertain[Proportion]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[MolarHeatCapacity], exponent: Literal[1]
    ) -> Uncertain[MolarHeatCapacity]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[MolarHeatCapacity], exponent: int
    ) -> Uncertain[LinearQuantity]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[MolarMass], exponent: Literal[-1]
    ) -> Uncertain[Molality]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[MolarMass], exponent: Literal[0]
    ) -> Uncertain[Proportion]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[MolarMass], exponent: Literal[1]
    ) -> Uncertain[MolarMass]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[MolarMass], exponent: int
    ) -> Uncertain[LinearQuantity]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[MolarVolume], exponent: Literal[-1]
    ) -> Uncertain[MolarConcentration]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[MolarVolume], exponent: Literal[0]
    ) -> Uncertain[Proportion]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[MolarVolume], exponent: Literal[1]
    ) -> Uncertain[MolarVolume]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[MolarVolume], exponent: int
    ) -> Uncertain[LinearQuantity]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[MomentOfInertia], exponent: Literal[0]
    ) -> Uncertain[Proportion]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[MomentOfInertia], exponent: Literal[1]
    ) -> Uncertain[MomentOfInertia]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[MomentOfInertia], exponent: int
    ) -> Uncertain[LinearQuantity]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[Momentum], exponent: Literal[0]
    ) -> Uncertain[Proportion]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[Momentum], exponent: Literal[1]
    ) -> Uncertain[Momentum]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[Momentum], exponent: int
    ) -> Uncertain[LinearQuantity]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[Permeability], exponent: Literal[0]
    ) -> Uncertain[Proportion]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[Permeability], exponent: Literal[1]
    ) -> Uncertain[Permeability]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[Permeability], exponent: int
    ) -> Uncertain[LinearQuantity]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[Permittivity], exponent: Literal[0]
    ) -> Uncertain[Proportion]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[Permittivity], exponent: Literal[1]
    ) -> Uncertain[Permittivity]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[Permittivity], exponent: int
    ) -> Uncertain[LinearQuantity]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[Power], exponent: Literal[0]
    ) -> Uncertain[Proportion]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[Power], exponent: Literal[1]
    ) -> Uncertain[Power]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[Power], exponent: int
    ) -> Uncertain[LinearQuantity]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[Pressure], exponent: Literal[0]
    ) -> Uncertain[Proportion]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[Pressure], exponent: Literal[1]
    ) -> Uncertain[Pressure]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[Pressure], exponent: int
    ) -> Uncertain[LinearQuantity]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[Proportion], exponent: int
    ) -> Uncertain[Proportion]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[Reactance], exponent: Literal[0]
    ) -> Uncertain[Proportion]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[Reactance], exponent: Literal[1]
    ) -> Uncertain[Reactance]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[Reactance], exponent: int
    ) -> Uncertain[LinearQuantity]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[ReactivePower], exponent: Literal[0]
    ) -> Uncertain[Proportion]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[ReactivePower], exponent: Literal[1]
    ) -> Uncertain[ReactivePower]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[ReactivePower], exponent: int
    ) -> Uncertain[LinearQuantity]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[ReciprocalArea], exponent: Literal[-1]
    ) -> Uncertain[Area]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[ReciprocalArea], exponent: Literal[0]
    ) -> Uncertain[Proportion]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[ReciprocalArea], exponent: Literal[1]
    ) -> Uncertain[ReciprocalArea]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[ReciprocalArea], exponent: int
    ) -> Uncertain[LinearQuantity]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[ReciprocalTemperature], exponent: Literal[-1]
    ) -> Uncertain[TemperatureDelta]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[ReciprocalTemperature], exponent: Literal[0]
    ) -> Uncertain[Proportion]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[ReciprocalTemperature], exponent: Literal[1]
    ) -> Uncertain[ReciprocalTemperature]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[ReciprocalTemperature], exponent: int
    ) -> Uncertain[LinearQuantity]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[Resistance], exponent: Literal[-1]
    ) -> Uncertain[Conductance]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[Resistance], exponent: Literal[0]
    ) -> Uncertain[Proportion]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[Resistance], exponent: Literal[1]
    ) -> Uncertain[Resistance]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[Resistance], exponent: int
    ) -> Uncertain[LinearQuantity]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[ResistancePerLength], exponent: Literal[0]
    ) -> Uncertain[Proportion]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[ResistancePerLength], exponent: Literal[1]
    ) -> Uncertain[ResistancePerLength]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[ResistancePerLength], exponent: int
    ) -> Uncertain[LinearQuantity]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[SampleRate], exponent: Literal[-1]
    ) -> Uncertain[SamplingPeriod]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[SampleRate], exponent: Literal[0]
    ) -> Uncertain[Proportion]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[SampleRate], exponent: Literal[1]
    ) -> Uncertain[SampleRate]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[SampleRate], exponent: int
    ) -> Uncertain[LinearQuantity]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[SamplingPeriod], exponent: Literal[-1]
    ) -> Uncertain[SampleRate]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[SamplingPeriod], exponent: Literal[0]
    ) -> Uncertain[Proportion]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[SamplingPeriod], exponent: Literal[1]
    ) -> Uncertain[SamplingPeriod]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[SamplingPeriod], exponent: int
    ) -> Uncertain[LinearQuantity]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[Snap], exponent: Literal[0]
    ) -> Uncertain[Proportion]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[Snap], exponent: Literal[1]
    ) -> Uncertain[Snap]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[Snap], exponent: int
    ) -> Uncertain[LinearQuantity]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[SolidAngle], exponent: Literal[0]
    ) -> Uncertain[Proportion]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[SolidAngle], exponent: Literal[1]
    ) -> Uncertain[SolidAngle]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[SolidAngle], exponent: int
    ) -> Uncertain[LinearQuantity]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[SpecificActivity], exponent: Literal[0]
    ) -> Uncertain[Proportion]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[SpecificActivity], exponent: Literal[1]
    ) -> Uncertain[SpecificActivity]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[SpecificActivity], exponent: int
    ) -> Uncertain[LinearQuantity]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[SpecificCharge], exponent: Literal[0]
    ) -> Uncertain[Proportion]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[SpecificCharge], exponent: Literal[1]
    ) -> Uncertain[SpecificCharge]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[SpecificCharge], exponent: int
    ) -> Uncertain[LinearQuantity]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[SpecificCurrent], exponent: Literal[0]
    ) -> Uncertain[Proportion]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[SpecificCurrent], exponent: Literal[1]
    ) -> Uncertain[SpecificCurrent]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[SpecificCurrent], exponent: int
    ) -> Uncertain[LinearQuantity]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[SpecificEnergy], exponent: Literal[0]
    ) -> Uncertain[Proportion]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[SpecificEnergy], exponent: Literal[1]
    ) -> Uncertain[SpecificEnergy]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[SpecificEnergy], exponent: int
    ) -> Uncertain[LinearQuantity]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[SpecificEntropy], exponent: Literal[0]
    ) -> Uncertain[Proportion]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[SpecificEntropy], exponent: Literal[1]
    ) -> Uncertain[SpecificEntropy]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[SpecificEntropy], exponent: int
    ) -> Uncertain[LinearQuantity]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[SpecificHeatCapacity], exponent: Literal[0]
    ) -> Uncertain[Proportion]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[SpecificHeatCapacity], exponent: Literal[1]
    ) -> Uncertain[SpecificHeatCapacity]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[SpecificHeatCapacity], exponent: int
    ) -> Uncertain[LinearQuantity]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[SpecificPower], exponent: Literal[0]
    ) -> Uncertain[Proportion]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[SpecificPower], exponent: Literal[1]
    ) -> Uncertain[SpecificPower]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[SpecificPower], exponent: int
    ) -> Uncertain[LinearQuantity]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[Stress], exponent: Literal[0]
    ) -> Uncertain[Proportion]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[Stress], exponent: Literal[1]
    ) -> Uncertain[Stress]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[Stress], exponent: int
    ) -> Uncertain[LinearQuantity]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[SurfaceActivity], exponent: Literal[0]
    ) -> Uncertain[Proportion]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[SurfaceActivity], exponent: Literal[1]
    ) -> Uncertain[SurfaceActivity]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[SurfaceActivity], exponent: int
    ) -> Uncertain[LinearQuantity]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[SurfaceChargeDensity], exponent: Literal[0]
    ) -> Uncertain[Proportion]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[SurfaceChargeDensity], exponent: Literal[1]
    ) -> Uncertain[SurfaceChargeDensity]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[SurfaceChargeDensity], exponent: int
    ) -> Uncertain[LinearQuantity]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[SurfaceTension], exponent: Literal[0]
    ) -> Uncertain[Proportion]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[SurfaceTension], exponent: Literal[1]
    ) -> Uncertain[SurfaceTension]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[SurfaceTension], exponent: int
    ) -> Uncertain[LinearQuantity]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[TemperatureDelta], exponent: Literal[-1]
    ) -> Uncertain[ReciprocalTemperature]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[TemperatureDelta], exponent: Literal[0]
    ) -> Uncertain[Proportion]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[TemperatureDelta], exponent: Literal[1]
    ) -> Uncertain[TemperatureDelta]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[TemperatureDelta], exponent: int
    ) -> Uncertain[LinearQuantity]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[TemperatureGradient], exponent: Literal[0]
    ) -> Uncertain[Proportion]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[TemperatureGradient], exponent: Literal[1]
    ) -> Uncertain[TemperatureGradient]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[TemperatureGradient], exponent: int
    ) -> Uncertain[LinearQuantity]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[ThermalConductance], exponent: Literal[-1]
    ) -> Uncertain[ThermalResistance]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[ThermalConductance], exponent: Literal[0]
    ) -> Uncertain[Proportion]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[ThermalConductance], exponent: Literal[1]
    ) -> Uncertain[ThermalConductance]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[ThermalConductance], exponent: int
    ) -> Uncertain[LinearQuantity]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[ThermalConductivity], exponent: Literal[0]
    ) -> Uncertain[Proportion]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[ThermalConductivity], exponent: Literal[1]
    ) -> Uncertain[ThermalConductivity]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[ThermalConductivity], exponent: int
    ) -> Uncertain[LinearQuantity]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[ThermalResistance], exponent: Literal[-1]
    ) -> Uncertain[ThermalConductance]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[ThermalResistance], exponent: Literal[0]
    ) -> Uncertain[Proportion]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[ThermalResistance], exponent: Literal[1]
    ) -> Uncertain[ThermalResistance]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[ThermalResistance], exponent: int
    ) -> Uncertain[LinearQuantity]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[Time], exponent: Literal[-1]
    ) -> Uncertain[Frequency]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[Time], exponent: Literal[0]
    ) -> Uncertain[Proportion]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[Time], exponent: Literal[1]
    ) -> Uncertain[Time]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[Time], exponent: Literal[2]
    ) -> Uncertain[TimeSquared]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[Time], exponent: Literal[3]
    ) -> Uncertain[TimeCubed]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[Time], exponent: Literal[4]
    ) -> Uncertain[TimeFourthPower]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[Time], exponent: int
    ) -> Uncertain[LinearQuantity]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[TimeCubed], exponent: Literal[0]
    ) -> Uncertain[Proportion]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[TimeCubed], exponent: Literal[1]
    ) -> Uncertain[TimeCubed]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[TimeCubed], exponent: int
    ) -> Uncertain[LinearQuantity]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[TimeFourthPower], exponent: Literal[0]
    ) -> Uncertain[Proportion]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[TimeFourthPower], exponent: Literal[1]
    ) -> Uncertain[TimeFourthPower]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[TimeFourthPower], exponent: int
    ) -> Uncertain[LinearQuantity]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[TimeSquared], exponent: Literal[-1]
    ) -> Uncertain[FrequencySquared]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[TimeSquared], exponent: Literal[0]
    ) -> Uncertain[Proportion]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[TimeSquared], exponent: Literal[1]
    ) -> Uncertain[TimeSquared]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[TimeSquared], exponent: Literal[2]
    ) -> Uncertain[TimeFourthPower]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[TimeSquared], exponent: int
    ) -> Uncertain[LinearQuantity]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[Torque], exponent: Literal[0]
    ) -> Uncertain[Proportion]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[Torque], exponent: Literal[1]
    ) -> Uncertain[Torque]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[Torque], exponent: int
    ) -> Uncertain[LinearQuantity]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[Velocity], exponent: Literal[0]
    ) -> Uncertain[Proportion]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[Velocity], exponent: Literal[1]
    ) -> Uncertain[Velocity]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[Velocity], exponent: Literal[2]
    ) -> Uncertain[VelocitySquared]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[Velocity], exponent: int
    ) -> Uncertain[LinearQuantity]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[VelocitySquared], exponent: Literal[0]
    ) -> Uncertain[Proportion]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[VelocitySquared], exponent: Literal[1]
    ) -> Uncertain[VelocitySquared]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[VelocitySquared], exponent: int
    ) -> Uncertain[LinearQuantity]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[Voltage], exponent: Literal[0]
    ) -> Uncertain[Proportion]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[Voltage], exponent: Literal[1]
    ) -> Uncertain[Voltage]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[Voltage], exponent: Literal[2]
    ) -> Uncertain[VoltageSquared]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[Voltage], exponent: int
    ) -> Uncertain[LinearQuantity]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[VoltageSquared], exponent: Literal[0]
    ) -> Uncertain[Proportion]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[VoltageSquared], exponent: Literal[1]
    ) -> Uncertain[VoltageSquared]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[VoltageSquared], exponent: int
    ) -> Uncertain[LinearQuantity]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[Volume], exponent: Literal[0]
    ) -> Uncertain[Proportion]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[Volume], exponent: Literal[1]
    ) -> Uncertain[Volume]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[Volume], exponent: int
    ) -> Uncertain[LinearQuantity]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[VolumeChargeDensity], exponent: Literal[0]
    ) -> Uncertain[Proportion]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[VolumeChargeDensity], exponent: Literal[1]
    ) -> Uncertain[VolumeChargeDensity]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[VolumeChargeDensity], exponent: int
    ) -> Uncertain[LinearQuantity]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[VolumetricFlowRate], exponent: Literal[0]
    ) -> Uncertain[Proportion]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[VolumetricFlowRate], exponent: Literal[1]
    ) -> Uncertain[VolumetricFlowRate]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[VolumetricFlowRate], exponent: int
    ) -> Uncertain[LinearQuantity]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[LinearQuantity], exponent: int
    ) -> Uncertain[LinearQuantity]: ...
    def __pow__(self, exponent: Any) -> Any:
        return self._operate("__pow__", exponent)
