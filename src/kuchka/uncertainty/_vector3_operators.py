"""The operators of `UncertainVector3`, with the type of what each returns.

Written by `tools/generate_overloads.py` from the registry, which is what the
operators return at run time: edit the specification of the container, not this module.
`UncertainVector3` derives from `_UncertainVector3Operators`
and implements `_operate`, which each operator calls.
"""
# ruff: noqa: ANN401

from __future__ import annotations

from typing import TYPE_CHECKING
from typing import Any
from typing import Generic
from typing import Self
from typing import overload

from kuchka.quantities.base.linear import _LinearT

if TYPE_CHECKING:
    from kuchka.numeric import Numeric
    from kuchka.quantities.angular import AngularDisplacement
    from kuchka.quantities.chemistry.molar_charge import MolarCharge
    from kuchka.quantities.chemistry.molar_energy import MolarEnergy
    from kuchka.quantities.chemistry.molar_flow_rate import MolarFlowRate
    from kuchka.quantities.current import Current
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
    from kuchka.quantities.mass import Mass
    from kuchka.quantities.mechanics.angular_momentum import AngularMomentum
    from kuchka.quantities.mechanics.dynamic_viscosity import DynamicViscosity
    from kuchka.quantities.mechanics.energy import Energy
    from kuchka.quantities.mechanics.energy_density import EnergyDensity
    from kuchka.quantities.mechanics.first_moment_of_mass import FirstMomentOfMass
    from kuchka.quantities.mechanics.force import Force
    from kuchka.quantities.mechanics.impulse import Impulse
    from kuchka.quantities.mechanics.kinematic_viscosity import KinematicViscosity
    from kuchka.quantities.mechanics.mass_flow_rate import MassFlowRate
    from kuchka.quantities.mechanics.moment_of_inertia import MomentOfInertia
    from kuchka.quantities.mechanics.momentum import Momentum
    from kuchka.quantities.mechanics.power import Power
    from kuchka.quantities.mechanics.pressure import Pressure
    from kuchka.quantities.mechanics.specific_energy import SpecificEnergy
    from kuchka.quantities.mechanics.specific_power import SpecificPower
    from kuchka.quantities.mechanics.surface_tension import SurfaceTension
    from kuchka.quantities.mechanics.torque import Torque
    from kuchka.quantities.mechanics.velocity_squared import VelocitySquared
    from kuchka.quantities.mechanics.volumetric_flow_rate import VolumetricFlowRate
    from kuchka.quantities.proportion import Proportion
    from kuchka.quantities.radiation.activity_concentration import ActivityConcentration
    from kuchka.quantities.radiation.specific_activity import SpecificActivity
    from kuchka.quantities.radiation.surface_activity import SurfaceActivity
    from kuchka.quantities.temporal import Frequency
    from kuchka.quantities.temporal import Time
    from kuchka.quantities.thermal import TemperatureDelta
    from kuchka.quantities.thermodynamics.heat_capacity import HeatCapacity
    from kuchka.quantities.thermodynamics.heat_flux import HeatFlux
    from kuchka.quantities.thermodynamics.heating_rate import HeatingRate
    from kuchka.quantities.thermodynamics.length_temperature import LengthTemperature
    from kuchka.quantities.thermodynamics.reciprocal_temperature import (
        ReciprocalTemperature,
    )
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
    from kuchka.uncertainty import UncertainVector3
    from kuchka.uncertainty._scalar import Uncertain
    from kuchka.vectors import Vector3


class _UncertainVector3Operators(Generic[_LinearT]):
    """The operators of `UncertainVector3`, implemented by its `_operate`."""

    __slots__ = ()

    def _operate(self, method: str, other: object) -> Any:
        """Return what the operator `method` gives with `other`."""
        raise NotImplementedError

    @overload
    def __mul__(
        self: _UncertainVector3Operators[Acceleration],
        other: Uncertain[DynamicViscosity] | DynamicViscosity,
    ) -> UncertainVector3[HeatFlux]: ...
    @overload
    def __mul__(
        self: _UncertainVector3Operators[Acceleration],
        other: Uncertain[FirstMomentOfMass] | FirstMomentOfMass,
    ) -> UncertainVector3[Energy]: ...
    @overload
    def __mul__(
        self: _UncertainVector3Operators[Acceleration],
        other: Uncertain[Frequency] | Frequency,
    ) -> UncertainVector3[Jerk]: ...
    @overload
    def __mul__(
        self: _UncertainVector3Operators[Acceleration],
        other: Uncertain[FrequencySquared] | FrequencySquared,
    ) -> UncertainVector3[Snap]: ...
    @overload
    def __mul__(
        self: _UncertainVector3Operators[Acceleration],
        other: Uncertain[Impulse] | Impulse,
    ) -> UncertainVector3[Power]: ...
    @overload
    def __mul__(
        self: _UncertainVector3Operators[Acceleration],
        other: Uncertain[Length] | Length,
    ) -> UncertainVector3[SpecificEnergy]: ...
    @overload
    def __mul__(
        self: _UncertainVector3Operators[Acceleration], other: Uncertain[Mass] | Mass
    ) -> UncertainVector3[Force]: ...
    @overload
    def __mul__(
        self: _UncertainVector3Operators[Acceleration],
        other: Uncertain[Momentum] | Momentum,
    ) -> UncertainVector3[Power]: ...
    @overload
    def __mul__(
        self: _UncertainVector3Operators[Acceleration],
        other: Uncertain[Proportion] | Proportion,
    ) -> UncertainVector3[Acceleration]: ...
    @overload
    def __mul__(
        self: _UncertainVector3Operators[Acceleration], other: Uncertain[Time] | Time
    ) -> UncertainVector3[Velocity]: ...
    @overload
    def __mul__(
        self: _UncertainVector3Operators[Acceleration],
        other: Uncertain[TimeSquared] | TimeSquared,
    ) -> UncertainVector3[Length]: ...
    @overload
    def __mul__(
        self: _UncertainVector3Operators[Acceleration],
        other: Uncertain[Velocity] | Velocity,
    ) -> UncertainVector3[SpecificPower]: ...
    @overload
    def __mul__(
        self: _UncertainVector3Operators[AngularAcceleration],
        other: Uncertain[AngularDisplacement] | AngularDisplacement,
    ) -> UncertainVector3[AngularVelocitySquared]: ...
    @overload
    def __mul__(
        self: _UncertainVector3Operators[AngularAcceleration],
        other: Uncertain[AngularMomentum] | AngularMomentum,
    ) -> UncertainVector3[Power]: ...
    @overload
    def __mul__(
        self: _UncertainVector3Operators[AngularAcceleration],
        other: Uncertain[Frequency] | Frequency,
    ) -> UncertainVector3[AngularJerk]: ...
    @overload
    def __mul__(
        self: _UncertainVector3Operators[AngularAcceleration],
        other: Uncertain[Length] | Length,
    ) -> UncertainVector3[Acceleration]: ...
    @overload
    def __mul__(
        self: _UncertainVector3Operators[AngularAcceleration],
        other: Uncertain[MomentOfInertia] | MomentOfInertia,
    ) -> UncertainVector3[Torque]: ...
    @overload
    def __mul__(
        self: _UncertainVector3Operators[AngularAcceleration],
        other: Uncertain[Proportion] | Proportion,
    ) -> UncertainVector3[AngularAcceleration]: ...
    @overload
    def __mul__(
        self: _UncertainVector3Operators[AngularAcceleration],
        other: Uncertain[Time] | Time,
    ) -> UncertainVector3[AngularVelocity]: ...
    @overload
    def __mul__(
        self: _UncertainVector3Operators[AngularAcceleration],
        other: Uncertain[TimeSquared] | TimeSquared,
    ) -> UncertainVector3[AngularDisplacement]: ...
    @overload
    def __mul__(
        self: _UncertainVector3Operators[AngularMomentum],
        other: Uncertain[AngularAcceleration] | AngularAcceleration,
    ) -> UncertainVector3[Power]: ...
    @overload
    def __mul__(
        self: _UncertainVector3Operators[AngularMomentum],
        other: Uncertain[AngularVelocity] | AngularVelocity,
    ) -> UncertainVector3[Energy]: ...
    @overload
    def __mul__(
        self: _UncertainVector3Operators[AngularMomentum],
        other: Uncertain[Frequency] | Frequency,
    ) -> UncertainVector3[Torque]: ...
    @overload
    def __mul__(
        self: _UncertainVector3Operators[AngularMomentum],
        other: Uncertain[Proportion] | Proportion,
    ) -> UncertainVector3[AngularMomentum]: ...
    @overload
    def __mul__(
        self: _UncertainVector3Operators[AngularVelocity],
        other: Uncertain[AngularMomentum] | AngularMomentum,
    ) -> UncertainVector3[Energy]: ...
    @overload
    def __mul__(
        self: _UncertainVector3Operators[AngularVelocity],
        other: Uncertain[AngularVelocity] | AngularVelocity,
    ) -> UncertainVector3[AngularVelocitySquared]: ...
    @overload
    def __mul__(
        self: _UncertainVector3Operators[AngularVelocity],
        other: Uncertain[FirstMomentOfMass] | FirstMomentOfMass,
    ) -> UncertainVector3[Momentum]: ...
    @overload
    def __mul__(
        self: _UncertainVector3Operators[AngularVelocity],
        other: Uncertain[Frequency] | Frequency,
    ) -> UncertainVector3[AngularAcceleration]: ...
    @overload
    def __mul__(
        self: _UncertainVector3Operators[AngularVelocity],
        other: Uncertain[FrequencySquared] | FrequencySquared,
    ) -> UncertainVector3[AngularJerk]: ...
    @overload
    def __mul__(
        self: _UncertainVector3Operators[AngularVelocity],
        other: Uncertain[Length] | Length,
    ) -> UncertainVector3[Velocity]: ...
    @overload
    def __mul__(
        self: _UncertainVector3Operators[AngularVelocity],
        other: Uncertain[MomentOfInertia] | MomentOfInertia,
    ) -> UncertainVector3[AngularMomentum]: ...
    @overload
    def __mul__(
        self: _UncertainVector3Operators[AngularVelocity],
        other: Uncertain[Momentum] | Momentum,
    ) -> UncertainVector3[Force]: ...
    @overload
    def __mul__(
        self: _UncertainVector3Operators[AngularVelocity],
        other: Uncertain[Proportion] | Proportion,
    ) -> UncertainVector3[AngularVelocity]: ...
    @overload
    def __mul__(
        self: _UncertainVector3Operators[AngularVelocity], other: Uncertain[Time] | Time
    ) -> UncertainVector3[AngularDisplacement]: ...
    @overload
    def __mul__(
        self: _UncertainVector3Operators[AngularVelocity],
        other: Uncertain[Torque] | Torque,
    ) -> UncertainVector3[Power]: ...
    @overload
    def __mul__(
        self: _UncertainVector3Operators[AngularVelocity],
        other: Uncertain[Velocity] | Velocity,
    ) -> UncertainVector3[Acceleration]: ...
    @overload
    def __mul__(
        self: _UncertainVector3Operators[Current], other: Uncertain[Current] | Current
    ) -> UncertainVector3[CurrentSquared]: ...
    @overload
    def __mul__(
        self: _UncertainVector3Operators[Current],
        other: Uncertain[Inductance] | Inductance,
    ) -> UncertainVector3[MagneticFlux]: ...
    @overload
    def __mul__(
        self: _UncertainVector3Operators[Current],
        other: Uncertain[MagneticFlux] | MagneticFlux,
    ) -> UncertainVector3[Energy]: ...
    @overload
    def __mul__(
        self: _UncertainVector3Operators[Current],
        other: Uncertain[MagneticFluxDensity] | MagneticFluxDensity,
    ) -> UncertainVector3[SurfaceTension]: ...
    @overload
    def __mul__(
        self: _UncertainVector3Operators[Current],
        other: Uncertain[Proportion] | Proportion,
    ) -> UncertainVector3[Current]: ...
    @overload
    def __mul__(
        self: _UncertainVector3Operators[Current],
        other: Uncertain[ReciprocalArea] | ReciprocalArea,
    ) -> UncertainVector3[CurrentDensity]: ...
    @overload
    def __mul__(
        self: _UncertainVector3Operators[Current],
        other: Uncertain[Resistance] | Resistance,
    ) -> UncertainVector3[Voltage]: ...
    @overload
    def __mul__(
        self: _UncertainVector3Operators[Current],
        other: Uncertain[ResistancePerLength] | ResistancePerLength,
    ) -> UncertainVector3[ElectricFieldStrength]: ...
    @overload
    def __mul__(
        self: _UncertainVector3Operators[Current], other: Uncertain[Time] | Time
    ) -> UncertainVector3[Charge]: ...
    @overload
    def __mul__(
        self: _UncertainVector3Operators[Current], other: Uncertain[Voltage] | Voltage
    ) -> UncertainVector3[Power]: ...
    @overload
    def __mul__(
        self: _UncertainVector3Operators[CurrentDensity], other: Uncertain[Area] | Area
    ) -> UncertainVector3[Current]: ...
    @overload
    def __mul__(
        self: _UncertainVector3Operators[CurrentDensity],
        other: Uncertain[ElectricalResistivity] | ElectricalResistivity,
    ) -> UncertainVector3[ElectricFieldStrength]: ...
    @overload
    def __mul__(
        self: _UncertainVector3Operators[CurrentDensity],
        other: Uncertain[Inductance] | Inductance,
    ) -> UncertainVector3[MagneticFluxDensity]: ...
    @overload
    def __mul__(
        self: _UncertainVector3Operators[CurrentDensity],
        other: Uncertain[Length] | Length,
    ) -> UncertainVector3[MagneticFieldStrength]: ...
    @overload
    def __mul__(
        self: _UncertainVector3Operators[CurrentDensity],
        other: Uncertain[MagneticFlux] | MagneticFlux,
    ) -> UncertainVector3[SurfaceTension]: ...
    @overload
    def __mul__(
        self: _UncertainVector3Operators[CurrentDensity],
        other: Uncertain[Proportion] | Proportion,
    ) -> UncertainVector3[CurrentDensity]: ...
    @overload
    def __mul__(
        self: _UncertainVector3Operators[CurrentDensity], other: Uncertain[Time] | Time
    ) -> UncertainVector3[SurfaceChargeDensity]: ...
    @overload
    def __mul__(
        self: _UncertainVector3Operators[CurrentDensity],
        other: Uncertain[Voltage] | Voltage,
    ) -> UncertainVector3[HeatFlux]: ...
    @overload
    def __mul__(
        self: _UncertainVector3Operators[ElectricFieldStrength],
        other: Uncertain[Capacitance] | Capacitance,
    ) -> UncertainVector3[LinearChargeDensity]: ...
    @overload
    def __mul__(
        self: _UncertainVector3Operators[ElectricFieldStrength],
        other: Uncertain[Charge] | Charge,
    ) -> UncertainVector3[Force]: ...
    @overload
    def __mul__(
        self: _UncertainVector3Operators[ElectricFieldStrength],
        other: Uncertain[Conductance] | Conductance,
    ) -> UncertainVector3[MagneticFieldStrength]: ...
    @overload
    def __mul__(
        self: _UncertainVector3Operators[ElectricFieldStrength],
        other: Uncertain[ElectricFieldStrength] | ElectricFieldStrength,
    ) -> UncertainVector3[ElectricFieldStrengthSquared]: ...
    @overload
    def __mul__(
        self: _UncertainVector3Operators[ElectricFieldStrength],
        other: Uncertain[ElectricFluxDensity] | ElectricFluxDensity,
    ) -> UncertainVector3[EnergyDensity]: ...
    @overload
    def __mul__(
        self: _UncertainVector3Operators[ElectricFieldStrength],
        other: Uncertain[ElectricalConductivity] | ElectricalConductivity,
    ) -> UncertainVector3[CurrentDensity]: ...
    @overload
    def __mul__(
        self: _UncertainVector3Operators[ElectricFieldStrength],
        other: Uncertain[Length] | Length,
    ) -> UncertainVector3[Voltage]: ...
    @overload
    def __mul__(
        self: _UncertainVector3Operators[ElectricFieldStrength],
        other: Uncertain[LinearChargeDensity] | LinearChargeDensity,
    ) -> UncertainVector3[SurfaceTension]: ...
    @overload
    def __mul__(
        self: _UncertainVector3Operators[ElectricFieldStrength],
        other: Uncertain[MagneticFieldStrength] | MagneticFieldStrength,
    ) -> UncertainVector3[HeatFlux]: ...
    @overload
    def __mul__(
        self: _UncertainVector3Operators[ElectricFieldStrength],
        other: Uncertain[Permittivity] | Permittivity,
    ) -> UncertainVector3[ElectricFluxDensity]: ...
    @overload
    def __mul__(
        self: _UncertainVector3Operators[ElectricFieldStrength],
        other: Uncertain[Proportion] | Proportion,
    ) -> UncertainVector3[ElectricFieldStrength]: ...
    @overload
    def __mul__(
        self: _UncertainVector3Operators[ElectricFieldStrength],
        other: Uncertain[SpecificCharge] | SpecificCharge,
    ) -> UncertainVector3[Acceleration]: ...
    @overload
    def __mul__(
        self: _UncertainVector3Operators[ElectricFieldStrength],
        other: Uncertain[SpecificCurrent] | SpecificCurrent,
    ) -> UncertainVector3[Jerk]: ...
    @overload
    def __mul__(
        self: _UncertainVector3Operators[ElectricFluxDensity],
        other: Uncertain[Area] | Area,
    ) -> UncertainVector3[Charge]: ...
    @overload
    def __mul__(
        self: _UncertainVector3Operators[ElectricFluxDensity],
        other: Uncertain[ElectricFieldStrength] | ElectricFieldStrength,
    ) -> UncertainVector3[EnergyDensity]: ...
    @overload
    def __mul__(
        self: _UncertainVector3Operators[ElectricFluxDensity],
        other: Uncertain[Proportion] | Proportion,
    ) -> UncertainVector3[ElectricFluxDensity]: ...
    @overload
    def __mul__(
        self: _UncertainVector3Operators[FirstMomentOfMass],
        other: Uncertain[Acceleration] | Acceleration,
    ) -> UncertainVector3[Energy]: ...
    @overload
    def __mul__(
        self: _UncertainVector3Operators[FirstMomentOfMass],
        other: Uncertain[AngularVelocity] | AngularVelocity,
    ) -> UncertainVector3[Momentum]: ...
    @overload
    def __mul__(
        self: _UncertainVector3Operators[FirstMomentOfMass],
        other: Uncertain[FrequencySquared] | FrequencySquared,
    ) -> UncertainVector3[Force]: ...
    @overload
    def __mul__(
        self: _UncertainVector3Operators[FirstMomentOfMass],
        other: Uncertain[Jerk] | Jerk,
    ) -> UncertainVector3[Power]: ...
    @overload
    def __mul__(
        self: _UncertainVector3Operators[FirstMomentOfMass],
        other: Uncertain[Length] | Length,
    ) -> UncertainVector3[MomentOfInertia]: ...
    @overload
    def __mul__(
        self: _UncertainVector3Operators[FirstMomentOfMass],
        other: Uncertain[Proportion] | Proportion,
    ) -> UncertainVector3[FirstMomentOfMass]: ...
    @overload
    def __mul__(
        self: _UncertainVector3Operators[FirstMomentOfMass],
        other: Uncertain[SpecificActivity] | SpecificActivity,
    ) -> UncertainVector3[Velocity]: ...
    @overload
    def __mul__(
        self: _UncertainVector3Operators[FirstMomentOfMass],
        other: Uncertain[SurfaceActivity] | SurfaceActivity,
    ) -> UncertainVector3[DynamicViscosity]: ...
    @overload
    def __mul__(
        self: _UncertainVector3Operators[Force], other: Uncertain[Length] | Length
    ) -> UncertainVector3[Energy]: ...
    @overload
    def __mul__(
        self: _UncertainVector3Operators[Force],
        other: Uncertain[Proportion] | Proportion,
    ) -> UncertainVector3[Force]: ...
    @overload
    def __mul__(
        self: _UncertainVector3Operators[Force],
        other: Uncertain[SpecificActivity] | SpecificActivity,
    ) -> UncertainVector3[Jerk]: ...
    @overload
    def __mul__(
        self: _UncertainVector3Operators[Force], other: Uncertain[Time] | Time
    ) -> UncertainVector3[Impulse]: ...
    @overload
    def __mul__(
        self: _UncertainVector3Operators[Force],
        other: Uncertain[TimeSquared] | TimeSquared,
    ) -> UncertainVector3[FirstMomentOfMass]: ...
    @overload
    def __mul__(
        self: _UncertainVector3Operators[Force], other: Uncertain[Velocity] | Velocity
    ) -> UncertainVector3[Power]: ...
    @overload
    def __mul__(
        self: _UncertainVector3Operators[Impulse],
        other: Uncertain[Acceleration] | Acceleration,
    ) -> UncertainVector3[Power]: ...
    @overload
    def __mul__(
        self: _UncertainVector3Operators[Impulse],
        other: Uncertain[Frequency] | Frequency,
    ) -> UncertainVector3[Force]: ...
    @overload
    def __mul__(
        self: _UncertainVector3Operators[Impulse],
        other: Uncertain[Proportion] | Proportion,
    ) -> UncertainVector3[Impulse]: ...
    @overload
    def __mul__(
        self: _UncertainVector3Operators[Impulse],
        other: Uncertain[ReciprocalArea] | ReciprocalArea,
    ) -> UncertainVector3[DynamicViscosity]: ...
    @overload
    def __mul__(
        self: _UncertainVector3Operators[Impulse],
        other: Uncertain[SpecificActivity] | SpecificActivity,
    ) -> UncertainVector3[Acceleration]: ...
    @overload
    def __mul__(
        self: _UncertainVector3Operators[Impulse], other: Uncertain[Time] | Time
    ) -> UncertainVector3[FirstMomentOfMass]: ...
    @overload
    def __mul__(
        self: _UncertainVector3Operators[Impulse], other: Uncertain[Velocity] | Velocity
    ) -> UncertainVector3[Energy]: ...
    @overload
    def __mul__(
        self: _UncertainVector3Operators[Jerk],
        other: Uncertain[FirstMomentOfMass] | FirstMomentOfMass,
    ) -> UncertainVector3[Power]: ...
    @overload
    def __mul__(
        self: _UncertainVector3Operators[Jerk], other: Uncertain[Frequency] | Frequency
    ) -> UncertainVector3[Snap]: ...
    @overload
    def __mul__(
        self: _UncertainVector3Operators[Jerk], other: Uncertain[Length] | Length
    ) -> UncertainVector3[SpecificPower]: ...
    @overload
    def __mul__(
        self: _UncertainVector3Operators[Jerk],
        other: Uncertain[Proportion] | Proportion,
    ) -> UncertainVector3[Jerk]: ...
    @overload
    def __mul__(
        self: _UncertainVector3Operators[Jerk], other: Uncertain[Time] | Time
    ) -> UncertainVector3[Acceleration]: ...
    @overload
    def __mul__(
        self: _UncertainVector3Operators[Jerk], other: Uncertain[TimeCubed] | TimeCubed
    ) -> UncertainVector3[Length]: ...
    @overload
    def __mul__(
        self: _UncertainVector3Operators[Jerk],
        other: Uncertain[TimeSquared] | TimeSquared,
    ) -> UncertainVector3[Velocity]: ...
    @overload
    def __mul__(
        self: _UncertainVector3Operators[Length],
        other: Uncertain[Acceleration] | Acceleration,
    ) -> UncertainVector3[SpecificEnergy]: ...
    @overload
    def __mul__(
        self: _UncertainVector3Operators[Length],
        other: Uncertain[ActivityConcentration] | ActivityConcentration,
    ) -> UncertainVector3[SurfaceActivity]: ...
    @overload
    def __mul__(
        self: _UncertainVector3Operators[Length],
        other: Uncertain[AngularAcceleration] | AngularAcceleration,
    ) -> UncertainVector3[Acceleration]: ...
    @overload
    def __mul__(
        self: _UncertainVector3Operators[Length],
        other: Uncertain[AngularDisplacement] | AngularDisplacement,
    ) -> UncertainVector3[Length]: ...
    @overload
    def __mul__(
        self: _UncertainVector3Operators[Length],
        other: Uncertain[AngularJerk] | AngularJerk,
    ) -> UncertainVector3[Jerk]: ...
    @overload
    def __mul__(
        self: _UncertainVector3Operators[Length],
        other: Uncertain[AngularVelocity] | AngularVelocity,
    ) -> UncertainVector3[Velocity]: ...
    @overload
    def __mul__(
        self: _UncertainVector3Operators[Length],
        other: Uncertain[AngularVelocitySquared] | AngularVelocitySquared,
    ) -> UncertainVector3[Acceleration]: ...
    @overload
    def __mul__(
        self: _UncertainVector3Operators[Length], other: Uncertain[Area] | Area
    ) -> UncertainVector3[Volume]: ...
    @overload
    def __mul__(
        self: _UncertainVector3Operators[Length],
        other: Uncertain[CurrentDensity] | CurrentDensity,
    ) -> UncertainVector3[MagneticFieldStrength]: ...
    @overload
    def __mul__(
        self: _UncertainVector3Operators[Length],
        other: Uncertain[DynamicViscosity] | DynamicViscosity,
    ) -> UncertainVector3[MassFlowRate]: ...
    @overload
    def __mul__(
        self: _UncertainVector3Operators[Length],
        other: Uncertain[ElectricFieldStrength] | ElectricFieldStrength,
    ) -> UncertainVector3[Voltage]: ...
    @overload
    def __mul__(
        self: _UncertainVector3Operators[Length],
        other: Uncertain[ElectricalConductivity] | ElectricalConductivity,
    ) -> UncertainVector3[Conductance]: ...
    @overload
    def __mul__(
        self: _UncertainVector3Operators[Length],
        other: Uncertain[EnergyDensity] | EnergyDensity,
    ) -> UncertainVector3[SurfaceTension]: ...
    @overload
    def __mul__(
        self: _UncertainVector3Operators[Length],
        other: Uncertain[FirstMomentOfMass] | FirstMomentOfMass,
    ) -> UncertainVector3[MomentOfInertia]: ...
    @overload
    def __mul__(
        self: _UncertainVector3Operators[Length], other: Uncertain[Force] | Force
    ) -> UncertainVector3[Energy]: ...
    @overload
    def __mul__(
        self: _UncertainVector3Operators[Length],
        other: Uncertain[Frequency] | Frequency,
    ) -> UncertainVector3[Velocity]: ...
    @overload
    def __mul__(
        self: _UncertainVector3Operators[Length],
        other: Uncertain[FrequencyDrift] | FrequencyDrift,
    ) -> UncertainVector3[Acceleration]: ...
    @overload
    def __mul__(
        self: _UncertainVector3Operators[Length],
        other: Uncertain[FrequencySquared] | FrequencySquared,
    ) -> UncertainVector3[Acceleration]: ...
    @overload
    def __mul__(
        self: _UncertainVector3Operators[Length],
        other: Uncertain[FuelConsumption] | FuelConsumption,
    ) -> UncertainVector3[Volume]: ...
    @overload
    def __mul__(
        self: _UncertainVector3Operators[Length], other: Uncertain[Jerk] | Jerk
    ) -> UncertainVector3[SpecificPower]: ...
    @overload
    def __mul__(
        self: _UncertainVector3Operators[Length],
        other: Uncertain[KinematicViscosity] | KinematicViscosity,
    ) -> UncertainVector3[VolumetricFlowRate]: ...
    @overload
    def __mul__(
        self: _UncertainVector3Operators[Length], other: Uncertain[Length] | Length
    ) -> UncertainVector3[Area]: ...
    @overload
    def __mul__(
        self: _UncertainVector3Operators[Length],
        other: Uncertain[LinearChargeDensity] | LinearChargeDensity,
    ) -> UncertainVector3[Charge]: ...
    @overload
    def __mul__(
        self: _UncertainVector3Operators[Length],
        other: Uncertain[MagneticFieldStrength] | MagneticFieldStrength,
    ) -> UncertainVector3[Current]: ...
    @overload
    def __mul__(
        self: _UncertainVector3Operators[Length], other: Uncertain[Mass] | Mass
    ) -> UncertainVector3[FirstMomentOfMass]: ...
    @overload
    def __mul__(
        self: _UncertainVector3Operators[Length],
        other: Uncertain[Permeability] | Permeability,
    ) -> UncertainVector3[Inductance]: ...
    @overload
    def __mul__(
        self: _UncertainVector3Operators[Length],
        other: Uncertain[Permittivity] | Permittivity,
    ) -> UncertainVector3[Capacitance]: ...
    @overload
    def __mul__(
        self: _UncertainVector3Operators[Length], other: Uncertain[Pressure] | Pressure
    ) -> UncertainVector3[SurfaceTension]: ...
    @overload
    def __mul__(
        self: _UncertainVector3Operators[Length],
        other: Uncertain[Proportion] | Proportion,
    ) -> UncertainVector3[Length]: ...
    @overload
    def __mul__(
        self: _UncertainVector3Operators[Length],
        other: Uncertain[Resistance] | Resistance,
    ) -> UncertainVector3[ElectricalResistivity]: ...
    @overload
    def __mul__(
        self: _UncertainVector3Operators[Length],
        other: Uncertain[ResistancePerLength] | ResistancePerLength,
    ) -> UncertainVector3[Resistance]: ...
    @overload
    def __mul__(
        self: _UncertainVector3Operators[Length],
        other: Uncertain[SurfaceChargeDensity] | SurfaceChargeDensity,
    ) -> UncertainVector3[LinearChargeDensity]: ...
    @overload
    def __mul__(
        self: _UncertainVector3Operators[Length],
        other: Uncertain[SurfaceTension] | SurfaceTension,
    ) -> UncertainVector3[Force]: ...
    @overload
    def __mul__(
        self: _UncertainVector3Operators[Length],
        other: Uncertain[TemperatureDelta] | TemperatureDelta,
    ) -> UncertainVector3[LengthTemperature]: ...
    @overload
    def __mul__(
        self: _UncertainVector3Operators[Length],
        other: Uncertain[TemperatureGradient] | TemperatureGradient,
    ) -> UncertainVector3[TemperatureDelta]: ...
    @overload
    def __mul__(
        self: _UncertainVector3Operators[Length],
        other: Uncertain[ThermalConductivity] | ThermalConductivity,
    ) -> UncertainVector3[ThermalConductance]: ...
    @overload
    def __mul__(
        self: _UncertainVector3Operators[Length], other: Uncertain[Velocity] | Velocity
    ) -> UncertainVector3[KinematicViscosity]: ...
    @overload
    def __mul__(
        self: _UncertainVector3Operators[Length],
        other: Uncertain[VolumeChargeDensity] | VolumeChargeDensity,
    ) -> UncertainVector3[SurfaceChargeDensity]: ...
    @overload
    def __mul__(
        self: _UncertainVector3Operators[MagneticFieldStrength],
        other: Uncertain[ElectricFieldStrength] | ElectricFieldStrength,
    ) -> UncertainVector3[HeatFlux]: ...
    @overload
    def __mul__(
        self: _UncertainVector3Operators[MagneticFieldStrength],
        other: Uncertain[ElectricalResistivity] | ElectricalResistivity,
    ) -> UncertainVector3[Voltage]: ...
    @overload
    def __mul__(
        self: _UncertainVector3Operators[MagneticFieldStrength],
        other: Uncertain[Length] | Length,
    ) -> UncertainVector3[Current]: ...
    @overload
    def __mul__(
        self: _UncertainVector3Operators[MagneticFieldStrength],
        other: Uncertain[MagneticFlux] | MagneticFlux,
    ) -> UncertainVector3[Force]: ...
    @overload
    def __mul__(
        self: _UncertainVector3Operators[MagneticFieldStrength],
        other: Uncertain[MagneticFluxDensity] | MagneticFluxDensity,
    ) -> UncertainVector3[EnergyDensity]: ...
    @overload
    def __mul__(
        self: _UncertainVector3Operators[MagneticFieldStrength],
        other: Uncertain[Permeability] | Permeability,
    ) -> UncertainVector3[MagneticFluxDensity]: ...
    @overload
    def __mul__(
        self: _UncertainVector3Operators[MagneticFieldStrength],
        other: Uncertain[Proportion] | Proportion,
    ) -> UncertainVector3[MagneticFieldStrength]: ...
    @overload
    def __mul__(
        self: _UncertainVector3Operators[MagneticFieldStrength],
        other: Uncertain[Resistance] | Resistance,
    ) -> UncertainVector3[ElectricFieldStrength]: ...
    @overload
    def __mul__(
        self: _UncertainVector3Operators[MagneticFieldStrength],
        other: Uncertain[Time] | Time,
    ) -> UncertainVector3[LinearChargeDensity]: ...
    @overload
    def __mul__(
        self: _UncertainVector3Operators[MagneticFluxDensity],
        other: Uncertain[Area] | Area,
    ) -> UncertainVector3[MagneticFlux]: ...
    @overload
    def __mul__(
        self: _UncertainVector3Operators[MagneticFluxDensity],
        other: Uncertain[Charge] | Charge,
    ) -> UncertainVector3[MassFlowRate]: ...
    @overload
    def __mul__(
        self: _UncertainVector3Operators[MagneticFluxDensity],
        other: Uncertain[Conductance] | Conductance,
    ) -> UncertainVector3[SurfaceChargeDensity]: ...
    @overload
    def __mul__(
        self: _UncertainVector3Operators[MagneticFluxDensity],
        other: Uncertain[Current] | Current,
    ) -> UncertainVector3[SurfaceTension]: ...
    @overload
    def __mul__(
        self: _UncertainVector3Operators[MagneticFluxDensity],
        other: Uncertain[ElectricalConductivity] | ElectricalConductivity,
    ) -> UncertainVector3[VolumeChargeDensity]: ...
    @overload
    def __mul__(
        self: _UncertainVector3Operators[MagneticFluxDensity],
        other: Uncertain[KinematicViscosity] | KinematicViscosity,
    ) -> UncertainVector3[Voltage]: ...
    @overload
    def __mul__(
        self: _UncertainVector3Operators[MagneticFluxDensity],
        other: Uncertain[LinearChargeDensity] | LinearChargeDensity,
    ) -> UncertainVector3[DynamicViscosity]: ...
    @overload
    def __mul__(
        self: _UncertainVector3Operators[MagneticFluxDensity],
        other: Uncertain[MagneticFieldStrength] | MagneticFieldStrength,
    ) -> UncertainVector3[EnergyDensity]: ...
    @overload
    def __mul__(
        self: _UncertainVector3Operators[MagneticFluxDensity],
        other: Uncertain[Proportion] | Proportion,
    ) -> UncertainVector3[MagneticFluxDensity]: ...
    @overload
    def __mul__(
        self: _UncertainVector3Operators[MagneticFluxDensity],
        other: Uncertain[SpecificCharge] | SpecificCharge,
    ) -> UncertainVector3[Frequency]: ...
    @overload
    def __mul__(
        self: _UncertainVector3Operators[MagneticFluxDensity],
        other: Uncertain[SpecificCurrent] | SpecificCurrent,
    ) -> UncertainVector3[FrequencySquared]: ...
    @overload
    def __mul__(
        self: _UncertainVector3Operators[MagneticFluxDensity],
        other: Uncertain[Velocity] | Velocity,
    ) -> UncertainVector3[ElectricFieldStrength]: ...
    @overload
    def __mul__(
        self: _UncertainVector3Operators[Magnetization],
        other: Uncertain[Proportion] | Proportion,
    ) -> UncertainVector3[Magnetization]: ...
    @overload
    def __mul__(
        self: _UncertainVector3Operators[Momentum],
        other: Uncertain[Acceleration] | Acceleration,
    ) -> UncertainVector3[Power]: ...
    @overload
    def __mul__(
        self: _UncertainVector3Operators[Momentum],
        other: Uncertain[AngularVelocity] | AngularVelocity,
    ) -> UncertainVector3[Force]: ...
    @overload
    def __mul__(
        self: _UncertainVector3Operators[Momentum],
        other: Uncertain[Frequency] | Frequency,
    ) -> UncertainVector3[Force]: ...
    @overload
    def __mul__(
        self: _UncertainVector3Operators[Momentum],
        other: Uncertain[Proportion] | Proportion,
    ) -> UncertainVector3[Momentum]: ...
    @overload
    def __mul__(
        self: _UncertainVector3Operators[Momentum],
        other: Uncertain[ReciprocalArea] | ReciprocalArea,
    ) -> UncertainVector3[DynamicViscosity]: ...
    @overload
    def __mul__(
        self: _UncertainVector3Operators[Momentum],
        other: Uncertain[SpecificActivity] | SpecificActivity,
    ) -> UncertainVector3[Acceleration]: ...
    @overload
    def __mul__(
        self: _UncertainVector3Operators[Momentum], other: Uncertain[Time] | Time
    ) -> UncertainVector3[FirstMomentOfMass]: ...
    @overload
    def __mul__(
        self: _UncertainVector3Operators[Momentum],
        other: Uncertain[Velocity] | Velocity,
    ) -> UncertainVector3[Energy]: ...
    @overload
    def __mul__(
        self: _UncertainVector3Operators[Snap],
        other: Uncertain[Proportion] | Proportion,
    ) -> UncertainVector3[Snap]: ...
    @overload
    def __mul__(
        self: _UncertainVector3Operators[Snap], other: Uncertain[Time] | Time
    ) -> UncertainVector3[Jerk]: ...
    @overload
    def __mul__(
        self: _UncertainVector3Operators[Snap], other: Uncertain[TimeCubed] | TimeCubed
    ) -> UncertainVector3[Velocity]: ...
    @overload
    def __mul__(
        self: _UncertainVector3Operators[Snap],
        other: Uncertain[TimeFourthPower] | TimeFourthPower,
    ) -> UncertainVector3[Length]: ...
    @overload
    def __mul__(
        self: _UncertainVector3Operators[Snap],
        other: Uncertain[TimeSquared] | TimeSquared,
    ) -> UncertainVector3[Acceleration]: ...
    @overload
    def __mul__(
        self: _UncertainVector3Operators[TemperatureGradient],
        other: Uncertain[Area] | Area,
    ) -> UncertainVector3[LengthTemperature]: ...
    @overload
    def __mul__(
        self: _UncertainVector3Operators[TemperatureGradient],
        other: Uncertain[HeatCapacity] | HeatCapacity,
    ) -> UncertainVector3[Force]: ...
    @overload
    def __mul__(
        self: _UncertainVector3Operators[TemperatureGradient],
        other: Uncertain[Length] | Length,
    ) -> UncertainVector3[TemperatureDelta]: ...
    @overload
    def __mul__(
        self: _UncertainVector3Operators[TemperatureGradient],
        other: Uncertain[Proportion] | Proportion,
    ) -> UncertainVector3[TemperatureGradient]: ...
    @overload
    def __mul__(
        self: _UncertainVector3Operators[TemperatureGradient],
        other: Uncertain[SpecificHeatCapacity] | SpecificHeatCapacity,
    ) -> UncertainVector3[Acceleration]: ...
    @overload
    def __mul__(
        self: _UncertainVector3Operators[TemperatureGradient],
        other: Uncertain[ThermalConductivity] | ThermalConductivity,
    ) -> UncertainVector3[HeatFlux]: ...
    @overload
    def __mul__(
        self: _UncertainVector3Operators[TemperatureGradient],
        other: Uncertain[Velocity] | Velocity,
    ) -> UncertainVector3[HeatingRate]: ...
    @overload
    def __mul__(
        self: _UncertainVector3Operators[Torque],
        other: Uncertain[AngularDisplacement] | AngularDisplacement,
    ) -> UncertainVector3[Energy]: ...
    @overload
    def __mul__(
        self: _UncertainVector3Operators[Torque],
        other: Uncertain[AngularVelocity] | AngularVelocity,
    ) -> UncertainVector3[Power]: ...
    @overload
    def __mul__(
        self: _UncertainVector3Operators[Torque],
        other: Uncertain[Proportion] | Proportion,
    ) -> UncertainVector3[Torque]: ...
    @overload
    def __mul__(
        self: _UncertainVector3Operators[Torque], other: Uncertain[Time] | Time
    ) -> UncertainVector3[AngularMomentum]: ...
    @overload
    def __mul__(
        self: _UncertainVector3Operators[Velocity],
        other: Uncertain[Acceleration] | Acceleration,
    ) -> UncertainVector3[SpecificPower]: ...
    @overload
    def __mul__(
        self: _UncertainVector3Operators[Velocity],
        other: Uncertain[AngularVelocity] | AngularVelocity,
    ) -> UncertainVector3[Acceleration]: ...
    @overload
    def __mul__(
        self: _UncertainVector3Operators[Velocity], other: Uncertain[Area] | Area
    ) -> UncertainVector3[VolumetricFlowRate]: ...
    @overload
    def __mul__(
        self: _UncertainVector3Operators[Velocity],
        other: Uncertain[DynamicViscosity] | DynamicViscosity,
    ) -> UncertainVector3[SurfaceTension]: ...
    @overload
    def __mul__(
        self: _UncertainVector3Operators[Velocity],
        other: Uncertain[EnergyDensity] | EnergyDensity,
    ) -> UncertainVector3[HeatFlux]: ...
    @overload
    def __mul__(
        self: _UncertainVector3Operators[Velocity], other: Uncertain[Force] | Force
    ) -> UncertainVector3[Power]: ...
    @overload
    def __mul__(
        self: _UncertainVector3Operators[Velocity],
        other: Uncertain[Frequency] | Frequency,
    ) -> UncertainVector3[Acceleration]: ...
    @overload
    def __mul__(
        self: _UncertainVector3Operators[Velocity],
        other: Uncertain[FrequencySquared] | FrequencySquared,
    ) -> UncertainVector3[Jerk]: ...
    @overload
    def __mul__(
        self: _UncertainVector3Operators[Velocity], other: Uncertain[Impulse] | Impulse
    ) -> UncertainVector3[Energy]: ...
    @overload
    def __mul__(
        self: _UncertainVector3Operators[Velocity],
        other: Uncertain[Inductance] | Inductance,
    ) -> UncertainVector3[ElectricalResistivity]: ...
    @overload
    def __mul__(
        self: _UncertainVector3Operators[Velocity], other: Uncertain[Length] | Length
    ) -> UncertainVector3[KinematicViscosity]: ...
    @overload
    def __mul__(
        self: _UncertainVector3Operators[Velocity],
        other: Uncertain[LinearChargeDensity] | LinearChargeDensity,
    ) -> UncertainVector3[Current]: ...
    @overload
    def __mul__(
        self: _UncertainVector3Operators[Velocity],
        other: Uncertain[MagneticFluxDensity] | MagneticFluxDensity,
    ) -> UncertainVector3[ElectricFieldStrength]: ...
    @overload
    def __mul__(
        self: _UncertainVector3Operators[Velocity], other: Uncertain[Mass] | Mass
    ) -> UncertainVector3[Momentum]: ...
    @overload
    def __mul__(
        self: _UncertainVector3Operators[Velocity],
        other: Uncertain[MassFlowRate] | MassFlowRate,
    ) -> UncertainVector3[Force]: ...
    @overload
    def __mul__(
        self: _UncertainVector3Operators[Velocity],
        other: Uncertain[Momentum] | Momentum,
    ) -> UncertainVector3[Energy]: ...
    @overload
    def __mul__(
        self: _UncertainVector3Operators[Velocity],
        other: Uncertain[Permeability] | Permeability,
    ) -> UncertainVector3[Resistance]: ...
    @overload
    def __mul__(
        self: _UncertainVector3Operators[Velocity],
        other: Uncertain[Permittivity] | Permittivity,
    ) -> UncertainVector3[Conductance]: ...
    @overload
    def __mul__(
        self: _UncertainVector3Operators[Velocity],
        other: Uncertain[Pressure] | Pressure,
    ) -> UncertainVector3[HeatFlux]: ...
    @overload
    def __mul__(
        self: _UncertainVector3Operators[Velocity],
        other: Uncertain[Proportion] | Proportion,
    ) -> UncertainVector3[Velocity]: ...
    @overload
    def __mul__(
        self: _UncertainVector3Operators[Velocity],
        other: Uncertain[SurfaceChargeDensity] | SurfaceChargeDensity,
    ) -> UncertainVector3[MagneticFieldStrength]: ...
    @overload
    def __mul__(
        self: _UncertainVector3Operators[Velocity],
        other: Uncertain[TemperatureGradient] | TemperatureGradient,
    ) -> UncertainVector3[HeatingRate]: ...
    @overload
    def __mul__(
        self: _UncertainVector3Operators[Velocity], other: Uncertain[Time] | Time
    ) -> UncertainVector3[Length]: ...
    @overload
    def __mul__(
        self: _UncertainVector3Operators[Velocity],
        other: Uncertain[Velocity] | Velocity,
    ) -> UncertainVector3[VelocitySquared]: ...
    @overload
    def __mul__(
        self: _UncertainVector3Operators[Velocity],
        other: Uncertain[VolumeChargeDensity] | VolumeChargeDensity,
    ) -> UncertainVector3[CurrentDensity]: ...
    @overload
    def __mul__(
        self: _UncertainVector3Operators[Voltage],
        other: Uncertain[Capacitance] | Capacitance,
    ) -> UncertainVector3[Charge]: ...
    @overload
    def __mul__(
        self: _UncertainVector3Operators[Voltage], other: Uncertain[Charge] | Charge
    ) -> UncertainVector3[Energy]: ...
    @overload
    def __mul__(
        self: _UncertainVector3Operators[Voltage],
        other: Uncertain[Conductance] | Conductance,
    ) -> UncertainVector3[Current]: ...
    @overload
    def __mul__(
        self: _UncertainVector3Operators[Voltage], other: Uncertain[Current] | Current
    ) -> UncertainVector3[Power]: ...
    @overload
    def __mul__(
        self: _UncertainVector3Operators[Voltage],
        other: Uncertain[CurrentDensity] | CurrentDensity,
    ) -> UncertainVector3[HeatFlux]: ...
    @overload
    def __mul__(
        self: _UncertainVector3Operators[Voltage],
        other: Uncertain[ElectricalConductivity] | ElectricalConductivity,
    ) -> UncertainVector3[MagneticFieldStrength]: ...
    @overload
    def __mul__(
        self: _UncertainVector3Operators[Voltage],
        other: Uncertain[LinearChargeDensity] | LinearChargeDensity,
    ) -> UncertainVector3[Force]: ...
    @overload
    def __mul__(
        self: _UncertainVector3Operators[Voltage],
        other: Uncertain[MolarCharge] | MolarCharge,
    ) -> UncertainVector3[MolarEnergy]: ...
    @overload
    def __mul__(
        self: _UncertainVector3Operators[Voltage],
        other: Uncertain[Permittivity] | Permittivity,
    ) -> UncertainVector3[LinearChargeDensity]: ...
    @overload
    def __mul__(
        self: _UncertainVector3Operators[Voltage],
        other: Uncertain[Proportion] | Proportion,
    ) -> UncertainVector3[Voltage]: ...
    @overload
    def __mul__(
        self: _UncertainVector3Operators[Voltage],
        other: Uncertain[SpecificCurrent] | SpecificCurrent,
    ) -> UncertainVector3[SpecificPower]: ...
    @overload
    def __mul__(
        self: _UncertainVector3Operators[Voltage],
        other: Uncertain[SurfaceChargeDensity] | SurfaceChargeDensity,
    ) -> UncertainVector3[SurfaceTension]: ...
    @overload
    def __mul__(
        self: _UncertainVector3Operators[Voltage], other: Uncertain[Time] | Time
    ) -> UncertainVector3[MagneticFlux]: ...
    @overload
    def __mul__(
        self: _UncertainVector3Operators[Voltage], other: Uncertain[Voltage] | Voltage
    ) -> UncertainVector3[VoltageSquared]: ...
    @overload
    def __mul__(self, other: Numeric | Proportion) -> Self: ...
    def __mul__(self, other: Any) -> Any:
        return self._operate("__mul__", other)

    @overload
    def __rmul__(
        self: _UncertainVector3Operators[Acceleration],
        other: Uncertain[DynamicViscosity] | DynamicViscosity,
    ) -> UncertainVector3[HeatFlux]: ...
    @overload
    def __rmul__(
        self: _UncertainVector3Operators[Acceleration],
        other: Uncertain[FirstMomentOfMass] | FirstMomentOfMass,
    ) -> UncertainVector3[Energy]: ...
    @overload
    def __rmul__(
        self: _UncertainVector3Operators[Acceleration],
        other: Uncertain[Frequency] | Frequency,
    ) -> UncertainVector3[Jerk]: ...
    @overload
    def __rmul__(
        self: _UncertainVector3Operators[Acceleration],
        other: Uncertain[FrequencySquared] | FrequencySquared,
    ) -> UncertainVector3[Snap]: ...
    @overload
    def __rmul__(
        self: _UncertainVector3Operators[Acceleration],
        other: Uncertain[Impulse] | Impulse,
    ) -> UncertainVector3[Power]: ...
    @overload
    def __rmul__(
        self: _UncertainVector3Operators[Acceleration],
        other: Uncertain[Length] | Length,
    ) -> UncertainVector3[SpecificEnergy]: ...
    @overload
    def __rmul__(
        self: _UncertainVector3Operators[Acceleration], other: Uncertain[Mass] | Mass
    ) -> UncertainVector3[Force]: ...
    @overload
    def __rmul__(
        self: _UncertainVector3Operators[Acceleration],
        other: Uncertain[Momentum] | Momentum,
    ) -> UncertainVector3[Power]: ...
    @overload
    def __rmul__(
        self: _UncertainVector3Operators[Acceleration],
        other: Uncertain[Proportion] | Proportion,
    ) -> UncertainVector3[Acceleration]: ...
    @overload
    def __rmul__(
        self: _UncertainVector3Operators[Acceleration], other: Uncertain[Time] | Time
    ) -> UncertainVector3[Velocity]: ...
    @overload
    def __rmul__(
        self: _UncertainVector3Operators[Acceleration],
        other: Uncertain[TimeSquared] | TimeSquared,
    ) -> UncertainVector3[Length]: ...
    @overload
    def __rmul__(
        self: _UncertainVector3Operators[Acceleration],
        other: Uncertain[Velocity] | Velocity,
    ) -> UncertainVector3[SpecificPower]: ...
    @overload
    def __rmul__(
        self: _UncertainVector3Operators[AngularAcceleration],
        other: Uncertain[AngularDisplacement] | AngularDisplacement,
    ) -> UncertainVector3[AngularVelocitySquared]: ...
    @overload
    def __rmul__(
        self: _UncertainVector3Operators[AngularAcceleration],
        other: Uncertain[AngularMomentum] | AngularMomentum,
    ) -> UncertainVector3[Power]: ...
    @overload
    def __rmul__(
        self: _UncertainVector3Operators[AngularAcceleration],
        other: Uncertain[Frequency] | Frequency,
    ) -> UncertainVector3[AngularJerk]: ...
    @overload
    def __rmul__(
        self: _UncertainVector3Operators[AngularAcceleration],
        other: Uncertain[Length] | Length,
    ) -> UncertainVector3[Acceleration]: ...
    @overload
    def __rmul__(
        self: _UncertainVector3Operators[AngularAcceleration],
        other: Uncertain[MomentOfInertia] | MomentOfInertia,
    ) -> UncertainVector3[Torque]: ...
    @overload
    def __rmul__(
        self: _UncertainVector3Operators[AngularAcceleration],
        other: Uncertain[Proportion] | Proportion,
    ) -> UncertainVector3[AngularAcceleration]: ...
    @overload
    def __rmul__(
        self: _UncertainVector3Operators[AngularAcceleration],
        other: Uncertain[Time] | Time,
    ) -> UncertainVector3[AngularVelocity]: ...
    @overload
    def __rmul__(
        self: _UncertainVector3Operators[AngularAcceleration],
        other: Uncertain[TimeSquared] | TimeSquared,
    ) -> UncertainVector3[AngularDisplacement]: ...
    @overload
    def __rmul__(
        self: _UncertainVector3Operators[AngularMomentum],
        other: Uncertain[AngularAcceleration] | AngularAcceleration,
    ) -> UncertainVector3[Power]: ...
    @overload
    def __rmul__(
        self: _UncertainVector3Operators[AngularMomentum],
        other: Uncertain[AngularVelocity] | AngularVelocity,
    ) -> UncertainVector3[Energy]: ...
    @overload
    def __rmul__(
        self: _UncertainVector3Operators[AngularMomentum],
        other: Uncertain[Frequency] | Frequency,
    ) -> UncertainVector3[Torque]: ...
    @overload
    def __rmul__(
        self: _UncertainVector3Operators[AngularMomentum],
        other: Uncertain[Proportion] | Proportion,
    ) -> UncertainVector3[AngularMomentum]: ...
    @overload
    def __rmul__(
        self: _UncertainVector3Operators[AngularVelocity],
        other: Uncertain[AngularMomentum] | AngularMomentum,
    ) -> UncertainVector3[Energy]: ...
    @overload
    def __rmul__(
        self: _UncertainVector3Operators[AngularVelocity],
        other: Uncertain[AngularVelocity] | AngularVelocity,
    ) -> UncertainVector3[AngularVelocitySquared]: ...
    @overload
    def __rmul__(
        self: _UncertainVector3Operators[AngularVelocity],
        other: Uncertain[FirstMomentOfMass] | FirstMomentOfMass,
    ) -> UncertainVector3[Momentum]: ...
    @overload
    def __rmul__(
        self: _UncertainVector3Operators[AngularVelocity],
        other: Uncertain[Frequency] | Frequency,
    ) -> UncertainVector3[AngularAcceleration]: ...
    @overload
    def __rmul__(
        self: _UncertainVector3Operators[AngularVelocity],
        other: Uncertain[FrequencySquared] | FrequencySquared,
    ) -> UncertainVector3[AngularJerk]: ...
    @overload
    def __rmul__(
        self: _UncertainVector3Operators[AngularVelocity],
        other: Uncertain[Length] | Length,
    ) -> UncertainVector3[Velocity]: ...
    @overload
    def __rmul__(
        self: _UncertainVector3Operators[AngularVelocity],
        other: Uncertain[MomentOfInertia] | MomentOfInertia,
    ) -> UncertainVector3[AngularMomentum]: ...
    @overload
    def __rmul__(
        self: _UncertainVector3Operators[AngularVelocity],
        other: Uncertain[Momentum] | Momentum,
    ) -> UncertainVector3[Force]: ...
    @overload
    def __rmul__(
        self: _UncertainVector3Operators[AngularVelocity],
        other: Uncertain[Proportion] | Proportion,
    ) -> UncertainVector3[AngularVelocity]: ...
    @overload
    def __rmul__(
        self: _UncertainVector3Operators[AngularVelocity], other: Uncertain[Time] | Time
    ) -> UncertainVector3[AngularDisplacement]: ...
    @overload
    def __rmul__(
        self: _UncertainVector3Operators[AngularVelocity],
        other: Uncertain[Torque] | Torque,
    ) -> UncertainVector3[Power]: ...
    @overload
    def __rmul__(
        self: _UncertainVector3Operators[AngularVelocity],
        other: Uncertain[Velocity] | Velocity,
    ) -> UncertainVector3[Acceleration]: ...
    @overload
    def __rmul__(
        self: _UncertainVector3Operators[Current], other: Uncertain[Current] | Current
    ) -> UncertainVector3[CurrentSquared]: ...
    @overload
    def __rmul__(
        self: _UncertainVector3Operators[Current],
        other: Uncertain[Inductance] | Inductance,
    ) -> UncertainVector3[MagneticFlux]: ...
    @overload
    def __rmul__(
        self: _UncertainVector3Operators[Current],
        other: Uncertain[MagneticFlux] | MagneticFlux,
    ) -> UncertainVector3[Energy]: ...
    @overload
    def __rmul__(
        self: _UncertainVector3Operators[Current],
        other: Uncertain[MagneticFluxDensity] | MagneticFluxDensity,
    ) -> UncertainVector3[SurfaceTension]: ...
    @overload
    def __rmul__(
        self: _UncertainVector3Operators[Current],
        other: Uncertain[Proportion] | Proportion,
    ) -> UncertainVector3[Current]: ...
    @overload
    def __rmul__(
        self: _UncertainVector3Operators[Current],
        other: Uncertain[ReciprocalArea] | ReciprocalArea,
    ) -> UncertainVector3[CurrentDensity]: ...
    @overload
    def __rmul__(
        self: _UncertainVector3Operators[Current],
        other: Uncertain[Resistance] | Resistance,
    ) -> UncertainVector3[Voltage]: ...
    @overload
    def __rmul__(
        self: _UncertainVector3Operators[Current],
        other: Uncertain[ResistancePerLength] | ResistancePerLength,
    ) -> UncertainVector3[ElectricFieldStrength]: ...
    @overload
    def __rmul__(
        self: _UncertainVector3Operators[Current], other: Uncertain[Time] | Time
    ) -> UncertainVector3[Charge]: ...
    @overload
    def __rmul__(
        self: _UncertainVector3Operators[Current], other: Uncertain[Voltage] | Voltage
    ) -> UncertainVector3[Power]: ...
    @overload
    def __rmul__(
        self: _UncertainVector3Operators[CurrentDensity], other: Uncertain[Area] | Area
    ) -> UncertainVector3[Current]: ...
    @overload
    def __rmul__(
        self: _UncertainVector3Operators[CurrentDensity],
        other: Uncertain[ElectricalResistivity] | ElectricalResistivity,
    ) -> UncertainVector3[ElectricFieldStrength]: ...
    @overload
    def __rmul__(
        self: _UncertainVector3Operators[CurrentDensity],
        other: Uncertain[Inductance] | Inductance,
    ) -> UncertainVector3[MagneticFluxDensity]: ...
    @overload
    def __rmul__(
        self: _UncertainVector3Operators[CurrentDensity],
        other: Uncertain[Length] | Length,
    ) -> UncertainVector3[MagneticFieldStrength]: ...
    @overload
    def __rmul__(
        self: _UncertainVector3Operators[CurrentDensity],
        other: Uncertain[MagneticFlux] | MagneticFlux,
    ) -> UncertainVector3[SurfaceTension]: ...
    @overload
    def __rmul__(
        self: _UncertainVector3Operators[CurrentDensity],
        other: Uncertain[Proportion] | Proportion,
    ) -> UncertainVector3[CurrentDensity]: ...
    @overload
    def __rmul__(
        self: _UncertainVector3Operators[CurrentDensity], other: Uncertain[Time] | Time
    ) -> UncertainVector3[SurfaceChargeDensity]: ...
    @overload
    def __rmul__(
        self: _UncertainVector3Operators[CurrentDensity],
        other: Uncertain[Voltage] | Voltage,
    ) -> UncertainVector3[HeatFlux]: ...
    @overload
    def __rmul__(
        self: _UncertainVector3Operators[ElectricFieldStrength],
        other: Uncertain[Capacitance] | Capacitance,
    ) -> UncertainVector3[LinearChargeDensity]: ...
    @overload
    def __rmul__(
        self: _UncertainVector3Operators[ElectricFieldStrength],
        other: Uncertain[Charge] | Charge,
    ) -> UncertainVector3[Force]: ...
    @overload
    def __rmul__(
        self: _UncertainVector3Operators[ElectricFieldStrength],
        other: Uncertain[Conductance] | Conductance,
    ) -> UncertainVector3[MagneticFieldStrength]: ...
    @overload
    def __rmul__(
        self: _UncertainVector3Operators[ElectricFieldStrength],
        other: Uncertain[ElectricFieldStrength] | ElectricFieldStrength,
    ) -> UncertainVector3[ElectricFieldStrengthSquared]: ...
    @overload
    def __rmul__(
        self: _UncertainVector3Operators[ElectricFieldStrength],
        other: Uncertain[ElectricFluxDensity] | ElectricFluxDensity,
    ) -> UncertainVector3[EnergyDensity]: ...
    @overload
    def __rmul__(
        self: _UncertainVector3Operators[ElectricFieldStrength],
        other: Uncertain[ElectricalConductivity] | ElectricalConductivity,
    ) -> UncertainVector3[CurrentDensity]: ...
    @overload
    def __rmul__(
        self: _UncertainVector3Operators[ElectricFieldStrength],
        other: Uncertain[Length] | Length,
    ) -> UncertainVector3[Voltage]: ...
    @overload
    def __rmul__(
        self: _UncertainVector3Operators[ElectricFieldStrength],
        other: Uncertain[LinearChargeDensity] | LinearChargeDensity,
    ) -> UncertainVector3[SurfaceTension]: ...
    @overload
    def __rmul__(
        self: _UncertainVector3Operators[ElectricFieldStrength],
        other: Uncertain[MagneticFieldStrength] | MagneticFieldStrength,
    ) -> UncertainVector3[HeatFlux]: ...
    @overload
    def __rmul__(
        self: _UncertainVector3Operators[ElectricFieldStrength],
        other: Uncertain[Permittivity] | Permittivity,
    ) -> UncertainVector3[ElectricFluxDensity]: ...
    @overload
    def __rmul__(
        self: _UncertainVector3Operators[ElectricFieldStrength],
        other: Uncertain[Proportion] | Proportion,
    ) -> UncertainVector3[ElectricFieldStrength]: ...
    @overload
    def __rmul__(
        self: _UncertainVector3Operators[ElectricFieldStrength],
        other: Uncertain[SpecificCharge] | SpecificCharge,
    ) -> UncertainVector3[Acceleration]: ...
    @overload
    def __rmul__(
        self: _UncertainVector3Operators[ElectricFieldStrength],
        other: Uncertain[SpecificCurrent] | SpecificCurrent,
    ) -> UncertainVector3[Jerk]: ...
    @overload
    def __rmul__(
        self: _UncertainVector3Operators[ElectricFluxDensity],
        other: Uncertain[Area] | Area,
    ) -> UncertainVector3[Charge]: ...
    @overload
    def __rmul__(
        self: _UncertainVector3Operators[ElectricFluxDensity],
        other: Uncertain[ElectricFieldStrength] | ElectricFieldStrength,
    ) -> UncertainVector3[EnergyDensity]: ...
    @overload
    def __rmul__(
        self: _UncertainVector3Operators[ElectricFluxDensity],
        other: Uncertain[Proportion] | Proportion,
    ) -> UncertainVector3[ElectricFluxDensity]: ...
    @overload
    def __rmul__(
        self: _UncertainVector3Operators[FirstMomentOfMass],
        other: Uncertain[Acceleration] | Acceleration,
    ) -> UncertainVector3[Energy]: ...
    @overload
    def __rmul__(
        self: _UncertainVector3Operators[FirstMomentOfMass],
        other: Uncertain[AngularVelocity] | AngularVelocity,
    ) -> UncertainVector3[Momentum]: ...
    @overload
    def __rmul__(
        self: _UncertainVector3Operators[FirstMomentOfMass],
        other: Uncertain[FrequencySquared] | FrequencySquared,
    ) -> UncertainVector3[Force]: ...
    @overload
    def __rmul__(
        self: _UncertainVector3Operators[FirstMomentOfMass],
        other: Uncertain[Jerk] | Jerk,
    ) -> UncertainVector3[Power]: ...
    @overload
    def __rmul__(
        self: _UncertainVector3Operators[FirstMomentOfMass],
        other: Uncertain[Length] | Length,
    ) -> UncertainVector3[MomentOfInertia]: ...
    @overload
    def __rmul__(
        self: _UncertainVector3Operators[FirstMomentOfMass],
        other: Uncertain[Proportion] | Proportion,
    ) -> UncertainVector3[FirstMomentOfMass]: ...
    @overload
    def __rmul__(
        self: _UncertainVector3Operators[FirstMomentOfMass],
        other: Uncertain[SpecificActivity] | SpecificActivity,
    ) -> UncertainVector3[Velocity]: ...
    @overload
    def __rmul__(
        self: _UncertainVector3Operators[FirstMomentOfMass],
        other: Uncertain[SurfaceActivity] | SurfaceActivity,
    ) -> UncertainVector3[DynamicViscosity]: ...
    @overload
    def __rmul__(
        self: _UncertainVector3Operators[Force], other: Uncertain[Length] | Length
    ) -> UncertainVector3[Energy]: ...
    @overload
    def __rmul__(
        self: _UncertainVector3Operators[Force],
        other: Uncertain[Proportion] | Proportion,
    ) -> UncertainVector3[Force]: ...
    @overload
    def __rmul__(
        self: _UncertainVector3Operators[Force],
        other: Uncertain[SpecificActivity] | SpecificActivity,
    ) -> UncertainVector3[Jerk]: ...
    @overload
    def __rmul__(
        self: _UncertainVector3Operators[Force], other: Uncertain[Time] | Time
    ) -> UncertainVector3[Impulse]: ...
    @overload
    def __rmul__(
        self: _UncertainVector3Operators[Force],
        other: Uncertain[TimeSquared] | TimeSquared,
    ) -> UncertainVector3[FirstMomentOfMass]: ...
    @overload
    def __rmul__(
        self: _UncertainVector3Operators[Force], other: Uncertain[Velocity] | Velocity
    ) -> UncertainVector3[Power]: ...
    @overload
    def __rmul__(
        self: _UncertainVector3Operators[Impulse],
        other: Uncertain[Acceleration] | Acceleration,
    ) -> UncertainVector3[Power]: ...
    @overload
    def __rmul__(
        self: _UncertainVector3Operators[Impulse],
        other: Uncertain[Frequency] | Frequency,
    ) -> UncertainVector3[Force]: ...
    @overload
    def __rmul__(
        self: _UncertainVector3Operators[Impulse],
        other: Uncertain[Proportion] | Proportion,
    ) -> UncertainVector3[Impulse]: ...
    @overload
    def __rmul__(
        self: _UncertainVector3Operators[Impulse],
        other: Uncertain[ReciprocalArea] | ReciprocalArea,
    ) -> UncertainVector3[DynamicViscosity]: ...
    @overload
    def __rmul__(
        self: _UncertainVector3Operators[Impulse],
        other: Uncertain[SpecificActivity] | SpecificActivity,
    ) -> UncertainVector3[Acceleration]: ...
    @overload
    def __rmul__(
        self: _UncertainVector3Operators[Impulse], other: Uncertain[Time] | Time
    ) -> UncertainVector3[FirstMomentOfMass]: ...
    @overload
    def __rmul__(
        self: _UncertainVector3Operators[Impulse], other: Uncertain[Velocity] | Velocity
    ) -> UncertainVector3[Energy]: ...
    @overload
    def __rmul__(
        self: _UncertainVector3Operators[Jerk],
        other: Uncertain[FirstMomentOfMass] | FirstMomentOfMass,
    ) -> UncertainVector3[Power]: ...
    @overload
    def __rmul__(
        self: _UncertainVector3Operators[Jerk], other: Uncertain[Frequency] | Frequency
    ) -> UncertainVector3[Snap]: ...
    @overload
    def __rmul__(
        self: _UncertainVector3Operators[Jerk], other: Uncertain[Length] | Length
    ) -> UncertainVector3[SpecificPower]: ...
    @overload
    def __rmul__(
        self: _UncertainVector3Operators[Jerk],
        other: Uncertain[Proportion] | Proportion,
    ) -> UncertainVector3[Jerk]: ...
    @overload
    def __rmul__(
        self: _UncertainVector3Operators[Jerk], other: Uncertain[Time] | Time
    ) -> UncertainVector3[Acceleration]: ...
    @overload
    def __rmul__(
        self: _UncertainVector3Operators[Jerk], other: Uncertain[TimeCubed] | TimeCubed
    ) -> UncertainVector3[Length]: ...
    @overload
    def __rmul__(
        self: _UncertainVector3Operators[Jerk],
        other: Uncertain[TimeSquared] | TimeSquared,
    ) -> UncertainVector3[Velocity]: ...
    @overload
    def __rmul__(
        self: _UncertainVector3Operators[Length],
        other: Uncertain[Acceleration] | Acceleration,
    ) -> UncertainVector3[SpecificEnergy]: ...
    @overload
    def __rmul__(
        self: _UncertainVector3Operators[Length],
        other: Uncertain[ActivityConcentration] | ActivityConcentration,
    ) -> UncertainVector3[SurfaceActivity]: ...
    @overload
    def __rmul__(
        self: _UncertainVector3Operators[Length],
        other: Uncertain[AngularAcceleration] | AngularAcceleration,
    ) -> UncertainVector3[Acceleration]: ...
    @overload
    def __rmul__(
        self: _UncertainVector3Operators[Length],
        other: Uncertain[AngularDisplacement] | AngularDisplacement,
    ) -> UncertainVector3[Length]: ...
    @overload
    def __rmul__(
        self: _UncertainVector3Operators[Length],
        other: Uncertain[AngularJerk] | AngularJerk,
    ) -> UncertainVector3[Jerk]: ...
    @overload
    def __rmul__(
        self: _UncertainVector3Operators[Length],
        other: Uncertain[AngularVelocity] | AngularVelocity,
    ) -> UncertainVector3[Velocity]: ...
    @overload
    def __rmul__(
        self: _UncertainVector3Operators[Length],
        other: Uncertain[AngularVelocitySquared] | AngularVelocitySquared,
    ) -> UncertainVector3[Acceleration]: ...
    @overload
    def __rmul__(
        self: _UncertainVector3Operators[Length], other: Uncertain[Area] | Area
    ) -> UncertainVector3[Volume]: ...
    @overload
    def __rmul__(
        self: _UncertainVector3Operators[Length],
        other: Uncertain[CurrentDensity] | CurrentDensity,
    ) -> UncertainVector3[MagneticFieldStrength]: ...
    @overload
    def __rmul__(
        self: _UncertainVector3Operators[Length],
        other: Uncertain[DynamicViscosity] | DynamicViscosity,
    ) -> UncertainVector3[MassFlowRate]: ...
    @overload
    def __rmul__(
        self: _UncertainVector3Operators[Length],
        other: Uncertain[ElectricFieldStrength] | ElectricFieldStrength,
    ) -> UncertainVector3[Voltage]: ...
    @overload
    def __rmul__(
        self: _UncertainVector3Operators[Length],
        other: Uncertain[ElectricalConductivity] | ElectricalConductivity,
    ) -> UncertainVector3[Conductance]: ...
    @overload
    def __rmul__(
        self: _UncertainVector3Operators[Length],
        other: Uncertain[EnergyDensity] | EnergyDensity,
    ) -> UncertainVector3[SurfaceTension]: ...
    @overload
    def __rmul__(
        self: _UncertainVector3Operators[Length],
        other: Uncertain[FirstMomentOfMass] | FirstMomentOfMass,
    ) -> UncertainVector3[MomentOfInertia]: ...
    @overload
    def __rmul__(
        self: _UncertainVector3Operators[Length], other: Uncertain[Force] | Force
    ) -> UncertainVector3[Energy]: ...
    @overload
    def __rmul__(
        self: _UncertainVector3Operators[Length],
        other: Uncertain[Frequency] | Frequency,
    ) -> UncertainVector3[Velocity]: ...
    @overload
    def __rmul__(
        self: _UncertainVector3Operators[Length],
        other: Uncertain[FrequencyDrift] | FrequencyDrift,
    ) -> UncertainVector3[Acceleration]: ...
    @overload
    def __rmul__(
        self: _UncertainVector3Operators[Length],
        other: Uncertain[FrequencySquared] | FrequencySquared,
    ) -> UncertainVector3[Acceleration]: ...
    @overload
    def __rmul__(
        self: _UncertainVector3Operators[Length],
        other: Uncertain[FuelConsumption] | FuelConsumption,
    ) -> UncertainVector3[Volume]: ...
    @overload
    def __rmul__(
        self: _UncertainVector3Operators[Length], other: Uncertain[Jerk] | Jerk
    ) -> UncertainVector3[SpecificPower]: ...
    @overload
    def __rmul__(
        self: _UncertainVector3Operators[Length],
        other: Uncertain[KinematicViscosity] | KinematicViscosity,
    ) -> UncertainVector3[VolumetricFlowRate]: ...
    @overload
    def __rmul__(
        self: _UncertainVector3Operators[Length], other: Uncertain[Length] | Length
    ) -> UncertainVector3[Area]: ...
    @overload
    def __rmul__(
        self: _UncertainVector3Operators[Length],
        other: Uncertain[LinearChargeDensity] | LinearChargeDensity,
    ) -> UncertainVector3[Charge]: ...
    @overload
    def __rmul__(
        self: _UncertainVector3Operators[Length],
        other: Uncertain[MagneticFieldStrength] | MagneticFieldStrength,
    ) -> UncertainVector3[Current]: ...
    @overload
    def __rmul__(
        self: _UncertainVector3Operators[Length], other: Uncertain[Mass] | Mass
    ) -> UncertainVector3[FirstMomentOfMass]: ...
    @overload
    def __rmul__(
        self: _UncertainVector3Operators[Length],
        other: Uncertain[Permeability] | Permeability,
    ) -> UncertainVector3[Inductance]: ...
    @overload
    def __rmul__(
        self: _UncertainVector3Operators[Length],
        other: Uncertain[Permittivity] | Permittivity,
    ) -> UncertainVector3[Capacitance]: ...
    @overload
    def __rmul__(
        self: _UncertainVector3Operators[Length], other: Uncertain[Pressure] | Pressure
    ) -> UncertainVector3[SurfaceTension]: ...
    @overload
    def __rmul__(
        self: _UncertainVector3Operators[Length],
        other: Uncertain[Proportion] | Proportion,
    ) -> UncertainVector3[Length]: ...
    @overload
    def __rmul__(
        self: _UncertainVector3Operators[Length],
        other: Uncertain[Resistance] | Resistance,
    ) -> UncertainVector3[ElectricalResistivity]: ...
    @overload
    def __rmul__(
        self: _UncertainVector3Operators[Length],
        other: Uncertain[ResistancePerLength] | ResistancePerLength,
    ) -> UncertainVector3[Resistance]: ...
    @overload
    def __rmul__(
        self: _UncertainVector3Operators[Length],
        other: Uncertain[SurfaceChargeDensity] | SurfaceChargeDensity,
    ) -> UncertainVector3[LinearChargeDensity]: ...
    @overload
    def __rmul__(
        self: _UncertainVector3Operators[Length],
        other: Uncertain[SurfaceTension] | SurfaceTension,
    ) -> UncertainVector3[Force]: ...
    @overload
    def __rmul__(
        self: _UncertainVector3Operators[Length],
        other: Uncertain[TemperatureDelta] | TemperatureDelta,
    ) -> UncertainVector3[LengthTemperature]: ...
    @overload
    def __rmul__(
        self: _UncertainVector3Operators[Length],
        other: Uncertain[TemperatureGradient] | TemperatureGradient,
    ) -> UncertainVector3[TemperatureDelta]: ...
    @overload
    def __rmul__(
        self: _UncertainVector3Operators[Length],
        other: Uncertain[ThermalConductivity] | ThermalConductivity,
    ) -> UncertainVector3[ThermalConductance]: ...
    @overload
    def __rmul__(
        self: _UncertainVector3Operators[Length], other: Uncertain[Velocity] | Velocity
    ) -> UncertainVector3[KinematicViscosity]: ...
    @overload
    def __rmul__(
        self: _UncertainVector3Operators[Length],
        other: Uncertain[VolumeChargeDensity] | VolumeChargeDensity,
    ) -> UncertainVector3[SurfaceChargeDensity]: ...
    @overload
    def __rmul__(
        self: _UncertainVector3Operators[MagneticFieldStrength],
        other: Uncertain[ElectricFieldStrength] | ElectricFieldStrength,
    ) -> UncertainVector3[HeatFlux]: ...
    @overload
    def __rmul__(
        self: _UncertainVector3Operators[MagneticFieldStrength],
        other: Uncertain[ElectricalResistivity] | ElectricalResistivity,
    ) -> UncertainVector3[Voltage]: ...
    @overload
    def __rmul__(
        self: _UncertainVector3Operators[MagneticFieldStrength],
        other: Uncertain[Length] | Length,
    ) -> UncertainVector3[Current]: ...
    @overload
    def __rmul__(
        self: _UncertainVector3Operators[MagneticFieldStrength],
        other: Uncertain[MagneticFlux] | MagneticFlux,
    ) -> UncertainVector3[Force]: ...
    @overload
    def __rmul__(
        self: _UncertainVector3Operators[MagneticFieldStrength],
        other: Uncertain[MagneticFluxDensity] | MagneticFluxDensity,
    ) -> UncertainVector3[EnergyDensity]: ...
    @overload
    def __rmul__(
        self: _UncertainVector3Operators[MagneticFieldStrength],
        other: Uncertain[Permeability] | Permeability,
    ) -> UncertainVector3[MagneticFluxDensity]: ...
    @overload
    def __rmul__(
        self: _UncertainVector3Operators[MagneticFieldStrength],
        other: Uncertain[Proportion] | Proportion,
    ) -> UncertainVector3[MagneticFieldStrength]: ...
    @overload
    def __rmul__(
        self: _UncertainVector3Operators[MagneticFieldStrength],
        other: Uncertain[Resistance] | Resistance,
    ) -> UncertainVector3[ElectricFieldStrength]: ...
    @overload
    def __rmul__(
        self: _UncertainVector3Operators[MagneticFieldStrength],
        other: Uncertain[Time] | Time,
    ) -> UncertainVector3[LinearChargeDensity]: ...
    @overload
    def __rmul__(
        self: _UncertainVector3Operators[MagneticFluxDensity],
        other: Uncertain[Area] | Area,
    ) -> UncertainVector3[MagneticFlux]: ...
    @overload
    def __rmul__(
        self: _UncertainVector3Operators[MagneticFluxDensity],
        other: Uncertain[Charge] | Charge,
    ) -> UncertainVector3[MassFlowRate]: ...
    @overload
    def __rmul__(
        self: _UncertainVector3Operators[MagneticFluxDensity],
        other: Uncertain[Conductance] | Conductance,
    ) -> UncertainVector3[SurfaceChargeDensity]: ...
    @overload
    def __rmul__(
        self: _UncertainVector3Operators[MagneticFluxDensity],
        other: Uncertain[Current] | Current,
    ) -> UncertainVector3[SurfaceTension]: ...
    @overload
    def __rmul__(
        self: _UncertainVector3Operators[MagneticFluxDensity],
        other: Uncertain[ElectricalConductivity] | ElectricalConductivity,
    ) -> UncertainVector3[VolumeChargeDensity]: ...
    @overload
    def __rmul__(
        self: _UncertainVector3Operators[MagneticFluxDensity],
        other: Uncertain[KinematicViscosity] | KinematicViscosity,
    ) -> UncertainVector3[Voltage]: ...
    @overload
    def __rmul__(
        self: _UncertainVector3Operators[MagneticFluxDensity],
        other: Uncertain[LinearChargeDensity] | LinearChargeDensity,
    ) -> UncertainVector3[DynamicViscosity]: ...
    @overload
    def __rmul__(
        self: _UncertainVector3Operators[MagneticFluxDensity],
        other: Uncertain[MagneticFieldStrength] | MagneticFieldStrength,
    ) -> UncertainVector3[EnergyDensity]: ...
    @overload
    def __rmul__(
        self: _UncertainVector3Operators[MagneticFluxDensity],
        other: Uncertain[Proportion] | Proportion,
    ) -> UncertainVector3[MagneticFluxDensity]: ...
    @overload
    def __rmul__(
        self: _UncertainVector3Operators[MagneticFluxDensity],
        other: Uncertain[SpecificCharge] | SpecificCharge,
    ) -> UncertainVector3[Frequency]: ...
    @overload
    def __rmul__(
        self: _UncertainVector3Operators[MagneticFluxDensity],
        other: Uncertain[SpecificCurrent] | SpecificCurrent,
    ) -> UncertainVector3[FrequencySquared]: ...
    @overload
    def __rmul__(
        self: _UncertainVector3Operators[MagneticFluxDensity],
        other: Uncertain[Velocity] | Velocity,
    ) -> UncertainVector3[ElectricFieldStrength]: ...
    @overload
    def __rmul__(
        self: _UncertainVector3Operators[Magnetization],
        other: Uncertain[Proportion] | Proportion,
    ) -> UncertainVector3[Magnetization]: ...
    @overload
    def __rmul__(
        self: _UncertainVector3Operators[Momentum],
        other: Uncertain[Acceleration] | Acceleration,
    ) -> UncertainVector3[Power]: ...
    @overload
    def __rmul__(
        self: _UncertainVector3Operators[Momentum],
        other: Uncertain[AngularVelocity] | AngularVelocity,
    ) -> UncertainVector3[Force]: ...
    @overload
    def __rmul__(
        self: _UncertainVector3Operators[Momentum],
        other: Uncertain[Frequency] | Frequency,
    ) -> UncertainVector3[Force]: ...
    @overload
    def __rmul__(
        self: _UncertainVector3Operators[Momentum],
        other: Uncertain[Proportion] | Proportion,
    ) -> UncertainVector3[Momentum]: ...
    @overload
    def __rmul__(
        self: _UncertainVector3Operators[Momentum],
        other: Uncertain[ReciprocalArea] | ReciprocalArea,
    ) -> UncertainVector3[DynamicViscosity]: ...
    @overload
    def __rmul__(
        self: _UncertainVector3Operators[Momentum],
        other: Uncertain[SpecificActivity] | SpecificActivity,
    ) -> UncertainVector3[Acceleration]: ...
    @overload
    def __rmul__(
        self: _UncertainVector3Operators[Momentum], other: Uncertain[Time] | Time
    ) -> UncertainVector3[FirstMomentOfMass]: ...
    @overload
    def __rmul__(
        self: _UncertainVector3Operators[Momentum],
        other: Uncertain[Velocity] | Velocity,
    ) -> UncertainVector3[Energy]: ...
    @overload
    def __rmul__(
        self: _UncertainVector3Operators[Snap],
        other: Uncertain[Proportion] | Proportion,
    ) -> UncertainVector3[Snap]: ...
    @overload
    def __rmul__(
        self: _UncertainVector3Operators[Snap], other: Uncertain[Time] | Time
    ) -> UncertainVector3[Jerk]: ...
    @overload
    def __rmul__(
        self: _UncertainVector3Operators[Snap], other: Uncertain[TimeCubed] | TimeCubed
    ) -> UncertainVector3[Velocity]: ...
    @overload
    def __rmul__(
        self: _UncertainVector3Operators[Snap],
        other: Uncertain[TimeFourthPower] | TimeFourthPower,
    ) -> UncertainVector3[Length]: ...
    @overload
    def __rmul__(
        self: _UncertainVector3Operators[Snap],
        other: Uncertain[TimeSquared] | TimeSquared,
    ) -> UncertainVector3[Acceleration]: ...
    @overload
    def __rmul__(
        self: _UncertainVector3Operators[TemperatureGradient],
        other: Uncertain[Area] | Area,
    ) -> UncertainVector3[LengthTemperature]: ...
    @overload
    def __rmul__(
        self: _UncertainVector3Operators[TemperatureGradient],
        other: Uncertain[HeatCapacity] | HeatCapacity,
    ) -> UncertainVector3[Force]: ...
    @overload
    def __rmul__(
        self: _UncertainVector3Operators[TemperatureGradient],
        other: Uncertain[Length] | Length,
    ) -> UncertainVector3[TemperatureDelta]: ...
    @overload
    def __rmul__(
        self: _UncertainVector3Operators[TemperatureGradient],
        other: Uncertain[Proportion] | Proportion,
    ) -> UncertainVector3[TemperatureGradient]: ...
    @overload
    def __rmul__(
        self: _UncertainVector3Operators[TemperatureGradient],
        other: Uncertain[SpecificHeatCapacity] | SpecificHeatCapacity,
    ) -> UncertainVector3[Acceleration]: ...
    @overload
    def __rmul__(
        self: _UncertainVector3Operators[TemperatureGradient],
        other: Uncertain[ThermalConductivity] | ThermalConductivity,
    ) -> UncertainVector3[HeatFlux]: ...
    @overload
    def __rmul__(
        self: _UncertainVector3Operators[TemperatureGradient],
        other: Uncertain[Velocity] | Velocity,
    ) -> UncertainVector3[HeatingRate]: ...
    @overload
    def __rmul__(
        self: _UncertainVector3Operators[Torque],
        other: Uncertain[AngularDisplacement] | AngularDisplacement,
    ) -> UncertainVector3[Energy]: ...
    @overload
    def __rmul__(
        self: _UncertainVector3Operators[Torque],
        other: Uncertain[AngularVelocity] | AngularVelocity,
    ) -> UncertainVector3[Power]: ...
    @overload
    def __rmul__(
        self: _UncertainVector3Operators[Torque],
        other: Uncertain[Proportion] | Proportion,
    ) -> UncertainVector3[Torque]: ...
    @overload
    def __rmul__(
        self: _UncertainVector3Operators[Torque], other: Uncertain[Time] | Time
    ) -> UncertainVector3[AngularMomentum]: ...
    @overload
    def __rmul__(
        self: _UncertainVector3Operators[Velocity],
        other: Uncertain[Acceleration] | Acceleration,
    ) -> UncertainVector3[SpecificPower]: ...
    @overload
    def __rmul__(
        self: _UncertainVector3Operators[Velocity],
        other: Uncertain[AngularVelocity] | AngularVelocity,
    ) -> UncertainVector3[Acceleration]: ...
    @overload
    def __rmul__(
        self: _UncertainVector3Operators[Velocity], other: Uncertain[Area] | Area
    ) -> UncertainVector3[VolumetricFlowRate]: ...
    @overload
    def __rmul__(
        self: _UncertainVector3Operators[Velocity],
        other: Uncertain[DynamicViscosity] | DynamicViscosity,
    ) -> UncertainVector3[SurfaceTension]: ...
    @overload
    def __rmul__(
        self: _UncertainVector3Operators[Velocity],
        other: Uncertain[EnergyDensity] | EnergyDensity,
    ) -> UncertainVector3[HeatFlux]: ...
    @overload
    def __rmul__(
        self: _UncertainVector3Operators[Velocity], other: Uncertain[Force] | Force
    ) -> UncertainVector3[Power]: ...
    @overload
    def __rmul__(
        self: _UncertainVector3Operators[Velocity],
        other: Uncertain[Frequency] | Frequency,
    ) -> UncertainVector3[Acceleration]: ...
    @overload
    def __rmul__(
        self: _UncertainVector3Operators[Velocity],
        other: Uncertain[FrequencySquared] | FrequencySquared,
    ) -> UncertainVector3[Jerk]: ...
    @overload
    def __rmul__(
        self: _UncertainVector3Operators[Velocity], other: Uncertain[Impulse] | Impulse
    ) -> UncertainVector3[Energy]: ...
    @overload
    def __rmul__(
        self: _UncertainVector3Operators[Velocity],
        other: Uncertain[Inductance] | Inductance,
    ) -> UncertainVector3[ElectricalResistivity]: ...
    @overload
    def __rmul__(
        self: _UncertainVector3Operators[Velocity], other: Uncertain[Length] | Length
    ) -> UncertainVector3[KinematicViscosity]: ...
    @overload
    def __rmul__(
        self: _UncertainVector3Operators[Velocity],
        other: Uncertain[LinearChargeDensity] | LinearChargeDensity,
    ) -> UncertainVector3[Current]: ...
    @overload
    def __rmul__(
        self: _UncertainVector3Operators[Velocity],
        other: Uncertain[MagneticFluxDensity] | MagneticFluxDensity,
    ) -> UncertainVector3[ElectricFieldStrength]: ...
    @overload
    def __rmul__(
        self: _UncertainVector3Operators[Velocity], other: Uncertain[Mass] | Mass
    ) -> UncertainVector3[Momentum]: ...
    @overload
    def __rmul__(
        self: _UncertainVector3Operators[Velocity],
        other: Uncertain[MassFlowRate] | MassFlowRate,
    ) -> UncertainVector3[Force]: ...
    @overload
    def __rmul__(
        self: _UncertainVector3Operators[Velocity],
        other: Uncertain[Momentum] | Momentum,
    ) -> UncertainVector3[Energy]: ...
    @overload
    def __rmul__(
        self: _UncertainVector3Operators[Velocity],
        other: Uncertain[Permeability] | Permeability,
    ) -> UncertainVector3[Resistance]: ...
    @overload
    def __rmul__(
        self: _UncertainVector3Operators[Velocity],
        other: Uncertain[Permittivity] | Permittivity,
    ) -> UncertainVector3[Conductance]: ...
    @overload
    def __rmul__(
        self: _UncertainVector3Operators[Velocity],
        other: Uncertain[Pressure] | Pressure,
    ) -> UncertainVector3[HeatFlux]: ...
    @overload
    def __rmul__(
        self: _UncertainVector3Operators[Velocity],
        other: Uncertain[Proportion] | Proportion,
    ) -> UncertainVector3[Velocity]: ...
    @overload
    def __rmul__(
        self: _UncertainVector3Operators[Velocity],
        other: Uncertain[SurfaceChargeDensity] | SurfaceChargeDensity,
    ) -> UncertainVector3[MagneticFieldStrength]: ...
    @overload
    def __rmul__(
        self: _UncertainVector3Operators[Velocity],
        other: Uncertain[TemperatureGradient] | TemperatureGradient,
    ) -> UncertainVector3[HeatingRate]: ...
    @overload
    def __rmul__(
        self: _UncertainVector3Operators[Velocity], other: Uncertain[Time] | Time
    ) -> UncertainVector3[Length]: ...
    @overload
    def __rmul__(
        self: _UncertainVector3Operators[Velocity],
        other: Uncertain[Velocity] | Velocity,
    ) -> UncertainVector3[VelocitySquared]: ...
    @overload
    def __rmul__(
        self: _UncertainVector3Operators[Velocity],
        other: Uncertain[VolumeChargeDensity] | VolumeChargeDensity,
    ) -> UncertainVector3[CurrentDensity]: ...
    @overload
    def __rmul__(
        self: _UncertainVector3Operators[Voltage],
        other: Uncertain[Capacitance] | Capacitance,
    ) -> UncertainVector3[Charge]: ...
    @overload
    def __rmul__(
        self: _UncertainVector3Operators[Voltage], other: Uncertain[Charge] | Charge
    ) -> UncertainVector3[Energy]: ...
    @overload
    def __rmul__(
        self: _UncertainVector3Operators[Voltage],
        other: Uncertain[Conductance] | Conductance,
    ) -> UncertainVector3[Current]: ...
    @overload
    def __rmul__(
        self: _UncertainVector3Operators[Voltage], other: Uncertain[Current] | Current
    ) -> UncertainVector3[Power]: ...
    @overload
    def __rmul__(
        self: _UncertainVector3Operators[Voltage],
        other: Uncertain[CurrentDensity] | CurrentDensity,
    ) -> UncertainVector3[HeatFlux]: ...
    @overload
    def __rmul__(
        self: _UncertainVector3Operators[Voltage],
        other: Uncertain[ElectricalConductivity] | ElectricalConductivity,
    ) -> UncertainVector3[MagneticFieldStrength]: ...
    @overload
    def __rmul__(
        self: _UncertainVector3Operators[Voltage],
        other: Uncertain[LinearChargeDensity] | LinearChargeDensity,
    ) -> UncertainVector3[Force]: ...
    @overload
    def __rmul__(
        self: _UncertainVector3Operators[Voltage],
        other: Uncertain[MolarCharge] | MolarCharge,
    ) -> UncertainVector3[MolarEnergy]: ...
    @overload
    def __rmul__(
        self: _UncertainVector3Operators[Voltage],
        other: Uncertain[Permittivity] | Permittivity,
    ) -> UncertainVector3[LinearChargeDensity]: ...
    @overload
    def __rmul__(
        self: _UncertainVector3Operators[Voltage],
        other: Uncertain[Proportion] | Proportion,
    ) -> UncertainVector3[Voltage]: ...
    @overload
    def __rmul__(
        self: _UncertainVector3Operators[Voltage],
        other: Uncertain[SpecificCurrent] | SpecificCurrent,
    ) -> UncertainVector3[SpecificPower]: ...
    @overload
    def __rmul__(
        self: _UncertainVector3Operators[Voltage],
        other: Uncertain[SurfaceChargeDensity] | SurfaceChargeDensity,
    ) -> UncertainVector3[SurfaceTension]: ...
    @overload
    def __rmul__(
        self: _UncertainVector3Operators[Voltage], other: Uncertain[Time] | Time
    ) -> UncertainVector3[MagneticFlux]: ...
    @overload
    def __rmul__(
        self: _UncertainVector3Operators[Voltage], other: Uncertain[Voltage] | Voltage
    ) -> UncertainVector3[VoltageSquared]: ...
    @overload
    def __rmul__(self, other: Numeric | Proportion) -> Self: ...
    def __rmul__(self, other: Any) -> Any:
        return self._operate("__rmul__", other)

    @overload
    def __truediv__(
        self: _UncertainVector3Operators[Acceleration],
        other: Uncertain[Acceleration] | Acceleration,
    ) -> UncertainVector3[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainVector3Operators[Acceleration],
        other: Uncertain[AngularAcceleration] | AngularAcceleration,
    ) -> UncertainVector3[Length]: ...
    @overload
    def __truediv__(
        self: _UncertainVector3Operators[Acceleration],
        other: Uncertain[AngularVelocity] | AngularVelocity,
    ) -> UncertainVector3[Velocity]: ...
    @overload
    def __truediv__(
        self: _UncertainVector3Operators[Acceleration],
        other: Uncertain[AngularVelocitySquared] | AngularVelocitySquared,
    ) -> UncertainVector3[Length]: ...
    @overload
    def __truediv__(
        self: _UncertainVector3Operators[Acceleration],
        other: Uncertain[ElectricFieldStrength] | ElectricFieldStrength,
    ) -> UncertainVector3[SpecificCharge]: ...
    @overload
    def __truediv__(
        self: _UncertainVector3Operators[Acceleration],
        other: Uncertain[Frequency] | Frequency,
    ) -> UncertainVector3[Velocity]: ...
    @overload
    def __truediv__(
        self: _UncertainVector3Operators[Acceleration],
        other: Uncertain[FrequencyDrift] | FrequencyDrift,
    ) -> UncertainVector3[Length]: ...
    @overload
    def __truediv__(
        self: _UncertainVector3Operators[Acceleration],
        other: Uncertain[FrequencySquared] | FrequencySquared,
    ) -> UncertainVector3[Length]: ...
    @overload
    def __truediv__(
        self: _UncertainVector3Operators[Acceleration],
        other: Uncertain[Impulse] | Impulse,
    ) -> UncertainVector3[SpecificActivity]: ...
    @overload
    def __truediv__(
        self: _UncertainVector3Operators[Acceleration], other: Uncertain[Jerk] | Jerk
    ) -> UncertainVector3[Time]: ...
    @overload
    def __truediv__(
        self: _UncertainVector3Operators[Acceleration],
        other: Uncertain[Length] | Length,
    ) -> UncertainVector3[FrequencySquared]: ...
    @overload
    def __truediv__(
        self: _UncertainVector3Operators[Acceleration],
        other: Uncertain[Momentum] | Momentum,
    ) -> UncertainVector3[SpecificActivity]: ...
    @overload
    def __truediv__(
        self: _UncertainVector3Operators[Acceleration],
        other: Uncertain[Proportion] | Proportion,
    ) -> UncertainVector3[Acceleration]: ...
    @overload
    def __truediv__(
        self: _UncertainVector3Operators[Acceleration], other: Uncertain[Snap] | Snap
    ) -> UncertainVector3[TimeSquared]: ...
    @overload
    def __truediv__(
        self: _UncertainVector3Operators[Acceleration],
        other: Uncertain[SpecificCharge] | SpecificCharge,
    ) -> UncertainVector3[ElectricFieldStrength]: ...
    @overload
    def __truediv__(
        self: _UncertainVector3Operators[Acceleration],
        other: Uncertain[SpecificHeatCapacity] | SpecificHeatCapacity,
    ) -> UncertainVector3[TemperatureGradient]: ...
    @overload
    def __truediv__(
        self: _UncertainVector3Operators[Acceleration],
        other: Uncertain[SurfaceActivity] | SurfaceActivity,
    ) -> UncertainVector3[VolumetricFlowRate]: ...
    @overload
    def __truediv__(
        self: _UncertainVector3Operators[Acceleration],
        other: Uncertain[TemperatureGradient] | TemperatureGradient,
    ) -> UncertainVector3[SpecificHeatCapacity]: ...
    @overload
    def __truediv__(
        self: _UncertainVector3Operators[Acceleration], other: Uncertain[Time] | Time
    ) -> UncertainVector3[Jerk]: ...
    @overload
    def __truediv__(
        self: _UncertainVector3Operators[Acceleration],
        other: Uncertain[TimeSquared] | TimeSquared,
    ) -> UncertainVector3[Snap]: ...
    @overload
    def __truediv__(
        self: _UncertainVector3Operators[Acceleration],
        other: Uncertain[Velocity] | Velocity,
    ) -> UncertainVector3[Frequency]: ...
    @overload
    def __truediv__(
        self: _UncertainVector3Operators[Acceleration],
        other: Uncertain[VolumetricFlowRate] | VolumetricFlowRate,
    ) -> UncertainVector3[SurfaceActivity]: ...
    @overload
    def __truediv__(
        self: _UncertainVector3Operators[AngularAcceleration],
        other: Uncertain[AngularAcceleration] | AngularAcceleration,
    ) -> UncertainVector3[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainVector3Operators[AngularAcceleration],
        other: Uncertain[AngularDisplacement] | AngularDisplacement,
    ) -> UncertainVector3[FrequencySquared]: ...
    @overload
    def __truediv__(
        self: _UncertainVector3Operators[AngularAcceleration],
        other: Uncertain[AngularJerk] | AngularJerk,
    ) -> UncertainVector3[Time]: ...
    @overload
    def __truediv__(
        self: _UncertainVector3Operators[AngularAcceleration],
        other: Uncertain[AngularVelocity] | AngularVelocity,
    ) -> UncertainVector3[Frequency]: ...
    @overload
    def __truediv__(
        self: _UncertainVector3Operators[AngularAcceleration],
        other: Uncertain[Frequency] | Frequency,
    ) -> UncertainVector3[AngularVelocity]: ...
    @overload
    def __truediv__(
        self: _UncertainVector3Operators[AngularAcceleration],
        other: Uncertain[FrequencySquared] | FrequencySquared,
    ) -> UncertainVector3[AngularDisplacement]: ...
    @overload
    def __truediv__(
        self: _UncertainVector3Operators[AngularAcceleration],
        other: Uncertain[Proportion] | Proportion,
    ) -> UncertainVector3[AngularAcceleration]: ...
    @overload
    def __truediv__(
        self: _UncertainVector3Operators[AngularAcceleration],
        other: Uncertain[Time] | Time,
    ) -> UncertainVector3[AngularJerk]: ...
    @overload
    def __truediv__(
        self: _UncertainVector3Operators[AngularMomentum],
        other: Uncertain[AngularMomentum] | AngularMomentum,
    ) -> UncertainVector3[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainVector3Operators[AngularMomentum],
        other: Uncertain[AngularVelocity] | AngularVelocity,
    ) -> UncertainVector3[MomentOfInertia]: ...
    @overload
    def __truediv__(
        self: _UncertainVector3Operators[AngularMomentum],
        other: Uncertain[MomentOfInertia] | MomentOfInertia,
    ) -> UncertainVector3[AngularVelocity]: ...
    @overload
    def __truediv__(
        self: _UncertainVector3Operators[AngularMomentum],
        other: Uncertain[Proportion] | Proportion,
    ) -> UncertainVector3[AngularMomentum]: ...
    @overload
    def __truediv__(
        self: _UncertainVector3Operators[AngularMomentum], other: Uncertain[Time] | Time
    ) -> UncertainVector3[Torque]: ...
    @overload
    def __truediv__(
        self: _UncertainVector3Operators[AngularMomentum],
        other: Uncertain[Torque] | Torque,
    ) -> UncertainVector3[Time]: ...
    @overload
    def __truediv__(
        self: _UncertainVector3Operators[AngularVelocity],
        other: Uncertain[AngularAcceleration] | AngularAcceleration,
    ) -> UncertainVector3[Time]: ...
    @overload
    def __truediv__(
        self: _UncertainVector3Operators[AngularVelocity],
        other: Uncertain[AngularDisplacement] | AngularDisplacement,
    ) -> UncertainVector3[Frequency]: ...
    @overload
    def __truediv__(
        self: _UncertainVector3Operators[AngularVelocity],
        other: Uncertain[AngularJerk] | AngularJerk,
    ) -> UncertainVector3[TimeSquared]: ...
    @overload
    def __truediv__(
        self: _UncertainVector3Operators[AngularVelocity],
        other: Uncertain[AngularVelocity] | AngularVelocity,
    ) -> UncertainVector3[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainVector3Operators[AngularVelocity],
        other: Uncertain[Frequency] | Frequency,
    ) -> UncertainVector3[AngularDisplacement]: ...
    @overload
    def __truediv__(
        self: _UncertainVector3Operators[AngularVelocity],
        other: Uncertain[Proportion] | Proportion,
    ) -> UncertainVector3[AngularVelocity]: ...
    @overload
    def __truediv__(
        self: _UncertainVector3Operators[AngularVelocity], other: Uncertain[Time] | Time
    ) -> UncertainVector3[AngularAcceleration]: ...
    @overload
    def __truediv__(
        self: _UncertainVector3Operators[AngularVelocity],
        other: Uncertain[TimeSquared] | TimeSquared,
    ) -> UncertainVector3[AngularJerk]: ...
    @overload
    def __truediv__(
        self: _UncertainVector3Operators[Current], other: Uncertain[Area] | Area
    ) -> UncertainVector3[CurrentDensity]: ...
    @overload
    def __truediv__(
        self: _UncertainVector3Operators[Current], other: Uncertain[Charge] | Charge
    ) -> UncertainVector3[Frequency]: ...
    @overload
    def __truediv__(
        self: _UncertainVector3Operators[Current],
        other: Uncertain[Conductance] | Conductance,
    ) -> UncertainVector3[Voltage]: ...
    @overload
    def __truediv__(
        self: _UncertainVector3Operators[Current], other: Uncertain[Current] | Current
    ) -> UncertainVector3[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainVector3Operators[Current],
        other: Uncertain[CurrentDensity] | CurrentDensity,
    ) -> UncertainVector3[Area]: ...
    @overload
    def __truediv__(
        self: _UncertainVector3Operators[Current],
        other: Uncertain[Frequency] | Frequency,
    ) -> UncertainVector3[Charge]: ...
    @overload
    def __truediv__(
        self: _UncertainVector3Operators[Current],
        other: Uncertain[KinematicViscosity] | KinematicViscosity,
    ) -> UncertainVector3[SurfaceChargeDensity]: ...
    @overload
    def __truediv__(
        self: _UncertainVector3Operators[Current], other: Uncertain[Length] | Length
    ) -> UncertainVector3[MagneticFieldStrength]: ...
    @overload
    def __truediv__(
        self: _UncertainVector3Operators[Current],
        other: Uncertain[LinearChargeDensity] | LinearChargeDensity,
    ) -> UncertainVector3[Velocity]: ...
    @overload
    def __truediv__(
        self: _UncertainVector3Operators[Current],
        other: Uncertain[MagneticFieldStrength] | MagneticFieldStrength,
    ) -> UncertainVector3[Length]: ...
    @overload
    def __truediv__(
        self: _UncertainVector3Operators[Current], other: Uncertain[Mass] | Mass
    ) -> UncertainVector3[SpecificCurrent]: ...
    @overload
    def __truediv__(
        self: _UncertainVector3Operators[Current],
        other: Uncertain[MassFlowRate] | MassFlowRate,
    ) -> UncertainVector3[SpecificCharge]: ...
    @overload
    def __truediv__(
        self: _UncertainVector3Operators[Current],
        other: Uncertain[MolarCharge] | MolarCharge,
    ) -> UncertainVector3[MolarFlowRate]: ...
    @overload
    def __truediv__(
        self: _UncertainVector3Operators[Current],
        other: Uncertain[MolarFlowRate] | MolarFlowRate,
    ) -> UncertainVector3[MolarCharge]: ...
    @overload
    def __truediv__(
        self: _UncertainVector3Operators[Current],
        other: Uncertain[Proportion] | Proportion,
    ) -> UncertainVector3[Current]: ...
    @overload
    def __truediv__(
        self: _UncertainVector3Operators[Current],
        other: Uncertain[SpecificCharge] | SpecificCharge,
    ) -> UncertainVector3[MassFlowRate]: ...
    @overload
    def __truediv__(
        self: _UncertainVector3Operators[Current],
        other: Uncertain[SpecificCurrent] | SpecificCurrent,
    ) -> UncertainVector3[Mass]: ...
    @overload
    def __truediv__(
        self: _UncertainVector3Operators[Current],
        other: Uncertain[SurfaceChargeDensity] | SurfaceChargeDensity,
    ) -> UncertainVector3[KinematicViscosity]: ...
    @overload
    def __truediv__(
        self: _UncertainVector3Operators[Current], other: Uncertain[Velocity] | Velocity
    ) -> UncertainVector3[LinearChargeDensity]: ...
    @overload
    def __truediv__(
        self: _UncertainVector3Operators[Current], other: Uncertain[Voltage] | Voltage
    ) -> UncertainVector3[Conductance]: ...
    @overload
    def __truediv__(
        self: _UncertainVector3Operators[Current],
        other: Uncertain[VolumeChargeDensity] | VolumeChargeDensity,
    ) -> UncertainVector3[VolumetricFlowRate]: ...
    @overload
    def __truediv__(
        self: _UncertainVector3Operators[Current],
        other: Uncertain[VolumetricFlowRate] | VolumetricFlowRate,
    ) -> UncertainVector3[VolumeChargeDensity]: ...
    @overload
    def __truediv__(
        self: _UncertainVector3Operators[CurrentDensity],
        other: Uncertain[Charge] | Charge,
    ) -> UncertainVector3[SurfaceActivity]: ...
    @overload
    def __truediv__(
        self: _UncertainVector3Operators[CurrentDensity],
        other: Uncertain[Current] | Current,
    ) -> UncertainVector3[ReciprocalArea]: ...
    @overload
    def __truediv__(
        self: _UncertainVector3Operators[CurrentDensity],
        other: Uncertain[CurrentDensity] | CurrentDensity,
    ) -> UncertainVector3[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainVector3Operators[CurrentDensity],
        other: Uncertain[ElectricFieldStrength] | ElectricFieldStrength,
    ) -> UncertainVector3[ElectricalConductivity]: ...
    @overload
    def __truediv__(
        self: _UncertainVector3Operators[CurrentDensity],
        other: Uncertain[ElectricalConductivity] | ElectricalConductivity,
    ) -> UncertainVector3[ElectricFieldStrength]: ...
    @overload
    def __truediv__(
        self: _UncertainVector3Operators[CurrentDensity],
        other: Uncertain[Frequency] | Frequency,
    ) -> UncertainVector3[SurfaceChargeDensity]: ...
    @overload
    def __truediv__(
        self: _UncertainVector3Operators[CurrentDensity],
        other: Uncertain[Proportion] | Proportion,
    ) -> UncertainVector3[CurrentDensity]: ...
    @overload
    def __truediv__(
        self: _UncertainVector3Operators[CurrentDensity],
        other: Uncertain[ReciprocalArea] | ReciprocalArea,
    ) -> UncertainVector3[Current]: ...
    @overload
    def __truediv__(
        self: _UncertainVector3Operators[CurrentDensity],
        other: Uncertain[SurfaceActivity] | SurfaceActivity,
    ) -> UncertainVector3[Charge]: ...
    @overload
    def __truediv__(
        self: _UncertainVector3Operators[CurrentDensity],
        other: Uncertain[SurfaceChargeDensity] | SurfaceChargeDensity,
    ) -> UncertainVector3[Frequency]: ...
    @overload
    def __truediv__(
        self: _UncertainVector3Operators[CurrentDensity],
        other: Uncertain[Velocity] | Velocity,
    ) -> UncertainVector3[VolumeChargeDensity]: ...
    @overload
    def __truediv__(
        self: _UncertainVector3Operators[CurrentDensity],
        other: Uncertain[VolumeChargeDensity] | VolumeChargeDensity,
    ) -> UncertainVector3[Velocity]: ...
    @overload
    def __truediv__(
        self: _UncertainVector3Operators[ElectricFieldStrength],
        other: Uncertain[Current] | Current,
    ) -> UncertainVector3[ResistancePerLength]: ...
    @overload
    def __truediv__(
        self: _UncertainVector3Operators[ElectricFieldStrength],
        other: Uncertain[CurrentDensity] | CurrentDensity,
    ) -> UncertainVector3[ElectricalResistivity]: ...
    @overload
    def __truediv__(
        self: _UncertainVector3Operators[ElectricFieldStrength],
        other: Uncertain[ElectricFieldStrength] | ElectricFieldStrength,
    ) -> UncertainVector3[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainVector3Operators[ElectricFieldStrength],
        other: Uncertain[ElectricalResistivity] | ElectricalResistivity,
    ) -> UncertainVector3[CurrentDensity]: ...
    @overload
    def __truediv__(
        self: _UncertainVector3Operators[ElectricFieldStrength],
        other: Uncertain[MagneticFieldStrength] | MagneticFieldStrength,
    ) -> UncertainVector3[Resistance]: ...
    @overload
    def __truediv__(
        self: _UncertainVector3Operators[ElectricFieldStrength],
        other: Uncertain[MagneticFluxDensity] | MagneticFluxDensity,
    ) -> UncertainVector3[Velocity]: ...
    @overload
    def __truediv__(
        self: _UncertainVector3Operators[ElectricFieldStrength],
        other: Uncertain[Proportion] | Proportion,
    ) -> UncertainVector3[ElectricFieldStrength]: ...
    @overload
    def __truediv__(
        self: _UncertainVector3Operators[ElectricFieldStrength],
        other: Uncertain[Resistance] | Resistance,
    ) -> UncertainVector3[MagneticFieldStrength]: ...
    @overload
    def __truediv__(
        self: _UncertainVector3Operators[ElectricFieldStrength],
        other: Uncertain[ResistancePerLength] | ResistancePerLength,
    ) -> UncertainVector3[Current]: ...
    @overload
    def __truediv__(
        self: _UncertainVector3Operators[ElectricFieldStrength],
        other: Uncertain[Velocity] | Velocity,
    ) -> UncertainVector3[MagneticFluxDensity]: ...
    @overload
    def __truediv__(
        self: _UncertainVector3Operators[ElectricFluxDensity],
        other: Uncertain[ElectricFieldStrength] | ElectricFieldStrength,
    ) -> UncertainVector3[Permittivity]: ...
    @overload
    def __truediv__(
        self: _UncertainVector3Operators[ElectricFluxDensity],
        other: Uncertain[ElectricFluxDensity] | ElectricFluxDensity,
    ) -> UncertainVector3[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainVector3Operators[ElectricFluxDensity],
        other: Uncertain[Permittivity] | Permittivity,
    ) -> UncertainVector3[ElectricFieldStrength]: ...
    @overload
    def __truediv__(
        self: _UncertainVector3Operators[ElectricFluxDensity],
        other: Uncertain[Proportion] | Proportion,
    ) -> UncertainVector3[ElectricFluxDensity]: ...
    @overload
    def __truediv__(
        self: _UncertainVector3Operators[FirstMomentOfMass],
        other: Uncertain[FirstMomentOfMass] | FirstMomentOfMass,
    ) -> UncertainVector3[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainVector3Operators[FirstMomentOfMass],
        other: Uncertain[Force] | Force,
    ) -> UncertainVector3[TimeSquared]: ...
    @overload
    def __truediv__(
        self: _UncertainVector3Operators[FirstMomentOfMass],
        other: Uncertain[Impulse] | Impulse,
    ) -> UncertainVector3[Time]: ...
    @overload
    def __truediv__(
        self: _UncertainVector3Operators[FirstMomentOfMass],
        other: Uncertain[Length] | Length,
    ) -> UncertainVector3[Mass]: ...
    @overload
    def __truediv__(
        self: _UncertainVector3Operators[FirstMomentOfMass],
        other: Uncertain[Mass] | Mass,
    ) -> UncertainVector3[Length]: ...
    @overload
    def __truediv__(
        self: _UncertainVector3Operators[FirstMomentOfMass],
        other: Uncertain[Momentum] | Momentum,
    ) -> UncertainVector3[Time]: ...
    @overload
    def __truediv__(
        self: _UncertainVector3Operators[FirstMomentOfMass],
        other: Uncertain[Proportion] | Proportion,
    ) -> UncertainVector3[FirstMomentOfMass]: ...
    @overload
    def __truediv__(
        self: _UncertainVector3Operators[FirstMomentOfMass],
        other: Uncertain[TimeSquared] | TimeSquared,
    ) -> UncertainVector3[Force]: ...
    @overload
    def __truediv__(
        self: _UncertainVector3Operators[Force],
        other: Uncertain[Acceleration] | Acceleration,
    ) -> UncertainVector3[Mass]: ...
    @overload
    def __truediv__(
        self: _UncertainVector3Operators[Force],
        other: Uncertain[AngularVelocity] | AngularVelocity,
    ) -> UncertainVector3[Momentum]: ...
    @overload
    def __truediv__(
        self: _UncertainVector3Operators[Force], other: Uncertain[Area] | Area
    ) -> UncertainVector3[Pressure]: ...
    @overload
    def __truediv__(
        self: _UncertainVector3Operators[Force], other: Uncertain[Charge] | Charge
    ) -> UncertainVector3[ElectricFieldStrength]: ...
    @overload
    def __truediv__(
        self: _UncertainVector3Operators[Force],
        other: Uncertain[CurrentSquared] | CurrentSquared,
    ) -> UncertainVector3[Permeability]: ...
    @overload
    def __truediv__(
        self: _UncertainVector3Operators[Force],
        other: Uncertain[DynamicViscosity] | DynamicViscosity,
    ) -> UncertainVector3[KinematicViscosity]: ...
    @overload
    def __truediv__(
        self: _UncertainVector3Operators[Force],
        other: Uncertain[ElectricFieldStrength] | ElectricFieldStrength,
    ) -> UncertainVector3[Charge]: ...
    @overload
    def __truediv__(
        self: _UncertainVector3Operators[Force],
        other: Uncertain[EnergyDensity] | EnergyDensity,
    ) -> UncertainVector3[Area]: ...
    @overload
    def __truediv__(
        self: _UncertainVector3Operators[Force],
        other: Uncertain[FirstMomentOfMass] | FirstMomentOfMass,
    ) -> UncertainVector3[FrequencySquared]: ...
    @overload
    def __truediv__(
        self: _UncertainVector3Operators[Force], other: Uncertain[Force] | Force
    ) -> UncertainVector3[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainVector3Operators[Force], other: Uncertain[Frequency] | Frequency
    ) -> UncertainVector3[Impulse]: ...
    @overload
    def __truediv__(
        self: _UncertainVector3Operators[Force],
        other: Uncertain[FrequencySquared] | FrequencySquared,
    ) -> UncertainVector3[FirstMomentOfMass]: ...
    @overload
    def __truediv__(
        self: _UncertainVector3Operators[Force],
        other: Uncertain[HeatCapacity] | HeatCapacity,
    ) -> UncertainVector3[TemperatureGradient]: ...
    @overload
    def __truediv__(
        self: _UncertainVector3Operators[Force], other: Uncertain[Impulse] | Impulse
    ) -> UncertainVector3[Frequency]: ...
    @overload
    def __truediv__(
        self: _UncertainVector3Operators[Force],
        other: Uncertain[KinematicViscosity] | KinematicViscosity,
    ) -> UncertainVector3[DynamicViscosity]: ...
    @overload
    def __truediv__(
        self: _UncertainVector3Operators[Force], other: Uncertain[Length] | Length
    ) -> UncertainVector3[SurfaceTension]: ...
    @overload
    def __truediv__(
        self: _UncertainVector3Operators[Force],
        other: Uncertain[LinearChargeDensity] | LinearChargeDensity,
    ) -> UncertainVector3[Voltage]: ...
    @overload
    def __truediv__(
        self: _UncertainVector3Operators[Force],
        other: Uncertain[MagneticFieldStrength] | MagneticFieldStrength,
    ) -> UncertainVector3[MagneticFlux]: ...
    @overload
    def __truediv__(
        self: _UncertainVector3Operators[Force],
        other: Uncertain[MagneticFlux] | MagneticFlux,
    ) -> UncertainVector3[MagneticFieldStrength]: ...
    @overload
    def __truediv__(
        self: _UncertainVector3Operators[Force], other: Uncertain[Mass] | Mass
    ) -> UncertainVector3[Acceleration]: ...
    @overload
    def __truediv__(
        self: _UncertainVector3Operators[Force],
        other: Uncertain[MassFlowRate] | MassFlowRate,
    ) -> UncertainVector3[Velocity]: ...
    @overload
    def __truediv__(
        self: _UncertainVector3Operators[Force], other: Uncertain[Momentum] | Momentum
    ) -> UncertainVector3[Frequency]: ...
    @overload
    def __truediv__(
        self: _UncertainVector3Operators[Force],
        other: Uncertain[Permeability] | Permeability,
    ) -> UncertainVector3[CurrentSquared]: ...
    @overload
    def __truediv__(
        self: _UncertainVector3Operators[Force],
        other: Uncertain[Permittivity] | Permittivity,
    ) -> UncertainVector3[VoltageSquared]: ...
    @overload
    def __truediv__(
        self: _UncertainVector3Operators[Force], other: Uncertain[Pressure] | Pressure
    ) -> UncertainVector3[Area]: ...
    @overload
    def __truediv__(
        self: _UncertainVector3Operators[Force],
        other: Uncertain[Proportion] | Proportion,
    ) -> UncertainVector3[Force]: ...
    @overload
    def __truediv__(
        self: _UncertainVector3Operators[Force],
        other: Uncertain[SurfaceTension] | SurfaceTension,
    ) -> UncertainVector3[Length]: ...
    @overload
    def __truediv__(
        self: _UncertainVector3Operators[Force],
        other: Uncertain[TemperatureGradient] | TemperatureGradient,
    ) -> UncertainVector3[HeatCapacity]: ...
    @overload
    def __truediv__(
        self: _UncertainVector3Operators[Force], other: Uncertain[Velocity] | Velocity
    ) -> UncertainVector3[MassFlowRate]: ...
    @overload
    def __truediv__(
        self: _UncertainVector3Operators[Force], other: Uncertain[Voltage] | Voltage
    ) -> UncertainVector3[LinearChargeDensity]: ...
    @overload
    def __truediv__(
        self: _UncertainVector3Operators[Force],
        other: Uncertain[VoltageSquared] | VoltageSquared,
    ) -> UncertainVector3[Permittivity]: ...
    @overload
    def __truediv__(
        self: _UncertainVector3Operators[Impulse], other: Uncertain[Area] | Area
    ) -> UncertainVector3[DynamicViscosity]: ...
    @overload
    def __truediv__(
        self: _UncertainVector3Operators[Impulse],
        other: Uncertain[DynamicViscosity] | DynamicViscosity,
    ) -> UncertainVector3[Area]: ...
    @overload
    def __truediv__(
        self: _UncertainVector3Operators[Impulse],
        other: Uncertain[FirstMomentOfMass] | FirstMomentOfMass,
    ) -> UncertainVector3[Frequency]: ...
    @overload
    def __truediv__(
        self: _UncertainVector3Operators[Impulse], other: Uncertain[Force] | Force
    ) -> UncertainVector3[Time]: ...
    @overload
    def __truediv__(
        self: _UncertainVector3Operators[Impulse],
        other: Uncertain[Frequency] | Frequency,
    ) -> UncertainVector3[FirstMomentOfMass]: ...
    @overload
    def __truediv__(
        self: _UncertainVector3Operators[Impulse], other: Uncertain[Impulse] | Impulse
    ) -> UncertainVector3[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainVector3Operators[Impulse], other: Uncertain[Length] | Length
    ) -> UncertainVector3[MassFlowRate]: ...
    @overload
    def __truediv__(
        self: _UncertainVector3Operators[Impulse],
        other: Uncertain[LinearChargeDensity] | LinearChargeDensity,
    ) -> UncertainVector3[MagneticFlux]: ...
    @overload
    def __truediv__(
        self: _UncertainVector3Operators[Impulse],
        other: Uncertain[MagneticFlux] | MagneticFlux,
    ) -> UncertainVector3[LinearChargeDensity]: ...
    @overload
    def __truediv__(
        self: _UncertainVector3Operators[Impulse], other: Uncertain[Mass] | Mass
    ) -> UncertainVector3[Velocity]: ...
    @overload
    def __truediv__(
        self: _UncertainVector3Operators[Impulse],
        other: Uncertain[MassFlowRate] | MassFlowRate,
    ) -> UncertainVector3[Length]: ...
    @overload
    def __truediv__(
        self: _UncertainVector3Operators[Impulse], other: Uncertain[Momentum] | Momentum
    ) -> UncertainVector3[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainVector3Operators[Impulse],
        other: Uncertain[Proportion] | Proportion,
    ) -> UncertainVector3[Impulse]: ...
    @overload
    def __truediv__(
        self: _UncertainVector3Operators[Impulse], other: Uncertain[Time] | Time
    ) -> UncertainVector3[Force]: ...
    @overload
    def __truediv__(
        self: _UncertainVector3Operators[Impulse], other: Uncertain[Velocity] | Velocity
    ) -> UncertainVector3[Mass]: ...
    @overload
    def __truediv__(
        self: _UncertainVector3Operators[Jerk],
        other: Uncertain[Acceleration] | Acceleration,
    ) -> UncertainVector3[Frequency]: ...
    @overload
    def __truediv__(
        self: _UncertainVector3Operators[Jerk],
        other: Uncertain[AngularJerk] | AngularJerk,
    ) -> UncertainVector3[Length]: ...
    @overload
    def __truediv__(
        self: _UncertainVector3Operators[Jerk],
        other: Uncertain[ElectricFieldStrength] | ElectricFieldStrength,
    ) -> UncertainVector3[SpecificCurrent]: ...
    @overload
    def __truediv__(
        self: _UncertainVector3Operators[Jerk], other: Uncertain[Force] | Force
    ) -> UncertainVector3[SpecificActivity]: ...
    @overload
    def __truediv__(
        self: _UncertainVector3Operators[Jerk], other: Uncertain[Frequency] | Frequency
    ) -> UncertainVector3[Acceleration]: ...
    @overload
    def __truediv__(
        self: _UncertainVector3Operators[Jerk],
        other: Uncertain[FrequencySquared] | FrequencySquared,
    ) -> UncertainVector3[Velocity]: ...
    @overload
    def __truediv__(
        self: _UncertainVector3Operators[Jerk], other: Uncertain[Jerk] | Jerk
    ) -> UncertainVector3[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainVector3Operators[Jerk],
        other: Uncertain[Proportion] | Proportion,
    ) -> UncertainVector3[Jerk]: ...
    @overload
    def __truediv__(
        self: _UncertainVector3Operators[Jerk], other: Uncertain[Snap] | Snap
    ) -> UncertainVector3[Time]: ...
    @overload
    def __truediv__(
        self: _UncertainVector3Operators[Jerk],
        other: Uncertain[SpecificActivity] | SpecificActivity,
    ) -> UncertainVector3[Force]: ...
    @overload
    def __truediv__(
        self: _UncertainVector3Operators[Jerk],
        other: Uncertain[SpecificCurrent] | SpecificCurrent,
    ) -> UncertainVector3[ElectricFieldStrength]: ...
    @overload
    def __truediv__(
        self: _UncertainVector3Operators[Jerk], other: Uncertain[Time] | Time
    ) -> UncertainVector3[Snap]: ...
    @overload
    def __truediv__(
        self: _UncertainVector3Operators[Jerk], other: Uncertain[Velocity] | Velocity
    ) -> UncertainVector3[FrequencySquared]: ...
    @overload
    def __truediv__(
        self: _UncertainVector3Operators[Length],
        other: Uncertain[Acceleration] | Acceleration,
    ) -> UncertainVector3[TimeSquared]: ...
    @overload
    def __truediv__(
        self: _UncertainVector3Operators[Length],
        other: Uncertain[AngularDisplacement] | AngularDisplacement,
    ) -> UncertainVector3[Length]: ...
    @overload
    def __truediv__(
        self: _UncertainVector3Operators[Length],
        other: Uncertain[Conductance] | Conductance,
    ) -> UncertainVector3[ElectricalResistivity]: ...
    @overload
    def __truediv__(
        self: _UncertainVector3Operators[Length],
        other: Uncertain[ElectricalResistivity] | ElectricalResistivity,
    ) -> UncertainVector3[Conductance]: ...
    @overload
    def __truediv__(
        self: _UncertainVector3Operators[Length],
        other: Uncertain[FuelEconomy] | FuelEconomy,
    ) -> UncertainVector3[Volume]: ...
    @overload
    def __truediv__(
        self: _UncertainVector3Operators[Length], other: Uncertain[Jerk] | Jerk
    ) -> UncertainVector3[TimeCubed]: ...
    @overload
    def __truediv__(
        self: _UncertainVector3Operators[Length], other: Uncertain[Length] | Length
    ) -> UncertainVector3[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainVector3Operators[Length],
        other: Uncertain[LengthTemperature] | LengthTemperature,
    ) -> UncertainVector3[ReciprocalTemperature]: ...
    @overload
    def __truediv__(
        self: _UncertainVector3Operators[Length],
        other: Uncertain[Proportion] | Proportion,
    ) -> UncertainVector3[Length]: ...
    @overload
    def __truediv__(
        self: _UncertainVector3Operators[Length],
        other: Uncertain[ReciprocalArea] | ReciprocalArea,
    ) -> UncertainVector3[Volume]: ...
    @overload
    def __truediv__(
        self: _UncertainVector3Operators[Length],
        other: Uncertain[ReciprocalTemperature] | ReciprocalTemperature,
    ) -> UncertainVector3[LengthTemperature]: ...
    @overload
    def __truediv__(
        self: _UncertainVector3Operators[Length], other: Uncertain[Snap] | Snap
    ) -> UncertainVector3[TimeFourthPower]: ...
    @overload
    def __truediv__(
        self: _UncertainVector3Operators[Length], other: Uncertain[Time] | Time
    ) -> UncertainVector3[Velocity]: ...
    @overload
    def __truediv__(
        self: _UncertainVector3Operators[Length],
        other: Uncertain[TimeCubed] | TimeCubed,
    ) -> UncertainVector3[Jerk]: ...
    @overload
    def __truediv__(
        self: _UncertainVector3Operators[Length],
        other: Uncertain[TimeFourthPower] | TimeFourthPower,
    ) -> UncertainVector3[Snap]: ...
    @overload
    def __truediv__(
        self: _UncertainVector3Operators[Length],
        other: Uncertain[TimeSquared] | TimeSquared,
    ) -> UncertainVector3[Acceleration]: ...
    @overload
    def __truediv__(
        self: _UncertainVector3Operators[Length], other: Uncertain[Velocity] | Velocity
    ) -> UncertainVector3[Time]: ...
    @overload
    def __truediv__(
        self: _UncertainVector3Operators[Length], other: Uncertain[Volume] | Volume
    ) -> UncertainVector3[ReciprocalArea]: ...
    @overload
    def __truediv__(
        self: _UncertainVector3Operators[MagneticFieldStrength],
        other: Uncertain[Conductance] | Conductance,
    ) -> UncertainVector3[ElectricFieldStrength]: ...
    @overload
    def __truediv__(
        self: _UncertainVector3Operators[MagneticFieldStrength],
        other: Uncertain[CurrentDensity] | CurrentDensity,
    ) -> UncertainVector3[Length]: ...
    @overload
    def __truediv__(
        self: _UncertainVector3Operators[MagneticFieldStrength],
        other: Uncertain[DynamicViscosity] | DynamicViscosity,
    ) -> UncertainVector3[SpecificCharge]: ...
    @overload
    def __truediv__(
        self: _UncertainVector3Operators[MagneticFieldStrength],
        other: Uncertain[ElectricFieldStrength] | ElectricFieldStrength,
    ) -> UncertainVector3[Conductance]: ...
    @overload
    def __truediv__(
        self: _UncertainVector3Operators[MagneticFieldStrength],
        other: Uncertain[ElectricalConductivity] | ElectricalConductivity,
    ) -> UncertainVector3[Voltage]: ...
    @overload
    def __truediv__(
        self: _UncertainVector3Operators[MagneticFieldStrength],
        other: Uncertain[Frequency] | Frequency,
    ) -> UncertainVector3[LinearChargeDensity]: ...
    @overload
    def __truediv__(
        self: _UncertainVector3Operators[MagneticFieldStrength],
        other: Uncertain[KinematicViscosity] | KinematicViscosity,
    ) -> UncertainVector3[VolumeChargeDensity]: ...
    @overload
    def __truediv__(
        self: _UncertainVector3Operators[MagneticFieldStrength],
        other: Uncertain[Length] | Length,
    ) -> UncertainVector3[CurrentDensity]: ...
    @overload
    def __truediv__(
        self: _UncertainVector3Operators[MagneticFieldStrength],
        other: Uncertain[LinearChargeDensity] | LinearChargeDensity,
    ) -> UncertainVector3[Frequency]: ...
    @overload
    def __truediv__(
        self: _UncertainVector3Operators[MagneticFieldStrength],
        other: Uncertain[MagneticFieldStrength] | MagneticFieldStrength,
    ) -> UncertainVector3[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainVector3Operators[MagneticFieldStrength],
        other: Uncertain[Proportion] | Proportion,
    ) -> UncertainVector3[MagneticFieldStrength]: ...
    @overload
    def __truediv__(
        self: _UncertainVector3Operators[MagneticFieldStrength],
        other: Uncertain[SpecificCharge] | SpecificCharge,
    ) -> UncertainVector3[DynamicViscosity]: ...
    @overload
    def __truediv__(
        self: _UncertainVector3Operators[MagneticFieldStrength],
        other: Uncertain[SurfaceChargeDensity] | SurfaceChargeDensity,
    ) -> UncertainVector3[Velocity]: ...
    @overload
    def __truediv__(
        self: _UncertainVector3Operators[MagneticFieldStrength],
        other: Uncertain[Velocity] | Velocity,
    ) -> UncertainVector3[SurfaceChargeDensity]: ...
    @overload
    def __truediv__(
        self: _UncertainVector3Operators[MagneticFieldStrength],
        other: Uncertain[Voltage] | Voltage,
    ) -> UncertainVector3[ElectricalConductivity]: ...
    @overload
    def __truediv__(
        self: _UncertainVector3Operators[MagneticFieldStrength],
        other: Uncertain[VolumeChargeDensity] | VolumeChargeDensity,
    ) -> UncertainVector3[KinematicViscosity]: ...
    @overload
    def __truediv__(
        self: _UncertainVector3Operators[MagneticFluxDensity],
        other: Uncertain[CurrentDensity] | CurrentDensity,
    ) -> UncertainVector3[Inductance]: ...
    @overload
    def __truediv__(
        self: _UncertainVector3Operators[MagneticFluxDensity],
        other: Uncertain[ElectricalResistivity] | ElectricalResistivity,
    ) -> UncertainVector3[VolumeChargeDensity]: ...
    @overload
    def __truediv__(
        self: _UncertainVector3Operators[MagneticFluxDensity],
        other: Uncertain[Inductance] | Inductance,
    ) -> UncertainVector3[CurrentDensity]: ...
    @overload
    def __truediv__(
        self: _UncertainVector3Operators[MagneticFluxDensity],
        other: Uncertain[LinearChargeDensity] | LinearChargeDensity,
    ) -> UncertainVector3[ResistancePerLength]: ...
    @overload
    def __truediv__(
        self: _UncertainVector3Operators[MagneticFluxDensity],
        other: Uncertain[MagneticFieldStrength] | MagneticFieldStrength,
    ) -> UncertainVector3[Permeability]: ...
    @overload
    def __truediv__(
        self: _UncertainVector3Operators[MagneticFluxDensity],
        other: Uncertain[MagneticFlux] | MagneticFlux,
    ) -> UncertainVector3[ReciprocalArea]: ...
    @overload
    def __truediv__(
        self: _UncertainVector3Operators[MagneticFluxDensity],
        other: Uncertain[MagneticFluxDensity] | MagneticFluxDensity,
    ) -> UncertainVector3[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainVector3Operators[MagneticFluxDensity],
        other: Uncertain[Permeability] | Permeability,
    ) -> UncertainVector3[MagneticFieldStrength]: ...
    @overload
    def __truediv__(
        self: _UncertainVector3Operators[MagneticFluxDensity],
        other: Uncertain[Proportion] | Proportion,
    ) -> UncertainVector3[MagneticFluxDensity]: ...
    @overload
    def __truediv__(
        self: _UncertainVector3Operators[MagneticFluxDensity],
        other: Uncertain[ReciprocalArea] | ReciprocalArea,
    ) -> UncertainVector3[MagneticFlux]: ...
    @overload
    def __truediv__(
        self: _UncertainVector3Operators[MagneticFluxDensity],
        other: Uncertain[Resistance] | Resistance,
    ) -> UncertainVector3[SurfaceChargeDensity]: ...
    @overload
    def __truediv__(
        self: _UncertainVector3Operators[MagneticFluxDensity],
        other: Uncertain[ResistancePerLength] | ResistancePerLength,
    ) -> UncertainVector3[LinearChargeDensity]: ...
    @overload
    def __truediv__(
        self: _UncertainVector3Operators[MagneticFluxDensity],
        other: Uncertain[SurfaceChargeDensity] | SurfaceChargeDensity,
    ) -> UncertainVector3[Resistance]: ...
    @overload
    def __truediv__(
        self: _UncertainVector3Operators[MagneticFluxDensity],
        other: Uncertain[VolumeChargeDensity] | VolumeChargeDensity,
    ) -> UncertainVector3[ElectricalResistivity]: ...
    @overload
    def __truediv__(
        self: _UncertainVector3Operators[Magnetization],
        other: Uncertain[Magnetization] | Magnetization,
    ) -> UncertainVector3[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainVector3Operators[Magnetization],
        other: Uncertain[Proportion] | Proportion,
    ) -> UncertainVector3[Magnetization]: ...
    @overload
    def __truediv__(
        self: _UncertainVector3Operators[Momentum],
        other: Uncertain[AngularVelocity] | AngularVelocity,
    ) -> UncertainVector3[FirstMomentOfMass]: ...
    @overload
    def __truediv__(
        self: _UncertainVector3Operators[Momentum], other: Uncertain[Area] | Area
    ) -> UncertainVector3[DynamicViscosity]: ...
    @overload
    def __truediv__(
        self: _UncertainVector3Operators[Momentum],
        other: Uncertain[DynamicViscosity] | DynamicViscosity,
    ) -> UncertainVector3[Area]: ...
    @overload
    def __truediv__(
        self: _UncertainVector3Operators[Momentum],
        other: Uncertain[FirstMomentOfMass] | FirstMomentOfMass,
    ) -> UncertainVector3[Frequency]: ...
    @overload
    def __truediv__(
        self: _UncertainVector3Operators[Momentum], other: Uncertain[Force] | Force
    ) -> UncertainVector3[Time]: ...
    @overload
    def __truediv__(
        self: _UncertainVector3Operators[Momentum],
        other: Uncertain[Frequency] | Frequency,
    ) -> UncertainVector3[FirstMomentOfMass]: ...
    @overload
    def __truediv__(
        self: _UncertainVector3Operators[Momentum], other: Uncertain[Impulse] | Impulse
    ) -> UncertainVector3[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainVector3Operators[Momentum], other: Uncertain[Length] | Length
    ) -> UncertainVector3[MassFlowRate]: ...
    @overload
    def __truediv__(
        self: _UncertainVector3Operators[Momentum],
        other: Uncertain[LinearChargeDensity] | LinearChargeDensity,
    ) -> UncertainVector3[MagneticFlux]: ...
    @overload
    def __truediv__(
        self: _UncertainVector3Operators[Momentum],
        other: Uncertain[MagneticFlux] | MagneticFlux,
    ) -> UncertainVector3[LinearChargeDensity]: ...
    @overload
    def __truediv__(
        self: _UncertainVector3Operators[Momentum], other: Uncertain[Mass] | Mass
    ) -> UncertainVector3[Velocity]: ...
    @overload
    def __truediv__(
        self: _UncertainVector3Operators[Momentum],
        other: Uncertain[MassFlowRate] | MassFlowRate,
    ) -> UncertainVector3[Length]: ...
    @overload
    def __truediv__(
        self: _UncertainVector3Operators[Momentum],
        other: Uncertain[Momentum] | Momentum,
    ) -> UncertainVector3[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainVector3Operators[Momentum],
        other: Uncertain[Proportion] | Proportion,
    ) -> UncertainVector3[Momentum]: ...
    @overload
    def __truediv__(
        self: _UncertainVector3Operators[Momentum], other: Uncertain[Time] | Time
    ) -> UncertainVector3[Force]: ...
    @overload
    def __truediv__(
        self: _UncertainVector3Operators[Momentum],
        other: Uncertain[Velocity] | Velocity,
    ) -> UncertainVector3[Mass]: ...
    @overload
    def __truediv__(
        self: _UncertainVector3Operators[Snap],
        other: Uncertain[Acceleration] | Acceleration,
    ) -> UncertainVector3[FrequencySquared]: ...
    @overload
    def __truediv__(
        self: _UncertainVector3Operators[Snap], other: Uncertain[Frequency] | Frequency
    ) -> UncertainVector3[Jerk]: ...
    @overload
    def __truediv__(
        self: _UncertainVector3Operators[Snap],
        other: Uncertain[FrequencySquared] | FrequencySquared,
    ) -> UncertainVector3[Acceleration]: ...
    @overload
    def __truediv__(
        self: _UncertainVector3Operators[Snap], other: Uncertain[Jerk] | Jerk
    ) -> UncertainVector3[Frequency]: ...
    @overload
    def __truediv__(
        self: _UncertainVector3Operators[Snap],
        other: Uncertain[Proportion] | Proportion,
    ) -> UncertainVector3[Snap]: ...
    @overload
    def __truediv__(
        self: _UncertainVector3Operators[Snap], other: Uncertain[Snap] | Snap
    ) -> UncertainVector3[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainVector3Operators[TemperatureGradient],
        other: Uncertain[LengthTemperature] | LengthTemperature,
    ) -> UncertainVector3[ReciprocalArea]: ...
    @overload
    def __truediv__(
        self: _UncertainVector3Operators[TemperatureGradient],
        other: Uncertain[Proportion] | Proportion,
    ) -> UncertainVector3[TemperatureGradient]: ...
    @overload
    def __truediv__(
        self: _UncertainVector3Operators[TemperatureGradient],
        other: Uncertain[ReciprocalArea] | ReciprocalArea,
    ) -> UncertainVector3[LengthTemperature]: ...
    @overload
    def __truediv__(
        self: _UncertainVector3Operators[TemperatureGradient],
        other: Uncertain[TemperatureGradient] | TemperatureGradient,
    ) -> UncertainVector3[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainVector3Operators[Torque],
        other: Uncertain[AngularAcceleration] | AngularAcceleration,
    ) -> UncertainVector3[MomentOfInertia]: ...
    @overload
    def __truediv__(
        self: _UncertainVector3Operators[Torque],
        other: Uncertain[AngularMomentum] | AngularMomentum,
    ) -> UncertainVector3[Frequency]: ...
    @overload
    def __truediv__(
        self: _UncertainVector3Operators[Torque], other: Uncertain[Force] | Force
    ) -> UncertainVector3[Length]: ...
    @overload
    def __truediv__(
        self: _UncertainVector3Operators[Torque],
        other: Uncertain[Frequency] | Frequency,
    ) -> UncertainVector3[AngularMomentum]: ...
    @overload
    def __truediv__(
        self: _UncertainVector3Operators[Torque], other: Uncertain[Length] | Length
    ) -> UncertainVector3[Force]: ...
    @overload
    def __truediv__(
        self: _UncertainVector3Operators[Torque],
        other: Uncertain[MomentOfInertia] | MomentOfInertia,
    ) -> UncertainVector3[AngularAcceleration]: ...
    @overload
    def __truediv__(
        self: _UncertainVector3Operators[Torque],
        other: Uncertain[Proportion] | Proportion,
    ) -> UncertainVector3[Torque]: ...
    @overload
    def __truediv__(
        self: _UncertainVector3Operators[Torque], other: Uncertain[Torque] | Torque
    ) -> UncertainVector3[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainVector3Operators[Velocity],
        other: Uncertain[Acceleration] | Acceleration,
    ) -> UncertainVector3[Time]: ...
    @overload
    def __truediv__(
        self: _UncertainVector3Operators[Velocity],
        other: Uncertain[AngularVelocity] | AngularVelocity,
    ) -> UncertainVector3[Length]: ...
    @overload
    def __truediv__(
        self: _UncertainVector3Operators[Velocity],
        other: Uncertain[FirstMomentOfMass] | FirstMomentOfMass,
    ) -> UncertainVector3[SpecificActivity]: ...
    @overload
    def __truediv__(
        self: _UncertainVector3Operators[Velocity],
        other: Uncertain[Frequency] | Frequency,
    ) -> UncertainVector3[Length]: ...
    @overload
    def __truediv__(
        self: _UncertainVector3Operators[Velocity], other: Uncertain[Jerk] | Jerk
    ) -> UncertainVector3[TimeSquared]: ...
    @overload
    def __truediv__(
        self: _UncertainVector3Operators[Velocity], other: Uncertain[Length] | Length
    ) -> UncertainVector3[Frequency]: ...
    @overload
    def __truediv__(
        self: _UncertainVector3Operators[Velocity],
        other: Uncertain[Proportion] | Proportion,
    ) -> UncertainVector3[Velocity]: ...
    @overload
    def __truediv__(
        self: _UncertainVector3Operators[Velocity],
        other: Uncertain[ReciprocalArea] | ReciprocalArea,
    ) -> UncertainVector3[VolumetricFlowRate]: ...
    @overload
    def __truediv__(
        self: _UncertainVector3Operators[Velocity], other: Uncertain[Snap] | Snap
    ) -> UncertainVector3[TimeCubed]: ...
    @overload
    def __truediv__(
        self: _UncertainVector3Operators[Velocity],
        other: Uncertain[SpecificActivity] | SpecificActivity,
    ) -> UncertainVector3[FirstMomentOfMass]: ...
    @overload
    def __truediv__(
        self: _UncertainVector3Operators[Velocity],
        other: Uncertain[SurfaceActivity] | SurfaceActivity,
    ) -> UncertainVector3[Volume]: ...
    @overload
    def __truediv__(
        self: _UncertainVector3Operators[Velocity], other: Uncertain[Time] | Time
    ) -> UncertainVector3[Acceleration]: ...
    @overload
    def __truediv__(
        self: _UncertainVector3Operators[Velocity],
        other: Uncertain[TimeCubed] | TimeCubed,
    ) -> UncertainVector3[Snap]: ...
    @overload
    def __truediv__(
        self: _UncertainVector3Operators[Velocity],
        other: Uncertain[TimeSquared] | TimeSquared,
    ) -> UncertainVector3[Jerk]: ...
    @overload
    def __truediv__(
        self: _UncertainVector3Operators[Velocity],
        other: Uncertain[Velocity] | Velocity,
    ) -> UncertainVector3[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainVector3Operators[Velocity], other: Uncertain[Volume] | Volume
    ) -> UncertainVector3[SurfaceActivity]: ...
    @overload
    def __truediv__(
        self: _UncertainVector3Operators[Velocity],
        other: Uncertain[VolumetricFlowRate] | VolumetricFlowRate,
    ) -> UncertainVector3[ReciprocalArea]: ...
    @overload
    def __truediv__(
        self: _UncertainVector3Operators[Voltage], other: Uncertain[Current] | Current
    ) -> UncertainVector3[Resistance]: ...
    @overload
    def __truediv__(
        self: _UncertainVector3Operators[Voltage],
        other: Uncertain[ElectricFieldStrength] | ElectricFieldStrength,
    ) -> UncertainVector3[Length]: ...
    @overload
    def __truediv__(
        self: _UncertainVector3Operators[Voltage],
        other: Uncertain[ElectricalResistivity] | ElectricalResistivity,
    ) -> UncertainVector3[MagneticFieldStrength]: ...
    @overload
    def __truediv__(
        self: _UncertainVector3Operators[Voltage],
        other: Uncertain[Frequency] | Frequency,
    ) -> UncertainVector3[MagneticFlux]: ...
    @overload
    def __truediv__(
        self: _UncertainVector3Operators[Voltage],
        other: Uncertain[KinematicViscosity] | KinematicViscosity,
    ) -> UncertainVector3[MagneticFluxDensity]: ...
    @overload
    def __truediv__(
        self: _UncertainVector3Operators[Voltage], other: Uncertain[Length] | Length
    ) -> UncertainVector3[ElectricFieldStrength]: ...
    @overload
    def __truediv__(
        self: _UncertainVector3Operators[Voltage],
        other: Uncertain[MagneticFieldStrength] | MagneticFieldStrength,
    ) -> UncertainVector3[ElectricalResistivity]: ...
    @overload
    def __truediv__(
        self: _UncertainVector3Operators[Voltage],
        other: Uncertain[MagneticFlux] | MagneticFlux,
    ) -> UncertainVector3[Frequency]: ...
    @overload
    def __truediv__(
        self: _UncertainVector3Operators[Voltage],
        other: Uncertain[MagneticFluxDensity] | MagneticFluxDensity,
    ) -> UncertainVector3[KinematicViscosity]: ...
    @overload
    def __truediv__(
        self: _UncertainVector3Operators[Voltage],
        other: Uncertain[Proportion] | Proportion,
    ) -> UncertainVector3[Voltage]: ...
    @overload
    def __truediv__(
        self: _UncertainVector3Operators[Voltage],
        other: Uncertain[Resistance] | Resistance,
    ) -> UncertainVector3[Current]: ...
    @overload
    def __truediv__(
        self: _UncertainVector3Operators[Voltage], other: Uncertain[Voltage] | Voltage
    ) -> UncertainVector3[Proportion]: ...
    @overload
    def __truediv__(self, other: Numeric | Proportion) -> Self: ...
    def __truediv__(self, other: Any) -> Any:
        return self._operate("__truediv__", other)

    @overload
    def cross(
        self: _UncertainVector3Operators[AngularVelocity],
        other: UncertainVector3[Length] | Vector3[Length],
    ) -> UncertainVector3[Velocity]: ...
    @overload
    def cross(
        self: _UncertainVector3Operators[Length],
        other: UncertainVector3[Force] | Vector3[Force],
    ) -> UncertainVector3[Torque]: ...
    @overload
    def cross(
        self: _UncertainVector3Operators[Length],
        other: UncertainVector3[Length] | Vector3[Length],
    ) -> UncertainVector3[Area]: ...
    @overload
    def cross(
        self: _UncertainVector3Operators[Velocity],
        other: UncertainVector3[MagneticFluxDensity] | Vector3[MagneticFluxDensity],
    ) -> UncertainVector3[ElectricFieldStrength]: ...
    def cross(self, other: Any) -> Any:
        return self._operate("cross", other)

    @overload
    def dot(
        self: _UncertainVector3Operators[Acceleration],
        other: UncertainVector3[FirstMomentOfMass] | Vector3[FirstMomentOfMass],
    ) -> Uncertain[Energy]: ...
    @overload
    def dot(
        self: _UncertainVector3Operators[Acceleration],
        other: UncertainVector3[Impulse] | Vector3[Impulse],
    ) -> Uncertain[Power]: ...
    @overload
    def dot(
        self: _UncertainVector3Operators[Acceleration],
        other: UncertainVector3[Length] | Vector3[Length],
    ) -> Uncertain[SpecificEnergy]: ...
    @overload
    def dot(
        self: _UncertainVector3Operators[Acceleration],
        other: UncertainVector3[Momentum] | Vector3[Momentum],
    ) -> Uncertain[Power]: ...
    @overload
    def dot(
        self: _UncertainVector3Operators[Acceleration],
        other: UncertainVector3[Velocity] | Vector3[Velocity],
    ) -> Uncertain[SpecificPower]: ...
    @overload
    def dot(
        self: _UncertainVector3Operators[AngularAcceleration],
        other: UncertainVector3[AngularMomentum] | Vector3[AngularMomentum],
    ) -> Uncertain[Power]: ...
    @overload
    def dot(
        self: _UncertainVector3Operators[AngularAcceleration],
        other: UncertainVector3[Length] | Vector3[Length],
    ) -> Uncertain[Acceleration]: ...
    @overload
    def dot(
        self: _UncertainVector3Operators[AngularMomentum],
        other: UncertainVector3[AngularAcceleration] | Vector3[AngularAcceleration],
    ) -> Uncertain[Power]: ...
    @overload
    def dot(
        self: _UncertainVector3Operators[AngularMomentum],
        other: UncertainVector3[AngularVelocity] | Vector3[AngularVelocity],
    ) -> Uncertain[Energy]: ...
    @overload
    def dot(
        self: _UncertainVector3Operators[AngularVelocity],
        other: UncertainVector3[AngularMomentum] | Vector3[AngularMomentum],
    ) -> Uncertain[Energy]: ...
    @overload
    def dot(
        self: _UncertainVector3Operators[AngularVelocity],
        other: UncertainVector3[AngularVelocity] | Vector3[AngularVelocity],
    ) -> Uncertain[AngularVelocitySquared]: ...
    @overload
    def dot(
        self: _UncertainVector3Operators[AngularVelocity],
        other: UncertainVector3[FirstMomentOfMass] | Vector3[FirstMomentOfMass],
    ) -> Uncertain[Momentum]: ...
    @overload
    def dot(
        self: _UncertainVector3Operators[AngularVelocity],
        other: UncertainVector3[Length] | Vector3[Length],
    ) -> Uncertain[Velocity]: ...
    @overload
    def dot(
        self: _UncertainVector3Operators[AngularVelocity],
        other: UncertainVector3[Momentum] | Vector3[Momentum],
    ) -> Uncertain[Force]: ...
    @overload
    def dot(
        self: _UncertainVector3Operators[AngularVelocity],
        other: UncertainVector3[Torque] | Vector3[Torque],
    ) -> Uncertain[Power]: ...
    @overload
    def dot(
        self: _UncertainVector3Operators[AngularVelocity],
        other: UncertainVector3[Velocity] | Vector3[Velocity],
    ) -> Uncertain[Acceleration]: ...
    @overload
    def dot(
        self: _UncertainVector3Operators[Current],
        other: UncertainVector3[Current] | Vector3[Current],
    ) -> Uncertain[CurrentSquared]: ...
    @overload
    def dot(
        self: _UncertainVector3Operators[Current],
        other: UncertainVector3[MagneticFluxDensity] | Vector3[MagneticFluxDensity],
    ) -> Uncertain[SurfaceTension]: ...
    @overload
    def dot(
        self: _UncertainVector3Operators[Current],
        other: UncertainVector3[Voltage] | Vector3[Voltage],
    ) -> Uncertain[Power]: ...
    @overload
    def dot(
        self: _UncertainVector3Operators[CurrentDensity],
        other: UncertainVector3[Length] | Vector3[Length],
    ) -> Uncertain[MagneticFieldStrength]: ...
    @overload
    def dot(
        self: _UncertainVector3Operators[CurrentDensity],
        other: UncertainVector3[Voltage] | Vector3[Voltage],
    ) -> Uncertain[HeatFlux]: ...
    @overload
    def dot(
        self: _UncertainVector3Operators[ElectricFieldStrength],
        other: UncertainVector3[ElectricFieldStrength] | Vector3[ElectricFieldStrength],
    ) -> Uncertain[ElectricFieldStrengthSquared]: ...
    @overload
    def dot(
        self: _UncertainVector3Operators[ElectricFieldStrength],
        other: UncertainVector3[ElectricFluxDensity] | Vector3[ElectricFluxDensity],
    ) -> Uncertain[EnergyDensity]: ...
    @overload
    def dot(
        self: _UncertainVector3Operators[ElectricFieldStrength],
        other: UncertainVector3[Length] | Vector3[Length],
    ) -> Uncertain[Voltage]: ...
    @overload
    def dot(
        self: _UncertainVector3Operators[ElectricFieldStrength],
        other: UncertainVector3[MagneticFieldStrength] | Vector3[MagneticFieldStrength],
    ) -> Uncertain[HeatFlux]: ...
    @overload
    def dot(
        self: _UncertainVector3Operators[ElectricFluxDensity],
        other: UncertainVector3[ElectricFieldStrength] | Vector3[ElectricFieldStrength],
    ) -> Uncertain[EnergyDensity]: ...
    @overload
    def dot(
        self: _UncertainVector3Operators[FirstMomentOfMass],
        other: UncertainVector3[Acceleration] | Vector3[Acceleration],
    ) -> Uncertain[Energy]: ...
    @overload
    def dot(
        self: _UncertainVector3Operators[FirstMomentOfMass],
        other: UncertainVector3[AngularVelocity] | Vector3[AngularVelocity],
    ) -> Uncertain[Momentum]: ...
    @overload
    def dot(
        self: _UncertainVector3Operators[FirstMomentOfMass],
        other: UncertainVector3[Jerk] | Vector3[Jerk],
    ) -> Uncertain[Power]: ...
    @overload
    def dot(
        self: _UncertainVector3Operators[FirstMomentOfMass],
        other: UncertainVector3[Length] | Vector3[Length],
    ) -> Uncertain[MomentOfInertia]: ...
    @overload
    def dot(
        self: _UncertainVector3Operators[Force],
        other: UncertainVector3[Length] | Vector3[Length],
    ) -> Uncertain[Energy]: ...
    @overload
    def dot(
        self: _UncertainVector3Operators[Force],
        other: UncertainVector3[Velocity] | Vector3[Velocity],
    ) -> Uncertain[Power]: ...
    @overload
    def dot(
        self: _UncertainVector3Operators[Impulse],
        other: UncertainVector3[Acceleration] | Vector3[Acceleration],
    ) -> Uncertain[Power]: ...
    @overload
    def dot(
        self: _UncertainVector3Operators[Impulse],
        other: UncertainVector3[Velocity] | Vector3[Velocity],
    ) -> Uncertain[Energy]: ...
    @overload
    def dot(
        self: _UncertainVector3Operators[Jerk],
        other: UncertainVector3[FirstMomentOfMass] | Vector3[FirstMomentOfMass],
    ) -> Uncertain[Power]: ...
    @overload
    def dot(
        self: _UncertainVector3Operators[Jerk],
        other: UncertainVector3[Length] | Vector3[Length],
    ) -> Uncertain[SpecificPower]: ...
    @overload
    def dot(
        self: _UncertainVector3Operators[Length],
        other: UncertainVector3[Acceleration] | Vector3[Acceleration],
    ) -> Uncertain[SpecificEnergy]: ...
    @overload
    def dot(
        self: _UncertainVector3Operators[Length],
        other: UncertainVector3[AngularAcceleration] | Vector3[AngularAcceleration],
    ) -> Uncertain[Acceleration]: ...
    @overload
    def dot(
        self: _UncertainVector3Operators[Length],
        other: UncertainVector3[AngularVelocity] | Vector3[AngularVelocity],
    ) -> Uncertain[Velocity]: ...
    @overload
    def dot(
        self: _UncertainVector3Operators[Length],
        other: UncertainVector3[CurrentDensity] | Vector3[CurrentDensity],
    ) -> Uncertain[MagneticFieldStrength]: ...
    @overload
    def dot(
        self: _UncertainVector3Operators[Length],
        other: UncertainVector3[ElectricFieldStrength] | Vector3[ElectricFieldStrength],
    ) -> Uncertain[Voltage]: ...
    @overload
    def dot(
        self: _UncertainVector3Operators[Length],
        other: UncertainVector3[FirstMomentOfMass] | Vector3[FirstMomentOfMass],
    ) -> Uncertain[MomentOfInertia]: ...
    @overload
    def dot(
        self: _UncertainVector3Operators[Length],
        other: UncertainVector3[Force] | Vector3[Force],
    ) -> Uncertain[Energy]: ...
    @overload
    def dot(
        self: _UncertainVector3Operators[Length],
        other: UncertainVector3[Jerk] | Vector3[Jerk],
    ) -> Uncertain[SpecificPower]: ...
    @overload
    def dot(
        self: _UncertainVector3Operators[Length],
        other: UncertainVector3[Length] | Vector3[Length],
    ) -> Uncertain[Area]: ...
    @overload
    def dot(
        self: _UncertainVector3Operators[Length],
        other: UncertainVector3[MagneticFieldStrength] | Vector3[MagneticFieldStrength],
    ) -> Uncertain[Current]: ...
    @overload
    def dot(
        self: _UncertainVector3Operators[Length],
        other: UncertainVector3[TemperatureGradient] | Vector3[TemperatureGradient],
    ) -> Uncertain[TemperatureDelta]: ...
    @overload
    def dot(
        self: _UncertainVector3Operators[Length],
        other: UncertainVector3[Velocity] | Vector3[Velocity],
    ) -> Uncertain[KinematicViscosity]: ...
    @overload
    def dot(
        self: _UncertainVector3Operators[MagneticFieldStrength],
        other: UncertainVector3[ElectricFieldStrength] | Vector3[ElectricFieldStrength],
    ) -> Uncertain[HeatFlux]: ...
    @overload
    def dot(
        self: _UncertainVector3Operators[MagneticFieldStrength],
        other: UncertainVector3[Length] | Vector3[Length],
    ) -> Uncertain[Current]: ...
    @overload
    def dot(
        self: _UncertainVector3Operators[MagneticFieldStrength],
        other: UncertainVector3[MagneticFluxDensity] | Vector3[MagneticFluxDensity],
    ) -> Uncertain[EnergyDensity]: ...
    @overload
    def dot(
        self: _UncertainVector3Operators[MagneticFluxDensity],
        other: UncertainVector3[Current] | Vector3[Current],
    ) -> Uncertain[SurfaceTension]: ...
    @overload
    def dot(
        self: _UncertainVector3Operators[MagneticFluxDensity],
        other: UncertainVector3[MagneticFieldStrength] | Vector3[MagneticFieldStrength],
    ) -> Uncertain[EnergyDensity]: ...
    @overload
    def dot(
        self: _UncertainVector3Operators[MagneticFluxDensity],
        other: UncertainVector3[Velocity] | Vector3[Velocity],
    ) -> Uncertain[ElectricFieldStrength]: ...
    @overload
    def dot(
        self: _UncertainVector3Operators[Momentum],
        other: UncertainVector3[Acceleration] | Vector3[Acceleration],
    ) -> Uncertain[Power]: ...
    @overload
    def dot(
        self: _UncertainVector3Operators[Momentum],
        other: UncertainVector3[AngularVelocity] | Vector3[AngularVelocity],
    ) -> Uncertain[Force]: ...
    @overload
    def dot(
        self: _UncertainVector3Operators[Momentum],
        other: UncertainVector3[Velocity] | Vector3[Velocity],
    ) -> Uncertain[Energy]: ...
    @overload
    def dot(
        self: _UncertainVector3Operators[TemperatureGradient],
        other: UncertainVector3[Length] | Vector3[Length],
    ) -> Uncertain[TemperatureDelta]: ...
    @overload
    def dot(
        self: _UncertainVector3Operators[TemperatureGradient],
        other: UncertainVector3[Velocity] | Vector3[Velocity],
    ) -> Uncertain[HeatingRate]: ...
    @overload
    def dot(
        self: _UncertainVector3Operators[Torque],
        other: UncertainVector3[AngularVelocity] | Vector3[AngularVelocity],
    ) -> Uncertain[Power]: ...
    @overload
    def dot(
        self: _UncertainVector3Operators[Velocity],
        other: UncertainVector3[Acceleration] | Vector3[Acceleration],
    ) -> Uncertain[SpecificPower]: ...
    @overload
    def dot(
        self: _UncertainVector3Operators[Velocity],
        other: UncertainVector3[AngularVelocity] | Vector3[AngularVelocity],
    ) -> Uncertain[Acceleration]: ...
    @overload
    def dot(
        self: _UncertainVector3Operators[Velocity],
        other: UncertainVector3[Force] | Vector3[Force],
    ) -> Uncertain[Power]: ...
    @overload
    def dot(
        self: _UncertainVector3Operators[Velocity],
        other: UncertainVector3[Impulse] | Vector3[Impulse],
    ) -> Uncertain[Energy]: ...
    @overload
    def dot(
        self: _UncertainVector3Operators[Velocity],
        other: UncertainVector3[Length] | Vector3[Length],
    ) -> Uncertain[KinematicViscosity]: ...
    @overload
    def dot(
        self: _UncertainVector3Operators[Velocity],
        other: UncertainVector3[MagneticFluxDensity] | Vector3[MagneticFluxDensity],
    ) -> Uncertain[ElectricFieldStrength]: ...
    @overload
    def dot(
        self: _UncertainVector3Operators[Velocity],
        other: UncertainVector3[Momentum] | Vector3[Momentum],
    ) -> Uncertain[Energy]: ...
    @overload
    def dot(
        self: _UncertainVector3Operators[Velocity],
        other: UncertainVector3[TemperatureGradient] | Vector3[TemperatureGradient],
    ) -> Uncertain[HeatingRate]: ...
    @overload
    def dot(
        self: _UncertainVector3Operators[Velocity],
        other: UncertainVector3[Velocity] | Vector3[Velocity],
    ) -> Uncertain[VelocitySquared]: ...
    @overload
    def dot(
        self: _UncertainVector3Operators[Voltage],
        other: UncertainVector3[Current] | Vector3[Current],
    ) -> Uncertain[Power]: ...
    @overload
    def dot(
        self: _UncertainVector3Operators[Voltage],
        other: UncertainVector3[CurrentDensity] | Vector3[CurrentDensity],
    ) -> Uncertain[HeatFlux]: ...
    @overload
    def dot(
        self: _UncertainVector3Operators[Voltage],
        other: UncertainVector3[Voltage] | Vector3[Voltage],
    ) -> Uncertain[VoltageSquared]: ...
    def dot(self, other: Any) -> Any:
        return self._operate("dot", other)

    @overload
    def norm_squared(
        self: _UncertainVector3Operators[AngularVelocity],
    ) -> Uncertain[AngularVelocitySquared]: ...
    @overload
    def norm_squared(
        self: _UncertainVector3Operators[Current],
    ) -> Uncertain[CurrentSquared]: ...
    @overload
    def norm_squared(
        self: _UncertainVector3Operators[ElectricFieldStrength],
    ) -> Uncertain[ElectricFieldStrengthSquared]: ...
    @overload
    def norm_squared(self: _UncertainVector3Operators[Length]) -> Uncertain[Area]: ...
    @overload
    def norm_squared(
        self: _UncertainVector3Operators[Velocity],
    ) -> Uncertain[VelocitySquared]: ...
    @overload
    def norm_squared(
        self: _UncertainVector3Operators[Voltage],
    ) -> Uncertain[VoltageSquared]: ...
    def norm_squared(self) -> Any:
        return self._operate("norm_squared", None)
