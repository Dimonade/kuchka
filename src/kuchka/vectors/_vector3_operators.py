"""The operators of `Vector3`, with the type of what each returns.

Written by `tools/generate_overloads.py` from the registry, which is what the
operators return at run time: edit the specification of the container, not this module.
`Vector3` derives from `_Vector3Operators`
and implements `_operate`, which each operator calls.
"""
# ruff: noqa: ANN401, PYI018

from __future__ import annotations

from typing import TYPE_CHECKING
from typing import Any
from typing import Generic
from typing import Self
from typing import TypeVar
from typing import overload

from kuchka.quantities.base.linear import _LinearT

if TYPE_CHECKING:
    from kuchka.numeric import Numeric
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
    from kuchka.vectors import Vector3

    _ComponentT = TypeVar(
        "_ComponentT",
        AbsorbedDose,
        AbsorbedDoseRate,
        Acceleration,
        Activity,
        ActivityConcentration,
        AmountOfSubstance,
        AngularAcceleration,
        AngularDisplacement,
        AngularJerk,
        AngularMomentum,
        AngularVelocity,
        AngularVelocitySquared,
        ApparentPower,
        Area,
        BaudRate,
        Capacitance,
        CatalyticActivity,
        Charge,
        Conductance,
        Current,
        CurrentDensity,
        CurrentSquared,
        Data,
        DataRate,
        Density,
        DynamicViscosity,
        ElectricFieldStrength,
        ElectricFieldStrengthSquared,
        ElectricFluxDensity,
        ElectricalConductivity,
        ElectricalResistivity,
        Energy,
        EnergyDensity,
        EntitiesPerAmount,
        Entropy,
        EquivalentDose,
        EquivalentDoseRate,
        Exposure,
        ExposureRate,
        FirstMomentOfMass,
        Fluence,
        Force,
        Frequency,
        FrequencyDrift,
        FrequencySquared,
        FuelConsumption,
        FuelEconomy,
        HeatCapacity,
        HeatFlux,
        HeatingRate,
        Illuminance,
        Impedance,
        Impulse,
        Inductance,
        Jerk,
        KinematicViscosity,
        Length,
        LengthTemperature,
        LinearChargeDensity,
        Luminance,
        LuminousEfficacy,
        LuminousEnergy,
        LuminousExposure,
        LuminousFlux,
        LuminousIntensity,
        MagneticFieldStrength,
        MagneticFlux,
        MagneticFluxDensity,
        Magnetization,
        Mass,
        MassFlowRate,
        Molality,
        MolarCharge,
        MolarConcentration,
        MolarEnergy,
        MolarEntropy,
        MolarFlowRate,
        MolarHeatCapacity,
        MolarMass,
        MolarVolume,
        MomentOfInertia,
        Momentum,
        Permeability,
        Permittivity,
        Power,
        Pressure,
        Proportion,
        Reactance,
        ReactivePower,
        ReciprocalArea,
        ReciprocalTemperature,
        Resistance,
        ResistancePerLength,
        SampleRate,
        SamplingPeriod,
        Snap,
        SolidAngle,
        SpecificActivity,
        SpecificCharge,
        SpecificCurrent,
        SpecificEnergy,
        SpecificEntropy,
        SpecificHeatCapacity,
        SpecificPower,
        Stress,
        SurfaceActivity,
        SurfaceChargeDensity,
        SurfaceTension,
        TemperatureDelta,
        TemperatureGradient,
        ThermalConductance,
        ThermalConductivity,
        ThermalResistance,
        Time,
        TimeCubed,
        TimeFourthPower,
        TimeSquared,
        Torque,
        Velocity,
        VelocitySquared,
        Voltage,
        VoltageSquared,
        Volume,
        VolumeChargeDensity,
        VolumetricFlowRate,
    )


class _Vector3Operators(Generic[_LinearT]):
    """The operators of `Vector3`, implemented by its `_operate`."""

    __slots__ = ()

    def _operate(self, method: str, other: object) -> Any:
        """Return what the operator `method` gives with `other`."""
        raise NotImplementedError

    @overload
    def __mul__(
        self: _Vector3Operators[Acceleration], other: DynamicViscosity
    ) -> Vector3[HeatFlux]: ...
    @overload
    def __mul__(
        self: _Vector3Operators[Acceleration], other: FirstMomentOfMass
    ) -> Vector3[Energy]: ...
    @overload
    def __mul__(
        self: _Vector3Operators[Acceleration], other: Frequency
    ) -> Vector3[Jerk]: ...
    @overload
    def __mul__(
        self: _Vector3Operators[Acceleration], other: FrequencySquared
    ) -> Vector3[Snap]: ...
    @overload
    def __mul__(
        self: _Vector3Operators[Acceleration], other: Impulse
    ) -> Vector3[Power]: ...
    @overload
    def __mul__(
        self: _Vector3Operators[Acceleration], other: Length
    ) -> Vector3[SpecificEnergy]: ...
    @overload
    def __mul__(
        self: _Vector3Operators[Acceleration], other: Mass
    ) -> Vector3[Force]: ...
    @overload
    def __mul__(
        self: _Vector3Operators[Acceleration], other: Momentum
    ) -> Vector3[Power]: ...
    @overload
    def __mul__(
        self: _Vector3Operators[Acceleration], other: Proportion
    ) -> Vector3[Acceleration]: ...
    @overload
    def __mul__(
        self: _Vector3Operators[Acceleration], other: Time
    ) -> Vector3[Velocity]: ...
    @overload
    def __mul__(
        self: _Vector3Operators[Acceleration], other: TimeSquared
    ) -> Vector3[Length]: ...
    @overload
    def __mul__(
        self: _Vector3Operators[Acceleration], other: Velocity
    ) -> Vector3[SpecificPower]: ...
    @overload
    def __mul__(
        self: _Vector3Operators[AngularAcceleration], other: AngularDisplacement
    ) -> Vector3[AngularVelocitySquared]: ...
    @overload
    def __mul__(
        self: _Vector3Operators[AngularAcceleration], other: AngularMomentum
    ) -> Vector3[Power]: ...
    @overload
    def __mul__(
        self: _Vector3Operators[AngularAcceleration], other: Frequency
    ) -> Vector3[AngularJerk]: ...
    @overload
    def __mul__(
        self: _Vector3Operators[AngularAcceleration], other: Length
    ) -> Vector3[Acceleration]: ...
    @overload
    def __mul__(
        self: _Vector3Operators[AngularAcceleration], other: MomentOfInertia
    ) -> Vector3[Torque]: ...
    @overload
    def __mul__(
        self: _Vector3Operators[AngularAcceleration], other: Proportion
    ) -> Vector3[AngularAcceleration]: ...
    @overload
    def __mul__(
        self: _Vector3Operators[AngularAcceleration], other: Time
    ) -> Vector3[AngularVelocity]: ...
    @overload
    def __mul__(
        self: _Vector3Operators[AngularAcceleration], other: TimeSquared
    ) -> Vector3[AngularDisplacement]: ...
    @overload
    def __mul__(
        self: _Vector3Operators[AngularMomentum], other: AngularAcceleration
    ) -> Vector3[Power]: ...
    @overload
    def __mul__(
        self: _Vector3Operators[AngularMomentum], other: AngularVelocity
    ) -> Vector3[Energy]: ...
    @overload
    def __mul__(
        self: _Vector3Operators[AngularMomentum], other: Frequency
    ) -> Vector3[Torque]: ...
    @overload
    def __mul__(
        self: _Vector3Operators[AngularMomentum], other: Proportion
    ) -> Vector3[AngularMomentum]: ...
    @overload
    def __mul__(
        self: _Vector3Operators[AngularVelocity], other: AngularMomentum
    ) -> Vector3[Energy]: ...
    @overload
    def __mul__(
        self: _Vector3Operators[AngularVelocity], other: AngularVelocity
    ) -> Vector3[AngularVelocitySquared]: ...
    @overload
    def __mul__(
        self: _Vector3Operators[AngularVelocity], other: FirstMomentOfMass
    ) -> Vector3[Momentum]: ...
    @overload
    def __mul__(
        self: _Vector3Operators[AngularVelocity], other: Frequency
    ) -> Vector3[AngularAcceleration]: ...
    @overload
    def __mul__(
        self: _Vector3Operators[AngularVelocity], other: FrequencySquared
    ) -> Vector3[AngularJerk]: ...
    @overload
    def __mul__(
        self: _Vector3Operators[AngularVelocity], other: Length
    ) -> Vector3[Velocity]: ...
    @overload
    def __mul__(
        self: _Vector3Operators[AngularVelocity], other: MomentOfInertia
    ) -> Vector3[AngularMomentum]: ...
    @overload
    def __mul__(
        self: _Vector3Operators[AngularVelocity], other: Momentum
    ) -> Vector3[Force]: ...
    @overload
    def __mul__(
        self: _Vector3Operators[AngularVelocity], other: Proportion
    ) -> Vector3[AngularVelocity]: ...
    @overload
    def __mul__(
        self: _Vector3Operators[AngularVelocity], other: Time
    ) -> Vector3[AngularDisplacement]: ...
    @overload
    def __mul__(
        self: _Vector3Operators[AngularVelocity], other: Torque
    ) -> Vector3[Power]: ...
    @overload
    def __mul__(
        self: _Vector3Operators[AngularVelocity], other: Velocity
    ) -> Vector3[Acceleration]: ...
    @overload
    def __mul__(
        self: _Vector3Operators[Current], other: Current
    ) -> Vector3[CurrentSquared]: ...
    @overload
    def __mul__(
        self: _Vector3Operators[Current], other: Inductance
    ) -> Vector3[MagneticFlux]: ...
    @overload
    def __mul__(
        self: _Vector3Operators[Current], other: MagneticFlux
    ) -> Vector3[Energy]: ...
    @overload
    def __mul__(
        self: _Vector3Operators[Current], other: MagneticFluxDensity
    ) -> Vector3[SurfaceTension]: ...
    @overload
    def __mul__(
        self: _Vector3Operators[Current], other: Proportion
    ) -> Vector3[Current]: ...
    @overload
    def __mul__(
        self: _Vector3Operators[Current], other: ReciprocalArea
    ) -> Vector3[CurrentDensity]: ...
    @overload
    def __mul__(
        self: _Vector3Operators[Current], other: Resistance
    ) -> Vector3[Voltage]: ...
    @overload
    def __mul__(
        self: _Vector3Operators[Current], other: ResistancePerLength
    ) -> Vector3[ElectricFieldStrength]: ...
    @overload
    def __mul__(self: _Vector3Operators[Current], other: Time) -> Vector3[Charge]: ...
    @overload
    def __mul__(self: _Vector3Operators[Current], other: Voltage) -> Vector3[Power]: ...
    @overload
    def __mul__(
        self: _Vector3Operators[CurrentDensity], other: Area
    ) -> Vector3[Current]: ...
    @overload
    def __mul__(
        self: _Vector3Operators[CurrentDensity], other: ElectricalResistivity
    ) -> Vector3[ElectricFieldStrength]: ...
    @overload
    def __mul__(
        self: _Vector3Operators[CurrentDensity], other: Inductance
    ) -> Vector3[MagneticFluxDensity]: ...
    @overload
    def __mul__(
        self: _Vector3Operators[CurrentDensity], other: Length
    ) -> Vector3[MagneticFieldStrength]: ...
    @overload
    def __mul__(
        self: _Vector3Operators[CurrentDensity], other: MagneticFlux
    ) -> Vector3[SurfaceTension]: ...
    @overload
    def __mul__(
        self: _Vector3Operators[CurrentDensity], other: Proportion
    ) -> Vector3[CurrentDensity]: ...
    @overload
    def __mul__(
        self: _Vector3Operators[CurrentDensity], other: Time
    ) -> Vector3[SurfaceChargeDensity]: ...
    @overload
    def __mul__(
        self: _Vector3Operators[CurrentDensity], other: Voltage
    ) -> Vector3[HeatFlux]: ...
    @overload
    def __mul__(
        self: _Vector3Operators[ElectricFieldStrength], other: Capacitance
    ) -> Vector3[LinearChargeDensity]: ...
    @overload
    def __mul__(
        self: _Vector3Operators[ElectricFieldStrength], other: Charge
    ) -> Vector3[Force]: ...
    @overload
    def __mul__(
        self: _Vector3Operators[ElectricFieldStrength], other: Conductance
    ) -> Vector3[MagneticFieldStrength]: ...
    @overload
    def __mul__(
        self: _Vector3Operators[ElectricFieldStrength], other: ElectricFieldStrength
    ) -> Vector3[ElectricFieldStrengthSquared]: ...
    @overload
    def __mul__(
        self: _Vector3Operators[ElectricFieldStrength], other: ElectricFluxDensity
    ) -> Vector3[EnergyDensity]: ...
    @overload
    def __mul__(
        self: _Vector3Operators[ElectricFieldStrength], other: ElectricalConductivity
    ) -> Vector3[CurrentDensity]: ...
    @overload
    def __mul__(
        self: _Vector3Operators[ElectricFieldStrength], other: Length
    ) -> Vector3[Voltage]: ...
    @overload
    def __mul__(
        self: _Vector3Operators[ElectricFieldStrength], other: LinearChargeDensity
    ) -> Vector3[SurfaceTension]: ...
    @overload
    def __mul__(
        self: _Vector3Operators[ElectricFieldStrength], other: MagneticFieldStrength
    ) -> Vector3[HeatFlux]: ...
    @overload
    def __mul__(
        self: _Vector3Operators[ElectricFieldStrength], other: Permittivity
    ) -> Vector3[ElectricFluxDensity]: ...
    @overload
    def __mul__(
        self: _Vector3Operators[ElectricFieldStrength], other: Proportion
    ) -> Vector3[ElectricFieldStrength]: ...
    @overload
    def __mul__(
        self: _Vector3Operators[ElectricFieldStrength], other: SpecificCharge
    ) -> Vector3[Acceleration]: ...
    @overload
    def __mul__(
        self: _Vector3Operators[ElectricFieldStrength], other: SpecificCurrent
    ) -> Vector3[Jerk]: ...
    @overload
    def __mul__(
        self: _Vector3Operators[ElectricFluxDensity], other: Area
    ) -> Vector3[Charge]: ...
    @overload
    def __mul__(
        self: _Vector3Operators[ElectricFluxDensity], other: ElectricFieldStrength
    ) -> Vector3[EnergyDensity]: ...
    @overload
    def __mul__(
        self: _Vector3Operators[ElectricFluxDensity], other: Proportion
    ) -> Vector3[ElectricFluxDensity]: ...
    @overload
    def __mul__(
        self: _Vector3Operators[FirstMomentOfMass], other: Acceleration
    ) -> Vector3[Energy]: ...
    @overload
    def __mul__(
        self: _Vector3Operators[FirstMomentOfMass], other: AngularVelocity
    ) -> Vector3[Momentum]: ...
    @overload
    def __mul__(
        self: _Vector3Operators[FirstMomentOfMass], other: FrequencySquared
    ) -> Vector3[Force]: ...
    @overload
    def __mul__(
        self: _Vector3Operators[FirstMomentOfMass], other: Jerk
    ) -> Vector3[Power]: ...
    @overload
    def __mul__(
        self: _Vector3Operators[FirstMomentOfMass], other: Length
    ) -> Vector3[MomentOfInertia]: ...
    @overload
    def __mul__(
        self: _Vector3Operators[FirstMomentOfMass], other: Proportion
    ) -> Vector3[FirstMomentOfMass]: ...
    @overload
    def __mul__(
        self: _Vector3Operators[FirstMomentOfMass], other: SpecificActivity
    ) -> Vector3[Velocity]: ...
    @overload
    def __mul__(
        self: _Vector3Operators[FirstMomentOfMass], other: SurfaceActivity
    ) -> Vector3[DynamicViscosity]: ...
    @overload
    def __mul__(self: _Vector3Operators[Force], other: Length) -> Vector3[Energy]: ...
    @overload
    def __mul__(
        self: _Vector3Operators[Force], other: Proportion
    ) -> Vector3[Force]: ...
    @overload
    def __mul__(
        self: _Vector3Operators[Force], other: SpecificActivity
    ) -> Vector3[Jerk]: ...
    @overload
    def __mul__(self: _Vector3Operators[Force], other: Time) -> Vector3[Impulse]: ...
    @overload
    def __mul__(
        self: _Vector3Operators[Force], other: TimeSquared
    ) -> Vector3[FirstMomentOfMass]: ...
    @overload
    def __mul__(self: _Vector3Operators[Force], other: Velocity) -> Vector3[Power]: ...
    @overload
    def __mul__(
        self: _Vector3Operators[Impulse], other: Acceleration
    ) -> Vector3[Power]: ...
    @overload
    def __mul__(
        self: _Vector3Operators[Impulse], other: Frequency
    ) -> Vector3[Force]: ...
    @overload
    def __mul__(
        self: _Vector3Operators[Impulse], other: Proportion
    ) -> Vector3[Impulse]: ...
    @overload
    def __mul__(
        self: _Vector3Operators[Impulse], other: ReciprocalArea
    ) -> Vector3[DynamicViscosity]: ...
    @overload
    def __mul__(
        self: _Vector3Operators[Impulse], other: SpecificActivity
    ) -> Vector3[Acceleration]: ...
    @overload
    def __mul__(
        self: _Vector3Operators[Impulse], other: Time
    ) -> Vector3[FirstMomentOfMass]: ...
    @overload
    def __mul__(
        self: _Vector3Operators[Impulse], other: Velocity
    ) -> Vector3[Energy]: ...
    @overload
    def __mul__(
        self: _Vector3Operators[Jerk], other: FirstMomentOfMass
    ) -> Vector3[Power]: ...
    @overload
    def __mul__(self: _Vector3Operators[Jerk], other: Frequency) -> Vector3[Snap]: ...
    @overload
    def __mul__(
        self: _Vector3Operators[Jerk], other: Length
    ) -> Vector3[SpecificPower]: ...
    @overload
    def __mul__(self: _Vector3Operators[Jerk], other: Proportion) -> Vector3[Jerk]: ...
    @overload
    def __mul__(
        self: _Vector3Operators[Jerk], other: Time
    ) -> Vector3[Acceleration]: ...
    @overload
    def __mul__(self: _Vector3Operators[Jerk], other: TimeCubed) -> Vector3[Length]: ...
    @overload
    def __mul__(
        self: _Vector3Operators[Jerk], other: TimeSquared
    ) -> Vector3[Velocity]: ...
    @overload
    def __mul__(
        self: _Vector3Operators[Length], other: Acceleration
    ) -> Vector3[SpecificEnergy]: ...
    @overload
    def __mul__(
        self: _Vector3Operators[Length], other: ActivityConcentration
    ) -> Vector3[SurfaceActivity]: ...
    @overload
    def __mul__(
        self: _Vector3Operators[Length], other: AngularAcceleration
    ) -> Vector3[Acceleration]: ...
    @overload
    def __mul__(
        self: _Vector3Operators[Length], other: AngularDisplacement
    ) -> Vector3[Length]: ...
    @overload
    def __mul__(
        self: _Vector3Operators[Length], other: AngularJerk
    ) -> Vector3[Jerk]: ...
    @overload
    def __mul__(
        self: _Vector3Operators[Length], other: AngularVelocity
    ) -> Vector3[Velocity]: ...
    @overload
    def __mul__(
        self: _Vector3Operators[Length], other: AngularVelocitySquared
    ) -> Vector3[Acceleration]: ...
    @overload
    def __mul__(self: _Vector3Operators[Length], other: Area) -> Vector3[Volume]: ...
    @overload
    def __mul__(
        self: _Vector3Operators[Length], other: CurrentDensity
    ) -> Vector3[MagneticFieldStrength]: ...
    @overload
    def __mul__(
        self: _Vector3Operators[Length], other: DynamicViscosity
    ) -> Vector3[MassFlowRate]: ...
    @overload
    def __mul__(
        self: _Vector3Operators[Length], other: ElectricFieldStrength
    ) -> Vector3[Voltage]: ...
    @overload
    def __mul__(
        self: _Vector3Operators[Length], other: ElectricalConductivity
    ) -> Vector3[Conductance]: ...
    @overload
    def __mul__(
        self: _Vector3Operators[Length], other: EnergyDensity
    ) -> Vector3[SurfaceTension]: ...
    @overload
    def __mul__(
        self: _Vector3Operators[Length], other: FirstMomentOfMass
    ) -> Vector3[MomentOfInertia]: ...
    @overload
    def __mul__(self: _Vector3Operators[Length], other: Force) -> Vector3[Energy]: ...
    @overload
    def __mul__(
        self: _Vector3Operators[Length], other: Frequency
    ) -> Vector3[Velocity]: ...
    @overload
    def __mul__(
        self: _Vector3Operators[Length], other: FrequencyDrift
    ) -> Vector3[Acceleration]: ...
    @overload
    def __mul__(
        self: _Vector3Operators[Length], other: FrequencySquared
    ) -> Vector3[Acceleration]: ...
    @overload
    def __mul__(
        self: _Vector3Operators[Length], other: FuelConsumption
    ) -> Vector3[Volume]: ...
    @overload
    def __mul__(
        self: _Vector3Operators[Length], other: Jerk
    ) -> Vector3[SpecificPower]: ...
    @overload
    def __mul__(
        self: _Vector3Operators[Length], other: KinematicViscosity
    ) -> Vector3[VolumetricFlowRate]: ...
    @overload
    def __mul__(self: _Vector3Operators[Length], other: Length) -> Vector3[Area]: ...
    @overload
    def __mul__(
        self: _Vector3Operators[Length], other: LinearChargeDensity
    ) -> Vector3[Charge]: ...
    @overload
    def __mul__(
        self: _Vector3Operators[Length], other: MagneticFieldStrength
    ) -> Vector3[Current]: ...
    @overload
    def __mul__(
        self: _Vector3Operators[Length], other: Mass
    ) -> Vector3[FirstMomentOfMass]: ...
    @overload
    def __mul__(
        self: _Vector3Operators[Length], other: Permeability
    ) -> Vector3[Inductance]: ...
    @overload
    def __mul__(
        self: _Vector3Operators[Length], other: Permittivity
    ) -> Vector3[Capacitance]: ...
    @overload
    def __mul__(
        self: _Vector3Operators[Length], other: Pressure
    ) -> Vector3[SurfaceTension]: ...
    @overload
    def __mul__(
        self: _Vector3Operators[Length], other: Proportion
    ) -> Vector3[Length]: ...
    @overload
    def __mul__(
        self: _Vector3Operators[Length], other: Resistance
    ) -> Vector3[ElectricalResistivity]: ...
    @overload
    def __mul__(
        self: _Vector3Operators[Length], other: ResistancePerLength
    ) -> Vector3[Resistance]: ...
    @overload
    def __mul__(
        self: _Vector3Operators[Length], other: SurfaceChargeDensity
    ) -> Vector3[LinearChargeDensity]: ...
    @overload
    def __mul__(
        self: _Vector3Operators[Length], other: SurfaceTension
    ) -> Vector3[Force]: ...
    @overload
    def __mul__(
        self: _Vector3Operators[Length], other: TemperatureDelta
    ) -> Vector3[LengthTemperature]: ...
    @overload
    def __mul__(
        self: _Vector3Operators[Length], other: TemperatureGradient
    ) -> Vector3[TemperatureDelta]: ...
    @overload
    def __mul__(
        self: _Vector3Operators[Length], other: ThermalConductivity
    ) -> Vector3[ThermalConductance]: ...
    @overload
    def __mul__(
        self: _Vector3Operators[Length], other: Velocity
    ) -> Vector3[KinematicViscosity]: ...
    @overload
    def __mul__(
        self: _Vector3Operators[Length], other: VolumeChargeDensity
    ) -> Vector3[SurfaceChargeDensity]: ...
    @overload
    def __mul__(
        self: _Vector3Operators[MagneticFieldStrength], other: ElectricFieldStrength
    ) -> Vector3[HeatFlux]: ...
    @overload
    def __mul__(
        self: _Vector3Operators[MagneticFieldStrength], other: ElectricalResistivity
    ) -> Vector3[Voltage]: ...
    @overload
    def __mul__(
        self: _Vector3Operators[MagneticFieldStrength], other: Length
    ) -> Vector3[Current]: ...
    @overload
    def __mul__(
        self: _Vector3Operators[MagneticFieldStrength], other: MagneticFlux
    ) -> Vector3[Force]: ...
    @overload
    def __mul__(
        self: _Vector3Operators[MagneticFieldStrength], other: MagneticFluxDensity
    ) -> Vector3[EnergyDensity]: ...
    @overload
    def __mul__(
        self: _Vector3Operators[MagneticFieldStrength], other: Permeability
    ) -> Vector3[MagneticFluxDensity]: ...
    @overload
    def __mul__(
        self: _Vector3Operators[MagneticFieldStrength], other: Proportion
    ) -> Vector3[MagneticFieldStrength]: ...
    @overload
    def __mul__(
        self: _Vector3Operators[MagneticFieldStrength], other: Resistance
    ) -> Vector3[ElectricFieldStrength]: ...
    @overload
    def __mul__(
        self: _Vector3Operators[MagneticFieldStrength], other: Time
    ) -> Vector3[LinearChargeDensity]: ...
    @overload
    def __mul__(
        self: _Vector3Operators[MagneticFluxDensity], other: Area
    ) -> Vector3[MagneticFlux]: ...
    @overload
    def __mul__(
        self: _Vector3Operators[MagneticFluxDensity], other: Charge
    ) -> Vector3[MassFlowRate]: ...
    @overload
    def __mul__(
        self: _Vector3Operators[MagneticFluxDensity], other: Conductance
    ) -> Vector3[SurfaceChargeDensity]: ...
    @overload
    def __mul__(
        self: _Vector3Operators[MagneticFluxDensity], other: Current
    ) -> Vector3[SurfaceTension]: ...
    @overload
    def __mul__(
        self: _Vector3Operators[MagneticFluxDensity], other: ElectricalConductivity
    ) -> Vector3[VolumeChargeDensity]: ...
    @overload
    def __mul__(
        self: _Vector3Operators[MagneticFluxDensity], other: KinematicViscosity
    ) -> Vector3[Voltage]: ...
    @overload
    def __mul__(
        self: _Vector3Operators[MagneticFluxDensity], other: LinearChargeDensity
    ) -> Vector3[DynamicViscosity]: ...
    @overload
    def __mul__(
        self: _Vector3Operators[MagneticFluxDensity], other: MagneticFieldStrength
    ) -> Vector3[EnergyDensity]: ...
    @overload
    def __mul__(
        self: _Vector3Operators[MagneticFluxDensity], other: Proportion
    ) -> Vector3[MagneticFluxDensity]: ...
    @overload
    def __mul__(
        self: _Vector3Operators[MagneticFluxDensity], other: SpecificCharge
    ) -> Vector3[Frequency]: ...
    @overload
    def __mul__(
        self: _Vector3Operators[MagneticFluxDensity], other: SpecificCurrent
    ) -> Vector3[FrequencySquared]: ...
    @overload
    def __mul__(
        self: _Vector3Operators[MagneticFluxDensity], other: Velocity
    ) -> Vector3[ElectricFieldStrength]: ...
    @overload
    def __mul__(
        self: _Vector3Operators[Magnetization], other: Proportion
    ) -> Vector3[Magnetization]: ...
    @overload
    def __mul__(
        self: _Vector3Operators[Momentum], other: Acceleration
    ) -> Vector3[Power]: ...
    @overload
    def __mul__(
        self: _Vector3Operators[Momentum], other: AngularVelocity
    ) -> Vector3[Force]: ...
    @overload
    def __mul__(
        self: _Vector3Operators[Momentum], other: Frequency
    ) -> Vector3[Force]: ...
    @overload
    def __mul__(
        self: _Vector3Operators[Momentum], other: Proportion
    ) -> Vector3[Momentum]: ...
    @overload
    def __mul__(
        self: _Vector3Operators[Momentum], other: ReciprocalArea
    ) -> Vector3[DynamicViscosity]: ...
    @overload
    def __mul__(
        self: _Vector3Operators[Momentum], other: SpecificActivity
    ) -> Vector3[Acceleration]: ...
    @overload
    def __mul__(
        self: _Vector3Operators[Momentum], other: Time
    ) -> Vector3[FirstMomentOfMass]: ...
    @overload
    def __mul__(
        self: _Vector3Operators[Momentum], other: Velocity
    ) -> Vector3[Energy]: ...
    @overload
    def __mul__(self: _Vector3Operators[Snap], other: Proportion) -> Vector3[Snap]: ...
    @overload
    def __mul__(self: _Vector3Operators[Snap], other: Time) -> Vector3[Jerk]: ...
    @overload
    def __mul__(
        self: _Vector3Operators[Snap], other: TimeCubed
    ) -> Vector3[Velocity]: ...
    @overload
    def __mul__(
        self: _Vector3Operators[Snap], other: TimeFourthPower
    ) -> Vector3[Length]: ...
    @overload
    def __mul__(
        self: _Vector3Operators[Snap], other: TimeSquared
    ) -> Vector3[Acceleration]: ...
    @overload
    def __mul__(
        self: _Vector3Operators[TemperatureGradient], other: Area
    ) -> Vector3[LengthTemperature]: ...
    @overload
    def __mul__(
        self: _Vector3Operators[TemperatureGradient], other: HeatCapacity
    ) -> Vector3[Force]: ...
    @overload
    def __mul__(
        self: _Vector3Operators[TemperatureGradient], other: Length
    ) -> Vector3[TemperatureDelta]: ...
    @overload
    def __mul__(
        self: _Vector3Operators[TemperatureGradient], other: Proportion
    ) -> Vector3[TemperatureGradient]: ...
    @overload
    def __mul__(
        self: _Vector3Operators[TemperatureGradient], other: SpecificHeatCapacity
    ) -> Vector3[Acceleration]: ...
    @overload
    def __mul__(
        self: _Vector3Operators[TemperatureGradient], other: ThermalConductivity
    ) -> Vector3[HeatFlux]: ...
    @overload
    def __mul__(
        self: _Vector3Operators[TemperatureGradient], other: Velocity
    ) -> Vector3[HeatingRate]: ...
    @overload
    def __mul__(
        self: _Vector3Operators[Torque], other: AngularDisplacement
    ) -> Vector3[Energy]: ...
    @overload
    def __mul__(
        self: _Vector3Operators[Torque], other: AngularVelocity
    ) -> Vector3[Power]: ...
    @overload
    def __mul__(
        self: _Vector3Operators[Torque], other: Proportion
    ) -> Vector3[Torque]: ...
    @overload
    def __mul__(
        self: _Vector3Operators[Torque], other: Time
    ) -> Vector3[AngularMomentum]: ...
    @overload
    def __mul__(
        self: _Vector3Operators[Velocity], other: Acceleration
    ) -> Vector3[SpecificPower]: ...
    @overload
    def __mul__(
        self: _Vector3Operators[Velocity], other: AngularVelocity
    ) -> Vector3[Acceleration]: ...
    @overload
    def __mul__(
        self: _Vector3Operators[Velocity], other: Area
    ) -> Vector3[VolumetricFlowRate]: ...
    @overload
    def __mul__(
        self: _Vector3Operators[Velocity], other: DynamicViscosity
    ) -> Vector3[SurfaceTension]: ...
    @overload
    def __mul__(
        self: _Vector3Operators[Velocity], other: EnergyDensity
    ) -> Vector3[HeatFlux]: ...
    @overload
    def __mul__(self: _Vector3Operators[Velocity], other: Force) -> Vector3[Power]: ...
    @overload
    def __mul__(
        self: _Vector3Operators[Velocity], other: Frequency
    ) -> Vector3[Acceleration]: ...
    @overload
    def __mul__(
        self: _Vector3Operators[Velocity], other: FrequencySquared
    ) -> Vector3[Jerk]: ...
    @overload
    def __mul__(
        self: _Vector3Operators[Velocity], other: Impulse
    ) -> Vector3[Energy]: ...
    @overload
    def __mul__(
        self: _Vector3Operators[Velocity], other: Inductance
    ) -> Vector3[ElectricalResistivity]: ...
    @overload
    def __mul__(
        self: _Vector3Operators[Velocity], other: Length
    ) -> Vector3[KinematicViscosity]: ...
    @overload
    def __mul__(
        self: _Vector3Operators[Velocity], other: LinearChargeDensity
    ) -> Vector3[Current]: ...
    @overload
    def __mul__(
        self: _Vector3Operators[Velocity], other: MagneticFluxDensity
    ) -> Vector3[ElectricFieldStrength]: ...
    @overload
    def __mul__(
        self: _Vector3Operators[Velocity], other: Mass
    ) -> Vector3[Momentum]: ...
    @overload
    def __mul__(
        self: _Vector3Operators[Velocity], other: MassFlowRate
    ) -> Vector3[Force]: ...
    @overload
    def __mul__(
        self: _Vector3Operators[Velocity], other: Momentum
    ) -> Vector3[Energy]: ...
    @overload
    def __mul__(
        self: _Vector3Operators[Velocity], other: Permeability
    ) -> Vector3[Resistance]: ...
    @overload
    def __mul__(
        self: _Vector3Operators[Velocity], other: Permittivity
    ) -> Vector3[Conductance]: ...
    @overload
    def __mul__(
        self: _Vector3Operators[Velocity], other: Pressure
    ) -> Vector3[HeatFlux]: ...
    @overload
    def __mul__(
        self: _Vector3Operators[Velocity], other: Proportion
    ) -> Vector3[Velocity]: ...
    @overload
    def __mul__(
        self: _Vector3Operators[Velocity], other: SurfaceChargeDensity
    ) -> Vector3[MagneticFieldStrength]: ...
    @overload
    def __mul__(
        self: _Vector3Operators[Velocity], other: TemperatureGradient
    ) -> Vector3[HeatingRate]: ...
    @overload
    def __mul__(self: _Vector3Operators[Velocity], other: Time) -> Vector3[Length]: ...
    @overload
    def __mul__(
        self: _Vector3Operators[Velocity], other: Velocity
    ) -> Vector3[VelocitySquared]: ...
    @overload
    def __mul__(
        self: _Vector3Operators[Velocity], other: VolumeChargeDensity
    ) -> Vector3[CurrentDensity]: ...
    @overload
    def __mul__(
        self: _Vector3Operators[Voltage], other: Capacitance
    ) -> Vector3[Charge]: ...
    @overload
    def __mul__(self: _Vector3Operators[Voltage], other: Charge) -> Vector3[Energy]: ...
    @overload
    def __mul__(
        self: _Vector3Operators[Voltage], other: Conductance
    ) -> Vector3[Current]: ...
    @overload
    def __mul__(self: _Vector3Operators[Voltage], other: Current) -> Vector3[Power]: ...
    @overload
    def __mul__(
        self: _Vector3Operators[Voltage], other: CurrentDensity
    ) -> Vector3[HeatFlux]: ...
    @overload
    def __mul__(
        self: _Vector3Operators[Voltage], other: ElectricalConductivity
    ) -> Vector3[MagneticFieldStrength]: ...
    @overload
    def __mul__(
        self: _Vector3Operators[Voltage], other: LinearChargeDensity
    ) -> Vector3[Force]: ...
    @overload
    def __mul__(
        self: _Vector3Operators[Voltage], other: MolarCharge
    ) -> Vector3[MolarEnergy]: ...
    @overload
    def __mul__(
        self: _Vector3Operators[Voltage], other: Permittivity
    ) -> Vector3[LinearChargeDensity]: ...
    @overload
    def __mul__(
        self: _Vector3Operators[Voltage], other: Proportion
    ) -> Vector3[Voltage]: ...
    @overload
    def __mul__(
        self: _Vector3Operators[Voltage], other: SpecificCurrent
    ) -> Vector3[SpecificPower]: ...
    @overload
    def __mul__(
        self: _Vector3Operators[Voltage], other: SurfaceChargeDensity
    ) -> Vector3[SurfaceTension]: ...
    @overload
    def __mul__(
        self: _Vector3Operators[Voltage], other: Time
    ) -> Vector3[MagneticFlux]: ...
    @overload
    def __mul__(
        self: _Vector3Operators[Voltage], other: Voltage
    ) -> Vector3[VoltageSquared]: ...
    @overload
    def __mul__(self, other: Numeric | Proportion) -> Self: ...
    def __mul__(self, other: Any) -> Any:
        return self._operate("__mul__", other)

    @overload
    def __rmul__(
        self: _Vector3Operators[Acceleration], other: DynamicViscosity
    ) -> Vector3[HeatFlux]: ...
    @overload
    def __rmul__(
        self: _Vector3Operators[Acceleration], other: FirstMomentOfMass
    ) -> Vector3[Energy]: ...
    @overload
    def __rmul__(
        self: _Vector3Operators[Acceleration], other: Frequency
    ) -> Vector3[Jerk]: ...
    @overload
    def __rmul__(
        self: _Vector3Operators[Acceleration], other: FrequencySquared
    ) -> Vector3[Snap]: ...
    @overload
    def __rmul__(
        self: _Vector3Operators[Acceleration], other: Impulse
    ) -> Vector3[Power]: ...
    @overload
    def __rmul__(
        self: _Vector3Operators[Acceleration], other: Length
    ) -> Vector3[SpecificEnergy]: ...
    @overload
    def __rmul__(
        self: _Vector3Operators[Acceleration], other: Mass
    ) -> Vector3[Force]: ...
    @overload
    def __rmul__(
        self: _Vector3Operators[Acceleration], other: Momentum
    ) -> Vector3[Power]: ...
    @overload
    def __rmul__(
        self: _Vector3Operators[Acceleration], other: Proportion
    ) -> Vector3[Acceleration]: ...
    @overload
    def __rmul__(
        self: _Vector3Operators[Acceleration], other: Time
    ) -> Vector3[Velocity]: ...
    @overload
    def __rmul__(
        self: _Vector3Operators[Acceleration], other: TimeSquared
    ) -> Vector3[Length]: ...
    @overload
    def __rmul__(
        self: _Vector3Operators[Acceleration], other: Velocity
    ) -> Vector3[SpecificPower]: ...
    @overload
    def __rmul__(
        self: _Vector3Operators[AngularAcceleration], other: AngularDisplacement
    ) -> Vector3[AngularVelocitySquared]: ...
    @overload
    def __rmul__(
        self: _Vector3Operators[AngularAcceleration], other: AngularMomentum
    ) -> Vector3[Power]: ...
    @overload
    def __rmul__(
        self: _Vector3Operators[AngularAcceleration], other: Frequency
    ) -> Vector3[AngularJerk]: ...
    @overload
    def __rmul__(
        self: _Vector3Operators[AngularAcceleration], other: Length
    ) -> Vector3[Acceleration]: ...
    @overload
    def __rmul__(
        self: _Vector3Operators[AngularAcceleration], other: MomentOfInertia
    ) -> Vector3[Torque]: ...
    @overload
    def __rmul__(
        self: _Vector3Operators[AngularAcceleration], other: Proportion
    ) -> Vector3[AngularAcceleration]: ...
    @overload
    def __rmul__(
        self: _Vector3Operators[AngularAcceleration], other: Time
    ) -> Vector3[AngularVelocity]: ...
    @overload
    def __rmul__(
        self: _Vector3Operators[AngularAcceleration], other: TimeSquared
    ) -> Vector3[AngularDisplacement]: ...
    @overload
    def __rmul__(
        self: _Vector3Operators[AngularMomentum], other: AngularAcceleration
    ) -> Vector3[Power]: ...
    @overload
    def __rmul__(
        self: _Vector3Operators[AngularMomentum], other: AngularVelocity
    ) -> Vector3[Energy]: ...
    @overload
    def __rmul__(
        self: _Vector3Operators[AngularMomentum], other: Frequency
    ) -> Vector3[Torque]: ...
    @overload
    def __rmul__(
        self: _Vector3Operators[AngularMomentum], other: Proportion
    ) -> Vector3[AngularMomentum]: ...
    @overload
    def __rmul__(
        self: _Vector3Operators[AngularVelocity], other: AngularMomentum
    ) -> Vector3[Energy]: ...
    @overload
    def __rmul__(
        self: _Vector3Operators[AngularVelocity], other: AngularVelocity
    ) -> Vector3[AngularVelocitySquared]: ...
    @overload
    def __rmul__(
        self: _Vector3Operators[AngularVelocity], other: FirstMomentOfMass
    ) -> Vector3[Momentum]: ...
    @overload
    def __rmul__(
        self: _Vector3Operators[AngularVelocity], other: Frequency
    ) -> Vector3[AngularAcceleration]: ...
    @overload
    def __rmul__(
        self: _Vector3Operators[AngularVelocity], other: FrequencySquared
    ) -> Vector3[AngularJerk]: ...
    @overload
    def __rmul__(
        self: _Vector3Operators[AngularVelocity], other: Length
    ) -> Vector3[Velocity]: ...
    @overload
    def __rmul__(
        self: _Vector3Operators[AngularVelocity], other: MomentOfInertia
    ) -> Vector3[AngularMomentum]: ...
    @overload
    def __rmul__(
        self: _Vector3Operators[AngularVelocity], other: Momentum
    ) -> Vector3[Force]: ...
    @overload
    def __rmul__(
        self: _Vector3Operators[AngularVelocity], other: Proportion
    ) -> Vector3[AngularVelocity]: ...
    @overload
    def __rmul__(
        self: _Vector3Operators[AngularVelocity], other: Time
    ) -> Vector3[AngularDisplacement]: ...
    @overload
    def __rmul__(
        self: _Vector3Operators[AngularVelocity], other: Torque
    ) -> Vector3[Power]: ...
    @overload
    def __rmul__(
        self: _Vector3Operators[AngularVelocity], other: Velocity
    ) -> Vector3[Acceleration]: ...
    @overload
    def __rmul__(
        self: _Vector3Operators[Current], other: Current
    ) -> Vector3[CurrentSquared]: ...
    @overload
    def __rmul__(
        self: _Vector3Operators[Current], other: Inductance
    ) -> Vector3[MagneticFlux]: ...
    @overload
    def __rmul__(
        self: _Vector3Operators[Current], other: MagneticFlux
    ) -> Vector3[Energy]: ...
    @overload
    def __rmul__(
        self: _Vector3Operators[Current], other: MagneticFluxDensity
    ) -> Vector3[SurfaceTension]: ...
    @overload
    def __rmul__(
        self: _Vector3Operators[Current], other: Proportion
    ) -> Vector3[Current]: ...
    @overload
    def __rmul__(
        self: _Vector3Operators[Current], other: ReciprocalArea
    ) -> Vector3[CurrentDensity]: ...
    @overload
    def __rmul__(
        self: _Vector3Operators[Current], other: Resistance
    ) -> Vector3[Voltage]: ...
    @overload
    def __rmul__(
        self: _Vector3Operators[Current], other: ResistancePerLength
    ) -> Vector3[ElectricFieldStrength]: ...
    @overload
    def __rmul__(self: _Vector3Operators[Current], other: Time) -> Vector3[Charge]: ...
    @overload
    def __rmul__(
        self: _Vector3Operators[Current], other: Voltage
    ) -> Vector3[Power]: ...
    @overload
    def __rmul__(
        self: _Vector3Operators[CurrentDensity], other: Area
    ) -> Vector3[Current]: ...
    @overload
    def __rmul__(
        self: _Vector3Operators[CurrentDensity], other: ElectricalResistivity
    ) -> Vector3[ElectricFieldStrength]: ...
    @overload
    def __rmul__(
        self: _Vector3Operators[CurrentDensity], other: Inductance
    ) -> Vector3[MagneticFluxDensity]: ...
    @overload
    def __rmul__(
        self: _Vector3Operators[CurrentDensity], other: Length
    ) -> Vector3[MagneticFieldStrength]: ...
    @overload
    def __rmul__(
        self: _Vector3Operators[CurrentDensity], other: MagneticFlux
    ) -> Vector3[SurfaceTension]: ...
    @overload
    def __rmul__(
        self: _Vector3Operators[CurrentDensity], other: Proportion
    ) -> Vector3[CurrentDensity]: ...
    @overload
    def __rmul__(
        self: _Vector3Operators[CurrentDensity], other: Time
    ) -> Vector3[SurfaceChargeDensity]: ...
    @overload
    def __rmul__(
        self: _Vector3Operators[CurrentDensity], other: Voltage
    ) -> Vector3[HeatFlux]: ...
    @overload
    def __rmul__(
        self: _Vector3Operators[ElectricFieldStrength], other: Capacitance
    ) -> Vector3[LinearChargeDensity]: ...
    @overload
    def __rmul__(
        self: _Vector3Operators[ElectricFieldStrength], other: Charge
    ) -> Vector3[Force]: ...
    @overload
    def __rmul__(
        self: _Vector3Operators[ElectricFieldStrength], other: Conductance
    ) -> Vector3[MagneticFieldStrength]: ...
    @overload
    def __rmul__(
        self: _Vector3Operators[ElectricFieldStrength], other: ElectricFieldStrength
    ) -> Vector3[ElectricFieldStrengthSquared]: ...
    @overload
    def __rmul__(
        self: _Vector3Operators[ElectricFieldStrength], other: ElectricFluxDensity
    ) -> Vector3[EnergyDensity]: ...
    @overload
    def __rmul__(
        self: _Vector3Operators[ElectricFieldStrength], other: ElectricalConductivity
    ) -> Vector3[CurrentDensity]: ...
    @overload
    def __rmul__(
        self: _Vector3Operators[ElectricFieldStrength], other: Length
    ) -> Vector3[Voltage]: ...
    @overload
    def __rmul__(
        self: _Vector3Operators[ElectricFieldStrength], other: LinearChargeDensity
    ) -> Vector3[SurfaceTension]: ...
    @overload
    def __rmul__(
        self: _Vector3Operators[ElectricFieldStrength], other: MagneticFieldStrength
    ) -> Vector3[HeatFlux]: ...
    @overload
    def __rmul__(
        self: _Vector3Operators[ElectricFieldStrength], other: Permittivity
    ) -> Vector3[ElectricFluxDensity]: ...
    @overload
    def __rmul__(
        self: _Vector3Operators[ElectricFieldStrength], other: Proportion
    ) -> Vector3[ElectricFieldStrength]: ...
    @overload
    def __rmul__(
        self: _Vector3Operators[ElectricFieldStrength], other: SpecificCharge
    ) -> Vector3[Acceleration]: ...
    @overload
    def __rmul__(
        self: _Vector3Operators[ElectricFieldStrength], other: SpecificCurrent
    ) -> Vector3[Jerk]: ...
    @overload
    def __rmul__(
        self: _Vector3Operators[ElectricFluxDensity], other: Area
    ) -> Vector3[Charge]: ...
    @overload
    def __rmul__(
        self: _Vector3Operators[ElectricFluxDensity], other: ElectricFieldStrength
    ) -> Vector3[EnergyDensity]: ...
    @overload
    def __rmul__(
        self: _Vector3Operators[ElectricFluxDensity], other: Proportion
    ) -> Vector3[ElectricFluxDensity]: ...
    @overload
    def __rmul__(
        self: _Vector3Operators[FirstMomentOfMass], other: Acceleration
    ) -> Vector3[Energy]: ...
    @overload
    def __rmul__(
        self: _Vector3Operators[FirstMomentOfMass], other: AngularVelocity
    ) -> Vector3[Momentum]: ...
    @overload
    def __rmul__(
        self: _Vector3Operators[FirstMomentOfMass], other: FrequencySquared
    ) -> Vector3[Force]: ...
    @overload
    def __rmul__(
        self: _Vector3Operators[FirstMomentOfMass], other: Jerk
    ) -> Vector3[Power]: ...
    @overload
    def __rmul__(
        self: _Vector3Operators[FirstMomentOfMass], other: Length
    ) -> Vector3[MomentOfInertia]: ...
    @overload
    def __rmul__(
        self: _Vector3Operators[FirstMomentOfMass], other: Proportion
    ) -> Vector3[FirstMomentOfMass]: ...
    @overload
    def __rmul__(
        self: _Vector3Operators[FirstMomentOfMass], other: SpecificActivity
    ) -> Vector3[Velocity]: ...
    @overload
    def __rmul__(
        self: _Vector3Operators[FirstMomentOfMass], other: SurfaceActivity
    ) -> Vector3[DynamicViscosity]: ...
    @overload
    def __rmul__(self: _Vector3Operators[Force], other: Length) -> Vector3[Energy]: ...
    @overload
    def __rmul__(
        self: _Vector3Operators[Force], other: Proportion
    ) -> Vector3[Force]: ...
    @overload
    def __rmul__(
        self: _Vector3Operators[Force], other: SpecificActivity
    ) -> Vector3[Jerk]: ...
    @overload
    def __rmul__(self: _Vector3Operators[Force], other: Time) -> Vector3[Impulse]: ...
    @overload
    def __rmul__(
        self: _Vector3Operators[Force], other: TimeSquared
    ) -> Vector3[FirstMomentOfMass]: ...
    @overload
    def __rmul__(self: _Vector3Operators[Force], other: Velocity) -> Vector3[Power]: ...
    @overload
    def __rmul__(
        self: _Vector3Operators[Impulse], other: Acceleration
    ) -> Vector3[Power]: ...
    @overload
    def __rmul__(
        self: _Vector3Operators[Impulse], other: Frequency
    ) -> Vector3[Force]: ...
    @overload
    def __rmul__(
        self: _Vector3Operators[Impulse], other: Proportion
    ) -> Vector3[Impulse]: ...
    @overload
    def __rmul__(
        self: _Vector3Operators[Impulse], other: ReciprocalArea
    ) -> Vector3[DynamicViscosity]: ...
    @overload
    def __rmul__(
        self: _Vector3Operators[Impulse], other: SpecificActivity
    ) -> Vector3[Acceleration]: ...
    @overload
    def __rmul__(
        self: _Vector3Operators[Impulse], other: Time
    ) -> Vector3[FirstMomentOfMass]: ...
    @overload
    def __rmul__(
        self: _Vector3Operators[Impulse], other: Velocity
    ) -> Vector3[Energy]: ...
    @overload
    def __rmul__(
        self: _Vector3Operators[Jerk], other: FirstMomentOfMass
    ) -> Vector3[Power]: ...
    @overload
    def __rmul__(self: _Vector3Operators[Jerk], other: Frequency) -> Vector3[Snap]: ...
    @overload
    def __rmul__(
        self: _Vector3Operators[Jerk], other: Length
    ) -> Vector3[SpecificPower]: ...
    @overload
    def __rmul__(self: _Vector3Operators[Jerk], other: Proportion) -> Vector3[Jerk]: ...
    @overload
    def __rmul__(
        self: _Vector3Operators[Jerk], other: Time
    ) -> Vector3[Acceleration]: ...
    @overload
    def __rmul__(
        self: _Vector3Operators[Jerk], other: TimeCubed
    ) -> Vector3[Length]: ...
    @overload
    def __rmul__(
        self: _Vector3Operators[Jerk], other: TimeSquared
    ) -> Vector3[Velocity]: ...
    @overload
    def __rmul__(
        self: _Vector3Operators[Length], other: Acceleration
    ) -> Vector3[SpecificEnergy]: ...
    @overload
    def __rmul__(
        self: _Vector3Operators[Length], other: ActivityConcentration
    ) -> Vector3[SurfaceActivity]: ...
    @overload
    def __rmul__(
        self: _Vector3Operators[Length], other: AngularAcceleration
    ) -> Vector3[Acceleration]: ...
    @overload
    def __rmul__(
        self: _Vector3Operators[Length], other: AngularDisplacement
    ) -> Vector3[Length]: ...
    @overload
    def __rmul__(
        self: _Vector3Operators[Length], other: AngularJerk
    ) -> Vector3[Jerk]: ...
    @overload
    def __rmul__(
        self: _Vector3Operators[Length], other: AngularVelocity
    ) -> Vector3[Velocity]: ...
    @overload
    def __rmul__(
        self: _Vector3Operators[Length], other: AngularVelocitySquared
    ) -> Vector3[Acceleration]: ...
    @overload
    def __rmul__(self: _Vector3Operators[Length], other: Area) -> Vector3[Volume]: ...
    @overload
    def __rmul__(
        self: _Vector3Operators[Length], other: CurrentDensity
    ) -> Vector3[MagneticFieldStrength]: ...
    @overload
    def __rmul__(
        self: _Vector3Operators[Length], other: DynamicViscosity
    ) -> Vector3[MassFlowRate]: ...
    @overload
    def __rmul__(
        self: _Vector3Operators[Length], other: ElectricFieldStrength
    ) -> Vector3[Voltage]: ...
    @overload
    def __rmul__(
        self: _Vector3Operators[Length], other: ElectricalConductivity
    ) -> Vector3[Conductance]: ...
    @overload
    def __rmul__(
        self: _Vector3Operators[Length], other: EnergyDensity
    ) -> Vector3[SurfaceTension]: ...
    @overload
    def __rmul__(
        self: _Vector3Operators[Length], other: FirstMomentOfMass
    ) -> Vector3[MomentOfInertia]: ...
    @overload
    def __rmul__(self: _Vector3Operators[Length], other: Force) -> Vector3[Energy]: ...
    @overload
    def __rmul__(
        self: _Vector3Operators[Length], other: Frequency
    ) -> Vector3[Velocity]: ...
    @overload
    def __rmul__(
        self: _Vector3Operators[Length], other: FrequencyDrift
    ) -> Vector3[Acceleration]: ...
    @overload
    def __rmul__(
        self: _Vector3Operators[Length], other: FrequencySquared
    ) -> Vector3[Acceleration]: ...
    @overload
    def __rmul__(
        self: _Vector3Operators[Length], other: FuelConsumption
    ) -> Vector3[Volume]: ...
    @overload
    def __rmul__(
        self: _Vector3Operators[Length], other: Jerk
    ) -> Vector3[SpecificPower]: ...
    @overload
    def __rmul__(
        self: _Vector3Operators[Length], other: KinematicViscosity
    ) -> Vector3[VolumetricFlowRate]: ...
    @overload
    def __rmul__(self: _Vector3Operators[Length], other: Length) -> Vector3[Area]: ...
    @overload
    def __rmul__(
        self: _Vector3Operators[Length], other: LinearChargeDensity
    ) -> Vector3[Charge]: ...
    @overload
    def __rmul__(
        self: _Vector3Operators[Length], other: MagneticFieldStrength
    ) -> Vector3[Current]: ...
    @overload
    def __rmul__(
        self: _Vector3Operators[Length], other: Mass
    ) -> Vector3[FirstMomentOfMass]: ...
    @overload
    def __rmul__(
        self: _Vector3Operators[Length], other: Permeability
    ) -> Vector3[Inductance]: ...
    @overload
    def __rmul__(
        self: _Vector3Operators[Length], other: Permittivity
    ) -> Vector3[Capacitance]: ...
    @overload
    def __rmul__(
        self: _Vector3Operators[Length], other: Pressure
    ) -> Vector3[SurfaceTension]: ...
    @overload
    def __rmul__(
        self: _Vector3Operators[Length], other: Proportion
    ) -> Vector3[Length]: ...
    @overload
    def __rmul__(
        self: _Vector3Operators[Length], other: Resistance
    ) -> Vector3[ElectricalResistivity]: ...
    @overload
    def __rmul__(
        self: _Vector3Operators[Length], other: ResistancePerLength
    ) -> Vector3[Resistance]: ...
    @overload
    def __rmul__(
        self: _Vector3Operators[Length], other: SurfaceChargeDensity
    ) -> Vector3[LinearChargeDensity]: ...
    @overload
    def __rmul__(
        self: _Vector3Operators[Length], other: SurfaceTension
    ) -> Vector3[Force]: ...
    @overload
    def __rmul__(
        self: _Vector3Operators[Length], other: TemperatureDelta
    ) -> Vector3[LengthTemperature]: ...
    @overload
    def __rmul__(
        self: _Vector3Operators[Length], other: TemperatureGradient
    ) -> Vector3[TemperatureDelta]: ...
    @overload
    def __rmul__(
        self: _Vector3Operators[Length], other: ThermalConductivity
    ) -> Vector3[ThermalConductance]: ...
    @overload
    def __rmul__(
        self: _Vector3Operators[Length], other: Velocity
    ) -> Vector3[KinematicViscosity]: ...
    @overload
    def __rmul__(
        self: _Vector3Operators[Length], other: VolumeChargeDensity
    ) -> Vector3[SurfaceChargeDensity]: ...
    @overload
    def __rmul__(
        self: _Vector3Operators[MagneticFieldStrength], other: ElectricFieldStrength
    ) -> Vector3[HeatFlux]: ...
    @overload
    def __rmul__(
        self: _Vector3Operators[MagneticFieldStrength], other: ElectricalResistivity
    ) -> Vector3[Voltage]: ...
    @overload
    def __rmul__(
        self: _Vector3Operators[MagneticFieldStrength], other: Length
    ) -> Vector3[Current]: ...
    @overload
    def __rmul__(
        self: _Vector3Operators[MagneticFieldStrength], other: MagneticFlux
    ) -> Vector3[Force]: ...
    @overload
    def __rmul__(
        self: _Vector3Operators[MagneticFieldStrength], other: MagneticFluxDensity
    ) -> Vector3[EnergyDensity]: ...
    @overload
    def __rmul__(
        self: _Vector3Operators[MagneticFieldStrength], other: Permeability
    ) -> Vector3[MagneticFluxDensity]: ...
    @overload
    def __rmul__(
        self: _Vector3Operators[MagneticFieldStrength], other: Proportion
    ) -> Vector3[MagneticFieldStrength]: ...
    @overload
    def __rmul__(
        self: _Vector3Operators[MagneticFieldStrength], other: Resistance
    ) -> Vector3[ElectricFieldStrength]: ...
    @overload
    def __rmul__(
        self: _Vector3Operators[MagneticFieldStrength], other: Time
    ) -> Vector3[LinearChargeDensity]: ...
    @overload
    def __rmul__(
        self: _Vector3Operators[MagneticFluxDensity], other: Area
    ) -> Vector3[MagneticFlux]: ...
    @overload
    def __rmul__(
        self: _Vector3Operators[MagneticFluxDensity], other: Charge
    ) -> Vector3[MassFlowRate]: ...
    @overload
    def __rmul__(
        self: _Vector3Operators[MagneticFluxDensity], other: Conductance
    ) -> Vector3[SurfaceChargeDensity]: ...
    @overload
    def __rmul__(
        self: _Vector3Operators[MagneticFluxDensity], other: Current
    ) -> Vector3[SurfaceTension]: ...
    @overload
    def __rmul__(
        self: _Vector3Operators[MagneticFluxDensity], other: ElectricalConductivity
    ) -> Vector3[VolumeChargeDensity]: ...
    @overload
    def __rmul__(
        self: _Vector3Operators[MagneticFluxDensity], other: KinematicViscosity
    ) -> Vector3[Voltage]: ...
    @overload
    def __rmul__(
        self: _Vector3Operators[MagneticFluxDensity], other: LinearChargeDensity
    ) -> Vector3[DynamicViscosity]: ...
    @overload
    def __rmul__(
        self: _Vector3Operators[MagneticFluxDensity], other: MagneticFieldStrength
    ) -> Vector3[EnergyDensity]: ...
    @overload
    def __rmul__(
        self: _Vector3Operators[MagneticFluxDensity], other: Proportion
    ) -> Vector3[MagneticFluxDensity]: ...
    @overload
    def __rmul__(
        self: _Vector3Operators[MagneticFluxDensity], other: SpecificCharge
    ) -> Vector3[Frequency]: ...
    @overload
    def __rmul__(
        self: _Vector3Operators[MagneticFluxDensity], other: SpecificCurrent
    ) -> Vector3[FrequencySquared]: ...
    @overload
    def __rmul__(
        self: _Vector3Operators[MagneticFluxDensity], other: Velocity
    ) -> Vector3[ElectricFieldStrength]: ...
    @overload
    def __rmul__(
        self: _Vector3Operators[Magnetization], other: Proportion
    ) -> Vector3[Magnetization]: ...
    @overload
    def __rmul__(
        self: _Vector3Operators[Momentum], other: Acceleration
    ) -> Vector3[Power]: ...
    @overload
    def __rmul__(
        self: _Vector3Operators[Momentum], other: AngularVelocity
    ) -> Vector3[Force]: ...
    @overload
    def __rmul__(
        self: _Vector3Operators[Momentum], other: Frequency
    ) -> Vector3[Force]: ...
    @overload
    def __rmul__(
        self: _Vector3Operators[Momentum], other: Proportion
    ) -> Vector3[Momentum]: ...
    @overload
    def __rmul__(
        self: _Vector3Operators[Momentum], other: ReciprocalArea
    ) -> Vector3[DynamicViscosity]: ...
    @overload
    def __rmul__(
        self: _Vector3Operators[Momentum], other: SpecificActivity
    ) -> Vector3[Acceleration]: ...
    @overload
    def __rmul__(
        self: _Vector3Operators[Momentum], other: Time
    ) -> Vector3[FirstMomentOfMass]: ...
    @overload
    def __rmul__(
        self: _Vector3Operators[Momentum], other: Velocity
    ) -> Vector3[Energy]: ...
    @overload
    def __rmul__(self: _Vector3Operators[Snap], other: Proportion) -> Vector3[Snap]: ...
    @overload
    def __rmul__(self: _Vector3Operators[Snap], other: Time) -> Vector3[Jerk]: ...
    @overload
    def __rmul__(
        self: _Vector3Operators[Snap], other: TimeCubed
    ) -> Vector3[Velocity]: ...
    @overload
    def __rmul__(
        self: _Vector3Operators[Snap], other: TimeFourthPower
    ) -> Vector3[Length]: ...
    @overload
    def __rmul__(
        self: _Vector3Operators[Snap], other: TimeSquared
    ) -> Vector3[Acceleration]: ...
    @overload
    def __rmul__(
        self: _Vector3Operators[TemperatureGradient], other: Area
    ) -> Vector3[LengthTemperature]: ...
    @overload
    def __rmul__(
        self: _Vector3Operators[TemperatureGradient], other: HeatCapacity
    ) -> Vector3[Force]: ...
    @overload
    def __rmul__(
        self: _Vector3Operators[TemperatureGradient], other: Length
    ) -> Vector3[TemperatureDelta]: ...
    @overload
    def __rmul__(
        self: _Vector3Operators[TemperatureGradient], other: Proportion
    ) -> Vector3[TemperatureGradient]: ...
    @overload
    def __rmul__(
        self: _Vector3Operators[TemperatureGradient], other: SpecificHeatCapacity
    ) -> Vector3[Acceleration]: ...
    @overload
    def __rmul__(
        self: _Vector3Operators[TemperatureGradient], other: ThermalConductivity
    ) -> Vector3[HeatFlux]: ...
    @overload
    def __rmul__(
        self: _Vector3Operators[TemperatureGradient], other: Velocity
    ) -> Vector3[HeatingRate]: ...
    @overload
    def __rmul__(
        self: _Vector3Operators[Torque], other: AngularDisplacement
    ) -> Vector3[Energy]: ...
    @overload
    def __rmul__(
        self: _Vector3Operators[Torque], other: AngularVelocity
    ) -> Vector3[Power]: ...
    @overload
    def __rmul__(
        self: _Vector3Operators[Torque], other: Proportion
    ) -> Vector3[Torque]: ...
    @overload
    def __rmul__(
        self: _Vector3Operators[Torque], other: Time
    ) -> Vector3[AngularMomentum]: ...
    @overload
    def __rmul__(
        self: _Vector3Operators[Velocity], other: Acceleration
    ) -> Vector3[SpecificPower]: ...
    @overload
    def __rmul__(
        self: _Vector3Operators[Velocity], other: AngularVelocity
    ) -> Vector3[Acceleration]: ...
    @overload
    def __rmul__(
        self: _Vector3Operators[Velocity], other: Area
    ) -> Vector3[VolumetricFlowRate]: ...
    @overload
    def __rmul__(
        self: _Vector3Operators[Velocity], other: DynamicViscosity
    ) -> Vector3[SurfaceTension]: ...
    @overload
    def __rmul__(
        self: _Vector3Operators[Velocity], other: EnergyDensity
    ) -> Vector3[HeatFlux]: ...
    @overload
    def __rmul__(self: _Vector3Operators[Velocity], other: Force) -> Vector3[Power]: ...
    @overload
    def __rmul__(
        self: _Vector3Operators[Velocity], other: Frequency
    ) -> Vector3[Acceleration]: ...
    @overload
    def __rmul__(
        self: _Vector3Operators[Velocity], other: FrequencySquared
    ) -> Vector3[Jerk]: ...
    @overload
    def __rmul__(
        self: _Vector3Operators[Velocity], other: Impulse
    ) -> Vector3[Energy]: ...
    @overload
    def __rmul__(
        self: _Vector3Operators[Velocity], other: Inductance
    ) -> Vector3[ElectricalResistivity]: ...
    @overload
    def __rmul__(
        self: _Vector3Operators[Velocity], other: Length
    ) -> Vector3[KinematicViscosity]: ...
    @overload
    def __rmul__(
        self: _Vector3Operators[Velocity], other: LinearChargeDensity
    ) -> Vector3[Current]: ...
    @overload
    def __rmul__(
        self: _Vector3Operators[Velocity], other: MagneticFluxDensity
    ) -> Vector3[ElectricFieldStrength]: ...
    @overload
    def __rmul__(
        self: _Vector3Operators[Velocity], other: Mass
    ) -> Vector3[Momentum]: ...
    @overload
    def __rmul__(
        self: _Vector3Operators[Velocity], other: MassFlowRate
    ) -> Vector3[Force]: ...
    @overload
    def __rmul__(
        self: _Vector3Operators[Velocity], other: Momentum
    ) -> Vector3[Energy]: ...
    @overload
    def __rmul__(
        self: _Vector3Operators[Velocity], other: Permeability
    ) -> Vector3[Resistance]: ...
    @overload
    def __rmul__(
        self: _Vector3Operators[Velocity], other: Permittivity
    ) -> Vector3[Conductance]: ...
    @overload
    def __rmul__(
        self: _Vector3Operators[Velocity], other: Pressure
    ) -> Vector3[HeatFlux]: ...
    @overload
    def __rmul__(
        self: _Vector3Operators[Velocity], other: Proportion
    ) -> Vector3[Velocity]: ...
    @overload
    def __rmul__(
        self: _Vector3Operators[Velocity], other: SurfaceChargeDensity
    ) -> Vector3[MagneticFieldStrength]: ...
    @overload
    def __rmul__(
        self: _Vector3Operators[Velocity], other: TemperatureGradient
    ) -> Vector3[HeatingRate]: ...
    @overload
    def __rmul__(self: _Vector3Operators[Velocity], other: Time) -> Vector3[Length]: ...
    @overload
    def __rmul__(
        self: _Vector3Operators[Velocity], other: Velocity
    ) -> Vector3[VelocitySquared]: ...
    @overload
    def __rmul__(
        self: _Vector3Operators[Velocity], other: VolumeChargeDensity
    ) -> Vector3[CurrentDensity]: ...
    @overload
    def __rmul__(
        self: _Vector3Operators[Voltage], other: Capacitance
    ) -> Vector3[Charge]: ...
    @overload
    def __rmul__(
        self: _Vector3Operators[Voltage], other: Charge
    ) -> Vector3[Energy]: ...
    @overload
    def __rmul__(
        self: _Vector3Operators[Voltage], other: Conductance
    ) -> Vector3[Current]: ...
    @overload
    def __rmul__(
        self: _Vector3Operators[Voltage], other: Current
    ) -> Vector3[Power]: ...
    @overload
    def __rmul__(
        self: _Vector3Operators[Voltage], other: CurrentDensity
    ) -> Vector3[HeatFlux]: ...
    @overload
    def __rmul__(
        self: _Vector3Operators[Voltage], other: ElectricalConductivity
    ) -> Vector3[MagneticFieldStrength]: ...
    @overload
    def __rmul__(
        self: _Vector3Operators[Voltage], other: LinearChargeDensity
    ) -> Vector3[Force]: ...
    @overload
    def __rmul__(
        self: _Vector3Operators[Voltage], other: MolarCharge
    ) -> Vector3[MolarEnergy]: ...
    @overload
    def __rmul__(
        self: _Vector3Operators[Voltage], other: Permittivity
    ) -> Vector3[LinearChargeDensity]: ...
    @overload
    def __rmul__(
        self: _Vector3Operators[Voltage], other: Proportion
    ) -> Vector3[Voltage]: ...
    @overload
    def __rmul__(
        self: _Vector3Operators[Voltage], other: SpecificCurrent
    ) -> Vector3[SpecificPower]: ...
    @overload
    def __rmul__(
        self: _Vector3Operators[Voltage], other: SurfaceChargeDensity
    ) -> Vector3[SurfaceTension]: ...
    @overload
    def __rmul__(
        self: _Vector3Operators[Voltage], other: Time
    ) -> Vector3[MagneticFlux]: ...
    @overload
    def __rmul__(
        self: _Vector3Operators[Voltage], other: Voltage
    ) -> Vector3[VoltageSquared]: ...
    @overload
    def __rmul__(self, other: Numeric | Proportion) -> Self: ...
    def __rmul__(self, other: Any) -> Any:
        return self._operate("__rmul__", other)

    @overload
    def __truediv__(
        self: _Vector3Operators[Acceleration], other: Acceleration
    ) -> Vector3[Proportion]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[Acceleration], other: AngularAcceleration
    ) -> Vector3[Length]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[Acceleration], other: AngularVelocity
    ) -> Vector3[Velocity]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[Acceleration], other: AngularVelocitySquared
    ) -> Vector3[Length]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[Acceleration], other: ElectricFieldStrength
    ) -> Vector3[SpecificCharge]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[Acceleration], other: Frequency
    ) -> Vector3[Velocity]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[Acceleration], other: FrequencyDrift
    ) -> Vector3[Length]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[Acceleration], other: FrequencySquared
    ) -> Vector3[Length]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[Acceleration], other: Impulse
    ) -> Vector3[SpecificActivity]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[Acceleration], other: Jerk
    ) -> Vector3[Time]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[Acceleration], other: Length
    ) -> Vector3[FrequencySquared]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[Acceleration], other: Momentum
    ) -> Vector3[SpecificActivity]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[Acceleration], other: Proportion
    ) -> Vector3[Acceleration]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[Acceleration], other: Snap
    ) -> Vector3[TimeSquared]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[Acceleration], other: SpecificCharge
    ) -> Vector3[ElectricFieldStrength]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[Acceleration], other: SpecificHeatCapacity
    ) -> Vector3[TemperatureGradient]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[Acceleration], other: SurfaceActivity
    ) -> Vector3[VolumetricFlowRate]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[Acceleration], other: TemperatureGradient
    ) -> Vector3[SpecificHeatCapacity]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[Acceleration], other: Time
    ) -> Vector3[Jerk]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[Acceleration], other: TimeSquared
    ) -> Vector3[Snap]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[Acceleration], other: Velocity
    ) -> Vector3[Frequency]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[Acceleration], other: VolumetricFlowRate
    ) -> Vector3[SurfaceActivity]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[AngularAcceleration], other: AngularAcceleration
    ) -> Vector3[Proportion]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[AngularAcceleration], other: AngularDisplacement
    ) -> Vector3[FrequencySquared]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[AngularAcceleration], other: AngularJerk
    ) -> Vector3[Time]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[AngularAcceleration], other: AngularVelocity
    ) -> Vector3[Frequency]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[AngularAcceleration], other: Frequency
    ) -> Vector3[AngularVelocity]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[AngularAcceleration], other: FrequencySquared
    ) -> Vector3[AngularDisplacement]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[AngularAcceleration], other: Proportion
    ) -> Vector3[AngularAcceleration]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[AngularAcceleration], other: Time
    ) -> Vector3[AngularJerk]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[AngularMomentum], other: AngularMomentum
    ) -> Vector3[Proportion]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[AngularMomentum], other: AngularVelocity
    ) -> Vector3[MomentOfInertia]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[AngularMomentum], other: MomentOfInertia
    ) -> Vector3[AngularVelocity]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[AngularMomentum], other: Proportion
    ) -> Vector3[AngularMomentum]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[AngularMomentum], other: Time
    ) -> Vector3[Torque]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[AngularMomentum], other: Torque
    ) -> Vector3[Time]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[AngularVelocity], other: AngularAcceleration
    ) -> Vector3[Time]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[AngularVelocity], other: AngularDisplacement
    ) -> Vector3[Frequency]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[AngularVelocity], other: AngularJerk
    ) -> Vector3[TimeSquared]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[AngularVelocity], other: AngularVelocity
    ) -> Vector3[Proportion]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[AngularVelocity], other: Frequency
    ) -> Vector3[AngularDisplacement]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[AngularVelocity], other: Proportion
    ) -> Vector3[AngularVelocity]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[AngularVelocity], other: Time
    ) -> Vector3[AngularAcceleration]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[AngularVelocity], other: TimeSquared
    ) -> Vector3[AngularJerk]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[Current], other: Area
    ) -> Vector3[CurrentDensity]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[Current], other: Charge
    ) -> Vector3[Frequency]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[Current], other: Conductance
    ) -> Vector3[Voltage]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[Current], other: Current
    ) -> Vector3[Proportion]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[Current], other: CurrentDensity
    ) -> Vector3[Area]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[Current], other: Frequency
    ) -> Vector3[Charge]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[Current], other: KinematicViscosity
    ) -> Vector3[SurfaceChargeDensity]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[Current], other: Length
    ) -> Vector3[MagneticFieldStrength]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[Current], other: LinearChargeDensity
    ) -> Vector3[Velocity]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[Current], other: MagneticFieldStrength
    ) -> Vector3[Length]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[Current], other: Mass
    ) -> Vector3[SpecificCurrent]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[Current], other: MassFlowRate
    ) -> Vector3[SpecificCharge]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[Current], other: MolarCharge
    ) -> Vector3[MolarFlowRate]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[Current], other: MolarFlowRate
    ) -> Vector3[MolarCharge]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[Current], other: Proportion
    ) -> Vector3[Current]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[Current], other: SpecificCharge
    ) -> Vector3[MassFlowRate]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[Current], other: SpecificCurrent
    ) -> Vector3[Mass]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[Current], other: SurfaceChargeDensity
    ) -> Vector3[KinematicViscosity]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[Current], other: Velocity
    ) -> Vector3[LinearChargeDensity]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[Current], other: Voltage
    ) -> Vector3[Conductance]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[Current], other: VolumeChargeDensity
    ) -> Vector3[VolumetricFlowRate]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[Current], other: VolumetricFlowRate
    ) -> Vector3[VolumeChargeDensity]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[CurrentDensity], other: Charge
    ) -> Vector3[SurfaceActivity]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[CurrentDensity], other: Current
    ) -> Vector3[ReciprocalArea]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[CurrentDensity], other: CurrentDensity
    ) -> Vector3[Proportion]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[CurrentDensity], other: ElectricFieldStrength
    ) -> Vector3[ElectricalConductivity]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[CurrentDensity], other: ElectricalConductivity
    ) -> Vector3[ElectricFieldStrength]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[CurrentDensity], other: Frequency
    ) -> Vector3[SurfaceChargeDensity]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[CurrentDensity], other: Proportion
    ) -> Vector3[CurrentDensity]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[CurrentDensity], other: ReciprocalArea
    ) -> Vector3[Current]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[CurrentDensity], other: SurfaceActivity
    ) -> Vector3[Charge]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[CurrentDensity], other: SurfaceChargeDensity
    ) -> Vector3[Frequency]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[CurrentDensity], other: Velocity
    ) -> Vector3[VolumeChargeDensity]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[CurrentDensity], other: VolumeChargeDensity
    ) -> Vector3[Velocity]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[ElectricFieldStrength], other: Current
    ) -> Vector3[ResistancePerLength]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[ElectricFieldStrength], other: CurrentDensity
    ) -> Vector3[ElectricalResistivity]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[ElectricFieldStrength], other: ElectricFieldStrength
    ) -> Vector3[Proportion]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[ElectricFieldStrength], other: ElectricalResistivity
    ) -> Vector3[CurrentDensity]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[ElectricFieldStrength], other: MagneticFieldStrength
    ) -> Vector3[Resistance]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[ElectricFieldStrength], other: MagneticFluxDensity
    ) -> Vector3[Velocity]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[ElectricFieldStrength], other: Proportion
    ) -> Vector3[ElectricFieldStrength]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[ElectricFieldStrength], other: Resistance
    ) -> Vector3[MagneticFieldStrength]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[ElectricFieldStrength], other: ResistancePerLength
    ) -> Vector3[Current]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[ElectricFieldStrength], other: Velocity
    ) -> Vector3[MagneticFluxDensity]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[ElectricFluxDensity], other: ElectricFieldStrength
    ) -> Vector3[Permittivity]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[ElectricFluxDensity], other: ElectricFluxDensity
    ) -> Vector3[Proportion]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[ElectricFluxDensity], other: Permittivity
    ) -> Vector3[ElectricFieldStrength]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[ElectricFluxDensity], other: Proportion
    ) -> Vector3[ElectricFluxDensity]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[FirstMomentOfMass], other: FirstMomentOfMass
    ) -> Vector3[Proportion]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[FirstMomentOfMass], other: Force
    ) -> Vector3[TimeSquared]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[FirstMomentOfMass], other: Impulse
    ) -> Vector3[Time]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[FirstMomentOfMass], other: Length
    ) -> Vector3[Mass]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[FirstMomentOfMass], other: Mass
    ) -> Vector3[Length]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[FirstMomentOfMass], other: Momentum
    ) -> Vector3[Time]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[FirstMomentOfMass], other: Proportion
    ) -> Vector3[FirstMomentOfMass]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[FirstMomentOfMass], other: TimeSquared
    ) -> Vector3[Force]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[Force], other: Acceleration
    ) -> Vector3[Mass]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[Force], other: AngularVelocity
    ) -> Vector3[Momentum]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[Force], other: Area
    ) -> Vector3[Pressure]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[Force], other: Charge
    ) -> Vector3[ElectricFieldStrength]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[Force], other: CurrentSquared
    ) -> Vector3[Permeability]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[Force], other: DynamicViscosity
    ) -> Vector3[KinematicViscosity]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[Force], other: ElectricFieldStrength
    ) -> Vector3[Charge]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[Force], other: EnergyDensity
    ) -> Vector3[Area]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[Force], other: FirstMomentOfMass
    ) -> Vector3[FrequencySquared]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[Force], other: Force
    ) -> Vector3[Proportion]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[Force], other: Frequency
    ) -> Vector3[Impulse]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[Force], other: FrequencySquared
    ) -> Vector3[FirstMomentOfMass]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[Force], other: HeatCapacity
    ) -> Vector3[TemperatureGradient]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[Force], other: Impulse
    ) -> Vector3[Frequency]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[Force], other: KinematicViscosity
    ) -> Vector3[DynamicViscosity]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[Force], other: Length
    ) -> Vector3[SurfaceTension]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[Force], other: LinearChargeDensity
    ) -> Vector3[Voltage]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[Force], other: MagneticFieldStrength
    ) -> Vector3[MagneticFlux]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[Force], other: MagneticFlux
    ) -> Vector3[MagneticFieldStrength]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[Force], other: Mass
    ) -> Vector3[Acceleration]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[Force], other: MassFlowRate
    ) -> Vector3[Velocity]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[Force], other: Momentum
    ) -> Vector3[Frequency]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[Force], other: Permeability
    ) -> Vector3[CurrentSquared]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[Force], other: Permittivity
    ) -> Vector3[VoltageSquared]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[Force], other: Pressure
    ) -> Vector3[Area]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[Force], other: Proportion
    ) -> Vector3[Force]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[Force], other: SurfaceTension
    ) -> Vector3[Length]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[Force], other: TemperatureGradient
    ) -> Vector3[HeatCapacity]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[Force], other: Velocity
    ) -> Vector3[MassFlowRate]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[Force], other: Voltage
    ) -> Vector3[LinearChargeDensity]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[Force], other: VoltageSquared
    ) -> Vector3[Permittivity]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[Impulse], other: Area
    ) -> Vector3[DynamicViscosity]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[Impulse], other: DynamicViscosity
    ) -> Vector3[Area]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[Impulse], other: FirstMomentOfMass
    ) -> Vector3[Frequency]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[Impulse], other: Force
    ) -> Vector3[Time]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[Impulse], other: Frequency
    ) -> Vector3[FirstMomentOfMass]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[Impulse], other: Impulse
    ) -> Vector3[Proportion]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[Impulse], other: Length
    ) -> Vector3[MassFlowRate]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[Impulse], other: LinearChargeDensity
    ) -> Vector3[MagneticFlux]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[Impulse], other: MagneticFlux
    ) -> Vector3[LinearChargeDensity]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[Impulse], other: Mass
    ) -> Vector3[Velocity]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[Impulse], other: MassFlowRate
    ) -> Vector3[Length]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[Impulse], other: Momentum
    ) -> Vector3[Proportion]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[Impulse], other: Proportion
    ) -> Vector3[Impulse]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[Impulse], other: Time
    ) -> Vector3[Force]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[Impulse], other: Velocity
    ) -> Vector3[Mass]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[Jerk], other: Acceleration
    ) -> Vector3[Frequency]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[Jerk], other: AngularJerk
    ) -> Vector3[Length]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[Jerk], other: ElectricFieldStrength
    ) -> Vector3[SpecificCurrent]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[Jerk], other: Force
    ) -> Vector3[SpecificActivity]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[Jerk], other: Frequency
    ) -> Vector3[Acceleration]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[Jerk], other: FrequencySquared
    ) -> Vector3[Velocity]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[Jerk], other: Jerk
    ) -> Vector3[Proportion]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[Jerk], other: Proportion
    ) -> Vector3[Jerk]: ...
    @overload
    def __truediv__(self: _Vector3Operators[Jerk], other: Snap) -> Vector3[Time]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[Jerk], other: SpecificActivity
    ) -> Vector3[Force]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[Jerk], other: SpecificCurrent
    ) -> Vector3[ElectricFieldStrength]: ...
    @overload
    def __truediv__(self: _Vector3Operators[Jerk], other: Time) -> Vector3[Snap]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[Jerk], other: Velocity
    ) -> Vector3[FrequencySquared]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[Length], other: Acceleration
    ) -> Vector3[TimeSquared]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[Length], other: AngularDisplacement
    ) -> Vector3[Length]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[Length], other: Conductance
    ) -> Vector3[ElectricalResistivity]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[Length], other: ElectricalResistivity
    ) -> Vector3[Conductance]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[Length], other: FuelEconomy
    ) -> Vector3[Volume]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[Length], other: Jerk
    ) -> Vector3[TimeCubed]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[Length], other: Length
    ) -> Vector3[Proportion]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[Length], other: LengthTemperature
    ) -> Vector3[ReciprocalTemperature]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[Length], other: Proportion
    ) -> Vector3[Length]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[Length], other: ReciprocalArea
    ) -> Vector3[Volume]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[Length], other: ReciprocalTemperature
    ) -> Vector3[LengthTemperature]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[Length], other: Snap
    ) -> Vector3[TimeFourthPower]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[Length], other: Time
    ) -> Vector3[Velocity]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[Length], other: TimeCubed
    ) -> Vector3[Jerk]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[Length], other: TimeFourthPower
    ) -> Vector3[Snap]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[Length], other: TimeSquared
    ) -> Vector3[Acceleration]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[Length], other: Velocity
    ) -> Vector3[Time]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[Length], other: Volume
    ) -> Vector3[ReciprocalArea]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[MagneticFieldStrength], other: Conductance
    ) -> Vector3[ElectricFieldStrength]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[MagneticFieldStrength], other: CurrentDensity
    ) -> Vector3[Length]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[MagneticFieldStrength], other: DynamicViscosity
    ) -> Vector3[SpecificCharge]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[MagneticFieldStrength], other: ElectricFieldStrength
    ) -> Vector3[Conductance]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[MagneticFieldStrength], other: ElectricalConductivity
    ) -> Vector3[Voltage]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[MagneticFieldStrength], other: Frequency
    ) -> Vector3[LinearChargeDensity]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[MagneticFieldStrength], other: KinematicViscosity
    ) -> Vector3[VolumeChargeDensity]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[MagneticFieldStrength], other: Length
    ) -> Vector3[CurrentDensity]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[MagneticFieldStrength], other: LinearChargeDensity
    ) -> Vector3[Frequency]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[MagneticFieldStrength], other: MagneticFieldStrength
    ) -> Vector3[Proportion]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[MagneticFieldStrength], other: Proportion
    ) -> Vector3[MagneticFieldStrength]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[MagneticFieldStrength], other: SpecificCharge
    ) -> Vector3[DynamicViscosity]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[MagneticFieldStrength], other: SurfaceChargeDensity
    ) -> Vector3[Velocity]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[MagneticFieldStrength], other: Velocity
    ) -> Vector3[SurfaceChargeDensity]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[MagneticFieldStrength], other: Voltage
    ) -> Vector3[ElectricalConductivity]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[MagneticFieldStrength], other: VolumeChargeDensity
    ) -> Vector3[KinematicViscosity]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[MagneticFluxDensity], other: CurrentDensity
    ) -> Vector3[Inductance]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[MagneticFluxDensity], other: ElectricalResistivity
    ) -> Vector3[VolumeChargeDensity]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[MagneticFluxDensity], other: Inductance
    ) -> Vector3[CurrentDensity]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[MagneticFluxDensity], other: LinearChargeDensity
    ) -> Vector3[ResistancePerLength]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[MagneticFluxDensity], other: MagneticFieldStrength
    ) -> Vector3[Permeability]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[MagneticFluxDensity], other: MagneticFlux
    ) -> Vector3[ReciprocalArea]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[MagneticFluxDensity], other: MagneticFluxDensity
    ) -> Vector3[Proportion]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[MagneticFluxDensity], other: Permeability
    ) -> Vector3[MagneticFieldStrength]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[MagneticFluxDensity], other: Proportion
    ) -> Vector3[MagneticFluxDensity]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[MagneticFluxDensity], other: ReciprocalArea
    ) -> Vector3[MagneticFlux]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[MagneticFluxDensity], other: Resistance
    ) -> Vector3[SurfaceChargeDensity]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[MagneticFluxDensity], other: ResistancePerLength
    ) -> Vector3[LinearChargeDensity]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[MagneticFluxDensity], other: SurfaceChargeDensity
    ) -> Vector3[Resistance]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[MagneticFluxDensity], other: VolumeChargeDensity
    ) -> Vector3[ElectricalResistivity]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[Magnetization], other: Magnetization
    ) -> Vector3[Proportion]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[Magnetization], other: Proportion
    ) -> Vector3[Magnetization]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[Momentum], other: AngularVelocity
    ) -> Vector3[FirstMomentOfMass]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[Momentum], other: Area
    ) -> Vector3[DynamicViscosity]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[Momentum], other: DynamicViscosity
    ) -> Vector3[Area]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[Momentum], other: FirstMomentOfMass
    ) -> Vector3[Frequency]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[Momentum], other: Force
    ) -> Vector3[Time]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[Momentum], other: Frequency
    ) -> Vector3[FirstMomentOfMass]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[Momentum], other: Impulse
    ) -> Vector3[Proportion]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[Momentum], other: Length
    ) -> Vector3[MassFlowRate]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[Momentum], other: LinearChargeDensity
    ) -> Vector3[MagneticFlux]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[Momentum], other: MagneticFlux
    ) -> Vector3[LinearChargeDensity]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[Momentum], other: Mass
    ) -> Vector3[Velocity]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[Momentum], other: MassFlowRate
    ) -> Vector3[Length]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[Momentum], other: Momentum
    ) -> Vector3[Proportion]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[Momentum], other: Proportion
    ) -> Vector3[Momentum]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[Momentum], other: Time
    ) -> Vector3[Force]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[Momentum], other: Velocity
    ) -> Vector3[Mass]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[Snap], other: Acceleration
    ) -> Vector3[FrequencySquared]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[Snap], other: Frequency
    ) -> Vector3[Jerk]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[Snap], other: FrequencySquared
    ) -> Vector3[Acceleration]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[Snap], other: Jerk
    ) -> Vector3[Frequency]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[Snap], other: Proportion
    ) -> Vector3[Snap]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[Snap], other: Snap
    ) -> Vector3[Proportion]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[TemperatureGradient], other: LengthTemperature
    ) -> Vector3[ReciprocalArea]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[TemperatureGradient], other: Proportion
    ) -> Vector3[TemperatureGradient]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[TemperatureGradient], other: ReciprocalArea
    ) -> Vector3[LengthTemperature]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[TemperatureGradient], other: TemperatureGradient
    ) -> Vector3[Proportion]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[Torque], other: AngularAcceleration
    ) -> Vector3[MomentOfInertia]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[Torque], other: AngularMomentum
    ) -> Vector3[Frequency]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[Torque], other: Force
    ) -> Vector3[Length]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[Torque], other: Frequency
    ) -> Vector3[AngularMomentum]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[Torque], other: Length
    ) -> Vector3[Force]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[Torque], other: MomentOfInertia
    ) -> Vector3[AngularAcceleration]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[Torque], other: Proportion
    ) -> Vector3[Torque]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[Torque], other: Torque
    ) -> Vector3[Proportion]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[Velocity], other: Acceleration
    ) -> Vector3[Time]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[Velocity], other: AngularVelocity
    ) -> Vector3[Length]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[Velocity], other: FirstMomentOfMass
    ) -> Vector3[SpecificActivity]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[Velocity], other: Frequency
    ) -> Vector3[Length]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[Velocity], other: Jerk
    ) -> Vector3[TimeSquared]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[Velocity], other: Length
    ) -> Vector3[Frequency]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[Velocity], other: Proportion
    ) -> Vector3[Velocity]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[Velocity], other: ReciprocalArea
    ) -> Vector3[VolumetricFlowRate]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[Velocity], other: Snap
    ) -> Vector3[TimeCubed]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[Velocity], other: SpecificActivity
    ) -> Vector3[FirstMomentOfMass]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[Velocity], other: SurfaceActivity
    ) -> Vector3[Volume]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[Velocity], other: Time
    ) -> Vector3[Acceleration]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[Velocity], other: TimeCubed
    ) -> Vector3[Snap]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[Velocity], other: TimeSquared
    ) -> Vector3[Jerk]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[Velocity], other: Velocity
    ) -> Vector3[Proportion]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[Velocity], other: Volume
    ) -> Vector3[SurfaceActivity]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[Velocity], other: VolumetricFlowRate
    ) -> Vector3[ReciprocalArea]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[Voltage], other: Current
    ) -> Vector3[Resistance]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[Voltage], other: ElectricFieldStrength
    ) -> Vector3[Length]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[Voltage], other: ElectricalResistivity
    ) -> Vector3[MagneticFieldStrength]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[Voltage], other: Frequency
    ) -> Vector3[MagneticFlux]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[Voltage], other: KinematicViscosity
    ) -> Vector3[MagneticFluxDensity]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[Voltage], other: Length
    ) -> Vector3[ElectricFieldStrength]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[Voltage], other: MagneticFieldStrength
    ) -> Vector3[ElectricalResistivity]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[Voltage], other: MagneticFlux
    ) -> Vector3[Frequency]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[Voltage], other: MagneticFluxDensity
    ) -> Vector3[KinematicViscosity]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[Voltage], other: Proportion
    ) -> Vector3[Voltage]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[Voltage], other: Resistance
    ) -> Vector3[Current]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[Voltage], other: Voltage
    ) -> Vector3[Proportion]: ...
    @overload
    def __truediv__(self, other: Numeric | Proportion) -> Self: ...
    def __truediv__(self, other: Any) -> Any:
        return self._operate("__truediv__", other)

    @overload
    def cross(
        self: _Vector3Operators[AngularVelocity], other: Vector3[Length]
    ) -> Vector3[Velocity]: ...
    @overload
    def cross(
        self: _Vector3Operators[Length], other: Vector3[Force]
    ) -> Vector3[Torque]: ...
    @overload
    def cross(
        self: _Vector3Operators[Length], other: Vector3[Length]
    ) -> Vector3[Area]: ...
    @overload
    def cross(
        self: _Vector3Operators[Velocity], other: Vector3[MagneticFluxDensity]
    ) -> Vector3[ElectricFieldStrength]: ...
    def cross(self, other: Any) -> Any:
        return self._operate("cross", other)

    @overload
    def dot(
        self: _Vector3Operators[Acceleration], other: Vector3[FirstMomentOfMass]
    ) -> Energy: ...
    @overload
    def dot(
        self: _Vector3Operators[Acceleration], other: Vector3[Impulse]
    ) -> Power: ...
    @overload
    def dot(
        self: _Vector3Operators[Acceleration], other: Vector3[Length]
    ) -> SpecificEnergy: ...
    @overload
    def dot(
        self: _Vector3Operators[Acceleration], other: Vector3[Momentum]
    ) -> Power: ...
    @overload
    def dot(
        self: _Vector3Operators[Acceleration], other: Vector3[Velocity]
    ) -> SpecificPower: ...
    @overload
    def dot(
        self: _Vector3Operators[AngularAcceleration], other: Vector3[AngularMomentum]
    ) -> Power: ...
    @overload
    def dot(
        self: _Vector3Operators[AngularAcceleration], other: Vector3[Length]
    ) -> Acceleration: ...
    @overload
    def dot(
        self: _Vector3Operators[AngularMomentum], other: Vector3[AngularAcceleration]
    ) -> Power: ...
    @overload
    def dot(
        self: _Vector3Operators[AngularMomentum], other: Vector3[AngularVelocity]
    ) -> Energy: ...
    @overload
    def dot(
        self: _Vector3Operators[AngularVelocity], other: Vector3[AngularMomentum]
    ) -> Energy: ...
    @overload
    def dot(
        self: _Vector3Operators[AngularVelocity], other: Vector3[AngularVelocity]
    ) -> AngularVelocitySquared: ...
    @overload
    def dot(
        self: _Vector3Operators[AngularVelocity], other: Vector3[FirstMomentOfMass]
    ) -> Momentum: ...
    @overload
    def dot(
        self: _Vector3Operators[AngularVelocity], other: Vector3[Length]
    ) -> Velocity: ...
    @overload
    def dot(
        self: _Vector3Operators[AngularVelocity], other: Vector3[Momentum]
    ) -> Force: ...
    @overload
    def dot(
        self: _Vector3Operators[AngularVelocity], other: Vector3[Torque]
    ) -> Power: ...
    @overload
    def dot(
        self: _Vector3Operators[AngularVelocity], other: Vector3[Velocity]
    ) -> Acceleration: ...
    @overload
    def dot(
        self: _Vector3Operators[Current], other: Vector3[Current]
    ) -> CurrentSquared: ...
    @overload
    def dot(
        self: _Vector3Operators[Current], other: Vector3[MagneticFluxDensity]
    ) -> SurfaceTension: ...
    @overload
    def dot(self: _Vector3Operators[Current], other: Vector3[Voltage]) -> Power: ...
    @overload
    def dot(
        self: _Vector3Operators[CurrentDensity], other: Vector3[Length]
    ) -> MagneticFieldStrength: ...
    @overload
    def dot(
        self: _Vector3Operators[CurrentDensity], other: Vector3[Voltage]
    ) -> HeatFlux: ...
    @overload
    def dot(
        self: _Vector3Operators[ElectricFieldStrength],
        other: Vector3[ElectricFieldStrength],
    ) -> ElectricFieldStrengthSquared: ...
    @overload
    def dot(
        self: _Vector3Operators[ElectricFieldStrength],
        other: Vector3[ElectricFluxDensity],
    ) -> EnergyDensity: ...
    @overload
    def dot(
        self: _Vector3Operators[ElectricFieldStrength], other: Vector3[Length]
    ) -> Voltage: ...
    @overload
    def dot(
        self: _Vector3Operators[ElectricFieldStrength],
        other: Vector3[MagneticFieldStrength],
    ) -> HeatFlux: ...
    @overload
    def dot(
        self: _Vector3Operators[ElectricFluxDensity],
        other: Vector3[ElectricFieldStrength],
    ) -> EnergyDensity: ...
    @overload
    def dot(
        self: _Vector3Operators[FirstMomentOfMass], other: Vector3[Acceleration]
    ) -> Energy: ...
    @overload
    def dot(
        self: _Vector3Operators[FirstMomentOfMass], other: Vector3[AngularVelocity]
    ) -> Momentum: ...
    @overload
    def dot(
        self: _Vector3Operators[FirstMomentOfMass], other: Vector3[Jerk]
    ) -> Power: ...
    @overload
    def dot(
        self: _Vector3Operators[FirstMomentOfMass], other: Vector3[Length]
    ) -> MomentOfInertia: ...
    @overload
    def dot(self: _Vector3Operators[Force], other: Vector3[Length]) -> Energy: ...
    @overload
    def dot(self: _Vector3Operators[Force], other: Vector3[Velocity]) -> Power: ...
    @overload
    def dot(
        self: _Vector3Operators[Impulse], other: Vector3[Acceleration]
    ) -> Power: ...
    @overload
    def dot(self: _Vector3Operators[Impulse], other: Vector3[Velocity]) -> Energy: ...
    @overload
    def dot(
        self: _Vector3Operators[Jerk], other: Vector3[FirstMomentOfMass]
    ) -> Power: ...
    @overload
    def dot(self: _Vector3Operators[Jerk], other: Vector3[Length]) -> SpecificPower: ...
    @overload
    def dot(
        self: _Vector3Operators[Length], other: Vector3[Acceleration]
    ) -> SpecificEnergy: ...
    @overload
    def dot(
        self: _Vector3Operators[Length], other: Vector3[AngularAcceleration]
    ) -> Acceleration: ...
    @overload
    def dot(
        self: _Vector3Operators[Length], other: Vector3[AngularVelocity]
    ) -> Velocity: ...
    @overload
    def dot(
        self: _Vector3Operators[Length], other: Vector3[CurrentDensity]
    ) -> MagneticFieldStrength: ...
    @overload
    def dot(
        self: _Vector3Operators[Length], other: Vector3[ElectricFieldStrength]
    ) -> Voltage: ...
    @overload
    def dot(
        self: _Vector3Operators[Length], other: Vector3[FirstMomentOfMass]
    ) -> MomentOfInertia: ...
    @overload
    def dot(self: _Vector3Operators[Length], other: Vector3[Force]) -> Energy: ...
    @overload
    def dot(self: _Vector3Operators[Length], other: Vector3[Jerk]) -> SpecificPower: ...
    @overload
    def dot(self: _Vector3Operators[Length], other: Vector3[Length]) -> Area: ...
    @overload
    def dot(
        self: _Vector3Operators[Length], other: Vector3[MagneticFieldStrength]
    ) -> Current: ...
    @overload
    def dot(
        self: _Vector3Operators[Length], other: Vector3[TemperatureGradient]
    ) -> TemperatureDelta: ...
    @overload
    def dot(
        self: _Vector3Operators[Length], other: Vector3[Velocity]
    ) -> KinematicViscosity: ...
    @overload
    def dot(
        self: _Vector3Operators[MagneticFieldStrength],
        other: Vector3[ElectricFieldStrength],
    ) -> HeatFlux: ...
    @overload
    def dot(
        self: _Vector3Operators[MagneticFieldStrength], other: Vector3[Length]
    ) -> Current: ...
    @overload
    def dot(
        self: _Vector3Operators[MagneticFieldStrength],
        other: Vector3[MagneticFluxDensity],
    ) -> EnergyDensity: ...
    @overload
    def dot(
        self: _Vector3Operators[MagneticFluxDensity], other: Vector3[Current]
    ) -> SurfaceTension: ...
    @overload
    def dot(
        self: _Vector3Operators[MagneticFluxDensity],
        other: Vector3[MagneticFieldStrength],
    ) -> EnergyDensity: ...
    @overload
    def dot(
        self: _Vector3Operators[MagneticFluxDensity], other: Vector3[Velocity]
    ) -> ElectricFieldStrength: ...
    @overload
    def dot(
        self: _Vector3Operators[Momentum], other: Vector3[Acceleration]
    ) -> Power: ...
    @overload
    def dot(
        self: _Vector3Operators[Momentum], other: Vector3[AngularVelocity]
    ) -> Force: ...
    @overload
    def dot(self: _Vector3Operators[Momentum], other: Vector3[Velocity]) -> Energy: ...
    @overload
    def dot(
        self: _Vector3Operators[TemperatureGradient], other: Vector3[Length]
    ) -> TemperatureDelta: ...
    @overload
    def dot(
        self: _Vector3Operators[TemperatureGradient], other: Vector3[Velocity]
    ) -> HeatingRate: ...
    @overload
    def dot(
        self: _Vector3Operators[Torque], other: Vector3[AngularVelocity]
    ) -> Power: ...
    @overload
    def dot(
        self: _Vector3Operators[Velocity], other: Vector3[Acceleration]
    ) -> SpecificPower: ...
    @overload
    def dot(
        self: _Vector3Operators[Velocity], other: Vector3[AngularVelocity]
    ) -> Acceleration: ...
    @overload
    def dot(self: _Vector3Operators[Velocity], other: Vector3[Force]) -> Power: ...
    @overload
    def dot(self: _Vector3Operators[Velocity], other: Vector3[Impulse]) -> Energy: ...
    @overload
    def dot(
        self: _Vector3Operators[Velocity], other: Vector3[Length]
    ) -> KinematicViscosity: ...
    @overload
    def dot(
        self: _Vector3Operators[Velocity], other: Vector3[MagneticFluxDensity]
    ) -> ElectricFieldStrength: ...
    @overload
    def dot(self: _Vector3Operators[Velocity], other: Vector3[Momentum]) -> Energy: ...
    @overload
    def dot(
        self: _Vector3Operators[Velocity], other: Vector3[TemperatureGradient]
    ) -> HeatingRate: ...
    @overload
    def dot(
        self: _Vector3Operators[Velocity], other: Vector3[Velocity]
    ) -> VelocitySquared: ...
    @overload
    def dot(self: _Vector3Operators[Voltage], other: Vector3[Current]) -> Power: ...
    @overload
    def dot(
        self: _Vector3Operators[Voltage], other: Vector3[CurrentDensity]
    ) -> HeatFlux: ...
    @overload
    def dot(
        self: _Vector3Operators[Voltage], other: Vector3[Voltage]
    ) -> VoltageSquared: ...
    def dot(self, other: Any) -> Any:
        return self._operate("dot", other)

    @overload
    def norm_squared(
        self: _Vector3Operators[AngularVelocity],
    ) -> AngularVelocitySquared: ...
    @overload
    def norm_squared(self: _Vector3Operators[Current]) -> CurrentSquared: ...
    @overload
    def norm_squared(
        self: _Vector3Operators[ElectricFieldStrength],
    ) -> ElectricFieldStrengthSquared: ...
    @overload
    def norm_squared(self: _Vector3Operators[Length]) -> Area: ...
    @overload
    def norm_squared(self: _Vector3Operators[Velocity]) -> VelocitySquared: ...
    @overload
    def norm_squared(self: _Vector3Operators[Voltage]) -> VoltageSquared: ...
    def norm_squared(self) -> Any:
        return self._operate("norm_squared", None)
