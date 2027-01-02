"""The operators of `UncertainVector2`, with the type of what each returns.

Written by `tools/generate_overloads.py` from the registry, which is what the
operators return at run time: edit the specification of the container, not this module.
`UncertainVector2` derives from `_UncertainVector2Operators`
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
    from kuchka.uncertainty import UncertainVector2
    from kuchka.uncertainty._scalar import Uncertain
    from kuchka.vectors import Vector2


class _UncertainVector2Operators(Generic[_LinearT]):
    """The operators of `UncertainVector2`, implemented by its `_operate`."""

    __slots__ = ()

    def _operate(self, method: str, other: object) -> Any:
        """Return what the operator `method` gives with `other`."""
        raise NotImplementedError

    @overload
    def __mul__(
        self: _UncertainVector2Operators[Acceleration],
        other: Uncertain[DynamicViscosity] | DynamicViscosity,
    ) -> UncertainVector2[HeatFlux]: ...
    @overload
    def __mul__(
        self: _UncertainVector2Operators[Acceleration],
        other: Uncertain[FirstMomentOfMass] | FirstMomentOfMass,
    ) -> UncertainVector2[Energy]: ...
    @overload
    def __mul__(
        self: _UncertainVector2Operators[Acceleration],
        other: Uncertain[Frequency] | Frequency,
    ) -> UncertainVector2[Jerk]: ...
    @overload
    def __mul__(
        self: _UncertainVector2Operators[Acceleration],
        other: Uncertain[FrequencySquared] | FrequencySquared,
    ) -> UncertainVector2[Snap]: ...
    @overload
    def __mul__(
        self: _UncertainVector2Operators[Acceleration],
        other: Uncertain[Impulse] | Impulse,
    ) -> UncertainVector2[Power]: ...
    @overload
    def __mul__(
        self: _UncertainVector2Operators[Acceleration],
        other: Uncertain[Length] | Length,
    ) -> UncertainVector2[SpecificEnergy]: ...
    @overload
    def __mul__(
        self: _UncertainVector2Operators[Acceleration], other: Uncertain[Mass] | Mass
    ) -> UncertainVector2[Force]: ...
    @overload
    def __mul__(
        self: _UncertainVector2Operators[Acceleration],
        other: Uncertain[Momentum] | Momentum,
    ) -> UncertainVector2[Power]: ...
    @overload
    def __mul__(
        self: _UncertainVector2Operators[Acceleration],
        other: Uncertain[Proportion] | Proportion,
    ) -> UncertainVector2[Acceleration]: ...
    @overload
    def __mul__(
        self: _UncertainVector2Operators[Acceleration], other: Uncertain[Time] | Time
    ) -> UncertainVector2[Velocity]: ...
    @overload
    def __mul__(
        self: _UncertainVector2Operators[Acceleration],
        other: Uncertain[TimeSquared] | TimeSquared,
    ) -> UncertainVector2[Length]: ...
    @overload
    def __mul__(
        self: _UncertainVector2Operators[Acceleration],
        other: Uncertain[Velocity] | Velocity,
    ) -> UncertainVector2[SpecificPower]: ...
    @overload
    def __mul__(
        self: _UncertainVector2Operators[AngularAcceleration],
        other: Uncertain[AngularDisplacement] | AngularDisplacement,
    ) -> UncertainVector2[AngularVelocitySquared]: ...
    @overload
    def __mul__(
        self: _UncertainVector2Operators[AngularAcceleration],
        other: Uncertain[AngularMomentum] | AngularMomentum,
    ) -> UncertainVector2[Power]: ...
    @overload
    def __mul__(
        self: _UncertainVector2Operators[AngularAcceleration],
        other: Uncertain[Frequency] | Frequency,
    ) -> UncertainVector2[AngularJerk]: ...
    @overload
    def __mul__(
        self: _UncertainVector2Operators[AngularAcceleration],
        other: Uncertain[Length] | Length,
    ) -> UncertainVector2[Acceleration]: ...
    @overload
    def __mul__(
        self: _UncertainVector2Operators[AngularAcceleration],
        other: Uncertain[MomentOfInertia] | MomentOfInertia,
    ) -> UncertainVector2[Torque]: ...
    @overload
    def __mul__(
        self: _UncertainVector2Operators[AngularAcceleration],
        other: Uncertain[Proportion] | Proportion,
    ) -> UncertainVector2[AngularAcceleration]: ...
    @overload
    def __mul__(
        self: _UncertainVector2Operators[AngularAcceleration],
        other: Uncertain[Time] | Time,
    ) -> UncertainVector2[AngularVelocity]: ...
    @overload
    def __mul__(
        self: _UncertainVector2Operators[AngularAcceleration],
        other: Uncertain[TimeSquared] | TimeSquared,
    ) -> UncertainVector2[AngularDisplacement]: ...
    @overload
    def __mul__(
        self: _UncertainVector2Operators[AngularMomentum],
        other: Uncertain[AngularAcceleration] | AngularAcceleration,
    ) -> UncertainVector2[Power]: ...
    @overload
    def __mul__(
        self: _UncertainVector2Operators[AngularMomentum],
        other: Uncertain[AngularVelocity] | AngularVelocity,
    ) -> UncertainVector2[Energy]: ...
    @overload
    def __mul__(
        self: _UncertainVector2Operators[AngularMomentum],
        other: Uncertain[Frequency] | Frequency,
    ) -> UncertainVector2[Torque]: ...
    @overload
    def __mul__(
        self: _UncertainVector2Operators[AngularMomentum],
        other: Uncertain[Proportion] | Proportion,
    ) -> UncertainVector2[AngularMomentum]: ...
    @overload
    def __mul__(
        self: _UncertainVector2Operators[AngularVelocity],
        other: Uncertain[AngularMomentum] | AngularMomentum,
    ) -> UncertainVector2[Energy]: ...
    @overload
    def __mul__(
        self: _UncertainVector2Operators[AngularVelocity],
        other: Uncertain[AngularVelocity] | AngularVelocity,
    ) -> UncertainVector2[AngularVelocitySquared]: ...
    @overload
    def __mul__(
        self: _UncertainVector2Operators[AngularVelocity],
        other: Uncertain[FirstMomentOfMass] | FirstMomentOfMass,
    ) -> UncertainVector2[Momentum]: ...
    @overload
    def __mul__(
        self: _UncertainVector2Operators[AngularVelocity],
        other: Uncertain[Frequency] | Frequency,
    ) -> UncertainVector2[AngularAcceleration]: ...
    @overload
    def __mul__(
        self: _UncertainVector2Operators[AngularVelocity],
        other: Uncertain[FrequencySquared] | FrequencySquared,
    ) -> UncertainVector2[AngularJerk]: ...
    @overload
    def __mul__(
        self: _UncertainVector2Operators[AngularVelocity],
        other: Uncertain[Length] | Length,
    ) -> UncertainVector2[Velocity]: ...
    @overload
    def __mul__(
        self: _UncertainVector2Operators[AngularVelocity],
        other: Uncertain[MomentOfInertia] | MomentOfInertia,
    ) -> UncertainVector2[AngularMomentum]: ...
    @overload
    def __mul__(
        self: _UncertainVector2Operators[AngularVelocity],
        other: Uncertain[Momentum] | Momentum,
    ) -> UncertainVector2[Force]: ...
    @overload
    def __mul__(
        self: _UncertainVector2Operators[AngularVelocity],
        other: Uncertain[Proportion] | Proportion,
    ) -> UncertainVector2[AngularVelocity]: ...
    @overload
    def __mul__(
        self: _UncertainVector2Operators[AngularVelocity], other: Uncertain[Time] | Time
    ) -> UncertainVector2[AngularDisplacement]: ...
    @overload
    def __mul__(
        self: _UncertainVector2Operators[AngularVelocity],
        other: Uncertain[Torque] | Torque,
    ) -> UncertainVector2[Power]: ...
    @overload
    def __mul__(
        self: _UncertainVector2Operators[AngularVelocity],
        other: Uncertain[Velocity] | Velocity,
    ) -> UncertainVector2[Acceleration]: ...
    @overload
    def __mul__(
        self: _UncertainVector2Operators[Current], other: Uncertain[Current] | Current
    ) -> UncertainVector2[CurrentSquared]: ...
    @overload
    def __mul__(
        self: _UncertainVector2Operators[Current],
        other: Uncertain[Inductance] | Inductance,
    ) -> UncertainVector2[MagneticFlux]: ...
    @overload
    def __mul__(
        self: _UncertainVector2Operators[Current],
        other: Uncertain[MagneticFlux] | MagneticFlux,
    ) -> UncertainVector2[Energy]: ...
    @overload
    def __mul__(
        self: _UncertainVector2Operators[Current],
        other: Uncertain[MagneticFluxDensity] | MagneticFluxDensity,
    ) -> UncertainVector2[SurfaceTension]: ...
    @overload
    def __mul__(
        self: _UncertainVector2Operators[Current],
        other: Uncertain[Proportion] | Proportion,
    ) -> UncertainVector2[Current]: ...
    @overload
    def __mul__(
        self: _UncertainVector2Operators[Current],
        other: Uncertain[ReciprocalArea] | ReciprocalArea,
    ) -> UncertainVector2[CurrentDensity]: ...
    @overload
    def __mul__(
        self: _UncertainVector2Operators[Current],
        other: Uncertain[Resistance] | Resistance,
    ) -> UncertainVector2[Voltage]: ...
    @overload
    def __mul__(
        self: _UncertainVector2Operators[Current],
        other: Uncertain[ResistancePerLength] | ResistancePerLength,
    ) -> UncertainVector2[ElectricFieldStrength]: ...
    @overload
    def __mul__(
        self: _UncertainVector2Operators[Current], other: Uncertain[Time] | Time
    ) -> UncertainVector2[Charge]: ...
    @overload
    def __mul__(
        self: _UncertainVector2Operators[Current], other: Uncertain[Voltage] | Voltage
    ) -> UncertainVector2[Power]: ...
    @overload
    def __mul__(
        self: _UncertainVector2Operators[CurrentDensity], other: Uncertain[Area] | Area
    ) -> UncertainVector2[Current]: ...
    @overload
    def __mul__(
        self: _UncertainVector2Operators[CurrentDensity],
        other: Uncertain[ElectricalResistivity] | ElectricalResistivity,
    ) -> UncertainVector2[ElectricFieldStrength]: ...
    @overload
    def __mul__(
        self: _UncertainVector2Operators[CurrentDensity],
        other: Uncertain[Inductance] | Inductance,
    ) -> UncertainVector2[MagneticFluxDensity]: ...
    @overload
    def __mul__(
        self: _UncertainVector2Operators[CurrentDensity],
        other: Uncertain[Length] | Length,
    ) -> UncertainVector2[MagneticFieldStrength]: ...
    @overload
    def __mul__(
        self: _UncertainVector2Operators[CurrentDensity],
        other: Uncertain[MagneticFlux] | MagneticFlux,
    ) -> UncertainVector2[SurfaceTension]: ...
    @overload
    def __mul__(
        self: _UncertainVector2Operators[CurrentDensity],
        other: Uncertain[Proportion] | Proportion,
    ) -> UncertainVector2[CurrentDensity]: ...
    @overload
    def __mul__(
        self: _UncertainVector2Operators[CurrentDensity], other: Uncertain[Time] | Time
    ) -> UncertainVector2[SurfaceChargeDensity]: ...
    @overload
    def __mul__(
        self: _UncertainVector2Operators[CurrentDensity],
        other: Uncertain[Voltage] | Voltage,
    ) -> UncertainVector2[HeatFlux]: ...
    @overload
    def __mul__(
        self: _UncertainVector2Operators[ElectricFieldStrength],
        other: Uncertain[Capacitance] | Capacitance,
    ) -> UncertainVector2[LinearChargeDensity]: ...
    @overload
    def __mul__(
        self: _UncertainVector2Operators[ElectricFieldStrength],
        other: Uncertain[Charge] | Charge,
    ) -> UncertainVector2[Force]: ...
    @overload
    def __mul__(
        self: _UncertainVector2Operators[ElectricFieldStrength],
        other: Uncertain[Conductance] | Conductance,
    ) -> UncertainVector2[MagneticFieldStrength]: ...
    @overload
    def __mul__(
        self: _UncertainVector2Operators[ElectricFieldStrength],
        other: Uncertain[ElectricFieldStrength] | ElectricFieldStrength,
    ) -> UncertainVector2[ElectricFieldStrengthSquared]: ...
    @overload
    def __mul__(
        self: _UncertainVector2Operators[ElectricFieldStrength],
        other: Uncertain[ElectricFluxDensity] | ElectricFluxDensity,
    ) -> UncertainVector2[EnergyDensity]: ...
    @overload
    def __mul__(
        self: _UncertainVector2Operators[ElectricFieldStrength],
        other: Uncertain[ElectricalConductivity] | ElectricalConductivity,
    ) -> UncertainVector2[CurrentDensity]: ...
    @overload
    def __mul__(
        self: _UncertainVector2Operators[ElectricFieldStrength],
        other: Uncertain[Length] | Length,
    ) -> UncertainVector2[Voltage]: ...
    @overload
    def __mul__(
        self: _UncertainVector2Operators[ElectricFieldStrength],
        other: Uncertain[LinearChargeDensity] | LinearChargeDensity,
    ) -> UncertainVector2[SurfaceTension]: ...
    @overload
    def __mul__(
        self: _UncertainVector2Operators[ElectricFieldStrength],
        other: Uncertain[MagneticFieldStrength] | MagneticFieldStrength,
    ) -> UncertainVector2[HeatFlux]: ...
    @overload
    def __mul__(
        self: _UncertainVector2Operators[ElectricFieldStrength],
        other: Uncertain[Permittivity] | Permittivity,
    ) -> UncertainVector2[ElectricFluxDensity]: ...
    @overload
    def __mul__(
        self: _UncertainVector2Operators[ElectricFieldStrength],
        other: Uncertain[Proportion] | Proportion,
    ) -> UncertainVector2[ElectricFieldStrength]: ...
    @overload
    def __mul__(
        self: _UncertainVector2Operators[ElectricFieldStrength],
        other: Uncertain[SpecificCharge] | SpecificCharge,
    ) -> UncertainVector2[Acceleration]: ...
    @overload
    def __mul__(
        self: _UncertainVector2Operators[ElectricFieldStrength],
        other: Uncertain[SpecificCurrent] | SpecificCurrent,
    ) -> UncertainVector2[Jerk]: ...
    @overload
    def __mul__(
        self: _UncertainVector2Operators[ElectricFluxDensity],
        other: Uncertain[Area] | Area,
    ) -> UncertainVector2[Charge]: ...
    @overload
    def __mul__(
        self: _UncertainVector2Operators[ElectricFluxDensity],
        other: Uncertain[ElectricFieldStrength] | ElectricFieldStrength,
    ) -> UncertainVector2[EnergyDensity]: ...
    @overload
    def __mul__(
        self: _UncertainVector2Operators[ElectricFluxDensity],
        other: Uncertain[Proportion] | Proportion,
    ) -> UncertainVector2[ElectricFluxDensity]: ...
    @overload
    def __mul__(
        self: _UncertainVector2Operators[FirstMomentOfMass],
        other: Uncertain[Acceleration] | Acceleration,
    ) -> UncertainVector2[Energy]: ...
    @overload
    def __mul__(
        self: _UncertainVector2Operators[FirstMomentOfMass],
        other: Uncertain[AngularVelocity] | AngularVelocity,
    ) -> UncertainVector2[Momentum]: ...
    @overload
    def __mul__(
        self: _UncertainVector2Operators[FirstMomentOfMass],
        other: Uncertain[FrequencySquared] | FrequencySquared,
    ) -> UncertainVector2[Force]: ...
    @overload
    def __mul__(
        self: _UncertainVector2Operators[FirstMomentOfMass],
        other: Uncertain[Jerk] | Jerk,
    ) -> UncertainVector2[Power]: ...
    @overload
    def __mul__(
        self: _UncertainVector2Operators[FirstMomentOfMass],
        other: Uncertain[Length] | Length,
    ) -> UncertainVector2[MomentOfInertia]: ...
    @overload
    def __mul__(
        self: _UncertainVector2Operators[FirstMomentOfMass],
        other: Uncertain[Proportion] | Proportion,
    ) -> UncertainVector2[FirstMomentOfMass]: ...
    @overload
    def __mul__(
        self: _UncertainVector2Operators[FirstMomentOfMass],
        other: Uncertain[SpecificActivity] | SpecificActivity,
    ) -> UncertainVector2[Velocity]: ...
    @overload
    def __mul__(
        self: _UncertainVector2Operators[FirstMomentOfMass],
        other: Uncertain[SurfaceActivity] | SurfaceActivity,
    ) -> UncertainVector2[DynamicViscosity]: ...
    @overload
    def __mul__(
        self: _UncertainVector2Operators[Force], other: Uncertain[Length] | Length
    ) -> UncertainVector2[Energy]: ...
    @overload
    def __mul__(
        self: _UncertainVector2Operators[Force],
        other: Uncertain[Proportion] | Proportion,
    ) -> UncertainVector2[Force]: ...
    @overload
    def __mul__(
        self: _UncertainVector2Operators[Force],
        other: Uncertain[SpecificActivity] | SpecificActivity,
    ) -> UncertainVector2[Jerk]: ...
    @overload
    def __mul__(
        self: _UncertainVector2Operators[Force], other: Uncertain[Time] | Time
    ) -> UncertainVector2[Impulse]: ...
    @overload
    def __mul__(
        self: _UncertainVector2Operators[Force],
        other: Uncertain[TimeSquared] | TimeSquared,
    ) -> UncertainVector2[FirstMomentOfMass]: ...
    @overload
    def __mul__(
        self: _UncertainVector2Operators[Force], other: Uncertain[Velocity] | Velocity
    ) -> UncertainVector2[Power]: ...
    @overload
    def __mul__(
        self: _UncertainVector2Operators[Impulse],
        other: Uncertain[Acceleration] | Acceleration,
    ) -> UncertainVector2[Power]: ...
    @overload
    def __mul__(
        self: _UncertainVector2Operators[Impulse],
        other: Uncertain[Frequency] | Frequency,
    ) -> UncertainVector2[Force]: ...
    @overload
    def __mul__(
        self: _UncertainVector2Operators[Impulse],
        other: Uncertain[Proportion] | Proportion,
    ) -> UncertainVector2[Impulse]: ...
    @overload
    def __mul__(
        self: _UncertainVector2Operators[Impulse],
        other: Uncertain[ReciprocalArea] | ReciprocalArea,
    ) -> UncertainVector2[DynamicViscosity]: ...
    @overload
    def __mul__(
        self: _UncertainVector2Operators[Impulse],
        other: Uncertain[SpecificActivity] | SpecificActivity,
    ) -> UncertainVector2[Acceleration]: ...
    @overload
    def __mul__(
        self: _UncertainVector2Operators[Impulse], other: Uncertain[Time] | Time
    ) -> UncertainVector2[FirstMomentOfMass]: ...
    @overload
    def __mul__(
        self: _UncertainVector2Operators[Impulse], other: Uncertain[Velocity] | Velocity
    ) -> UncertainVector2[Energy]: ...
    @overload
    def __mul__(
        self: _UncertainVector2Operators[Jerk],
        other: Uncertain[FirstMomentOfMass] | FirstMomentOfMass,
    ) -> UncertainVector2[Power]: ...
    @overload
    def __mul__(
        self: _UncertainVector2Operators[Jerk], other: Uncertain[Frequency] | Frequency
    ) -> UncertainVector2[Snap]: ...
    @overload
    def __mul__(
        self: _UncertainVector2Operators[Jerk], other: Uncertain[Length] | Length
    ) -> UncertainVector2[SpecificPower]: ...
    @overload
    def __mul__(
        self: _UncertainVector2Operators[Jerk],
        other: Uncertain[Proportion] | Proportion,
    ) -> UncertainVector2[Jerk]: ...
    @overload
    def __mul__(
        self: _UncertainVector2Operators[Jerk], other: Uncertain[Time] | Time
    ) -> UncertainVector2[Acceleration]: ...
    @overload
    def __mul__(
        self: _UncertainVector2Operators[Jerk], other: Uncertain[TimeCubed] | TimeCubed
    ) -> UncertainVector2[Length]: ...
    @overload
    def __mul__(
        self: _UncertainVector2Operators[Jerk],
        other: Uncertain[TimeSquared] | TimeSquared,
    ) -> UncertainVector2[Velocity]: ...
    @overload
    def __mul__(
        self: _UncertainVector2Operators[Length],
        other: Uncertain[Acceleration] | Acceleration,
    ) -> UncertainVector2[SpecificEnergy]: ...
    @overload
    def __mul__(
        self: _UncertainVector2Operators[Length],
        other: Uncertain[ActivityConcentration] | ActivityConcentration,
    ) -> UncertainVector2[SurfaceActivity]: ...
    @overload
    def __mul__(
        self: _UncertainVector2Operators[Length],
        other: Uncertain[AngularAcceleration] | AngularAcceleration,
    ) -> UncertainVector2[Acceleration]: ...
    @overload
    def __mul__(
        self: _UncertainVector2Operators[Length],
        other: Uncertain[AngularDisplacement] | AngularDisplacement,
    ) -> UncertainVector2[Length]: ...
    @overload
    def __mul__(
        self: _UncertainVector2Operators[Length],
        other: Uncertain[AngularJerk] | AngularJerk,
    ) -> UncertainVector2[Jerk]: ...
    @overload
    def __mul__(
        self: _UncertainVector2Operators[Length],
        other: Uncertain[AngularVelocity] | AngularVelocity,
    ) -> UncertainVector2[Velocity]: ...
    @overload
    def __mul__(
        self: _UncertainVector2Operators[Length],
        other: Uncertain[AngularVelocitySquared] | AngularVelocitySquared,
    ) -> UncertainVector2[Acceleration]: ...
    @overload
    def __mul__(
        self: _UncertainVector2Operators[Length], other: Uncertain[Area] | Area
    ) -> UncertainVector2[Volume]: ...
    @overload
    def __mul__(
        self: _UncertainVector2Operators[Length],
        other: Uncertain[CurrentDensity] | CurrentDensity,
    ) -> UncertainVector2[MagneticFieldStrength]: ...
    @overload
    def __mul__(
        self: _UncertainVector2Operators[Length],
        other: Uncertain[DynamicViscosity] | DynamicViscosity,
    ) -> UncertainVector2[MassFlowRate]: ...
    @overload
    def __mul__(
        self: _UncertainVector2Operators[Length],
        other: Uncertain[ElectricFieldStrength] | ElectricFieldStrength,
    ) -> UncertainVector2[Voltage]: ...
    @overload
    def __mul__(
        self: _UncertainVector2Operators[Length],
        other: Uncertain[ElectricalConductivity] | ElectricalConductivity,
    ) -> UncertainVector2[Conductance]: ...
    @overload
    def __mul__(
        self: _UncertainVector2Operators[Length],
        other: Uncertain[EnergyDensity] | EnergyDensity,
    ) -> UncertainVector2[SurfaceTension]: ...
    @overload
    def __mul__(
        self: _UncertainVector2Operators[Length],
        other: Uncertain[FirstMomentOfMass] | FirstMomentOfMass,
    ) -> UncertainVector2[MomentOfInertia]: ...
    @overload
    def __mul__(
        self: _UncertainVector2Operators[Length], other: Uncertain[Force] | Force
    ) -> UncertainVector2[Energy]: ...
    @overload
    def __mul__(
        self: _UncertainVector2Operators[Length],
        other: Uncertain[Frequency] | Frequency,
    ) -> UncertainVector2[Velocity]: ...
    @overload
    def __mul__(
        self: _UncertainVector2Operators[Length],
        other: Uncertain[FrequencyDrift] | FrequencyDrift,
    ) -> UncertainVector2[Acceleration]: ...
    @overload
    def __mul__(
        self: _UncertainVector2Operators[Length],
        other: Uncertain[FrequencySquared] | FrequencySquared,
    ) -> UncertainVector2[Acceleration]: ...
    @overload
    def __mul__(
        self: _UncertainVector2Operators[Length],
        other: Uncertain[FuelConsumption] | FuelConsumption,
    ) -> UncertainVector2[Volume]: ...
    @overload
    def __mul__(
        self: _UncertainVector2Operators[Length], other: Uncertain[Jerk] | Jerk
    ) -> UncertainVector2[SpecificPower]: ...
    @overload
    def __mul__(
        self: _UncertainVector2Operators[Length],
        other: Uncertain[KinematicViscosity] | KinematicViscosity,
    ) -> UncertainVector2[VolumetricFlowRate]: ...
    @overload
    def __mul__(
        self: _UncertainVector2Operators[Length], other: Uncertain[Length] | Length
    ) -> UncertainVector2[Area]: ...
    @overload
    def __mul__(
        self: _UncertainVector2Operators[Length],
        other: Uncertain[LinearChargeDensity] | LinearChargeDensity,
    ) -> UncertainVector2[Charge]: ...
    @overload
    def __mul__(
        self: _UncertainVector2Operators[Length],
        other: Uncertain[MagneticFieldStrength] | MagneticFieldStrength,
    ) -> UncertainVector2[Current]: ...
    @overload
    def __mul__(
        self: _UncertainVector2Operators[Length], other: Uncertain[Mass] | Mass
    ) -> UncertainVector2[FirstMomentOfMass]: ...
    @overload
    def __mul__(
        self: _UncertainVector2Operators[Length],
        other: Uncertain[Permeability] | Permeability,
    ) -> UncertainVector2[Inductance]: ...
    @overload
    def __mul__(
        self: _UncertainVector2Operators[Length],
        other: Uncertain[Permittivity] | Permittivity,
    ) -> UncertainVector2[Capacitance]: ...
    @overload
    def __mul__(
        self: _UncertainVector2Operators[Length], other: Uncertain[Pressure] | Pressure
    ) -> UncertainVector2[SurfaceTension]: ...
    @overload
    def __mul__(
        self: _UncertainVector2Operators[Length],
        other: Uncertain[Proportion] | Proportion,
    ) -> UncertainVector2[Length]: ...
    @overload
    def __mul__(
        self: _UncertainVector2Operators[Length],
        other: Uncertain[Resistance] | Resistance,
    ) -> UncertainVector2[ElectricalResistivity]: ...
    @overload
    def __mul__(
        self: _UncertainVector2Operators[Length],
        other: Uncertain[ResistancePerLength] | ResistancePerLength,
    ) -> UncertainVector2[Resistance]: ...
    @overload
    def __mul__(
        self: _UncertainVector2Operators[Length],
        other: Uncertain[SurfaceChargeDensity] | SurfaceChargeDensity,
    ) -> UncertainVector2[LinearChargeDensity]: ...
    @overload
    def __mul__(
        self: _UncertainVector2Operators[Length],
        other: Uncertain[SurfaceTension] | SurfaceTension,
    ) -> UncertainVector2[Force]: ...
    @overload
    def __mul__(
        self: _UncertainVector2Operators[Length],
        other: Uncertain[TemperatureDelta] | TemperatureDelta,
    ) -> UncertainVector2[LengthTemperature]: ...
    @overload
    def __mul__(
        self: _UncertainVector2Operators[Length],
        other: Uncertain[TemperatureGradient] | TemperatureGradient,
    ) -> UncertainVector2[TemperatureDelta]: ...
    @overload
    def __mul__(
        self: _UncertainVector2Operators[Length],
        other: Uncertain[ThermalConductivity] | ThermalConductivity,
    ) -> UncertainVector2[ThermalConductance]: ...
    @overload
    def __mul__(
        self: _UncertainVector2Operators[Length], other: Uncertain[Velocity] | Velocity
    ) -> UncertainVector2[KinematicViscosity]: ...
    @overload
    def __mul__(
        self: _UncertainVector2Operators[Length],
        other: Uncertain[VolumeChargeDensity] | VolumeChargeDensity,
    ) -> UncertainVector2[SurfaceChargeDensity]: ...
    @overload
    def __mul__(
        self: _UncertainVector2Operators[MagneticFieldStrength],
        other: Uncertain[ElectricFieldStrength] | ElectricFieldStrength,
    ) -> UncertainVector2[HeatFlux]: ...
    @overload
    def __mul__(
        self: _UncertainVector2Operators[MagneticFieldStrength],
        other: Uncertain[ElectricalResistivity] | ElectricalResistivity,
    ) -> UncertainVector2[Voltage]: ...
    @overload
    def __mul__(
        self: _UncertainVector2Operators[MagneticFieldStrength],
        other: Uncertain[Length] | Length,
    ) -> UncertainVector2[Current]: ...
    @overload
    def __mul__(
        self: _UncertainVector2Operators[MagneticFieldStrength],
        other: Uncertain[MagneticFlux] | MagneticFlux,
    ) -> UncertainVector2[Force]: ...
    @overload
    def __mul__(
        self: _UncertainVector2Operators[MagneticFieldStrength],
        other: Uncertain[MagneticFluxDensity] | MagneticFluxDensity,
    ) -> UncertainVector2[EnergyDensity]: ...
    @overload
    def __mul__(
        self: _UncertainVector2Operators[MagneticFieldStrength],
        other: Uncertain[Permeability] | Permeability,
    ) -> UncertainVector2[MagneticFluxDensity]: ...
    @overload
    def __mul__(
        self: _UncertainVector2Operators[MagneticFieldStrength],
        other: Uncertain[Proportion] | Proportion,
    ) -> UncertainVector2[MagneticFieldStrength]: ...
    @overload
    def __mul__(
        self: _UncertainVector2Operators[MagneticFieldStrength],
        other: Uncertain[Resistance] | Resistance,
    ) -> UncertainVector2[ElectricFieldStrength]: ...
    @overload
    def __mul__(
        self: _UncertainVector2Operators[MagneticFieldStrength],
        other: Uncertain[Time] | Time,
    ) -> UncertainVector2[LinearChargeDensity]: ...
    @overload
    def __mul__(
        self: _UncertainVector2Operators[MagneticFluxDensity],
        other: Uncertain[Area] | Area,
    ) -> UncertainVector2[MagneticFlux]: ...
    @overload
    def __mul__(
        self: _UncertainVector2Operators[MagneticFluxDensity],
        other: Uncertain[Charge] | Charge,
    ) -> UncertainVector2[MassFlowRate]: ...
    @overload
    def __mul__(
        self: _UncertainVector2Operators[MagneticFluxDensity],
        other: Uncertain[Conductance] | Conductance,
    ) -> UncertainVector2[SurfaceChargeDensity]: ...
    @overload
    def __mul__(
        self: _UncertainVector2Operators[MagneticFluxDensity],
        other: Uncertain[Current] | Current,
    ) -> UncertainVector2[SurfaceTension]: ...
    @overload
    def __mul__(
        self: _UncertainVector2Operators[MagneticFluxDensity],
        other: Uncertain[ElectricalConductivity] | ElectricalConductivity,
    ) -> UncertainVector2[VolumeChargeDensity]: ...
    @overload
    def __mul__(
        self: _UncertainVector2Operators[MagneticFluxDensity],
        other: Uncertain[KinematicViscosity] | KinematicViscosity,
    ) -> UncertainVector2[Voltage]: ...
    @overload
    def __mul__(
        self: _UncertainVector2Operators[MagneticFluxDensity],
        other: Uncertain[LinearChargeDensity] | LinearChargeDensity,
    ) -> UncertainVector2[DynamicViscosity]: ...
    @overload
    def __mul__(
        self: _UncertainVector2Operators[MagneticFluxDensity],
        other: Uncertain[MagneticFieldStrength] | MagneticFieldStrength,
    ) -> UncertainVector2[EnergyDensity]: ...
    @overload
    def __mul__(
        self: _UncertainVector2Operators[MagneticFluxDensity],
        other: Uncertain[Proportion] | Proportion,
    ) -> UncertainVector2[MagneticFluxDensity]: ...
    @overload
    def __mul__(
        self: _UncertainVector2Operators[MagneticFluxDensity],
        other: Uncertain[SpecificCharge] | SpecificCharge,
    ) -> UncertainVector2[Frequency]: ...
    @overload
    def __mul__(
        self: _UncertainVector2Operators[MagneticFluxDensity],
        other: Uncertain[SpecificCurrent] | SpecificCurrent,
    ) -> UncertainVector2[FrequencySquared]: ...
    @overload
    def __mul__(
        self: _UncertainVector2Operators[MagneticFluxDensity],
        other: Uncertain[Velocity] | Velocity,
    ) -> UncertainVector2[ElectricFieldStrength]: ...
    @overload
    def __mul__(
        self: _UncertainVector2Operators[Magnetization],
        other: Uncertain[Proportion] | Proportion,
    ) -> UncertainVector2[Magnetization]: ...
    @overload
    def __mul__(
        self: _UncertainVector2Operators[Momentum],
        other: Uncertain[Acceleration] | Acceleration,
    ) -> UncertainVector2[Power]: ...
    @overload
    def __mul__(
        self: _UncertainVector2Operators[Momentum],
        other: Uncertain[AngularVelocity] | AngularVelocity,
    ) -> UncertainVector2[Force]: ...
    @overload
    def __mul__(
        self: _UncertainVector2Operators[Momentum],
        other: Uncertain[Frequency] | Frequency,
    ) -> UncertainVector2[Force]: ...
    @overload
    def __mul__(
        self: _UncertainVector2Operators[Momentum],
        other: Uncertain[Proportion] | Proportion,
    ) -> UncertainVector2[Momentum]: ...
    @overload
    def __mul__(
        self: _UncertainVector2Operators[Momentum],
        other: Uncertain[ReciprocalArea] | ReciprocalArea,
    ) -> UncertainVector2[DynamicViscosity]: ...
    @overload
    def __mul__(
        self: _UncertainVector2Operators[Momentum],
        other: Uncertain[SpecificActivity] | SpecificActivity,
    ) -> UncertainVector2[Acceleration]: ...
    @overload
    def __mul__(
        self: _UncertainVector2Operators[Momentum], other: Uncertain[Time] | Time
    ) -> UncertainVector2[FirstMomentOfMass]: ...
    @overload
    def __mul__(
        self: _UncertainVector2Operators[Momentum],
        other: Uncertain[Velocity] | Velocity,
    ) -> UncertainVector2[Energy]: ...
    @overload
    def __mul__(
        self: _UncertainVector2Operators[Snap],
        other: Uncertain[Proportion] | Proportion,
    ) -> UncertainVector2[Snap]: ...
    @overload
    def __mul__(
        self: _UncertainVector2Operators[Snap], other: Uncertain[Time] | Time
    ) -> UncertainVector2[Jerk]: ...
    @overload
    def __mul__(
        self: _UncertainVector2Operators[Snap], other: Uncertain[TimeCubed] | TimeCubed
    ) -> UncertainVector2[Velocity]: ...
    @overload
    def __mul__(
        self: _UncertainVector2Operators[Snap],
        other: Uncertain[TimeFourthPower] | TimeFourthPower,
    ) -> UncertainVector2[Length]: ...
    @overload
    def __mul__(
        self: _UncertainVector2Operators[Snap],
        other: Uncertain[TimeSquared] | TimeSquared,
    ) -> UncertainVector2[Acceleration]: ...
    @overload
    def __mul__(
        self: _UncertainVector2Operators[TemperatureGradient],
        other: Uncertain[Area] | Area,
    ) -> UncertainVector2[LengthTemperature]: ...
    @overload
    def __mul__(
        self: _UncertainVector2Operators[TemperatureGradient],
        other: Uncertain[HeatCapacity] | HeatCapacity,
    ) -> UncertainVector2[Force]: ...
    @overload
    def __mul__(
        self: _UncertainVector2Operators[TemperatureGradient],
        other: Uncertain[Length] | Length,
    ) -> UncertainVector2[TemperatureDelta]: ...
    @overload
    def __mul__(
        self: _UncertainVector2Operators[TemperatureGradient],
        other: Uncertain[Proportion] | Proportion,
    ) -> UncertainVector2[TemperatureGradient]: ...
    @overload
    def __mul__(
        self: _UncertainVector2Operators[TemperatureGradient],
        other: Uncertain[SpecificHeatCapacity] | SpecificHeatCapacity,
    ) -> UncertainVector2[Acceleration]: ...
    @overload
    def __mul__(
        self: _UncertainVector2Operators[TemperatureGradient],
        other: Uncertain[ThermalConductivity] | ThermalConductivity,
    ) -> UncertainVector2[HeatFlux]: ...
    @overload
    def __mul__(
        self: _UncertainVector2Operators[TemperatureGradient],
        other: Uncertain[Velocity] | Velocity,
    ) -> UncertainVector2[HeatingRate]: ...
    @overload
    def __mul__(
        self: _UncertainVector2Operators[Torque],
        other: Uncertain[AngularDisplacement] | AngularDisplacement,
    ) -> UncertainVector2[Energy]: ...
    @overload
    def __mul__(
        self: _UncertainVector2Operators[Torque],
        other: Uncertain[AngularVelocity] | AngularVelocity,
    ) -> UncertainVector2[Power]: ...
    @overload
    def __mul__(
        self: _UncertainVector2Operators[Torque],
        other: Uncertain[Proportion] | Proportion,
    ) -> UncertainVector2[Torque]: ...
    @overload
    def __mul__(
        self: _UncertainVector2Operators[Torque], other: Uncertain[Time] | Time
    ) -> UncertainVector2[AngularMomentum]: ...
    @overload
    def __mul__(
        self: _UncertainVector2Operators[Velocity],
        other: Uncertain[Acceleration] | Acceleration,
    ) -> UncertainVector2[SpecificPower]: ...
    @overload
    def __mul__(
        self: _UncertainVector2Operators[Velocity],
        other: Uncertain[AngularVelocity] | AngularVelocity,
    ) -> UncertainVector2[Acceleration]: ...
    @overload
    def __mul__(
        self: _UncertainVector2Operators[Velocity], other: Uncertain[Area] | Area
    ) -> UncertainVector2[VolumetricFlowRate]: ...
    @overload
    def __mul__(
        self: _UncertainVector2Operators[Velocity],
        other: Uncertain[DynamicViscosity] | DynamicViscosity,
    ) -> UncertainVector2[SurfaceTension]: ...
    @overload
    def __mul__(
        self: _UncertainVector2Operators[Velocity],
        other: Uncertain[EnergyDensity] | EnergyDensity,
    ) -> UncertainVector2[HeatFlux]: ...
    @overload
    def __mul__(
        self: _UncertainVector2Operators[Velocity], other: Uncertain[Force] | Force
    ) -> UncertainVector2[Power]: ...
    @overload
    def __mul__(
        self: _UncertainVector2Operators[Velocity],
        other: Uncertain[Frequency] | Frequency,
    ) -> UncertainVector2[Acceleration]: ...
    @overload
    def __mul__(
        self: _UncertainVector2Operators[Velocity],
        other: Uncertain[FrequencySquared] | FrequencySquared,
    ) -> UncertainVector2[Jerk]: ...
    @overload
    def __mul__(
        self: _UncertainVector2Operators[Velocity], other: Uncertain[Impulse] | Impulse
    ) -> UncertainVector2[Energy]: ...
    @overload
    def __mul__(
        self: _UncertainVector2Operators[Velocity],
        other: Uncertain[Inductance] | Inductance,
    ) -> UncertainVector2[ElectricalResistivity]: ...
    @overload
    def __mul__(
        self: _UncertainVector2Operators[Velocity], other: Uncertain[Length] | Length
    ) -> UncertainVector2[KinematicViscosity]: ...
    @overload
    def __mul__(
        self: _UncertainVector2Operators[Velocity],
        other: Uncertain[LinearChargeDensity] | LinearChargeDensity,
    ) -> UncertainVector2[Current]: ...
    @overload
    def __mul__(
        self: _UncertainVector2Operators[Velocity],
        other: Uncertain[MagneticFluxDensity] | MagneticFluxDensity,
    ) -> UncertainVector2[ElectricFieldStrength]: ...
    @overload
    def __mul__(
        self: _UncertainVector2Operators[Velocity], other: Uncertain[Mass] | Mass
    ) -> UncertainVector2[Momentum]: ...
    @overload
    def __mul__(
        self: _UncertainVector2Operators[Velocity],
        other: Uncertain[MassFlowRate] | MassFlowRate,
    ) -> UncertainVector2[Force]: ...
    @overload
    def __mul__(
        self: _UncertainVector2Operators[Velocity],
        other: Uncertain[Momentum] | Momentum,
    ) -> UncertainVector2[Energy]: ...
    @overload
    def __mul__(
        self: _UncertainVector2Operators[Velocity],
        other: Uncertain[Permeability] | Permeability,
    ) -> UncertainVector2[Resistance]: ...
    @overload
    def __mul__(
        self: _UncertainVector2Operators[Velocity],
        other: Uncertain[Permittivity] | Permittivity,
    ) -> UncertainVector2[Conductance]: ...
    @overload
    def __mul__(
        self: _UncertainVector2Operators[Velocity],
        other: Uncertain[Pressure] | Pressure,
    ) -> UncertainVector2[HeatFlux]: ...
    @overload
    def __mul__(
        self: _UncertainVector2Operators[Velocity],
        other: Uncertain[Proportion] | Proportion,
    ) -> UncertainVector2[Velocity]: ...
    @overload
    def __mul__(
        self: _UncertainVector2Operators[Velocity],
        other: Uncertain[SurfaceChargeDensity] | SurfaceChargeDensity,
    ) -> UncertainVector2[MagneticFieldStrength]: ...
    @overload
    def __mul__(
        self: _UncertainVector2Operators[Velocity],
        other: Uncertain[TemperatureGradient] | TemperatureGradient,
    ) -> UncertainVector2[HeatingRate]: ...
    @overload
    def __mul__(
        self: _UncertainVector2Operators[Velocity], other: Uncertain[Time] | Time
    ) -> UncertainVector2[Length]: ...
    @overload
    def __mul__(
        self: _UncertainVector2Operators[Velocity],
        other: Uncertain[Velocity] | Velocity,
    ) -> UncertainVector2[VelocitySquared]: ...
    @overload
    def __mul__(
        self: _UncertainVector2Operators[Velocity],
        other: Uncertain[VolumeChargeDensity] | VolumeChargeDensity,
    ) -> UncertainVector2[CurrentDensity]: ...
    @overload
    def __mul__(
        self: _UncertainVector2Operators[Voltage],
        other: Uncertain[Capacitance] | Capacitance,
    ) -> UncertainVector2[Charge]: ...
    @overload
    def __mul__(
        self: _UncertainVector2Operators[Voltage], other: Uncertain[Charge] | Charge
    ) -> UncertainVector2[Energy]: ...
    @overload
    def __mul__(
        self: _UncertainVector2Operators[Voltage],
        other: Uncertain[Conductance] | Conductance,
    ) -> UncertainVector2[Current]: ...
    @overload
    def __mul__(
        self: _UncertainVector2Operators[Voltage], other: Uncertain[Current] | Current
    ) -> UncertainVector2[Power]: ...
    @overload
    def __mul__(
        self: _UncertainVector2Operators[Voltage],
        other: Uncertain[CurrentDensity] | CurrentDensity,
    ) -> UncertainVector2[HeatFlux]: ...
    @overload
    def __mul__(
        self: _UncertainVector2Operators[Voltage],
        other: Uncertain[ElectricalConductivity] | ElectricalConductivity,
    ) -> UncertainVector2[MagneticFieldStrength]: ...
    @overload
    def __mul__(
        self: _UncertainVector2Operators[Voltage],
        other: Uncertain[LinearChargeDensity] | LinearChargeDensity,
    ) -> UncertainVector2[Force]: ...
    @overload
    def __mul__(
        self: _UncertainVector2Operators[Voltage],
        other: Uncertain[MolarCharge] | MolarCharge,
    ) -> UncertainVector2[MolarEnergy]: ...
    @overload
    def __mul__(
        self: _UncertainVector2Operators[Voltage],
        other: Uncertain[Permittivity] | Permittivity,
    ) -> UncertainVector2[LinearChargeDensity]: ...
    @overload
    def __mul__(
        self: _UncertainVector2Operators[Voltage],
        other: Uncertain[Proportion] | Proportion,
    ) -> UncertainVector2[Voltage]: ...
    @overload
    def __mul__(
        self: _UncertainVector2Operators[Voltage],
        other: Uncertain[SpecificCurrent] | SpecificCurrent,
    ) -> UncertainVector2[SpecificPower]: ...
    @overload
    def __mul__(
        self: _UncertainVector2Operators[Voltage],
        other: Uncertain[SurfaceChargeDensity] | SurfaceChargeDensity,
    ) -> UncertainVector2[SurfaceTension]: ...
    @overload
    def __mul__(
        self: _UncertainVector2Operators[Voltage], other: Uncertain[Time] | Time
    ) -> UncertainVector2[MagneticFlux]: ...
    @overload
    def __mul__(
        self: _UncertainVector2Operators[Voltage], other: Uncertain[Voltage] | Voltage
    ) -> UncertainVector2[VoltageSquared]: ...
    @overload
    def __mul__(self, other: Numeric | Proportion) -> Self: ...
    def __mul__(self, other: Any) -> Any:
        return self._operate("__mul__", other)

    @overload
    def __rmul__(
        self: _UncertainVector2Operators[Acceleration],
        other: Uncertain[DynamicViscosity] | DynamicViscosity,
    ) -> UncertainVector2[HeatFlux]: ...
    @overload
    def __rmul__(
        self: _UncertainVector2Operators[Acceleration],
        other: Uncertain[FirstMomentOfMass] | FirstMomentOfMass,
    ) -> UncertainVector2[Energy]: ...
    @overload
    def __rmul__(
        self: _UncertainVector2Operators[Acceleration],
        other: Uncertain[Frequency] | Frequency,
    ) -> UncertainVector2[Jerk]: ...
    @overload
    def __rmul__(
        self: _UncertainVector2Operators[Acceleration],
        other: Uncertain[FrequencySquared] | FrequencySquared,
    ) -> UncertainVector2[Snap]: ...
    @overload
    def __rmul__(
        self: _UncertainVector2Operators[Acceleration],
        other: Uncertain[Impulse] | Impulse,
    ) -> UncertainVector2[Power]: ...
    @overload
    def __rmul__(
        self: _UncertainVector2Operators[Acceleration],
        other: Uncertain[Length] | Length,
    ) -> UncertainVector2[SpecificEnergy]: ...
    @overload
    def __rmul__(
        self: _UncertainVector2Operators[Acceleration], other: Uncertain[Mass] | Mass
    ) -> UncertainVector2[Force]: ...
    @overload
    def __rmul__(
        self: _UncertainVector2Operators[Acceleration],
        other: Uncertain[Momentum] | Momentum,
    ) -> UncertainVector2[Power]: ...
    @overload
    def __rmul__(
        self: _UncertainVector2Operators[Acceleration],
        other: Uncertain[Proportion] | Proportion,
    ) -> UncertainVector2[Acceleration]: ...
    @overload
    def __rmul__(
        self: _UncertainVector2Operators[Acceleration], other: Uncertain[Time] | Time
    ) -> UncertainVector2[Velocity]: ...
    @overload
    def __rmul__(
        self: _UncertainVector2Operators[Acceleration],
        other: Uncertain[TimeSquared] | TimeSquared,
    ) -> UncertainVector2[Length]: ...
    @overload
    def __rmul__(
        self: _UncertainVector2Operators[Acceleration],
        other: Uncertain[Velocity] | Velocity,
    ) -> UncertainVector2[SpecificPower]: ...
    @overload
    def __rmul__(
        self: _UncertainVector2Operators[AngularAcceleration],
        other: Uncertain[AngularDisplacement] | AngularDisplacement,
    ) -> UncertainVector2[AngularVelocitySquared]: ...
    @overload
    def __rmul__(
        self: _UncertainVector2Operators[AngularAcceleration],
        other: Uncertain[AngularMomentum] | AngularMomentum,
    ) -> UncertainVector2[Power]: ...
    @overload
    def __rmul__(
        self: _UncertainVector2Operators[AngularAcceleration],
        other: Uncertain[Frequency] | Frequency,
    ) -> UncertainVector2[AngularJerk]: ...
    @overload
    def __rmul__(
        self: _UncertainVector2Operators[AngularAcceleration],
        other: Uncertain[Length] | Length,
    ) -> UncertainVector2[Acceleration]: ...
    @overload
    def __rmul__(
        self: _UncertainVector2Operators[AngularAcceleration],
        other: Uncertain[MomentOfInertia] | MomentOfInertia,
    ) -> UncertainVector2[Torque]: ...
    @overload
    def __rmul__(
        self: _UncertainVector2Operators[AngularAcceleration],
        other: Uncertain[Proportion] | Proportion,
    ) -> UncertainVector2[AngularAcceleration]: ...
    @overload
    def __rmul__(
        self: _UncertainVector2Operators[AngularAcceleration],
        other: Uncertain[Time] | Time,
    ) -> UncertainVector2[AngularVelocity]: ...
    @overload
    def __rmul__(
        self: _UncertainVector2Operators[AngularAcceleration],
        other: Uncertain[TimeSquared] | TimeSquared,
    ) -> UncertainVector2[AngularDisplacement]: ...
    @overload
    def __rmul__(
        self: _UncertainVector2Operators[AngularMomentum],
        other: Uncertain[AngularAcceleration] | AngularAcceleration,
    ) -> UncertainVector2[Power]: ...
    @overload
    def __rmul__(
        self: _UncertainVector2Operators[AngularMomentum],
        other: Uncertain[AngularVelocity] | AngularVelocity,
    ) -> UncertainVector2[Energy]: ...
    @overload
    def __rmul__(
        self: _UncertainVector2Operators[AngularMomentum],
        other: Uncertain[Frequency] | Frequency,
    ) -> UncertainVector2[Torque]: ...
    @overload
    def __rmul__(
        self: _UncertainVector2Operators[AngularMomentum],
        other: Uncertain[Proportion] | Proportion,
    ) -> UncertainVector2[AngularMomentum]: ...
    @overload
    def __rmul__(
        self: _UncertainVector2Operators[AngularVelocity],
        other: Uncertain[AngularMomentum] | AngularMomentum,
    ) -> UncertainVector2[Energy]: ...
    @overload
    def __rmul__(
        self: _UncertainVector2Operators[AngularVelocity],
        other: Uncertain[AngularVelocity] | AngularVelocity,
    ) -> UncertainVector2[AngularVelocitySquared]: ...
    @overload
    def __rmul__(
        self: _UncertainVector2Operators[AngularVelocity],
        other: Uncertain[FirstMomentOfMass] | FirstMomentOfMass,
    ) -> UncertainVector2[Momentum]: ...
    @overload
    def __rmul__(
        self: _UncertainVector2Operators[AngularVelocity],
        other: Uncertain[Frequency] | Frequency,
    ) -> UncertainVector2[AngularAcceleration]: ...
    @overload
    def __rmul__(
        self: _UncertainVector2Operators[AngularVelocity],
        other: Uncertain[FrequencySquared] | FrequencySquared,
    ) -> UncertainVector2[AngularJerk]: ...
    @overload
    def __rmul__(
        self: _UncertainVector2Operators[AngularVelocity],
        other: Uncertain[Length] | Length,
    ) -> UncertainVector2[Velocity]: ...
    @overload
    def __rmul__(
        self: _UncertainVector2Operators[AngularVelocity],
        other: Uncertain[MomentOfInertia] | MomentOfInertia,
    ) -> UncertainVector2[AngularMomentum]: ...
    @overload
    def __rmul__(
        self: _UncertainVector2Operators[AngularVelocity],
        other: Uncertain[Momentum] | Momentum,
    ) -> UncertainVector2[Force]: ...
    @overload
    def __rmul__(
        self: _UncertainVector2Operators[AngularVelocity],
        other: Uncertain[Proportion] | Proportion,
    ) -> UncertainVector2[AngularVelocity]: ...
    @overload
    def __rmul__(
        self: _UncertainVector2Operators[AngularVelocity], other: Uncertain[Time] | Time
    ) -> UncertainVector2[AngularDisplacement]: ...
    @overload
    def __rmul__(
        self: _UncertainVector2Operators[AngularVelocity],
        other: Uncertain[Torque] | Torque,
    ) -> UncertainVector2[Power]: ...
    @overload
    def __rmul__(
        self: _UncertainVector2Operators[AngularVelocity],
        other: Uncertain[Velocity] | Velocity,
    ) -> UncertainVector2[Acceleration]: ...
    @overload
    def __rmul__(
        self: _UncertainVector2Operators[Current], other: Uncertain[Current] | Current
    ) -> UncertainVector2[CurrentSquared]: ...
    @overload
    def __rmul__(
        self: _UncertainVector2Operators[Current],
        other: Uncertain[Inductance] | Inductance,
    ) -> UncertainVector2[MagneticFlux]: ...
    @overload
    def __rmul__(
        self: _UncertainVector2Operators[Current],
        other: Uncertain[MagneticFlux] | MagneticFlux,
    ) -> UncertainVector2[Energy]: ...
    @overload
    def __rmul__(
        self: _UncertainVector2Operators[Current],
        other: Uncertain[MagneticFluxDensity] | MagneticFluxDensity,
    ) -> UncertainVector2[SurfaceTension]: ...
    @overload
    def __rmul__(
        self: _UncertainVector2Operators[Current],
        other: Uncertain[Proportion] | Proportion,
    ) -> UncertainVector2[Current]: ...
    @overload
    def __rmul__(
        self: _UncertainVector2Operators[Current],
        other: Uncertain[ReciprocalArea] | ReciprocalArea,
    ) -> UncertainVector2[CurrentDensity]: ...
    @overload
    def __rmul__(
        self: _UncertainVector2Operators[Current],
        other: Uncertain[Resistance] | Resistance,
    ) -> UncertainVector2[Voltage]: ...
    @overload
    def __rmul__(
        self: _UncertainVector2Operators[Current],
        other: Uncertain[ResistancePerLength] | ResistancePerLength,
    ) -> UncertainVector2[ElectricFieldStrength]: ...
    @overload
    def __rmul__(
        self: _UncertainVector2Operators[Current], other: Uncertain[Time] | Time
    ) -> UncertainVector2[Charge]: ...
    @overload
    def __rmul__(
        self: _UncertainVector2Operators[Current], other: Uncertain[Voltage] | Voltage
    ) -> UncertainVector2[Power]: ...
    @overload
    def __rmul__(
        self: _UncertainVector2Operators[CurrentDensity], other: Uncertain[Area] | Area
    ) -> UncertainVector2[Current]: ...
    @overload
    def __rmul__(
        self: _UncertainVector2Operators[CurrentDensity],
        other: Uncertain[ElectricalResistivity] | ElectricalResistivity,
    ) -> UncertainVector2[ElectricFieldStrength]: ...
    @overload
    def __rmul__(
        self: _UncertainVector2Operators[CurrentDensity],
        other: Uncertain[Inductance] | Inductance,
    ) -> UncertainVector2[MagneticFluxDensity]: ...
    @overload
    def __rmul__(
        self: _UncertainVector2Operators[CurrentDensity],
        other: Uncertain[Length] | Length,
    ) -> UncertainVector2[MagneticFieldStrength]: ...
    @overload
    def __rmul__(
        self: _UncertainVector2Operators[CurrentDensity],
        other: Uncertain[MagneticFlux] | MagneticFlux,
    ) -> UncertainVector2[SurfaceTension]: ...
    @overload
    def __rmul__(
        self: _UncertainVector2Operators[CurrentDensity],
        other: Uncertain[Proportion] | Proportion,
    ) -> UncertainVector2[CurrentDensity]: ...
    @overload
    def __rmul__(
        self: _UncertainVector2Operators[CurrentDensity], other: Uncertain[Time] | Time
    ) -> UncertainVector2[SurfaceChargeDensity]: ...
    @overload
    def __rmul__(
        self: _UncertainVector2Operators[CurrentDensity],
        other: Uncertain[Voltage] | Voltage,
    ) -> UncertainVector2[HeatFlux]: ...
    @overload
    def __rmul__(
        self: _UncertainVector2Operators[ElectricFieldStrength],
        other: Uncertain[Capacitance] | Capacitance,
    ) -> UncertainVector2[LinearChargeDensity]: ...
    @overload
    def __rmul__(
        self: _UncertainVector2Operators[ElectricFieldStrength],
        other: Uncertain[Charge] | Charge,
    ) -> UncertainVector2[Force]: ...
    @overload
    def __rmul__(
        self: _UncertainVector2Operators[ElectricFieldStrength],
        other: Uncertain[Conductance] | Conductance,
    ) -> UncertainVector2[MagneticFieldStrength]: ...
    @overload
    def __rmul__(
        self: _UncertainVector2Operators[ElectricFieldStrength],
        other: Uncertain[ElectricFieldStrength] | ElectricFieldStrength,
    ) -> UncertainVector2[ElectricFieldStrengthSquared]: ...
    @overload
    def __rmul__(
        self: _UncertainVector2Operators[ElectricFieldStrength],
        other: Uncertain[ElectricFluxDensity] | ElectricFluxDensity,
    ) -> UncertainVector2[EnergyDensity]: ...
    @overload
    def __rmul__(
        self: _UncertainVector2Operators[ElectricFieldStrength],
        other: Uncertain[ElectricalConductivity] | ElectricalConductivity,
    ) -> UncertainVector2[CurrentDensity]: ...
    @overload
    def __rmul__(
        self: _UncertainVector2Operators[ElectricFieldStrength],
        other: Uncertain[Length] | Length,
    ) -> UncertainVector2[Voltage]: ...
    @overload
    def __rmul__(
        self: _UncertainVector2Operators[ElectricFieldStrength],
        other: Uncertain[LinearChargeDensity] | LinearChargeDensity,
    ) -> UncertainVector2[SurfaceTension]: ...
    @overload
    def __rmul__(
        self: _UncertainVector2Operators[ElectricFieldStrength],
        other: Uncertain[MagneticFieldStrength] | MagneticFieldStrength,
    ) -> UncertainVector2[HeatFlux]: ...
    @overload
    def __rmul__(
        self: _UncertainVector2Operators[ElectricFieldStrength],
        other: Uncertain[Permittivity] | Permittivity,
    ) -> UncertainVector2[ElectricFluxDensity]: ...
    @overload
    def __rmul__(
        self: _UncertainVector2Operators[ElectricFieldStrength],
        other: Uncertain[Proportion] | Proportion,
    ) -> UncertainVector2[ElectricFieldStrength]: ...
    @overload
    def __rmul__(
        self: _UncertainVector2Operators[ElectricFieldStrength],
        other: Uncertain[SpecificCharge] | SpecificCharge,
    ) -> UncertainVector2[Acceleration]: ...
    @overload
    def __rmul__(
        self: _UncertainVector2Operators[ElectricFieldStrength],
        other: Uncertain[SpecificCurrent] | SpecificCurrent,
    ) -> UncertainVector2[Jerk]: ...
    @overload
    def __rmul__(
        self: _UncertainVector2Operators[ElectricFluxDensity],
        other: Uncertain[Area] | Area,
    ) -> UncertainVector2[Charge]: ...
    @overload
    def __rmul__(
        self: _UncertainVector2Operators[ElectricFluxDensity],
        other: Uncertain[ElectricFieldStrength] | ElectricFieldStrength,
    ) -> UncertainVector2[EnergyDensity]: ...
    @overload
    def __rmul__(
        self: _UncertainVector2Operators[ElectricFluxDensity],
        other: Uncertain[Proportion] | Proportion,
    ) -> UncertainVector2[ElectricFluxDensity]: ...
    @overload
    def __rmul__(
        self: _UncertainVector2Operators[FirstMomentOfMass],
        other: Uncertain[Acceleration] | Acceleration,
    ) -> UncertainVector2[Energy]: ...
    @overload
    def __rmul__(
        self: _UncertainVector2Operators[FirstMomentOfMass],
        other: Uncertain[AngularVelocity] | AngularVelocity,
    ) -> UncertainVector2[Momentum]: ...
    @overload
    def __rmul__(
        self: _UncertainVector2Operators[FirstMomentOfMass],
        other: Uncertain[FrequencySquared] | FrequencySquared,
    ) -> UncertainVector2[Force]: ...
    @overload
    def __rmul__(
        self: _UncertainVector2Operators[FirstMomentOfMass],
        other: Uncertain[Jerk] | Jerk,
    ) -> UncertainVector2[Power]: ...
    @overload
    def __rmul__(
        self: _UncertainVector2Operators[FirstMomentOfMass],
        other: Uncertain[Length] | Length,
    ) -> UncertainVector2[MomentOfInertia]: ...
    @overload
    def __rmul__(
        self: _UncertainVector2Operators[FirstMomentOfMass],
        other: Uncertain[Proportion] | Proportion,
    ) -> UncertainVector2[FirstMomentOfMass]: ...
    @overload
    def __rmul__(
        self: _UncertainVector2Operators[FirstMomentOfMass],
        other: Uncertain[SpecificActivity] | SpecificActivity,
    ) -> UncertainVector2[Velocity]: ...
    @overload
    def __rmul__(
        self: _UncertainVector2Operators[FirstMomentOfMass],
        other: Uncertain[SurfaceActivity] | SurfaceActivity,
    ) -> UncertainVector2[DynamicViscosity]: ...
    @overload
    def __rmul__(
        self: _UncertainVector2Operators[Force], other: Uncertain[Length] | Length
    ) -> UncertainVector2[Energy]: ...
    @overload
    def __rmul__(
        self: _UncertainVector2Operators[Force],
        other: Uncertain[Proportion] | Proportion,
    ) -> UncertainVector2[Force]: ...
    @overload
    def __rmul__(
        self: _UncertainVector2Operators[Force],
        other: Uncertain[SpecificActivity] | SpecificActivity,
    ) -> UncertainVector2[Jerk]: ...
    @overload
    def __rmul__(
        self: _UncertainVector2Operators[Force], other: Uncertain[Time] | Time
    ) -> UncertainVector2[Impulse]: ...
    @overload
    def __rmul__(
        self: _UncertainVector2Operators[Force],
        other: Uncertain[TimeSquared] | TimeSquared,
    ) -> UncertainVector2[FirstMomentOfMass]: ...
    @overload
    def __rmul__(
        self: _UncertainVector2Operators[Force], other: Uncertain[Velocity] | Velocity
    ) -> UncertainVector2[Power]: ...
    @overload
    def __rmul__(
        self: _UncertainVector2Operators[Impulse],
        other: Uncertain[Acceleration] | Acceleration,
    ) -> UncertainVector2[Power]: ...
    @overload
    def __rmul__(
        self: _UncertainVector2Operators[Impulse],
        other: Uncertain[Frequency] | Frequency,
    ) -> UncertainVector2[Force]: ...
    @overload
    def __rmul__(
        self: _UncertainVector2Operators[Impulse],
        other: Uncertain[Proportion] | Proportion,
    ) -> UncertainVector2[Impulse]: ...
    @overload
    def __rmul__(
        self: _UncertainVector2Operators[Impulse],
        other: Uncertain[ReciprocalArea] | ReciprocalArea,
    ) -> UncertainVector2[DynamicViscosity]: ...
    @overload
    def __rmul__(
        self: _UncertainVector2Operators[Impulse],
        other: Uncertain[SpecificActivity] | SpecificActivity,
    ) -> UncertainVector2[Acceleration]: ...
    @overload
    def __rmul__(
        self: _UncertainVector2Operators[Impulse], other: Uncertain[Time] | Time
    ) -> UncertainVector2[FirstMomentOfMass]: ...
    @overload
    def __rmul__(
        self: _UncertainVector2Operators[Impulse], other: Uncertain[Velocity] | Velocity
    ) -> UncertainVector2[Energy]: ...
    @overload
    def __rmul__(
        self: _UncertainVector2Operators[Jerk],
        other: Uncertain[FirstMomentOfMass] | FirstMomentOfMass,
    ) -> UncertainVector2[Power]: ...
    @overload
    def __rmul__(
        self: _UncertainVector2Operators[Jerk], other: Uncertain[Frequency] | Frequency
    ) -> UncertainVector2[Snap]: ...
    @overload
    def __rmul__(
        self: _UncertainVector2Operators[Jerk], other: Uncertain[Length] | Length
    ) -> UncertainVector2[SpecificPower]: ...
    @overload
    def __rmul__(
        self: _UncertainVector2Operators[Jerk],
        other: Uncertain[Proportion] | Proportion,
    ) -> UncertainVector2[Jerk]: ...
    @overload
    def __rmul__(
        self: _UncertainVector2Operators[Jerk], other: Uncertain[Time] | Time
    ) -> UncertainVector2[Acceleration]: ...
    @overload
    def __rmul__(
        self: _UncertainVector2Operators[Jerk], other: Uncertain[TimeCubed] | TimeCubed
    ) -> UncertainVector2[Length]: ...
    @overload
    def __rmul__(
        self: _UncertainVector2Operators[Jerk],
        other: Uncertain[TimeSquared] | TimeSquared,
    ) -> UncertainVector2[Velocity]: ...
    @overload
    def __rmul__(
        self: _UncertainVector2Operators[Length],
        other: Uncertain[Acceleration] | Acceleration,
    ) -> UncertainVector2[SpecificEnergy]: ...
    @overload
    def __rmul__(
        self: _UncertainVector2Operators[Length],
        other: Uncertain[ActivityConcentration] | ActivityConcentration,
    ) -> UncertainVector2[SurfaceActivity]: ...
    @overload
    def __rmul__(
        self: _UncertainVector2Operators[Length],
        other: Uncertain[AngularAcceleration] | AngularAcceleration,
    ) -> UncertainVector2[Acceleration]: ...
    @overload
    def __rmul__(
        self: _UncertainVector2Operators[Length],
        other: Uncertain[AngularDisplacement] | AngularDisplacement,
    ) -> UncertainVector2[Length]: ...
    @overload
    def __rmul__(
        self: _UncertainVector2Operators[Length],
        other: Uncertain[AngularJerk] | AngularJerk,
    ) -> UncertainVector2[Jerk]: ...
    @overload
    def __rmul__(
        self: _UncertainVector2Operators[Length],
        other: Uncertain[AngularVelocity] | AngularVelocity,
    ) -> UncertainVector2[Velocity]: ...
    @overload
    def __rmul__(
        self: _UncertainVector2Operators[Length],
        other: Uncertain[AngularVelocitySquared] | AngularVelocitySquared,
    ) -> UncertainVector2[Acceleration]: ...
    @overload
    def __rmul__(
        self: _UncertainVector2Operators[Length], other: Uncertain[Area] | Area
    ) -> UncertainVector2[Volume]: ...
    @overload
    def __rmul__(
        self: _UncertainVector2Operators[Length],
        other: Uncertain[CurrentDensity] | CurrentDensity,
    ) -> UncertainVector2[MagneticFieldStrength]: ...
    @overload
    def __rmul__(
        self: _UncertainVector2Operators[Length],
        other: Uncertain[DynamicViscosity] | DynamicViscosity,
    ) -> UncertainVector2[MassFlowRate]: ...
    @overload
    def __rmul__(
        self: _UncertainVector2Operators[Length],
        other: Uncertain[ElectricFieldStrength] | ElectricFieldStrength,
    ) -> UncertainVector2[Voltage]: ...
    @overload
    def __rmul__(
        self: _UncertainVector2Operators[Length],
        other: Uncertain[ElectricalConductivity] | ElectricalConductivity,
    ) -> UncertainVector2[Conductance]: ...
    @overload
    def __rmul__(
        self: _UncertainVector2Operators[Length],
        other: Uncertain[EnergyDensity] | EnergyDensity,
    ) -> UncertainVector2[SurfaceTension]: ...
    @overload
    def __rmul__(
        self: _UncertainVector2Operators[Length],
        other: Uncertain[FirstMomentOfMass] | FirstMomentOfMass,
    ) -> UncertainVector2[MomentOfInertia]: ...
    @overload
    def __rmul__(
        self: _UncertainVector2Operators[Length], other: Uncertain[Force] | Force
    ) -> UncertainVector2[Energy]: ...
    @overload
    def __rmul__(
        self: _UncertainVector2Operators[Length],
        other: Uncertain[Frequency] | Frequency,
    ) -> UncertainVector2[Velocity]: ...
    @overload
    def __rmul__(
        self: _UncertainVector2Operators[Length],
        other: Uncertain[FrequencyDrift] | FrequencyDrift,
    ) -> UncertainVector2[Acceleration]: ...
    @overload
    def __rmul__(
        self: _UncertainVector2Operators[Length],
        other: Uncertain[FrequencySquared] | FrequencySquared,
    ) -> UncertainVector2[Acceleration]: ...
    @overload
    def __rmul__(
        self: _UncertainVector2Operators[Length],
        other: Uncertain[FuelConsumption] | FuelConsumption,
    ) -> UncertainVector2[Volume]: ...
    @overload
    def __rmul__(
        self: _UncertainVector2Operators[Length], other: Uncertain[Jerk] | Jerk
    ) -> UncertainVector2[SpecificPower]: ...
    @overload
    def __rmul__(
        self: _UncertainVector2Operators[Length],
        other: Uncertain[KinematicViscosity] | KinematicViscosity,
    ) -> UncertainVector2[VolumetricFlowRate]: ...
    @overload
    def __rmul__(
        self: _UncertainVector2Operators[Length], other: Uncertain[Length] | Length
    ) -> UncertainVector2[Area]: ...
    @overload
    def __rmul__(
        self: _UncertainVector2Operators[Length],
        other: Uncertain[LinearChargeDensity] | LinearChargeDensity,
    ) -> UncertainVector2[Charge]: ...
    @overload
    def __rmul__(
        self: _UncertainVector2Operators[Length],
        other: Uncertain[MagneticFieldStrength] | MagneticFieldStrength,
    ) -> UncertainVector2[Current]: ...
    @overload
    def __rmul__(
        self: _UncertainVector2Operators[Length], other: Uncertain[Mass] | Mass
    ) -> UncertainVector2[FirstMomentOfMass]: ...
    @overload
    def __rmul__(
        self: _UncertainVector2Operators[Length],
        other: Uncertain[Permeability] | Permeability,
    ) -> UncertainVector2[Inductance]: ...
    @overload
    def __rmul__(
        self: _UncertainVector2Operators[Length],
        other: Uncertain[Permittivity] | Permittivity,
    ) -> UncertainVector2[Capacitance]: ...
    @overload
    def __rmul__(
        self: _UncertainVector2Operators[Length], other: Uncertain[Pressure] | Pressure
    ) -> UncertainVector2[SurfaceTension]: ...
    @overload
    def __rmul__(
        self: _UncertainVector2Operators[Length],
        other: Uncertain[Proportion] | Proportion,
    ) -> UncertainVector2[Length]: ...
    @overload
    def __rmul__(
        self: _UncertainVector2Operators[Length],
        other: Uncertain[Resistance] | Resistance,
    ) -> UncertainVector2[ElectricalResistivity]: ...
    @overload
    def __rmul__(
        self: _UncertainVector2Operators[Length],
        other: Uncertain[ResistancePerLength] | ResistancePerLength,
    ) -> UncertainVector2[Resistance]: ...
    @overload
    def __rmul__(
        self: _UncertainVector2Operators[Length],
        other: Uncertain[SurfaceChargeDensity] | SurfaceChargeDensity,
    ) -> UncertainVector2[LinearChargeDensity]: ...
    @overload
    def __rmul__(
        self: _UncertainVector2Operators[Length],
        other: Uncertain[SurfaceTension] | SurfaceTension,
    ) -> UncertainVector2[Force]: ...
    @overload
    def __rmul__(
        self: _UncertainVector2Operators[Length],
        other: Uncertain[TemperatureDelta] | TemperatureDelta,
    ) -> UncertainVector2[LengthTemperature]: ...
    @overload
    def __rmul__(
        self: _UncertainVector2Operators[Length],
        other: Uncertain[TemperatureGradient] | TemperatureGradient,
    ) -> UncertainVector2[TemperatureDelta]: ...
    @overload
    def __rmul__(
        self: _UncertainVector2Operators[Length],
        other: Uncertain[ThermalConductivity] | ThermalConductivity,
    ) -> UncertainVector2[ThermalConductance]: ...
    @overload
    def __rmul__(
        self: _UncertainVector2Operators[Length], other: Uncertain[Velocity] | Velocity
    ) -> UncertainVector2[KinematicViscosity]: ...
    @overload
    def __rmul__(
        self: _UncertainVector2Operators[Length],
        other: Uncertain[VolumeChargeDensity] | VolumeChargeDensity,
    ) -> UncertainVector2[SurfaceChargeDensity]: ...
    @overload
    def __rmul__(
        self: _UncertainVector2Operators[MagneticFieldStrength],
        other: Uncertain[ElectricFieldStrength] | ElectricFieldStrength,
    ) -> UncertainVector2[HeatFlux]: ...
    @overload
    def __rmul__(
        self: _UncertainVector2Operators[MagneticFieldStrength],
        other: Uncertain[ElectricalResistivity] | ElectricalResistivity,
    ) -> UncertainVector2[Voltage]: ...
    @overload
    def __rmul__(
        self: _UncertainVector2Operators[MagneticFieldStrength],
        other: Uncertain[Length] | Length,
    ) -> UncertainVector2[Current]: ...
    @overload
    def __rmul__(
        self: _UncertainVector2Operators[MagneticFieldStrength],
        other: Uncertain[MagneticFlux] | MagneticFlux,
    ) -> UncertainVector2[Force]: ...
    @overload
    def __rmul__(
        self: _UncertainVector2Operators[MagneticFieldStrength],
        other: Uncertain[MagneticFluxDensity] | MagneticFluxDensity,
    ) -> UncertainVector2[EnergyDensity]: ...
    @overload
    def __rmul__(
        self: _UncertainVector2Operators[MagneticFieldStrength],
        other: Uncertain[Permeability] | Permeability,
    ) -> UncertainVector2[MagneticFluxDensity]: ...
    @overload
    def __rmul__(
        self: _UncertainVector2Operators[MagneticFieldStrength],
        other: Uncertain[Proportion] | Proportion,
    ) -> UncertainVector2[MagneticFieldStrength]: ...
    @overload
    def __rmul__(
        self: _UncertainVector2Operators[MagneticFieldStrength],
        other: Uncertain[Resistance] | Resistance,
    ) -> UncertainVector2[ElectricFieldStrength]: ...
    @overload
    def __rmul__(
        self: _UncertainVector2Operators[MagneticFieldStrength],
        other: Uncertain[Time] | Time,
    ) -> UncertainVector2[LinearChargeDensity]: ...
    @overload
    def __rmul__(
        self: _UncertainVector2Operators[MagneticFluxDensity],
        other: Uncertain[Area] | Area,
    ) -> UncertainVector2[MagneticFlux]: ...
    @overload
    def __rmul__(
        self: _UncertainVector2Operators[MagneticFluxDensity],
        other: Uncertain[Charge] | Charge,
    ) -> UncertainVector2[MassFlowRate]: ...
    @overload
    def __rmul__(
        self: _UncertainVector2Operators[MagneticFluxDensity],
        other: Uncertain[Conductance] | Conductance,
    ) -> UncertainVector2[SurfaceChargeDensity]: ...
    @overload
    def __rmul__(
        self: _UncertainVector2Operators[MagneticFluxDensity],
        other: Uncertain[Current] | Current,
    ) -> UncertainVector2[SurfaceTension]: ...
    @overload
    def __rmul__(
        self: _UncertainVector2Operators[MagneticFluxDensity],
        other: Uncertain[ElectricalConductivity] | ElectricalConductivity,
    ) -> UncertainVector2[VolumeChargeDensity]: ...
    @overload
    def __rmul__(
        self: _UncertainVector2Operators[MagneticFluxDensity],
        other: Uncertain[KinematicViscosity] | KinematicViscosity,
    ) -> UncertainVector2[Voltage]: ...
    @overload
    def __rmul__(
        self: _UncertainVector2Operators[MagneticFluxDensity],
        other: Uncertain[LinearChargeDensity] | LinearChargeDensity,
    ) -> UncertainVector2[DynamicViscosity]: ...
    @overload
    def __rmul__(
        self: _UncertainVector2Operators[MagneticFluxDensity],
        other: Uncertain[MagneticFieldStrength] | MagneticFieldStrength,
    ) -> UncertainVector2[EnergyDensity]: ...
    @overload
    def __rmul__(
        self: _UncertainVector2Operators[MagneticFluxDensity],
        other: Uncertain[Proportion] | Proportion,
    ) -> UncertainVector2[MagneticFluxDensity]: ...
    @overload
    def __rmul__(
        self: _UncertainVector2Operators[MagneticFluxDensity],
        other: Uncertain[SpecificCharge] | SpecificCharge,
    ) -> UncertainVector2[Frequency]: ...
    @overload
    def __rmul__(
        self: _UncertainVector2Operators[MagneticFluxDensity],
        other: Uncertain[SpecificCurrent] | SpecificCurrent,
    ) -> UncertainVector2[FrequencySquared]: ...
    @overload
    def __rmul__(
        self: _UncertainVector2Operators[MagneticFluxDensity],
        other: Uncertain[Velocity] | Velocity,
    ) -> UncertainVector2[ElectricFieldStrength]: ...
    @overload
    def __rmul__(
        self: _UncertainVector2Operators[Magnetization],
        other: Uncertain[Proportion] | Proportion,
    ) -> UncertainVector2[Magnetization]: ...
    @overload
    def __rmul__(
        self: _UncertainVector2Operators[Momentum],
        other: Uncertain[Acceleration] | Acceleration,
    ) -> UncertainVector2[Power]: ...
    @overload
    def __rmul__(
        self: _UncertainVector2Operators[Momentum],
        other: Uncertain[AngularVelocity] | AngularVelocity,
    ) -> UncertainVector2[Force]: ...
    @overload
    def __rmul__(
        self: _UncertainVector2Operators[Momentum],
        other: Uncertain[Frequency] | Frequency,
    ) -> UncertainVector2[Force]: ...
    @overload
    def __rmul__(
        self: _UncertainVector2Operators[Momentum],
        other: Uncertain[Proportion] | Proportion,
    ) -> UncertainVector2[Momentum]: ...
    @overload
    def __rmul__(
        self: _UncertainVector2Operators[Momentum],
        other: Uncertain[ReciprocalArea] | ReciprocalArea,
    ) -> UncertainVector2[DynamicViscosity]: ...
    @overload
    def __rmul__(
        self: _UncertainVector2Operators[Momentum],
        other: Uncertain[SpecificActivity] | SpecificActivity,
    ) -> UncertainVector2[Acceleration]: ...
    @overload
    def __rmul__(
        self: _UncertainVector2Operators[Momentum], other: Uncertain[Time] | Time
    ) -> UncertainVector2[FirstMomentOfMass]: ...
    @overload
    def __rmul__(
        self: _UncertainVector2Operators[Momentum],
        other: Uncertain[Velocity] | Velocity,
    ) -> UncertainVector2[Energy]: ...
    @overload
    def __rmul__(
        self: _UncertainVector2Operators[Snap],
        other: Uncertain[Proportion] | Proportion,
    ) -> UncertainVector2[Snap]: ...
    @overload
    def __rmul__(
        self: _UncertainVector2Operators[Snap], other: Uncertain[Time] | Time
    ) -> UncertainVector2[Jerk]: ...
    @overload
    def __rmul__(
        self: _UncertainVector2Operators[Snap], other: Uncertain[TimeCubed] | TimeCubed
    ) -> UncertainVector2[Velocity]: ...
    @overload
    def __rmul__(
        self: _UncertainVector2Operators[Snap],
        other: Uncertain[TimeFourthPower] | TimeFourthPower,
    ) -> UncertainVector2[Length]: ...
    @overload
    def __rmul__(
        self: _UncertainVector2Operators[Snap],
        other: Uncertain[TimeSquared] | TimeSquared,
    ) -> UncertainVector2[Acceleration]: ...
    @overload
    def __rmul__(
        self: _UncertainVector2Operators[TemperatureGradient],
        other: Uncertain[Area] | Area,
    ) -> UncertainVector2[LengthTemperature]: ...
    @overload
    def __rmul__(
        self: _UncertainVector2Operators[TemperatureGradient],
        other: Uncertain[HeatCapacity] | HeatCapacity,
    ) -> UncertainVector2[Force]: ...
    @overload
    def __rmul__(
        self: _UncertainVector2Operators[TemperatureGradient],
        other: Uncertain[Length] | Length,
    ) -> UncertainVector2[TemperatureDelta]: ...
    @overload
    def __rmul__(
        self: _UncertainVector2Operators[TemperatureGradient],
        other: Uncertain[Proportion] | Proportion,
    ) -> UncertainVector2[TemperatureGradient]: ...
    @overload
    def __rmul__(
        self: _UncertainVector2Operators[TemperatureGradient],
        other: Uncertain[SpecificHeatCapacity] | SpecificHeatCapacity,
    ) -> UncertainVector2[Acceleration]: ...
    @overload
    def __rmul__(
        self: _UncertainVector2Operators[TemperatureGradient],
        other: Uncertain[ThermalConductivity] | ThermalConductivity,
    ) -> UncertainVector2[HeatFlux]: ...
    @overload
    def __rmul__(
        self: _UncertainVector2Operators[TemperatureGradient],
        other: Uncertain[Velocity] | Velocity,
    ) -> UncertainVector2[HeatingRate]: ...
    @overload
    def __rmul__(
        self: _UncertainVector2Operators[Torque],
        other: Uncertain[AngularDisplacement] | AngularDisplacement,
    ) -> UncertainVector2[Energy]: ...
    @overload
    def __rmul__(
        self: _UncertainVector2Operators[Torque],
        other: Uncertain[AngularVelocity] | AngularVelocity,
    ) -> UncertainVector2[Power]: ...
    @overload
    def __rmul__(
        self: _UncertainVector2Operators[Torque],
        other: Uncertain[Proportion] | Proportion,
    ) -> UncertainVector2[Torque]: ...
    @overload
    def __rmul__(
        self: _UncertainVector2Operators[Torque], other: Uncertain[Time] | Time
    ) -> UncertainVector2[AngularMomentum]: ...
    @overload
    def __rmul__(
        self: _UncertainVector2Operators[Velocity],
        other: Uncertain[Acceleration] | Acceleration,
    ) -> UncertainVector2[SpecificPower]: ...
    @overload
    def __rmul__(
        self: _UncertainVector2Operators[Velocity],
        other: Uncertain[AngularVelocity] | AngularVelocity,
    ) -> UncertainVector2[Acceleration]: ...
    @overload
    def __rmul__(
        self: _UncertainVector2Operators[Velocity], other: Uncertain[Area] | Area
    ) -> UncertainVector2[VolumetricFlowRate]: ...
    @overload
    def __rmul__(
        self: _UncertainVector2Operators[Velocity],
        other: Uncertain[DynamicViscosity] | DynamicViscosity,
    ) -> UncertainVector2[SurfaceTension]: ...
    @overload
    def __rmul__(
        self: _UncertainVector2Operators[Velocity],
        other: Uncertain[EnergyDensity] | EnergyDensity,
    ) -> UncertainVector2[HeatFlux]: ...
    @overload
    def __rmul__(
        self: _UncertainVector2Operators[Velocity], other: Uncertain[Force] | Force
    ) -> UncertainVector2[Power]: ...
    @overload
    def __rmul__(
        self: _UncertainVector2Operators[Velocity],
        other: Uncertain[Frequency] | Frequency,
    ) -> UncertainVector2[Acceleration]: ...
    @overload
    def __rmul__(
        self: _UncertainVector2Operators[Velocity],
        other: Uncertain[FrequencySquared] | FrequencySquared,
    ) -> UncertainVector2[Jerk]: ...
    @overload
    def __rmul__(
        self: _UncertainVector2Operators[Velocity], other: Uncertain[Impulse] | Impulse
    ) -> UncertainVector2[Energy]: ...
    @overload
    def __rmul__(
        self: _UncertainVector2Operators[Velocity],
        other: Uncertain[Inductance] | Inductance,
    ) -> UncertainVector2[ElectricalResistivity]: ...
    @overload
    def __rmul__(
        self: _UncertainVector2Operators[Velocity], other: Uncertain[Length] | Length
    ) -> UncertainVector2[KinematicViscosity]: ...
    @overload
    def __rmul__(
        self: _UncertainVector2Operators[Velocity],
        other: Uncertain[LinearChargeDensity] | LinearChargeDensity,
    ) -> UncertainVector2[Current]: ...
    @overload
    def __rmul__(
        self: _UncertainVector2Operators[Velocity],
        other: Uncertain[MagneticFluxDensity] | MagneticFluxDensity,
    ) -> UncertainVector2[ElectricFieldStrength]: ...
    @overload
    def __rmul__(
        self: _UncertainVector2Operators[Velocity], other: Uncertain[Mass] | Mass
    ) -> UncertainVector2[Momentum]: ...
    @overload
    def __rmul__(
        self: _UncertainVector2Operators[Velocity],
        other: Uncertain[MassFlowRate] | MassFlowRate,
    ) -> UncertainVector2[Force]: ...
    @overload
    def __rmul__(
        self: _UncertainVector2Operators[Velocity],
        other: Uncertain[Momentum] | Momentum,
    ) -> UncertainVector2[Energy]: ...
    @overload
    def __rmul__(
        self: _UncertainVector2Operators[Velocity],
        other: Uncertain[Permeability] | Permeability,
    ) -> UncertainVector2[Resistance]: ...
    @overload
    def __rmul__(
        self: _UncertainVector2Operators[Velocity],
        other: Uncertain[Permittivity] | Permittivity,
    ) -> UncertainVector2[Conductance]: ...
    @overload
    def __rmul__(
        self: _UncertainVector2Operators[Velocity],
        other: Uncertain[Pressure] | Pressure,
    ) -> UncertainVector2[HeatFlux]: ...
    @overload
    def __rmul__(
        self: _UncertainVector2Operators[Velocity],
        other: Uncertain[Proportion] | Proportion,
    ) -> UncertainVector2[Velocity]: ...
    @overload
    def __rmul__(
        self: _UncertainVector2Operators[Velocity],
        other: Uncertain[SurfaceChargeDensity] | SurfaceChargeDensity,
    ) -> UncertainVector2[MagneticFieldStrength]: ...
    @overload
    def __rmul__(
        self: _UncertainVector2Operators[Velocity],
        other: Uncertain[TemperatureGradient] | TemperatureGradient,
    ) -> UncertainVector2[HeatingRate]: ...
    @overload
    def __rmul__(
        self: _UncertainVector2Operators[Velocity], other: Uncertain[Time] | Time
    ) -> UncertainVector2[Length]: ...
    @overload
    def __rmul__(
        self: _UncertainVector2Operators[Velocity],
        other: Uncertain[Velocity] | Velocity,
    ) -> UncertainVector2[VelocitySquared]: ...
    @overload
    def __rmul__(
        self: _UncertainVector2Operators[Velocity],
        other: Uncertain[VolumeChargeDensity] | VolumeChargeDensity,
    ) -> UncertainVector2[CurrentDensity]: ...
    @overload
    def __rmul__(
        self: _UncertainVector2Operators[Voltage],
        other: Uncertain[Capacitance] | Capacitance,
    ) -> UncertainVector2[Charge]: ...
    @overload
    def __rmul__(
        self: _UncertainVector2Operators[Voltage], other: Uncertain[Charge] | Charge
    ) -> UncertainVector2[Energy]: ...
    @overload
    def __rmul__(
        self: _UncertainVector2Operators[Voltage],
        other: Uncertain[Conductance] | Conductance,
    ) -> UncertainVector2[Current]: ...
    @overload
    def __rmul__(
        self: _UncertainVector2Operators[Voltage], other: Uncertain[Current] | Current
    ) -> UncertainVector2[Power]: ...
    @overload
    def __rmul__(
        self: _UncertainVector2Operators[Voltage],
        other: Uncertain[CurrentDensity] | CurrentDensity,
    ) -> UncertainVector2[HeatFlux]: ...
    @overload
    def __rmul__(
        self: _UncertainVector2Operators[Voltage],
        other: Uncertain[ElectricalConductivity] | ElectricalConductivity,
    ) -> UncertainVector2[MagneticFieldStrength]: ...
    @overload
    def __rmul__(
        self: _UncertainVector2Operators[Voltage],
        other: Uncertain[LinearChargeDensity] | LinearChargeDensity,
    ) -> UncertainVector2[Force]: ...
    @overload
    def __rmul__(
        self: _UncertainVector2Operators[Voltage],
        other: Uncertain[MolarCharge] | MolarCharge,
    ) -> UncertainVector2[MolarEnergy]: ...
    @overload
    def __rmul__(
        self: _UncertainVector2Operators[Voltage],
        other: Uncertain[Permittivity] | Permittivity,
    ) -> UncertainVector2[LinearChargeDensity]: ...
    @overload
    def __rmul__(
        self: _UncertainVector2Operators[Voltage],
        other: Uncertain[Proportion] | Proportion,
    ) -> UncertainVector2[Voltage]: ...
    @overload
    def __rmul__(
        self: _UncertainVector2Operators[Voltage],
        other: Uncertain[SpecificCurrent] | SpecificCurrent,
    ) -> UncertainVector2[SpecificPower]: ...
    @overload
    def __rmul__(
        self: _UncertainVector2Operators[Voltage],
        other: Uncertain[SurfaceChargeDensity] | SurfaceChargeDensity,
    ) -> UncertainVector2[SurfaceTension]: ...
    @overload
    def __rmul__(
        self: _UncertainVector2Operators[Voltage], other: Uncertain[Time] | Time
    ) -> UncertainVector2[MagneticFlux]: ...
    @overload
    def __rmul__(
        self: _UncertainVector2Operators[Voltage], other: Uncertain[Voltage] | Voltage
    ) -> UncertainVector2[VoltageSquared]: ...
    @overload
    def __rmul__(self, other: Numeric | Proportion) -> Self: ...
    def __rmul__(self, other: Any) -> Any:
        return self._operate("__rmul__", other)

    @overload
    def __truediv__(
        self: _UncertainVector2Operators[Acceleration],
        other: Uncertain[Acceleration] | Acceleration,
    ) -> UncertainVector2[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainVector2Operators[Acceleration],
        other: Uncertain[AngularAcceleration] | AngularAcceleration,
    ) -> UncertainVector2[Length]: ...
    @overload
    def __truediv__(
        self: _UncertainVector2Operators[Acceleration],
        other: Uncertain[AngularVelocity] | AngularVelocity,
    ) -> UncertainVector2[Velocity]: ...
    @overload
    def __truediv__(
        self: _UncertainVector2Operators[Acceleration],
        other: Uncertain[AngularVelocitySquared] | AngularVelocitySquared,
    ) -> UncertainVector2[Length]: ...
    @overload
    def __truediv__(
        self: _UncertainVector2Operators[Acceleration],
        other: Uncertain[ElectricFieldStrength] | ElectricFieldStrength,
    ) -> UncertainVector2[SpecificCharge]: ...
    @overload
    def __truediv__(
        self: _UncertainVector2Operators[Acceleration],
        other: Uncertain[Frequency] | Frequency,
    ) -> UncertainVector2[Velocity]: ...
    @overload
    def __truediv__(
        self: _UncertainVector2Operators[Acceleration],
        other: Uncertain[FrequencyDrift] | FrequencyDrift,
    ) -> UncertainVector2[Length]: ...
    @overload
    def __truediv__(
        self: _UncertainVector2Operators[Acceleration],
        other: Uncertain[FrequencySquared] | FrequencySquared,
    ) -> UncertainVector2[Length]: ...
    @overload
    def __truediv__(
        self: _UncertainVector2Operators[Acceleration],
        other: Uncertain[Impulse] | Impulse,
    ) -> UncertainVector2[SpecificActivity]: ...
    @overload
    def __truediv__(
        self: _UncertainVector2Operators[Acceleration], other: Uncertain[Jerk] | Jerk
    ) -> UncertainVector2[Time]: ...
    @overload
    def __truediv__(
        self: _UncertainVector2Operators[Acceleration],
        other: Uncertain[Length] | Length,
    ) -> UncertainVector2[FrequencySquared]: ...
    @overload
    def __truediv__(
        self: _UncertainVector2Operators[Acceleration],
        other: Uncertain[Momentum] | Momentum,
    ) -> UncertainVector2[SpecificActivity]: ...
    @overload
    def __truediv__(
        self: _UncertainVector2Operators[Acceleration],
        other: Uncertain[Proportion] | Proportion,
    ) -> UncertainVector2[Acceleration]: ...
    @overload
    def __truediv__(
        self: _UncertainVector2Operators[Acceleration], other: Uncertain[Snap] | Snap
    ) -> UncertainVector2[TimeSquared]: ...
    @overload
    def __truediv__(
        self: _UncertainVector2Operators[Acceleration],
        other: Uncertain[SpecificCharge] | SpecificCharge,
    ) -> UncertainVector2[ElectricFieldStrength]: ...
    @overload
    def __truediv__(
        self: _UncertainVector2Operators[Acceleration],
        other: Uncertain[SpecificHeatCapacity] | SpecificHeatCapacity,
    ) -> UncertainVector2[TemperatureGradient]: ...
    @overload
    def __truediv__(
        self: _UncertainVector2Operators[Acceleration],
        other: Uncertain[SurfaceActivity] | SurfaceActivity,
    ) -> UncertainVector2[VolumetricFlowRate]: ...
    @overload
    def __truediv__(
        self: _UncertainVector2Operators[Acceleration],
        other: Uncertain[TemperatureGradient] | TemperatureGradient,
    ) -> UncertainVector2[SpecificHeatCapacity]: ...
    @overload
    def __truediv__(
        self: _UncertainVector2Operators[Acceleration], other: Uncertain[Time] | Time
    ) -> UncertainVector2[Jerk]: ...
    @overload
    def __truediv__(
        self: _UncertainVector2Operators[Acceleration],
        other: Uncertain[TimeSquared] | TimeSquared,
    ) -> UncertainVector2[Snap]: ...
    @overload
    def __truediv__(
        self: _UncertainVector2Operators[Acceleration],
        other: Uncertain[Velocity] | Velocity,
    ) -> UncertainVector2[Frequency]: ...
    @overload
    def __truediv__(
        self: _UncertainVector2Operators[Acceleration],
        other: Uncertain[VolumetricFlowRate] | VolumetricFlowRate,
    ) -> UncertainVector2[SurfaceActivity]: ...
    @overload
    def __truediv__(
        self: _UncertainVector2Operators[AngularAcceleration],
        other: Uncertain[AngularAcceleration] | AngularAcceleration,
    ) -> UncertainVector2[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainVector2Operators[AngularAcceleration],
        other: Uncertain[AngularDisplacement] | AngularDisplacement,
    ) -> UncertainVector2[FrequencySquared]: ...
    @overload
    def __truediv__(
        self: _UncertainVector2Operators[AngularAcceleration],
        other: Uncertain[AngularJerk] | AngularJerk,
    ) -> UncertainVector2[Time]: ...
    @overload
    def __truediv__(
        self: _UncertainVector2Operators[AngularAcceleration],
        other: Uncertain[AngularVelocity] | AngularVelocity,
    ) -> UncertainVector2[Frequency]: ...
    @overload
    def __truediv__(
        self: _UncertainVector2Operators[AngularAcceleration],
        other: Uncertain[Frequency] | Frequency,
    ) -> UncertainVector2[AngularVelocity]: ...
    @overload
    def __truediv__(
        self: _UncertainVector2Operators[AngularAcceleration],
        other: Uncertain[FrequencySquared] | FrequencySquared,
    ) -> UncertainVector2[AngularDisplacement]: ...
    @overload
    def __truediv__(
        self: _UncertainVector2Operators[AngularAcceleration],
        other: Uncertain[Proportion] | Proportion,
    ) -> UncertainVector2[AngularAcceleration]: ...
    @overload
    def __truediv__(
        self: _UncertainVector2Operators[AngularAcceleration],
        other: Uncertain[Time] | Time,
    ) -> UncertainVector2[AngularJerk]: ...
    @overload
    def __truediv__(
        self: _UncertainVector2Operators[AngularMomentum],
        other: Uncertain[AngularMomentum] | AngularMomentum,
    ) -> UncertainVector2[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainVector2Operators[AngularMomentum],
        other: Uncertain[AngularVelocity] | AngularVelocity,
    ) -> UncertainVector2[MomentOfInertia]: ...
    @overload
    def __truediv__(
        self: _UncertainVector2Operators[AngularMomentum],
        other: Uncertain[MomentOfInertia] | MomentOfInertia,
    ) -> UncertainVector2[AngularVelocity]: ...
    @overload
    def __truediv__(
        self: _UncertainVector2Operators[AngularMomentum],
        other: Uncertain[Proportion] | Proportion,
    ) -> UncertainVector2[AngularMomentum]: ...
    @overload
    def __truediv__(
        self: _UncertainVector2Operators[AngularMomentum], other: Uncertain[Time] | Time
    ) -> UncertainVector2[Torque]: ...
    @overload
    def __truediv__(
        self: _UncertainVector2Operators[AngularMomentum],
        other: Uncertain[Torque] | Torque,
    ) -> UncertainVector2[Time]: ...
    @overload
    def __truediv__(
        self: _UncertainVector2Operators[AngularVelocity],
        other: Uncertain[AngularAcceleration] | AngularAcceleration,
    ) -> UncertainVector2[Time]: ...
    @overload
    def __truediv__(
        self: _UncertainVector2Operators[AngularVelocity],
        other: Uncertain[AngularDisplacement] | AngularDisplacement,
    ) -> UncertainVector2[Frequency]: ...
    @overload
    def __truediv__(
        self: _UncertainVector2Operators[AngularVelocity],
        other: Uncertain[AngularJerk] | AngularJerk,
    ) -> UncertainVector2[TimeSquared]: ...
    @overload
    def __truediv__(
        self: _UncertainVector2Operators[AngularVelocity],
        other: Uncertain[AngularVelocity] | AngularVelocity,
    ) -> UncertainVector2[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainVector2Operators[AngularVelocity],
        other: Uncertain[Frequency] | Frequency,
    ) -> UncertainVector2[AngularDisplacement]: ...
    @overload
    def __truediv__(
        self: _UncertainVector2Operators[AngularVelocity],
        other: Uncertain[Proportion] | Proportion,
    ) -> UncertainVector2[AngularVelocity]: ...
    @overload
    def __truediv__(
        self: _UncertainVector2Operators[AngularVelocity], other: Uncertain[Time] | Time
    ) -> UncertainVector2[AngularAcceleration]: ...
    @overload
    def __truediv__(
        self: _UncertainVector2Operators[AngularVelocity],
        other: Uncertain[TimeSquared] | TimeSquared,
    ) -> UncertainVector2[AngularJerk]: ...
    @overload
    def __truediv__(
        self: _UncertainVector2Operators[Current], other: Uncertain[Area] | Area
    ) -> UncertainVector2[CurrentDensity]: ...
    @overload
    def __truediv__(
        self: _UncertainVector2Operators[Current], other: Uncertain[Charge] | Charge
    ) -> UncertainVector2[Frequency]: ...
    @overload
    def __truediv__(
        self: _UncertainVector2Operators[Current],
        other: Uncertain[Conductance] | Conductance,
    ) -> UncertainVector2[Voltage]: ...
    @overload
    def __truediv__(
        self: _UncertainVector2Operators[Current], other: Uncertain[Current] | Current
    ) -> UncertainVector2[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainVector2Operators[Current],
        other: Uncertain[CurrentDensity] | CurrentDensity,
    ) -> UncertainVector2[Area]: ...
    @overload
    def __truediv__(
        self: _UncertainVector2Operators[Current],
        other: Uncertain[Frequency] | Frequency,
    ) -> UncertainVector2[Charge]: ...
    @overload
    def __truediv__(
        self: _UncertainVector2Operators[Current],
        other: Uncertain[KinematicViscosity] | KinematicViscosity,
    ) -> UncertainVector2[SurfaceChargeDensity]: ...
    @overload
    def __truediv__(
        self: _UncertainVector2Operators[Current], other: Uncertain[Length] | Length
    ) -> UncertainVector2[MagneticFieldStrength]: ...
    @overload
    def __truediv__(
        self: _UncertainVector2Operators[Current],
        other: Uncertain[LinearChargeDensity] | LinearChargeDensity,
    ) -> UncertainVector2[Velocity]: ...
    @overload
    def __truediv__(
        self: _UncertainVector2Operators[Current],
        other: Uncertain[MagneticFieldStrength] | MagneticFieldStrength,
    ) -> UncertainVector2[Length]: ...
    @overload
    def __truediv__(
        self: _UncertainVector2Operators[Current], other: Uncertain[Mass] | Mass
    ) -> UncertainVector2[SpecificCurrent]: ...
    @overload
    def __truediv__(
        self: _UncertainVector2Operators[Current],
        other: Uncertain[MassFlowRate] | MassFlowRate,
    ) -> UncertainVector2[SpecificCharge]: ...
    @overload
    def __truediv__(
        self: _UncertainVector2Operators[Current],
        other: Uncertain[MolarCharge] | MolarCharge,
    ) -> UncertainVector2[MolarFlowRate]: ...
    @overload
    def __truediv__(
        self: _UncertainVector2Operators[Current],
        other: Uncertain[MolarFlowRate] | MolarFlowRate,
    ) -> UncertainVector2[MolarCharge]: ...
    @overload
    def __truediv__(
        self: _UncertainVector2Operators[Current],
        other: Uncertain[Proportion] | Proportion,
    ) -> UncertainVector2[Current]: ...
    @overload
    def __truediv__(
        self: _UncertainVector2Operators[Current],
        other: Uncertain[SpecificCharge] | SpecificCharge,
    ) -> UncertainVector2[MassFlowRate]: ...
    @overload
    def __truediv__(
        self: _UncertainVector2Operators[Current],
        other: Uncertain[SpecificCurrent] | SpecificCurrent,
    ) -> UncertainVector2[Mass]: ...
    @overload
    def __truediv__(
        self: _UncertainVector2Operators[Current],
        other: Uncertain[SurfaceChargeDensity] | SurfaceChargeDensity,
    ) -> UncertainVector2[KinematicViscosity]: ...
    @overload
    def __truediv__(
        self: _UncertainVector2Operators[Current], other: Uncertain[Velocity] | Velocity
    ) -> UncertainVector2[LinearChargeDensity]: ...
    @overload
    def __truediv__(
        self: _UncertainVector2Operators[Current], other: Uncertain[Voltage] | Voltage
    ) -> UncertainVector2[Conductance]: ...
    @overload
    def __truediv__(
        self: _UncertainVector2Operators[Current],
        other: Uncertain[VolumeChargeDensity] | VolumeChargeDensity,
    ) -> UncertainVector2[VolumetricFlowRate]: ...
    @overload
    def __truediv__(
        self: _UncertainVector2Operators[Current],
        other: Uncertain[VolumetricFlowRate] | VolumetricFlowRate,
    ) -> UncertainVector2[VolumeChargeDensity]: ...
    @overload
    def __truediv__(
        self: _UncertainVector2Operators[CurrentDensity],
        other: Uncertain[Charge] | Charge,
    ) -> UncertainVector2[SurfaceActivity]: ...
    @overload
    def __truediv__(
        self: _UncertainVector2Operators[CurrentDensity],
        other: Uncertain[Current] | Current,
    ) -> UncertainVector2[ReciprocalArea]: ...
    @overload
    def __truediv__(
        self: _UncertainVector2Operators[CurrentDensity],
        other: Uncertain[CurrentDensity] | CurrentDensity,
    ) -> UncertainVector2[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainVector2Operators[CurrentDensity],
        other: Uncertain[ElectricFieldStrength] | ElectricFieldStrength,
    ) -> UncertainVector2[ElectricalConductivity]: ...
    @overload
    def __truediv__(
        self: _UncertainVector2Operators[CurrentDensity],
        other: Uncertain[ElectricalConductivity] | ElectricalConductivity,
    ) -> UncertainVector2[ElectricFieldStrength]: ...
    @overload
    def __truediv__(
        self: _UncertainVector2Operators[CurrentDensity],
        other: Uncertain[Frequency] | Frequency,
    ) -> UncertainVector2[SurfaceChargeDensity]: ...
    @overload
    def __truediv__(
        self: _UncertainVector2Operators[CurrentDensity],
        other: Uncertain[Proportion] | Proportion,
    ) -> UncertainVector2[CurrentDensity]: ...
    @overload
    def __truediv__(
        self: _UncertainVector2Operators[CurrentDensity],
        other: Uncertain[ReciprocalArea] | ReciprocalArea,
    ) -> UncertainVector2[Current]: ...
    @overload
    def __truediv__(
        self: _UncertainVector2Operators[CurrentDensity],
        other: Uncertain[SurfaceActivity] | SurfaceActivity,
    ) -> UncertainVector2[Charge]: ...
    @overload
    def __truediv__(
        self: _UncertainVector2Operators[CurrentDensity],
        other: Uncertain[SurfaceChargeDensity] | SurfaceChargeDensity,
    ) -> UncertainVector2[Frequency]: ...
    @overload
    def __truediv__(
        self: _UncertainVector2Operators[CurrentDensity],
        other: Uncertain[Velocity] | Velocity,
    ) -> UncertainVector2[VolumeChargeDensity]: ...
    @overload
    def __truediv__(
        self: _UncertainVector2Operators[CurrentDensity],
        other: Uncertain[VolumeChargeDensity] | VolumeChargeDensity,
    ) -> UncertainVector2[Velocity]: ...
    @overload
    def __truediv__(
        self: _UncertainVector2Operators[ElectricFieldStrength],
        other: Uncertain[Current] | Current,
    ) -> UncertainVector2[ResistancePerLength]: ...
    @overload
    def __truediv__(
        self: _UncertainVector2Operators[ElectricFieldStrength],
        other: Uncertain[CurrentDensity] | CurrentDensity,
    ) -> UncertainVector2[ElectricalResistivity]: ...
    @overload
    def __truediv__(
        self: _UncertainVector2Operators[ElectricFieldStrength],
        other: Uncertain[ElectricFieldStrength] | ElectricFieldStrength,
    ) -> UncertainVector2[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainVector2Operators[ElectricFieldStrength],
        other: Uncertain[ElectricalResistivity] | ElectricalResistivity,
    ) -> UncertainVector2[CurrentDensity]: ...
    @overload
    def __truediv__(
        self: _UncertainVector2Operators[ElectricFieldStrength],
        other: Uncertain[MagneticFieldStrength] | MagneticFieldStrength,
    ) -> UncertainVector2[Resistance]: ...
    @overload
    def __truediv__(
        self: _UncertainVector2Operators[ElectricFieldStrength],
        other: Uncertain[MagneticFluxDensity] | MagneticFluxDensity,
    ) -> UncertainVector2[Velocity]: ...
    @overload
    def __truediv__(
        self: _UncertainVector2Operators[ElectricFieldStrength],
        other: Uncertain[Proportion] | Proportion,
    ) -> UncertainVector2[ElectricFieldStrength]: ...
    @overload
    def __truediv__(
        self: _UncertainVector2Operators[ElectricFieldStrength],
        other: Uncertain[Resistance] | Resistance,
    ) -> UncertainVector2[MagneticFieldStrength]: ...
    @overload
    def __truediv__(
        self: _UncertainVector2Operators[ElectricFieldStrength],
        other: Uncertain[ResistancePerLength] | ResistancePerLength,
    ) -> UncertainVector2[Current]: ...
    @overload
    def __truediv__(
        self: _UncertainVector2Operators[ElectricFieldStrength],
        other: Uncertain[Velocity] | Velocity,
    ) -> UncertainVector2[MagneticFluxDensity]: ...
    @overload
    def __truediv__(
        self: _UncertainVector2Operators[ElectricFluxDensity],
        other: Uncertain[ElectricFieldStrength] | ElectricFieldStrength,
    ) -> UncertainVector2[Permittivity]: ...
    @overload
    def __truediv__(
        self: _UncertainVector2Operators[ElectricFluxDensity],
        other: Uncertain[ElectricFluxDensity] | ElectricFluxDensity,
    ) -> UncertainVector2[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainVector2Operators[ElectricFluxDensity],
        other: Uncertain[Permittivity] | Permittivity,
    ) -> UncertainVector2[ElectricFieldStrength]: ...
    @overload
    def __truediv__(
        self: _UncertainVector2Operators[ElectricFluxDensity],
        other: Uncertain[Proportion] | Proportion,
    ) -> UncertainVector2[ElectricFluxDensity]: ...
    @overload
    def __truediv__(
        self: _UncertainVector2Operators[FirstMomentOfMass],
        other: Uncertain[FirstMomentOfMass] | FirstMomentOfMass,
    ) -> UncertainVector2[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainVector2Operators[FirstMomentOfMass],
        other: Uncertain[Force] | Force,
    ) -> UncertainVector2[TimeSquared]: ...
    @overload
    def __truediv__(
        self: _UncertainVector2Operators[FirstMomentOfMass],
        other: Uncertain[Impulse] | Impulse,
    ) -> UncertainVector2[Time]: ...
    @overload
    def __truediv__(
        self: _UncertainVector2Operators[FirstMomentOfMass],
        other: Uncertain[Length] | Length,
    ) -> UncertainVector2[Mass]: ...
    @overload
    def __truediv__(
        self: _UncertainVector2Operators[FirstMomentOfMass],
        other: Uncertain[Mass] | Mass,
    ) -> UncertainVector2[Length]: ...
    @overload
    def __truediv__(
        self: _UncertainVector2Operators[FirstMomentOfMass],
        other: Uncertain[Momentum] | Momentum,
    ) -> UncertainVector2[Time]: ...
    @overload
    def __truediv__(
        self: _UncertainVector2Operators[FirstMomentOfMass],
        other: Uncertain[Proportion] | Proportion,
    ) -> UncertainVector2[FirstMomentOfMass]: ...
    @overload
    def __truediv__(
        self: _UncertainVector2Operators[FirstMomentOfMass],
        other: Uncertain[TimeSquared] | TimeSquared,
    ) -> UncertainVector2[Force]: ...
    @overload
    def __truediv__(
        self: _UncertainVector2Operators[Force],
        other: Uncertain[Acceleration] | Acceleration,
    ) -> UncertainVector2[Mass]: ...
    @overload
    def __truediv__(
        self: _UncertainVector2Operators[Force],
        other: Uncertain[AngularVelocity] | AngularVelocity,
    ) -> UncertainVector2[Momentum]: ...
    @overload
    def __truediv__(
        self: _UncertainVector2Operators[Force], other: Uncertain[Area] | Area
    ) -> UncertainVector2[Pressure]: ...
    @overload
    def __truediv__(
        self: _UncertainVector2Operators[Force], other: Uncertain[Charge] | Charge
    ) -> UncertainVector2[ElectricFieldStrength]: ...
    @overload
    def __truediv__(
        self: _UncertainVector2Operators[Force],
        other: Uncertain[CurrentSquared] | CurrentSquared,
    ) -> UncertainVector2[Permeability]: ...
    @overload
    def __truediv__(
        self: _UncertainVector2Operators[Force],
        other: Uncertain[DynamicViscosity] | DynamicViscosity,
    ) -> UncertainVector2[KinematicViscosity]: ...
    @overload
    def __truediv__(
        self: _UncertainVector2Operators[Force],
        other: Uncertain[ElectricFieldStrength] | ElectricFieldStrength,
    ) -> UncertainVector2[Charge]: ...
    @overload
    def __truediv__(
        self: _UncertainVector2Operators[Force],
        other: Uncertain[EnergyDensity] | EnergyDensity,
    ) -> UncertainVector2[Area]: ...
    @overload
    def __truediv__(
        self: _UncertainVector2Operators[Force],
        other: Uncertain[FirstMomentOfMass] | FirstMomentOfMass,
    ) -> UncertainVector2[FrequencySquared]: ...
    @overload
    def __truediv__(
        self: _UncertainVector2Operators[Force], other: Uncertain[Force] | Force
    ) -> UncertainVector2[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainVector2Operators[Force], other: Uncertain[Frequency] | Frequency
    ) -> UncertainVector2[Impulse]: ...
    @overload
    def __truediv__(
        self: _UncertainVector2Operators[Force],
        other: Uncertain[FrequencySquared] | FrequencySquared,
    ) -> UncertainVector2[FirstMomentOfMass]: ...
    @overload
    def __truediv__(
        self: _UncertainVector2Operators[Force],
        other: Uncertain[HeatCapacity] | HeatCapacity,
    ) -> UncertainVector2[TemperatureGradient]: ...
    @overload
    def __truediv__(
        self: _UncertainVector2Operators[Force], other: Uncertain[Impulse] | Impulse
    ) -> UncertainVector2[Frequency]: ...
    @overload
    def __truediv__(
        self: _UncertainVector2Operators[Force],
        other: Uncertain[KinematicViscosity] | KinematicViscosity,
    ) -> UncertainVector2[DynamicViscosity]: ...
    @overload
    def __truediv__(
        self: _UncertainVector2Operators[Force], other: Uncertain[Length] | Length
    ) -> UncertainVector2[SurfaceTension]: ...
    @overload
    def __truediv__(
        self: _UncertainVector2Operators[Force],
        other: Uncertain[LinearChargeDensity] | LinearChargeDensity,
    ) -> UncertainVector2[Voltage]: ...
    @overload
    def __truediv__(
        self: _UncertainVector2Operators[Force],
        other: Uncertain[MagneticFieldStrength] | MagneticFieldStrength,
    ) -> UncertainVector2[MagneticFlux]: ...
    @overload
    def __truediv__(
        self: _UncertainVector2Operators[Force],
        other: Uncertain[MagneticFlux] | MagneticFlux,
    ) -> UncertainVector2[MagneticFieldStrength]: ...
    @overload
    def __truediv__(
        self: _UncertainVector2Operators[Force], other: Uncertain[Mass] | Mass
    ) -> UncertainVector2[Acceleration]: ...
    @overload
    def __truediv__(
        self: _UncertainVector2Operators[Force],
        other: Uncertain[MassFlowRate] | MassFlowRate,
    ) -> UncertainVector2[Velocity]: ...
    @overload
    def __truediv__(
        self: _UncertainVector2Operators[Force], other: Uncertain[Momentum] | Momentum
    ) -> UncertainVector2[Frequency]: ...
    @overload
    def __truediv__(
        self: _UncertainVector2Operators[Force],
        other: Uncertain[Permeability] | Permeability,
    ) -> UncertainVector2[CurrentSquared]: ...
    @overload
    def __truediv__(
        self: _UncertainVector2Operators[Force],
        other: Uncertain[Permittivity] | Permittivity,
    ) -> UncertainVector2[VoltageSquared]: ...
    @overload
    def __truediv__(
        self: _UncertainVector2Operators[Force], other: Uncertain[Pressure] | Pressure
    ) -> UncertainVector2[Area]: ...
    @overload
    def __truediv__(
        self: _UncertainVector2Operators[Force],
        other: Uncertain[Proportion] | Proportion,
    ) -> UncertainVector2[Force]: ...
    @overload
    def __truediv__(
        self: _UncertainVector2Operators[Force],
        other: Uncertain[SurfaceTension] | SurfaceTension,
    ) -> UncertainVector2[Length]: ...
    @overload
    def __truediv__(
        self: _UncertainVector2Operators[Force],
        other: Uncertain[TemperatureGradient] | TemperatureGradient,
    ) -> UncertainVector2[HeatCapacity]: ...
    @overload
    def __truediv__(
        self: _UncertainVector2Operators[Force], other: Uncertain[Velocity] | Velocity
    ) -> UncertainVector2[MassFlowRate]: ...
    @overload
    def __truediv__(
        self: _UncertainVector2Operators[Force], other: Uncertain[Voltage] | Voltage
    ) -> UncertainVector2[LinearChargeDensity]: ...
    @overload
    def __truediv__(
        self: _UncertainVector2Operators[Force],
        other: Uncertain[VoltageSquared] | VoltageSquared,
    ) -> UncertainVector2[Permittivity]: ...
    @overload
    def __truediv__(
        self: _UncertainVector2Operators[Impulse], other: Uncertain[Area] | Area
    ) -> UncertainVector2[DynamicViscosity]: ...
    @overload
    def __truediv__(
        self: _UncertainVector2Operators[Impulse],
        other: Uncertain[DynamicViscosity] | DynamicViscosity,
    ) -> UncertainVector2[Area]: ...
    @overload
    def __truediv__(
        self: _UncertainVector2Operators[Impulse],
        other: Uncertain[FirstMomentOfMass] | FirstMomentOfMass,
    ) -> UncertainVector2[Frequency]: ...
    @overload
    def __truediv__(
        self: _UncertainVector2Operators[Impulse], other: Uncertain[Force] | Force
    ) -> UncertainVector2[Time]: ...
    @overload
    def __truediv__(
        self: _UncertainVector2Operators[Impulse],
        other: Uncertain[Frequency] | Frequency,
    ) -> UncertainVector2[FirstMomentOfMass]: ...
    @overload
    def __truediv__(
        self: _UncertainVector2Operators[Impulse], other: Uncertain[Impulse] | Impulse
    ) -> UncertainVector2[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainVector2Operators[Impulse], other: Uncertain[Length] | Length
    ) -> UncertainVector2[MassFlowRate]: ...
    @overload
    def __truediv__(
        self: _UncertainVector2Operators[Impulse],
        other: Uncertain[LinearChargeDensity] | LinearChargeDensity,
    ) -> UncertainVector2[MagneticFlux]: ...
    @overload
    def __truediv__(
        self: _UncertainVector2Operators[Impulse],
        other: Uncertain[MagneticFlux] | MagneticFlux,
    ) -> UncertainVector2[LinearChargeDensity]: ...
    @overload
    def __truediv__(
        self: _UncertainVector2Operators[Impulse], other: Uncertain[Mass] | Mass
    ) -> UncertainVector2[Velocity]: ...
    @overload
    def __truediv__(
        self: _UncertainVector2Operators[Impulse],
        other: Uncertain[MassFlowRate] | MassFlowRate,
    ) -> UncertainVector2[Length]: ...
    @overload
    def __truediv__(
        self: _UncertainVector2Operators[Impulse], other: Uncertain[Momentum] | Momentum
    ) -> UncertainVector2[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainVector2Operators[Impulse],
        other: Uncertain[Proportion] | Proportion,
    ) -> UncertainVector2[Impulse]: ...
    @overload
    def __truediv__(
        self: _UncertainVector2Operators[Impulse], other: Uncertain[Time] | Time
    ) -> UncertainVector2[Force]: ...
    @overload
    def __truediv__(
        self: _UncertainVector2Operators[Impulse], other: Uncertain[Velocity] | Velocity
    ) -> UncertainVector2[Mass]: ...
    @overload
    def __truediv__(
        self: _UncertainVector2Operators[Jerk],
        other: Uncertain[Acceleration] | Acceleration,
    ) -> UncertainVector2[Frequency]: ...
    @overload
    def __truediv__(
        self: _UncertainVector2Operators[Jerk],
        other: Uncertain[AngularJerk] | AngularJerk,
    ) -> UncertainVector2[Length]: ...
    @overload
    def __truediv__(
        self: _UncertainVector2Operators[Jerk],
        other: Uncertain[ElectricFieldStrength] | ElectricFieldStrength,
    ) -> UncertainVector2[SpecificCurrent]: ...
    @overload
    def __truediv__(
        self: _UncertainVector2Operators[Jerk], other: Uncertain[Force] | Force
    ) -> UncertainVector2[SpecificActivity]: ...
    @overload
    def __truediv__(
        self: _UncertainVector2Operators[Jerk], other: Uncertain[Frequency] | Frequency
    ) -> UncertainVector2[Acceleration]: ...
    @overload
    def __truediv__(
        self: _UncertainVector2Operators[Jerk],
        other: Uncertain[FrequencySquared] | FrequencySquared,
    ) -> UncertainVector2[Velocity]: ...
    @overload
    def __truediv__(
        self: _UncertainVector2Operators[Jerk], other: Uncertain[Jerk] | Jerk
    ) -> UncertainVector2[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainVector2Operators[Jerk],
        other: Uncertain[Proportion] | Proportion,
    ) -> UncertainVector2[Jerk]: ...
    @overload
    def __truediv__(
        self: _UncertainVector2Operators[Jerk], other: Uncertain[Snap] | Snap
    ) -> UncertainVector2[Time]: ...
    @overload
    def __truediv__(
        self: _UncertainVector2Operators[Jerk],
        other: Uncertain[SpecificActivity] | SpecificActivity,
    ) -> UncertainVector2[Force]: ...
    @overload
    def __truediv__(
        self: _UncertainVector2Operators[Jerk],
        other: Uncertain[SpecificCurrent] | SpecificCurrent,
    ) -> UncertainVector2[ElectricFieldStrength]: ...
    @overload
    def __truediv__(
        self: _UncertainVector2Operators[Jerk], other: Uncertain[Time] | Time
    ) -> UncertainVector2[Snap]: ...
    @overload
    def __truediv__(
        self: _UncertainVector2Operators[Jerk], other: Uncertain[Velocity] | Velocity
    ) -> UncertainVector2[FrequencySquared]: ...
    @overload
    def __truediv__(
        self: _UncertainVector2Operators[Length],
        other: Uncertain[Acceleration] | Acceleration,
    ) -> UncertainVector2[TimeSquared]: ...
    @overload
    def __truediv__(
        self: _UncertainVector2Operators[Length],
        other: Uncertain[AngularDisplacement] | AngularDisplacement,
    ) -> UncertainVector2[Length]: ...
    @overload
    def __truediv__(
        self: _UncertainVector2Operators[Length],
        other: Uncertain[Conductance] | Conductance,
    ) -> UncertainVector2[ElectricalResistivity]: ...
    @overload
    def __truediv__(
        self: _UncertainVector2Operators[Length],
        other: Uncertain[ElectricalResistivity] | ElectricalResistivity,
    ) -> UncertainVector2[Conductance]: ...
    @overload
    def __truediv__(
        self: _UncertainVector2Operators[Length],
        other: Uncertain[FuelEconomy] | FuelEconomy,
    ) -> UncertainVector2[Volume]: ...
    @overload
    def __truediv__(
        self: _UncertainVector2Operators[Length], other: Uncertain[Jerk] | Jerk
    ) -> UncertainVector2[TimeCubed]: ...
    @overload
    def __truediv__(
        self: _UncertainVector2Operators[Length], other: Uncertain[Length] | Length
    ) -> UncertainVector2[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainVector2Operators[Length],
        other: Uncertain[LengthTemperature] | LengthTemperature,
    ) -> UncertainVector2[ReciprocalTemperature]: ...
    @overload
    def __truediv__(
        self: _UncertainVector2Operators[Length],
        other: Uncertain[Proportion] | Proportion,
    ) -> UncertainVector2[Length]: ...
    @overload
    def __truediv__(
        self: _UncertainVector2Operators[Length],
        other: Uncertain[ReciprocalArea] | ReciprocalArea,
    ) -> UncertainVector2[Volume]: ...
    @overload
    def __truediv__(
        self: _UncertainVector2Operators[Length],
        other: Uncertain[ReciprocalTemperature] | ReciprocalTemperature,
    ) -> UncertainVector2[LengthTemperature]: ...
    @overload
    def __truediv__(
        self: _UncertainVector2Operators[Length], other: Uncertain[Snap] | Snap
    ) -> UncertainVector2[TimeFourthPower]: ...
    @overload
    def __truediv__(
        self: _UncertainVector2Operators[Length], other: Uncertain[Time] | Time
    ) -> UncertainVector2[Velocity]: ...
    @overload
    def __truediv__(
        self: _UncertainVector2Operators[Length],
        other: Uncertain[TimeCubed] | TimeCubed,
    ) -> UncertainVector2[Jerk]: ...
    @overload
    def __truediv__(
        self: _UncertainVector2Operators[Length],
        other: Uncertain[TimeFourthPower] | TimeFourthPower,
    ) -> UncertainVector2[Snap]: ...
    @overload
    def __truediv__(
        self: _UncertainVector2Operators[Length],
        other: Uncertain[TimeSquared] | TimeSquared,
    ) -> UncertainVector2[Acceleration]: ...
    @overload
    def __truediv__(
        self: _UncertainVector2Operators[Length], other: Uncertain[Velocity] | Velocity
    ) -> UncertainVector2[Time]: ...
    @overload
    def __truediv__(
        self: _UncertainVector2Operators[Length], other: Uncertain[Volume] | Volume
    ) -> UncertainVector2[ReciprocalArea]: ...
    @overload
    def __truediv__(
        self: _UncertainVector2Operators[MagneticFieldStrength],
        other: Uncertain[Conductance] | Conductance,
    ) -> UncertainVector2[ElectricFieldStrength]: ...
    @overload
    def __truediv__(
        self: _UncertainVector2Operators[MagneticFieldStrength],
        other: Uncertain[CurrentDensity] | CurrentDensity,
    ) -> UncertainVector2[Length]: ...
    @overload
    def __truediv__(
        self: _UncertainVector2Operators[MagneticFieldStrength],
        other: Uncertain[DynamicViscosity] | DynamicViscosity,
    ) -> UncertainVector2[SpecificCharge]: ...
    @overload
    def __truediv__(
        self: _UncertainVector2Operators[MagneticFieldStrength],
        other: Uncertain[ElectricFieldStrength] | ElectricFieldStrength,
    ) -> UncertainVector2[Conductance]: ...
    @overload
    def __truediv__(
        self: _UncertainVector2Operators[MagneticFieldStrength],
        other: Uncertain[ElectricalConductivity] | ElectricalConductivity,
    ) -> UncertainVector2[Voltage]: ...
    @overload
    def __truediv__(
        self: _UncertainVector2Operators[MagneticFieldStrength],
        other: Uncertain[Frequency] | Frequency,
    ) -> UncertainVector2[LinearChargeDensity]: ...
    @overload
    def __truediv__(
        self: _UncertainVector2Operators[MagneticFieldStrength],
        other: Uncertain[KinematicViscosity] | KinematicViscosity,
    ) -> UncertainVector2[VolumeChargeDensity]: ...
    @overload
    def __truediv__(
        self: _UncertainVector2Operators[MagneticFieldStrength],
        other: Uncertain[Length] | Length,
    ) -> UncertainVector2[CurrentDensity]: ...
    @overload
    def __truediv__(
        self: _UncertainVector2Operators[MagneticFieldStrength],
        other: Uncertain[LinearChargeDensity] | LinearChargeDensity,
    ) -> UncertainVector2[Frequency]: ...
    @overload
    def __truediv__(
        self: _UncertainVector2Operators[MagneticFieldStrength],
        other: Uncertain[MagneticFieldStrength] | MagneticFieldStrength,
    ) -> UncertainVector2[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainVector2Operators[MagneticFieldStrength],
        other: Uncertain[Proportion] | Proportion,
    ) -> UncertainVector2[MagneticFieldStrength]: ...
    @overload
    def __truediv__(
        self: _UncertainVector2Operators[MagneticFieldStrength],
        other: Uncertain[SpecificCharge] | SpecificCharge,
    ) -> UncertainVector2[DynamicViscosity]: ...
    @overload
    def __truediv__(
        self: _UncertainVector2Operators[MagneticFieldStrength],
        other: Uncertain[SurfaceChargeDensity] | SurfaceChargeDensity,
    ) -> UncertainVector2[Velocity]: ...
    @overload
    def __truediv__(
        self: _UncertainVector2Operators[MagneticFieldStrength],
        other: Uncertain[Velocity] | Velocity,
    ) -> UncertainVector2[SurfaceChargeDensity]: ...
    @overload
    def __truediv__(
        self: _UncertainVector2Operators[MagneticFieldStrength],
        other: Uncertain[Voltage] | Voltage,
    ) -> UncertainVector2[ElectricalConductivity]: ...
    @overload
    def __truediv__(
        self: _UncertainVector2Operators[MagneticFieldStrength],
        other: Uncertain[VolumeChargeDensity] | VolumeChargeDensity,
    ) -> UncertainVector2[KinematicViscosity]: ...
    @overload
    def __truediv__(
        self: _UncertainVector2Operators[MagneticFluxDensity],
        other: Uncertain[CurrentDensity] | CurrentDensity,
    ) -> UncertainVector2[Inductance]: ...
    @overload
    def __truediv__(
        self: _UncertainVector2Operators[MagneticFluxDensity],
        other: Uncertain[ElectricalResistivity] | ElectricalResistivity,
    ) -> UncertainVector2[VolumeChargeDensity]: ...
    @overload
    def __truediv__(
        self: _UncertainVector2Operators[MagneticFluxDensity],
        other: Uncertain[Inductance] | Inductance,
    ) -> UncertainVector2[CurrentDensity]: ...
    @overload
    def __truediv__(
        self: _UncertainVector2Operators[MagneticFluxDensity],
        other: Uncertain[LinearChargeDensity] | LinearChargeDensity,
    ) -> UncertainVector2[ResistancePerLength]: ...
    @overload
    def __truediv__(
        self: _UncertainVector2Operators[MagneticFluxDensity],
        other: Uncertain[MagneticFieldStrength] | MagneticFieldStrength,
    ) -> UncertainVector2[Permeability]: ...
    @overload
    def __truediv__(
        self: _UncertainVector2Operators[MagneticFluxDensity],
        other: Uncertain[MagneticFlux] | MagneticFlux,
    ) -> UncertainVector2[ReciprocalArea]: ...
    @overload
    def __truediv__(
        self: _UncertainVector2Operators[MagneticFluxDensity],
        other: Uncertain[MagneticFluxDensity] | MagneticFluxDensity,
    ) -> UncertainVector2[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainVector2Operators[MagneticFluxDensity],
        other: Uncertain[Permeability] | Permeability,
    ) -> UncertainVector2[MagneticFieldStrength]: ...
    @overload
    def __truediv__(
        self: _UncertainVector2Operators[MagneticFluxDensity],
        other: Uncertain[Proportion] | Proportion,
    ) -> UncertainVector2[MagneticFluxDensity]: ...
    @overload
    def __truediv__(
        self: _UncertainVector2Operators[MagneticFluxDensity],
        other: Uncertain[ReciprocalArea] | ReciprocalArea,
    ) -> UncertainVector2[MagneticFlux]: ...
    @overload
    def __truediv__(
        self: _UncertainVector2Operators[MagneticFluxDensity],
        other: Uncertain[Resistance] | Resistance,
    ) -> UncertainVector2[SurfaceChargeDensity]: ...
    @overload
    def __truediv__(
        self: _UncertainVector2Operators[MagneticFluxDensity],
        other: Uncertain[ResistancePerLength] | ResistancePerLength,
    ) -> UncertainVector2[LinearChargeDensity]: ...
    @overload
    def __truediv__(
        self: _UncertainVector2Operators[MagneticFluxDensity],
        other: Uncertain[SurfaceChargeDensity] | SurfaceChargeDensity,
    ) -> UncertainVector2[Resistance]: ...
    @overload
    def __truediv__(
        self: _UncertainVector2Operators[MagneticFluxDensity],
        other: Uncertain[VolumeChargeDensity] | VolumeChargeDensity,
    ) -> UncertainVector2[ElectricalResistivity]: ...
    @overload
    def __truediv__(
        self: _UncertainVector2Operators[Magnetization],
        other: Uncertain[Magnetization] | Magnetization,
    ) -> UncertainVector2[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainVector2Operators[Magnetization],
        other: Uncertain[Proportion] | Proportion,
    ) -> UncertainVector2[Magnetization]: ...
    @overload
    def __truediv__(
        self: _UncertainVector2Operators[Momentum],
        other: Uncertain[AngularVelocity] | AngularVelocity,
    ) -> UncertainVector2[FirstMomentOfMass]: ...
    @overload
    def __truediv__(
        self: _UncertainVector2Operators[Momentum], other: Uncertain[Area] | Area
    ) -> UncertainVector2[DynamicViscosity]: ...
    @overload
    def __truediv__(
        self: _UncertainVector2Operators[Momentum],
        other: Uncertain[DynamicViscosity] | DynamicViscosity,
    ) -> UncertainVector2[Area]: ...
    @overload
    def __truediv__(
        self: _UncertainVector2Operators[Momentum],
        other: Uncertain[FirstMomentOfMass] | FirstMomentOfMass,
    ) -> UncertainVector2[Frequency]: ...
    @overload
    def __truediv__(
        self: _UncertainVector2Operators[Momentum], other: Uncertain[Force] | Force
    ) -> UncertainVector2[Time]: ...
    @overload
    def __truediv__(
        self: _UncertainVector2Operators[Momentum],
        other: Uncertain[Frequency] | Frequency,
    ) -> UncertainVector2[FirstMomentOfMass]: ...
    @overload
    def __truediv__(
        self: _UncertainVector2Operators[Momentum], other: Uncertain[Impulse] | Impulse
    ) -> UncertainVector2[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainVector2Operators[Momentum], other: Uncertain[Length] | Length
    ) -> UncertainVector2[MassFlowRate]: ...
    @overload
    def __truediv__(
        self: _UncertainVector2Operators[Momentum],
        other: Uncertain[LinearChargeDensity] | LinearChargeDensity,
    ) -> UncertainVector2[MagneticFlux]: ...
    @overload
    def __truediv__(
        self: _UncertainVector2Operators[Momentum],
        other: Uncertain[MagneticFlux] | MagneticFlux,
    ) -> UncertainVector2[LinearChargeDensity]: ...
    @overload
    def __truediv__(
        self: _UncertainVector2Operators[Momentum], other: Uncertain[Mass] | Mass
    ) -> UncertainVector2[Velocity]: ...
    @overload
    def __truediv__(
        self: _UncertainVector2Operators[Momentum],
        other: Uncertain[MassFlowRate] | MassFlowRate,
    ) -> UncertainVector2[Length]: ...
    @overload
    def __truediv__(
        self: _UncertainVector2Operators[Momentum],
        other: Uncertain[Momentum] | Momentum,
    ) -> UncertainVector2[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainVector2Operators[Momentum],
        other: Uncertain[Proportion] | Proportion,
    ) -> UncertainVector2[Momentum]: ...
    @overload
    def __truediv__(
        self: _UncertainVector2Operators[Momentum], other: Uncertain[Time] | Time
    ) -> UncertainVector2[Force]: ...
    @overload
    def __truediv__(
        self: _UncertainVector2Operators[Momentum],
        other: Uncertain[Velocity] | Velocity,
    ) -> UncertainVector2[Mass]: ...
    @overload
    def __truediv__(
        self: _UncertainVector2Operators[Snap],
        other: Uncertain[Acceleration] | Acceleration,
    ) -> UncertainVector2[FrequencySquared]: ...
    @overload
    def __truediv__(
        self: _UncertainVector2Operators[Snap], other: Uncertain[Frequency] | Frequency
    ) -> UncertainVector2[Jerk]: ...
    @overload
    def __truediv__(
        self: _UncertainVector2Operators[Snap],
        other: Uncertain[FrequencySquared] | FrequencySquared,
    ) -> UncertainVector2[Acceleration]: ...
    @overload
    def __truediv__(
        self: _UncertainVector2Operators[Snap], other: Uncertain[Jerk] | Jerk
    ) -> UncertainVector2[Frequency]: ...
    @overload
    def __truediv__(
        self: _UncertainVector2Operators[Snap],
        other: Uncertain[Proportion] | Proportion,
    ) -> UncertainVector2[Snap]: ...
    @overload
    def __truediv__(
        self: _UncertainVector2Operators[Snap], other: Uncertain[Snap] | Snap
    ) -> UncertainVector2[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainVector2Operators[TemperatureGradient],
        other: Uncertain[LengthTemperature] | LengthTemperature,
    ) -> UncertainVector2[ReciprocalArea]: ...
    @overload
    def __truediv__(
        self: _UncertainVector2Operators[TemperatureGradient],
        other: Uncertain[Proportion] | Proportion,
    ) -> UncertainVector2[TemperatureGradient]: ...
    @overload
    def __truediv__(
        self: _UncertainVector2Operators[TemperatureGradient],
        other: Uncertain[ReciprocalArea] | ReciprocalArea,
    ) -> UncertainVector2[LengthTemperature]: ...
    @overload
    def __truediv__(
        self: _UncertainVector2Operators[TemperatureGradient],
        other: Uncertain[TemperatureGradient] | TemperatureGradient,
    ) -> UncertainVector2[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainVector2Operators[Torque],
        other: Uncertain[AngularAcceleration] | AngularAcceleration,
    ) -> UncertainVector2[MomentOfInertia]: ...
    @overload
    def __truediv__(
        self: _UncertainVector2Operators[Torque],
        other: Uncertain[AngularMomentum] | AngularMomentum,
    ) -> UncertainVector2[Frequency]: ...
    @overload
    def __truediv__(
        self: _UncertainVector2Operators[Torque], other: Uncertain[Force] | Force
    ) -> UncertainVector2[Length]: ...
    @overload
    def __truediv__(
        self: _UncertainVector2Operators[Torque],
        other: Uncertain[Frequency] | Frequency,
    ) -> UncertainVector2[AngularMomentum]: ...
    @overload
    def __truediv__(
        self: _UncertainVector2Operators[Torque], other: Uncertain[Length] | Length
    ) -> UncertainVector2[Force]: ...
    @overload
    def __truediv__(
        self: _UncertainVector2Operators[Torque],
        other: Uncertain[MomentOfInertia] | MomentOfInertia,
    ) -> UncertainVector2[AngularAcceleration]: ...
    @overload
    def __truediv__(
        self: _UncertainVector2Operators[Torque],
        other: Uncertain[Proportion] | Proportion,
    ) -> UncertainVector2[Torque]: ...
    @overload
    def __truediv__(
        self: _UncertainVector2Operators[Torque], other: Uncertain[Torque] | Torque
    ) -> UncertainVector2[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainVector2Operators[Velocity],
        other: Uncertain[Acceleration] | Acceleration,
    ) -> UncertainVector2[Time]: ...
    @overload
    def __truediv__(
        self: _UncertainVector2Operators[Velocity],
        other: Uncertain[AngularVelocity] | AngularVelocity,
    ) -> UncertainVector2[Length]: ...
    @overload
    def __truediv__(
        self: _UncertainVector2Operators[Velocity],
        other: Uncertain[FirstMomentOfMass] | FirstMomentOfMass,
    ) -> UncertainVector2[SpecificActivity]: ...
    @overload
    def __truediv__(
        self: _UncertainVector2Operators[Velocity],
        other: Uncertain[Frequency] | Frequency,
    ) -> UncertainVector2[Length]: ...
    @overload
    def __truediv__(
        self: _UncertainVector2Operators[Velocity], other: Uncertain[Jerk] | Jerk
    ) -> UncertainVector2[TimeSquared]: ...
    @overload
    def __truediv__(
        self: _UncertainVector2Operators[Velocity], other: Uncertain[Length] | Length
    ) -> UncertainVector2[Frequency]: ...
    @overload
    def __truediv__(
        self: _UncertainVector2Operators[Velocity],
        other: Uncertain[Proportion] | Proportion,
    ) -> UncertainVector2[Velocity]: ...
    @overload
    def __truediv__(
        self: _UncertainVector2Operators[Velocity],
        other: Uncertain[ReciprocalArea] | ReciprocalArea,
    ) -> UncertainVector2[VolumetricFlowRate]: ...
    @overload
    def __truediv__(
        self: _UncertainVector2Operators[Velocity], other: Uncertain[Snap] | Snap
    ) -> UncertainVector2[TimeCubed]: ...
    @overload
    def __truediv__(
        self: _UncertainVector2Operators[Velocity],
        other: Uncertain[SpecificActivity] | SpecificActivity,
    ) -> UncertainVector2[FirstMomentOfMass]: ...
    @overload
    def __truediv__(
        self: _UncertainVector2Operators[Velocity],
        other: Uncertain[SurfaceActivity] | SurfaceActivity,
    ) -> UncertainVector2[Volume]: ...
    @overload
    def __truediv__(
        self: _UncertainVector2Operators[Velocity], other: Uncertain[Time] | Time
    ) -> UncertainVector2[Acceleration]: ...
    @overload
    def __truediv__(
        self: _UncertainVector2Operators[Velocity],
        other: Uncertain[TimeCubed] | TimeCubed,
    ) -> UncertainVector2[Snap]: ...
    @overload
    def __truediv__(
        self: _UncertainVector2Operators[Velocity],
        other: Uncertain[TimeSquared] | TimeSquared,
    ) -> UncertainVector2[Jerk]: ...
    @overload
    def __truediv__(
        self: _UncertainVector2Operators[Velocity],
        other: Uncertain[Velocity] | Velocity,
    ) -> UncertainVector2[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainVector2Operators[Velocity], other: Uncertain[Volume] | Volume
    ) -> UncertainVector2[SurfaceActivity]: ...
    @overload
    def __truediv__(
        self: _UncertainVector2Operators[Velocity],
        other: Uncertain[VolumetricFlowRate] | VolumetricFlowRate,
    ) -> UncertainVector2[ReciprocalArea]: ...
    @overload
    def __truediv__(
        self: _UncertainVector2Operators[Voltage], other: Uncertain[Current] | Current
    ) -> UncertainVector2[Resistance]: ...
    @overload
    def __truediv__(
        self: _UncertainVector2Operators[Voltage],
        other: Uncertain[ElectricFieldStrength] | ElectricFieldStrength,
    ) -> UncertainVector2[Length]: ...
    @overload
    def __truediv__(
        self: _UncertainVector2Operators[Voltage],
        other: Uncertain[ElectricalResistivity] | ElectricalResistivity,
    ) -> UncertainVector2[MagneticFieldStrength]: ...
    @overload
    def __truediv__(
        self: _UncertainVector2Operators[Voltage],
        other: Uncertain[Frequency] | Frequency,
    ) -> UncertainVector2[MagneticFlux]: ...
    @overload
    def __truediv__(
        self: _UncertainVector2Operators[Voltage],
        other: Uncertain[KinematicViscosity] | KinematicViscosity,
    ) -> UncertainVector2[MagneticFluxDensity]: ...
    @overload
    def __truediv__(
        self: _UncertainVector2Operators[Voltage], other: Uncertain[Length] | Length
    ) -> UncertainVector2[ElectricFieldStrength]: ...
    @overload
    def __truediv__(
        self: _UncertainVector2Operators[Voltage],
        other: Uncertain[MagneticFieldStrength] | MagneticFieldStrength,
    ) -> UncertainVector2[ElectricalResistivity]: ...
    @overload
    def __truediv__(
        self: _UncertainVector2Operators[Voltage],
        other: Uncertain[MagneticFlux] | MagneticFlux,
    ) -> UncertainVector2[Frequency]: ...
    @overload
    def __truediv__(
        self: _UncertainVector2Operators[Voltage],
        other: Uncertain[MagneticFluxDensity] | MagneticFluxDensity,
    ) -> UncertainVector2[KinematicViscosity]: ...
    @overload
    def __truediv__(
        self: _UncertainVector2Operators[Voltage],
        other: Uncertain[Proportion] | Proportion,
    ) -> UncertainVector2[Voltage]: ...
    @overload
    def __truediv__(
        self: _UncertainVector2Operators[Voltage],
        other: Uncertain[Resistance] | Resistance,
    ) -> UncertainVector2[Current]: ...
    @overload
    def __truediv__(
        self: _UncertainVector2Operators[Voltage], other: Uncertain[Voltage] | Voltage
    ) -> UncertainVector2[Proportion]: ...
    @overload
    def __truediv__(self, other: Numeric | Proportion) -> Self: ...
    def __truediv__(self, other: Any) -> Any:
        return self._operate("__truediv__", other)

    @overload
    def cross_z(
        self: _UncertainVector2Operators[AngularVelocity],
        other: UncertainVector2[Length] | Vector2[Length],
    ) -> Uncertain[Velocity]: ...
    @overload
    def cross_z(
        self: _UncertainVector2Operators[Length],
        other: UncertainVector2[Force] | Vector2[Force],
    ) -> Uncertain[Torque]: ...
    @overload
    def cross_z(
        self: _UncertainVector2Operators[Length],
        other: UncertainVector2[Length] | Vector2[Length],
    ) -> Uncertain[Area]: ...
    @overload
    def cross_z(
        self: _UncertainVector2Operators[Velocity],
        other: UncertainVector2[MagneticFluxDensity] | Vector2[MagneticFluxDensity],
    ) -> Uncertain[ElectricFieldStrength]: ...
    def cross_z(self, other: Any) -> Any:
        return self._operate("cross_z", other)

    @overload
    def dot(
        self: _UncertainVector2Operators[Acceleration],
        other: UncertainVector2[FirstMomentOfMass] | Vector2[FirstMomentOfMass],
    ) -> Uncertain[Energy]: ...
    @overload
    def dot(
        self: _UncertainVector2Operators[Acceleration],
        other: UncertainVector2[Impulse] | Vector2[Impulse],
    ) -> Uncertain[Power]: ...
    @overload
    def dot(
        self: _UncertainVector2Operators[Acceleration],
        other: UncertainVector2[Length] | Vector2[Length],
    ) -> Uncertain[SpecificEnergy]: ...
    @overload
    def dot(
        self: _UncertainVector2Operators[Acceleration],
        other: UncertainVector2[Momentum] | Vector2[Momentum],
    ) -> Uncertain[Power]: ...
    @overload
    def dot(
        self: _UncertainVector2Operators[Acceleration],
        other: UncertainVector2[Velocity] | Vector2[Velocity],
    ) -> Uncertain[SpecificPower]: ...
    @overload
    def dot(
        self: _UncertainVector2Operators[AngularAcceleration],
        other: UncertainVector2[AngularMomentum] | Vector2[AngularMomentum],
    ) -> Uncertain[Power]: ...
    @overload
    def dot(
        self: _UncertainVector2Operators[AngularAcceleration],
        other: UncertainVector2[Length] | Vector2[Length],
    ) -> Uncertain[Acceleration]: ...
    @overload
    def dot(
        self: _UncertainVector2Operators[AngularMomentum],
        other: UncertainVector2[AngularAcceleration] | Vector2[AngularAcceleration],
    ) -> Uncertain[Power]: ...
    @overload
    def dot(
        self: _UncertainVector2Operators[AngularMomentum],
        other: UncertainVector2[AngularVelocity] | Vector2[AngularVelocity],
    ) -> Uncertain[Energy]: ...
    @overload
    def dot(
        self: _UncertainVector2Operators[AngularVelocity],
        other: UncertainVector2[AngularMomentum] | Vector2[AngularMomentum],
    ) -> Uncertain[Energy]: ...
    @overload
    def dot(
        self: _UncertainVector2Operators[AngularVelocity],
        other: UncertainVector2[AngularVelocity] | Vector2[AngularVelocity],
    ) -> Uncertain[AngularVelocitySquared]: ...
    @overload
    def dot(
        self: _UncertainVector2Operators[AngularVelocity],
        other: UncertainVector2[FirstMomentOfMass] | Vector2[FirstMomentOfMass],
    ) -> Uncertain[Momentum]: ...
    @overload
    def dot(
        self: _UncertainVector2Operators[AngularVelocity],
        other: UncertainVector2[Length] | Vector2[Length],
    ) -> Uncertain[Velocity]: ...
    @overload
    def dot(
        self: _UncertainVector2Operators[AngularVelocity],
        other: UncertainVector2[Momentum] | Vector2[Momentum],
    ) -> Uncertain[Force]: ...
    @overload
    def dot(
        self: _UncertainVector2Operators[AngularVelocity],
        other: UncertainVector2[Torque] | Vector2[Torque],
    ) -> Uncertain[Power]: ...
    @overload
    def dot(
        self: _UncertainVector2Operators[AngularVelocity],
        other: UncertainVector2[Velocity] | Vector2[Velocity],
    ) -> Uncertain[Acceleration]: ...
    @overload
    def dot(
        self: _UncertainVector2Operators[Current],
        other: UncertainVector2[Current] | Vector2[Current],
    ) -> Uncertain[CurrentSquared]: ...
    @overload
    def dot(
        self: _UncertainVector2Operators[Current],
        other: UncertainVector2[MagneticFluxDensity] | Vector2[MagneticFluxDensity],
    ) -> Uncertain[SurfaceTension]: ...
    @overload
    def dot(
        self: _UncertainVector2Operators[Current],
        other: UncertainVector2[Voltage] | Vector2[Voltage],
    ) -> Uncertain[Power]: ...
    @overload
    def dot(
        self: _UncertainVector2Operators[CurrentDensity],
        other: UncertainVector2[Length] | Vector2[Length],
    ) -> Uncertain[MagneticFieldStrength]: ...
    @overload
    def dot(
        self: _UncertainVector2Operators[CurrentDensity],
        other: UncertainVector2[Voltage] | Vector2[Voltage],
    ) -> Uncertain[HeatFlux]: ...
    @overload
    def dot(
        self: _UncertainVector2Operators[ElectricFieldStrength],
        other: UncertainVector2[ElectricFieldStrength] | Vector2[ElectricFieldStrength],
    ) -> Uncertain[ElectricFieldStrengthSquared]: ...
    @overload
    def dot(
        self: _UncertainVector2Operators[ElectricFieldStrength],
        other: UncertainVector2[ElectricFluxDensity] | Vector2[ElectricFluxDensity],
    ) -> Uncertain[EnergyDensity]: ...
    @overload
    def dot(
        self: _UncertainVector2Operators[ElectricFieldStrength],
        other: UncertainVector2[Length] | Vector2[Length],
    ) -> Uncertain[Voltage]: ...
    @overload
    def dot(
        self: _UncertainVector2Operators[ElectricFieldStrength],
        other: UncertainVector2[MagneticFieldStrength] | Vector2[MagneticFieldStrength],
    ) -> Uncertain[HeatFlux]: ...
    @overload
    def dot(
        self: _UncertainVector2Operators[ElectricFluxDensity],
        other: UncertainVector2[ElectricFieldStrength] | Vector2[ElectricFieldStrength],
    ) -> Uncertain[EnergyDensity]: ...
    @overload
    def dot(
        self: _UncertainVector2Operators[FirstMomentOfMass],
        other: UncertainVector2[Acceleration] | Vector2[Acceleration],
    ) -> Uncertain[Energy]: ...
    @overload
    def dot(
        self: _UncertainVector2Operators[FirstMomentOfMass],
        other: UncertainVector2[AngularVelocity] | Vector2[AngularVelocity],
    ) -> Uncertain[Momentum]: ...
    @overload
    def dot(
        self: _UncertainVector2Operators[FirstMomentOfMass],
        other: UncertainVector2[Jerk] | Vector2[Jerk],
    ) -> Uncertain[Power]: ...
    @overload
    def dot(
        self: _UncertainVector2Operators[FirstMomentOfMass],
        other: UncertainVector2[Length] | Vector2[Length],
    ) -> Uncertain[MomentOfInertia]: ...
    @overload
    def dot(
        self: _UncertainVector2Operators[Force],
        other: UncertainVector2[Length] | Vector2[Length],
    ) -> Uncertain[Energy]: ...
    @overload
    def dot(
        self: _UncertainVector2Operators[Force],
        other: UncertainVector2[Velocity] | Vector2[Velocity],
    ) -> Uncertain[Power]: ...
    @overload
    def dot(
        self: _UncertainVector2Operators[Impulse],
        other: UncertainVector2[Acceleration] | Vector2[Acceleration],
    ) -> Uncertain[Power]: ...
    @overload
    def dot(
        self: _UncertainVector2Operators[Impulse],
        other: UncertainVector2[Velocity] | Vector2[Velocity],
    ) -> Uncertain[Energy]: ...
    @overload
    def dot(
        self: _UncertainVector2Operators[Jerk],
        other: UncertainVector2[FirstMomentOfMass] | Vector2[FirstMomentOfMass],
    ) -> Uncertain[Power]: ...
    @overload
    def dot(
        self: _UncertainVector2Operators[Jerk],
        other: UncertainVector2[Length] | Vector2[Length],
    ) -> Uncertain[SpecificPower]: ...
    @overload
    def dot(
        self: _UncertainVector2Operators[Length],
        other: UncertainVector2[Acceleration] | Vector2[Acceleration],
    ) -> Uncertain[SpecificEnergy]: ...
    @overload
    def dot(
        self: _UncertainVector2Operators[Length],
        other: UncertainVector2[AngularAcceleration] | Vector2[AngularAcceleration],
    ) -> Uncertain[Acceleration]: ...
    @overload
    def dot(
        self: _UncertainVector2Operators[Length],
        other: UncertainVector2[AngularVelocity] | Vector2[AngularVelocity],
    ) -> Uncertain[Velocity]: ...
    @overload
    def dot(
        self: _UncertainVector2Operators[Length],
        other: UncertainVector2[CurrentDensity] | Vector2[CurrentDensity],
    ) -> Uncertain[MagneticFieldStrength]: ...
    @overload
    def dot(
        self: _UncertainVector2Operators[Length],
        other: UncertainVector2[ElectricFieldStrength] | Vector2[ElectricFieldStrength],
    ) -> Uncertain[Voltage]: ...
    @overload
    def dot(
        self: _UncertainVector2Operators[Length],
        other: UncertainVector2[FirstMomentOfMass] | Vector2[FirstMomentOfMass],
    ) -> Uncertain[MomentOfInertia]: ...
    @overload
    def dot(
        self: _UncertainVector2Operators[Length],
        other: UncertainVector2[Force] | Vector2[Force],
    ) -> Uncertain[Energy]: ...
    @overload
    def dot(
        self: _UncertainVector2Operators[Length],
        other: UncertainVector2[Jerk] | Vector2[Jerk],
    ) -> Uncertain[SpecificPower]: ...
    @overload
    def dot(
        self: _UncertainVector2Operators[Length],
        other: UncertainVector2[Length] | Vector2[Length],
    ) -> Uncertain[Area]: ...
    @overload
    def dot(
        self: _UncertainVector2Operators[Length],
        other: UncertainVector2[MagneticFieldStrength] | Vector2[MagneticFieldStrength],
    ) -> Uncertain[Current]: ...
    @overload
    def dot(
        self: _UncertainVector2Operators[Length],
        other: UncertainVector2[TemperatureGradient] | Vector2[TemperatureGradient],
    ) -> Uncertain[TemperatureDelta]: ...
    @overload
    def dot(
        self: _UncertainVector2Operators[Length],
        other: UncertainVector2[Velocity] | Vector2[Velocity],
    ) -> Uncertain[KinematicViscosity]: ...
    @overload
    def dot(
        self: _UncertainVector2Operators[MagneticFieldStrength],
        other: UncertainVector2[ElectricFieldStrength] | Vector2[ElectricFieldStrength],
    ) -> Uncertain[HeatFlux]: ...
    @overload
    def dot(
        self: _UncertainVector2Operators[MagneticFieldStrength],
        other: UncertainVector2[Length] | Vector2[Length],
    ) -> Uncertain[Current]: ...
    @overload
    def dot(
        self: _UncertainVector2Operators[MagneticFieldStrength],
        other: UncertainVector2[MagneticFluxDensity] | Vector2[MagneticFluxDensity],
    ) -> Uncertain[EnergyDensity]: ...
    @overload
    def dot(
        self: _UncertainVector2Operators[MagneticFluxDensity],
        other: UncertainVector2[Current] | Vector2[Current],
    ) -> Uncertain[SurfaceTension]: ...
    @overload
    def dot(
        self: _UncertainVector2Operators[MagneticFluxDensity],
        other: UncertainVector2[MagneticFieldStrength] | Vector2[MagneticFieldStrength],
    ) -> Uncertain[EnergyDensity]: ...
    @overload
    def dot(
        self: _UncertainVector2Operators[MagneticFluxDensity],
        other: UncertainVector2[Velocity] | Vector2[Velocity],
    ) -> Uncertain[ElectricFieldStrength]: ...
    @overload
    def dot(
        self: _UncertainVector2Operators[Momentum],
        other: UncertainVector2[Acceleration] | Vector2[Acceleration],
    ) -> Uncertain[Power]: ...
    @overload
    def dot(
        self: _UncertainVector2Operators[Momentum],
        other: UncertainVector2[AngularVelocity] | Vector2[AngularVelocity],
    ) -> Uncertain[Force]: ...
    @overload
    def dot(
        self: _UncertainVector2Operators[Momentum],
        other: UncertainVector2[Velocity] | Vector2[Velocity],
    ) -> Uncertain[Energy]: ...
    @overload
    def dot(
        self: _UncertainVector2Operators[TemperatureGradient],
        other: UncertainVector2[Length] | Vector2[Length],
    ) -> Uncertain[TemperatureDelta]: ...
    @overload
    def dot(
        self: _UncertainVector2Operators[TemperatureGradient],
        other: UncertainVector2[Velocity] | Vector2[Velocity],
    ) -> Uncertain[HeatingRate]: ...
    @overload
    def dot(
        self: _UncertainVector2Operators[Torque],
        other: UncertainVector2[AngularVelocity] | Vector2[AngularVelocity],
    ) -> Uncertain[Power]: ...
    @overload
    def dot(
        self: _UncertainVector2Operators[Velocity],
        other: UncertainVector2[Acceleration] | Vector2[Acceleration],
    ) -> Uncertain[SpecificPower]: ...
    @overload
    def dot(
        self: _UncertainVector2Operators[Velocity],
        other: UncertainVector2[AngularVelocity] | Vector2[AngularVelocity],
    ) -> Uncertain[Acceleration]: ...
    @overload
    def dot(
        self: _UncertainVector2Operators[Velocity],
        other: UncertainVector2[Force] | Vector2[Force],
    ) -> Uncertain[Power]: ...
    @overload
    def dot(
        self: _UncertainVector2Operators[Velocity],
        other: UncertainVector2[Impulse] | Vector2[Impulse],
    ) -> Uncertain[Energy]: ...
    @overload
    def dot(
        self: _UncertainVector2Operators[Velocity],
        other: UncertainVector2[Length] | Vector2[Length],
    ) -> Uncertain[KinematicViscosity]: ...
    @overload
    def dot(
        self: _UncertainVector2Operators[Velocity],
        other: UncertainVector2[MagneticFluxDensity] | Vector2[MagneticFluxDensity],
    ) -> Uncertain[ElectricFieldStrength]: ...
    @overload
    def dot(
        self: _UncertainVector2Operators[Velocity],
        other: UncertainVector2[Momentum] | Vector2[Momentum],
    ) -> Uncertain[Energy]: ...
    @overload
    def dot(
        self: _UncertainVector2Operators[Velocity],
        other: UncertainVector2[TemperatureGradient] | Vector2[TemperatureGradient],
    ) -> Uncertain[HeatingRate]: ...
    @overload
    def dot(
        self: _UncertainVector2Operators[Velocity],
        other: UncertainVector2[Velocity] | Vector2[Velocity],
    ) -> Uncertain[VelocitySquared]: ...
    @overload
    def dot(
        self: _UncertainVector2Operators[Voltage],
        other: UncertainVector2[Current] | Vector2[Current],
    ) -> Uncertain[Power]: ...
    @overload
    def dot(
        self: _UncertainVector2Operators[Voltage],
        other: UncertainVector2[CurrentDensity] | Vector2[CurrentDensity],
    ) -> Uncertain[HeatFlux]: ...
    @overload
    def dot(
        self: _UncertainVector2Operators[Voltage],
        other: UncertainVector2[Voltage] | Vector2[Voltage],
    ) -> Uncertain[VoltageSquared]: ...
    def dot(self, other: Any) -> Any:
        return self._operate("dot", other)

    @overload
    def norm_squared(
        self: _UncertainVector2Operators[AngularVelocity],
    ) -> Uncertain[AngularVelocitySquared]: ...
    @overload
    def norm_squared(
        self: _UncertainVector2Operators[Current],
    ) -> Uncertain[CurrentSquared]: ...
    @overload
    def norm_squared(
        self: _UncertainVector2Operators[ElectricFieldStrength],
    ) -> Uncertain[ElectricFieldStrengthSquared]: ...
    @overload
    def norm_squared(self: _UncertainVector2Operators[Length]) -> Uncertain[Area]: ...
    @overload
    def norm_squared(
        self: _UncertainVector2Operators[Velocity],
    ) -> Uncertain[VelocitySquared]: ...
    @overload
    def norm_squared(
        self: _UncertainVector2Operators[Voltage],
    ) -> Uncertain[VoltageSquared]: ...
    def norm_squared(self) -> Any:
        return self._operate("norm_squared", None)
