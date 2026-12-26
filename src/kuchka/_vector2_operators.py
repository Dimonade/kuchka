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
        ThermalConductivity,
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
    """The operators of `Vector2`, which the container implements in `_operate`."""

    __slots__ = ()

    def _operate(self, method: str, other: object) -> Any:
        """Return what the operator `method` gives with `other`."""
        raise NotImplementedError

    @overload
    def __mul__(
        self: _Vector2Operators[Acceleration], other: Frequency
    ) -> Vector2[Jerk]: ...
    @overload
    def __mul__(
        self: _Vector2Operators[Acceleration], other: Mass
    ) -> Vector2[Force]: ...
    @overload
    def __mul__(
        self: _Vector2Operators[Acceleration], other: Time
    ) -> Vector2[Velocity]: ...
    @overload
    def __mul__(
        self: _Vector2Operators[AngularAcceleration], other: Frequency
    ) -> Vector2[AngularJerk]: ...
    @overload
    def __mul__(
        self: _Vector2Operators[AngularAcceleration], other: Time
    ) -> Vector2[AngularVelocity]: ...
    @overload
    def __mul__(
        self: _Vector2Operators[AngularMomentum], other: Frequency
    ) -> Vector2[Torque]: ...
    @overload
    def __mul__(
        self: _Vector2Operators[AngularVelocity], other: Frequency
    ) -> Vector2[AngularAcceleration]: ...
    @overload
    def __mul__(
        self: _Vector2Operators[AngularVelocity], other: Time
    ) -> Vector2[AngularDisplacement]: ...
    @overload
    def __mul__(self: _Vector2Operators[Current], other: Time) -> Vector2[Charge]: ...
    @overload
    def __mul__(
        self: _Vector2Operators[CurrentDensity], other: Time
    ) -> Vector2[SurfaceChargeDensity]: ...
    @overload
    def __mul__(
        self: _Vector2Operators[ElectricFieldStrength], other: Charge
    ) -> Vector2[Force]: ...
    @overload
    def __mul__(self: _Vector2Operators[Force], other: Time) -> Vector2[Impulse]: ...
    @overload
    def __mul__(
        self: _Vector2Operators[Impulse], other: Frequency
    ) -> Vector2[Force]: ...
    @overload
    def __mul__(
        self: _Vector2Operators[Impulse], other: Time
    ) -> Vector2[FirstMomentOfMass]: ...
    @overload
    def __mul__(self: _Vector2Operators[Jerk], other: Frequency) -> Vector2[Snap]: ...
    @overload
    def __mul__(
        self: _Vector2Operators[Jerk], other: Time
    ) -> Vector2[Acceleration]: ...
    @overload
    def __mul__(
        self: _Vector2Operators[Length], other: Frequency
    ) -> Vector2[Velocity]: ...
    @overload
    def __mul__(
        self: _Vector2Operators[Length], other: Mass
    ) -> Vector2[FirstMomentOfMass]: ...
    @overload
    def __mul__(
        self: _Vector2Operators[MagneticFieldStrength], other: Time
    ) -> Vector2[LinearChargeDensity]: ...
    @overload
    def __mul__(
        self: _Vector2Operators[MagneticFluxDensity], other: Charge
    ) -> Vector2[MassFlowRate]: ...
    @overload
    def __mul__(
        self: _Vector2Operators[Momentum], other: Frequency
    ) -> Vector2[Force]: ...
    @overload
    def __mul__(
        self: _Vector2Operators[Momentum], other: Time
    ) -> Vector2[FirstMomentOfMass]: ...
    @overload
    def __mul__(self: _Vector2Operators[Snap], other: Time) -> Vector2[Jerk]: ...
    @overload
    def __mul__(
        self: _Vector2Operators[Torque], other: Time
    ) -> Vector2[AngularMomentum]: ...
    @overload
    def __mul__(
        self: _Vector2Operators[Velocity], other: Frequency
    ) -> Vector2[Acceleration]: ...
    @overload
    def __mul__(
        self: _Vector2Operators[Velocity], other: Mass
    ) -> Vector2[Momentum]: ...
    @overload
    def __mul__(self: _Vector2Operators[Velocity], other: Time) -> Vector2[Length]: ...
    @overload
    def __mul__(self: _Vector2Operators[Voltage], other: Charge) -> Vector2[Energy]: ...
    @overload
    def __mul__(
        self: _Vector2Operators[Voltage], other: Time
    ) -> Vector2[MagneticFlux]: ...
    @overload
    def __mul__(self, other: Numeric | Proportion) -> Self: ...
    def __mul__(self, other: Any) -> Any:
        return self._operate("__mul__", other)

    @overload
    def __rmul__(
        self: _Vector2Operators[Acceleration], other: Frequency
    ) -> Vector2[Jerk]: ...
    @overload
    def __rmul__(
        self: _Vector2Operators[Acceleration], other: Mass
    ) -> Vector2[Force]: ...
    @overload
    def __rmul__(
        self: _Vector2Operators[Acceleration], other: Time
    ) -> Vector2[Velocity]: ...
    @overload
    def __rmul__(
        self: _Vector2Operators[AngularAcceleration], other: Frequency
    ) -> Vector2[AngularJerk]: ...
    @overload
    def __rmul__(
        self: _Vector2Operators[AngularAcceleration], other: Time
    ) -> Vector2[AngularVelocity]: ...
    @overload
    def __rmul__(
        self: _Vector2Operators[AngularMomentum], other: Frequency
    ) -> Vector2[Torque]: ...
    @overload
    def __rmul__(
        self: _Vector2Operators[AngularVelocity], other: Frequency
    ) -> Vector2[AngularAcceleration]: ...
    @overload
    def __rmul__(
        self: _Vector2Operators[AngularVelocity], other: Time
    ) -> Vector2[AngularDisplacement]: ...
    @overload
    def __rmul__(self: _Vector2Operators[Current], other: Time) -> Vector2[Charge]: ...
    @overload
    def __rmul__(
        self: _Vector2Operators[CurrentDensity], other: Time
    ) -> Vector2[SurfaceChargeDensity]: ...
    @overload
    def __rmul__(
        self: _Vector2Operators[ElectricFieldStrength], other: Charge
    ) -> Vector2[Force]: ...
    @overload
    def __rmul__(self: _Vector2Operators[Force], other: Time) -> Vector2[Impulse]: ...
    @overload
    def __rmul__(
        self: _Vector2Operators[Impulse], other: Frequency
    ) -> Vector2[Force]: ...
    @overload
    def __rmul__(
        self: _Vector2Operators[Impulse], other: Time
    ) -> Vector2[FirstMomentOfMass]: ...
    @overload
    def __rmul__(self: _Vector2Operators[Jerk], other: Frequency) -> Vector2[Snap]: ...
    @overload
    def __rmul__(
        self: _Vector2Operators[Jerk], other: Time
    ) -> Vector2[Acceleration]: ...
    @overload
    def __rmul__(
        self: _Vector2Operators[Length], other: Frequency
    ) -> Vector2[Velocity]: ...
    @overload
    def __rmul__(
        self: _Vector2Operators[Length], other: Mass
    ) -> Vector2[FirstMomentOfMass]: ...
    @overload
    def __rmul__(
        self: _Vector2Operators[MagneticFieldStrength], other: Time
    ) -> Vector2[LinearChargeDensity]: ...
    @overload
    def __rmul__(
        self: _Vector2Operators[MagneticFluxDensity], other: Charge
    ) -> Vector2[MassFlowRate]: ...
    @overload
    def __rmul__(
        self: _Vector2Operators[Momentum], other: Frequency
    ) -> Vector2[Force]: ...
    @overload
    def __rmul__(
        self: _Vector2Operators[Momentum], other: Time
    ) -> Vector2[FirstMomentOfMass]: ...
    @overload
    def __rmul__(self: _Vector2Operators[Snap], other: Time) -> Vector2[Jerk]: ...
    @overload
    def __rmul__(
        self: _Vector2Operators[Torque], other: Time
    ) -> Vector2[AngularMomentum]: ...
    @overload
    def __rmul__(
        self: _Vector2Operators[Velocity], other: Frequency
    ) -> Vector2[Acceleration]: ...
    @overload
    def __rmul__(
        self: _Vector2Operators[Velocity], other: Mass
    ) -> Vector2[Momentum]: ...
    @overload
    def __rmul__(self: _Vector2Operators[Velocity], other: Time) -> Vector2[Length]: ...
    @overload
    def __rmul__(
        self: _Vector2Operators[Voltage], other: Charge
    ) -> Vector2[Energy]: ...
    @overload
    def __rmul__(
        self: _Vector2Operators[Voltage], other: Time
    ) -> Vector2[MagneticFlux]: ...
    @overload
    def __rmul__(self, other: Numeric | Proportion) -> Self: ...
    def __rmul__(self, other: Any) -> Any:
        return self._operate("__rmul__", other)

    @overload
    def __truediv__(
        self: _Vector2Operators[Acceleration], other: Frequency
    ) -> Vector2[Velocity]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[Acceleration], other: Time
    ) -> Vector2[Jerk]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[AngularAcceleration], other: Frequency
    ) -> Vector2[AngularVelocity]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[AngularAcceleration], other: Time
    ) -> Vector2[AngularJerk]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[AngularMomentum], other: Time
    ) -> Vector2[Torque]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[AngularVelocity], other: Frequency
    ) -> Vector2[AngularDisplacement]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[AngularVelocity], other: Time
    ) -> Vector2[AngularAcceleration]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[Current], other: Charge
    ) -> Vector2[Frequency]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[Current], other: Frequency
    ) -> Vector2[Charge]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[Current], other: Mass
    ) -> Vector2[SpecificCurrent]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[CurrentDensity], other: Charge
    ) -> Vector2[SurfaceActivity]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[CurrentDensity], other: Frequency
    ) -> Vector2[SurfaceChargeDensity]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[FirstMomentOfMass], other: Mass
    ) -> Vector2[Length]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[Force], other: Charge
    ) -> Vector2[ElectricFieldStrength]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[Force], other: Frequency
    ) -> Vector2[Impulse]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[Force], other: Mass
    ) -> Vector2[Acceleration]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[Impulse], other: Frequency
    ) -> Vector2[FirstMomentOfMass]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[Impulse], other: Mass
    ) -> Vector2[Velocity]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[Impulse], other: Time
    ) -> Vector2[Force]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[Jerk], other: Frequency
    ) -> Vector2[Acceleration]: ...
    @overload
    def __truediv__(self: _Vector2Operators[Jerk], other: Time) -> Vector2[Snap]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[Length], other: Time
    ) -> Vector2[Velocity]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[MagneticFieldStrength], other: Frequency
    ) -> Vector2[LinearChargeDensity]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[Momentum], other: Frequency
    ) -> Vector2[FirstMomentOfMass]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[Momentum], other: Mass
    ) -> Vector2[Velocity]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[Momentum], other: Time
    ) -> Vector2[Force]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[Snap], other: Frequency
    ) -> Vector2[Jerk]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[Torque], other: Frequency
    ) -> Vector2[AngularMomentum]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[Velocity], other: Frequency
    ) -> Vector2[Length]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[Velocity], other: Time
    ) -> Vector2[Acceleration]: ...
    @overload
    def __truediv__(
        self: _Vector2Operators[Voltage], other: Frequency
    ) -> Vector2[MagneticFlux]: ...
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

    @overload  # type: ignore[performance-limit, unused-ignore]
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
