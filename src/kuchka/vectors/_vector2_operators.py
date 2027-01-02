"""The operators of `Vector2`, with the type of what each returns.

Written by `tools/generate_overloads.py` from the registry, which is what the
operators return at run time: edit the specification of the container, not this module.
`Vector2` derives from `_Vector2Operators`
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
    from kuchka.vectors import Vector2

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


class _Vector2Operators(Generic[_LinearT]):
    """The operators of `Vector2`, implemented by its `_operate`."""

    __slots__ = ()

    def _operate(self, method: str, other: object) -> Any:
        """Return what the operator `method` gives with `other`."""
        raise NotImplementedError

    @overload
    def __mul__(
        self: _Vector2Operators[Acceleration], other: DynamicViscosity
    ) -> Vector2[HeatFlux]: ...
    @overload
    def __mul__(
        self: _Vector2Operators[Acceleration], other: FirstMomentOfMass
    ) -> Vector2[Energy]: ...
    @overload
    def __mul__(
        self: _Vector2Operators[Acceleration], other: Frequency
    ) -> Vector2[Jerk]: ...
    @overload
    def __mul__(
        self: _Vector2Operators[Acceleration], other: FrequencySquared
    ) -> Vector2[Snap]: ...
    @overload
    def __mul__(
        self: _Vector2Operators[Acceleration], other: Impulse
    ) -> Vector2[Power]: ...
    @overload
    def __mul__(
        self: _Vector2Operators[Acceleration], other: Length
    ) -> Vector2[SpecificEnergy]: ...
    @overload
    def __mul__(
        self: _Vector2Operators[Acceleration], other: Mass
    ) -> Vector2[Force]: ...
    @overload
    def __mul__(
        self: _Vector2Operators[Acceleration], other: Momentum
    ) -> Vector2[Power]: ...
    @overload
    def __mul__(
        self: _Vector2Operators[Acceleration], other: Proportion
    ) -> Vector2[Acceleration]: ...
    @overload
    def __mul__(
        self: _Vector2Operators[Acceleration], other: Time
    ) -> Vector2[Velocity]: ...
    @overload
    def __mul__(
        self: _Vector2Operators[Acceleration], other: TimeSquared
    ) -> Vector2[Length]: ...
    @overload
    def __mul__(
        self: _Vector2Operators[Acceleration], other: Velocity
    ) -> Vector2[SpecificPower]: ...
    @overload
    def __mul__(
        self: _Vector2Operators[AngularAcceleration], other: AngularDisplacement
    ) -> Vector2[AngularVelocitySquared]: ...
    @overload
    def __mul__(
        self: _Vector2Operators[AngularAcceleration], other: AngularMomentum
    ) -> Vector2[Power]: ...
    @overload
    def __mul__(
        self: _Vector2Operators[AngularAcceleration], other: Frequency
    ) -> Vector2[AngularJerk]: ...
    @overload
    def __mul__(
        self: _Vector2Operators[AngularAcceleration], other: Length
    ) -> Vector2[Acceleration]: ...
    @overload
    def __mul__(
        self: _Vector2Operators[AngularAcceleration], other: MomentOfInertia
    ) -> Vector2[Torque]: ...
    @overload
    def __mul__(
        self: _Vector2Operators[AngularAcceleration], other: Proportion
    ) -> Vector2[AngularAcceleration]: ...
    @overload
    def __mul__(
        self: _Vector2Operators[AngularAcceleration], other: Time
    ) -> Vector2[AngularVelocity]: ...
    @overload
    def __mul__(
        self: _Vector2Operators[AngularAcceleration], other: TimeSquared
    ) -> Vector2[AngularDisplacement]: ...
    @overload
    def __mul__(
        self: _Vector2Operators[AngularMomentum], other: AngularAcceleration
    ) -> Vector2[Power]: ...
    @overload
    def __mul__(
        self: _Vector2Operators[AngularMomentum], other: AngularVelocity
    ) -> Vector2[Energy]: ...
    @overload
    def __mul__(
        self: _Vector2Operators[AngularMomentum], other: Frequency
    ) -> Vector2[Torque]: ...
    @overload
    def __mul__(
        self: _Vector2Operators[AngularMomentum], other: Proportion
    ) -> Vector2[AngularMomentum]: ...
    @overload
    def __mul__(
        self: _Vector2Operators[AngularVelocity], other: AngularMomentum
    ) -> Vector2[Energy]: ...
    @overload
    def __mul__(
        self: _Vector2Operators[AngularVelocity], other: AngularVelocity
    ) -> Vector2[AngularVelocitySquared]: ...
    @overload
    def __mul__(
        self: _Vector2Operators[AngularVelocity], other: FirstMomentOfMass
    ) -> Vector2[Momentum]: ...
    @overload
    def __mul__(
        self: _Vector2Operators[AngularVelocity], other: Frequency
    ) -> Vector2[AngularAcceleration]: ...
    @overload
    def __mul__(
        self: _Vector2Operators[AngularVelocity], other: FrequencySquared
    ) -> Vector2[AngularJerk]: ...
    @overload
    def __mul__(
        self: _Vector2Operators[AngularVelocity], other: Length
    ) -> Vector2[Velocity]: ...
    @overload
    def __mul__(
        self: _Vector2Operators[AngularVelocity], other: MomentOfInertia
    ) -> Vector2[AngularMomentum]: ...
    @overload
    def __mul__(
        self: _Vector2Operators[AngularVelocity], other: Momentum
    ) -> Vector2[Force]: ...
    @overload
    def __mul__(
        self: _Vector2Operators[AngularVelocity], other: Proportion
    ) -> Vector2[AngularVelocity]: ...
    @overload
    def __mul__(
        self: _Vector2Operators[AngularVelocity], other: Time
    ) -> Vector2[AngularDisplacement]: ...
    @overload
    def __mul__(
        self: _Vector2Operators[AngularVelocity], other: Torque
    ) -> Vector2[Power]: ...
    @overload
    def __mul__(
        self: _Vector2Operators[AngularVelocity], other: Velocity
    ) -> Vector2[Acceleration]: ...
    @overload
    def __mul__(
        self: _Vector2Operators[Current], other: Current
    ) -> Vector2[CurrentSquared]: ...
    @overload
    def __mul__(
        self: _Vector2Operators[Current], other: Inductance
    ) -> Vector2[MagneticFlux]: ...
    @overload
    def __mul__(
        self: _Vector2Operators[Current], other: MagneticFlux
    ) -> Vector2[Energy]: ...
    @overload
    def __mul__(
        self: _Vector2Operators[Current], other: MagneticFluxDensity
    ) -> Vector2[SurfaceTension]: ...
    @overload
    def __mul__(
        self: _Vector2Operators[Current], other: Proportion
    ) -> Vector2[Current]: ...
    @overload
    def __mul__(
        self: _Vector2Operators[Current], other: ReciprocalArea
    ) -> Vector2[CurrentDensity]: ...
    @overload
    def __mul__(
        self: _Vector2Operators[Current], other: Resistance
    ) -> Vector2[Voltage]: ...
    @overload
    def __mul__(
        self: _Vector2Operators[Current], other: ResistancePerLength
    ) -> Vector2[ElectricFieldStrength]: ...
    @overload
    def __mul__(self: _Vector2Operators[Current], other: Time) -> Vector2[Charge]: ...
    @overload
    def __mul__(self: _Vector2Operators[Current], other: Voltage) -> Vector2[Power]: ...
    @overload
    def __mul__(
        self: _Vector2Operators[CurrentDensity], other: Area
    ) -> Vector2[Current]: ...
    @overload
    def __mul__(
        self: _Vector2Operators[CurrentDensity], other: ElectricalResistivity
    ) -> Vector2[ElectricFieldStrength]: ...
    @overload
    def __mul__(
        self: _Vector2Operators[CurrentDensity], other: Inductance
    ) -> Vector2[MagneticFluxDensity]: ...
    @overload
    def __mul__(
        self: _Vector2Operators[CurrentDensity], other: Length
    ) -> Vector2[MagneticFieldStrength]: ...
    @overload
    def __mul__(
        self: _Vector2Operators[CurrentDensity], other: MagneticFlux
    ) -> Vector2[SurfaceTension]: ...
    @overload
    def __mul__(
        self: _Vector2Operators[CurrentDensity], other: Proportion
    ) -> Vector2[CurrentDensity]: ...
    @overload
    def __mul__(
        self: _Vector2Operators[CurrentDensity], other: Time
    ) -> Vector2[SurfaceChargeDensity]: ...
    @overload
    def __mul__(
        self: _Vector2Operators[CurrentDensity], other: Voltage
    ) -> Vector2[HeatFlux]: ...
    @overload
    def __mul__(
        self: _Vector2Operators[ElectricFieldStrength], other: Capacitance
    ) -> Vector2[LinearChargeDensity]: ...
    @overload
    def __mul__(
        self: _Vector2Operators[ElectricFieldStrength], other: Charge
    ) -> Vector2[Force]: ...
    @overload
    def __mul__(
        self: _Vector2Operators[ElectricFieldStrength], other: Conductance
    ) -> Vector2[MagneticFieldStrength]: ...
    @overload
    def __mul__(
        self: _Vector2Operators[ElectricFieldStrength], other: ElectricFieldStrength
    ) -> Vector2[ElectricFieldStrengthSquared]: ...
    @overload
    def __mul__(
        self: _Vector2Operators[ElectricFieldStrength], other: ElectricFluxDensity
    ) -> Vector2[EnergyDensity]: ...
    @overload
    def __mul__(
        self: _Vector2Operators[ElectricFieldStrength], other: ElectricalConductivity
    ) -> Vector2[CurrentDensity]: ...
    @overload
    def __mul__(
        self: _Vector2Operators[ElectricFieldStrength], other: Length
    ) -> Vector2[Voltage]: ...
    @overload
    def __mul__(
        self: _Vector2Operators[ElectricFieldStrength], other: LinearChargeDensity
    ) -> Vector2[SurfaceTension]: ...
    @overload
    def __mul__(
        self: _Vector2Operators[ElectricFieldStrength], other: MagneticFieldStrength
    ) -> Vector2[HeatFlux]: ...
    @overload
    def __mul__(
        self: _Vector2Operators[ElectricFieldStrength], other: Permittivity
    ) -> Vector2[ElectricFluxDensity]: ...
    @overload
    def __mul__(
        self: _Vector2Operators[ElectricFieldStrength], other: Proportion
    ) -> Vector2[ElectricFieldStrength]: ...
    @overload
    def __mul__(
        self: _Vector2Operators[ElectricFieldStrength], other: SpecificCharge
    ) -> Vector2[Acceleration]: ...
    @overload
    def __mul__(
        self: _Vector2Operators[ElectricFieldStrength], other: SpecificCurrent
    ) -> Vector2[Jerk]: ...
    @overload
    def __mul__(
        self: _Vector2Operators[ElectricFluxDensity], other: Area
    ) -> Vector2[Charge]: ...
    @overload
    def __mul__(
        self: _Vector2Operators[ElectricFluxDensity], other: ElectricFieldStrength
    ) -> Vector2[EnergyDensity]: ...
    @overload
    def __mul__(
        self: _Vector2Operators[ElectricFluxDensity], other: Proportion
    ) -> Vector2[ElectricFluxDensity]: ...
    @overload
    def __mul__(
        self: _Vector2Operators[FirstMomentOfMass], other: Acceleration
    ) -> Vector2[Energy]: ...
    @overload
    def __mul__(
        self: _Vector2Operators[FirstMomentOfMass], other: AngularVelocity
    ) -> Vector2[Momentum]: ...
    @overload
    def __mul__(
        self: _Vector2Operators[FirstMomentOfMass], other: FrequencySquared
    ) -> Vector2[Force]: ...
    @overload
    def __mul__(
        self: _Vector2Operators[FirstMomentOfMass], other: Jerk
    ) -> Vector2[Power]: ...
    @overload
    def __mul__(
        self: _Vector2Operators[FirstMomentOfMass], other: Length
    ) -> Vector2[MomentOfInertia]: ...
    @overload
    def __mul__(
        self: _Vector2Operators[FirstMomentOfMass], other: Proportion
    ) -> Vector2[FirstMomentOfMass]: ...
    @overload
    def __mul__(
        self: _Vector2Operators[FirstMomentOfMass], other: SpecificActivity
    ) -> Vector2[Velocity]: ...
    @overload
    def __mul__(
        self: _Vector2Operators[FirstMomentOfMass], other: SurfaceActivity
    ) -> Vector2[DynamicViscosity]: ...
    @overload
    def __mul__(self: _Vector2Operators[Force], other: Length) -> Vector2[Energy]: ...
    @overload
    def __mul__(
        self: _Vector2Operators[Force], other: Proportion
    ) -> Vector2[Force]: ...
    @overload
    def __mul__(
        self: _Vector2Operators[Force], other: SpecificActivity
    ) -> Vector2[Jerk]: ...
    @overload
    def __mul__(self: _Vector2Operators[Force], other: Time) -> Vector2[Impulse]: ...
    @overload
    def __mul__(
        self: _Vector2Operators[Force], other: TimeSquared
    ) -> Vector2[FirstMomentOfMass]: ...
    @overload
    def __mul__(self: _Vector2Operators[Force], other: Velocity) -> Vector2[Power]: ...
    @overload
    def __mul__(
        self: _Vector2Operators[Impulse], other: Acceleration
    ) -> Vector2[Power]: ...
    @overload
    def __mul__(
        self: _Vector2Operators[Impulse], other: Frequency
    ) -> Vector2[Force]: ...
    @overload
    def __mul__(
        self: _Vector2Operators[Impulse], other: Proportion
    ) -> Vector2[Impulse]: ...
    @overload
    def __mul__(
        self: _Vector2Operators[Impulse], other: ReciprocalArea
    ) -> Vector2[DynamicViscosity]: ...
    @overload
    def __mul__(
        self: _Vector2Operators[Impulse], other: SpecificActivity
    ) -> Vector2[Acceleration]: ...
    @overload
    def __mul__(
        self: _Vector2Operators[Impulse], other: Time
    ) -> Vector2[FirstMomentOfMass]: ...
    @overload
    def __mul__(
        self: _Vector2Operators[Impulse], other: Velocity
    ) -> Vector2[Energy]: ...
    @overload
    def __mul__(
        self: _Vector2Operators[Jerk], other: FirstMomentOfMass
    ) -> Vector2[Power]: ...
    @overload
    def __mul__(self: _Vector2Operators[Jerk], other: Frequency) -> Vector2[Snap]: ...
    @overload
    def __mul__(
        self: _Vector2Operators[Jerk], other: Length
    ) -> Vector2[SpecificPower]: ...
    @overload
    def __mul__(self: _Vector2Operators[Jerk], other: Proportion) -> Vector2[Jerk]: ...
    @overload
    def __mul__(
        self: _Vector2Operators[Jerk], other: Time
    ) -> Vector2[Acceleration]: ...
    @overload
    def __mul__(self: _Vector2Operators[Jerk], other: TimeCubed) -> Vector2[Length]: ...
    @overload
    def __mul__(
        self: _Vector2Operators[Jerk], other: TimeSquared
    ) -> Vector2[Velocity]: ...
    @overload
    def __mul__(
        self: _Vector2Operators[Length], other: Acceleration
    ) -> Vector2[SpecificEnergy]: ...
    @overload
    def __mul__(
        self: _Vector2Operators[Length], other: ActivityConcentration
    ) -> Vector2[SurfaceActivity]: ...
    @overload
    def __mul__(
        self: _Vector2Operators[Length], other: AngularAcceleration
    ) -> Vector2[Acceleration]: ...
    @overload
    def __mul__(
        self: _Vector2Operators[Length], other: AngularDisplacement
    ) -> Vector2[Length]: ...
    @overload
    def __mul__(
        self: _Vector2Operators[Length], other: AngularJerk
    ) -> Vector2[Jerk]: ...
    @overload
    def __mul__(
        self: _Vector2Operators[Length], other: AngularVelocity
    ) -> Vector2[Velocity]: ...
    @overload
    def __mul__(
        self: _Vector2Operators[Length], other: AngularVelocitySquared
    ) -> Vector2[Acceleration]: ...
    @overload
    def __mul__(self: _Vector2Operators[Length], other: Area) -> Vector2[Volume]: ...
    @overload
    def __mul__(
        self: _Vector2Operators[Length], other: CurrentDensity
    ) -> Vector2[MagneticFieldStrength]: ...
    @overload
    def __mul__(
        self: _Vector2Operators[Length], other: DynamicViscosity
    ) -> Vector2[MassFlowRate]: ...
    @overload
    def __mul__(
        self: _Vector2Operators[Length], other: ElectricFieldStrength
    ) -> Vector2[Voltage]: ...
    @overload
    def __mul__(
        self: _Vector2Operators[Length], other: ElectricalConductivity
    ) -> Vector2[Conductance]: ...
    @overload
    def __mul__(
        self: _Vector2Operators[Length], other: EnergyDensity
    ) -> Vector2[SurfaceTension]: ...
    @overload
    def __mul__(
        self: _Vector2Operators[Length], other: FirstMomentOfMass
    ) -> Vector2[MomentOfInertia]: ...
    @overload
    def __mul__(self: _Vector2Operators[Length], other: Force) -> Vector2[Energy]: ...
    @overload
    def __mul__(
        self: _Vector2Operators[Length], other: Frequency
    ) -> Vector2[Velocity]: ...
    @overload
    def __mul__(
        self: _Vector2Operators[Length], other: FrequencyDrift
    ) -> Vector2[Acceleration]: ...
    @overload
    def __mul__(
        self: _Vector2Operators[Length], other: FrequencySquared
    ) -> Vector2[Acceleration]: ...
    @overload
    def __mul__(
        self: _Vector2Operators[Length], other: FuelConsumption
    ) -> Vector2[Volume]: ...
    @overload
    def __mul__(
        self: _Vector2Operators[Length], other: Jerk
    ) -> Vector2[SpecificPower]: ...
    @overload
    def __mul__(
        self: _Vector2Operators[Length], other: KinematicViscosity
    ) -> Vector2[VolumetricFlowRate]: ...
    @overload
    def __mul__(self: _Vector2Operators[Length], other: Length) -> Vector2[Area]: ...
    @overload
    def __mul__(
        self: _Vector2Operators[Length], other: LinearChargeDensity
    ) -> Vector2[Charge]: ...
    @overload
    def __mul__(
        self: _Vector2Operators[Length], other: MagneticFieldStrength
    ) -> Vector2[Current]: ...
    @overload
    def __mul__(
        self: _Vector2Operators[Length], other: Mass
    ) -> Vector2[FirstMomentOfMass]: ...
    @overload
    def __mul__(
        self: _Vector2Operators[Length], other: Permeability
    ) -> Vector2[Inductance]: ...
    @overload
    def __mul__(
        self: _Vector2Operators[Length], other: Permittivity
    ) -> Vector2[Capacitance]: ...
    @overload
    def __mul__(
        self: _Vector2Operators[Length], other: Pressure
    ) -> Vector2[SurfaceTension]: ...
    @overload
    def __mul__(
        self: _Vector2Operators[Length], other: Proportion
    ) -> Vector2[Length]: ...
    @overload
    def __mul__(
        self: _Vector2Operators[Length], other: Resistance
    ) -> Vector2[ElectricalResistivity]: ...
    @overload
    def __mul__(
        self: _Vector2Operators[Length], other: ResistancePerLength
    ) -> Vector2[Resistance]: ...
    @overload
    def __mul__(
        self: _Vector2Operators[Length], other: SurfaceChargeDensity
    ) -> Vector2[LinearChargeDensity]: ...
    @overload
    def __mul__(
        self: _Vector2Operators[Length], other: SurfaceTension
    ) -> Vector2[Force]: ...
    @overload
    def __mul__(
        self: _Vector2Operators[Length], other: TemperatureDelta
    ) -> Vector2[LengthTemperature]: ...
    @overload
    def __mul__(
        self: _Vector2Operators[Length], other: TemperatureGradient
    ) -> Vector2[TemperatureDelta]: ...
    @overload
    def __mul__(
        self: _Vector2Operators[Length], other: ThermalConductivity
    ) -> Vector2[ThermalConductance]: ...
    @overload
    def __mul__(
        self: _Vector2Operators[Length], other: Velocity
    ) -> Vector2[KinematicViscosity]: ...
    @overload
    def __mul__(
        self: _Vector2Operators[Length], other: VolumeChargeDensity
    ) -> Vector2[SurfaceChargeDensity]: ...
    @overload
    def __mul__(
        self: _Vector2Operators[MagneticFieldStrength], other: ElectricFieldStrength
    ) -> Vector2[HeatFlux]: ...
    @overload
    def __mul__(
        self: _Vector2Operators[MagneticFieldStrength], other: ElectricalResistivity
    ) -> Vector2[Voltage]: ...
    @overload
    def __mul__(
        self: _Vector2Operators[MagneticFieldStrength], other: Length
    ) -> Vector2[Current]: ...
    @overload
    def __mul__(
        self: _Vector2Operators[MagneticFieldStrength], other: MagneticFlux
    ) -> Vector2[Force]: ...
    @overload
    def __mul__(
        self: _Vector2Operators[MagneticFieldStrength], other: MagneticFluxDensity
    ) -> Vector2[EnergyDensity]: ...
    @overload
    def __mul__(
        self: _Vector2Operators[MagneticFieldStrength], other: Permeability
    ) -> Vector2[MagneticFluxDensity]: ...
    @overload
    def __mul__(
        self: _Vector2Operators[MagneticFieldStrength], other: Proportion
    ) -> Vector2[MagneticFieldStrength]: ...
    @overload
    def __mul__(
        self: _Vector2Operators[MagneticFieldStrength], other: Resistance
    ) -> Vector2[ElectricFieldStrength]: ...
    @overload
    def __mul__(
        self: _Vector2Operators[MagneticFieldStrength], other: Time
    ) -> Vector2[LinearChargeDensity]: ...
    @overload
    def __mul__(
        self: _Vector2Operators[MagneticFluxDensity], other: Area
    ) -> Vector2[MagneticFlux]: ...
    @overload
    def __mul__(
        self: _Vector2Operators[MagneticFluxDensity], other: Charge
    ) -> Vector2[MassFlowRate]: ...
    @overload
    def __mul__(
        self: _Vector2Operators[MagneticFluxDensity], other: Conductance
    ) -> Vector2[SurfaceChargeDensity]: ...
    @overload
    def __mul__(
        self: _Vector2Operators[MagneticFluxDensity], other: Current
    ) -> Vector2[SurfaceTension]: ...
    @overload
    def __mul__(
        self: _Vector2Operators[MagneticFluxDensity], other: ElectricalConductivity
    ) -> Vector2[VolumeChargeDensity]: ...
    @overload
    def __mul__(
        self: _Vector2Operators[MagneticFluxDensity], other: KinematicViscosity
    ) -> Vector2[Voltage]: ...
    @overload
    def __mul__(
        self: _Vector2Operators[MagneticFluxDensity], other: LinearChargeDensity
    ) -> Vector2[DynamicViscosity]: ...
    @overload
    def __mul__(
        self: _Vector2Operators[MagneticFluxDensity], other: MagneticFieldStrength
    ) -> Vector2[EnergyDensity]: ...
    @overload
    def __mul__(
        self: _Vector2Operators[MagneticFluxDensity], other: Proportion
    ) -> Vector2[MagneticFluxDensity]: ...
    @overload
    def __mul__(
        self: _Vector2Operators[MagneticFluxDensity], other: SpecificCharge
    ) -> Vector2[Frequency]: ...
    @overload
    def __mul__(
        self: _Vector2Operators[MagneticFluxDensity], other: SpecificCurrent
    ) -> Vector2[FrequencySquared]: ...
    @overload
    def __mul__(
        self: _Vector2Operators[MagneticFluxDensity], other: Velocity
    ) -> Vector2[ElectricFieldStrength]: ...
    @overload
    def __mul__(
        self: _Vector2Operators[Magnetization], other: Proportion
    ) -> Vector2[Magnetization]: ...
    @overload
    def __mul__(
        self: _Vector2Operators[Momentum], other: Acceleration
    ) -> Vector2[Power]: ...
    @overload
    def __mul__(
        self: _Vector2Operators[Momentum], other: AngularVelocity
    ) -> Vector2[Force]: ...
    @overload
    def __mul__(
        self: _Vector2Operators[Momentum], other: Frequency
    ) -> Vector2[Force]: ...
    @overload
    def __mul__(
        self: _Vector2Operators[Momentum], other: Proportion
    ) -> Vector2[Momentum]: ...
    @overload
    def __mul__(
        self: _Vector2Operators[Momentum], other: ReciprocalArea
    ) -> Vector2[DynamicViscosity]: ...
    @overload
    def __mul__(
        self: _Vector2Operators[Momentum], other: SpecificActivity
    ) -> Vector2[Acceleration]: ...
    @overload
    def __mul__(
        self: _Vector2Operators[Momentum], other: Time
    ) -> Vector2[FirstMomentOfMass]: ...
    @overload
    def __mul__(
        self: _Vector2Operators[Momentum], other: Velocity
    ) -> Vector2[Energy]: ...
    @overload
    def __mul__(self: _Vector2Operators[Snap], other: Proportion) -> Vector2[Snap]: ...
    @overload
    def __mul__(self: _Vector2Operators[Snap], other: Time) -> Vector2[Jerk]: ...
    @overload
    def __mul__(
        self: _Vector2Operators[Snap], other: TimeCubed
    ) -> Vector2[Velocity]: ...
    @overload
    def __mul__(
        self: _Vector2Operators[Snap], other: TimeFourthPower
    ) -> Vector2[Length]: ...
    @overload
    def __mul__(
        self: _Vector2Operators[Snap], other: TimeSquared
    ) -> Vector2[Acceleration]: ...
    @overload
    def __mul__(
        self: _Vector2Operators[TemperatureGradient], other: Area
    ) -> Vector2[LengthTemperature]: ...
    @overload
    def __mul__(
        self: _Vector2Operators[TemperatureGradient], other: HeatCapacity
    ) -> Vector2[Force]: ...
    @overload
    def __mul__(
        self: _Vector2Operators[TemperatureGradient], other: Length
    ) -> Vector2[TemperatureDelta]: ...
    @overload
    def __mul__(
        self: _Vector2Operators[TemperatureGradient], other: Proportion
    ) -> Vector2[TemperatureGradient]: ...
    @overload
    def __mul__(
        self: _Vector2Operators[TemperatureGradient], other: SpecificHeatCapacity
    ) -> Vector2[Acceleration]: ...
    @overload
    def __mul__(
        self: _Vector2Operators[TemperatureGradient], other: ThermalConductivity
    ) -> Vector2[HeatFlux]: ...
    @overload
    def __mul__(
        self: _Vector2Operators[TemperatureGradient], other: Velocity
    ) -> Vector2[HeatingRate]: ...
    @overload
    def __mul__(
        self: _Vector2Operators[Torque], other: AngularDisplacement
    ) -> Vector2[Energy]: ...
    @overload
    def __mul__(
        self: _Vector2Operators[Torque], other: AngularVelocity
    ) -> Vector2[Power]: ...
    @overload
    def __mul__(
        self: _Vector2Operators[Torque], other: Proportion
    ) -> Vector2[Torque]: ...
    @overload
    def __mul__(
        self: _Vector2Operators[Torque], other: Time
    ) -> Vector2[AngularMomentum]: ...
    @overload
    def __mul__(
        self: _Vector2Operators[Velocity], other: Acceleration
    ) -> Vector2[SpecificPower]: ...
    @overload
    def __mul__(
        self: _Vector2Operators[Velocity], other: AngularVelocity
    ) -> Vector2[Acceleration]: ...
    @overload
    def __mul__(
        self: _Vector2Operators[Velocity], other: Area
    ) -> Vector2[VolumetricFlowRate]: ...
    @overload
    def __mul__(
        self: _Vector2Operators[Velocity], other: DynamicViscosity
    ) -> Vector2[SurfaceTension]: ...
    @overload
    def __mul__(
        self: _Vector2Operators[Velocity], other: EnergyDensity
    ) -> Vector2[HeatFlux]: ...
    @overload
    def __mul__(self: _Vector2Operators[Velocity], other: Force) -> Vector2[Power]: ...
    @overload
    def __mul__(
        self: _Vector2Operators[Velocity], other: Frequency
    ) -> Vector2[Acceleration]: ...
    @overload
    def __mul__(
        self: _Vector2Operators[Velocity], other: FrequencySquared
    ) -> Vector2[Jerk]: ...
    @overload
    def __mul__(
        self: _Vector2Operators[Velocity], other: Impulse
    ) -> Vector2[Energy]: ...
    @overload
    def __mul__(
        self: _Vector2Operators[Velocity], other: Inductance
    ) -> Vector2[ElectricalResistivity]: ...
    @overload
    def __mul__(
        self: _Vector2Operators[Velocity], other: Length
    ) -> Vector2[KinematicViscosity]: ...
    @overload
    def __mul__(
        self: _Vector2Operators[Velocity], other: LinearChargeDensity
    ) -> Vector2[Current]: ...
    @overload
    def __mul__(
        self: _Vector2Operators[Velocity], other: MagneticFluxDensity
    ) -> Vector2[ElectricFieldStrength]: ...
    @overload
    def __mul__(
        self: _Vector2Operators[Velocity], other: Mass
    ) -> Vector2[Momentum]: ...
    @overload
    def __mul__(
        self: _Vector2Operators[Velocity], other: MassFlowRate
    ) -> Vector2[Force]: ...
    @overload
    def __mul__(
        self: _Vector2Operators[Velocity], other: Momentum
    ) -> Vector2[Energy]: ...
    @overload
    def __mul__(
        self: _Vector2Operators[Velocity], other: Permeability
    ) -> Vector2[Resistance]: ...
    @overload
    def __mul__(
        self: _Vector2Operators[Velocity], other: Permittivity
    ) -> Vector2[Conductance]: ...
    @overload
    def __mul__(
        self: _Vector2Operators[Velocity], other: Pressure
    ) -> Vector2[HeatFlux]: ...
    @overload
    def __mul__(
        self: _Vector2Operators[Velocity], other: Proportion
    ) -> Vector2[Velocity]: ...
    @overload
    def __mul__(
        self: _Vector2Operators[Velocity], other: SurfaceChargeDensity
    ) -> Vector2[MagneticFieldStrength]: ...
    @overload
    def __mul__(
        self: _Vector2Operators[Velocity], other: TemperatureGradient
    ) -> Vector2[HeatingRate]: ...
    @overload
    def __mul__(self: _Vector2Operators[Velocity], other: Time) -> Vector2[Length]: ...
    @overload
    def __mul__(
        self: _Vector2Operators[Velocity], other: Velocity
    ) -> Vector2[VelocitySquared]: ...
    @overload
    def __mul__(
        self: _Vector2Operators[Velocity], other: VolumeChargeDensity
    ) -> Vector2[CurrentDensity]: ...
    @overload
    def __mul__(
        self: _Vector2Operators[Voltage], other: Capacitance
    ) -> Vector2[Charge]: ...
    @overload
    def __mul__(self: _Vector2Operators[Voltage], other: Charge) -> Vector2[Energy]: ...
    @overload
    def __mul__(
        self: _Vector2Operators[Voltage], other: Conductance
    ) -> Vector2[Current]: ...
    @overload
    def __mul__(self: _Vector2Operators[Voltage], other: Current) -> Vector2[Power]: ...
    @overload
    def __mul__(
        self: _Vector2Operators[Voltage], other: CurrentDensity
    ) -> Vector2[HeatFlux]: ...
    @overload
    def __mul__(
        self: _Vector2Operators[Voltage], other: ElectricalConductivity
    ) -> Vector2[MagneticFieldStrength]: ...
    @overload
    def __mul__(
        self: _Vector2Operators[Voltage], other: LinearChargeDensity
    ) -> Vector2[Force]: ...
    @overload
    def __mul__(
        self: _Vector2Operators[Voltage], other: MolarCharge
    ) -> Vector2[MolarEnergy]: ...
    @overload
    def __mul__(
        self: _Vector2Operators[Voltage], other: Permittivity
    ) -> Vector2[LinearChargeDensity]: ...
    @overload
    def __mul__(
        self: _Vector2Operators[Voltage], other: Proportion
    ) -> Vector2[Voltage]: ...
    @overload
    def __mul__(
        self: _Vector2Operators[Voltage], other: SpecificCurrent
    ) -> Vector2[SpecificPower]: ...
    @overload
    def __mul__(
        self: _Vector2Operators[Voltage], other: SurfaceChargeDensity
    ) -> Vector2[SurfaceTension]: ...
    @overload
    def __mul__(
        self: _Vector2Operators[Voltage], other: Time
    ) -> Vector2[MagneticFlux]: ...
    @overload
    def __mul__(
        self: _Vector2Operators[Voltage], other: Voltage
    ) -> Vector2[VoltageSquared]: ...
    @overload
    def __mul__(self, other: Numeric | Proportion) -> Self: ...
    def __mul__(self, other: Any) -> Any:
        return self._operate("__mul__", other)

    @overload
    def __rmul__(
        self: _Vector2Operators[Acceleration], other: DynamicViscosity
    ) -> Vector2[HeatFlux]: ...
    @overload
    def __rmul__(
        self: _Vector2Operators[Acceleration], other: FirstMomentOfMass
    ) -> Vector2[Energy]: ...
    @overload
    def __rmul__(
        self: _Vector2Operators[Acceleration], other: Frequency
    ) -> Vector2[Jerk]: ...
    @overload
    def __rmul__(
        self: _Vector2Operators[Acceleration], other: FrequencySquared
    ) -> Vector2[Snap]: ...
    @overload
    def __rmul__(
        self: _Vector2Operators[Acceleration], other: Impulse
    ) -> Vector2[Power]: ...
    @overload
    def __rmul__(
        self: _Vector2Operators[Acceleration], other: Length
    ) -> Vector2[SpecificEnergy]: ...
    @overload
    def __rmul__(
        self: _Vector2Operators[Acceleration], other: Mass
    ) -> Vector2[Force]: ...
    @overload
    def __rmul__(
        self: _Vector2Operators[Acceleration], other: Momentum
    ) -> Vector2[Power]: ...
    @overload
    def __rmul__(
        self: _Vector2Operators[Acceleration], other: Proportion
    ) -> Vector2[Acceleration]: ...
    @overload
    def __rmul__(
        self: _Vector2Operators[Acceleration], other: Time
    ) -> Vector2[Velocity]: ...
    @overload
    def __rmul__(
        self: _Vector2Operators[Acceleration], other: TimeSquared
    ) -> Vector2[Length]: ...
    @overload
    def __rmul__(
        self: _Vector2Operators[Acceleration], other: Velocity
    ) -> Vector2[SpecificPower]: ...
    @overload
    def __rmul__(
        self: _Vector2Operators[AngularAcceleration], other: AngularDisplacement
    ) -> Vector2[AngularVelocitySquared]: ...
    @overload
    def __rmul__(
        self: _Vector2Operators[AngularAcceleration], other: AngularMomentum
    ) -> Vector2[Power]: ...
    @overload
    def __rmul__(
        self: _Vector2Operators[AngularAcceleration], other: Frequency
    ) -> Vector2[AngularJerk]: ...
    @overload
    def __rmul__(
        self: _Vector2Operators[AngularAcceleration], other: Length
    ) -> Vector2[Acceleration]: ...
    @overload
    def __rmul__(
        self: _Vector2Operators[AngularAcceleration], other: MomentOfInertia
    ) -> Vector2[Torque]: ...
    @overload
    def __rmul__(
        self: _Vector2Operators[AngularAcceleration], other: Proportion
    ) -> Vector2[AngularAcceleration]: ...
    @overload
    def __rmul__(
        self: _Vector2Operators[AngularAcceleration], other: Time
    ) -> Vector2[AngularVelocity]: ...
    @overload
    def __rmul__(
        self: _Vector2Operators[AngularAcceleration], other: TimeSquared
    ) -> Vector2[AngularDisplacement]: ...
    @overload
    def __rmul__(
        self: _Vector2Operators[AngularMomentum], other: AngularAcceleration
    ) -> Vector2[Power]: ...
    @overload
    def __rmul__(
        self: _Vector2Operators[AngularMomentum], other: AngularVelocity
    ) -> Vector2[Energy]: ...
    @overload
    def __rmul__(
        self: _Vector2Operators[AngularMomentum], other: Frequency
    ) -> Vector2[Torque]: ...
    @overload
    def __rmul__(
        self: _Vector2Operators[AngularMomentum], other: Proportion
    ) -> Vector2[AngularMomentum]: ...
    @overload
    def __rmul__(
        self: _Vector2Operators[AngularVelocity], other: AngularMomentum
    ) -> Vector2[Energy]: ...
    @overload
    def __rmul__(
        self: _Vector2Operators[AngularVelocity], other: AngularVelocity
    ) -> Vector2[AngularVelocitySquared]: ...
    @overload
    def __rmul__(
        self: _Vector2Operators[AngularVelocity], other: FirstMomentOfMass
    ) -> Vector2[Momentum]: ...
    @overload
    def __rmul__(
        self: _Vector2Operators[AngularVelocity], other: Frequency
    ) -> Vector2[AngularAcceleration]: ...
    @overload
    def __rmul__(
        self: _Vector2Operators[AngularVelocity], other: FrequencySquared
    ) -> Vector2[AngularJerk]: ...
    @overload
    def __rmul__(
        self: _Vector2Operators[AngularVelocity], other: Length
    ) -> Vector2[Velocity]: ...
    @overload
    def __rmul__(
        self: _Vector2Operators[AngularVelocity], other: MomentOfInertia
    ) -> Vector2[AngularMomentum]: ...
    @overload
    def __rmul__(
        self: _Vector2Operators[AngularVelocity], other: Momentum
    ) -> Vector2[Force]: ...
    @overload
    def __rmul__(
        self: _Vector2Operators[AngularVelocity], other: Proportion
    ) -> Vector2[AngularVelocity]: ...
    @overload
    def __rmul__(
        self: _Vector2Operators[AngularVelocity], other: Time
    ) -> Vector2[AngularDisplacement]: ...
    @overload
    def __rmul__(
        self: _Vector2Operators[AngularVelocity], other: Torque
    ) -> Vector2[Power]: ...
    @overload
    def __rmul__(
        self: _Vector2Operators[AngularVelocity], other: Velocity
    ) -> Vector2[Acceleration]: ...
    @overload
    def __rmul__(
        self: _Vector2Operators[Current], other: Current
    ) -> Vector2[CurrentSquared]: ...
    @overload
    def __rmul__(
        self: _Vector2Operators[Current], other: Inductance
    ) -> Vector2[MagneticFlux]: ...
    @overload
    def __rmul__(
        self: _Vector2Operators[Current], other: MagneticFlux
    ) -> Vector2[Energy]: ...
    @overload
    def __rmul__(
        self: _Vector2Operators[Current], other: MagneticFluxDensity
    ) -> Vector2[SurfaceTension]: ...
    @overload
    def __rmul__(
        self: _Vector2Operators[Current], other: Proportion
    ) -> Vector2[Current]: ...
    @overload
    def __rmul__(
        self: _Vector2Operators[Current], other: ReciprocalArea
    ) -> Vector2[CurrentDensity]: ...
    @overload
    def __rmul__(
        self: _Vector2Operators[Current], other: Resistance
    ) -> Vector2[Voltage]: ...
    @overload
    def __rmul__(
        self: _Vector2Operators[Current], other: ResistancePerLength
    ) -> Vector2[ElectricFieldStrength]: ...
    @overload
    def __rmul__(self: _Vector2Operators[Current], other: Time) -> Vector2[Charge]: ...
    @overload
    def __rmul__(
        self: _Vector2Operators[Current], other: Voltage
    ) -> Vector2[Power]: ...
    @overload
    def __rmul__(
        self: _Vector2Operators[CurrentDensity], other: Area
    ) -> Vector2[Current]: ...
    @overload
    def __rmul__(
        self: _Vector2Operators[CurrentDensity], other: ElectricalResistivity
    ) -> Vector2[ElectricFieldStrength]: ...
    @overload
    def __rmul__(
        self: _Vector2Operators[CurrentDensity], other: Inductance
    ) -> Vector2[MagneticFluxDensity]: ...
    @overload
    def __rmul__(
        self: _Vector2Operators[CurrentDensity], other: Length
    ) -> Vector2[MagneticFieldStrength]: ...
    @overload
    def __rmul__(
        self: _Vector2Operators[CurrentDensity], other: MagneticFlux
    ) -> Vector2[SurfaceTension]: ...
    @overload
    def __rmul__(
        self: _Vector2Operators[CurrentDensity], other: Proportion
    ) -> Vector2[CurrentDensity]: ...
    @overload
    def __rmul__(
        self: _Vector2Operators[CurrentDensity], other: Time
    ) -> Vector2[SurfaceChargeDensity]: ...
    @overload
    def __rmul__(
        self: _Vector2Operators[CurrentDensity], other: Voltage
    ) -> Vector2[HeatFlux]: ...
    @overload
    def __rmul__(
        self: _Vector2Operators[ElectricFieldStrength], other: Capacitance
    ) -> Vector2[LinearChargeDensity]: ...
    @overload
    def __rmul__(
        self: _Vector2Operators[ElectricFieldStrength], other: Charge
    ) -> Vector2[Force]: ...
    @overload
    def __rmul__(
        self: _Vector2Operators[ElectricFieldStrength], other: Conductance
    ) -> Vector2[MagneticFieldStrength]: ...
    @overload
    def __rmul__(
        self: _Vector2Operators[ElectricFieldStrength], other: ElectricFieldStrength
    ) -> Vector2[ElectricFieldStrengthSquared]: ...
    @overload
    def __rmul__(
        self: _Vector2Operators[ElectricFieldStrength], other: ElectricFluxDensity
    ) -> Vector2[EnergyDensity]: ...
    @overload
    def __rmul__(
        self: _Vector2Operators[ElectricFieldStrength], other: ElectricalConductivity
    ) -> Vector2[CurrentDensity]: ...
    @overload
    def __rmul__(
        self: _Vector2Operators[ElectricFieldStrength], other: Length
    ) -> Vector2[Voltage]: ...
    @overload
    def __rmul__(
        self: _Vector2Operators[ElectricFieldStrength], other: LinearChargeDensity
    ) -> Vector2[SurfaceTension]: ...
    @overload
    def __rmul__(
        self: _Vector2Operators[ElectricFieldStrength], other: MagneticFieldStrength
    ) -> Vector2[HeatFlux]: ...
    @overload
    def __rmul__(
        self: _Vector2Operators[ElectricFieldStrength], other: Permittivity
    ) -> Vector2[ElectricFluxDensity]: ...
    @overload
    def __rmul__(
        self: _Vector2Operators[ElectricFieldStrength], other: Proportion
    ) -> Vector2[ElectricFieldStrength]: ...
    @overload
    def __rmul__(
        self: _Vector2Operators[ElectricFieldStrength], other: SpecificCharge
    ) -> Vector2[Acceleration]: ...
    @overload
    def __rmul__(
        self: _Vector2Operators[ElectricFieldStrength], other: SpecificCurrent
    ) -> Vector2[Jerk]: ...
    @overload
    def __rmul__(
        self: _Vector2Operators[ElectricFluxDensity], other: Area
    ) -> Vector2[Charge]: ...
    @overload
    def __rmul__(
        self: _Vector2Operators[ElectricFluxDensity], other: ElectricFieldStrength
    ) -> Vector2[EnergyDensity]: ...
    @overload
    def __rmul__(
        self: _Vector2Operators[ElectricFluxDensity], other: Proportion
    ) -> Vector2[ElectricFluxDensity]: ...
    @overload
    def __rmul__(
        self: _Vector2Operators[FirstMomentOfMass], other: Acceleration
    ) -> Vector2[Energy]: ...
    @overload
    def __rmul__(
        self: _Vector2Operators[FirstMomentOfMass], other: AngularVelocity
    ) -> Vector2[Momentum]: ...
    @overload
    def __rmul__(
        self: _Vector2Operators[FirstMomentOfMass], other: FrequencySquared
    ) -> Vector2[Force]: ...
    @overload
    def __rmul__(
        self: _Vector2Operators[FirstMomentOfMass], other: Jerk
    ) -> Vector2[Power]: ...
    @overload
    def __rmul__(
        self: _Vector2Operators[FirstMomentOfMass], other: Length
    ) -> Vector2[MomentOfInertia]: ...
    @overload
    def __rmul__(
        self: _Vector2Operators[FirstMomentOfMass], other: Proportion
    ) -> Vector2[FirstMomentOfMass]: ...
    @overload
    def __rmul__(
        self: _Vector2Operators[FirstMomentOfMass], other: SpecificActivity
    ) -> Vector2[Velocity]: ...
    @overload
    def __rmul__(
        self: _Vector2Operators[FirstMomentOfMass], other: SurfaceActivity
    ) -> Vector2[DynamicViscosity]: ...
    @overload
    def __rmul__(self: _Vector2Operators[Force], other: Length) -> Vector2[Energy]: ...
    @overload
    def __rmul__(
        self: _Vector2Operators[Force], other: Proportion
    ) -> Vector2[Force]: ...
    @overload
    def __rmul__(
        self: _Vector2Operators[Force], other: SpecificActivity
    ) -> Vector2[Jerk]: ...
    @overload
    def __rmul__(self: _Vector2Operators[Force], other: Time) -> Vector2[Impulse]: ...
    @overload
    def __rmul__(
        self: _Vector2Operators[Force], other: TimeSquared
    ) -> Vector2[FirstMomentOfMass]: ...
    @overload
    def __rmul__(self: _Vector2Operators[Force], other: Velocity) -> Vector2[Power]: ...
    @overload
    def __rmul__(
        self: _Vector2Operators[Impulse], other: Acceleration
    ) -> Vector2[Power]: ...
    @overload
    def __rmul__(
        self: _Vector2Operators[Impulse], other: Frequency
    ) -> Vector2[Force]: ...
    @overload
    def __rmul__(
        self: _Vector2Operators[Impulse], other: Proportion
    ) -> Vector2[Impulse]: ...
    @overload
    def __rmul__(
        self: _Vector2Operators[Impulse], other: ReciprocalArea
    ) -> Vector2[DynamicViscosity]: ...
    @overload
    def __rmul__(
        self: _Vector2Operators[Impulse], other: SpecificActivity
    ) -> Vector2[Acceleration]: ...
    @overload
    def __rmul__(
        self: _Vector2Operators[Impulse], other: Time
    ) -> Vector2[FirstMomentOfMass]: ...
    @overload
    def __rmul__(
        self: _Vector2Operators[Impulse], other: Velocity
    ) -> Vector2[Energy]: ...
    @overload
    def __rmul__(
        self: _Vector2Operators[Jerk], other: FirstMomentOfMass
    ) -> Vector2[Power]: ...
    @overload
    def __rmul__(self: _Vector2Operators[Jerk], other: Frequency) -> Vector2[Snap]: ...
    @overload
    def __rmul__(
        self: _Vector2Operators[Jerk], other: Length
    ) -> Vector2[SpecificPower]: ...
    @overload
    def __rmul__(self: _Vector2Operators[Jerk], other: Proportion) -> Vector2[Jerk]: ...
    @overload
    def __rmul__(
        self: _Vector2Operators[Jerk], other: Time
    ) -> Vector2[Acceleration]: ...
    @overload
    def __rmul__(
        self: _Vector2Operators[Jerk], other: TimeCubed
    ) -> Vector2[Length]: ...
    @overload
    def __rmul__(
        self: _Vector2Operators[Jerk], other: TimeSquared
    ) -> Vector2[Velocity]: ...
    @overload
    def __rmul__(
        self: _Vector2Operators[Length], other: Acceleration
    ) -> Vector2[SpecificEnergy]: ...
    @overload
    def __rmul__(
        self: _Vector2Operators[Length], other: ActivityConcentration
    ) -> Vector2[SurfaceActivity]: ...
    @overload
    def __rmul__(
        self: _Vector2Operators[Length], other: AngularAcceleration
    ) -> Vector2[Acceleration]: ...
    @overload
    def __rmul__(
        self: _Vector2Operators[Length], other: AngularDisplacement
    ) -> Vector2[Length]: ...
    @overload
    def __rmul__(
        self: _Vector2Operators[Length], other: AngularJerk
    ) -> Vector2[Jerk]: ...
    @overload
    def __rmul__(
        self: _Vector2Operators[Length], other: AngularVelocity
    ) -> Vector2[Velocity]: ...
    @overload
    def __rmul__(
        self: _Vector2Operators[Length], other: AngularVelocitySquared
    ) -> Vector2[Acceleration]: ...
    @overload
    def __rmul__(self: _Vector2Operators[Length], other: Area) -> Vector2[Volume]: ...
    @overload
    def __rmul__(
        self: _Vector2Operators[Length], other: CurrentDensity
    ) -> Vector2[MagneticFieldStrength]: ...
    @overload
    def __rmul__(
        self: _Vector2Operators[Length], other: DynamicViscosity
    ) -> Vector2[MassFlowRate]: ...
    @overload
    def __rmul__(
        self: _Vector2Operators[Length], other: ElectricFieldStrength
    ) -> Vector2[Voltage]: ...
    @overload
    def __rmul__(
        self: _Vector2Operators[Length], other: ElectricalConductivity
    ) -> Vector2[Conductance]: ...
    @overload
    def __rmul__(
        self: _Vector2Operators[Length], other: EnergyDensity
    ) -> Vector2[SurfaceTension]: ...
    @overload
    def __rmul__(
        self: _Vector2Operators[Length], other: FirstMomentOfMass
    ) -> Vector2[MomentOfInertia]: ...
    @overload
    def __rmul__(self: _Vector2Operators[Length], other: Force) -> Vector2[Energy]: ...
    @overload
    def __rmul__(
        self: _Vector2Operators[Length], other: Frequency
    ) -> Vector2[Velocity]: ...
    @overload
    def __rmul__(
        self: _Vector2Operators[Length], other: FrequencyDrift
    ) -> Vector2[Acceleration]: ...
    @overload
    def __rmul__(
        self: _Vector2Operators[Length], other: FrequencySquared
    ) -> Vector2[Acceleration]: ...
    @overload
    def __rmul__(
        self: _Vector2Operators[Length], other: FuelConsumption
    ) -> Vector2[Volume]: ...
    @overload
    def __rmul__(
        self: _Vector2Operators[Length], other: Jerk
    ) -> Vector2[SpecificPower]: ...
    @overload
    def __rmul__(
        self: _Vector2Operators[Length], other: KinematicViscosity
    ) -> Vector2[VolumetricFlowRate]: ...
    @overload
    def __rmul__(self: _Vector2Operators[Length], other: Length) -> Vector2[Area]: ...
    @overload
    def __rmul__(
        self: _Vector2Operators[Length], other: LinearChargeDensity
    ) -> Vector2[Charge]: ...
    @overload
    def __rmul__(
        self: _Vector2Operators[Length], other: MagneticFieldStrength
    ) -> Vector2[Current]: ...
    @overload
    def __rmul__(
        self: _Vector2Operators[Length], other: Mass
    ) -> Vector2[FirstMomentOfMass]: ...
    @overload
    def __rmul__(
        self: _Vector2Operators[Length], other: Permeability
    ) -> Vector2[Inductance]: ...
    @overload
    def __rmul__(
        self: _Vector2Operators[Length], other: Permittivity
    ) -> Vector2[Capacitance]: ...
    @overload
    def __rmul__(
        self: _Vector2Operators[Length], other: Pressure
    ) -> Vector2[SurfaceTension]: ...
    @overload
    def __rmul__(
        self: _Vector2Operators[Length], other: Proportion
    ) -> Vector2[Length]: ...
    @overload
    def __rmul__(
        self: _Vector2Operators[Length], other: Resistance
    ) -> Vector2[ElectricalResistivity]: ...
    @overload
    def __rmul__(
        self: _Vector2Operators[Length], other: ResistancePerLength
    ) -> Vector2[Resistance]: ...
    @overload
    def __rmul__(
        self: _Vector2Operators[Length], other: SurfaceChargeDensity
    ) -> Vector2[LinearChargeDensity]: ...
    @overload
    def __rmul__(
        self: _Vector2Operators[Length], other: SurfaceTension
    ) -> Vector2[Force]: ...
    @overload
    def __rmul__(
        self: _Vector2Operators[Length], other: TemperatureDelta
    ) -> Vector2[LengthTemperature]: ...
    @overload
    def __rmul__(
        self: _Vector2Operators[Length], other: TemperatureGradient
    ) -> Vector2[TemperatureDelta]: ...
    @overload
    def __rmul__(
        self: _Vector2Operators[Length], other: ThermalConductivity
    ) -> Vector2[ThermalConductance]: ...
    @overload
    def __rmul__(
        self: _Vector2Operators[Length], other: Velocity
    ) -> Vector2[KinematicViscosity]: ...
    @overload
    def __rmul__(
        self: _Vector2Operators[Length], other: VolumeChargeDensity
    ) -> Vector2[SurfaceChargeDensity]: ...
    @overload
    def __rmul__(
        self: _Vector2Operators[MagneticFieldStrength], other: ElectricFieldStrength
    ) -> Vector2[HeatFlux]: ...
    @overload
    def __rmul__(
        self: _Vector2Operators[MagneticFieldStrength], other: ElectricalResistivity
    ) -> Vector2[Voltage]: ...
    @overload
    def __rmul__(
        self: _Vector2Operators[MagneticFieldStrength], other: Length
    ) -> Vector2[Current]: ...
    @overload
    def __rmul__(
        self: _Vector2Operators[MagneticFieldStrength], other: MagneticFlux
    ) -> Vector2[Force]: ...
    @overload
    def __rmul__(
        self: _Vector2Operators[MagneticFieldStrength], other: MagneticFluxDensity
    ) -> Vector2[EnergyDensity]: ...
    @overload
    def __rmul__(
        self: _Vector2Operators[MagneticFieldStrength], other: Permeability
    ) -> Vector2[MagneticFluxDensity]: ...
    @overload
    def __rmul__(
        self: _Vector2Operators[MagneticFieldStrength], other: Proportion
    ) -> Vector2[MagneticFieldStrength]: ...
    @overload
    def __rmul__(
        self: _Vector2Operators[MagneticFieldStrength], other: Resistance
    ) -> Vector2[ElectricFieldStrength]: ...
    @overload
    def __rmul__(
        self: _Vector2Operators[MagneticFieldStrength], other: Time
    ) -> Vector2[LinearChargeDensity]: ...
    @overload
    def __rmul__(
        self: _Vector2Operators[MagneticFluxDensity], other: Area
    ) -> Vector2[MagneticFlux]: ...
    @overload
    def __rmul__(
        self: _Vector2Operators[MagneticFluxDensity], other: Charge
    ) -> Vector2[MassFlowRate]: ...
    @overload
    def __rmul__(
        self: _Vector2Operators[MagneticFluxDensity], other: Conductance
    ) -> Vector2[SurfaceChargeDensity]: ...
    @overload
    def __rmul__(
        self: _Vector2Operators[MagneticFluxDensity], other: Current
    ) -> Vector2[SurfaceTension]: ...
    @overload
    def __rmul__(
        self: _Vector2Operators[MagneticFluxDensity], other: ElectricalConductivity
    ) -> Vector2[VolumeChargeDensity]: ...
    @overload
    def __rmul__(
        self: _Vector2Operators[MagneticFluxDensity], other: KinematicViscosity
    ) -> Vector2[Voltage]: ...
    @overload
    def __rmul__(
        self: _Vector2Operators[MagneticFluxDensity], other: LinearChargeDensity
    ) -> Vector2[DynamicViscosity]: ...
    @overload
    def __rmul__(
        self: _Vector2Operators[MagneticFluxDensity], other: MagneticFieldStrength
    ) -> Vector2[EnergyDensity]: ...
    @overload
    def __rmul__(
        self: _Vector2Operators[MagneticFluxDensity], other: Proportion
    ) -> Vector2[MagneticFluxDensity]: ...
    @overload
    def __rmul__(
        self: _Vector2Operators[MagneticFluxDensity], other: SpecificCharge
    ) -> Vector2[Frequency]: ...
    @overload
    def __rmul__(
        self: _Vector2Operators[MagneticFluxDensity], other: SpecificCurrent
    ) -> Vector2[FrequencySquared]: ...
    @overload
    def __rmul__(
        self: _Vector2Operators[MagneticFluxDensity], other: Velocity
    ) -> Vector2[ElectricFieldStrength]: ...
    @overload
    def __rmul__(
        self: _Vector2Operators[Magnetization], other: Proportion
    ) -> Vector2[Magnetization]: ...
    @overload
    def __rmul__(
        self: _Vector2Operators[Momentum], other: Acceleration
    ) -> Vector2[Power]: ...
    @overload
    def __rmul__(
        self: _Vector2Operators[Momentum], other: AngularVelocity
    ) -> Vector2[Force]: ...
    @overload
    def __rmul__(
        self: _Vector2Operators[Momentum], other: Frequency
    ) -> Vector2[Force]: ...
    @overload
    def __rmul__(
        self: _Vector2Operators[Momentum], other: Proportion
    ) -> Vector2[Momentum]: ...
    @overload
    def __rmul__(
        self: _Vector2Operators[Momentum], other: ReciprocalArea
    ) -> Vector2[DynamicViscosity]: ...
    @overload
    def __rmul__(
        self: _Vector2Operators[Momentum], other: SpecificActivity
    ) -> Vector2[Acceleration]: ...
    @overload
    def __rmul__(
        self: _Vector2Operators[Momentum], other: Time
    ) -> Vector2[FirstMomentOfMass]: ...
    @overload
    def __rmul__(
        self: _Vector2Operators[Momentum], other: Velocity
    ) -> Vector2[Energy]: ...
    @overload
    def __rmul__(self: _Vector2Operators[Snap], other: Proportion) -> Vector2[Snap]: ...
    @overload
    def __rmul__(self: _Vector2Operators[Snap], other: Time) -> Vector2[Jerk]: ...
    @overload
    def __rmul__(
        self: _Vector2Operators[Snap], other: TimeCubed
    ) -> Vector2[Velocity]: ...
    @overload
    def __rmul__(
        self: _Vector2Operators[Snap], other: TimeFourthPower
    ) -> Vector2[Length]: ...
    @overload
    def __rmul__(
        self: _Vector2Operators[Snap], other: TimeSquared
    ) -> Vector2[Acceleration]: ...
    @overload
    def __rmul__(
        self: _Vector2Operators[TemperatureGradient], other: Area
    ) -> Vector2[LengthTemperature]: ...
    @overload
    def __rmul__(
        self: _Vector2Operators[TemperatureGradient], other: HeatCapacity
    ) -> Vector2[Force]: ...
    @overload
    def __rmul__(
        self: _Vector2Operators[TemperatureGradient], other: Length
    ) -> Vector2[TemperatureDelta]: ...
    @overload
    def __rmul__(
        self: _Vector2Operators[TemperatureGradient], other: Proportion
    ) -> Vector2[TemperatureGradient]: ...
    @overload
    def __rmul__(
        self: _Vector2Operators[TemperatureGradient], other: SpecificHeatCapacity
    ) -> Vector2[Acceleration]: ...
    @overload
    def __rmul__(
        self: _Vector2Operators[TemperatureGradient], other: ThermalConductivity
    ) -> Vector2[HeatFlux]: ...
    @overload
    def __rmul__(
        self: _Vector2Operators[TemperatureGradient], other: Velocity
    ) -> Vector2[HeatingRate]: ...
    @overload
    def __rmul__(
        self: _Vector2Operators[Torque], other: AngularDisplacement
    ) -> Vector2[Energy]: ...
    @overload
    def __rmul__(
        self: _Vector2Operators[Torque], other: AngularVelocity
    ) -> Vector2[Power]: ...
    @overload
    def __rmul__(
        self: _Vector2Operators[Torque], other: Proportion
    ) -> Vector2[Torque]: ...
    @overload
    def __rmul__(
        self: _Vector2Operators[Torque], other: Time
    ) -> Vector2[AngularMomentum]: ...
    @overload
    def __rmul__(
        self: _Vector2Operators[Velocity], other: Acceleration
    ) -> Vector2[SpecificPower]: ...
    @overload
    def __rmul__(
        self: _Vector2Operators[Velocity], other: AngularVelocity
    ) -> Vector2[Acceleration]: ...
    @overload
    def __rmul__(
        self: _Vector2Operators[Velocity], other: Area
    ) -> Vector2[VolumetricFlowRate]: ...
    @overload
    def __rmul__(
        self: _Vector2Operators[Velocity], other: DynamicViscosity
    ) -> Vector2[SurfaceTension]: ...
    @overload
    def __rmul__(
        self: _Vector2Operators[Velocity], other: EnergyDensity
    ) -> Vector2[HeatFlux]: ...
    @overload
    def __rmul__(self: _Vector2Operators[Velocity], other: Force) -> Vector2[Power]: ...
    @overload
    def __rmul__(
        self: _Vector2Operators[Velocity], other: Frequency
    ) -> Vector2[Acceleration]: ...
    @overload
    def __rmul__(
        self: _Vector2Operators[Velocity], other: FrequencySquared
    ) -> Vector2[Jerk]: ...
    @overload
    def __rmul__(
        self: _Vector2Operators[Velocity], other: Impulse
    ) -> Vector2[Energy]: ...
    @overload
    def __rmul__(
        self: _Vector2Operators[Velocity], other: Inductance
    ) -> Vector2[ElectricalResistivity]: ...
    @overload
    def __rmul__(
        self: _Vector2Operators[Velocity], other: Length
    ) -> Vector2[KinematicViscosity]: ...
    @overload
    def __rmul__(
        self: _Vector2Operators[Velocity], other: LinearChargeDensity
    ) -> Vector2[Current]: ...
    @overload
    def __rmul__(
        self: _Vector2Operators[Velocity], other: MagneticFluxDensity
    ) -> Vector2[ElectricFieldStrength]: ...
    @overload
    def __rmul__(
        self: _Vector2Operators[Velocity], other: Mass
    ) -> Vector2[Momentum]: ...
    @overload
    def __rmul__(
        self: _Vector2Operators[Velocity], other: MassFlowRate
    ) -> Vector2[Force]: ...
    @overload
    def __rmul__(
        self: _Vector2Operators[Velocity], other: Momentum
    ) -> Vector2[Energy]: ...
    @overload
    def __rmul__(
        self: _Vector2Operators[Velocity], other: Permeability
    ) -> Vector2[Resistance]: ...
    @overload
    def __rmul__(
        self: _Vector2Operators[Velocity], other: Permittivity
    ) -> Vector2[Conductance]: ...
    @overload
    def __rmul__(
        self: _Vector2Operators[Velocity], other: Pressure
    ) -> Vector2[HeatFlux]: ...
    @overload
    def __rmul__(
        self: _Vector2Operators[Velocity], other: Proportion
    ) -> Vector2[Velocity]: ...
    @overload
    def __rmul__(
        self: _Vector2Operators[Velocity], other: SurfaceChargeDensity
    ) -> Vector2[MagneticFieldStrength]: ...
    @overload
    def __rmul__(
        self: _Vector2Operators[Velocity], other: TemperatureGradient
    ) -> Vector2[HeatingRate]: ...
    @overload
    def __rmul__(self: _Vector2Operators[Velocity], other: Time) -> Vector2[Length]: ...
    @overload
    def __rmul__(
        self: _Vector2Operators[Velocity], other: Velocity
    ) -> Vector2[VelocitySquared]: ...
    @overload
    def __rmul__(
        self: _Vector2Operators[Velocity], other: VolumeChargeDensity
    ) -> Vector2[CurrentDensity]: ...
    @overload
    def __rmul__(
        self: _Vector2Operators[Voltage], other: Capacitance
    ) -> Vector2[Charge]: ...
    @overload
    def __rmul__(
        self: _Vector2Operators[Voltage], other: Charge
    ) -> Vector2[Energy]: ...
    @overload
    def __rmul__(
        self: _Vector2Operators[Voltage], other: Conductance
    ) -> Vector2[Current]: ...
    @overload
    def __rmul__(
        self: _Vector2Operators[Voltage], other: Current
    ) -> Vector2[Power]: ...
    @overload
    def __rmul__(
        self: _Vector2Operators[Voltage], other: CurrentDensity
    ) -> Vector2[HeatFlux]: ...
    @overload
    def __rmul__(
        self: _Vector2Operators[Voltage], other: ElectricalConductivity
    ) -> Vector2[MagneticFieldStrength]: ...
    @overload
    def __rmul__(
        self: _Vector2Operators[Voltage], other: LinearChargeDensity
    ) -> Vector2[Force]: ...
    @overload
    def __rmul__(
        self: _Vector2Operators[Voltage], other: MolarCharge
    ) -> Vector2[MolarEnergy]: ...
    @overload
    def __rmul__(
        self: _Vector2Operators[Voltage], other: Permittivity
    ) -> Vector2[LinearChargeDensity]: ...
    @overload
    def __rmul__(
        self: _Vector2Operators[Voltage], other: Proportion
    ) -> Vector2[Voltage]: ...
    @overload
    def __rmul__(
        self: _Vector2Operators[Voltage], other: SpecificCurrent
    ) -> Vector2[SpecificPower]: ...
    @overload
    def __rmul__(
        self: _Vector2Operators[Voltage], other: SurfaceChargeDensity
    ) -> Vector2[SurfaceTension]: ...
    @overload
    def __rmul__(
        self: _Vector2Operators[Voltage], other: Time
    ) -> Vector2[MagneticFlux]: ...
    @overload
    def __rmul__(
        self: _Vector2Operators[Voltage], other: Voltage
    ) -> Vector2[VoltageSquared]: ...
    @overload
    def __rmul__(self, other: Numeric | Proportion) -> Self: ...
    def __rmul__(self, other: Any) -> Any:
        return self._operate("__rmul__", other)

    @overload
    def __truediv__(
        self: _Vector2Operators[Acceleration], other: Acceleration
    ) -> Vector2[Proportion]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[Acceleration], other: AngularAcceleration
    ) -> Vector2[Length]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[Acceleration], other: AngularVelocity
    ) -> Vector2[Velocity]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[Acceleration], other: AngularVelocitySquared
    ) -> Vector2[Length]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[Acceleration], other: ElectricFieldStrength
    ) -> Vector2[SpecificCharge]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[Acceleration], other: Frequency
    ) -> Vector2[Velocity]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[Acceleration], other: FrequencyDrift
    ) -> Vector2[Length]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[Acceleration], other: FrequencySquared
    ) -> Vector2[Length]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[Acceleration], other: Impulse
    ) -> Vector2[SpecificActivity]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[Acceleration], other: Jerk
    ) -> Vector2[Time]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[Acceleration], other: Length
    ) -> Vector2[FrequencySquared]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[Acceleration], other: Momentum
    ) -> Vector2[SpecificActivity]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[Acceleration], other: Proportion
    ) -> Vector2[Acceleration]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[Acceleration], other: Snap
    ) -> Vector2[TimeSquared]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[Acceleration], other: SpecificCharge
    ) -> Vector2[ElectricFieldStrength]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[Acceleration], other: SpecificHeatCapacity
    ) -> Vector2[TemperatureGradient]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[Acceleration], other: SurfaceActivity
    ) -> Vector2[VolumetricFlowRate]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[Acceleration], other: TemperatureGradient
    ) -> Vector2[SpecificHeatCapacity]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[Acceleration], other: Time
    ) -> Vector2[Jerk]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[Acceleration], other: TimeSquared
    ) -> Vector2[Snap]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[Acceleration], other: Velocity
    ) -> Vector2[Frequency]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[Acceleration], other: VolumetricFlowRate
    ) -> Vector2[SurfaceActivity]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[AngularAcceleration], other: AngularAcceleration
    ) -> Vector2[Proportion]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[AngularAcceleration], other: AngularDisplacement
    ) -> Vector2[FrequencySquared]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[AngularAcceleration], other: AngularJerk
    ) -> Vector2[Time]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[AngularAcceleration], other: AngularVelocity
    ) -> Vector2[Frequency]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[AngularAcceleration], other: Frequency
    ) -> Vector2[AngularVelocity]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[AngularAcceleration], other: FrequencySquared
    ) -> Vector2[AngularDisplacement]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[AngularAcceleration], other: Proportion
    ) -> Vector2[AngularAcceleration]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[AngularAcceleration], other: Time
    ) -> Vector2[AngularJerk]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[AngularMomentum], other: AngularMomentum
    ) -> Vector2[Proportion]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[AngularMomentum], other: AngularVelocity
    ) -> Vector2[MomentOfInertia]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[AngularMomentum], other: MomentOfInertia
    ) -> Vector2[AngularVelocity]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[AngularMomentum], other: Proportion
    ) -> Vector2[AngularMomentum]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[AngularMomentum], other: Time
    ) -> Vector2[Torque]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[AngularMomentum], other: Torque
    ) -> Vector2[Time]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[AngularVelocity], other: AngularAcceleration
    ) -> Vector2[Time]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[AngularVelocity], other: AngularDisplacement
    ) -> Vector2[Frequency]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[AngularVelocity], other: AngularJerk
    ) -> Vector2[TimeSquared]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[AngularVelocity], other: AngularVelocity
    ) -> Vector2[Proportion]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[AngularVelocity], other: Frequency
    ) -> Vector2[AngularDisplacement]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[AngularVelocity], other: Proportion
    ) -> Vector2[AngularVelocity]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[AngularVelocity], other: Time
    ) -> Vector2[AngularAcceleration]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[AngularVelocity], other: TimeSquared
    ) -> Vector2[AngularJerk]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[Current], other: Area
    ) -> Vector2[CurrentDensity]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[Current], other: Charge
    ) -> Vector2[Frequency]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[Current], other: Conductance
    ) -> Vector2[Voltage]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[Current], other: Current
    ) -> Vector2[Proportion]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[Current], other: CurrentDensity
    ) -> Vector2[Area]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[Current], other: Frequency
    ) -> Vector2[Charge]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[Current], other: KinematicViscosity
    ) -> Vector2[SurfaceChargeDensity]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[Current], other: Length
    ) -> Vector2[MagneticFieldStrength]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[Current], other: LinearChargeDensity
    ) -> Vector2[Velocity]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[Current], other: MagneticFieldStrength
    ) -> Vector2[Length]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[Current], other: Mass
    ) -> Vector2[SpecificCurrent]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[Current], other: MassFlowRate
    ) -> Vector2[SpecificCharge]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[Current], other: MolarCharge
    ) -> Vector2[MolarFlowRate]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[Current], other: MolarFlowRate
    ) -> Vector2[MolarCharge]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[Current], other: Proportion
    ) -> Vector2[Current]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[Current], other: SpecificCharge
    ) -> Vector2[MassFlowRate]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[Current], other: SpecificCurrent
    ) -> Vector2[Mass]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[Current], other: SurfaceChargeDensity
    ) -> Vector2[KinematicViscosity]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[Current], other: Velocity
    ) -> Vector2[LinearChargeDensity]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[Current], other: Voltage
    ) -> Vector2[Conductance]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[Current], other: VolumeChargeDensity
    ) -> Vector2[VolumetricFlowRate]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[Current], other: VolumetricFlowRate
    ) -> Vector2[VolumeChargeDensity]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[CurrentDensity], other: Charge
    ) -> Vector2[SurfaceActivity]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[CurrentDensity], other: Current
    ) -> Vector2[ReciprocalArea]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[CurrentDensity], other: CurrentDensity
    ) -> Vector2[Proportion]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[CurrentDensity], other: ElectricFieldStrength
    ) -> Vector2[ElectricalConductivity]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[CurrentDensity], other: ElectricalConductivity
    ) -> Vector2[ElectricFieldStrength]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[CurrentDensity], other: Frequency
    ) -> Vector2[SurfaceChargeDensity]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[CurrentDensity], other: Proportion
    ) -> Vector2[CurrentDensity]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[CurrentDensity], other: ReciprocalArea
    ) -> Vector2[Current]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[CurrentDensity], other: SurfaceActivity
    ) -> Vector2[Charge]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[CurrentDensity], other: SurfaceChargeDensity
    ) -> Vector2[Frequency]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[CurrentDensity], other: Velocity
    ) -> Vector2[VolumeChargeDensity]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[CurrentDensity], other: VolumeChargeDensity
    ) -> Vector2[Velocity]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[ElectricFieldStrength], other: Current
    ) -> Vector2[ResistancePerLength]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[ElectricFieldStrength], other: CurrentDensity
    ) -> Vector2[ElectricalResistivity]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[ElectricFieldStrength], other: ElectricFieldStrength
    ) -> Vector2[Proportion]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[ElectricFieldStrength], other: ElectricalResistivity
    ) -> Vector2[CurrentDensity]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[ElectricFieldStrength], other: MagneticFieldStrength
    ) -> Vector2[Resistance]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[ElectricFieldStrength], other: MagneticFluxDensity
    ) -> Vector2[Velocity]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[ElectricFieldStrength], other: Proportion
    ) -> Vector2[ElectricFieldStrength]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[ElectricFieldStrength], other: Resistance
    ) -> Vector2[MagneticFieldStrength]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[ElectricFieldStrength], other: ResistancePerLength
    ) -> Vector2[Current]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[ElectricFieldStrength], other: Velocity
    ) -> Vector2[MagneticFluxDensity]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[ElectricFluxDensity], other: ElectricFieldStrength
    ) -> Vector2[Permittivity]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[ElectricFluxDensity], other: ElectricFluxDensity
    ) -> Vector2[Proportion]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[ElectricFluxDensity], other: Permittivity
    ) -> Vector2[ElectricFieldStrength]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[ElectricFluxDensity], other: Proportion
    ) -> Vector2[ElectricFluxDensity]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[FirstMomentOfMass], other: FirstMomentOfMass
    ) -> Vector2[Proportion]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[FirstMomentOfMass], other: Force
    ) -> Vector2[TimeSquared]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[FirstMomentOfMass], other: Impulse
    ) -> Vector2[Time]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[FirstMomentOfMass], other: Length
    ) -> Vector2[Mass]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[FirstMomentOfMass], other: Mass
    ) -> Vector2[Length]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[FirstMomentOfMass], other: Momentum
    ) -> Vector2[Time]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[FirstMomentOfMass], other: Proportion
    ) -> Vector2[FirstMomentOfMass]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[FirstMomentOfMass], other: TimeSquared
    ) -> Vector2[Force]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[Force], other: Acceleration
    ) -> Vector2[Mass]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[Force], other: AngularVelocity
    ) -> Vector2[Momentum]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[Force], other: Area
    ) -> Vector2[Pressure]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[Force], other: Charge
    ) -> Vector2[ElectricFieldStrength]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[Force], other: CurrentSquared
    ) -> Vector2[Permeability]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[Force], other: DynamicViscosity
    ) -> Vector2[KinematicViscosity]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[Force], other: ElectricFieldStrength
    ) -> Vector2[Charge]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[Force], other: EnergyDensity
    ) -> Vector2[Area]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[Force], other: FirstMomentOfMass
    ) -> Vector2[FrequencySquared]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[Force], other: Force
    ) -> Vector2[Proportion]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[Force], other: Frequency
    ) -> Vector2[Impulse]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[Force], other: FrequencySquared
    ) -> Vector2[FirstMomentOfMass]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[Force], other: HeatCapacity
    ) -> Vector2[TemperatureGradient]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[Force], other: Impulse
    ) -> Vector2[Frequency]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[Force], other: KinematicViscosity
    ) -> Vector2[DynamicViscosity]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[Force], other: Length
    ) -> Vector2[SurfaceTension]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[Force], other: LinearChargeDensity
    ) -> Vector2[Voltage]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[Force], other: MagneticFieldStrength
    ) -> Vector2[MagneticFlux]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[Force], other: MagneticFlux
    ) -> Vector2[MagneticFieldStrength]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[Force], other: Mass
    ) -> Vector2[Acceleration]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[Force], other: MassFlowRate
    ) -> Vector2[Velocity]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[Force], other: Momentum
    ) -> Vector2[Frequency]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[Force], other: Permeability
    ) -> Vector2[CurrentSquared]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[Force], other: Permittivity
    ) -> Vector2[VoltageSquared]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[Force], other: Pressure
    ) -> Vector2[Area]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[Force], other: Proportion
    ) -> Vector2[Force]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[Force], other: SurfaceTension
    ) -> Vector2[Length]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[Force], other: TemperatureGradient
    ) -> Vector2[HeatCapacity]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[Force], other: Velocity
    ) -> Vector2[MassFlowRate]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[Force], other: Voltage
    ) -> Vector2[LinearChargeDensity]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[Force], other: VoltageSquared
    ) -> Vector2[Permittivity]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[Impulse], other: Area
    ) -> Vector2[DynamicViscosity]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[Impulse], other: DynamicViscosity
    ) -> Vector2[Area]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[Impulse], other: FirstMomentOfMass
    ) -> Vector2[Frequency]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[Impulse], other: Force
    ) -> Vector2[Time]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[Impulse], other: Frequency
    ) -> Vector2[FirstMomentOfMass]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[Impulse], other: Impulse
    ) -> Vector2[Proportion]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[Impulse], other: Length
    ) -> Vector2[MassFlowRate]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[Impulse], other: LinearChargeDensity
    ) -> Vector2[MagneticFlux]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[Impulse], other: MagneticFlux
    ) -> Vector2[LinearChargeDensity]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[Impulse], other: Mass
    ) -> Vector2[Velocity]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[Impulse], other: MassFlowRate
    ) -> Vector2[Length]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[Impulse], other: Momentum
    ) -> Vector2[Proportion]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[Impulse], other: Proportion
    ) -> Vector2[Impulse]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[Impulse], other: Time
    ) -> Vector2[Force]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[Impulse], other: Velocity
    ) -> Vector2[Mass]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[Jerk], other: Acceleration
    ) -> Vector2[Frequency]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[Jerk], other: AngularJerk
    ) -> Vector2[Length]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[Jerk], other: ElectricFieldStrength
    ) -> Vector2[SpecificCurrent]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[Jerk], other: Force
    ) -> Vector2[SpecificActivity]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[Jerk], other: Frequency
    ) -> Vector2[Acceleration]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[Jerk], other: FrequencySquared
    ) -> Vector2[Velocity]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[Jerk], other: Jerk
    ) -> Vector2[Proportion]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[Jerk], other: Proportion
    ) -> Vector2[Jerk]: ...
    @overload
    def __truediv__(self: _Vector2Operators[Jerk], other: Snap) -> Vector2[Time]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[Jerk], other: SpecificActivity
    ) -> Vector2[Force]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[Jerk], other: SpecificCurrent
    ) -> Vector2[ElectricFieldStrength]: ...
    @overload
    def __truediv__(self: _Vector2Operators[Jerk], other: Time) -> Vector2[Snap]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[Jerk], other: Velocity
    ) -> Vector2[FrequencySquared]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[Length], other: Acceleration
    ) -> Vector2[TimeSquared]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[Length], other: AngularDisplacement
    ) -> Vector2[Length]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[Length], other: Conductance
    ) -> Vector2[ElectricalResistivity]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[Length], other: ElectricalResistivity
    ) -> Vector2[Conductance]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[Length], other: FuelEconomy
    ) -> Vector2[Volume]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[Length], other: Jerk
    ) -> Vector2[TimeCubed]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[Length], other: Length
    ) -> Vector2[Proportion]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[Length], other: LengthTemperature
    ) -> Vector2[ReciprocalTemperature]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[Length], other: Proportion
    ) -> Vector2[Length]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[Length], other: ReciprocalArea
    ) -> Vector2[Volume]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[Length], other: ReciprocalTemperature
    ) -> Vector2[LengthTemperature]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[Length], other: Snap
    ) -> Vector2[TimeFourthPower]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[Length], other: Time
    ) -> Vector2[Velocity]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[Length], other: TimeCubed
    ) -> Vector2[Jerk]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[Length], other: TimeFourthPower
    ) -> Vector2[Snap]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[Length], other: TimeSquared
    ) -> Vector2[Acceleration]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[Length], other: Velocity
    ) -> Vector2[Time]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[Length], other: Volume
    ) -> Vector2[ReciprocalArea]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[MagneticFieldStrength], other: Conductance
    ) -> Vector2[ElectricFieldStrength]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[MagneticFieldStrength], other: CurrentDensity
    ) -> Vector2[Length]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[MagneticFieldStrength], other: DynamicViscosity
    ) -> Vector2[SpecificCharge]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[MagneticFieldStrength], other: ElectricFieldStrength
    ) -> Vector2[Conductance]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[MagneticFieldStrength], other: ElectricalConductivity
    ) -> Vector2[Voltage]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[MagneticFieldStrength], other: Frequency
    ) -> Vector2[LinearChargeDensity]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[MagneticFieldStrength], other: KinematicViscosity
    ) -> Vector2[VolumeChargeDensity]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[MagneticFieldStrength], other: Length
    ) -> Vector2[CurrentDensity]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[MagneticFieldStrength], other: LinearChargeDensity
    ) -> Vector2[Frequency]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[MagneticFieldStrength], other: MagneticFieldStrength
    ) -> Vector2[Proportion]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[MagneticFieldStrength], other: Proportion
    ) -> Vector2[MagneticFieldStrength]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[MagneticFieldStrength], other: SpecificCharge
    ) -> Vector2[DynamicViscosity]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[MagneticFieldStrength], other: SurfaceChargeDensity
    ) -> Vector2[Velocity]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[MagneticFieldStrength], other: Velocity
    ) -> Vector2[SurfaceChargeDensity]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[MagneticFieldStrength], other: Voltage
    ) -> Vector2[ElectricalConductivity]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[MagneticFieldStrength], other: VolumeChargeDensity
    ) -> Vector2[KinematicViscosity]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[MagneticFluxDensity], other: CurrentDensity
    ) -> Vector2[Inductance]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[MagneticFluxDensity], other: ElectricalResistivity
    ) -> Vector2[VolumeChargeDensity]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[MagneticFluxDensity], other: Inductance
    ) -> Vector2[CurrentDensity]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[MagneticFluxDensity], other: LinearChargeDensity
    ) -> Vector2[ResistancePerLength]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[MagneticFluxDensity], other: MagneticFieldStrength
    ) -> Vector2[Permeability]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[MagneticFluxDensity], other: MagneticFlux
    ) -> Vector2[ReciprocalArea]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[MagneticFluxDensity], other: MagneticFluxDensity
    ) -> Vector2[Proportion]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[MagneticFluxDensity], other: Permeability
    ) -> Vector2[MagneticFieldStrength]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[MagneticFluxDensity], other: Proportion
    ) -> Vector2[MagneticFluxDensity]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[MagneticFluxDensity], other: ReciprocalArea
    ) -> Vector2[MagneticFlux]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[MagneticFluxDensity], other: Resistance
    ) -> Vector2[SurfaceChargeDensity]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[MagneticFluxDensity], other: ResistancePerLength
    ) -> Vector2[LinearChargeDensity]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[MagneticFluxDensity], other: SurfaceChargeDensity
    ) -> Vector2[Resistance]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[MagneticFluxDensity], other: VolumeChargeDensity
    ) -> Vector2[ElectricalResistivity]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[Magnetization], other: Magnetization
    ) -> Vector2[Proportion]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[Magnetization], other: Proportion
    ) -> Vector2[Magnetization]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[Momentum], other: AngularVelocity
    ) -> Vector2[FirstMomentOfMass]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[Momentum], other: Area
    ) -> Vector2[DynamicViscosity]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[Momentum], other: DynamicViscosity
    ) -> Vector2[Area]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[Momentum], other: FirstMomentOfMass
    ) -> Vector2[Frequency]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[Momentum], other: Force
    ) -> Vector2[Time]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[Momentum], other: Frequency
    ) -> Vector2[FirstMomentOfMass]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[Momentum], other: Impulse
    ) -> Vector2[Proportion]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[Momentum], other: Length
    ) -> Vector2[MassFlowRate]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[Momentum], other: LinearChargeDensity
    ) -> Vector2[MagneticFlux]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[Momentum], other: MagneticFlux
    ) -> Vector2[LinearChargeDensity]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[Momentum], other: Mass
    ) -> Vector2[Velocity]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[Momentum], other: MassFlowRate
    ) -> Vector2[Length]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[Momentum], other: Momentum
    ) -> Vector2[Proportion]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[Momentum], other: Proportion
    ) -> Vector2[Momentum]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[Momentum], other: Time
    ) -> Vector2[Force]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[Momentum], other: Velocity
    ) -> Vector2[Mass]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[Snap], other: Acceleration
    ) -> Vector2[FrequencySquared]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[Snap], other: Frequency
    ) -> Vector2[Jerk]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[Snap], other: FrequencySquared
    ) -> Vector2[Acceleration]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[Snap], other: Jerk
    ) -> Vector2[Frequency]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[Snap], other: Proportion
    ) -> Vector2[Snap]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[Snap], other: Snap
    ) -> Vector2[Proportion]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[TemperatureGradient], other: LengthTemperature
    ) -> Vector2[ReciprocalArea]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[TemperatureGradient], other: Proportion
    ) -> Vector2[TemperatureGradient]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[TemperatureGradient], other: ReciprocalArea
    ) -> Vector2[LengthTemperature]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[TemperatureGradient], other: TemperatureGradient
    ) -> Vector2[Proportion]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[Torque], other: AngularAcceleration
    ) -> Vector2[MomentOfInertia]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[Torque], other: AngularMomentum
    ) -> Vector2[Frequency]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[Torque], other: Force
    ) -> Vector2[Length]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[Torque], other: Frequency
    ) -> Vector2[AngularMomentum]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[Torque], other: Length
    ) -> Vector2[Force]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[Torque], other: MomentOfInertia
    ) -> Vector2[AngularAcceleration]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[Torque], other: Proportion
    ) -> Vector2[Torque]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[Torque], other: Torque
    ) -> Vector2[Proportion]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[Velocity], other: Acceleration
    ) -> Vector2[Time]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[Velocity], other: AngularVelocity
    ) -> Vector2[Length]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[Velocity], other: FirstMomentOfMass
    ) -> Vector2[SpecificActivity]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[Velocity], other: Frequency
    ) -> Vector2[Length]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[Velocity], other: Jerk
    ) -> Vector2[TimeSquared]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[Velocity], other: Length
    ) -> Vector2[Frequency]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[Velocity], other: Proportion
    ) -> Vector2[Velocity]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[Velocity], other: ReciprocalArea
    ) -> Vector2[VolumetricFlowRate]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[Velocity], other: Snap
    ) -> Vector2[TimeCubed]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[Velocity], other: SpecificActivity
    ) -> Vector2[FirstMomentOfMass]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[Velocity], other: SurfaceActivity
    ) -> Vector2[Volume]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[Velocity], other: Time
    ) -> Vector2[Acceleration]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[Velocity], other: TimeCubed
    ) -> Vector2[Snap]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[Velocity], other: TimeSquared
    ) -> Vector2[Jerk]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[Velocity], other: Velocity
    ) -> Vector2[Proportion]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[Velocity], other: Volume
    ) -> Vector2[SurfaceActivity]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[Velocity], other: VolumetricFlowRate
    ) -> Vector2[ReciprocalArea]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[Voltage], other: Current
    ) -> Vector2[Resistance]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[Voltage], other: ElectricFieldStrength
    ) -> Vector2[Length]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[Voltage], other: ElectricalResistivity
    ) -> Vector2[MagneticFieldStrength]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[Voltage], other: Frequency
    ) -> Vector2[MagneticFlux]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[Voltage], other: KinematicViscosity
    ) -> Vector2[MagneticFluxDensity]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[Voltage], other: Length
    ) -> Vector2[ElectricFieldStrength]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[Voltage], other: MagneticFieldStrength
    ) -> Vector2[ElectricalResistivity]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[Voltage], other: MagneticFlux
    ) -> Vector2[Frequency]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[Voltage], other: MagneticFluxDensity
    ) -> Vector2[KinematicViscosity]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[Voltage], other: Proportion
    ) -> Vector2[Voltage]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[Voltage], other: Resistance
    ) -> Vector2[Current]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[Voltage], other: Voltage
    ) -> Vector2[Proportion]: ...
    @overload
    def __truediv__(self, other: Numeric | Proportion) -> Self: ...
    def __truediv__(self, other: Any) -> Any:
        return self._operate("__truediv__", other)

    @overload
    def cross_z(
        self: _Vector2Operators[AngularVelocity], other: Vector2[Length]
    ) -> Velocity: ...
    @overload
    def cross_z(self: _Vector2Operators[Length], other: Vector2[Force]) -> Torque: ...
    @overload
    def cross_z(self: _Vector2Operators[Length], other: Vector2[Length]) -> Area: ...
    @overload
    def cross_z(
        self: _Vector2Operators[Velocity], other: Vector2[MagneticFluxDensity]
    ) -> ElectricFieldStrength: ...
    def cross_z(self, other: Any) -> Any:
        return self._operate("cross_z", other)

    @overload
    def dot(
        self: _Vector2Operators[Acceleration], other: Vector2[FirstMomentOfMass]
    ) -> Energy: ...
    @overload
    def dot(
        self: _Vector2Operators[Acceleration], other: Vector2[Impulse]
    ) -> Power: ...
    @overload
    def dot(
        self: _Vector2Operators[Acceleration], other: Vector2[Length]
    ) -> SpecificEnergy: ...
    @overload
    def dot(
        self: _Vector2Operators[Acceleration], other: Vector2[Momentum]
    ) -> Power: ...
    @overload
    def dot(
        self: _Vector2Operators[Acceleration], other: Vector2[Velocity]
    ) -> SpecificPower: ...
    @overload
    def dot(
        self: _Vector2Operators[AngularAcceleration], other: Vector2[AngularMomentum]
    ) -> Power: ...
    @overload
    def dot(
        self: _Vector2Operators[AngularAcceleration], other: Vector2[Length]
    ) -> Acceleration: ...
    @overload
    def dot(
        self: _Vector2Operators[AngularMomentum], other: Vector2[AngularAcceleration]
    ) -> Power: ...
    @overload
    def dot(
        self: _Vector2Operators[AngularMomentum], other: Vector2[AngularVelocity]
    ) -> Energy: ...
    @overload
    def dot(
        self: _Vector2Operators[AngularVelocity], other: Vector2[AngularMomentum]
    ) -> Energy: ...
    @overload
    def dot(
        self: _Vector2Operators[AngularVelocity], other: Vector2[AngularVelocity]
    ) -> AngularVelocitySquared: ...
    @overload
    def dot(
        self: _Vector2Operators[AngularVelocity], other: Vector2[FirstMomentOfMass]
    ) -> Momentum: ...
    @overload
    def dot(
        self: _Vector2Operators[AngularVelocity], other: Vector2[Length]
    ) -> Velocity: ...
    @overload
    def dot(
        self: _Vector2Operators[AngularVelocity], other: Vector2[Momentum]
    ) -> Force: ...
    @overload
    def dot(
        self: _Vector2Operators[AngularVelocity], other: Vector2[Torque]
    ) -> Power: ...
    @overload
    def dot(
        self: _Vector2Operators[AngularVelocity], other: Vector2[Velocity]
    ) -> Acceleration: ...
    @overload
    def dot(
        self: _Vector2Operators[Current], other: Vector2[Current]
    ) -> CurrentSquared: ...
    @overload
    def dot(
        self: _Vector2Operators[Current], other: Vector2[MagneticFluxDensity]
    ) -> SurfaceTension: ...
    @overload
    def dot(self: _Vector2Operators[Current], other: Vector2[Voltage]) -> Power: ...
    @overload
    def dot(
        self: _Vector2Operators[CurrentDensity], other: Vector2[Length]
    ) -> MagneticFieldStrength: ...
    @overload
    def dot(
        self: _Vector2Operators[CurrentDensity], other: Vector2[Voltage]
    ) -> HeatFlux: ...
    @overload
    def dot(
        self: _Vector2Operators[ElectricFieldStrength],
        other: Vector2[ElectricFieldStrength],
    ) -> ElectricFieldStrengthSquared: ...
    @overload
    def dot(
        self: _Vector2Operators[ElectricFieldStrength],
        other: Vector2[ElectricFluxDensity],
    ) -> EnergyDensity: ...
    @overload
    def dot(
        self: _Vector2Operators[ElectricFieldStrength], other: Vector2[Length]
    ) -> Voltage: ...
    @overload
    def dot(
        self: _Vector2Operators[ElectricFieldStrength],
        other: Vector2[MagneticFieldStrength],
    ) -> HeatFlux: ...
    @overload
    def dot(
        self: _Vector2Operators[ElectricFluxDensity],
        other: Vector2[ElectricFieldStrength],
    ) -> EnergyDensity: ...
    @overload
    def dot(
        self: _Vector2Operators[FirstMomentOfMass], other: Vector2[Acceleration]
    ) -> Energy: ...
    @overload
    def dot(
        self: _Vector2Operators[FirstMomentOfMass], other: Vector2[AngularVelocity]
    ) -> Momentum: ...
    @overload
    def dot(
        self: _Vector2Operators[FirstMomentOfMass], other: Vector2[Jerk]
    ) -> Power: ...
    @overload
    def dot(
        self: _Vector2Operators[FirstMomentOfMass], other: Vector2[Length]
    ) -> MomentOfInertia: ...
    @overload
    def dot(self: _Vector2Operators[Force], other: Vector2[Length]) -> Energy: ...
    @overload
    def dot(self: _Vector2Operators[Force], other: Vector2[Velocity]) -> Power: ...
    @overload
    def dot(
        self: _Vector2Operators[Impulse], other: Vector2[Acceleration]
    ) -> Power: ...
    @overload
    def dot(self: _Vector2Operators[Impulse], other: Vector2[Velocity]) -> Energy: ...
    @overload
    def dot(
        self: _Vector2Operators[Jerk], other: Vector2[FirstMomentOfMass]
    ) -> Power: ...
    @overload
    def dot(self: _Vector2Operators[Jerk], other: Vector2[Length]) -> SpecificPower: ...
    @overload
    def dot(
        self: _Vector2Operators[Length], other: Vector2[Acceleration]
    ) -> SpecificEnergy: ...
    @overload
    def dot(
        self: _Vector2Operators[Length], other: Vector2[AngularAcceleration]
    ) -> Acceleration: ...
    @overload
    def dot(
        self: _Vector2Operators[Length], other: Vector2[AngularVelocity]
    ) -> Velocity: ...
    @overload
    def dot(
        self: _Vector2Operators[Length], other: Vector2[CurrentDensity]
    ) -> MagneticFieldStrength: ...
    @overload
    def dot(
        self: _Vector2Operators[Length], other: Vector2[ElectricFieldStrength]
    ) -> Voltage: ...
    @overload
    def dot(
        self: _Vector2Operators[Length], other: Vector2[FirstMomentOfMass]
    ) -> MomentOfInertia: ...
    @overload
    def dot(self: _Vector2Operators[Length], other: Vector2[Force]) -> Energy: ...
    @overload
    def dot(self: _Vector2Operators[Length], other: Vector2[Jerk]) -> SpecificPower: ...
    @overload
    def dot(self: _Vector2Operators[Length], other: Vector2[Length]) -> Area: ...
    @overload
    def dot(
        self: _Vector2Operators[Length], other: Vector2[MagneticFieldStrength]
    ) -> Current: ...
    @overload
    def dot(
        self: _Vector2Operators[Length], other: Vector2[TemperatureGradient]
    ) -> TemperatureDelta: ...
    @overload
    def dot(
        self: _Vector2Operators[Length], other: Vector2[Velocity]
    ) -> KinematicViscosity: ...
    @overload
    def dot(
        self: _Vector2Operators[MagneticFieldStrength],
        other: Vector2[ElectricFieldStrength],
    ) -> HeatFlux: ...
    @overload
    def dot(
        self: _Vector2Operators[MagneticFieldStrength], other: Vector2[Length]
    ) -> Current: ...
    @overload
    def dot(
        self: _Vector2Operators[MagneticFieldStrength],
        other: Vector2[MagneticFluxDensity],
    ) -> EnergyDensity: ...
    @overload
    def dot(
        self: _Vector2Operators[MagneticFluxDensity], other: Vector2[Current]
    ) -> SurfaceTension: ...
    @overload
    def dot(
        self: _Vector2Operators[MagneticFluxDensity],
        other: Vector2[MagneticFieldStrength],
    ) -> EnergyDensity: ...
    @overload
    def dot(
        self: _Vector2Operators[MagneticFluxDensity], other: Vector2[Velocity]
    ) -> ElectricFieldStrength: ...
    @overload
    def dot(
        self: _Vector2Operators[Momentum], other: Vector2[Acceleration]
    ) -> Power: ...
    @overload
    def dot(
        self: _Vector2Operators[Momentum], other: Vector2[AngularVelocity]
    ) -> Force: ...
    @overload
    def dot(self: _Vector2Operators[Momentum], other: Vector2[Velocity]) -> Energy: ...
    @overload
    def dot(
        self: _Vector2Operators[TemperatureGradient], other: Vector2[Length]
    ) -> TemperatureDelta: ...
    @overload
    def dot(
        self: _Vector2Operators[TemperatureGradient], other: Vector2[Velocity]
    ) -> HeatingRate: ...
    @overload
    def dot(
        self: _Vector2Operators[Torque], other: Vector2[AngularVelocity]
    ) -> Power: ...
    @overload
    def dot(
        self: _Vector2Operators[Velocity], other: Vector2[Acceleration]
    ) -> SpecificPower: ...
    @overload
    def dot(
        self: _Vector2Operators[Velocity], other: Vector2[AngularVelocity]
    ) -> Acceleration: ...
    @overload
    def dot(self: _Vector2Operators[Velocity], other: Vector2[Force]) -> Power: ...
    @overload
    def dot(self: _Vector2Operators[Velocity], other: Vector2[Impulse]) -> Energy: ...
    @overload
    def dot(
        self: _Vector2Operators[Velocity], other: Vector2[Length]
    ) -> KinematicViscosity: ...
    @overload
    def dot(
        self: _Vector2Operators[Velocity], other: Vector2[MagneticFluxDensity]
    ) -> ElectricFieldStrength: ...
    @overload
    def dot(self: _Vector2Operators[Velocity], other: Vector2[Momentum]) -> Energy: ...
    @overload
    def dot(
        self: _Vector2Operators[Velocity], other: Vector2[TemperatureGradient]
    ) -> HeatingRate: ...
    @overload
    def dot(
        self: _Vector2Operators[Velocity], other: Vector2[Velocity]
    ) -> VelocitySquared: ...
    @overload
    def dot(self: _Vector2Operators[Voltage], other: Vector2[Current]) -> Power: ...
    @overload
    def dot(
        self: _Vector2Operators[Voltage], other: Vector2[CurrentDensity]
    ) -> HeatFlux: ...
    @overload
    def dot(
        self: _Vector2Operators[Voltage], other: Vector2[Voltage]
    ) -> VoltageSquared: ...
    def dot(self, other: Any) -> Any:
        return self._operate("dot", other)

    @overload
    def norm_squared(
        self: _Vector2Operators[AngularVelocity],
    ) -> AngularVelocitySquared: ...
    @overload
    def norm_squared(self: _Vector2Operators[Current]) -> CurrentSquared: ...
    @overload
    def norm_squared(
        self: _Vector2Operators[ElectricFieldStrength],
    ) -> ElectricFieldStrengthSquared: ...
    @overload
    def norm_squared(self: _Vector2Operators[Length]) -> Area: ...
    @overload
    def norm_squared(self: _Vector2Operators[Velocity]) -> VelocitySquared: ...
    @overload
    def norm_squared(self: _Vector2Operators[Voltage]) -> VoltageSquared: ...
    def norm_squared(self) -> Any:
        return self._operate("norm_squared", None)
