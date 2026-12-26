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


class _Vector3Operators(Generic[_LinearT]):
    """The operators of `Vector3`, which the container implements in `_operate`."""

    __slots__ = ()

    def _operate(self, method: str, other: object) -> Any:
        """Return what the operator `method` gives with `other`."""
        raise NotImplementedError

    @overload
    def __mul__(
        self: _Vector3Operators[Acceleration], other: Frequency
    ) -> Vector3[Jerk]: ...
    @overload
    def __mul__(
        self: _Vector3Operators[Acceleration], other: Mass
    ) -> Vector3[Force]: ...
    @overload
    def __mul__(
        self: _Vector3Operators[Acceleration], other: Time
    ) -> Vector3[Velocity]: ...
    @overload
    def __mul__(
        self: _Vector3Operators[AngularAcceleration], other: Frequency
    ) -> Vector3[AngularJerk]: ...
    @overload
    def __mul__(
        self: _Vector3Operators[AngularAcceleration], other: Time
    ) -> Vector3[AngularVelocity]: ...
    @overload
    def __mul__(
        self: _Vector3Operators[AngularMomentum], other: Frequency
    ) -> Vector3[Torque]: ...
    @overload
    def __mul__(
        self: _Vector3Operators[AngularVelocity], other: Frequency
    ) -> Vector3[AngularAcceleration]: ...
    @overload
    def __mul__(
        self: _Vector3Operators[AngularVelocity], other: Time
    ) -> Vector3[AngularDisplacement]: ...
    @overload
    def __mul__(self: _Vector3Operators[Current], other: Time) -> Vector3[Charge]: ...
    @overload
    def __mul__(
        self: _Vector3Operators[CurrentDensity], other: Time
    ) -> Vector3[SurfaceChargeDensity]: ...
    @overload
    def __mul__(
        self: _Vector3Operators[ElectricFieldStrength], other: Charge
    ) -> Vector3[Force]: ...
    @overload
    def __mul__(self: _Vector3Operators[Force], other: Time) -> Vector3[Impulse]: ...
    @overload
    def __mul__(
        self: _Vector3Operators[Impulse], other: Frequency
    ) -> Vector3[Force]: ...
    @overload
    def __mul__(
        self: _Vector3Operators[Impulse], other: Time
    ) -> Vector3[FirstMomentOfMass]: ...
    @overload
    def __mul__(self: _Vector3Operators[Jerk], other: Frequency) -> Vector3[Snap]: ...
    @overload
    def __mul__(
        self: _Vector3Operators[Jerk], other: Time
    ) -> Vector3[Acceleration]: ...
    @overload
    def __mul__(
        self: _Vector3Operators[Length], other: Frequency
    ) -> Vector3[Velocity]: ...
    @overload
    def __mul__(
        self: _Vector3Operators[Length], other: Mass
    ) -> Vector3[FirstMomentOfMass]: ...
    @overload
    def __mul__(
        self: _Vector3Operators[MagneticFieldStrength], other: Time
    ) -> Vector3[LinearChargeDensity]: ...
    @overload
    def __mul__(
        self: _Vector3Operators[MagneticFluxDensity], other: Charge
    ) -> Vector3[MassFlowRate]: ...
    @overload
    def __mul__(
        self: _Vector3Operators[Momentum], other: Frequency
    ) -> Vector3[Force]: ...
    @overload
    def __mul__(
        self: _Vector3Operators[Momentum], other: Time
    ) -> Vector3[FirstMomentOfMass]: ...
    @overload
    def __mul__(self: _Vector3Operators[Snap], other: Time) -> Vector3[Jerk]: ...
    @overload
    def __mul__(
        self: _Vector3Operators[Torque], other: Time
    ) -> Vector3[AngularMomentum]: ...
    @overload
    def __mul__(
        self: _Vector3Operators[Velocity], other: Frequency
    ) -> Vector3[Acceleration]: ...
    @overload
    def __mul__(
        self: _Vector3Operators[Velocity], other: Mass
    ) -> Vector3[Momentum]: ...
    @overload
    def __mul__(self: _Vector3Operators[Velocity], other: Time) -> Vector3[Length]: ...
    @overload
    def __mul__(self: _Vector3Operators[Voltage], other: Charge) -> Vector3[Energy]: ...
    @overload
    def __mul__(
        self: _Vector3Operators[Voltage], other: Time
    ) -> Vector3[MagneticFlux]: ...
    @overload
    def __mul__(self, other: Numeric | Proportion) -> Self: ...
    def __mul__(self, other: Any) -> Any:
        return self._operate("__mul__", other)

    @overload
    def __rmul__(
        self: _Vector3Operators[Acceleration], other: Frequency
    ) -> Vector3[Jerk]: ...
    @overload
    def __rmul__(
        self: _Vector3Operators[Acceleration], other: Mass
    ) -> Vector3[Force]: ...
    @overload
    def __rmul__(
        self: _Vector3Operators[Acceleration], other: Time
    ) -> Vector3[Velocity]: ...
    @overload
    def __rmul__(
        self: _Vector3Operators[AngularAcceleration], other: Frequency
    ) -> Vector3[AngularJerk]: ...
    @overload
    def __rmul__(
        self: _Vector3Operators[AngularAcceleration], other: Time
    ) -> Vector3[AngularVelocity]: ...
    @overload
    def __rmul__(
        self: _Vector3Operators[AngularMomentum], other: Frequency
    ) -> Vector3[Torque]: ...
    @overload
    def __rmul__(
        self: _Vector3Operators[AngularVelocity], other: Frequency
    ) -> Vector3[AngularAcceleration]: ...
    @overload
    def __rmul__(
        self: _Vector3Operators[AngularVelocity], other: Time
    ) -> Vector3[AngularDisplacement]: ...
    @overload
    def __rmul__(self: _Vector3Operators[Current], other: Time) -> Vector3[Charge]: ...
    @overload
    def __rmul__(
        self: _Vector3Operators[CurrentDensity], other: Time
    ) -> Vector3[SurfaceChargeDensity]: ...
    @overload
    def __rmul__(
        self: _Vector3Operators[ElectricFieldStrength], other: Charge
    ) -> Vector3[Force]: ...
    @overload
    def __rmul__(self: _Vector3Operators[Force], other: Time) -> Vector3[Impulse]: ...
    @overload
    def __rmul__(
        self: _Vector3Operators[Impulse], other: Frequency
    ) -> Vector3[Force]: ...
    @overload
    def __rmul__(
        self: _Vector3Operators[Impulse], other: Time
    ) -> Vector3[FirstMomentOfMass]: ...
    @overload
    def __rmul__(self: _Vector3Operators[Jerk], other: Frequency) -> Vector3[Snap]: ...
    @overload
    def __rmul__(
        self: _Vector3Operators[Jerk], other: Time
    ) -> Vector3[Acceleration]: ...
    @overload
    def __rmul__(
        self: _Vector3Operators[Length], other: Frequency
    ) -> Vector3[Velocity]: ...
    @overload
    def __rmul__(
        self: _Vector3Operators[Length], other: Mass
    ) -> Vector3[FirstMomentOfMass]: ...
    @overload
    def __rmul__(
        self: _Vector3Operators[MagneticFieldStrength], other: Time
    ) -> Vector3[LinearChargeDensity]: ...
    @overload
    def __rmul__(
        self: _Vector3Operators[MagneticFluxDensity], other: Charge
    ) -> Vector3[MassFlowRate]: ...
    @overload
    def __rmul__(
        self: _Vector3Operators[Momentum], other: Frequency
    ) -> Vector3[Force]: ...
    @overload
    def __rmul__(
        self: _Vector3Operators[Momentum], other: Time
    ) -> Vector3[FirstMomentOfMass]: ...
    @overload
    def __rmul__(self: _Vector3Operators[Snap], other: Time) -> Vector3[Jerk]: ...
    @overload
    def __rmul__(
        self: _Vector3Operators[Torque], other: Time
    ) -> Vector3[AngularMomentum]: ...
    @overload
    def __rmul__(
        self: _Vector3Operators[Velocity], other: Frequency
    ) -> Vector3[Acceleration]: ...
    @overload
    def __rmul__(
        self: _Vector3Operators[Velocity], other: Mass
    ) -> Vector3[Momentum]: ...
    @overload
    def __rmul__(self: _Vector3Operators[Velocity], other: Time) -> Vector3[Length]: ...
    @overload
    def __rmul__(
        self: _Vector3Operators[Voltage], other: Charge
    ) -> Vector3[Energy]: ...
    @overload
    def __rmul__(
        self: _Vector3Operators[Voltage], other: Time
    ) -> Vector3[MagneticFlux]: ...
    @overload
    def __rmul__(self, other: Numeric | Proportion) -> Self: ...
    def __rmul__(self, other: Any) -> Any:
        return self._operate("__rmul__", other)

    @overload
    def __truediv__(
        self: _Vector3Operators[Acceleration], other: Frequency
    ) -> Vector3[Velocity]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[Acceleration], other: Time
    ) -> Vector3[Jerk]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[AngularAcceleration], other: Frequency
    ) -> Vector3[AngularVelocity]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[AngularAcceleration], other: Time
    ) -> Vector3[AngularJerk]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[AngularMomentum], other: Time
    ) -> Vector3[Torque]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[AngularVelocity], other: Frequency
    ) -> Vector3[AngularDisplacement]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[AngularVelocity], other: Time
    ) -> Vector3[AngularAcceleration]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[Current], other: Charge
    ) -> Vector3[Frequency]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[Current], other: Frequency
    ) -> Vector3[Charge]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[Current], other: Mass
    ) -> Vector3[SpecificCurrent]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[CurrentDensity], other: Charge
    ) -> Vector3[SurfaceActivity]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[CurrentDensity], other: Frequency
    ) -> Vector3[SurfaceChargeDensity]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[FirstMomentOfMass], other: Mass
    ) -> Vector3[Length]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[Force], other: Charge
    ) -> Vector3[ElectricFieldStrength]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[Force], other: Frequency
    ) -> Vector3[Impulse]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[Force], other: Mass
    ) -> Vector3[Acceleration]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[Impulse], other: Frequency
    ) -> Vector3[FirstMomentOfMass]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[Impulse], other: Mass
    ) -> Vector3[Velocity]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[Impulse], other: Time
    ) -> Vector3[Force]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[Jerk], other: Frequency
    ) -> Vector3[Acceleration]: ...
    @overload
    def __truediv__(self: _Vector3Operators[Jerk], other: Time) -> Vector3[Snap]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[Length], other: Time
    ) -> Vector3[Velocity]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[MagneticFieldStrength], other: Frequency
    ) -> Vector3[LinearChargeDensity]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[Momentum], other: Frequency
    ) -> Vector3[FirstMomentOfMass]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[Momentum], other: Mass
    ) -> Vector3[Velocity]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[Momentum], other: Time
    ) -> Vector3[Force]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[Snap], other: Frequency
    ) -> Vector3[Jerk]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[Torque], other: Frequency
    ) -> Vector3[AngularMomentum]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[Velocity], other: Frequency
    ) -> Vector3[Length]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[Velocity], other: Time
    ) -> Vector3[Acceleration]: ...
    @overload
    def __truediv__(
        self: _Vector3Operators[Voltage], other: Frequency
    ) -> Vector3[MagneticFlux]: ...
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

    @overload  # type: ignore[performance-limit, unused-ignore]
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
