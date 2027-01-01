"""The operators of `UncertainArray`, with the type of what each returns.

Written by `tools/generate_overloads.py` from the registry, which is what the
operators return at run time: edit the specification of the container, not this module.
`UncertainArray` derives from `_UncertainArrayOperators`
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
    from kuchka.numpy import QuantityArray
    from kuchka.numpy.uncertain_array import UncertainArray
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
    from kuchka.quantities.thermodynamics.thermal_conductance import ThermalConductance
    from kuchka.quantities.thermodynamics.thermal_conductivity import (
        ThermalConductivity,
    )
    from kuchka.quantities.thermodynamics.thermal_resistance import ThermalResistance
    from kuchka.uncertainty import Uncertain


class _UncertainArrayOperators(Generic[_LinearT]):
    """The operators of `UncertainArray`, implemented by its `_operate`."""

    __slots__ = ()

    def _operate(self, method: str, other: object) -> Any:
        """Return what the operator `method` gives with `other`."""
        raise NotImplementedError

    @overload  # type: ignore[performance-limit, unused-ignore]
    def __mul__(
        self: _UncertainArrayOperators[AbsorbedDose],
        other: UncertainArray[Proportion]
        | QuantityArray[Proportion]
        | Uncertain[Proportion]
        | Proportion,
    ) -> UncertainArray[AbsorbedDose]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[AbsorbedDoseRate],
        other: UncertainArray[Proportion]
        | QuantityArray[Proportion]
        | Uncertain[Proportion]
        | Proportion,
    ) -> UncertainArray[AbsorbedDoseRate]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[AbsorbedDoseRate],
        other: UncertainArray[Time] | QuantityArray[Time] | Uncertain[Time] | Time,
    ) -> UncertainArray[AbsorbedDose]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Acceleration],
        other: UncertainArray[DynamicViscosity]
        | QuantityArray[DynamicViscosity]
        | Uncertain[DynamicViscosity]
        | DynamicViscosity,
    ) -> UncertainArray[HeatFlux]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Acceleration],
        other: UncertainArray[FirstMomentOfMass]
        | QuantityArray[FirstMomentOfMass]
        | Uncertain[FirstMomentOfMass]
        | FirstMomentOfMass,
    ) -> UncertainArray[Energy]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Acceleration],
        other: UncertainArray[Frequency]
        | QuantityArray[Frequency]
        | Uncertain[Frequency]
        | Frequency,
    ) -> UncertainArray[Jerk]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Acceleration],
        other: UncertainArray[Impulse]
        | QuantityArray[Impulse]
        | UncertainArray[Momentum]
        | QuantityArray[Momentum]
        | Uncertain[Impulse]
        | Impulse
        | Uncertain[Momentum]
        | Momentum,
    ) -> UncertainArray[Power]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Acceleration],
        other: UncertainArray[Length]
        | QuantityArray[Length]
        | Uncertain[Length]
        | Length,
    ) -> UncertainArray[SpecificEnergy]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Acceleration],
        other: UncertainArray[Mass] | QuantityArray[Mass] | Uncertain[Mass] | Mass,
    ) -> UncertainArray[Force]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Acceleration],
        other: UncertainArray[Proportion]
        | QuantityArray[Proportion]
        | Uncertain[Proportion]
        | Proportion,
    ) -> UncertainArray[Acceleration]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Acceleration],
        other: UncertainArray[Time] | QuantityArray[Time] | Uncertain[Time] | Time,
    ) -> UncertainArray[Velocity]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Acceleration],
        other: UncertainArray[TimeSquared]
        | QuantityArray[TimeSquared]
        | Uncertain[TimeSquared]
        | TimeSquared,
    ) -> UncertainArray[Length]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Acceleration],
        other: UncertainArray[Velocity]
        | QuantityArray[Velocity]
        | Uncertain[Velocity]
        | Velocity,
    ) -> UncertainArray[SpecificPower]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Activity],
        other: UncertainArray[Proportion]
        | QuantityArray[Proportion]
        | Uncertain[Proportion]
        | Proportion,
    ) -> UncertainArray[Activity]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[ActivityConcentration],
        other: UncertainArray[Length]
        | QuantityArray[Length]
        | Uncertain[Length]
        | Length,
    ) -> UncertainArray[SurfaceActivity]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[ActivityConcentration],
        other: UncertainArray[Proportion]
        | QuantityArray[Proportion]
        | Uncertain[Proportion]
        | Proportion,
    ) -> UncertainArray[ActivityConcentration]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[ActivityConcentration],
        other: UncertainArray[Volume]
        | QuantityArray[Volume]
        | Uncertain[Volume]
        | Volume,
    ) -> UncertainArray[Activity]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[AmountOfSubstance],
        other: UncertainArray[Frequency]
        | QuantityArray[Frequency]
        | Uncertain[Frequency]
        | Frequency,
    ) -> UncertainArray[MolarFlowRate]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[AmountOfSubstance],
        other: UncertainArray[MolarCharge]
        | QuantityArray[MolarCharge]
        | Uncertain[MolarCharge]
        | MolarCharge,
    ) -> UncertainArray[Charge]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[AmountOfSubstance],
        other: UncertainArray[MolarEnergy]
        | QuantityArray[MolarEnergy]
        | Uncertain[MolarEnergy]
        | MolarEnergy,
    ) -> UncertainArray[Energy]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[AmountOfSubstance],
        other: UncertainArray[MolarEntropy]
        | QuantityArray[MolarEntropy]
        | Uncertain[MolarEntropy]
        | MolarEntropy,
    ) -> UncertainArray[Entropy]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[AmountOfSubstance],
        other: UncertainArray[MolarHeatCapacity]
        | QuantityArray[MolarHeatCapacity]
        | Uncertain[MolarHeatCapacity]
        | MolarHeatCapacity,
    ) -> UncertainArray[HeatCapacity]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[AmountOfSubstance],
        other: UncertainArray[MolarMass]
        | QuantityArray[MolarMass]
        | Uncertain[MolarMass]
        | MolarMass,
    ) -> UncertainArray[Mass]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[AmountOfSubstance],
        other: UncertainArray[MolarVolume]
        | QuantityArray[MolarVolume]
        | Uncertain[MolarVolume]
        | MolarVolume,
    ) -> UncertainArray[Volume]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[AmountOfSubstance],
        other: UncertainArray[Proportion]
        | QuantityArray[Proportion]
        | Uncertain[Proportion]
        | Proportion,
    ) -> UncertainArray[AmountOfSubstance]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[AngularAcceleration],
        other: UncertainArray[AngularDisplacement]
        | QuantityArray[AngularDisplacement]
        | Uncertain[AngularDisplacement]
        | AngularDisplacement,
    ) -> UncertainArray[AngularVelocitySquared]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[AngularAcceleration],
        other: UncertainArray[AngularMomentum]
        | QuantityArray[AngularMomentum]
        | Uncertain[AngularMomentum]
        | AngularMomentum,
    ) -> UncertainArray[Power]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[AngularAcceleration],
        other: UncertainArray[Frequency]
        | QuantityArray[Frequency]
        | Uncertain[Frequency]
        | Frequency,
    ) -> UncertainArray[AngularJerk]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[AngularAcceleration],
        other: UncertainArray[Length]
        | QuantityArray[Length]
        | Uncertain[Length]
        | Length,
    ) -> UncertainArray[Acceleration]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[AngularAcceleration],
        other: UncertainArray[MomentOfInertia]
        | QuantityArray[MomentOfInertia]
        | Uncertain[MomentOfInertia]
        | MomentOfInertia,
    ) -> UncertainArray[Torque]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[AngularAcceleration],
        other: UncertainArray[Proportion]
        | QuantityArray[Proportion]
        | Uncertain[Proportion]
        | Proportion,
    ) -> UncertainArray[AngularAcceleration]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[AngularAcceleration],
        other: UncertainArray[Time] | QuantityArray[Time] | Uncertain[Time] | Time,
    ) -> UncertainArray[AngularVelocity]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[AngularAcceleration],
        other: UncertainArray[TimeSquared]
        | QuantityArray[TimeSquared]
        | Uncertain[TimeSquared]
        | TimeSquared,
    ) -> UncertainArray[AngularDisplacement]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[AngularDisplacement],
        other: UncertainArray[AngularAcceleration]
        | QuantityArray[AngularAcceleration]
        | Uncertain[AngularAcceleration]
        | AngularAcceleration,
    ) -> UncertainArray[AngularVelocitySquared]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[AngularDisplacement],
        other: UncertainArray[Frequency]
        | QuantityArray[Frequency]
        | Uncertain[Frequency]
        | Frequency,
    ) -> UncertainArray[AngularVelocity]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[AngularDisplacement],
        other: UncertainArray[Length]
        | QuantityArray[Length]
        | Uncertain[Length]
        | Length,
    ) -> UncertainArray[Length]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[AngularDisplacement],
        other: UncertainArray[Proportion]
        | QuantityArray[Proportion]
        | Uncertain[Proportion]
        | Proportion,
    ) -> UncertainArray[AngularDisplacement]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[AngularDisplacement],
        other: UncertainArray[Torque]
        | QuantityArray[Torque]
        | Uncertain[Torque]
        | Torque,
    ) -> UncertainArray[Energy]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[AngularJerk],
        other: UncertainArray[Length]
        | QuantityArray[Length]
        | Uncertain[Length]
        | Length,
    ) -> UncertainArray[Jerk]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[AngularJerk],
        other: UncertainArray[Proportion]
        | QuantityArray[Proportion]
        | Uncertain[Proportion]
        | Proportion,
    ) -> UncertainArray[AngularJerk]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[AngularJerk],
        other: UncertainArray[Time] | QuantityArray[Time] | Uncertain[Time] | Time,
    ) -> UncertainArray[AngularAcceleration]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[AngularJerk],
        other: UncertainArray[TimeCubed]
        | QuantityArray[TimeCubed]
        | Uncertain[TimeCubed]
        | TimeCubed,
    ) -> UncertainArray[AngularDisplacement]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[AngularJerk],
        other: UncertainArray[TimeSquared]
        | QuantityArray[TimeSquared]
        | Uncertain[TimeSquared]
        | TimeSquared,
    ) -> UncertainArray[AngularVelocity]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[AngularMomentum],
        other: UncertainArray[AngularAcceleration]
        | QuantityArray[AngularAcceleration]
        | Uncertain[AngularAcceleration]
        | AngularAcceleration,
    ) -> UncertainArray[Power]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[AngularMomentum],
        other: UncertainArray[AngularVelocity]
        | QuantityArray[AngularVelocity]
        | Uncertain[AngularVelocity]
        | AngularVelocity,
    ) -> UncertainArray[Energy]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[AngularMomentum],
        other: UncertainArray[Frequency]
        | QuantityArray[Frequency]
        | Uncertain[Frequency]
        | Frequency,
    ) -> UncertainArray[Torque]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[AngularMomentum],
        other: UncertainArray[Proportion]
        | QuantityArray[Proportion]
        | Uncertain[Proportion]
        | Proportion,
    ) -> UncertainArray[AngularMomentum]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[AngularVelocity],
        other: UncertainArray[AngularMomentum]
        | QuantityArray[AngularMomentum]
        | Uncertain[AngularMomentum]
        | AngularMomentum,
    ) -> UncertainArray[Energy]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[AngularVelocity],
        other: UncertainArray[AngularVelocity]
        | QuantityArray[AngularVelocity]
        | Uncertain[AngularVelocity]
        | AngularVelocity,
    ) -> UncertainArray[AngularVelocitySquared]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[AngularVelocity],
        other: UncertainArray[FirstMomentOfMass]
        | QuantityArray[FirstMomentOfMass]
        | Uncertain[FirstMomentOfMass]
        | FirstMomentOfMass,
    ) -> UncertainArray[Momentum]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[AngularVelocity],
        other: UncertainArray[Frequency]
        | QuantityArray[Frequency]
        | Uncertain[Frequency]
        | Frequency,
    ) -> UncertainArray[AngularAcceleration]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[AngularVelocity],
        other: UncertainArray[Length]
        | QuantityArray[Length]
        | Uncertain[Length]
        | Length,
    ) -> UncertainArray[Velocity]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[AngularVelocity],
        other: UncertainArray[MomentOfInertia]
        | QuantityArray[MomentOfInertia]
        | Uncertain[MomentOfInertia]
        | MomentOfInertia,
    ) -> UncertainArray[AngularMomentum]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[AngularVelocity],
        other: UncertainArray[Momentum]
        | QuantityArray[Momentum]
        | Uncertain[Momentum]
        | Momentum,
    ) -> UncertainArray[Force]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[AngularVelocity],
        other: UncertainArray[Proportion]
        | QuantityArray[Proportion]
        | Uncertain[Proportion]
        | Proportion,
    ) -> UncertainArray[AngularVelocity]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[AngularVelocity],
        other: UncertainArray[Time] | QuantityArray[Time] | Uncertain[Time] | Time,
    ) -> UncertainArray[AngularDisplacement]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[AngularVelocity],
        other: UncertainArray[Torque]
        | QuantityArray[Torque]
        | Uncertain[Torque]
        | Torque,
    ) -> UncertainArray[Power]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[AngularVelocity],
        other: UncertainArray[Velocity]
        | QuantityArray[Velocity]
        | Uncertain[Velocity]
        | Velocity,
    ) -> UncertainArray[Acceleration]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[AngularVelocitySquared],
        other: UncertainArray[Length]
        | QuantityArray[Length]
        | Uncertain[Length]
        | Length,
    ) -> UncertainArray[Acceleration]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[AngularVelocitySquared],
        other: UncertainArray[MomentOfInertia]
        | QuantityArray[MomentOfInertia]
        | Uncertain[MomentOfInertia]
        | MomentOfInertia,
    ) -> UncertainArray[Energy]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[AngularVelocitySquared],
        other: UncertainArray[Proportion]
        | QuantityArray[Proportion]
        | Uncertain[Proportion]
        | Proportion,
    ) -> UncertainArray[AngularVelocitySquared]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[ApparentPower],
        other: UncertainArray[Proportion]
        | QuantityArray[Proportion]
        | Uncertain[Proportion]
        | Proportion,
    ) -> UncertainArray[ApparentPower]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Area],
        other: UncertainArray[CurrentDensity]
        | QuantityArray[CurrentDensity]
        | Uncertain[CurrentDensity]
        | CurrentDensity,
    ) -> UncertainArray[Current]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Area],
        other: UncertainArray[ElectricFieldStrengthSquared]
        | QuantityArray[ElectricFieldStrengthSquared]
        | Uncertain[ElectricFieldStrengthSquared]
        | ElectricFieldStrengthSquared,
    ) -> UncertainArray[VoltageSquared]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Area],
        other: UncertainArray[ElectricFluxDensity]
        | QuantityArray[ElectricFluxDensity]
        | UncertainArray[SurfaceChargeDensity]
        | QuantityArray[SurfaceChargeDensity]
        | Uncertain[ElectricFluxDensity]
        | ElectricFluxDensity
        | Uncertain[SurfaceChargeDensity]
        | SurfaceChargeDensity,
    ) -> UncertainArray[Charge]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Area],
        other: UncertainArray[EnergyDensity]
        | QuantityArray[EnergyDensity]
        | UncertainArray[Pressure]
        | QuantityArray[Pressure]
        | Uncertain[EnergyDensity]
        | EnergyDensity
        | Uncertain[Pressure]
        | Pressure,
    ) -> UncertainArray[Force]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Area],
        other: UncertainArray[Fluence]
        | QuantityArray[Fluence]
        | UncertainArray[SurfaceTension]
        | QuantityArray[SurfaceTension]
        | Uncertain[Fluence]
        | Fluence
        | Uncertain[SurfaceTension]
        | SurfaceTension,
    ) -> UncertainArray[Energy]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Area],
        other: UncertainArray[Frequency]
        | QuantityArray[Frequency]
        | Uncertain[Frequency]
        | Frequency,
    ) -> UncertainArray[KinematicViscosity]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Area],
        other: UncertainArray[HeatFlux]
        | QuantityArray[HeatFlux]
        | Uncertain[HeatFlux]
        | HeatFlux,
    ) -> UncertainArray[Power]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Area],
        other: UncertainArray[Illuminance]
        | QuantityArray[Illuminance]
        | Uncertain[Illuminance]
        | Illuminance,
    ) -> UncertainArray[LuminousFlux]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Area],
        other: UncertainArray[Length]
        | QuantityArray[Length]
        | Uncertain[Length]
        | Length,
    ) -> UncertainArray[Volume]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Area],
        other: UncertainArray[Luminance]
        | QuantityArray[Luminance]
        | Uncertain[Luminance]
        | Luminance,
    ) -> UncertainArray[LuminousIntensity]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Area],
        other: UncertainArray[LuminousExposure]
        | QuantityArray[LuminousExposure]
        | Uncertain[LuminousExposure]
        | LuminousExposure,
    ) -> UncertainArray[LuminousEnergy]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Area],
        other: UncertainArray[MagneticFluxDensity]
        | QuantityArray[MagneticFluxDensity]
        | Uncertain[MagneticFluxDensity]
        | MagneticFluxDensity,
    ) -> UncertainArray[MagneticFlux]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Area],
        other: UncertainArray[Mass] | QuantityArray[Mass] | Uncertain[Mass] | Mass,
    ) -> UncertainArray[MomentOfInertia]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Area],
        other: UncertainArray[Proportion]
        | QuantityArray[Proportion]
        | Uncertain[Proportion]
        | Proportion,
    ) -> UncertainArray[Area]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Area],
        other: UncertainArray[ResistancePerLength]
        | QuantityArray[ResistancePerLength]
        | Uncertain[ResistancePerLength]
        | ResistancePerLength,
    ) -> UncertainArray[ElectricalResistivity]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Area],
        other: UncertainArray[SurfaceActivity]
        | QuantityArray[SurfaceActivity]
        | Uncertain[SurfaceActivity]
        | SurfaceActivity,
    ) -> UncertainArray[Activity]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Area],
        other: UncertainArray[TemperatureGradient]
        | QuantityArray[TemperatureGradient]
        | Uncertain[TemperatureGradient]
        | TemperatureGradient,
    ) -> UncertainArray[LengthTemperature]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Area],
        other: UncertainArray[Velocity]
        | QuantityArray[Velocity]
        | Uncertain[Velocity]
        | Velocity,
    ) -> UncertainArray[VolumetricFlowRate]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Area],
        other: UncertainArray[VolumeChargeDensity]
        | QuantityArray[VolumeChargeDensity]
        | Uncertain[VolumeChargeDensity]
        | VolumeChargeDensity,
    ) -> UncertainArray[LinearChargeDensity]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[BaudRate],
        other: UncertainArray[Proportion]
        | QuantityArray[Proportion]
        | Uncertain[Proportion]
        | Proportion,
    ) -> UncertainArray[BaudRate]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Capacitance],
        other: UncertainArray[ElectricFieldStrength]
        | QuantityArray[ElectricFieldStrength]
        | Uncertain[ElectricFieldStrength]
        | ElectricFieldStrength,
    ) -> UncertainArray[LinearChargeDensity]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Capacitance],
        other: UncertainArray[ElectricFieldStrengthSquared]
        | QuantityArray[ElectricFieldStrengthSquared]
        | Uncertain[ElectricFieldStrengthSquared]
        | ElectricFieldStrengthSquared,
    ) -> UncertainArray[SurfaceTension]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Capacitance],
        other: UncertainArray[Frequency]
        | QuantityArray[Frequency]
        | Uncertain[Frequency]
        | Frequency,
    ) -> UncertainArray[Conductance]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Capacitance],
        other: UncertainArray[Inductance]
        | QuantityArray[Inductance]
        | Uncertain[Inductance]
        | Inductance,
    ) -> UncertainArray[TimeSquared]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Capacitance],
        other: UncertainArray[Proportion]
        | QuantityArray[Proportion]
        | Uncertain[Proportion]
        | Proportion,
    ) -> UncertainArray[Capacitance]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Capacitance],
        other: UncertainArray[Resistance]
        | QuantityArray[Resistance]
        | Uncertain[Resistance]
        | Resistance,
    ) -> UncertainArray[Time]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Capacitance],
        other: UncertainArray[Voltage]
        | QuantityArray[Voltage]
        | Uncertain[Voltage]
        | Voltage,
    ) -> UncertainArray[Charge]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Capacitance],
        other: UncertainArray[VoltageSquared]
        | QuantityArray[VoltageSquared]
        | Uncertain[VoltageSquared]
        | VoltageSquared,
    ) -> UncertainArray[Energy]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[CatalyticActivity],
        other: UncertainArray[Proportion]
        | QuantityArray[Proportion]
        | Uncertain[Proportion]
        | Proportion,
    ) -> UncertainArray[CatalyticActivity]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Charge],
        other: UncertainArray[ElectricFieldStrength]
        | QuantityArray[ElectricFieldStrength]
        | Uncertain[ElectricFieldStrength]
        | ElectricFieldStrength,
    ) -> UncertainArray[Force]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Charge],
        other: UncertainArray[EntitiesPerAmount]
        | QuantityArray[EntitiesPerAmount]
        | Uncertain[EntitiesPerAmount]
        | EntitiesPerAmount,
    ) -> UncertainArray[MolarCharge]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Charge],
        other: UncertainArray[Frequency]
        | QuantityArray[Frequency]
        | Uncertain[Frequency]
        | Frequency,
    ) -> UncertainArray[Current]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Charge],
        other: UncertainArray[MagneticFluxDensity]
        | QuantityArray[MagneticFluxDensity]
        | Uncertain[MagneticFluxDensity]
        | MagneticFluxDensity,
    ) -> UncertainArray[MassFlowRate]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Charge],
        other: UncertainArray[Proportion]
        | QuantityArray[Proportion]
        | Uncertain[Proportion]
        | Proportion,
    ) -> UncertainArray[Charge]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Charge],
        other: UncertainArray[Resistance]
        | QuantityArray[Resistance]
        | Uncertain[Resistance]
        | Resistance,
    ) -> UncertainArray[MagneticFlux]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Charge],
        other: UncertainArray[SpecificActivity]
        | QuantityArray[SpecificActivity]
        | Uncertain[SpecificActivity]
        | SpecificActivity,
    ) -> UncertainArray[SpecificCurrent]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Charge],
        other: UncertainArray[SurfaceActivity]
        | QuantityArray[SurfaceActivity]
        | Uncertain[SurfaceActivity]
        | SurfaceActivity,
    ) -> UncertainArray[CurrentDensity]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Charge],
        other: UncertainArray[Voltage]
        | QuantityArray[Voltage]
        | Uncertain[Voltage]
        | Voltage,
    ) -> UncertainArray[Energy]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Conductance],
        other: UncertainArray[ElectricFieldStrength]
        | QuantityArray[ElectricFieldStrength]
        | Uncertain[ElectricFieldStrength]
        | ElectricFieldStrength,
    ) -> UncertainArray[MagneticFieldStrength]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Conductance],
        other: UncertainArray[ElectricFieldStrengthSquared]
        | QuantityArray[ElectricFieldStrengthSquared]
        | Uncertain[ElectricFieldStrengthSquared]
        | ElectricFieldStrengthSquared,
    ) -> UncertainArray[HeatFlux]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Conductance],
        other: UncertainArray[ElectricalResistivity]
        | QuantityArray[ElectricalResistivity]
        | Uncertain[ElectricalResistivity]
        | ElectricalResistivity,
    ) -> UncertainArray[Length]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Conductance],
        other: UncertainArray[Inductance]
        | QuantityArray[Inductance]
        | Uncertain[Inductance]
        | Inductance,
    ) -> UncertainArray[Time]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Conductance],
        other: UncertainArray[MagneticFlux]
        | QuantityArray[MagneticFlux]
        | Uncertain[MagneticFlux]
        | MagneticFlux,
    ) -> UncertainArray[Charge]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Conductance],
        other: UncertainArray[MagneticFluxDensity]
        | QuantityArray[MagneticFluxDensity]
        | Uncertain[MagneticFluxDensity]
        | MagneticFluxDensity,
    ) -> UncertainArray[SurfaceChargeDensity]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Conductance],
        other: UncertainArray[Power] | QuantityArray[Power] | Uncertain[Power] | Power,
    ) -> UncertainArray[CurrentSquared]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Conductance],
        other: UncertainArray[Proportion]
        | QuantityArray[Proportion]
        | Uncertain[Proportion]
        | Proportion,
    ) -> UncertainArray[Conductance]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Conductance],
        other: UncertainArray[Time] | QuantityArray[Time] | Uncertain[Time] | Time,
    ) -> UncertainArray[Capacitance]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Conductance],
        other: UncertainArray[Voltage]
        | QuantityArray[Voltage]
        | Uncertain[Voltage]
        | Voltage,
    ) -> UncertainArray[Current]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Conductance],
        other: UncertainArray[VoltageSquared]
        | QuantityArray[VoltageSquared]
        | Uncertain[VoltageSquared]
        | VoltageSquared,
    ) -> UncertainArray[Power]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Current],
        other: UncertainArray[Current]
        | QuantityArray[Current]
        | Uncertain[Current]
        | Current,
    ) -> UncertainArray[CurrentSquared]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Current],
        other: UncertainArray[Inductance]
        | QuantityArray[Inductance]
        | Uncertain[Inductance]
        | Inductance,
    ) -> UncertainArray[MagneticFlux]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Current],
        other: UncertainArray[MagneticFlux]
        | QuantityArray[MagneticFlux]
        | Uncertain[MagneticFlux]
        | MagneticFlux,
    ) -> UncertainArray[Energy]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Current],
        other: UncertainArray[MagneticFluxDensity]
        | QuantityArray[MagneticFluxDensity]
        | Uncertain[MagneticFluxDensity]
        | MagneticFluxDensity,
    ) -> UncertainArray[SurfaceTension]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Current],
        other: UncertainArray[Proportion]
        | QuantityArray[Proportion]
        | Uncertain[Proportion]
        | Proportion,
    ) -> UncertainArray[Current]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Current],
        other: UncertainArray[Resistance]
        | QuantityArray[Resistance]
        | Uncertain[Resistance]
        | Resistance,
    ) -> UncertainArray[Voltage]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Current],
        other: UncertainArray[ResistancePerLength]
        | QuantityArray[ResistancePerLength]
        | Uncertain[ResistancePerLength]
        | ResistancePerLength,
    ) -> UncertainArray[ElectricFieldStrength]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Current],
        other: UncertainArray[Time] | QuantityArray[Time] | Uncertain[Time] | Time,
    ) -> UncertainArray[Charge]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Current],
        other: UncertainArray[Voltage]
        | QuantityArray[Voltage]
        | Uncertain[Voltage]
        | Voltage,
    ) -> UncertainArray[Power]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[CurrentDensity],
        other: UncertainArray[Area] | QuantityArray[Area] | Uncertain[Area] | Area,
    ) -> UncertainArray[Current]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[CurrentDensity],
        other: UncertainArray[ElectricalResistivity]
        | QuantityArray[ElectricalResistivity]
        | Uncertain[ElectricalResistivity]
        | ElectricalResistivity,
    ) -> UncertainArray[ElectricFieldStrength]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[CurrentDensity],
        other: UncertainArray[Inductance]
        | QuantityArray[Inductance]
        | Uncertain[Inductance]
        | Inductance,
    ) -> UncertainArray[MagneticFluxDensity]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[CurrentDensity],
        other: UncertainArray[Length]
        | QuantityArray[Length]
        | Uncertain[Length]
        | Length,
    ) -> UncertainArray[MagneticFieldStrength]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[CurrentDensity],
        other: UncertainArray[MagneticFlux]
        | QuantityArray[MagneticFlux]
        | Uncertain[MagneticFlux]
        | MagneticFlux,
    ) -> UncertainArray[SurfaceTension]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[CurrentDensity],
        other: UncertainArray[Proportion]
        | QuantityArray[Proportion]
        | Uncertain[Proportion]
        | Proportion,
    ) -> UncertainArray[CurrentDensity]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[CurrentDensity],
        other: UncertainArray[Time] | QuantityArray[Time] | Uncertain[Time] | Time,
    ) -> UncertainArray[SurfaceChargeDensity]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[CurrentDensity],
        other: UncertainArray[Voltage]
        | QuantityArray[Voltage]
        | Uncertain[Voltage]
        | Voltage,
    ) -> UncertainArray[HeatFlux]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[CurrentSquared],
        other: UncertainArray[Inductance]
        | QuantityArray[Inductance]
        | Uncertain[Inductance]
        | Inductance,
    ) -> UncertainArray[Energy]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[CurrentSquared],
        other: UncertainArray[Permeability]
        | QuantityArray[Permeability]
        | Uncertain[Permeability]
        | Permeability,
    ) -> UncertainArray[Force]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[CurrentSquared],
        other: UncertainArray[Proportion]
        | QuantityArray[Proportion]
        | Uncertain[Proportion]
        | Proportion,
    ) -> UncertainArray[CurrentSquared]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[CurrentSquared],
        other: UncertainArray[Resistance]
        | QuantityArray[Resistance]
        | Uncertain[Resistance]
        | Resistance,
    ) -> UncertainArray[Power]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Data],
        other: UncertainArray[Frequency]
        | QuantityArray[Frequency]
        | Uncertain[Frequency]
        | Frequency,
    ) -> UncertainArray[DataRate]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Data],
        other: UncertainArray[Proportion]
        | QuantityArray[Proportion]
        | Uncertain[Proportion]
        | Proportion,
    ) -> UncertainArray[Data]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[DataRate],
        other: UncertainArray[Proportion]
        | QuantityArray[Proportion]
        | Uncertain[Proportion]
        | Proportion,
    ) -> UncertainArray[DataRate]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[DataRate],
        other: UncertainArray[Time] | QuantityArray[Time] | Uncertain[Time] | Time,
    ) -> UncertainArray[Data]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Density],
        other: UncertainArray[KinematicViscosity]
        | QuantityArray[KinematicViscosity]
        | Uncertain[KinematicViscosity]
        | KinematicViscosity,
    ) -> UncertainArray[DynamicViscosity]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Density],
        other: UncertainArray[Molality]
        | QuantityArray[Molality]
        | Uncertain[Molality]
        | Molality,
    ) -> UncertainArray[MolarConcentration]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Density],
        other: UncertainArray[MolarVolume]
        | QuantityArray[MolarVolume]
        | Uncertain[MolarVolume]
        | MolarVolume,
    ) -> UncertainArray[MolarMass]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Density],
        other: UncertainArray[Proportion]
        | QuantityArray[Proportion]
        | Uncertain[Proportion]
        | Proportion,
    ) -> UncertainArray[Density]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Density],
        other: UncertainArray[SpecificActivity]
        | QuantityArray[SpecificActivity]
        | Uncertain[SpecificActivity]
        | SpecificActivity,
    ) -> UncertainArray[ActivityConcentration]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Density],
        other: UncertainArray[SpecificCharge]
        | QuantityArray[SpecificCharge]
        | Uncertain[SpecificCharge]
        | SpecificCharge,
    ) -> UncertainArray[VolumeChargeDensity]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Density],
        other: UncertainArray[SpecificEnergy]
        | QuantityArray[SpecificEnergy]
        | Uncertain[SpecificEnergy]
        | SpecificEnergy,
    ) -> UncertainArray[EnergyDensity]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Density],
        other: UncertainArray[VelocitySquared]
        | QuantityArray[VelocitySquared]
        | Uncertain[VelocitySquared]
        | VelocitySquared,
    ) -> UncertainArray[Pressure]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Density],
        other: UncertainArray[Volume]
        | QuantityArray[Volume]
        | Uncertain[Volume]
        | Volume,
    ) -> UncertainArray[Mass]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Density],
        other: UncertainArray[VolumetricFlowRate]
        | QuantityArray[VolumetricFlowRate]
        | Uncertain[VolumetricFlowRate]
        | VolumetricFlowRate,
    ) -> UncertainArray[MassFlowRate]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[DynamicViscosity],
        other: UncertainArray[Acceleration]
        | QuantityArray[Acceleration]
        | Uncertain[Acceleration]
        | Acceleration,
    ) -> UncertainArray[HeatFlux]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[DynamicViscosity],
        other: UncertainArray[Frequency]
        | QuantityArray[Frequency]
        | Uncertain[Frequency]
        | Frequency,
    ) -> UncertainArray[Stress]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[DynamicViscosity],
        other: UncertainArray[KinematicViscosity]
        | QuantityArray[KinematicViscosity]
        | Uncertain[KinematicViscosity]
        | KinematicViscosity,
    ) -> UncertainArray[Force]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[DynamicViscosity],
        other: UncertainArray[Length]
        | QuantityArray[Length]
        | Uncertain[Length]
        | Length,
    ) -> UncertainArray[MassFlowRate]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[DynamicViscosity],
        other: UncertainArray[Proportion]
        | QuantityArray[Proportion]
        | Uncertain[Proportion]
        | Proportion,
    ) -> UncertainArray[DynamicViscosity]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[DynamicViscosity],
        other: UncertainArray[SpecificCharge]
        | QuantityArray[SpecificCharge]
        | Uncertain[SpecificCharge]
        | SpecificCharge,
    ) -> UncertainArray[MagneticFieldStrength]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[DynamicViscosity],
        other: UncertainArray[SpecificHeatCapacity]
        | QuantityArray[SpecificHeatCapacity]
        | Uncertain[SpecificHeatCapacity]
        | SpecificHeatCapacity,
    ) -> UncertainArray[ThermalConductivity]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[DynamicViscosity],
        other: UncertainArray[Velocity]
        | QuantityArray[Velocity]
        | Uncertain[Velocity]
        | Velocity,
    ) -> UncertainArray[SurfaceTension]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[DynamicViscosity],
        other: UncertainArray[VolumetricFlowRate]
        | QuantityArray[VolumetricFlowRate]
        | Uncertain[VolumetricFlowRate]
        | VolumetricFlowRate,
    ) -> UncertainArray[Energy]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[ElectricFieldStrength],
        other: UncertainArray[Capacitance]
        | QuantityArray[Capacitance]
        | Uncertain[Capacitance]
        | Capacitance,
    ) -> UncertainArray[LinearChargeDensity]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[ElectricFieldStrength],
        other: UncertainArray[Charge]
        | QuantityArray[Charge]
        | Uncertain[Charge]
        | Charge,
    ) -> UncertainArray[Force]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[ElectricFieldStrength],
        other: UncertainArray[Conductance]
        | QuantityArray[Conductance]
        | Uncertain[Conductance]
        | Conductance,
    ) -> UncertainArray[MagneticFieldStrength]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[ElectricFieldStrength],
        other: UncertainArray[ElectricFieldStrength]
        | QuantityArray[ElectricFieldStrength]
        | Uncertain[ElectricFieldStrength]
        | ElectricFieldStrength,
    ) -> UncertainArray[ElectricFieldStrengthSquared]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[ElectricFieldStrength],
        other: UncertainArray[ElectricFluxDensity]
        | QuantityArray[ElectricFluxDensity]
        | Uncertain[ElectricFluxDensity]
        | ElectricFluxDensity,
    ) -> UncertainArray[EnergyDensity]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[ElectricFieldStrength],
        other: UncertainArray[ElectricalConductivity]
        | QuantityArray[ElectricalConductivity]
        | Uncertain[ElectricalConductivity]
        | ElectricalConductivity,
    ) -> UncertainArray[CurrentDensity]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[ElectricFieldStrength],
        other: UncertainArray[Length]
        | QuantityArray[Length]
        | Uncertain[Length]
        | Length,
    ) -> UncertainArray[Voltage]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[ElectricFieldStrength],
        other: UncertainArray[LinearChargeDensity]
        | QuantityArray[LinearChargeDensity]
        | Uncertain[LinearChargeDensity]
        | LinearChargeDensity,
    ) -> UncertainArray[SurfaceTension]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[ElectricFieldStrength],
        other: UncertainArray[MagneticFieldStrength]
        | QuantityArray[MagneticFieldStrength]
        | Uncertain[MagneticFieldStrength]
        | MagneticFieldStrength,
    ) -> UncertainArray[HeatFlux]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[ElectricFieldStrength],
        other: UncertainArray[Permittivity]
        | QuantityArray[Permittivity]
        | Uncertain[Permittivity]
        | Permittivity,
    ) -> UncertainArray[ElectricFluxDensity]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[ElectricFieldStrength],
        other: UncertainArray[Proportion]
        | QuantityArray[Proportion]
        | Uncertain[Proportion]
        | Proportion,
    ) -> UncertainArray[ElectricFieldStrength]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[ElectricFieldStrength],
        other: UncertainArray[SpecificCharge]
        | QuantityArray[SpecificCharge]
        | Uncertain[SpecificCharge]
        | SpecificCharge,
    ) -> UncertainArray[Acceleration]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[ElectricFieldStrength],
        other: UncertainArray[SpecificCurrent]
        | QuantityArray[SpecificCurrent]
        | Uncertain[SpecificCurrent]
        | SpecificCurrent,
    ) -> UncertainArray[Jerk]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[ElectricFieldStrengthSquared],
        other: UncertainArray[Area] | QuantityArray[Area] | Uncertain[Area] | Area,
    ) -> UncertainArray[VoltageSquared]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[ElectricFieldStrengthSquared],
        other: UncertainArray[Capacitance]
        | QuantityArray[Capacitance]
        | Uncertain[Capacitance]
        | Capacitance,
    ) -> UncertainArray[SurfaceTension]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[ElectricFieldStrengthSquared],
        other: UncertainArray[Conductance]
        | QuantityArray[Conductance]
        | Uncertain[Conductance]
        | Conductance,
    ) -> UncertainArray[HeatFlux]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[ElectricFieldStrengthSquared],
        other: UncertainArray[Permittivity]
        | QuantityArray[Permittivity]
        | Uncertain[Permittivity]
        | Permittivity,
    ) -> UncertainArray[EnergyDensity]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[ElectricFieldStrengthSquared],
        other: UncertainArray[Proportion]
        | QuantityArray[Proportion]
        | Uncertain[Proportion]
        | Proportion,
    ) -> UncertainArray[ElectricFieldStrengthSquared]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[ElectricFluxDensity],
        other: UncertainArray[Area] | QuantityArray[Area] | Uncertain[Area] | Area,
    ) -> UncertainArray[Charge]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[ElectricFluxDensity],
        other: UncertainArray[ElectricFieldStrength]
        | QuantityArray[ElectricFieldStrength]
        | Uncertain[ElectricFieldStrength]
        | ElectricFieldStrength,
    ) -> UncertainArray[EnergyDensity]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[ElectricFluxDensity],
        other: UncertainArray[Proportion]
        | QuantityArray[Proportion]
        | Uncertain[Proportion]
        | Proportion,
    ) -> UncertainArray[ElectricFluxDensity]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[ElectricalConductivity],
        other: UncertainArray[ElectricFieldStrength]
        | QuantityArray[ElectricFieldStrength]
        | Uncertain[ElectricFieldStrength]
        | ElectricFieldStrength,
    ) -> UncertainArray[CurrentDensity]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[ElectricalConductivity],
        other: UncertainArray[Length]
        | QuantityArray[Length]
        | Uncertain[Length]
        | Length,
    ) -> UncertainArray[Conductance]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[ElectricalConductivity],
        other: UncertainArray[MagneticFlux]
        | QuantityArray[MagneticFlux]
        | Uncertain[MagneticFlux]
        | MagneticFlux,
    ) -> UncertainArray[LinearChargeDensity]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[ElectricalConductivity],
        other: UncertainArray[MagneticFluxDensity]
        | QuantityArray[MagneticFluxDensity]
        | Uncertain[MagneticFluxDensity]
        | MagneticFluxDensity,
    ) -> UncertainArray[VolumeChargeDensity]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[ElectricalConductivity],
        other: UncertainArray[Proportion]
        | QuantityArray[Proportion]
        | Uncertain[Proportion]
        | Proportion,
    ) -> UncertainArray[ElectricalConductivity]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[ElectricalConductivity],
        other: UncertainArray[Time] | QuantityArray[Time] | Uncertain[Time] | Time,
    ) -> UncertainArray[Permittivity]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[ElectricalConductivity],
        other: UncertainArray[Voltage]
        | QuantityArray[Voltage]
        | Uncertain[Voltage]
        | Voltage,
    ) -> UncertainArray[MagneticFieldStrength]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[ElectricalResistivity],
        other: UncertainArray[Conductance]
        | QuantityArray[Conductance]
        | Uncertain[Conductance]
        | Conductance,
    ) -> UncertainArray[Length]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[ElectricalResistivity],
        other: UncertainArray[CurrentDensity]
        | QuantityArray[CurrentDensity]
        | Uncertain[CurrentDensity]
        | CurrentDensity,
    ) -> UncertainArray[ElectricFieldStrength]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[ElectricalResistivity],
        other: UncertainArray[LinearChargeDensity]
        | QuantityArray[LinearChargeDensity]
        | Uncertain[LinearChargeDensity]
        | LinearChargeDensity,
    ) -> UncertainArray[MagneticFlux]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[ElectricalResistivity],
        other: UncertainArray[MagneticFieldStrength]
        | QuantityArray[MagneticFieldStrength]
        | Uncertain[MagneticFieldStrength]
        | MagneticFieldStrength,
    ) -> UncertainArray[Voltage]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[ElectricalResistivity],
        other: UncertainArray[Permittivity]
        | QuantityArray[Permittivity]
        | Uncertain[Permittivity]
        | Permittivity,
    ) -> UncertainArray[Time]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[ElectricalResistivity],
        other: UncertainArray[Proportion]
        | QuantityArray[Proportion]
        | Uncertain[Proportion]
        | Proportion,
    ) -> UncertainArray[ElectricalResistivity]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[ElectricalResistivity],
        other: UncertainArray[VolumeChargeDensity]
        | QuantityArray[VolumeChargeDensity]
        | Uncertain[VolumeChargeDensity]
        | VolumeChargeDensity,
    ) -> UncertainArray[MagneticFluxDensity]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Energy],
        other: UncertainArray[EntitiesPerAmount]
        | QuantityArray[EntitiesPerAmount]
        | Uncertain[EntitiesPerAmount]
        | EntitiesPerAmount,
    ) -> UncertainArray[MolarEnergy]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Energy],
        other: UncertainArray[Frequency]
        | QuantityArray[Frequency]
        | Uncertain[Frequency]
        | Frequency,
    ) -> UncertainArray[Power]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Energy],
        other: UncertainArray[LuminousEfficacy]
        | QuantityArray[LuminousEfficacy]
        | Uncertain[LuminousEfficacy]
        | LuminousEfficacy,
    ) -> UncertainArray[LuminousEnergy]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Energy],
        other: UncertainArray[Proportion]
        | QuantityArray[Proportion]
        | Uncertain[Proportion]
        | Proportion,
    ) -> UncertainArray[Energy]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Energy],
        other: UncertainArray[ReciprocalTemperature]
        | QuantityArray[ReciprocalTemperature]
        | Uncertain[ReciprocalTemperature]
        | ReciprocalTemperature,
    ) -> UncertainArray[HeatCapacity]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Energy],
        other: UncertainArray[SpecificActivity]
        | QuantityArray[SpecificActivity]
        | Uncertain[SpecificActivity]
        | SpecificActivity,
    ) -> UncertainArray[SpecificPower]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Energy],
        other: UncertainArray[SurfaceActivity]
        | QuantityArray[SurfaceActivity]
        | Uncertain[SurfaceActivity]
        | SurfaceActivity,
    ) -> UncertainArray[HeatFlux]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[EnergyDensity],
        other: UncertainArray[Area] | QuantityArray[Area] | Uncertain[Area] | Area,
    ) -> UncertainArray[Force]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[EnergyDensity],
        other: UncertainArray[Length]
        | QuantityArray[Length]
        | Uncertain[Length]
        | Length,
    ) -> UncertainArray[SurfaceTension]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[EnergyDensity],
        other: UncertainArray[MolarVolume]
        | QuantityArray[MolarVolume]
        | Uncertain[MolarVolume]
        | MolarVolume,
    ) -> UncertainArray[MolarEnergy]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[EnergyDensity],
        other: UncertainArray[Proportion]
        | QuantityArray[Proportion]
        | Uncertain[Proportion]
        | Proportion,
    ) -> UncertainArray[EnergyDensity]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[EnergyDensity],
        other: UncertainArray[Time] | QuantityArray[Time] | Uncertain[Time] | Time,
    ) -> UncertainArray[DynamicViscosity]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[EnergyDensity],
        other: UncertainArray[Velocity]
        | QuantityArray[Velocity]
        | Uncertain[Velocity]
        | Velocity,
    ) -> UncertainArray[HeatFlux]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[EnergyDensity],
        other: UncertainArray[Volume]
        | QuantityArray[Volume]
        | Uncertain[Volume]
        | Volume,
    ) -> UncertainArray[Energy]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[EnergyDensity],
        other: UncertainArray[VolumetricFlowRate]
        | QuantityArray[VolumetricFlowRate]
        | Uncertain[VolumetricFlowRate]
        | VolumetricFlowRate,
    ) -> UncertainArray[Power]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[EntitiesPerAmount],
        other: UncertainArray[Charge]
        | QuantityArray[Charge]
        | Uncertain[Charge]
        | Charge,
    ) -> UncertainArray[MolarCharge]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[EntitiesPerAmount],
        other: UncertainArray[Energy]
        | QuantityArray[Energy]
        | Uncertain[Energy]
        | Energy,
    ) -> UncertainArray[MolarEnergy]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[EntitiesPerAmount],
        other: UncertainArray[Entropy]
        | QuantityArray[Entropy]
        | Uncertain[Entropy]
        | Entropy,
    ) -> UncertainArray[MolarEntropy]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[EntitiesPerAmount],
        other: UncertainArray[HeatCapacity]
        | QuantityArray[HeatCapacity]
        | Uncertain[HeatCapacity]
        | HeatCapacity,
    ) -> UncertainArray[MolarHeatCapacity]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[EntitiesPerAmount],
        other: UncertainArray[Mass] | QuantityArray[Mass] | Uncertain[Mass] | Mass,
    ) -> UncertainArray[MolarMass]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[EntitiesPerAmount],
        other: UncertainArray[MolarFlowRate]
        | QuantityArray[MolarFlowRate]
        | Uncertain[MolarFlowRate]
        | MolarFlowRate,
    ) -> UncertainArray[Frequency]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[EntitiesPerAmount],
        other: UncertainArray[Proportion]
        | QuantityArray[Proportion]
        | Uncertain[Proportion]
        | Proportion,
    ) -> UncertainArray[EntitiesPerAmount]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[EntitiesPerAmount],
        other: UncertainArray[Volume]
        | QuantityArray[Volume]
        | Uncertain[Volume]
        | Volume,
    ) -> UncertainArray[MolarVolume]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Entropy],
        other: UncertainArray[EntitiesPerAmount]
        | QuantityArray[EntitiesPerAmount]
        | Uncertain[EntitiesPerAmount]
        | EntitiesPerAmount,
    ) -> UncertainArray[MolarEntropy]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Entropy],
        other: UncertainArray[Proportion]
        | QuantityArray[Proportion]
        | Uncertain[Proportion]
        | Proportion,
    ) -> UncertainArray[Entropy]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[EquivalentDose],
        other: UncertainArray[Proportion]
        | QuantityArray[Proportion]
        | Uncertain[Proportion]
        | Proportion,
    ) -> UncertainArray[EquivalentDose]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[EquivalentDoseRate],
        other: UncertainArray[Proportion]
        | QuantityArray[Proportion]
        | Uncertain[Proportion]
        | Proportion,
    ) -> UncertainArray[EquivalentDoseRate]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[EquivalentDoseRate],
        other: UncertainArray[Time] | QuantityArray[Time] | Uncertain[Time] | Time,
    ) -> UncertainArray[EquivalentDose]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Exposure],
        other: UncertainArray[Proportion]
        | QuantityArray[Proportion]
        | Uncertain[Proportion]
        | Proportion,
    ) -> UncertainArray[Exposure]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[ExposureRate],
        other: UncertainArray[Proportion]
        | QuantityArray[Proportion]
        | Uncertain[Proportion]
        | Proportion,
    ) -> UncertainArray[ExposureRate]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[ExposureRate],
        other: UncertainArray[Time] | QuantityArray[Time] | Uncertain[Time] | Time,
    ) -> UncertainArray[Exposure]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[FirstMomentOfMass],
        other: UncertainArray[Acceleration]
        | QuantityArray[Acceleration]
        | Uncertain[Acceleration]
        | Acceleration,
    ) -> UncertainArray[Energy]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[FirstMomentOfMass],
        other: UncertainArray[AngularVelocity]
        | QuantityArray[AngularVelocity]
        | Uncertain[AngularVelocity]
        | AngularVelocity,
    ) -> UncertainArray[Momentum]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[FirstMomentOfMass],
        other: UncertainArray[Jerk] | QuantityArray[Jerk] | Uncertain[Jerk] | Jerk,
    ) -> UncertainArray[Power]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[FirstMomentOfMass],
        other: UncertainArray[Length]
        | QuantityArray[Length]
        | Uncertain[Length]
        | Length,
    ) -> UncertainArray[MomentOfInertia]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[FirstMomentOfMass],
        other: UncertainArray[Proportion]
        | QuantityArray[Proportion]
        | Uncertain[Proportion]
        | Proportion,
    ) -> UncertainArray[FirstMomentOfMass]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[FirstMomentOfMass],
        other: UncertainArray[SpecificActivity]
        | QuantityArray[SpecificActivity]
        | Uncertain[SpecificActivity]
        | SpecificActivity,
    ) -> UncertainArray[Velocity]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[FirstMomentOfMass],
        other: UncertainArray[SurfaceActivity]
        | QuantityArray[SurfaceActivity]
        | Uncertain[SurfaceActivity]
        | SurfaceActivity,
    ) -> UncertainArray[DynamicViscosity]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Fluence],
        other: UncertainArray[Area] | QuantityArray[Area] | Uncertain[Area] | Area,
    ) -> UncertainArray[Energy]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Fluence],
        other: UncertainArray[Proportion]
        | QuantityArray[Proportion]
        | Uncertain[Proportion]
        | Proportion,
    ) -> UncertainArray[Fluence]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Force],
        other: UncertainArray[Length]
        | QuantityArray[Length]
        | Uncertain[Length]
        | Length,
    ) -> UncertainArray[Energy]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Force],
        other: UncertainArray[Proportion]
        | QuantityArray[Proportion]
        | Uncertain[Proportion]
        | Proportion,
    ) -> UncertainArray[Force]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Force],
        other: UncertainArray[SpecificActivity]
        | QuantityArray[SpecificActivity]
        | Uncertain[SpecificActivity]
        | SpecificActivity,
    ) -> UncertainArray[Jerk]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Force],
        other: UncertainArray[Time] | QuantityArray[Time] | Uncertain[Time] | Time,
    ) -> UncertainArray[Impulse]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Force],
        other: UncertainArray[TimeSquared]
        | QuantityArray[TimeSquared]
        | Uncertain[TimeSquared]
        | TimeSquared,
    ) -> UncertainArray[FirstMomentOfMass]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Force],
        other: UncertainArray[Velocity]
        | QuantityArray[Velocity]
        | Uncertain[Velocity]
        | Velocity,
    ) -> UncertainArray[Power]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Frequency],
        other: UncertainArray[Acceleration]
        | QuantityArray[Acceleration]
        | Uncertain[Acceleration]
        | Acceleration,
    ) -> UncertainArray[Jerk]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Frequency],
        other: UncertainArray[AmountOfSubstance]
        | QuantityArray[AmountOfSubstance]
        | Uncertain[AmountOfSubstance]
        | AmountOfSubstance,
    ) -> UncertainArray[MolarFlowRate]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Frequency],
        other: UncertainArray[AngularAcceleration]
        | QuantityArray[AngularAcceleration]
        | Uncertain[AngularAcceleration]
        | AngularAcceleration,
    ) -> UncertainArray[AngularJerk]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Frequency],
        other: UncertainArray[AngularDisplacement]
        | QuantityArray[AngularDisplacement]
        | Uncertain[AngularDisplacement]
        | AngularDisplacement,
    ) -> UncertainArray[AngularVelocity]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Frequency],
        other: UncertainArray[AngularMomentum]
        | QuantityArray[AngularMomentum]
        | Uncertain[AngularMomentum]
        | AngularMomentum,
    ) -> UncertainArray[Torque]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Frequency],
        other: UncertainArray[AngularVelocity]
        | QuantityArray[AngularVelocity]
        | Uncertain[AngularVelocity]
        | AngularVelocity,
    ) -> UncertainArray[AngularAcceleration]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Frequency],
        other: UncertainArray[Area] | QuantityArray[Area] | Uncertain[Area] | Area,
    ) -> UncertainArray[KinematicViscosity]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Frequency],
        other: UncertainArray[Capacitance]
        | QuantityArray[Capacitance]
        | Uncertain[Capacitance]
        | Capacitance,
    ) -> UncertainArray[Conductance]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Frequency],
        other: UncertainArray[Charge]
        | QuantityArray[Charge]
        | Uncertain[Charge]
        | Charge,
    ) -> UncertainArray[Current]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Frequency],
        other: UncertainArray[Data] | QuantityArray[Data] | Uncertain[Data] | Data,
    ) -> UncertainArray[DataRate]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Frequency],
        other: UncertainArray[DynamicViscosity]
        | QuantityArray[DynamicViscosity]
        | Uncertain[DynamicViscosity]
        | DynamicViscosity,
    ) -> UncertainArray[Stress]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Frequency],
        other: UncertainArray[Energy]
        | QuantityArray[Energy]
        | Uncertain[Energy]
        | Energy,
    ) -> UncertainArray[Power]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Frequency],
        other: UncertainArray[HeatCapacity]
        | QuantityArray[HeatCapacity]
        | Uncertain[HeatCapacity]
        | HeatCapacity,
    ) -> UncertainArray[ThermalConductance]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Frequency],
        other: UncertainArray[Impulse]
        | QuantityArray[Impulse]
        | UncertainArray[Momentum]
        | QuantityArray[Momentum]
        | Uncertain[Impulse]
        | Impulse
        | Uncertain[Momentum]
        | Momentum,
    ) -> UncertainArray[Force]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Frequency],
        other: UncertainArray[Inductance]
        | QuantityArray[Inductance]
        | Uncertain[Inductance]
        | Inductance,
    ) -> UncertainArray[Resistance]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Frequency],
        other: UncertainArray[Jerk] | QuantityArray[Jerk] | Uncertain[Jerk] | Jerk,
    ) -> UncertainArray[Snap]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Frequency],
        other: UncertainArray[Length]
        | QuantityArray[Length]
        | Uncertain[Length]
        | Length,
    ) -> UncertainArray[Velocity]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Frequency],
        other: UncertainArray[LinearChargeDensity]
        | QuantityArray[LinearChargeDensity]
        | Uncertain[LinearChargeDensity]
        | LinearChargeDensity,
    ) -> UncertainArray[MagneticFieldStrength]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Frequency],
        other: UncertainArray[LuminousEnergy]
        | QuantityArray[LuminousEnergy]
        | Uncertain[LuminousEnergy]
        | LuminousEnergy,
    ) -> UncertainArray[LuminousFlux]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Frequency],
        other: UncertainArray[LuminousExposure]
        | QuantityArray[LuminousExposure]
        | Uncertain[LuminousExposure]
        | LuminousExposure,
    ) -> UncertainArray[Illuminance]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Frequency],
        other: UncertainArray[MagneticFlux]
        | QuantityArray[MagneticFlux]
        | Uncertain[MagneticFlux]
        | MagneticFlux,
    ) -> UncertainArray[Voltage]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Frequency],
        other: UncertainArray[Mass] | QuantityArray[Mass] | Uncertain[Mass] | Mass,
    ) -> UncertainArray[MassFlowRate]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Frequency],
        other: UncertainArray[MassFlowRate]
        | QuantityArray[MassFlowRate]
        | Uncertain[MassFlowRate]
        | MassFlowRate,
    ) -> UncertainArray[SurfaceTension]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Frequency],
        other: UncertainArray[Permeability]
        | QuantityArray[Permeability]
        | Uncertain[Permeability]
        | Permeability,
    ) -> UncertainArray[ResistancePerLength]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Frequency],
        other: UncertainArray[Permittivity]
        | QuantityArray[Permittivity]
        | Uncertain[Permittivity]
        | Permittivity,
    ) -> UncertainArray[ElectricalConductivity]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Frequency],
        other: UncertainArray[Proportion]
        | QuantityArray[Proportion]
        | Uncertain[Proportion]
        | Proportion,
    ) -> UncertainArray[Frequency]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Frequency],
        other: UncertainArray[SpecificCharge]
        | QuantityArray[SpecificCharge]
        | Uncertain[SpecificCharge]
        | SpecificCharge,
    ) -> UncertainArray[SpecificCurrent]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Frequency],
        other: UncertainArray[SpecificEnergy]
        | QuantityArray[SpecificEnergy]
        | UncertainArray[VelocitySquared]
        | QuantityArray[VelocitySquared]
        | Uncertain[SpecificEnergy]
        | SpecificEnergy
        | Uncertain[VelocitySquared]
        | VelocitySquared,
    ) -> UncertainArray[SpecificPower]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Frequency],
        other: UncertainArray[SurfaceChargeDensity]
        | QuantityArray[SurfaceChargeDensity]
        | Uncertain[SurfaceChargeDensity]
        | SurfaceChargeDensity,
    ) -> UncertainArray[CurrentDensity]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Frequency],
        other: UncertainArray[SurfaceTension]
        | QuantityArray[SurfaceTension]
        | Uncertain[SurfaceTension]
        | SurfaceTension,
    ) -> UncertainArray[HeatFlux]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Frequency],
        other: UncertainArray[TemperatureDelta]
        | QuantityArray[TemperatureDelta]
        | Uncertain[TemperatureDelta]
        | TemperatureDelta,
    ) -> UncertainArray[HeatingRate]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Frequency],
        other: UncertainArray[TimeCubed]
        | QuantityArray[TimeCubed]
        | Uncertain[TimeCubed]
        | TimeCubed,
    ) -> UncertainArray[TimeSquared]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Frequency],
        other: UncertainArray[TimeFourthPower]
        | QuantityArray[TimeFourthPower]
        | Uncertain[TimeFourthPower]
        | TimeFourthPower,
    ) -> UncertainArray[TimeCubed]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Frequency],
        other: UncertainArray[TimeSquared]
        | QuantityArray[TimeSquared]
        | Uncertain[TimeSquared]
        | TimeSquared,
    ) -> UncertainArray[Time]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Frequency],
        other: UncertainArray[Velocity]
        | QuantityArray[Velocity]
        | Uncertain[Velocity]
        | Velocity,
    ) -> UncertainArray[Acceleration]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Frequency],
        other: UncertainArray[Volume]
        | QuantityArray[Volume]
        | Uncertain[Volume]
        | Volume,
    ) -> UncertainArray[VolumetricFlowRate]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[HeatCapacity],
        other: UncertainArray[EntitiesPerAmount]
        | QuantityArray[EntitiesPerAmount]
        | Uncertain[EntitiesPerAmount]
        | EntitiesPerAmount,
    ) -> UncertainArray[MolarHeatCapacity]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[HeatCapacity],
        other: UncertainArray[Frequency]
        | QuantityArray[Frequency]
        | Uncertain[Frequency]
        | Frequency,
    ) -> UncertainArray[ThermalConductance]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[HeatCapacity],
        other: UncertainArray[HeatingRate]
        | QuantityArray[HeatingRate]
        | Uncertain[HeatingRate]
        | HeatingRate,
    ) -> UncertainArray[Power]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[HeatCapacity],
        other: UncertainArray[Proportion]
        | QuantityArray[Proportion]
        | Uncertain[Proportion]
        | Proportion,
    ) -> UncertainArray[HeatCapacity]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[HeatCapacity],
        other: UncertainArray[TemperatureDelta]
        | QuantityArray[TemperatureDelta]
        | Uncertain[TemperatureDelta]
        | TemperatureDelta,
    ) -> UncertainArray[Energy]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[HeatCapacity],
        other: UncertainArray[TemperatureGradient]
        | QuantityArray[TemperatureGradient]
        | Uncertain[TemperatureGradient]
        | TemperatureGradient,
    ) -> UncertainArray[Force]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[HeatCapacity],
        other: UncertainArray[ThermalResistance]
        | QuantityArray[ThermalResistance]
        | Uncertain[ThermalResistance]
        | ThermalResistance,
    ) -> UncertainArray[Time]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[HeatFlux],
        other: UncertainArray[Area] | QuantityArray[Area] | Uncertain[Area] | Area,
    ) -> UncertainArray[Power]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[HeatFlux],
        other: UncertainArray[LuminousEfficacy]
        | QuantityArray[LuminousEfficacy]
        | Uncertain[LuminousEfficacy]
        | LuminousEfficacy,
    ) -> UncertainArray[Illuminance]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[HeatFlux],
        other: UncertainArray[Proportion]
        | QuantityArray[Proportion]
        | Uncertain[Proportion]
        | Proportion,
    ) -> UncertainArray[HeatFlux]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[HeatFlux],
        other: UncertainArray[Resistance]
        | QuantityArray[Resistance]
        | Uncertain[Resistance]
        | Resistance,
    ) -> UncertainArray[ElectricFieldStrengthSquared]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[HeatFlux],
        other: UncertainArray[Time] | QuantityArray[Time] | Uncertain[Time] | Time,
    ) -> UncertainArray[Fluence]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[HeatFlux],
        other: UncertainArray[TimeCubed]
        | QuantityArray[TimeCubed]
        | Uncertain[TimeCubed]
        | TimeCubed,
    ) -> UncertainArray[Mass]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[HeatFlux],
        other: UncertainArray[TimeSquared]
        | QuantityArray[TimeSquared]
        | Uncertain[TimeSquared]
        | TimeSquared,
    ) -> UncertainArray[MassFlowRate]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[HeatingRate],
        other: UncertainArray[HeatCapacity]
        | QuantityArray[HeatCapacity]
        | Uncertain[HeatCapacity]
        | HeatCapacity,
    ) -> UncertainArray[Power]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[HeatingRate],
        other: UncertainArray[Proportion]
        | QuantityArray[Proportion]
        | Uncertain[Proportion]
        | Proportion,
    ) -> UncertainArray[HeatingRate]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[HeatingRate],
        other: UncertainArray[ReciprocalTemperature]
        | QuantityArray[ReciprocalTemperature]
        | Uncertain[ReciprocalTemperature]
        | ReciprocalTemperature,
    ) -> UncertainArray[Frequency]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[HeatingRate],
        other: UncertainArray[SpecificHeatCapacity]
        | QuantityArray[SpecificHeatCapacity]
        | Uncertain[SpecificHeatCapacity]
        | SpecificHeatCapacity,
    ) -> UncertainArray[SpecificPower]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[HeatingRate],
        other: UncertainArray[Time] | QuantityArray[Time] | Uncertain[Time] | Time,
    ) -> UncertainArray[TemperatureDelta]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Illuminance],
        other: UncertainArray[Area] | QuantityArray[Area] | Uncertain[Area] | Area,
    ) -> UncertainArray[LuminousFlux]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Illuminance],
        other: UncertainArray[Proportion]
        | QuantityArray[Proportion]
        | Uncertain[Proportion]
        | Proportion,
    ) -> UncertainArray[Illuminance]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Illuminance],
        other: UncertainArray[Time] | QuantityArray[Time] | Uncertain[Time] | Time,
    ) -> UncertainArray[LuminousExposure]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Impedance],
        other: UncertainArray[Proportion]
        | QuantityArray[Proportion]
        | Uncertain[Proportion]
        | Proportion,
    ) -> UncertainArray[Impedance]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Impulse],
        other: UncertainArray[Acceleration]
        | QuantityArray[Acceleration]
        | Uncertain[Acceleration]
        | Acceleration,
    ) -> UncertainArray[Power]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Impulse],
        other: UncertainArray[Frequency]
        | QuantityArray[Frequency]
        | Uncertain[Frequency]
        | Frequency,
    ) -> UncertainArray[Force]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Impulse],
        other: UncertainArray[Proportion]
        | QuantityArray[Proportion]
        | Uncertain[Proportion]
        | Proportion,
    ) -> UncertainArray[Impulse]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Impulse],
        other: UncertainArray[SpecificActivity]
        | QuantityArray[SpecificActivity]
        | Uncertain[SpecificActivity]
        | SpecificActivity,
    ) -> UncertainArray[Acceleration]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Impulse],
        other: UncertainArray[Time] | QuantityArray[Time] | Uncertain[Time] | Time,
    ) -> UncertainArray[FirstMomentOfMass]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Impulse],
        other: UncertainArray[Velocity]
        | QuantityArray[Velocity]
        | Uncertain[Velocity]
        | Velocity,
    ) -> UncertainArray[Energy]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Inductance],
        other: UncertainArray[Capacitance]
        | QuantityArray[Capacitance]
        | Uncertain[Capacitance]
        | Capacitance,
    ) -> UncertainArray[TimeSquared]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Inductance],
        other: UncertainArray[Conductance]
        | QuantityArray[Conductance]
        | Uncertain[Conductance]
        | Conductance,
    ) -> UncertainArray[Time]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Inductance],
        other: UncertainArray[Current]
        | QuantityArray[Current]
        | Uncertain[Current]
        | Current,
    ) -> UncertainArray[MagneticFlux]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Inductance],
        other: UncertainArray[CurrentDensity]
        | QuantityArray[CurrentDensity]
        | Uncertain[CurrentDensity]
        | CurrentDensity,
    ) -> UncertainArray[MagneticFluxDensity]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Inductance],
        other: UncertainArray[CurrentSquared]
        | QuantityArray[CurrentSquared]
        | Uncertain[CurrentSquared]
        | CurrentSquared,
    ) -> UncertainArray[Energy]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Inductance],
        other: UncertainArray[Frequency]
        | QuantityArray[Frequency]
        | Uncertain[Frequency]
        | Frequency,
    ) -> UncertainArray[Resistance]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Inductance],
        other: UncertainArray[Proportion]
        | QuantityArray[Proportion]
        | Uncertain[Proportion]
        | Proportion,
    ) -> UncertainArray[Inductance]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Inductance],
        other: UncertainArray[Velocity]
        | QuantityArray[Velocity]
        | Uncertain[Velocity]
        | Velocity,
    ) -> UncertainArray[ElectricalResistivity]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Jerk],
        other: UncertainArray[FirstMomentOfMass]
        | QuantityArray[FirstMomentOfMass]
        | Uncertain[FirstMomentOfMass]
        | FirstMomentOfMass,
    ) -> UncertainArray[Power]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Jerk],
        other: UncertainArray[Frequency]
        | QuantityArray[Frequency]
        | Uncertain[Frequency]
        | Frequency,
    ) -> UncertainArray[Snap]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Jerk],
        other: UncertainArray[Length]
        | QuantityArray[Length]
        | Uncertain[Length]
        | Length,
    ) -> UncertainArray[SpecificPower]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Jerk],
        other: UncertainArray[Proportion]
        | QuantityArray[Proportion]
        | Uncertain[Proportion]
        | Proportion,
    ) -> UncertainArray[Jerk]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Jerk],
        other: UncertainArray[Time] | QuantityArray[Time] | Uncertain[Time] | Time,
    ) -> UncertainArray[Acceleration]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Jerk],
        other: UncertainArray[TimeCubed]
        | QuantityArray[TimeCubed]
        | Uncertain[TimeCubed]
        | TimeCubed,
    ) -> UncertainArray[Length]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Jerk],
        other: UncertainArray[TimeSquared]
        | QuantityArray[TimeSquared]
        | Uncertain[TimeSquared]
        | TimeSquared,
    ) -> UncertainArray[Velocity]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[KinematicViscosity],
        other: UncertainArray[Density]
        | QuantityArray[Density]
        | Uncertain[Density]
        | Density,
    ) -> UncertainArray[DynamicViscosity]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[KinematicViscosity],
        other: UncertainArray[DynamicViscosity]
        | QuantityArray[DynamicViscosity]
        | Uncertain[DynamicViscosity]
        | DynamicViscosity,
    ) -> UncertainArray[Force]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[KinematicViscosity],
        other: UncertainArray[Length]
        | QuantityArray[Length]
        | Uncertain[Length]
        | Length,
    ) -> UncertainArray[VolumetricFlowRate]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[KinematicViscosity],
        other: UncertainArray[LuminousExposure]
        | QuantityArray[LuminousExposure]
        | Uncertain[LuminousExposure]
        | LuminousExposure,
    ) -> UncertainArray[LuminousFlux]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[KinematicViscosity],
        other: UncertainArray[MagneticFluxDensity]
        | QuantityArray[MagneticFluxDensity]
        | Uncertain[MagneticFluxDensity]
        | MagneticFluxDensity,
    ) -> UncertainArray[Voltage]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[KinematicViscosity],
        other: UncertainArray[MassFlowRate]
        | QuantityArray[MassFlowRate]
        | Uncertain[MassFlowRate]
        | MassFlowRate,
    ) -> UncertainArray[Energy]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[KinematicViscosity],
        other: UncertainArray[Permeability]
        | QuantityArray[Permeability]
        | Uncertain[Permeability]
        | Permeability,
    ) -> UncertainArray[ElectricalResistivity]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[KinematicViscosity],
        other: UncertainArray[Proportion]
        | QuantityArray[Proportion]
        | Uncertain[Proportion]
        | Proportion,
    ) -> UncertainArray[KinematicViscosity]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[KinematicViscosity],
        other: UncertainArray[SurfaceChargeDensity]
        | QuantityArray[SurfaceChargeDensity]
        | Uncertain[SurfaceChargeDensity]
        | SurfaceChargeDensity,
    ) -> UncertainArray[Current]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[KinematicViscosity],
        other: UncertainArray[SurfaceTension]
        | QuantityArray[SurfaceTension]
        | Uncertain[SurfaceTension]
        | SurfaceTension,
    ) -> UncertainArray[Power]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[KinematicViscosity],
        other: UncertainArray[Time] | QuantityArray[Time] | Uncertain[Time] | Time,
    ) -> UncertainArray[Area]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[KinematicViscosity],
        other: UncertainArray[VolumeChargeDensity]
        | QuantityArray[VolumeChargeDensity]
        | Uncertain[VolumeChargeDensity]
        | VolumeChargeDensity,
    ) -> UncertainArray[MagneticFieldStrength]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Length],
        other: UncertainArray[Acceleration]
        | QuantityArray[Acceleration]
        | Uncertain[Acceleration]
        | Acceleration,
    ) -> UncertainArray[SpecificEnergy]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Length],
        other: UncertainArray[ActivityConcentration]
        | QuantityArray[ActivityConcentration]
        | Uncertain[ActivityConcentration]
        | ActivityConcentration,
    ) -> UncertainArray[SurfaceActivity]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Length],
        other: UncertainArray[AngularAcceleration]
        | QuantityArray[AngularAcceleration]
        | UncertainArray[AngularVelocitySquared]
        | QuantityArray[AngularVelocitySquared]
        | Uncertain[AngularAcceleration]
        | AngularAcceleration
        | Uncertain[AngularVelocitySquared]
        | AngularVelocitySquared,
    ) -> UncertainArray[Acceleration]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Length],
        other: UncertainArray[AngularDisplacement]
        | QuantityArray[AngularDisplacement]
        | UncertainArray[Proportion]
        | QuantityArray[Proportion]
        | Uncertain[AngularDisplacement]
        | AngularDisplacement
        | Uncertain[Proportion]
        | Proportion,
    ) -> UncertainArray[Length]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Length],
        other: UncertainArray[AngularJerk]
        | QuantityArray[AngularJerk]
        | Uncertain[AngularJerk]
        | AngularJerk,
    ) -> UncertainArray[Jerk]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Length],
        other: UncertainArray[AngularVelocity]
        | QuantityArray[AngularVelocity]
        | UncertainArray[Frequency]
        | QuantityArray[Frequency]
        | Uncertain[AngularVelocity]
        | AngularVelocity
        | Uncertain[Frequency]
        | Frequency,
    ) -> UncertainArray[Velocity]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Length],
        other: UncertainArray[Area] | QuantityArray[Area] | Uncertain[Area] | Area,
    ) -> UncertainArray[Volume]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Length],
        other: UncertainArray[CurrentDensity]
        | QuantityArray[CurrentDensity]
        | Uncertain[CurrentDensity]
        | CurrentDensity,
    ) -> UncertainArray[MagneticFieldStrength]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Length],
        other: UncertainArray[DynamicViscosity]
        | QuantityArray[DynamicViscosity]
        | Uncertain[DynamicViscosity]
        | DynamicViscosity,
    ) -> UncertainArray[MassFlowRate]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Length],
        other: UncertainArray[ElectricFieldStrength]
        | QuantityArray[ElectricFieldStrength]
        | Uncertain[ElectricFieldStrength]
        | ElectricFieldStrength,
    ) -> UncertainArray[Voltage]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Length],
        other: UncertainArray[ElectricalConductivity]
        | QuantityArray[ElectricalConductivity]
        | Uncertain[ElectricalConductivity]
        | ElectricalConductivity,
    ) -> UncertainArray[Conductance]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Length],
        other: UncertainArray[EnergyDensity]
        | QuantityArray[EnergyDensity]
        | UncertainArray[Pressure]
        | QuantityArray[Pressure]
        | Uncertain[EnergyDensity]
        | EnergyDensity
        | Uncertain[Pressure]
        | Pressure,
    ) -> UncertainArray[SurfaceTension]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Length],
        other: UncertainArray[FirstMomentOfMass]
        | QuantityArray[FirstMomentOfMass]
        | Uncertain[FirstMomentOfMass]
        | FirstMomentOfMass,
    ) -> UncertainArray[MomentOfInertia]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Length],
        other: UncertainArray[Force] | QuantityArray[Force] | Uncertain[Force] | Force,
    ) -> UncertainArray[Energy]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Length],
        other: UncertainArray[Jerk] | QuantityArray[Jerk] | Uncertain[Jerk] | Jerk,
    ) -> UncertainArray[SpecificPower]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Length],
        other: UncertainArray[KinematicViscosity]
        | QuantityArray[KinematicViscosity]
        | Uncertain[KinematicViscosity]
        | KinematicViscosity,
    ) -> UncertainArray[VolumetricFlowRate]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Length],
        other: UncertainArray[Length]
        | QuantityArray[Length]
        | Uncertain[Length]
        | Length,
    ) -> UncertainArray[Area]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Length],
        other: UncertainArray[LinearChargeDensity]
        | QuantityArray[LinearChargeDensity]
        | Uncertain[LinearChargeDensity]
        | LinearChargeDensity,
    ) -> UncertainArray[Charge]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Length],
        other: UncertainArray[MagneticFieldStrength]
        | QuantityArray[MagneticFieldStrength]
        | Uncertain[MagneticFieldStrength]
        | MagneticFieldStrength,
    ) -> UncertainArray[Current]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Length],
        other: UncertainArray[Mass] | QuantityArray[Mass] | Uncertain[Mass] | Mass,
    ) -> UncertainArray[FirstMomentOfMass]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Length],
        other: UncertainArray[Permeability]
        | QuantityArray[Permeability]
        | Uncertain[Permeability]
        | Permeability,
    ) -> UncertainArray[Inductance]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Length],
        other: UncertainArray[Permittivity]
        | QuantityArray[Permittivity]
        | Uncertain[Permittivity]
        | Permittivity,
    ) -> UncertainArray[Capacitance]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Length],
        other: UncertainArray[Resistance]
        | QuantityArray[Resistance]
        | Uncertain[Resistance]
        | Resistance,
    ) -> UncertainArray[ElectricalResistivity]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Length],
        other: UncertainArray[ResistancePerLength]
        | QuantityArray[ResistancePerLength]
        | Uncertain[ResistancePerLength]
        | ResistancePerLength,
    ) -> UncertainArray[Resistance]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Length],
        other: UncertainArray[SurfaceChargeDensity]
        | QuantityArray[SurfaceChargeDensity]
        | Uncertain[SurfaceChargeDensity]
        | SurfaceChargeDensity,
    ) -> UncertainArray[LinearChargeDensity]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Length],
        other: UncertainArray[SurfaceTension]
        | QuantityArray[SurfaceTension]
        | Uncertain[SurfaceTension]
        | SurfaceTension,
    ) -> UncertainArray[Force]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Length],
        other: UncertainArray[TemperatureDelta]
        | QuantityArray[TemperatureDelta]
        | Uncertain[TemperatureDelta]
        | TemperatureDelta,
    ) -> UncertainArray[LengthTemperature]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Length],
        other: UncertainArray[TemperatureGradient]
        | QuantityArray[TemperatureGradient]
        | Uncertain[TemperatureGradient]
        | TemperatureGradient,
    ) -> UncertainArray[TemperatureDelta]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Length],
        other: UncertainArray[ThermalConductivity]
        | QuantityArray[ThermalConductivity]
        | Uncertain[ThermalConductivity]
        | ThermalConductivity,
    ) -> UncertainArray[ThermalConductance]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Length],
        other: UncertainArray[Velocity]
        | QuantityArray[Velocity]
        | Uncertain[Velocity]
        | Velocity,
    ) -> UncertainArray[KinematicViscosity]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Length],
        other: UncertainArray[VolumeChargeDensity]
        | QuantityArray[VolumeChargeDensity]
        | Uncertain[VolumeChargeDensity]
        | VolumeChargeDensity,
    ) -> UncertainArray[SurfaceChargeDensity]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[LengthTemperature],
        other: UncertainArray[Proportion]
        | QuantityArray[Proportion]
        | Uncertain[Proportion]
        | Proportion,
    ) -> UncertainArray[LengthTemperature]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[LengthTemperature],
        other: UncertainArray[ReciprocalTemperature]
        | QuantityArray[ReciprocalTemperature]
        | Uncertain[ReciprocalTemperature]
        | ReciprocalTemperature,
    ) -> UncertainArray[Length]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[LengthTemperature],
        other: UncertainArray[ThermalConductivity]
        | QuantityArray[ThermalConductivity]
        | Uncertain[ThermalConductivity]
        | ThermalConductivity,
    ) -> UncertainArray[Power]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[LinearChargeDensity],
        other: UncertainArray[ElectricFieldStrength]
        | QuantityArray[ElectricFieldStrength]
        | Uncertain[ElectricFieldStrength]
        | ElectricFieldStrength,
    ) -> UncertainArray[SurfaceTension]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[LinearChargeDensity],
        other: UncertainArray[ElectricalResistivity]
        | QuantityArray[ElectricalResistivity]
        | Uncertain[ElectricalResistivity]
        | ElectricalResistivity,
    ) -> UncertainArray[MagneticFlux]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[LinearChargeDensity],
        other: UncertainArray[Frequency]
        | QuantityArray[Frequency]
        | Uncertain[Frequency]
        | Frequency,
    ) -> UncertainArray[MagneticFieldStrength]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[LinearChargeDensity],
        other: UncertainArray[Length]
        | QuantityArray[Length]
        | Uncertain[Length]
        | Length,
    ) -> UncertainArray[Charge]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[LinearChargeDensity],
        other: UncertainArray[MagneticFluxDensity]
        | QuantityArray[MagneticFluxDensity]
        | Uncertain[MagneticFluxDensity]
        | MagneticFluxDensity,
    ) -> UncertainArray[DynamicViscosity]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[LinearChargeDensity],
        other: UncertainArray[Proportion]
        | QuantityArray[Proportion]
        | Uncertain[Proportion]
        | Proportion,
    ) -> UncertainArray[LinearChargeDensity]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[LinearChargeDensity],
        other: UncertainArray[ResistancePerLength]
        | QuantityArray[ResistancePerLength]
        | Uncertain[ResistancePerLength]
        | ResistancePerLength,
    ) -> UncertainArray[MagneticFluxDensity]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[LinearChargeDensity],
        other: UncertainArray[Velocity]
        | QuantityArray[Velocity]
        | Uncertain[Velocity]
        | Velocity,
    ) -> UncertainArray[Current]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[LinearChargeDensity],
        other: UncertainArray[Voltage]
        | QuantityArray[Voltage]
        | Uncertain[Voltage]
        | Voltage,
    ) -> UncertainArray[Force]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Luminance],
        other: UncertainArray[Area] | QuantityArray[Area] | Uncertain[Area] | Area,
    ) -> UncertainArray[LuminousIntensity]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Luminance],
        other: UncertainArray[Proportion]
        | QuantityArray[Proportion]
        | Uncertain[Proportion]
        | Proportion,
    ) -> UncertainArray[Luminance]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Luminance],
        other: UncertainArray[SolidAngle]
        | QuantityArray[SolidAngle]
        | Uncertain[SolidAngle]
        | SolidAngle,
    ) -> UncertainArray[Illuminance]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[LuminousEfficacy],
        other: UncertainArray[Energy]
        | QuantityArray[Energy]
        | Uncertain[Energy]
        | Energy,
    ) -> UncertainArray[LuminousEnergy]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[LuminousEfficacy],
        other: UncertainArray[HeatFlux]
        | QuantityArray[HeatFlux]
        | Uncertain[HeatFlux]
        | HeatFlux,
    ) -> UncertainArray[Illuminance]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[LuminousEfficacy],
        other: UncertainArray[Power] | QuantityArray[Power] | Uncertain[Power] | Power,
    ) -> UncertainArray[LuminousFlux]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[LuminousEfficacy],
        other: UncertainArray[Proportion]
        | QuantityArray[Proportion]
        | Uncertain[Proportion]
        | Proportion,
    ) -> UncertainArray[LuminousEfficacy]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[LuminousEfficacy],
        other: UncertainArray[SurfaceTension]
        | QuantityArray[SurfaceTension]
        | Uncertain[SurfaceTension]
        | SurfaceTension,
    ) -> UncertainArray[LuminousExposure]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[LuminousEnergy],
        other: UncertainArray[Frequency]
        | QuantityArray[Frequency]
        | Uncertain[Frequency]
        | Frequency,
    ) -> UncertainArray[LuminousFlux]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[LuminousEnergy],
        other: UncertainArray[Proportion]
        | QuantityArray[Proportion]
        | Uncertain[Proportion]
        | Proportion,
    ) -> UncertainArray[LuminousEnergy]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[LuminousEnergy],
        other: UncertainArray[SurfaceActivity]
        | QuantityArray[SurfaceActivity]
        | Uncertain[SurfaceActivity]
        | SurfaceActivity,
    ) -> UncertainArray[Illuminance]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[LuminousExposure],
        other: UncertainArray[Area] | QuantityArray[Area] | Uncertain[Area] | Area,
    ) -> UncertainArray[LuminousEnergy]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[LuminousExposure],
        other: UncertainArray[Frequency]
        | QuantityArray[Frequency]
        | Uncertain[Frequency]
        | Frequency,
    ) -> UncertainArray[Illuminance]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[LuminousExposure],
        other: UncertainArray[KinematicViscosity]
        | QuantityArray[KinematicViscosity]
        | Uncertain[KinematicViscosity]
        | KinematicViscosity,
    ) -> UncertainArray[LuminousFlux]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[LuminousExposure],
        other: UncertainArray[Proportion]
        | QuantityArray[Proportion]
        | Uncertain[Proportion]
        | Proportion,
    ) -> UncertainArray[LuminousExposure]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[LuminousFlux],
        other: UncertainArray[Proportion]
        | QuantityArray[Proportion]
        | Uncertain[Proportion]
        | Proportion,
    ) -> UncertainArray[LuminousFlux]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[LuminousFlux],
        other: UncertainArray[Time] | QuantityArray[Time] | Uncertain[Time] | Time,
    ) -> UncertainArray[LuminousEnergy]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[LuminousIntensity],
        other: UncertainArray[Proportion]
        | QuantityArray[Proportion]
        | Uncertain[Proportion]
        | Proportion,
    ) -> UncertainArray[LuminousIntensity]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[LuminousIntensity],
        other: UncertainArray[SolidAngle]
        | QuantityArray[SolidAngle]
        | Uncertain[SolidAngle]
        | SolidAngle,
    ) -> UncertainArray[LuminousFlux]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[MagneticFieldStrength],
        other: UncertainArray[ElectricFieldStrength]
        | QuantityArray[ElectricFieldStrength]
        | Uncertain[ElectricFieldStrength]
        | ElectricFieldStrength,
    ) -> UncertainArray[HeatFlux]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[MagneticFieldStrength],
        other: UncertainArray[ElectricalResistivity]
        | QuantityArray[ElectricalResistivity]
        | Uncertain[ElectricalResistivity]
        | ElectricalResistivity,
    ) -> UncertainArray[Voltage]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[MagneticFieldStrength],
        other: UncertainArray[Length]
        | QuantityArray[Length]
        | Uncertain[Length]
        | Length,
    ) -> UncertainArray[Current]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[MagneticFieldStrength],
        other: UncertainArray[MagneticFlux]
        | QuantityArray[MagneticFlux]
        | Uncertain[MagneticFlux]
        | MagneticFlux,
    ) -> UncertainArray[Force]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[MagneticFieldStrength],
        other: UncertainArray[MagneticFluxDensity]
        | QuantityArray[MagneticFluxDensity]
        | Uncertain[MagneticFluxDensity]
        | MagneticFluxDensity,
    ) -> UncertainArray[EnergyDensity]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[MagneticFieldStrength],
        other: UncertainArray[Permeability]
        | QuantityArray[Permeability]
        | Uncertain[Permeability]
        | Permeability,
    ) -> UncertainArray[MagneticFluxDensity]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[MagneticFieldStrength],
        other: UncertainArray[Proportion]
        | QuantityArray[Proportion]
        | Uncertain[Proportion]
        | Proportion,
    ) -> UncertainArray[MagneticFieldStrength]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[MagneticFieldStrength],
        other: UncertainArray[Resistance]
        | QuantityArray[Resistance]
        | Uncertain[Resistance]
        | Resistance,
    ) -> UncertainArray[ElectricFieldStrength]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[MagneticFieldStrength],
        other: UncertainArray[Time] | QuantityArray[Time] | Uncertain[Time] | Time,
    ) -> UncertainArray[LinearChargeDensity]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[MagneticFlux],
        other: UncertainArray[Conductance]
        | QuantityArray[Conductance]
        | Uncertain[Conductance]
        | Conductance,
    ) -> UncertainArray[Charge]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[MagneticFlux],
        other: UncertainArray[Current]
        | QuantityArray[Current]
        | Uncertain[Current]
        | Current,
    ) -> UncertainArray[Energy]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[MagneticFlux],
        other: UncertainArray[CurrentDensity]
        | QuantityArray[CurrentDensity]
        | Uncertain[CurrentDensity]
        | CurrentDensity,
    ) -> UncertainArray[SurfaceTension]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[MagneticFlux],
        other: UncertainArray[ElectricalConductivity]
        | QuantityArray[ElectricalConductivity]
        | Uncertain[ElectricalConductivity]
        | ElectricalConductivity,
    ) -> UncertainArray[LinearChargeDensity]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[MagneticFlux],
        other: UncertainArray[Frequency]
        | QuantityArray[Frequency]
        | Uncertain[Frequency]
        | Frequency,
    ) -> UncertainArray[Voltage]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[MagneticFlux],
        other: UncertainArray[MagneticFieldStrength]
        | QuantityArray[MagneticFieldStrength]
        | Uncertain[MagneticFieldStrength]
        | MagneticFieldStrength,
    ) -> UncertainArray[Force]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[MagneticFlux],
        other: UncertainArray[Proportion]
        | QuantityArray[Proportion]
        | Uncertain[Proportion]
        | Proportion,
    ) -> UncertainArray[MagneticFlux]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[MagneticFlux],
        other: UncertainArray[SpecificCharge]
        | QuantityArray[SpecificCharge]
        | Uncertain[SpecificCharge]
        | SpecificCharge,
    ) -> UncertainArray[KinematicViscosity]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[MagneticFlux],
        other: UncertainArray[SurfaceChargeDensity]
        | QuantityArray[SurfaceChargeDensity]
        | Uncertain[SurfaceChargeDensity]
        | SurfaceChargeDensity,
    ) -> UncertainArray[MassFlowRate]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[MagneticFlux],
        other: UncertainArray[VolumeChargeDensity]
        | QuantityArray[VolumeChargeDensity]
        | Uncertain[VolumeChargeDensity]
        | VolumeChargeDensity,
    ) -> UncertainArray[DynamicViscosity]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[MagneticFluxDensity],
        other: UncertainArray[Area] | QuantityArray[Area] | Uncertain[Area] | Area,
    ) -> UncertainArray[MagneticFlux]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[MagneticFluxDensity],
        other: UncertainArray[Charge]
        | QuantityArray[Charge]
        | Uncertain[Charge]
        | Charge,
    ) -> UncertainArray[MassFlowRate]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[MagneticFluxDensity],
        other: UncertainArray[Conductance]
        | QuantityArray[Conductance]
        | Uncertain[Conductance]
        | Conductance,
    ) -> UncertainArray[SurfaceChargeDensity]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[MagneticFluxDensity],
        other: UncertainArray[Current]
        | QuantityArray[Current]
        | Uncertain[Current]
        | Current,
    ) -> UncertainArray[SurfaceTension]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[MagneticFluxDensity],
        other: UncertainArray[ElectricalConductivity]
        | QuantityArray[ElectricalConductivity]
        | Uncertain[ElectricalConductivity]
        | ElectricalConductivity,
    ) -> UncertainArray[VolumeChargeDensity]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[MagneticFluxDensity],
        other: UncertainArray[KinematicViscosity]
        | QuantityArray[KinematicViscosity]
        | Uncertain[KinematicViscosity]
        | KinematicViscosity,
    ) -> UncertainArray[Voltage]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[MagneticFluxDensity],
        other: UncertainArray[LinearChargeDensity]
        | QuantityArray[LinearChargeDensity]
        | Uncertain[LinearChargeDensity]
        | LinearChargeDensity,
    ) -> UncertainArray[DynamicViscosity]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[MagneticFluxDensity],
        other: UncertainArray[MagneticFieldStrength]
        | QuantityArray[MagneticFieldStrength]
        | Uncertain[MagneticFieldStrength]
        | MagneticFieldStrength,
    ) -> UncertainArray[EnergyDensity]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[MagneticFluxDensity],
        other: UncertainArray[Proportion]
        | QuantityArray[Proportion]
        | Uncertain[Proportion]
        | Proportion,
    ) -> UncertainArray[MagneticFluxDensity]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[MagneticFluxDensity],
        other: UncertainArray[SpecificCharge]
        | QuantityArray[SpecificCharge]
        | Uncertain[SpecificCharge]
        | SpecificCharge,
    ) -> UncertainArray[Frequency]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[MagneticFluxDensity],
        other: UncertainArray[Velocity]
        | QuantityArray[Velocity]
        | Uncertain[Velocity]
        | Velocity,
    ) -> UncertainArray[ElectricFieldStrength]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Magnetization],
        other: UncertainArray[Proportion]
        | QuantityArray[Proportion]
        | Uncertain[Proportion]
        | Proportion,
    ) -> UncertainArray[Magnetization]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Mass],
        other: UncertainArray[Acceleration]
        | QuantityArray[Acceleration]
        | Uncertain[Acceleration]
        | Acceleration,
    ) -> UncertainArray[Force]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Mass],
        other: UncertainArray[Area] | QuantityArray[Area] | Uncertain[Area] | Area,
    ) -> UncertainArray[MomentOfInertia]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Mass],
        other: UncertainArray[EntitiesPerAmount]
        | QuantityArray[EntitiesPerAmount]
        | Uncertain[EntitiesPerAmount]
        | EntitiesPerAmount,
    ) -> UncertainArray[MolarMass]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Mass],
        other: UncertainArray[Frequency]
        | QuantityArray[Frequency]
        | Uncertain[Frequency]
        | Frequency,
    ) -> UncertainArray[MassFlowRate]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Mass],
        other: UncertainArray[Length]
        | QuantityArray[Length]
        | Uncertain[Length]
        | Length,
    ) -> UncertainArray[FirstMomentOfMass]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Mass],
        other: UncertainArray[Molality]
        | QuantityArray[Molality]
        | Uncertain[Molality]
        | Molality,
    ) -> UncertainArray[AmountOfSubstance]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Mass],
        other: UncertainArray[Proportion]
        | QuantityArray[Proportion]
        | Uncertain[Proportion]
        | Proportion,
    ) -> UncertainArray[Mass]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Mass],
        other: UncertainArray[SpecificActivity]
        | QuantityArray[SpecificActivity]
        | Uncertain[SpecificActivity]
        | SpecificActivity,
    ) -> UncertainArray[Activity]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Mass],
        other: UncertainArray[SpecificCharge]
        | QuantityArray[SpecificCharge]
        | Uncertain[SpecificCharge]
        | SpecificCharge,
    ) -> UncertainArray[Charge]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Mass],
        other: UncertainArray[SpecificCurrent]
        | QuantityArray[SpecificCurrent]
        | Uncertain[SpecificCurrent]
        | SpecificCurrent,
    ) -> UncertainArray[Current]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Mass],
        other: UncertainArray[SpecificEnergy]
        | QuantityArray[SpecificEnergy]
        | UncertainArray[VelocitySquared]
        | QuantityArray[VelocitySquared]
        | Uncertain[SpecificEnergy]
        | SpecificEnergy
        | Uncertain[VelocitySquared]
        | VelocitySquared,
    ) -> UncertainArray[Energy]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Mass],
        other: UncertainArray[SpecificEntropy]
        | QuantityArray[SpecificEntropy]
        | Uncertain[SpecificEntropy]
        | SpecificEntropy,
    ) -> UncertainArray[Entropy]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Mass],
        other: UncertainArray[SpecificHeatCapacity]
        | QuantityArray[SpecificHeatCapacity]
        | Uncertain[SpecificHeatCapacity]
        | SpecificHeatCapacity,
    ) -> UncertainArray[HeatCapacity]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Mass],
        other: UncertainArray[SpecificPower]
        | QuantityArray[SpecificPower]
        | Uncertain[SpecificPower]
        | SpecificPower,
    ) -> UncertainArray[Power]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Mass],
        other: UncertainArray[Velocity]
        | QuantityArray[Velocity]
        | Uncertain[Velocity]
        | Velocity,
    ) -> UncertainArray[Momentum]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[MassFlowRate],
        other: UncertainArray[Frequency]
        | QuantityArray[Frequency]
        | Uncertain[Frequency]
        | Frequency,
    ) -> UncertainArray[SurfaceTension]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[MassFlowRate],
        other: UncertainArray[KinematicViscosity]
        | QuantityArray[KinematicViscosity]
        | Uncertain[KinematicViscosity]
        | KinematicViscosity,
    ) -> UncertainArray[Energy]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[MassFlowRate],
        other: UncertainArray[Molality]
        | QuantityArray[Molality]
        | Uncertain[Molality]
        | Molality,
    ) -> UncertainArray[MolarFlowRate]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[MassFlowRate],
        other: UncertainArray[Proportion]
        | QuantityArray[Proportion]
        | Uncertain[Proportion]
        | Proportion,
    ) -> UncertainArray[MassFlowRate]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[MassFlowRate],
        other: UncertainArray[SpecificCharge]
        | QuantityArray[SpecificCharge]
        | Uncertain[SpecificCharge]
        | SpecificCharge,
    ) -> UncertainArray[Current]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[MassFlowRate],
        other: UncertainArray[SpecificEnergy]
        | QuantityArray[SpecificEnergy]
        | UncertainArray[VelocitySquared]
        | QuantityArray[VelocitySquared]
        | Uncertain[SpecificEnergy]
        | SpecificEnergy
        | Uncertain[VelocitySquared]
        | VelocitySquared,
    ) -> UncertainArray[Power]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[MassFlowRate],
        other: UncertainArray[SpecificHeatCapacity]
        | QuantityArray[SpecificHeatCapacity]
        | Uncertain[SpecificHeatCapacity]
        | SpecificHeatCapacity,
    ) -> UncertainArray[ThermalConductance]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[MassFlowRate],
        other: UncertainArray[Time] | QuantityArray[Time] | Uncertain[Time] | Time,
    ) -> UncertainArray[Mass]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[MassFlowRate],
        other: UncertainArray[Velocity]
        | QuantityArray[Velocity]
        | Uncertain[Velocity]
        | Velocity,
    ) -> UncertainArray[Force]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Molality],
        other: UncertainArray[Density]
        | QuantityArray[Density]
        | Uncertain[Density]
        | Density,
    ) -> UncertainArray[MolarConcentration]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Molality],
        other: UncertainArray[Mass] | QuantityArray[Mass] | Uncertain[Mass] | Mass,
    ) -> UncertainArray[AmountOfSubstance]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Molality],
        other: UncertainArray[MassFlowRate]
        | QuantityArray[MassFlowRate]
        | Uncertain[MassFlowRate]
        | MassFlowRate,
    ) -> UncertainArray[MolarFlowRate]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Molality],
        other: UncertainArray[MolarCharge]
        | QuantityArray[MolarCharge]
        | Uncertain[MolarCharge]
        | MolarCharge,
    ) -> UncertainArray[SpecificCharge]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Molality],
        other: UncertainArray[MolarHeatCapacity]
        | QuantityArray[MolarHeatCapacity]
        | Uncertain[MolarHeatCapacity]
        | MolarHeatCapacity,
    ) -> UncertainArray[SpecificHeatCapacity]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Molality],
        other: UncertainArray[Proportion]
        | QuantityArray[Proportion]
        | Uncertain[Proportion]
        | Proportion,
    ) -> UncertainArray[Molality]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[MolarCharge],
        other: UncertainArray[AmountOfSubstance]
        | QuantityArray[AmountOfSubstance]
        | Uncertain[AmountOfSubstance]
        | AmountOfSubstance,
    ) -> UncertainArray[Charge]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[MolarCharge],
        other: UncertainArray[Molality]
        | QuantityArray[Molality]
        | Uncertain[Molality]
        | Molality,
    ) -> UncertainArray[SpecificCharge]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[MolarCharge],
        other: UncertainArray[MolarConcentration]
        | QuantityArray[MolarConcentration]
        | Uncertain[MolarConcentration]
        | MolarConcentration,
    ) -> UncertainArray[VolumeChargeDensity]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[MolarCharge],
        other: UncertainArray[MolarFlowRate]
        | QuantityArray[MolarFlowRate]
        | Uncertain[MolarFlowRate]
        | MolarFlowRate,
    ) -> UncertainArray[Current]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[MolarCharge],
        other: UncertainArray[Proportion]
        | QuantityArray[Proportion]
        | Uncertain[Proportion]
        | Proportion,
    ) -> UncertainArray[MolarCharge]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[MolarCharge],
        other: UncertainArray[Voltage]
        | QuantityArray[Voltage]
        | Uncertain[Voltage]
        | Voltage,
    ) -> UncertainArray[MolarEnergy]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[MolarConcentration],
        other: UncertainArray[MolarCharge]
        | QuantityArray[MolarCharge]
        | Uncertain[MolarCharge]
        | MolarCharge,
    ) -> UncertainArray[VolumeChargeDensity]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[MolarConcentration],
        other: UncertainArray[MolarMass]
        | QuantityArray[MolarMass]
        | Uncertain[MolarMass]
        | MolarMass,
    ) -> UncertainArray[Density]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[MolarConcentration],
        other: UncertainArray[Proportion]
        | QuantityArray[Proportion]
        | Uncertain[Proportion]
        | Proportion,
    ) -> UncertainArray[MolarConcentration]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[MolarConcentration],
        other: UncertainArray[Volume]
        | QuantityArray[Volume]
        | Uncertain[Volume]
        | Volume,
    ) -> UncertainArray[AmountOfSubstance]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[MolarConcentration],
        other: UncertainArray[VolumetricFlowRate]
        | QuantityArray[VolumetricFlowRate]
        | Uncertain[VolumetricFlowRate]
        | VolumetricFlowRate,
    ) -> UncertainArray[MolarFlowRate]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[MolarEnergy],
        other: UncertainArray[AmountOfSubstance]
        | QuantityArray[AmountOfSubstance]
        | Uncertain[AmountOfSubstance]
        | AmountOfSubstance,
    ) -> UncertainArray[Energy]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[MolarEnergy],
        other: UncertainArray[MolarFlowRate]
        | QuantityArray[MolarFlowRate]
        | Uncertain[MolarFlowRate]
        | MolarFlowRate,
    ) -> UncertainArray[Power]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[MolarEnergy],
        other: UncertainArray[Proportion]
        | QuantityArray[Proportion]
        | Uncertain[Proportion]
        | Proportion,
    ) -> UncertainArray[MolarEnergy]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[MolarEnergy],
        other: UncertainArray[ReciprocalTemperature]
        | QuantityArray[ReciprocalTemperature]
        | Uncertain[ReciprocalTemperature]
        | ReciprocalTemperature,
    ) -> UncertainArray[MolarHeatCapacity]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[MolarEntropy],
        other: UncertainArray[AmountOfSubstance]
        | QuantityArray[AmountOfSubstance]
        | Uncertain[AmountOfSubstance]
        | AmountOfSubstance,
    ) -> UncertainArray[Entropy]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[MolarEntropy],
        other: UncertainArray[Proportion]
        | QuantityArray[Proportion]
        | Uncertain[Proportion]
        | Proportion,
    ) -> UncertainArray[MolarEntropy]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[MolarFlowRate],
        other: UncertainArray[EntitiesPerAmount]
        | QuantityArray[EntitiesPerAmount]
        | Uncertain[EntitiesPerAmount]
        | EntitiesPerAmount,
    ) -> UncertainArray[Frequency]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[MolarFlowRate],
        other: UncertainArray[MolarCharge]
        | QuantityArray[MolarCharge]
        | Uncertain[MolarCharge]
        | MolarCharge,
    ) -> UncertainArray[Current]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[MolarFlowRate],
        other: UncertainArray[MolarEnergy]
        | QuantityArray[MolarEnergy]
        | Uncertain[MolarEnergy]
        | MolarEnergy,
    ) -> UncertainArray[Power]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[MolarFlowRate],
        other: UncertainArray[MolarHeatCapacity]
        | QuantityArray[MolarHeatCapacity]
        | Uncertain[MolarHeatCapacity]
        | MolarHeatCapacity,
    ) -> UncertainArray[ThermalConductance]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[MolarFlowRate],
        other: UncertainArray[MolarMass]
        | QuantityArray[MolarMass]
        | Uncertain[MolarMass]
        | MolarMass,
    ) -> UncertainArray[MassFlowRate]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[MolarFlowRate],
        other: UncertainArray[MolarVolume]
        | QuantityArray[MolarVolume]
        | Uncertain[MolarVolume]
        | MolarVolume,
    ) -> UncertainArray[VolumetricFlowRate]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[MolarFlowRate],
        other: UncertainArray[Proportion]
        | QuantityArray[Proportion]
        | Uncertain[Proportion]
        | Proportion,
    ) -> UncertainArray[MolarFlowRate]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[MolarFlowRate],
        other: UncertainArray[Time] | QuantityArray[Time] | Uncertain[Time] | Time,
    ) -> UncertainArray[AmountOfSubstance]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[MolarHeatCapacity],
        other: UncertainArray[AmountOfSubstance]
        | QuantityArray[AmountOfSubstance]
        | Uncertain[AmountOfSubstance]
        | AmountOfSubstance,
    ) -> UncertainArray[HeatCapacity]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[MolarHeatCapacity],
        other: UncertainArray[Molality]
        | QuantityArray[Molality]
        | Uncertain[Molality]
        | Molality,
    ) -> UncertainArray[SpecificHeatCapacity]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[MolarHeatCapacity],
        other: UncertainArray[MolarFlowRate]
        | QuantityArray[MolarFlowRate]
        | Uncertain[MolarFlowRate]
        | MolarFlowRate,
    ) -> UncertainArray[ThermalConductance]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[MolarHeatCapacity],
        other: UncertainArray[Proportion]
        | QuantityArray[Proportion]
        | Uncertain[Proportion]
        | Proportion,
    ) -> UncertainArray[MolarHeatCapacity]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[MolarHeatCapacity],
        other: UncertainArray[TemperatureDelta]
        | QuantityArray[TemperatureDelta]
        | Uncertain[TemperatureDelta]
        | TemperatureDelta,
    ) -> UncertainArray[MolarEnergy]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[MolarMass],
        other: UncertainArray[AmountOfSubstance]
        | QuantityArray[AmountOfSubstance]
        | Uncertain[AmountOfSubstance]
        | AmountOfSubstance,
    ) -> UncertainArray[Mass]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[MolarMass],
        other: UncertainArray[MolarConcentration]
        | QuantityArray[MolarConcentration]
        | Uncertain[MolarConcentration]
        | MolarConcentration,
    ) -> UncertainArray[Density]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[MolarMass],
        other: UncertainArray[MolarFlowRate]
        | QuantityArray[MolarFlowRate]
        | Uncertain[MolarFlowRate]
        | MolarFlowRate,
    ) -> UncertainArray[MassFlowRate]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[MolarMass],
        other: UncertainArray[Proportion]
        | QuantityArray[Proportion]
        | Uncertain[Proportion]
        | Proportion,
    ) -> UncertainArray[MolarMass]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[MolarMass],
        other: UncertainArray[SpecificCharge]
        | QuantityArray[SpecificCharge]
        | Uncertain[SpecificCharge]
        | SpecificCharge,
    ) -> UncertainArray[MolarCharge]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[MolarMass],
        other: UncertainArray[SpecificEnergy]
        | QuantityArray[SpecificEnergy]
        | UncertainArray[VelocitySquared]
        | QuantityArray[VelocitySquared]
        | Uncertain[SpecificEnergy]
        | SpecificEnergy
        | Uncertain[VelocitySquared]
        | VelocitySquared,
    ) -> UncertainArray[MolarEnergy]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[MolarMass],
        other: UncertainArray[SpecificHeatCapacity]
        | QuantityArray[SpecificHeatCapacity]
        | Uncertain[SpecificHeatCapacity]
        | SpecificHeatCapacity,
    ) -> UncertainArray[MolarHeatCapacity]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[MolarVolume],
        other: UncertainArray[AmountOfSubstance]
        | QuantityArray[AmountOfSubstance]
        | Uncertain[AmountOfSubstance]
        | AmountOfSubstance,
    ) -> UncertainArray[Volume]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[MolarVolume],
        other: UncertainArray[Density]
        | QuantityArray[Density]
        | Uncertain[Density]
        | Density,
    ) -> UncertainArray[MolarMass]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[MolarVolume],
        other: UncertainArray[EnergyDensity]
        | QuantityArray[EnergyDensity]
        | UncertainArray[Pressure]
        | QuantityArray[Pressure]
        | Uncertain[EnergyDensity]
        | EnergyDensity
        | Uncertain[Pressure]
        | Pressure,
    ) -> UncertainArray[MolarEnergy]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[MolarVolume],
        other: UncertainArray[MolarFlowRate]
        | QuantityArray[MolarFlowRate]
        | Uncertain[MolarFlowRate]
        | MolarFlowRate,
    ) -> UncertainArray[VolumetricFlowRate]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[MolarVolume],
        other: UncertainArray[Proportion]
        | QuantityArray[Proportion]
        | Uncertain[Proportion]
        | Proportion,
    ) -> UncertainArray[MolarVolume]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[MolarVolume],
        other: UncertainArray[VolumeChargeDensity]
        | QuantityArray[VolumeChargeDensity]
        | Uncertain[VolumeChargeDensity]
        | VolumeChargeDensity,
    ) -> UncertainArray[MolarCharge]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[MomentOfInertia],
        other: UncertainArray[AngularAcceleration]
        | QuantityArray[AngularAcceleration]
        | Uncertain[AngularAcceleration]
        | AngularAcceleration,
    ) -> UncertainArray[Torque]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[MomentOfInertia],
        other: UncertainArray[AngularVelocity]
        | QuantityArray[AngularVelocity]
        | Uncertain[AngularVelocity]
        | AngularVelocity,
    ) -> UncertainArray[AngularMomentum]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[MomentOfInertia],
        other: UncertainArray[AngularVelocitySquared]
        | QuantityArray[AngularVelocitySquared]
        | Uncertain[AngularVelocitySquared]
        | AngularVelocitySquared,
    ) -> UncertainArray[Energy]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[MomentOfInertia],
        other: UncertainArray[Proportion]
        | QuantityArray[Proportion]
        | Uncertain[Proportion]
        | Proportion,
    ) -> UncertainArray[MomentOfInertia]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Momentum],
        other: UncertainArray[Acceleration]
        | QuantityArray[Acceleration]
        | Uncertain[Acceleration]
        | Acceleration,
    ) -> UncertainArray[Power]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Momentum],
        other: UncertainArray[AngularVelocity]
        | QuantityArray[AngularVelocity]
        | UncertainArray[Frequency]
        | QuantityArray[Frequency]
        | Uncertain[AngularVelocity]
        | AngularVelocity
        | Uncertain[Frequency]
        | Frequency,
    ) -> UncertainArray[Force]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Momentum],
        other: UncertainArray[Proportion]
        | QuantityArray[Proportion]
        | Uncertain[Proportion]
        | Proportion,
    ) -> UncertainArray[Momentum]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Momentum],
        other: UncertainArray[SpecificActivity]
        | QuantityArray[SpecificActivity]
        | Uncertain[SpecificActivity]
        | SpecificActivity,
    ) -> UncertainArray[Acceleration]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Momentum],
        other: UncertainArray[Time] | QuantityArray[Time] | Uncertain[Time] | Time,
    ) -> UncertainArray[FirstMomentOfMass]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Momentum],
        other: UncertainArray[Velocity]
        | QuantityArray[Velocity]
        | Uncertain[Velocity]
        | Velocity,
    ) -> UncertainArray[Energy]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Permeability],
        other: UncertainArray[CurrentSquared]
        | QuantityArray[CurrentSquared]
        | Uncertain[CurrentSquared]
        | CurrentSquared,
    ) -> UncertainArray[Force]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Permeability],
        other: UncertainArray[Frequency]
        | QuantityArray[Frequency]
        | Uncertain[Frequency]
        | Frequency,
    ) -> UncertainArray[ResistancePerLength]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Permeability],
        other: UncertainArray[KinematicViscosity]
        | QuantityArray[KinematicViscosity]
        | Uncertain[KinematicViscosity]
        | KinematicViscosity,
    ) -> UncertainArray[ElectricalResistivity]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Permeability],
        other: UncertainArray[Length]
        | QuantityArray[Length]
        | Uncertain[Length]
        | Length,
    ) -> UncertainArray[Inductance]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Permeability],
        other: UncertainArray[MagneticFieldStrength]
        | QuantityArray[MagneticFieldStrength]
        | Uncertain[MagneticFieldStrength]
        | MagneticFieldStrength,
    ) -> UncertainArray[MagneticFluxDensity]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Permeability],
        other: UncertainArray[Proportion]
        | QuantityArray[Proportion]
        | Uncertain[Proportion]
        | Proportion,
    ) -> UncertainArray[Permeability]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Permeability],
        other: UncertainArray[Velocity]
        | QuantityArray[Velocity]
        | Uncertain[Velocity]
        | Velocity,
    ) -> UncertainArray[Resistance]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Permittivity],
        other: UncertainArray[ElectricFieldStrength]
        | QuantityArray[ElectricFieldStrength]
        | Uncertain[ElectricFieldStrength]
        | ElectricFieldStrength,
    ) -> UncertainArray[ElectricFluxDensity]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Permittivity],
        other: UncertainArray[ElectricFieldStrengthSquared]
        | QuantityArray[ElectricFieldStrengthSquared]
        | Uncertain[ElectricFieldStrengthSquared]
        | ElectricFieldStrengthSquared,
    ) -> UncertainArray[EnergyDensity]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Permittivity],
        other: UncertainArray[ElectricalResistivity]
        | QuantityArray[ElectricalResistivity]
        | Uncertain[ElectricalResistivity]
        | ElectricalResistivity,
    ) -> UncertainArray[Time]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Permittivity],
        other: UncertainArray[Frequency]
        | QuantityArray[Frequency]
        | Uncertain[Frequency]
        | Frequency,
    ) -> UncertainArray[ElectricalConductivity]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Permittivity],
        other: UncertainArray[Length]
        | QuantityArray[Length]
        | Uncertain[Length]
        | Length,
    ) -> UncertainArray[Capacitance]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Permittivity],
        other: UncertainArray[Proportion]
        | QuantityArray[Proportion]
        | Uncertain[Proportion]
        | Proportion,
    ) -> UncertainArray[Permittivity]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Permittivity],
        other: UncertainArray[Velocity]
        | QuantityArray[Velocity]
        | Uncertain[Velocity]
        | Velocity,
    ) -> UncertainArray[Conductance]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Permittivity],
        other: UncertainArray[Voltage]
        | QuantityArray[Voltage]
        | Uncertain[Voltage]
        | Voltage,
    ) -> UncertainArray[LinearChargeDensity]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Permittivity],
        other: UncertainArray[VoltageSquared]
        | QuantityArray[VoltageSquared]
        | Uncertain[VoltageSquared]
        | VoltageSquared,
    ) -> UncertainArray[Force]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Power],
        other: UncertainArray[Conductance]
        | QuantityArray[Conductance]
        | Uncertain[Conductance]
        | Conductance,
    ) -> UncertainArray[CurrentSquared]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Power],
        other: UncertainArray[LuminousEfficacy]
        | QuantityArray[LuminousEfficacy]
        | Uncertain[LuminousEfficacy]
        | LuminousEfficacy,
    ) -> UncertainArray[LuminousFlux]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Power],
        other: UncertainArray[Proportion]
        | QuantityArray[Proportion]
        | Uncertain[Proportion]
        | Proportion,
    ) -> UncertainArray[Power]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Power],
        other: UncertainArray[ReciprocalTemperature]
        | QuantityArray[ReciprocalTemperature]
        | Uncertain[ReciprocalTemperature]
        | ReciprocalTemperature,
    ) -> UncertainArray[ThermalConductance]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Power],
        other: UncertainArray[Resistance]
        | QuantityArray[Resistance]
        | Uncertain[Resistance]
        | Resistance,
    ) -> UncertainArray[VoltageSquared]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Power],
        other: UncertainArray[ThermalResistance]
        | QuantityArray[ThermalResistance]
        | Uncertain[ThermalResistance]
        | ThermalResistance,
    ) -> UncertainArray[TemperatureDelta]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Power],
        other: UncertainArray[Time] | QuantityArray[Time] | Uncertain[Time] | Time,
    ) -> UncertainArray[Energy]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Pressure],
        other: UncertainArray[Area] | QuantityArray[Area] | Uncertain[Area] | Area,
    ) -> UncertainArray[Force]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Pressure],
        other: UncertainArray[Length]
        | QuantityArray[Length]
        | Uncertain[Length]
        | Length,
    ) -> UncertainArray[SurfaceTension]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Pressure],
        other: UncertainArray[MolarVolume]
        | QuantityArray[MolarVolume]
        | Uncertain[MolarVolume]
        | MolarVolume,
    ) -> UncertainArray[MolarEnergy]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Pressure],
        other: UncertainArray[Proportion]
        | QuantityArray[Proportion]
        | Uncertain[Proportion]
        | Proportion,
    ) -> UncertainArray[Pressure]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Pressure],
        other: UncertainArray[Time] | QuantityArray[Time] | Uncertain[Time] | Time,
    ) -> UncertainArray[DynamicViscosity]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Pressure],
        other: UncertainArray[Velocity]
        | QuantityArray[Velocity]
        | Uncertain[Velocity]
        | Velocity,
    ) -> UncertainArray[HeatFlux]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Pressure],
        other: UncertainArray[Volume]
        | QuantityArray[Volume]
        | Uncertain[Volume]
        | Volume,
    ) -> UncertainArray[Energy]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Pressure],
        other: UncertainArray[VolumetricFlowRate]
        | QuantityArray[VolumetricFlowRate]
        | Uncertain[VolumetricFlowRate]
        | VolumetricFlowRate,
    ) -> UncertainArray[Power]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Proportion],
        other: UncertainArray[AbsorbedDose]
        | QuantityArray[AbsorbedDose]
        | Uncertain[AbsorbedDose]
        | AbsorbedDose,
    ) -> UncertainArray[AbsorbedDose]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Proportion],
        other: UncertainArray[AbsorbedDoseRate]
        | QuantityArray[AbsorbedDoseRate]
        | Uncertain[AbsorbedDoseRate]
        | AbsorbedDoseRate,
    ) -> UncertainArray[AbsorbedDoseRate]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Proportion],
        other: UncertainArray[Acceleration]
        | QuantityArray[Acceleration]
        | Uncertain[Acceleration]
        | Acceleration,
    ) -> UncertainArray[Acceleration]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Proportion],
        other: UncertainArray[Activity]
        | QuantityArray[Activity]
        | Uncertain[Activity]
        | Activity,
    ) -> UncertainArray[Activity]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Proportion],
        other: UncertainArray[ActivityConcentration]
        | QuantityArray[ActivityConcentration]
        | Uncertain[ActivityConcentration]
        | ActivityConcentration,
    ) -> UncertainArray[ActivityConcentration]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Proportion],
        other: UncertainArray[AmountOfSubstance]
        | QuantityArray[AmountOfSubstance]
        | Uncertain[AmountOfSubstance]
        | AmountOfSubstance,
    ) -> UncertainArray[AmountOfSubstance]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Proportion],
        other: UncertainArray[AngularAcceleration]
        | QuantityArray[AngularAcceleration]
        | Uncertain[AngularAcceleration]
        | AngularAcceleration,
    ) -> UncertainArray[AngularAcceleration]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Proportion],
        other: UncertainArray[AngularDisplacement]
        | QuantityArray[AngularDisplacement]
        | Uncertain[AngularDisplacement]
        | AngularDisplacement,
    ) -> UncertainArray[AngularDisplacement]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Proportion],
        other: UncertainArray[AngularJerk]
        | QuantityArray[AngularJerk]
        | Uncertain[AngularJerk]
        | AngularJerk,
    ) -> UncertainArray[AngularJerk]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Proportion],
        other: UncertainArray[AngularMomentum]
        | QuantityArray[AngularMomentum]
        | Uncertain[AngularMomentum]
        | AngularMomentum,
    ) -> UncertainArray[AngularMomentum]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Proportion],
        other: UncertainArray[AngularVelocity]
        | QuantityArray[AngularVelocity]
        | Uncertain[AngularVelocity]
        | AngularVelocity,
    ) -> UncertainArray[AngularVelocity]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Proportion],
        other: UncertainArray[AngularVelocitySquared]
        | QuantityArray[AngularVelocitySquared]
        | Uncertain[AngularVelocitySquared]
        | AngularVelocitySquared,
    ) -> UncertainArray[AngularVelocitySquared]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Proportion],
        other: UncertainArray[ApparentPower]
        | QuantityArray[ApparentPower]
        | Uncertain[ApparentPower]
        | ApparentPower,
    ) -> UncertainArray[ApparentPower]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Proportion],
        other: UncertainArray[Area] | QuantityArray[Area] | Uncertain[Area] | Area,
    ) -> UncertainArray[Area]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Proportion],
        other: UncertainArray[BaudRate]
        | QuantityArray[BaudRate]
        | Uncertain[BaudRate]
        | BaudRate,
    ) -> UncertainArray[BaudRate]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Proportion],
        other: UncertainArray[Capacitance]
        | QuantityArray[Capacitance]
        | Uncertain[Capacitance]
        | Capacitance,
    ) -> UncertainArray[Capacitance]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Proportion],
        other: UncertainArray[CatalyticActivity]
        | QuantityArray[CatalyticActivity]
        | Uncertain[CatalyticActivity]
        | CatalyticActivity,
    ) -> UncertainArray[CatalyticActivity]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Proportion],
        other: UncertainArray[Charge]
        | QuantityArray[Charge]
        | Uncertain[Charge]
        | Charge,
    ) -> UncertainArray[Charge]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Proportion],
        other: UncertainArray[Conductance]
        | QuantityArray[Conductance]
        | Uncertain[Conductance]
        | Conductance,
    ) -> UncertainArray[Conductance]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Proportion],
        other: UncertainArray[Current]
        | QuantityArray[Current]
        | Uncertain[Current]
        | Current,
    ) -> UncertainArray[Current]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Proportion],
        other: UncertainArray[CurrentDensity]
        | QuantityArray[CurrentDensity]
        | Uncertain[CurrentDensity]
        | CurrentDensity,
    ) -> UncertainArray[CurrentDensity]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Proportion],
        other: UncertainArray[CurrentSquared]
        | QuantityArray[CurrentSquared]
        | Uncertain[CurrentSquared]
        | CurrentSquared,
    ) -> UncertainArray[CurrentSquared]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Proportion],
        other: UncertainArray[Data] | QuantityArray[Data] | Uncertain[Data] | Data,
    ) -> UncertainArray[Data]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Proportion],
        other: UncertainArray[DataRate]
        | QuantityArray[DataRate]
        | Uncertain[DataRate]
        | DataRate,
    ) -> UncertainArray[DataRate]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Proportion],
        other: UncertainArray[Density]
        | QuantityArray[Density]
        | Uncertain[Density]
        | Density,
    ) -> UncertainArray[Density]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Proportion],
        other: UncertainArray[DynamicViscosity]
        | QuantityArray[DynamicViscosity]
        | Uncertain[DynamicViscosity]
        | DynamicViscosity,
    ) -> UncertainArray[DynamicViscosity]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Proportion],
        other: UncertainArray[ElectricFieldStrength]
        | QuantityArray[ElectricFieldStrength]
        | Uncertain[ElectricFieldStrength]
        | ElectricFieldStrength,
    ) -> UncertainArray[ElectricFieldStrength]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Proportion],
        other: UncertainArray[ElectricFieldStrengthSquared]
        | QuantityArray[ElectricFieldStrengthSquared]
        | Uncertain[ElectricFieldStrengthSquared]
        | ElectricFieldStrengthSquared,
    ) -> UncertainArray[ElectricFieldStrengthSquared]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Proportion],
        other: UncertainArray[ElectricFluxDensity]
        | QuantityArray[ElectricFluxDensity]
        | Uncertain[ElectricFluxDensity]
        | ElectricFluxDensity,
    ) -> UncertainArray[ElectricFluxDensity]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Proportion],
        other: UncertainArray[ElectricalConductivity]
        | QuantityArray[ElectricalConductivity]
        | Uncertain[ElectricalConductivity]
        | ElectricalConductivity,
    ) -> UncertainArray[ElectricalConductivity]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Proportion],
        other: UncertainArray[ElectricalResistivity]
        | QuantityArray[ElectricalResistivity]
        | Uncertain[ElectricalResistivity]
        | ElectricalResistivity,
    ) -> UncertainArray[ElectricalResistivity]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Proportion],
        other: UncertainArray[Energy]
        | QuantityArray[Energy]
        | Uncertain[Energy]
        | Energy,
    ) -> UncertainArray[Energy]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Proportion],
        other: UncertainArray[EnergyDensity]
        | QuantityArray[EnergyDensity]
        | Uncertain[EnergyDensity]
        | EnergyDensity,
    ) -> UncertainArray[EnergyDensity]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Proportion],
        other: UncertainArray[EntitiesPerAmount]
        | QuantityArray[EntitiesPerAmount]
        | Uncertain[EntitiesPerAmount]
        | EntitiesPerAmount,
    ) -> UncertainArray[EntitiesPerAmount]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Proportion],
        other: UncertainArray[Entropy]
        | QuantityArray[Entropy]
        | Uncertain[Entropy]
        | Entropy,
    ) -> UncertainArray[Entropy]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Proportion],
        other: UncertainArray[EquivalentDose]
        | QuantityArray[EquivalentDose]
        | Uncertain[EquivalentDose]
        | EquivalentDose,
    ) -> UncertainArray[EquivalentDose]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Proportion],
        other: UncertainArray[EquivalentDoseRate]
        | QuantityArray[EquivalentDoseRate]
        | Uncertain[EquivalentDoseRate]
        | EquivalentDoseRate,
    ) -> UncertainArray[EquivalentDoseRate]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Proportion],
        other: UncertainArray[Exposure]
        | QuantityArray[Exposure]
        | Uncertain[Exposure]
        | Exposure,
    ) -> UncertainArray[Exposure]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Proportion],
        other: UncertainArray[ExposureRate]
        | QuantityArray[ExposureRate]
        | Uncertain[ExposureRate]
        | ExposureRate,
    ) -> UncertainArray[ExposureRate]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Proportion],
        other: UncertainArray[FirstMomentOfMass]
        | QuantityArray[FirstMomentOfMass]
        | Uncertain[FirstMomentOfMass]
        | FirstMomentOfMass,
    ) -> UncertainArray[FirstMomentOfMass]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Proportion],
        other: UncertainArray[Fluence]
        | QuantityArray[Fluence]
        | Uncertain[Fluence]
        | Fluence,
    ) -> UncertainArray[Fluence]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Proportion],
        other: UncertainArray[Force] | QuantityArray[Force] | Uncertain[Force] | Force,
    ) -> UncertainArray[Force]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Proportion],
        other: UncertainArray[Frequency]
        | QuantityArray[Frequency]
        | Uncertain[Frequency]
        | Frequency,
    ) -> UncertainArray[Frequency]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Proportion],
        other: UncertainArray[HeatCapacity]
        | QuantityArray[HeatCapacity]
        | Uncertain[HeatCapacity]
        | HeatCapacity,
    ) -> UncertainArray[HeatCapacity]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Proportion],
        other: UncertainArray[HeatFlux]
        | QuantityArray[HeatFlux]
        | Uncertain[HeatFlux]
        | HeatFlux,
    ) -> UncertainArray[HeatFlux]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Proportion],
        other: UncertainArray[HeatingRate]
        | QuantityArray[HeatingRate]
        | Uncertain[HeatingRate]
        | HeatingRate,
    ) -> UncertainArray[HeatingRate]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Proportion],
        other: UncertainArray[Illuminance]
        | QuantityArray[Illuminance]
        | Uncertain[Illuminance]
        | Illuminance,
    ) -> UncertainArray[Illuminance]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Proportion],
        other: UncertainArray[Impedance]
        | QuantityArray[Impedance]
        | Uncertain[Impedance]
        | Impedance,
    ) -> UncertainArray[Impedance]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Proportion],
        other: UncertainArray[Impulse]
        | QuantityArray[Impulse]
        | Uncertain[Impulse]
        | Impulse,
    ) -> UncertainArray[Impulse]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Proportion],
        other: UncertainArray[Inductance]
        | QuantityArray[Inductance]
        | Uncertain[Inductance]
        | Inductance,
    ) -> UncertainArray[Inductance]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Proportion],
        other: UncertainArray[Jerk] | QuantityArray[Jerk] | Uncertain[Jerk] | Jerk,
    ) -> UncertainArray[Jerk]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Proportion],
        other: UncertainArray[KinematicViscosity]
        | QuantityArray[KinematicViscosity]
        | Uncertain[KinematicViscosity]
        | KinematicViscosity,
    ) -> UncertainArray[KinematicViscosity]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Proportion],
        other: UncertainArray[Length]
        | QuantityArray[Length]
        | Uncertain[Length]
        | Length,
    ) -> UncertainArray[Length]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Proportion],
        other: UncertainArray[LengthTemperature]
        | QuantityArray[LengthTemperature]
        | Uncertain[LengthTemperature]
        | LengthTemperature,
    ) -> UncertainArray[LengthTemperature]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Proportion],
        other: UncertainArray[LinearChargeDensity]
        | QuantityArray[LinearChargeDensity]
        | Uncertain[LinearChargeDensity]
        | LinearChargeDensity,
    ) -> UncertainArray[LinearChargeDensity]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Proportion],
        other: UncertainArray[Luminance]
        | QuantityArray[Luminance]
        | Uncertain[Luminance]
        | Luminance,
    ) -> UncertainArray[Luminance]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Proportion],
        other: UncertainArray[LuminousEfficacy]
        | QuantityArray[LuminousEfficacy]
        | Uncertain[LuminousEfficacy]
        | LuminousEfficacy,
    ) -> UncertainArray[LuminousEfficacy]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Proportion],
        other: UncertainArray[LuminousEnergy]
        | QuantityArray[LuminousEnergy]
        | Uncertain[LuminousEnergy]
        | LuminousEnergy,
    ) -> UncertainArray[LuminousEnergy]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Proportion],
        other: UncertainArray[LuminousExposure]
        | QuantityArray[LuminousExposure]
        | Uncertain[LuminousExposure]
        | LuminousExposure,
    ) -> UncertainArray[LuminousExposure]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Proportion],
        other: UncertainArray[LuminousFlux]
        | QuantityArray[LuminousFlux]
        | Uncertain[LuminousFlux]
        | LuminousFlux,
    ) -> UncertainArray[LuminousFlux]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Proportion],
        other: UncertainArray[LuminousIntensity]
        | QuantityArray[LuminousIntensity]
        | Uncertain[LuminousIntensity]
        | LuminousIntensity,
    ) -> UncertainArray[LuminousIntensity]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Proportion],
        other: UncertainArray[MagneticFieldStrength]
        | QuantityArray[MagneticFieldStrength]
        | Uncertain[MagneticFieldStrength]
        | MagneticFieldStrength,
    ) -> UncertainArray[MagneticFieldStrength]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Proportion],
        other: UncertainArray[MagneticFlux]
        | QuantityArray[MagneticFlux]
        | Uncertain[MagneticFlux]
        | MagneticFlux,
    ) -> UncertainArray[MagneticFlux]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Proportion],
        other: UncertainArray[MagneticFluxDensity]
        | QuantityArray[MagneticFluxDensity]
        | Uncertain[MagneticFluxDensity]
        | MagneticFluxDensity,
    ) -> UncertainArray[MagneticFluxDensity]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Proportion],
        other: UncertainArray[Magnetization]
        | QuantityArray[Magnetization]
        | Uncertain[Magnetization]
        | Magnetization,
    ) -> UncertainArray[Magnetization]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Proportion],
        other: UncertainArray[Mass] | QuantityArray[Mass] | Uncertain[Mass] | Mass,
    ) -> UncertainArray[Mass]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Proportion],
        other: UncertainArray[MassFlowRate]
        | QuantityArray[MassFlowRate]
        | Uncertain[MassFlowRate]
        | MassFlowRate,
    ) -> UncertainArray[MassFlowRate]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Proportion],
        other: UncertainArray[Molality]
        | QuantityArray[Molality]
        | Uncertain[Molality]
        | Molality,
    ) -> UncertainArray[Molality]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Proportion],
        other: UncertainArray[MolarCharge]
        | QuantityArray[MolarCharge]
        | Uncertain[MolarCharge]
        | MolarCharge,
    ) -> UncertainArray[MolarCharge]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Proportion],
        other: UncertainArray[MolarConcentration]
        | QuantityArray[MolarConcentration]
        | Uncertain[MolarConcentration]
        | MolarConcentration,
    ) -> UncertainArray[MolarConcentration]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Proportion],
        other: UncertainArray[MolarEnergy]
        | QuantityArray[MolarEnergy]
        | Uncertain[MolarEnergy]
        | MolarEnergy,
    ) -> UncertainArray[MolarEnergy]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Proportion],
        other: UncertainArray[MolarEntropy]
        | QuantityArray[MolarEntropy]
        | Uncertain[MolarEntropy]
        | MolarEntropy,
    ) -> UncertainArray[MolarEntropy]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Proportion],
        other: UncertainArray[MolarFlowRate]
        | QuantityArray[MolarFlowRate]
        | Uncertain[MolarFlowRate]
        | MolarFlowRate,
    ) -> UncertainArray[MolarFlowRate]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Proportion],
        other: UncertainArray[MolarHeatCapacity]
        | QuantityArray[MolarHeatCapacity]
        | Uncertain[MolarHeatCapacity]
        | MolarHeatCapacity,
    ) -> UncertainArray[MolarHeatCapacity]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Proportion],
        other: UncertainArray[MolarMass]
        | QuantityArray[MolarMass]
        | Uncertain[MolarMass]
        | MolarMass,
    ) -> UncertainArray[MolarMass]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Proportion],
        other: UncertainArray[MolarVolume]
        | QuantityArray[MolarVolume]
        | Uncertain[MolarVolume]
        | MolarVolume,
    ) -> UncertainArray[MolarVolume]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Proportion],
        other: UncertainArray[MomentOfInertia]
        | QuantityArray[MomentOfInertia]
        | Uncertain[MomentOfInertia]
        | MomentOfInertia,
    ) -> UncertainArray[MomentOfInertia]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Proportion],
        other: UncertainArray[Momentum]
        | QuantityArray[Momentum]
        | Uncertain[Momentum]
        | Momentum,
    ) -> UncertainArray[Momentum]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Proportion],
        other: UncertainArray[Permeability]
        | QuantityArray[Permeability]
        | Uncertain[Permeability]
        | Permeability,
    ) -> UncertainArray[Permeability]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Proportion],
        other: UncertainArray[Permittivity]
        | QuantityArray[Permittivity]
        | Uncertain[Permittivity]
        | Permittivity,
    ) -> UncertainArray[Permittivity]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Proportion],
        other: UncertainArray[Power] | QuantityArray[Power] | Uncertain[Power] | Power,
    ) -> UncertainArray[Power]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Proportion],
        other: UncertainArray[Pressure]
        | QuantityArray[Pressure]
        | Uncertain[Pressure]
        | Pressure,
    ) -> UncertainArray[Pressure]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Proportion],
        other: UncertainArray[Proportion]
        | QuantityArray[Proportion]
        | Uncertain[Proportion]
        | Proportion,
    ) -> UncertainArray[Proportion]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Proportion],
        other: UncertainArray[Reactance]
        | QuantityArray[Reactance]
        | Uncertain[Reactance]
        | Reactance,
    ) -> UncertainArray[Reactance]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Proportion],
        other: UncertainArray[ReactivePower]
        | QuantityArray[ReactivePower]
        | Uncertain[ReactivePower]
        | ReactivePower,
    ) -> UncertainArray[ReactivePower]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Proportion],
        other: UncertainArray[ReciprocalTemperature]
        | QuantityArray[ReciprocalTemperature]
        | Uncertain[ReciprocalTemperature]
        | ReciprocalTemperature,
    ) -> UncertainArray[ReciprocalTemperature]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Proportion],
        other: UncertainArray[Resistance]
        | QuantityArray[Resistance]
        | Uncertain[Resistance]
        | Resistance,
    ) -> UncertainArray[Resistance]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Proportion],
        other: UncertainArray[ResistancePerLength]
        | QuantityArray[ResistancePerLength]
        | Uncertain[ResistancePerLength]
        | ResistancePerLength,
    ) -> UncertainArray[ResistancePerLength]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Proportion],
        other: UncertainArray[SampleRate]
        | QuantityArray[SampleRate]
        | Uncertain[SampleRate]
        | SampleRate,
    ) -> UncertainArray[SampleRate]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Proportion],
        other: UncertainArray[SamplingPeriod]
        | QuantityArray[SamplingPeriod]
        | Uncertain[SamplingPeriod]
        | SamplingPeriod,
    ) -> UncertainArray[SamplingPeriod]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Proportion],
        other: UncertainArray[Snap] | QuantityArray[Snap] | Uncertain[Snap] | Snap,
    ) -> UncertainArray[Snap]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Proportion],
        other: UncertainArray[SolidAngle]
        | QuantityArray[SolidAngle]
        | Uncertain[SolidAngle]
        | SolidAngle,
    ) -> UncertainArray[SolidAngle]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Proportion],
        other: UncertainArray[SpecificActivity]
        | QuantityArray[SpecificActivity]
        | Uncertain[SpecificActivity]
        | SpecificActivity,
    ) -> UncertainArray[SpecificActivity]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Proportion],
        other: UncertainArray[SpecificCharge]
        | QuantityArray[SpecificCharge]
        | Uncertain[SpecificCharge]
        | SpecificCharge,
    ) -> UncertainArray[SpecificCharge]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Proportion],
        other: UncertainArray[SpecificCurrent]
        | QuantityArray[SpecificCurrent]
        | Uncertain[SpecificCurrent]
        | SpecificCurrent,
    ) -> UncertainArray[SpecificCurrent]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Proportion],
        other: UncertainArray[SpecificEnergy]
        | QuantityArray[SpecificEnergy]
        | Uncertain[SpecificEnergy]
        | SpecificEnergy,
    ) -> UncertainArray[SpecificEnergy]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Proportion],
        other: UncertainArray[SpecificEntropy]
        | QuantityArray[SpecificEntropy]
        | Uncertain[SpecificEntropy]
        | SpecificEntropy,
    ) -> UncertainArray[SpecificEntropy]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Proportion],
        other: UncertainArray[SpecificHeatCapacity]
        | QuantityArray[SpecificHeatCapacity]
        | Uncertain[SpecificHeatCapacity]
        | SpecificHeatCapacity,
    ) -> UncertainArray[SpecificHeatCapacity]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Proportion],
        other: UncertainArray[SpecificPower]
        | QuantityArray[SpecificPower]
        | Uncertain[SpecificPower]
        | SpecificPower,
    ) -> UncertainArray[SpecificPower]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Proportion],
        other: UncertainArray[Stress]
        | QuantityArray[Stress]
        | Uncertain[Stress]
        | Stress,
    ) -> UncertainArray[Stress]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Proportion],
        other: UncertainArray[SurfaceActivity]
        | QuantityArray[SurfaceActivity]
        | Uncertain[SurfaceActivity]
        | SurfaceActivity,
    ) -> UncertainArray[SurfaceActivity]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Proportion],
        other: UncertainArray[SurfaceChargeDensity]
        | QuantityArray[SurfaceChargeDensity]
        | Uncertain[SurfaceChargeDensity]
        | SurfaceChargeDensity,
    ) -> UncertainArray[SurfaceChargeDensity]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Proportion],
        other: UncertainArray[SurfaceTension]
        | QuantityArray[SurfaceTension]
        | Uncertain[SurfaceTension]
        | SurfaceTension,
    ) -> UncertainArray[SurfaceTension]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Proportion],
        other: UncertainArray[TemperatureDelta]
        | QuantityArray[TemperatureDelta]
        | Uncertain[TemperatureDelta]
        | TemperatureDelta,
    ) -> UncertainArray[TemperatureDelta]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Proportion],
        other: UncertainArray[TemperatureGradient]
        | QuantityArray[TemperatureGradient]
        | Uncertain[TemperatureGradient]
        | TemperatureGradient,
    ) -> UncertainArray[TemperatureGradient]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Proportion],
        other: UncertainArray[ThermalConductance]
        | QuantityArray[ThermalConductance]
        | Uncertain[ThermalConductance]
        | ThermalConductance,
    ) -> UncertainArray[ThermalConductance]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Proportion],
        other: UncertainArray[ThermalConductivity]
        | QuantityArray[ThermalConductivity]
        | Uncertain[ThermalConductivity]
        | ThermalConductivity,
    ) -> UncertainArray[ThermalConductivity]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Proportion],
        other: UncertainArray[ThermalResistance]
        | QuantityArray[ThermalResistance]
        | Uncertain[ThermalResistance]
        | ThermalResistance,
    ) -> UncertainArray[ThermalResistance]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Proportion],
        other: UncertainArray[Time] | QuantityArray[Time] | Uncertain[Time] | Time,
    ) -> UncertainArray[Time]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Proportion],
        other: UncertainArray[TimeCubed]
        | QuantityArray[TimeCubed]
        | Uncertain[TimeCubed]
        | TimeCubed,
    ) -> UncertainArray[TimeCubed]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Proportion],
        other: UncertainArray[TimeFourthPower]
        | QuantityArray[TimeFourthPower]
        | Uncertain[TimeFourthPower]
        | TimeFourthPower,
    ) -> UncertainArray[TimeFourthPower]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Proportion],
        other: UncertainArray[TimeSquared]
        | QuantityArray[TimeSquared]
        | Uncertain[TimeSquared]
        | TimeSquared,
    ) -> UncertainArray[TimeSquared]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Proportion],
        other: UncertainArray[Torque]
        | QuantityArray[Torque]
        | Uncertain[Torque]
        | Torque,
    ) -> UncertainArray[Torque]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Proportion],
        other: UncertainArray[Velocity]
        | QuantityArray[Velocity]
        | Uncertain[Velocity]
        | Velocity,
    ) -> UncertainArray[Velocity]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Proportion],
        other: UncertainArray[VelocitySquared]
        | QuantityArray[VelocitySquared]
        | Uncertain[VelocitySquared]
        | VelocitySquared,
    ) -> UncertainArray[VelocitySquared]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Proportion],
        other: UncertainArray[Voltage]
        | QuantityArray[Voltage]
        | Uncertain[Voltage]
        | Voltage,
    ) -> UncertainArray[Voltage]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Proportion],
        other: UncertainArray[VoltageSquared]
        | QuantityArray[VoltageSquared]
        | Uncertain[VoltageSquared]
        | VoltageSquared,
    ) -> UncertainArray[VoltageSquared]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Proportion],
        other: UncertainArray[Volume]
        | QuantityArray[Volume]
        | Uncertain[Volume]
        | Volume,
    ) -> UncertainArray[Volume]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Proportion],
        other: UncertainArray[VolumeChargeDensity]
        | QuantityArray[VolumeChargeDensity]
        | Uncertain[VolumeChargeDensity]
        | VolumeChargeDensity,
    ) -> UncertainArray[VolumeChargeDensity]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Proportion],
        other: UncertainArray[VolumetricFlowRate]
        | QuantityArray[VolumetricFlowRate]
        | Uncertain[VolumetricFlowRate]
        | VolumetricFlowRate,
    ) -> UncertainArray[VolumetricFlowRate]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Reactance],
        other: UncertainArray[Proportion]
        | QuantityArray[Proportion]
        | Uncertain[Proportion]
        | Proportion,
    ) -> UncertainArray[Reactance]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[ReactivePower],
        other: UncertainArray[Proportion]
        | QuantityArray[Proportion]
        | Uncertain[Proportion]
        | Proportion,
    ) -> UncertainArray[ReactivePower]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[ReciprocalTemperature],
        other: UncertainArray[Energy]
        | QuantityArray[Energy]
        | Uncertain[Energy]
        | Energy,
    ) -> UncertainArray[HeatCapacity]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[ReciprocalTemperature],
        other: UncertainArray[HeatingRate]
        | QuantityArray[HeatingRate]
        | Uncertain[HeatingRate]
        | HeatingRate,
    ) -> UncertainArray[Frequency]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[ReciprocalTemperature],
        other: UncertainArray[LengthTemperature]
        | QuantityArray[LengthTemperature]
        | Uncertain[LengthTemperature]
        | LengthTemperature,
    ) -> UncertainArray[Length]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[ReciprocalTemperature],
        other: UncertainArray[MolarEnergy]
        | QuantityArray[MolarEnergy]
        | Uncertain[MolarEnergy]
        | MolarEnergy,
    ) -> UncertainArray[MolarHeatCapacity]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[ReciprocalTemperature],
        other: UncertainArray[Power] | QuantityArray[Power] | Uncertain[Power] | Power,
    ) -> UncertainArray[ThermalConductance]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[ReciprocalTemperature],
        other: UncertainArray[Proportion]
        | QuantityArray[Proportion]
        | Uncertain[Proportion]
        | Proportion,
    ) -> UncertainArray[ReciprocalTemperature]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[ReciprocalTemperature],
        other: UncertainArray[SpecificEnergy]
        | QuantityArray[SpecificEnergy]
        | UncertainArray[VelocitySquared]
        | QuantityArray[VelocitySquared]
        | Uncertain[SpecificEnergy]
        | SpecificEnergy
        | Uncertain[VelocitySquared]
        | VelocitySquared,
    ) -> UncertainArray[SpecificHeatCapacity]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Resistance],
        other: UncertainArray[Capacitance]
        | QuantityArray[Capacitance]
        | Uncertain[Capacitance]
        | Capacitance,
    ) -> UncertainArray[Time]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Resistance],
        other: UncertainArray[Charge]
        | QuantityArray[Charge]
        | Uncertain[Charge]
        | Charge,
    ) -> UncertainArray[MagneticFlux]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Resistance],
        other: UncertainArray[Current]
        | QuantityArray[Current]
        | Uncertain[Current]
        | Current,
    ) -> UncertainArray[Voltage]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Resistance],
        other: UncertainArray[CurrentSquared]
        | QuantityArray[CurrentSquared]
        | Uncertain[CurrentSquared]
        | CurrentSquared,
    ) -> UncertainArray[Power]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Resistance],
        other: UncertainArray[HeatFlux]
        | QuantityArray[HeatFlux]
        | Uncertain[HeatFlux]
        | HeatFlux,
    ) -> UncertainArray[ElectricFieldStrengthSquared]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Resistance],
        other: UncertainArray[Length]
        | QuantityArray[Length]
        | Uncertain[Length]
        | Length,
    ) -> UncertainArray[ElectricalResistivity]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Resistance],
        other: UncertainArray[MagneticFieldStrength]
        | QuantityArray[MagneticFieldStrength]
        | Uncertain[MagneticFieldStrength]
        | MagneticFieldStrength,
    ) -> UncertainArray[ElectricFieldStrength]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Resistance],
        other: UncertainArray[Power] | QuantityArray[Power] | Uncertain[Power] | Power,
    ) -> UncertainArray[VoltageSquared]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Resistance],
        other: UncertainArray[Proportion]
        | QuantityArray[Proportion]
        | Uncertain[Proportion]
        | Proportion,
    ) -> UncertainArray[Resistance]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Resistance],
        other: UncertainArray[SurfaceChargeDensity]
        | QuantityArray[SurfaceChargeDensity]
        | Uncertain[SurfaceChargeDensity]
        | SurfaceChargeDensity,
    ) -> UncertainArray[MagneticFluxDensity]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Resistance],
        other: UncertainArray[Time] | QuantityArray[Time] | Uncertain[Time] | Time,
    ) -> UncertainArray[Inductance]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[ResistancePerLength],
        other: UncertainArray[Area] | QuantityArray[Area] | Uncertain[Area] | Area,
    ) -> UncertainArray[ElectricalResistivity]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[ResistancePerLength],
        other: UncertainArray[Current]
        | QuantityArray[Current]
        | Uncertain[Current]
        | Current,
    ) -> UncertainArray[ElectricFieldStrength]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[ResistancePerLength],
        other: UncertainArray[Length]
        | QuantityArray[Length]
        | Uncertain[Length]
        | Length,
    ) -> UncertainArray[Resistance]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[ResistancePerLength],
        other: UncertainArray[LinearChargeDensity]
        | QuantityArray[LinearChargeDensity]
        | Uncertain[LinearChargeDensity]
        | LinearChargeDensity,
    ) -> UncertainArray[MagneticFluxDensity]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[ResistancePerLength],
        other: UncertainArray[Proportion]
        | QuantityArray[Proportion]
        | Uncertain[Proportion]
        | Proportion,
    ) -> UncertainArray[ResistancePerLength]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[ResistancePerLength],
        other: UncertainArray[Time] | QuantityArray[Time] | Uncertain[Time] | Time,
    ) -> UncertainArray[Permeability]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[SampleRate],
        other: UncertainArray[Proportion]
        | QuantityArray[Proportion]
        | Uncertain[Proportion]
        | Proportion,
    ) -> UncertainArray[SampleRate]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[SamplingPeriod],
        other: UncertainArray[Proportion]
        | QuantityArray[Proportion]
        | Uncertain[Proportion]
        | Proportion,
    ) -> UncertainArray[SamplingPeriod]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Snap],
        other: UncertainArray[Proportion]
        | QuantityArray[Proportion]
        | Uncertain[Proportion]
        | Proportion,
    ) -> UncertainArray[Snap]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Snap],
        other: UncertainArray[Time] | QuantityArray[Time] | Uncertain[Time] | Time,
    ) -> UncertainArray[Jerk]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Snap],
        other: UncertainArray[TimeCubed]
        | QuantityArray[TimeCubed]
        | Uncertain[TimeCubed]
        | TimeCubed,
    ) -> UncertainArray[Velocity]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Snap],
        other: UncertainArray[TimeFourthPower]
        | QuantityArray[TimeFourthPower]
        | Uncertain[TimeFourthPower]
        | TimeFourthPower,
    ) -> UncertainArray[Length]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Snap],
        other: UncertainArray[TimeSquared]
        | QuantityArray[TimeSquared]
        | Uncertain[TimeSquared]
        | TimeSquared,
    ) -> UncertainArray[Acceleration]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[SolidAngle],
        other: UncertainArray[Luminance]
        | QuantityArray[Luminance]
        | Uncertain[Luminance]
        | Luminance,
    ) -> UncertainArray[Illuminance]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[SolidAngle],
        other: UncertainArray[LuminousIntensity]
        | QuantityArray[LuminousIntensity]
        | Uncertain[LuminousIntensity]
        | LuminousIntensity,
    ) -> UncertainArray[LuminousFlux]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[SolidAngle],
        other: UncertainArray[Proportion]
        | QuantityArray[Proportion]
        | Uncertain[Proportion]
        | Proportion,
    ) -> UncertainArray[SolidAngle]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[SpecificActivity],
        other: UncertainArray[Charge]
        | QuantityArray[Charge]
        | Uncertain[Charge]
        | Charge,
    ) -> UncertainArray[SpecificCurrent]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[SpecificActivity],
        other: UncertainArray[Density]
        | QuantityArray[Density]
        | Uncertain[Density]
        | Density,
    ) -> UncertainArray[ActivityConcentration]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[SpecificActivity],
        other: UncertainArray[Energy]
        | QuantityArray[Energy]
        | Uncertain[Energy]
        | Energy,
    ) -> UncertainArray[SpecificPower]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[SpecificActivity],
        other: UncertainArray[FirstMomentOfMass]
        | QuantityArray[FirstMomentOfMass]
        | Uncertain[FirstMomentOfMass]
        | FirstMomentOfMass,
    ) -> UncertainArray[Velocity]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[SpecificActivity],
        other: UncertainArray[Force] | QuantityArray[Force] | Uncertain[Force] | Force,
    ) -> UncertainArray[Jerk]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[SpecificActivity],
        other: UncertainArray[Impulse]
        | QuantityArray[Impulse]
        | UncertainArray[Momentum]
        | QuantityArray[Momentum]
        | Uncertain[Impulse]
        | Impulse
        | Uncertain[Momentum]
        | Momentum,
    ) -> UncertainArray[Acceleration]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[SpecificActivity],
        other: UncertainArray[Mass] | QuantityArray[Mass] | Uncertain[Mass] | Mass,
    ) -> UncertainArray[Activity]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[SpecificActivity],
        other: UncertainArray[Proportion]
        | QuantityArray[Proportion]
        | Uncertain[Proportion]
        | Proportion,
    ) -> UncertainArray[SpecificActivity]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[SpecificCharge],
        other: UncertainArray[Density]
        | QuantityArray[Density]
        | Uncertain[Density]
        | Density,
    ) -> UncertainArray[VolumeChargeDensity]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[SpecificCharge],
        other: UncertainArray[DynamicViscosity]
        | QuantityArray[DynamicViscosity]
        | Uncertain[DynamicViscosity]
        | DynamicViscosity,
    ) -> UncertainArray[MagneticFieldStrength]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[SpecificCharge],
        other: UncertainArray[ElectricFieldStrength]
        | QuantityArray[ElectricFieldStrength]
        | Uncertain[ElectricFieldStrength]
        | ElectricFieldStrength,
    ) -> UncertainArray[Acceleration]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[SpecificCharge],
        other: UncertainArray[Frequency]
        | QuantityArray[Frequency]
        | Uncertain[Frequency]
        | Frequency,
    ) -> UncertainArray[SpecificCurrent]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[SpecificCharge],
        other: UncertainArray[MagneticFlux]
        | QuantityArray[MagneticFlux]
        | Uncertain[MagneticFlux]
        | MagneticFlux,
    ) -> UncertainArray[KinematicViscosity]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[SpecificCharge],
        other: UncertainArray[MagneticFluxDensity]
        | QuantityArray[MagneticFluxDensity]
        | Uncertain[MagneticFluxDensity]
        | MagneticFluxDensity,
    ) -> UncertainArray[Frequency]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[SpecificCharge],
        other: UncertainArray[Mass] | QuantityArray[Mass] | Uncertain[Mass] | Mass,
    ) -> UncertainArray[Charge]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[SpecificCharge],
        other: UncertainArray[MassFlowRate]
        | QuantityArray[MassFlowRate]
        | Uncertain[MassFlowRate]
        | MassFlowRate,
    ) -> UncertainArray[Current]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[SpecificCharge],
        other: UncertainArray[MolarMass]
        | QuantityArray[MolarMass]
        | Uncertain[MolarMass]
        | MolarMass,
    ) -> UncertainArray[MolarCharge]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[SpecificCharge],
        other: UncertainArray[Proportion]
        | QuantityArray[Proportion]
        | Uncertain[Proportion]
        | Proportion,
    ) -> UncertainArray[SpecificCharge]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[SpecificCurrent],
        other: UncertainArray[ElectricFieldStrength]
        | QuantityArray[ElectricFieldStrength]
        | Uncertain[ElectricFieldStrength]
        | ElectricFieldStrength,
    ) -> UncertainArray[Jerk]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[SpecificCurrent],
        other: UncertainArray[Mass] | QuantityArray[Mass] | Uncertain[Mass] | Mass,
    ) -> UncertainArray[Current]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[SpecificCurrent],
        other: UncertainArray[Proportion]
        | QuantityArray[Proportion]
        | Uncertain[Proportion]
        | Proportion,
    ) -> UncertainArray[SpecificCurrent]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[SpecificCurrent],
        other: UncertainArray[Time] | QuantityArray[Time] | Uncertain[Time] | Time,
    ) -> UncertainArray[SpecificCharge]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[SpecificCurrent],
        other: UncertainArray[Voltage]
        | QuantityArray[Voltage]
        | Uncertain[Voltage]
        | Voltage,
    ) -> UncertainArray[SpecificPower]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[SpecificEnergy],
        other: UncertainArray[Density]
        | QuantityArray[Density]
        | Uncertain[Density]
        | Density,
    ) -> UncertainArray[EnergyDensity]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[SpecificEnergy],
        other: UncertainArray[Frequency]
        | QuantityArray[Frequency]
        | Uncertain[Frequency]
        | Frequency,
    ) -> UncertainArray[SpecificPower]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[SpecificEnergy],
        other: UncertainArray[Mass] | QuantityArray[Mass] | Uncertain[Mass] | Mass,
    ) -> UncertainArray[Energy]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[SpecificEnergy],
        other: UncertainArray[MassFlowRate]
        | QuantityArray[MassFlowRate]
        | Uncertain[MassFlowRate]
        | MassFlowRate,
    ) -> UncertainArray[Power]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[SpecificEnergy],
        other: UncertainArray[MolarMass]
        | QuantityArray[MolarMass]
        | Uncertain[MolarMass]
        | MolarMass,
    ) -> UncertainArray[MolarEnergy]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[SpecificEnergy],
        other: UncertainArray[Proportion]
        | QuantityArray[Proportion]
        | Uncertain[Proportion]
        | Proportion,
    ) -> UncertainArray[SpecificEnergy]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[SpecificEnergy],
        other: UncertainArray[ReciprocalTemperature]
        | QuantityArray[ReciprocalTemperature]
        | Uncertain[ReciprocalTemperature]
        | ReciprocalTemperature,
    ) -> UncertainArray[SpecificHeatCapacity]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[SpecificEnergy],
        other: UncertainArray[Time] | QuantityArray[Time] | Uncertain[Time] | Time,
    ) -> UncertainArray[KinematicViscosity]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[SpecificEnergy],
        other: UncertainArray[TimeSquared]
        | QuantityArray[TimeSquared]
        | Uncertain[TimeSquared]
        | TimeSquared,
    ) -> UncertainArray[Area]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[SpecificEntropy],
        other: UncertainArray[Mass] | QuantityArray[Mass] | Uncertain[Mass] | Mass,
    ) -> UncertainArray[Entropy]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[SpecificEntropy],
        other: UncertainArray[Proportion]
        | QuantityArray[Proportion]
        | Uncertain[Proportion]
        | Proportion,
    ) -> UncertainArray[SpecificEntropy]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[SpecificHeatCapacity],
        other: UncertainArray[DynamicViscosity]
        | QuantityArray[DynamicViscosity]
        | Uncertain[DynamicViscosity]
        | DynamicViscosity,
    ) -> UncertainArray[ThermalConductivity]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[SpecificHeatCapacity],
        other: UncertainArray[HeatingRate]
        | QuantityArray[HeatingRate]
        | Uncertain[HeatingRate]
        | HeatingRate,
    ) -> UncertainArray[SpecificPower]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[SpecificHeatCapacity],
        other: UncertainArray[Mass] | QuantityArray[Mass] | Uncertain[Mass] | Mass,
    ) -> UncertainArray[HeatCapacity]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[SpecificHeatCapacity],
        other: UncertainArray[MassFlowRate]
        | QuantityArray[MassFlowRate]
        | Uncertain[MassFlowRate]
        | MassFlowRate,
    ) -> UncertainArray[ThermalConductance]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[SpecificHeatCapacity],
        other: UncertainArray[MolarMass]
        | QuantityArray[MolarMass]
        | Uncertain[MolarMass]
        | MolarMass,
    ) -> UncertainArray[MolarHeatCapacity]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[SpecificHeatCapacity],
        other: UncertainArray[Proportion]
        | QuantityArray[Proportion]
        | Uncertain[Proportion]
        | Proportion,
    ) -> UncertainArray[SpecificHeatCapacity]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[SpecificHeatCapacity],
        other: UncertainArray[TemperatureDelta]
        | QuantityArray[TemperatureDelta]
        | Uncertain[TemperatureDelta]
        | TemperatureDelta,
    ) -> UncertainArray[SpecificEnergy]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[SpecificHeatCapacity],
        other: UncertainArray[TemperatureGradient]
        | QuantityArray[TemperatureGradient]
        | Uncertain[TemperatureGradient]
        | TemperatureGradient,
    ) -> UncertainArray[Acceleration]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[SpecificPower],
        other: UncertainArray[Mass] | QuantityArray[Mass] | Uncertain[Mass] | Mass,
    ) -> UncertainArray[Power]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[SpecificPower],
        other: UncertainArray[Proportion]
        | QuantityArray[Proportion]
        | Uncertain[Proportion]
        | Proportion,
    ) -> UncertainArray[SpecificPower]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[SpecificPower],
        other: UncertainArray[Time] | QuantityArray[Time] | Uncertain[Time] | Time,
    ) -> UncertainArray[SpecificEnergy]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[SpecificPower],
        other: UncertainArray[TimeCubed]
        | QuantityArray[TimeCubed]
        | Uncertain[TimeCubed]
        | TimeCubed,
    ) -> UncertainArray[Area]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[SpecificPower],
        other: UncertainArray[TimeSquared]
        | QuantityArray[TimeSquared]
        | Uncertain[TimeSquared]
        | TimeSquared,
    ) -> UncertainArray[KinematicViscosity]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Stress],
        other: UncertainArray[Proportion]
        | QuantityArray[Proportion]
        | Uncertain[Proportion]
        | Proportion,
    ) -> UncertainArray[Stress]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Stress],
        other: UncertainArray[Time] | QuantityArray[Time] | Uncertain[Time] | Time,
    ) -> UncertainArray[DynamicViscosity]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[SurfaceActivity],
        other: UncertainArray[Area] | QuantityArray[Area] | Uncertain[Area] | Area,
    ) -> UncertainArray[Activity]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[SurfaceActivity],
        other: UncertainArray[Charge]
        | QuantityArray[Charge]
        | Uncertain[Charge]
        | Charge,
    ) -> UncertainArray[CurrentDensity]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[SurfaceActivity],
        other: UncertainArray[Energy]
        | QuantityArray[Energy]
        | Uncertain[Energy]
        | Energy,
    ) -> UncertainArray[HeatFlux]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[SurfaceActivity],
        other: UncertainArray[FirstMomentOfMass]
        | QuantityArray[FirstMomentOfMass]
        | Uncertain[FirstMomentOfMass]
        | FirstMomentOfMass,
    ) -> UncertainArray[DynamicViscosity]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[SurfaceActivity],
        other: UncertainArray[LuminousEnergy]
        | QuantityArray[LuminousEnergy]
        | Uncertain[LuminousEnergy]
        | LuminousEnergy,
    ) -> UncertainArray[Illuminance]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[SurfaceActivity],
        other: UncertainArray[Proportion]
        | QuantityArray[Proportion]
        | Uncertain[Proportion]
        | Proportion,
    ) -> UncertainArray[SurfaceActivity]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[SurfaceActivity],
        other: UncertainArray[Volume]
        | QuantityArray[Volume]
        | Uncertain[Volume]
        | Volume,
    ) -> UncertainArray[Velocity]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[SurfaceActivity],
        other: UncertainArray[VolumetricFlowRate]
        | QuantityArray[VolumetricFlowRate]
        | Uncertain[VolumetricFlowRate]
        | VolumetricFlowRate,
    ) -> UncertainArray[Acceleration]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[SurfaceChargeDensity],
        other: UncertainArray[Area] | QuantityArray[Area] | Uncertain[Area] | Area,
    ) -> UncertainArray[Charge]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[SurfaceChargeDensity],
        other: UncertainArray[Frequency]
        | QuantityArray[Frequency]
        | Uncertain[Frequency]
        | Frequency,
    ) -> UncertainArray[CurrentDensity]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[SurfaceChargeDensity],
        other: UncertainArray[KinematicViscosity]
        | QuantityArray[KinematicViscosity]
        | Uncertain[KinematicViscosity]
        | KinematicViscosity,
    ) -> UncertainArray[Current]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[SurfaceChargeDensity],
        other: UncertainArray[Length]
        | QuantityArray[Length]
        | Uncertain[Length]
        | Length,
    ) -> UncertainArray[LinearChargeDensity]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[SurfaceChargeDensity],
        other: UncertainArray[MagneticFlux]
        | QuantityArray[MagneticFlux]
        | Uncertain[MagneticFlux]
        | MagneticFlux,
    ) -> UncertainArray[MassFlowRate]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[SurfaceChargeDensity],
        other: UncertainArray[Proportion]
        | QuantityArray[Proportion]
        | Uncertain[Proportion]
        | Proportion,
    ) -> UncertainArray[SurfaceChargeDensity]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[SurfaceChargeDensity],
        other: UncertainArray[Resistance]
        | QuantityArray[Resistance]
        | Uncertain[Resistance]
        | Resistance,
    ) -> UncertainArray[MagneticFluxDensity]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[SurfaceChargeDensity],
        other: UncertainArray[Velocity]
        | QuantityArray[Velocity]
        | Uncertain[Velocity]
        | Velocity,
    ) -> UncertainArray[MagneticFieldStrength]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[SurfaceChargeDensity],
        other: UncertainArray[Voltage]
        | QuantityArray[Voltage]
        | Uncertain[Voltage]
        | Voltage,
    ) -> UncertainArray[SurfaceTension]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[SurfaceTension],
        other: UncertainArray[Area] | QuantityArray[Area] | Uncertain[Area] | Area,
    ) -> UncertainArray[Energy]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[SurfaceTension],
        other: UncertainArray[Frequency]
        | QuantityArray[Frequency]
        | Uncertain[Frequency]
        | Frequency,
    ) -> UncertainArray[HeatFlux]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[SurfaceTension],
        other: UncertainArray[KinematicViscosity]
        | QuantityArray[KinematicViscosity]
        | Uncertain[KinematicViscosity]
        | KinematicViscosity,
    ) -> UncertainArray[Power]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[SurfaceTension],
        other: UncertainArray[Length]
        | QuantityArray[Length]
        | Uncertain[Length]
        | Length,
    ) -> UncertainArray[Force]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[SurfaceTension],
        other: UncertainArray[LuminousEfficacy]
        | QuantityArray[LuminousEfficacy]
        | Uncertain[LuminousEfficacy]
        | LuminousEfficacy,
    ) -> UncertainArray[LuminousExposure]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[SurfaceTension],
        other: UncertainArray[Proportion]
        | QuantityArray[Proportion]
        | Uncertain[Proportion]
        | Proportion,
    ) -> UncertainArray[SurfaceTension]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[SurfaceTension],
        other: UncertainArray[Time] | QuantityArray[Time] | Uncertain[Time] | Time,
    ) -> UncertainArray[MassFlowRate]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[SurfaceTension],
        other: UncertainArray[TimeSquared]
        | QuantityArray[TimeSquared]
        | Uncertain[TimeSquared]
        | TimeSquared,
    ) -> UncertainArray[Mass]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[TemperatureDelta],
        other: UncertainArray[Frequency]
        | QuantityArray[Frequency]
        | Uncertain[Frequency]
        | Frequency,
    ) -> UncertainArray[HeatingRate]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[TemperatureDelta],
        other: UncertainArray[HeatCapacity]
        | QuantityArray[HeatCapacity]
        | Uncertain[HeatCapacity]
        | HeatCapacity,
    ) -> UncertainArray[Energy]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[TemperatureDelta],
        other: UncertainArray[Length]
        | QuantityArray[Length]
        | Uncertain[Length]
        | Length,
    ) -> UncertainArray[LengthTemperature]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[TemperatureDelta],
        other: UncertainArray[MolarHeatCapacity]
        | QuantityArray[MolarHeatCapacity]
        | Uncertain[MolarHeatCapacity]
        | MolarHeatCapacity,
    ) -> UncertainArray[MolarEnergy]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[TemperatureDelta],
        other: UncertainArray[Proportion]
        | QuantityArray[Proportion]
        | Uncertain[Proportion]
        | Proportion,
    ) -> UncertainArray[TemperatureDelta]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[TemperatureDelta],
        other: UncertainArray[SpecificHeatCapacity]
        | QuantityArray[SpecificHeatCapacity]
        | Uncertain[SpecificHeatCapacity]
        | SpecificHeatCapacity,
    ) -> UncertainArray[SpecificEnergy]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[TemperatureDelta],
        other: UncertainArray[ThermalConductance]
        | QuantityArray[ThermalConductance]
        | Uncertain[ThermalConductance]
        | ThermalConductance,
    ) -> UncertainArray[Power]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[TemperatureGradient],
        other: UncertainArray[Area] | QuantityArray[Area] | Uncertain[Area] | Area,
    ) -> UncertainArray[LengthTemperature]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[TemperatureGradient],
        other: UncertainArray[HeatCapacity]
        | QuantityArray[HeatCapacity]
        | Uncertain[HeatCapacity]
        | HeatCapacity,
    ) -> UncertainArray[Force]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[TemperatureGradient],
        other: UncertainArray[Length]
        | QuantityArray[Length]
        | Uncertain[Length]
        | Length,
    ) -> UncertainArray[TemperatureDelta]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[TemperatureGradient],
        other: UncertainArray[Proportion]
        | QuantityArray[Proportion]
        | Uncertain[Proportion]
        | Proportion,
    ) -> UncertainArray[TemperatureGradient]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[TemperatureGradient],
        other: UncertainArray[SpecificHeatCapacity]
        | QuantityArray[SpecificHeatCapacity]
        | Uncertain[SpecificHeatCapacity]
        | SpecificHeatCapacity,
    ) -> UncertainArray[Acceleration]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[TemperatureGradient],
        other: UncertainArray[ThermalConductivity]
        | QuantityArray[ThermalConductivity]
        | Uncertain[ThermalConductivity]
        | ThermalConductivity,
    ) -> UncertainArray[HeatFlux]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[TemperatureGradient],
        other: UncertainArray[Velocity]
        | QuantityArray[Velocity]
        | Uncertain[Velocity]
        | Velocity,
    ) -> UncertainArray[HeatingRate]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[ThermalConductance],
        other: UncertainArray[Proportion]
        | QuantityArray[Proportion]
        | Uncertain[Proportion]
        | Proportion,
    ) -> UncertainArray[ThermalConductance]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[ThermalConductance],
        other: UncertainArray[TemperatureDelta]
        | QuantityArray[TemperatureDelta]
        | Uncertain[TemperatureDelta]
        | TemperatureDelta,
    ) -> UncertainArray[Power]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[ThermalConductance],
        other: UncertainArray[Time] | QuantityArray[Time] | Uncertain[Time] | Time,
    ) -> UncertainArray[HeatCapacity]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[ThermalConductivity],
        other: UncertainArray[Length]
        | QuantityArray[Length]
        | Uncertain[Length]
        | Length,
    ) -> UncertainArray[ThermalConductance]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[ThermalConductivity],
        other: UncertainArray[LengthTemperature]
        | QuantityArray[LengthTemperature]
        | Uncertain[LengthTemperature]
        | LengthTemperature,
    ) -> UncertainArray[Power]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[ThermalConductivity],
        other: UncertainArray[Proportion]
        | QuantityArray[Proportion]
        | Uncertain[Proportion]
        | Proportion,
    ) -> UncertainArray[ThermalConductivity]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[ThermalConductivity],
        other: UncertainArray[TemperatureGradient]
        | QuantityArray[TemperatureGradient]
        | Uncertain[TemperatureGradient]
        | TemperatureGradient,
    ) -> UncertainArray[HeatFlux]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[ThermalResistance],
        other: UncertainArray[HeatCapacity]
        | QuantityArray[HeatCapacity]
        | Uncertain[HeatCapacity]
        | HeatCapacity,
    ) -> UncertainArray[Time]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[ThermalResistance],
        other: UncertainArray[Power] | QuantityArray[Power] | Uncertain[Power] | Power,
    ) -> UncertainArray[TemperatureDelta]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[ThermalResistance],
        other: UncertainArray[Proportion]
        | QuantityArray[Proportion]
        | Uncertain[Proportion]
        | Proportion,
    ) -> UncertainArray[ThermalResistance]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Time],
        other: UncertainArray[AbsorbedDoseRate]
        | QuantityArray[AbsorbedDoseRate]
        | Uncertain[AbsorbedDoseRate]
        | AbsorbedDoseRate,
    ) -> UncertainArray[AbsorbedDose]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Time],
        other: UncertainArray[Acceleration]
        | QuantityArray[Acceleration]
        | Uncertain[Acceleration]
        | Acceleration,
    ) -> UncertainArray[Velocity]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Time],
        other: UncertainArray[AngularAcceleration]
        | QuantityArray[AngularAcceleration]
        | Uncertain[AngularAcceleration]
        | AngularAcceleration,
    ) -> UncertainArray[AngularVelocity]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Time],
        other: UncertainArray[AngularJerk]
        | QuantityArray[AngularJerk]
        | Uncertain[AngularJerk]
        | AngularJerk,
    ) -> UncertainArray[AngularAcceleration]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Time],
        other: UncertainArray[AngularVelocity]
        | QuantityArray[AngularVelocity]
        | Uncertain[AngularVelocity]
        | AngularVelocity,
    ) -> UncertainArray[AngularDisplacement]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Time],
        other: UncertainArray[Conductance]
        | QuantityArray[Conductance]
        | Uncertain[Conductance]
        | Conductance,
    ) -> UncertainArray[Capacitance]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Time],
        other: UncertainArray[Current]
        | QuantityArray[Current]
        | Uncertain[Current]
        | Current,
    ) -> UncertainArray[Charge]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Time],
        other: UncertainArray[CurrentDensity]
        | QuantityArray[CurrentDensity]
        | Uncertain[CurrentDensity]
        | CurrentDensity,
    ) -> UncertainArray[SurfaceChargeDensity]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Time],
        other: UncertainArray[DataRate]
        | QuantityArray[DataRate]
        | Uncertain[DataRate]
        | DataRate,
    ) -> UncertainArray[Data]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Time],
        other: UncertainArray[ElectricalConductivity]
        | QuantityArray[ElectricalConductivity]
        | Uncertain[ElectricalConductivity]
        | ElectricalConductivity,
    ) -> UncertainArray[Permittivity]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Time],
        other: UncertainArray[EnergyDensity]
        | QuantityArray[EnergyDensity]
        | UncertainArray[Pressure]
        | QuantityArray[Pressure]
        | UncertainArray[Stress]
        | QuantityArray[Stress]
        | Uncertain[EnergyDensity]
        | EnergyDensity
        | Uncertain[Pressure]
        | Pressure
        | Uncertain[Stress]
        | Stress,
    ) -> UncertainArray[DynamicViscosity]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Time],
        other: UncertainArray[EquivalentDoseRate]
        | QuantityArray[EquivalentDoseRate]
        | Uncertain[EquivalentDoseRate]
        | EquivalentDoseRate,
    ) -> UncertainArray[EquivalentDose]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Time],
        other: UncertainArray[ExposureRate]
        | QuantityArray[ExposureRate]
        | Uncertain[ExposureRate]
        | ExposureRate,
    ) -> UncertainArray[Exposure]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Time],
        other: UncertainArray[Force] | QuantityArray[Force] | Uncertain[Force] | Force,
    ) -> UncertainArray[Impulse]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Time],
        other: UncertainArray[HeatFlux]
        | QuantityArray[HeatFlux]
        | Uncertain[HeatFlux]
        | HeatFlux,
    ) -> UncertainArray[Fluence]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Time],
        other: UncertainArray[HeatingRate]
        | QuantityArray[HeatingRate]
        | Uncertain[HeatingRate]
        | HeatingRate,
    ) -> UncertainArray[TemperatureDelta]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Time],
        other: UncertainArray[Illuminance]
        | QuantityArray[Illuminance]
        | Uncertain[Illuminance]
        | Illuminance,
    ) -> UncertainArray[LuminousExposure]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Time],
        other: UncertainArray[Impulse]
        | QuantityArray[Impulse]
        | UncertainArray[Momentum]
        | QuantityArray[Momentum]
        | Uncertain[Impulse]
        | Impulse
        | Uncertain[Momentum]
        | Momentum,
    ) -> UncertainArray[FirstMomentOfMass]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Time],
        other: UncertainArray[Jerk] | QuantityArray[Jerk] | Uncertain[Jerk] | Jerk,
    ) -> UncertainArray[Acceleration]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Time],
        other: UncertainArray[KinematicViscosity]
        | QuantityArray[KinematicViscosity]
        | Uncertain[KinematicViscosity]
        | KinematicViscosity,
    ) -> UncertainArray[Area]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Time],
        other: UncertainArray[LuminousFlux]
        | QuantityArray[LuminousFlux]
        | Uncertain[LuminousFlux]
        | LuminousFlux,
    ) -> UncertainArray[LuminousEnergy]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Time],
        other: UncertainArray[MagneticFieldStrength]
        | QuantityArray[MagneticFieldStrength]
        | Uncertain[MagneticFieldStrength]
        | MagneticFieldStrength,
    ) -> UncertainArray[LinearChargeDensity]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Time],
        other: UncertainArray[MassFlowRate]
        | QuantityArray[MassFlowRate]
        | Uncertain[MassFlowRate]
        | MassFlowRate,
    ) -> UncertainArray[Mass]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Time],
        other: UncertainArray[MolarFlowRate]
        | QuantityArray[MolarFlowRate]
        | Uncertain[MolarFlowRate]
        | MolarFlowRate,
    ) -> UncertainArray[AmountOfSubstance]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Time],
        other: UncertainArray[Power] | QuantityArray[Power] | Uncertain[Power] | Power,
    ) -> UncertainArray[Energy]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Time],
        other: UncertainArray[Proportion]
        | QuantityArray[Proportion]
        | Uncertain[Proportion]
        | Proportion,
    ) -> UncertainArray[Time]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Time],
        other: UncertainArray[Resistance]
        | QuantityArray[Resistance]
        | Uncertain[Resistance]
        | Resistance,
    ) -> UncertainArray[Inductance]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Time],
        other: UncertainArray[ResistancePerLength]
        | QuantityArray[ResistancePerLength]
        | Uncertain[ResistancePerLength]
        | ResistancePerLength,
    ) -> UncertainArray[Permeability]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Time],
        other: UncertainArray[Snap] | QuantityArray[Snap] | Uncertain[Snap] | Snap,
    ) -> UncertainArray[Jerk]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Time],
        other: UncertainArray[SpecificCurrent]
        | QuantityArray[SpecificCurrent]
        | Uncertain[SpecificCurrent]
        | SpecificCurrent,
    ) -> UncertainArray[SpecificCharge]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Time],
        other: UncertainArray[SpecificEnergy]
        | QuantityArray[SpecificEnergy]
        | UncertainArray[VelocitySquared]
        | QuantityArray[VelocitySquared]
        | Uncertain[SpecificEnergy]
        | SpecificEnergy
        | Uncertain[VelocitySquared]
        | VelocitySquared,
    ) -> UncertainArray[KinematicViscosity]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Time],
        other: UncertainArray[SpecificPower]
        | QuantityArray[SpecificPower]
        | Uncertain[SpecificPower]
        | SpecificPower,
    ) -> UncertainArray[SpecificEnergy]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Time],
        other: UncertainArray[SurfaceTension]
        | QuantityArray[SurfaceTension]
        | Uncertain[SurfaceTension]
        | SurfaceTension,
    ) -> UncertainArray[MassFlowRate]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Time],
        other: UncertainArray[ThermalConductance]
        | QuantityArray[ThermalConductance]
        | Uncertain[ThermalConductance]
        | ThermalConductance,
    ) -> UncertainArray[HeatCapacity]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Time],
        other: UncertainArray[Time] | QuantityArray[Time] | Uncertain[Time] | Time,
    ) -> UncertainArray[TimeSquared]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Time],
        other: UncertainArray[TimeCubed]
        | QuantityArray[TimeCubed]
        | Uncertain[TimeCubed]
        | TimeCubed,
    ) -> UncertainArray[TimeFourthPower]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Time],
        other: UncertainArray[TimeSquared]
        | QuantityArray[TimeSquared]
        | Uncertain[TimeSquared]
        | TimeSquared,
    ) -> UncertainArray[TimeCubed]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Time],
        other: UncertainArray[Torque]
        | QuantityArray[Torque]
        | Uncertain[Torque]
        | Torque,
    ) -> UncertainArray[AngularMomentum]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Time],
        other: UncertainArray[Velocity]
        | QuantityArray[Velocity]
        | Uncertain[Velocity]
        | Velocity,
    ) -> UncertainArray[Length]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Time],
        other: UncertainArray[Voltage]
        | QuantityArray[Voltage]
        | Uncertain[Voltage]
        | Voltage,
    ) -> UncertainArray[MagneticFlux]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Time],
        other: UncertainArray[VolumetricFlowRate]
        | QuantityArray[VolumetricFlowRate]
        | Uncertain[VolumetricFlowRate]
        | VolumetricFlowRate,
    ) -> UncertainArray[Volume]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[TimeCubed],
        other: UncertainArray[AngularJerk]
        | QuantityArray[AngularJerk]
        | Uncertain[AngularJerk]
        | AngularJerk,
    ) -> UncertainArray[AngularDisplacement]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[TimeCubed],
        other: UncertainArray[Frequency]
        | QuantityArray[Frequency]
        | Uncertain[Frequency]
        | Frequency,
    ) -> UncertainArray[TimeSquared]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[TimeCubed],
        other: UncertainArray[HeatFlux]
        | QuantityArray[HeatFlux]
        | Uncertain[HeatFlux]
        | HeatFlux,
    ) -> UncertainArray[Mass]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[TimeCubed],
        other: UncertainArray[Jerk] | QuantityArray[Jerk] | Uncertain[Jerk] | Jerk,
    ) -> UncertainArray[Length]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[TimeCubed],
        other: UncertainArray[Proportion]
        | QuantityArray[Proportion]
        | Uncertain[Proportion]
        | Proportion,
    ) -> UncertainArray[TimeCubed]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[TimeCubed],
        other: UncertainArray[Snap] | QuantityArray[Snap] | Uncertain[Snap] | Snap,
    ) -> UncertainArray[Velocity]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[TimeCubed],
        other: UncertainArray[SpecificPower]
        | QuantityArray[SpecificPower]
        | Uncertain[SpecificPower]
        | SpecificPower,
    ) -> UncertainArray[Area]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[TimeCubed],
        other: UncertainArray[Time] | QuantityArray[Time] | Uncertain[Time] | Time,
    ) -> UncertainArray[TimeFourthPower]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[TimeFourthPower],
        other: UncertainArray[Frequency]
        | QuantityArray[Frequency]
        | Uncertain[Frequency]
        | Frequency,
    ) -> UncertainArray[TimeCubed]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[TimeFourthPower],
        other: UncertainArray[Proportion]
        | QuantityArray[Proportion]
        | Uncertain[Proportion]
        | Proportion,
    ) -> UncertainArray[TimeFourthPower]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[TimeFourthPower],
        other: UncertainArray[Snap] | QuantityArray[Snap] | Uncertain[Snap] | Snap,
    ) -> UncertainArray[Length]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[TimeSquared],
        other: UncertainArray[Acceleration]
        | QuantityArray[Acceleration]
        | Uncertain[Acceleration]
        | Acceleration,
    ) -> UncertainArray[Length]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[TimeSquared],
        other: UncertainArray[AngularAcceleration]
        | QuantityArray[AngularAcceleration]
        | Uncertain[AngularAcceleration]
        | AngularAcceleration,
    ) -> UncertainArray[AngularDisplacement]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[TimeSquared],
        other: UncertainArray[AngularJerk]
        | QuantityArray[AngularJerk]
        | Uncertain[AngularJerk]
        | AngularJerk,
    ) -> UncertainArray[AngularVelocity]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[TimeSquared],
        other: UncertainArray[Force] | QuantityArray[Force] | Uncertain[Force] | Force,
    ) -> UncertainArray[FirstMomentOfMass]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[TimeSquared],
        other: UncertainArray[Frequency]
        | QuantityArray[Frequency]
        | Uncertain[Frequency]
        | Frequency,
    ) -> UncertainArray[Time]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[TimeSquared],
        other: UncertainArray[HeatFlux]
        | QuantityArray[HeatFlux]
        | Uncertain[HeatFlux]
        | HeatFlux,
    ) -> UncertainArray[MassFlowRate]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[TimeSquared],
        other: UncertainArray[Jerk] | QuantityArray[Jerk] | Uncertain[Jerk] | Jerk,
    ) -> UncertainArray[Velocity]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[TimeSquared],
        other: UncertainArray[Proportion]
        | QuantityArray[Proportion]
        | Uncertain[Proportion]
        | Proportion,
    ) -> UncertainArray[TimeSquared]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[TimeSquared],
        other: UncertainArray[Snap] | QuantityArray[Snap] | Uncertain[Snap] | Snap,
    ) -> UncertainArray[Acceleration]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[TimeSquared],
        other: UncertainArray[SpecificEnergy]
        | QuantityArray[SpecificEnergy]
        | UncertainArray[VelocitySquared]
        | QuantityArray[VelocitySquared]
        | Uncertain[SpecificEnergy]
        | SpecificEnergy
        | Uncertain[VelocitySquared]
        | VelocitySquared,
    ) -> UncertainArray[Area]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[TimeSquared],
        other: UncertainArray[SpecificPower]
        | QuantityArray[SpecificPower]
        | Uncertain[SpecificPower]
        | SpecificPower,
    ) -> UncertainArray[KinematicViscosity]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[TimeSquared],
        other: UncertainArray[SurfaceTension]
        | QuantityArray[SurfaceTension]
        | Uncertain[SurfaceTension]
        | SurfaceTension,
    ) -> UncertainArray[Mass]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[TimeSquared],
        other: UncertainArray[Time] | QuantityArray[Time] | Uncertain[Time] | Time,
    ) -> UncertainArray[TimeCubed]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[TimeSquared],
        other: UncertainArray[TimeSquared]
        | QuantityArray[TimeSquared]
        | Uncertain[TimeSquared]
        | TimeSquared,
    ) -> UncertainArray[TimeFourthPower]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Torque],
        other: UncertainArray[AngularDisplacement]
        | QuantityArray[AngularDisplacement]
        | Uncertain[AngularDisplacement]
        | AngularDisplacement,
    ) -> UncertainArray[Energy]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Torque],
        other: UncertainArray[AngularVelocity]
        | QuantityArray[AngularVelocity]
        | Uncertain[AngularVelocity]
        | AngularVelocity,
    ) -> UncertainArray[Power]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Torque],
        other: UncertainArray[Proportion]
        | QuantityArray[Proportion]
        | Uncertain[Proportion]
        | Proportion,
    ) -> UncertainArray[Torque]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Torque],
        other: UncertainArray[Time] | QuantityArray[Time] | Uncertain[Time] | Time,
    ) -> UncertainArray[AngularMomentum]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Velocity],
        other: UncertainArray[Acceleration]
        | QuantityArray[Acceleration]
        | Uncertain[Acceleration]
        | Acceleration,
    ) -> UncertainArray[SpecificPower]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Velocity],
        other: UncertainArray[AngularVelocity]
        | QuantityArray[AngularVelocity]
        | UncertainArray[Frequency]
        | QuantityArray[Frequency]
        | Uncertain[AngularVelocity]
        | AngularVelocity
        | Uncertain[Frequency]
        | Frequency,
    ) -> UncertainArray[Acceleration]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Velocity],
        other: UncertainArray[Area] | QuantityArray[Area] | Uncertain[Area] | Area,
    ) -> UncertainArray[VolumetricFlowRate]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Velocity],
        other: UncertainArray[DynamicViscosity]
        | QuantityArray[DynamicViscosity]
        | Uncertain[DynamicViscosity]
        | DynamicViscosity,
    ) -> UncertainArray[SurfaceTension]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Velocity],
        other: UncertainArray[EnergyDensity]
        | QuantityArray[EnergyDensity]
        | UncertainArray[Pressure]
        | QuantityArray[Pressure]
        | Uncertain[EnergyDensity]
        | EnergyDensity
        | Uncertain[Pressure]
        | Pressure,
    ) -> UncertainArray[HeatFlux]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Velocity],
        other: UncertainArray[Force] | QuantityArray[Force] | Uncertain[Force] | Force,
    ) -> UncertainArray[Power]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Velocity],
        other: UncertainArray[Impulse]
        | QuantityArray[Impulse]
        | UncertainArray[Momentum]
        | QuantityArray[Momentum]
        | Uncertain[Impulse]
        | Impulse
        | Uncertain[Momentum]
        | Momentum,
    ) -> UncertainArray[Energy]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Velocity],
        other: UncertainArray[Inductance]
        | QuantityArray[Inductance]
        | Uncertain[Inductance]
        | Inductance,
    ) -> UncertainArray[ElectricalResistivity]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Velocity],
        other: UncertainArray[Length]
        | QuantityArray[Length]
        | Uncertain[Length]
        | Length,
    ) -> UncertainArray[KinematicViscosity]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Velocity],
        other: UncertainArray[LinearChargeDensity]
        | QuantityArray[LinearChargeDensity]
        | Uncertain[LinearChargeDensity]
        | LinearChargeDensity,
    ) -> UncertainArray[Current]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Velocity],
        other: UncertainArray[MagneticFluxDensity]
        | QuantityArray[MagneticFluxDensity]
        | Uncertain[MagneticFluxDensity]
        | MagneticFluxDensity,
    ) -> UncertainArray[ElectricFieldStrength]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Velocity],
        other: UncertainArray[Mass] | QuantityArray[Mass] | Uncertain[Mass] | Mass,
    ) -> UncertainArray[Momentum]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Velocity],
        other: UncertainArray[MassFlowRate]
        | QuantityArray[MassFlowRate]
        | Uncertain[MassFlowRate]
        | MassFlowRate,
    ) -> UncertainArray[Force]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Velocity],
        other: UncertainArray[Permeability]
        | QuantityArray[Permeability]
        | Uncertain[Permeability]
        | Permeability,
    ) -> UncertainArray[Resistance]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Velocity],
        other: UncertainArray[Permittivity]
        | QuantityArray[Permittivity]
        | Uncertain[Permittivity]
        | Permittivity,
    ) -> UncertainArray[Conductance]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Velocity],
        other: UncertainArray[Proportion]
        | QuantityArray[Proportion]
        | Uncertain[Proportion]
        | Proportion,
    ) -> UncertainArray[Velocity]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Velocity],
        other: UncertainArray[SurfaceChargeDensity]
        | QuantityArray[SurfaceChargeDensity]
        | Uncertain[SurfaceChargeDensity]
        | SurfaceChargeDensity,
    ) -> UncertainArray[MagneticFieldStrength]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Velocity],
        other: UncertainArray[TemperatureGradient]
        | QuantityArray[TemperatureGradient]
        | Uncertain[TemperatureGradient]
        | TemperatureGradient,
    ) -> UncertainArray[HeatingRate]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Velocity],
        other: UncertainArray[Time] | QuantityArray[Time] | Uncertain[Time] | Time,
    ) -> UncertainArray[Length]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Velocity],
        other: UncertainArray[Velocity]
        | QuantityArray[Velocity]
        | Uncertain[Velocity]
        | Velocity,
    ) -> UncertainArray[VelocitySquared]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Velocity],
        other: UncertainArray[VolumeChargeDensity]
        | QuantityArray[VolumeChargeDensity]
        | Uncertain[VolumeChargeDensity]
        | VolumeChargeDensity,
    ) -> UncertainArray[CurrentDensity]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[VelocitySquared],
        other: UncertainArray[Density]
        | QuantityArray[Density]
        | Uncertain[Density]
        | Density,
    ) -> UncertainArray[Pressure]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[VelocitySquared],
        other: UncertainArray[Frequency]
        | QuantityArray[Frequency]
        | Uncertain[Frequency]
        | Frequency,
    ) -> UncertainArray[SpecificPower]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[VelocitySquared],
        other: UncertainArray[Mass] | QuantityArray[Mass] | Uncertain[Mass] | Mass,
    ) -> UncertainArray[Energy]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[VelocitySquared],
        other: UncertainArray[MassFlowRate]
        | QuantityArray[MassFlowRate]
        | Uncertain[MassFlowRate]
        | MassFlowRate,
    ) -> UncertainArray[Power]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[VelocitySquared],
        other: UncertainArray[MolarMass]
        | QuantityArray[MolarMass]
        | Uncertain[MolarMass]
        | MolarMass,
    ) -> UncertainArray[MolarEnergy]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[VelocitySquared],
        other: UncertainArray[Proportion]
        | QuantityArray[Proportion]
        | Uncertain[Proportion]
        | Proportion,
    ) -> UncertainArray[VelocitySquared]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[VelocitySquared],
        other: UncertainArray[ReciprocalTemperature]
        | QuantityArray[ReciprocalTemperature]
        | Uncertain[ReciprocalTemperature]
        | ReciprocalTemperature,
    ) -> UncertainArray[SpecificHeatCapacity]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[VelocitySquared],
        other: UncertainArray[Time] | QuantityArray[Time] | Uncertain[Time] | Time,
    ) -> UncertainArray[KinematicViscosity]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[VelocitySquared],
        other: UncertainArray[TimeSquared]
        | QuantityArray[TimeSquared]
        | Uncertain[TimeSquared]
        | TimeSquared,
    ) -> UncertainArray[Area]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Voltage],
        other: UncertainArray[Capacitance]
        | QuantityArray[Capacitance]
        | Uncertain[Capacitance]
        | Capacitance,
    ) -> UncertainArray[Charge]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Voltage],
        other: UncertainArray[Charge]
        | QuantityArray[Charge]
        | Uncertain[Charge]
        | Charge,
    ) -> UncertainArray[Energy]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Voltage],
        other: UncertainArray[Conductance]
        | QuantityArray[Conductance]
        | Uncertain[Conductance]
        | Conductance,
    ) -> UncertainArray[Current]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Voltage],
        other: UncertainArray[Current]
        | QuantityArray[Current]
        | Uncertain[Current]
        | Current,
    ) -> UncertainArray[Power]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Voltage],
        other: UncertainArray[CurrentDensity]
        | QuantityArray[CurrentDensity]
        | Uncertain[CurrentDensity]
        | CurrentDensity,
    ) -> UncertainArray[HeatFlux]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Voltage],
        other: UncertainArray[ElectricalConductivity]
        | QuantityArray[ElectricalConductivity]
        | Uncertain[ElectricalConductivity]
        | ElectricalConductivity,
    ) -> UncertainArray[MagneticFieldStrength]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Voltage],
        other: UncertainArray[LinearChargeDensity]
        | QuantityArray[LinearChargeDensity]
        | Uncertain[LinearChargeDensity]
        | LinearChargeDensity,
    ) -> UncertainArray[Force]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Voltage],
        other: UncertainArray[MolarCharge]
        | QuantityArray[MolarCharge]
        | Uncertain[MolarCharge]
        | MolarCharge,
    ) -> UncertainArray[MolarEnergy]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Voltage],
        other: UncertainArray[Permittivity]
        | QuantityArray[Permittivity]
        | Uncertain[Permittivity]
        | Permittivity,
    ) -> UncertainArray[LinearChargeDensity]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Voltage],
        other: UncertainArray[Proportion]
        | QuantityArray[Proportion]
        | Uncertain[Proportion]
        | Proportion,
    ) -> UncertainArray[Voltage]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Voltage],
        other: UncertainArray[SpecificCurrent]
        | QuantityArray[SpecificCurrent]
        | Uncertain[SpecificCurrent]
        | SpecificCurrent,
    ) -> UncertainArray[SpecificPower]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Voltage],
        other: UncertainArray[SurfaceChargeDensity]
        | QuantityArray[SurfaceChargeDensity]
        | Uncertain[SurfaceChargeDensity]
        | SurfaceChargeDensity,
    ) -> UncertainArray[SurfaceTension]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Voltage],
        other: UncertainArray[Time] | QuantityArray[Time] | Uncertain[Time] | Time,
    ) -> UncertainArray[MagneticFlux]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Voltage],
        other: UncertainArray[Voltage]
        | QuantityArray[Voltage]
        | Uncertain[Voltage]
        | Voltage,
    ) -> UncertainArray[VoltageSquared]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[VoltageSquared],
        other: UncertainArray[Capacitance]
        | QuantityArray[Capacitance]
        | Uncertain[Capacitance]
        | Capacitance,
    ) -> UncertainArray[Energy]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[VoltageSquared],
        other: UncertainArray[Conductance]
        | QuantityArray[Conductance]
        | Uncertain[Conductance]
        | Conductance,
    ) -> UncertainArray[Power]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[VoltageSquared],
        other: UncertainArray[Permittivity]
        | QuantityArray[Permittivity]
        | Uncertain[Permittivity]
        | Permittivity,
    ) -> UncertainArray[Force]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[VoltageSquared],
        other: UncertainArray[Proportion]
        | QuantityArray[Proportion]
        | Uncertain[Proportion]
        | Proportion,
    ) -> UncertainArray[VoltageSquared]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Volume],
        other: UncertainArray[ActivityConcentration]
        | QuantityArray[ActivityConcentration]
        | Uncertain[ActivityConcentration]
        | ActivityConcentration,
    ) -> UncertainArray[Activity]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Volume],
        other: UncertainArray[Density]
        | QuantityArray[Density]
        | Uncertain[Density]
        | Density,
    ) -> UncertainArray[Mass]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Volume],
        other: UncertainArray[EnergyDensity]
        | QuantityArray[EnergyDensity]
        | UncertainArray[Pressure]
        | QuantityArray[Pressure]
        | Uncertain[EnergyDensity]
        | EnergyDensity
        | Uncertain[Pressure]
        | Pressure,
    ) -> UncertainArray[Energy]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Volume],
        other: UncertainArray[EntitiesPerAmount]
        | QuantityArray[EntitiesPerAmount]
        | Uncertain[EntitiesPerAmount]
        | EntitiesPerAmount,
    ) -> UncertainArray[MolarVolume]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Volume],
        other: UncertainArray[Frequency]
        | QuantityArray[Frequency]
        | Uncertain[Frequency]
        | Frequency,
    ) -> UncertainArray[VolumetricFlowRate]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Volume],
        other: UncertainArray[MolarConcentration]
        | QuantityArray[MolarConcentration]
        | Uncertain[MolarConcentration]
        | MolarConcentration,
    ) -> UncertainArray[AmountOfSubstance]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Volume],
        other: UncertainArray[Proportion]
        | QuantityArray[Proportion]
        | Uncertain[Proportion]
        | Proportion,
    ) -> UncertainArray[Volume]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Volume],
        other: UncertainArray[SurfaceActivity]
        | QuantityArray[SurfaceActivity]
        | Uncertain[SurfaceActivity]
        | SurfaceActivity,
    ) -> UncertainArray[Velocity]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[Volume],
        other: UncertainArray[VolumeChargeDensity]
        | QuantityArray[VolumeChargeDensity]
        | Uncertain[VolumeChargeDensity]
        | VolumeChargeDensity,
    ) -> UncertainArray[Charge]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[VolumeChargeDensity],
        other: UncertainArray[Area] | QuantityArray[Area] | Uncertain[Area] | Area,
    ) -> UncertainArray[LinearChargeDensity]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[VolumeChargeDensity],
        other: UncertainArray[ElectricalResistivity]
        | QuantityArray[ElectricalResistivity]
        | Uncertain[ElectricalResistivity]
        | ElectricalResistivity,
    ) -> UncertainArray[MagneticFluxDensity]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[VolumeChargeDensity],
        other: UncertainArray[KinematicViscosity]
        | QuantityArray[KinematicViscosity]
        | Uncertain[KinematicViscosity]
        | KinematicViscosity,
    ) -> UncertainArray[MagneticFieldStrength]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[VolumeChargeDensity],
        other: UncertainArray[Length]
        | QuantityArray[Length]
        | Uncertain[Length]
        | Length,
    ) -> UncertainArray[SurfaceChargeDensity]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[VolumeChargeDensity],
        other: UncertainArray[MagneticFlux]
        | QuantityArray[MagneticFlux]
        | Uncertain[MagneticFlux]
        | MagneticFlux,
    ) -> UncertainArray[DynamicViscosity]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[VolumeChargeDensity],
        other: UncertainArray[MolarVolume]
        | QuantityArray[MolarVolume]
        | Uncertain[MolarVolume]
        | MolarVolume,
    ) -> UncertainArray[MolarCharge]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[VolumeChargeDensity],
        other: UncertainArray[Proportion]
        | QuantityArray[Proportion]
        | Uncertain[Proportion]
        | Proportion,
    ) -> UncertainArray[VolumeChargeDensity]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[VolumeChargeDensity],
        other: UncertainArray[Velocity]
        | QuantityArray[Velocity]
        | Uncertain[Velocity]
        | Velocity,
    ) -> UncertainArray[CurrentDensity]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[VolumeChargeDensity],
        other: UncertainArray[Volume]
        | QuantityArray[Volume]
        | Uncertain[Volume]
        | Volume,
    ) -> UncertainArray[Charge]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[VolumeChargeDensity],
        other: UncertainArray[VolumetricFlowRate]
        | QuantityArray[VolumetricFlowRate]
        | Uncertain[VolumetricFlowRate]
        | VolumetricFlowRate,
    ) -> UncertainArray[Current]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[VolumetricFlowRate],
        other: UncertainArray[Density]
        | QuantityArray[Density]
        | Uncertain[Density]
        | Density,
    ) -> UncertainArray[MassFlowRate]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[VolumetricFlowRate],
        other: UncertainArray[DynamicViscosity]
        | QuantityArray[DynamicViscosity]
        | Uncertain[DynamicViscosity]
        | DynamicViscosity,
    ) -> UncertainArray[Energy]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[VolumetricFlowRate],
        other: UncertainArray[EnergyDensity]
        | QuantityArray[EnergyDensity]
        | UncertainArray[Pressure]
        | QuantityArray[Pressure]
        | Uncertain[EnergyDensity]
        | EnergyDensity
        | Uncertain[Pressure]
        | Pressure,
    ) -> UncertainArray[Power]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[VolumetricFlowRate],
        other: UncertainArray[MolarConcentration]
        | QuantityArray[MolarConcentration]
        | Uncertain[MolarConcentration]
        | MolarConcentration,
    ) -> UncertainArray[MolarFlowRate]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[VolumetricFlowRate],
        other: UncertainArray[Proportion]
        | QuantityArray[Proportion]
        | Uncertain[Proportion]
        | Proportion,
    ) -> UncertainArray[VolumetricFlowRate]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[VolumetricFlowRate],
        other: UncertainArray[SurfaceActivity]
        | QuantityArray[SurfaceActivity]
        | Uncertain[SurfaceActivity]
        | SurfaceActivity,
    ) -> UncertainArray[Acceleration]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[VolumetricFlowRate],
        other: UncertainArray[Time] | QuantityArray[Time] | Uncertain[Time] | Time,
    ) -> UncertainArray[Volume]: ...
    @overload
    def __mul__(
        self: _UncertainArrayOperators[VolumetricFlowRate],
        other: UncertainArray[VolumeChargeDensity]
        | QuantityArray[VolumeChargeDensity]
        | Uncertain[VolumeChargeDensity]
        | VolumeChargeDensity,
    ) -> UncertainArray[Current]: ...
    @overload
    def __mul__(self, other: Numeric | Proportion) -> Self: ...
    def __mul__(self, other: Any) -> Any:
        return self._operate("__mul__", other)

    @overload
    def __pow__(
        self: _UncertainArrayOperators[AngularVelocity], exponent: Literal[2]
    ) -> UncertainArray[AngularVelocitySquared]: ...
    @overload
    def __pow__(
        self: _UncertainArrayOperators[Current], exponent: Literal[2]
    ) -> UncertainArray[CurrentSquared]: ...
    @overload
    def __pow__(
        self: _UncertainArrayOperators[ElectricFieldStrength], exponent: Literal[2]
    ) -> UncertainArray[ElectricFieldStrengthSquared]: ...
    @overload
    def __pow__(
        self: _UncertainArrayOperators[Length], exponent: Literal[2]
    ) -> UncertainArray[Area]: ...
    @overload
    def __pow__(
        self: _UncertainArrayOperators[Length], exponent: Literal[3]
    ) -> UncertainArray[Volume]: ...
    @overload
    def __pow__(
        self: _UncertainArrayOperators[Proportion], exponent: Literal[2]
    ) -> UncertainArray[Proportion]: ...
    @overload
    def __pow__(
        self: _UncertainArrayOperators[Proportion], exponent: Literal[3]
    ) -> UncertainArray[Proportion]: ...
    @overload
    def __pow__(
        self: _UncertainArrayOperators[Proportion], exponent: Literal[4]
    ) -> UncertainArray[Proportion]: ...
    @overload
    def __pow__(
        self: _UncertainArrayOperators[Time], exponent: Literal[2]
    ) -> UncertainArray[TimeSquared]: ...
    @overload
    def __pow__(
        self: _UncertainArrayOperators[Time], exponent: Literal[3]
    ) -> UncertainArray[TimeCubed]: ...
    @overload
    def __pow__(
        self: _UncertainArrayOperators[Time], exponent: Literal[4]
    ) -> UncertainArray[TimeFourthPower]: ...
    @overload
    def __pow__(
        self: _UncertainArrayOperators[TimeSquared], exponent: Literal[2]
    ) -> UncertainArray[TimeFourthPower]: ...
    @overload
    def __pow__(
        self: _UncertainArrayOperators[Velocity], exponent: Literal[2]
    ) -> UncertainArray[VelocitySquared]: ...
    @overload
    def __pow__(
        self: _UncertainArrayOperators[Voltage], exponent: Literal[2]
    ) -> UncertainArray[VoltageSquared]: ...
    def __pow__(self, exponent: Any) -> Any:
        return self._operate("__pow__", exponent)

    @overload  # type: ignore[performance-limit, unused-ignore]
    def __rmul__(
        self: _UncertainArrayOperators[AbsorbedDose],
        other: QuantityArray[Proportion] | Uncertain[Proportion] | Proportion,
    ) -> UncertainArray[AbsorbedDose]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[AbsorbedDoseRate],
        other: QuantityArray[Proportion] | Uncertain[Proportion] | Proportion,
    ) -> UncertainArray[AbsorbedDoseRate]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[AbsorbedDoseRate],
        other: QuantityArray[Time] | Uncertain[Time] | Time,
    ) -> UncertainArray[AbsorbedDose]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Acceleration],
        other: QuantityArray[DynamicViscosity]
        | Uncertain[DynamicViscosity]
        | DynamicViscosity,
    ) -> UncertainArray[HeatFlux]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Acceleration],
        other: QuantityArray[FirstMomentOfMass]
        | Uncertain[FirstMomentOfMass]
        | FirstMomentOfMass,
    ) -> UncertainArray[Energy]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Acceleration],
        other: QuantityArray[Frequency] | Uncertain[Frequency] | Frequency,
    ) -> UncertainArray[Jerk]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Acceleration],
        other: QuantityArray[Impulse]
        | QuantityArray[Momentum]
        | Uncertain[Impulse]
        | Impulse
        | Uncertain[Momentum]
        | Momentum,
    ) -> UncertainArray[Power]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Acceleration],
        other: QuantityArray[Length] | Uncertain[Length] | Length,
    ) -> UncertainArray[SpecificEnergy]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Acceleration],
        other: QuantityArray[Mass] | Uncertain[Mass] | Mass,
    ) -> UncertainArray[Force]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Acceleration],
        other: QuantityArray[Proportion] | Uncertain[Proportion] | Proportion,
    ) -> UncertainArray[Acceleration]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Acceleration],
        other: QuantityArray[Time] | Uncertain[Time] | Time,
    ) -> UncertainArray[Velocity]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Acceleration],
        other: QuantityArray[TimeSquared] | Uncertain[TimeSquared] | TimeSquared,
    ) -> UncertainArray[Length]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Acceleration],
        other: QuantityArray[Velocity] | Uncertain[Velocity] | Velocity,
    ) -> UncertainArray[SpecificPower]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Activity],
        other: QuantityArray[Proportion] | Uncertain[Proportion] | Proportion,
    ) -> UncertainArray[Activity]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[ActivityConcentration],
        other: QuantityArray[Length] | Uncertain[Length] | Length,
    ) -> UncertainArray[SurfaceActivity]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[ActivityConcentration],
        other: QuantityArray[Proportion] | Uncertain[Proportion] | Proportion,
    ) -> UncertainArray[ActivityConcentration]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[ActivityConcentration],
        other: QuantityArray[Volume] | Uncertain[Volume] | Volume,
    ) -> UncertainArray[Activity]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[AmountOfSubstance],
        other: QuantityArray[Frequency] | Uncertain[Frequency] | Frequency,
    ) -> UncertainArray[MolarFlowRate]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[AmountOfSubstance],
        other: QuantityArray[MolarCharge] | Uncertain[MolarCharge] | MolarCharge,
    ) -> UncertainArray[Charge]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[AmountOfSubstance],
        other: QuantityArray[MolarEnergy] | Uncertain[MolarEnergy] | MolarEnergy,
    ) -> UncertainArray[Energy]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[AmountOfSubstance],
        other: QuantityArray[MolarEntropy] | Uncertain[MolarEntropy] | MolarEntropy,
    ) -> UncertainArray[Entropy]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[AmountOfSubstance],
        other: QuantityArray[MolarHeatCapacity]
        | Uncertain[MolarHeatCapacity]
        | MolarHeatCapacity,
    ) -> UncertainArray[HeatCapacity]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[AmountOfSubstance],
        other: QuantityArray[MolarMass] | Uncertain[MolarMass] | MolarMass,
    ) -> UncertainArray[Mass]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[AmountOfSubstance],
        other: QuantityArray[MolarVolume] | Uncertain[MolarVolume] | MolarVolume,
    ) -> UncertainArray[Volume]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[AmountOfSubstance],
        other: QuantityArray[Proportion] | Uncertain[Proportion] | Proportion,
    ) -> UncertainArray[AmountOfSubstance]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[AngularAcceleration],
        other: QuantityArray[AngularDisplacement]
        | Uncertain[AngularDisplacement]
        | AngularDisplacement,
    ) -> UncertainArray[AngularVelocitySquared]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[AngularAcceleration],
        other: QuantityArray[AngularMomentum]
        | Uncertain[AngularMomentum]
        | AngularMomentum,
    ) -> UncertainArray[Power]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[AngularAcceleration],
        other: QuantityArray[Frequency] | Uncertain[Frequency] | Frequency,
    ) -> UncertainArray[AngularJerk]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[AngularAcceleration],
        other: QuantityArray[Length] | Uncertain[Length] | Length,
    ) -> UncertainArray[Acceleration]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[AngularAcceleration],
        other: QuantityArray[MomentOfInertia]
        | Uncertain[MomentOfInertia]
        | MomentOfInertia,
    ) -> UncertainArray[Torque]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[AngularAcceleration],
        other: QuantityArray[Proportion] | Uncertain[Proportion] | Proportion,
    ) -> UncertainArray[AngularAcceleration]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[AngularAcceleration],
        other: QuantityArray[Time] | Uncertain[Time] | Time,
    ) -> UncertainArray[AngularVelocity]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[AngularAcceleration],
        other: QuantityArray[TimeSquared] | Uncertain[TimeSquared] | TimeSquared,
    ) -> UncertainArray[AngularDisplacement]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[AngularDisplacement],
        other: QuantityArray[AngularAcceleration]
        | Uncertain[AngularAcceleration]
        | AngularAcceleration,
    ) -> UncertainArray[AngularVelocitySquared]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[AngularDisplacement],
        other: QuantityArray[Frequency] | Uncertain[Frequency] | Frequency,
    ) -> UncertainArray[AngularVelocity]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[AngularDisplacement],
        other: QuantityArray[Length] | Uncertain[Length] | Length,
    ) -> UncertainArray[Length]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[AngularDisplacement],
        other: QuantityArray[Proportion] | Uncertain[Proportion] | Proportion,
    ) -> UncertainArray[AngularDisplacement]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[AngularDisplacement],
        other: QuantityArray[Torque] | Uncertain[Torque] | Torque,
    ) -> UncertainArray[Energy]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[AngularJerk],
        other: QuantityArray[Length] | Uncertain[Length] | Length,
    ) -> UncertainArray[Jerk]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[AngularJerk],
        other: QuantityArray[Proportion] | Uncertain[Proportion] | Proportion,
    ) -> UncertainArray[AngularJerk]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[AngularJerk],
        other: QuantityArray[Time] | Uncertain[Time] | Time,
    ) -> UncertainArray[AngularAcceleration]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[AngularJerk],
        other: QuantityArray[TimeCubed] | Uncertain[TimeCubed] | TimeCubed,
    ) -> UncertainArray[AngularDisplacement]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[AngularJerk],
        other: QuantityArray[TimeSquared] | Uncertain[TimeSquared] | TimeSquared,
    ) -> UncertainArray[AngularVelocity]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[AngularMomentum],
        other: QuantityArray[AngularAcceleration]
        | Uncertain[AngularAcceleration]
        | AngularAcceleration,
    ) -> UncertainArray[Power]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[AngularMomentum],
        other: QuantityArray[AngularVelocity]
        | Uncertain[AngularVelocity]
        | AngularVelocity,
    ) -> UncertainArray[Energy]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[AngularMomentum],
        other: QuantityArray[Frequency] | Uncertain[Frequency] | Frequency,
    ) -> UncertainArray[Torque]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[AngularMomentum],
        other: QuantityArray[Proportion] | Uncertain[Proportion] | Proportion,
    ) -> UncertainArray[AngularMomentum]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[AngularVelocity],
        other: QuantityArray[AngularMomentum]
        | Uncertain[AngularMomentum]
        | AngularMomentum,
    ) -> UncertainArray[Energy]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[AngularVelocity],
        other: QuantityArray[AngularVelocity]
        | Uncertain[AngularVelocity]
        | AngularVelocity,
    ) -> UncertainArray[AngularVelocitySquared]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[AngularVelocity],
        other: QuantityArray[FirstMomentOfMass]
        | Uncertain[FirstMomentOfMass]
        | FirstMomentOfMass,
    ) -> UncertainArray[Momentum]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[AngularVelocity],
        other: QuantityArray[Frequency] | Uncertain[Frequency] | Frequency,
    ) -> UncertainArray[AngularAcceleration]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[AngularVelocity],
        other: QuantityArray[Length] | Uncertain[Length] | Length,
    ) -> UncertainArray[Velocity]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[AngularVelocity],
        other: QuantityArray[MomentOfInertia]
        | Uncertain[MomentOfInertia]
        | MomentOfInertia,
    ) -> UncertainArray[AngularMomentum]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[AngularVelocity],
        other: QuantityArray[Momentum] | Uncertain[Momentum] | Momentum,
    ) -> UncertainArray[Force]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[AngularVelocity],
        other: QuantityArray[Proportion] | Uncertain[Proportion] | Proportion,
    ) -> UncertainArray[AngularVelocity]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[AngularVelocity],
        other: QuantityArray[Time] | Uncertain[Time] | Time,
    ) -> UncertainArray[AngularDisplacement]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[AngularVelocity],
        other: QuantityArray[Torque] | Uncertain[Torque] | Torque,
    ) -> UncertainArray[Power]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[AngularVelocity],
        other: QuantityArray[Velocity] | Uncertain[Velocity] | Velocity,
    ) -> UncertainArray[Acceleration]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[AngularVelocitySquared],
        other: QuantityArray[Length] | Uncertain[Length] | Length,
    ) -> UncertainArray[Acceleration]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[AngularVelocitySquared],
        other: QuantityArray[MomentOfInertia]
        | Uncertain[MomentOfInertia]
        | MomentOfInertia,
    ) -> UncertainArray[Energy]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[AngularVelocitySquared],
        other: QuantityArray[Proportion] | Uncertain[Proportion] | Proportion,
    ) -> UncertainArray[AngularVelocitySquared]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[ApparentPower],
        other: QuantityArray[Proportion] | Uncertain[Proportion] | Proportion,
    ) -> UncertainArray[ApparentPower]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Area],
        other: QuantityArray[CurrentDensity]
        | Uncertain[CurrentDensity]
        | CurrentDensity,
    ) -> UncertainArray[Current]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Area],
        other: QuantityArray[ElectricFieldStrengthSquared]
        | Uncertain[ElectricFieldStrengthSquared]
        | ElectricFieldStrengthSquared,
    ) -> UncertainArray[VoltageSquared]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Area],
        other: QuantityArray[ElectricFluxDensity]
        | QuantityArray[SurfaceChargeDensity]
        | Uncertain[ElectricFluxDensity]
        | ElectricFluxDensity
        | Uncertain[SurfaceChargeDensity]
        | SurfaceChargeDensity,
    ) -> UncertainArray[Charge]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Area],
        other: QuantityArray[EnergyDensity]
        | QuantityArray[Pressure]
        | Uncertain[EnergyDensity]
        | EnergyDensity
        | Uncertain[Pressure]
        | Pressure,
    ) -> UncertainArray[Force]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Area],
        other: QuantityArray[Fluence]
        | QuantityArray[SurfaceTension]
        | Uncertain[Fluence]
        | Fluence
        | Uncertain[SurfaceTension]
        | SurfaceTension,
    ) -> UncertainArray[Energy]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Area],
        other: QuantityArray[Frequency] | Uncertain[Frequency] | Frequency,
    ) -> UncertainArray[KinematicViscosity]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Area],
        other: QuantityArray[HeatFlux] | Uncertain[HeatFlux] | HeatFlux,
    ) -> UncertainArray[Power]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Area],
        other: QuantityArray[Illuminance] | Uncertain[Illuminance] | Illuminance,
    ) -> UncertainArray[LuminousFlux]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Area],
        other: QuantityArray[Length] | Uncertain[Length] | Length,
    ) -> UncertainArray[Volume]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Area],
        other: QuantityArray[Luminance] | Uncertain[Luminance] | Luminance,
    ) -> UncertainArray[LuminousIntensity]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Area],
        other: QuantityArray[LuminousExposure]
        | Uncertain[LuminousExposure]
        | LuminousExposure,
    ) -> UncertainArray[LuminousEnergy]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Area],
        other: QuantityArray[MagneticFluxDensity]
        | Uncertain[MagneticFluxDensity]
        | MagneticFluxDensity,
    ) -> UncertainArray[MagneticFlux]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Area],
        other: QuantityArray[Mass] | Uncertain[Mass] | Mass,
    ) -> UncertainArray[MomentOfInertia]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Area],
        other: QuantityArray[Proportion] | Uncertain[Proportion] | Proportion,
    ) -> UncertainArray[Area]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Area],
        other: QuantityArray[ResistancePerLength]
        | Uncertain[ResistancePerLength]
        | ResistancePerLength,
    ) -> UncertainArray[ElectricalResistivity]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Area],
        other: QuantityArray[SurfaceActivity]
        | Uncertain[SurfaceActivity]
        | SurfaceActivity,
    ) -> UncertainArray[Activity]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Area],
        other: QuantityArray[TemperatureGradient]
        | Uncertain[TemperatureGradient]
        | TemperatureGradient,
    ) -> UncertainArray[LengthTemperature]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Area],
        other: QuantityArray[Velocity] | Uncertain[Velocity] | Velocity,
    ) -> UncertainArray[VolumetricFlowRate]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Area],
        other: QuantityArray[VolumeChargeDensity]
        | Uncertain[VolumeChargeDensity]
        | VolumeChargeDensity,
    ) -> UncertainArray[LinearChargeDensity]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[BaudRate],
        other: QuantityArray[Proportion] | Uncertain[Proportion] | Proportion,
    ) -> UncertainArray[BaudRate]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Capacitance],
        other: QuantityArray[ElectricFieldStrength]
        | Uncertain[ElectricFieldStrength]
        | ElectricFieldStrength,
    ) -> UncertainArray[LinearChargeDensity]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Capacitance],
        other: QuantityArray[ElectricFieldStrengthSquared]
        | Uncertain[ElectricFieldStrengthSquared]
        | ElectricFieldStrengthSquared,
    ) -> UncertainArray[SurfaceTension]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Capacitance],
        other: QuantityArray[Frequency] | Uncertain[Frequency] | Frequency,
    ) -> UncertainArray[Conductance]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Capacitance],
        other: QuantityArray[Inductance] | Uncertain[Inductance] | Inductance,
    ) -> UncertainArray[TimeSquared]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Capacitance],
        other: QuantityArray[Proportion] | Uncertain[Proportion] | Proportion,
    ) -> UncertainArray[Capacitance]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Capacitance],
        other: QuantityArray[Resistance] | Uncertain[Resistance] | Resistance,
    ) -> UncertainArray[Time]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Capacitance],
        other: QuantityArray[Voltage] | Uncertain[Voltage] | Voltage,
    ) -> UncertainArray[Charge]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Capacitance],
        other: QuantityArray[VoltageSquared]
        | Uncertain[VoltageSquared]
        | VoltageSquared,
    ) -> UncertainArray[Energy]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[CatalyticActivity],
        other: QuantityArray[Proportion] | Uncertain[Proportion] | Proportion,
    ) -> UncertainArray[CatalyticActivity]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Charge],
        other: QuantityArray[ElectricFieldStrength]
        | Uncertain[ElectricFieldStrength]
        | ElectricFieldStrength,
    ) -> UncertainArray[Force]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Charge],
        other: QuantityArray[EntitiesPerAmount]
        | Uncertain[EntitiesPerAmount]
        | EntitiesPerAmount,
    ) -> UncertainArray[MolarCharge]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Charge],
        other: QuantityArray[Frequency] | Uncertain[Frequency] | Frequency,
    ) -> UncertainArray[Current]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Charge],
        other: QuantityArray[MagneticFluxDensity]
        | Uncertain[MagneticFluxDensity]
        | MagneticFluxDensity,
    ) -> UncertainArray[MassFlowRate]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Charge],
        other: QuantityArray[Proportion] | Uncertain[Proportion] | Proportion,
    ) -> UncertainArray[Charge]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Charge],
        other: QuantityArray[Resistance] | Uncertain[Resistance] | Resistance,
    ) -> UncertainArray[MagneticFlux]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Charge],
        other: QuantityArray[SpecificActivity]
        | Uncertain[SpecificActivity]
        | SpecificActivity,
    ) -> UncertainArray[SpecificCurrent]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Charge],
        other: QuantityArray[SurfaceActivity]
        | Uncertain[SurfaceActivity]
        | SurfaceActivity,
    ) -> UncertainArray[CurrentDensity]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Charge],
        other: QuantityArray[Voltage] | Uncertain[Voltage] | Voltage,
    ) -> UncertainArray[Energy]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Conductance],
        other: QuantityArray[ElectricFieldStrength]
        | Uncertain[ElectricFieldStrength]
        | ElectricFieldStrength,
    ) -> UncertainArray[MagneticFieldStrength]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Conductance],
        other: QuantityArray[ElectricFieldStrengthSquared]
        | Uncertain[ElectricFieldStrengthSquared]
        | ElectricFieldStrengthSquared,
    ) -> UncertainArray[HeatFlux]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Conductance],
        other: QuantityArray[ElectricalResistivity]
        | Uncertain[ElectricalResistivity]
        | ElectricalResistivity,
    ) -> UncertainArray[Length]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Conductance],
        other: QuantityArray[Inductance] | Uncertain[Inductance] | Inductance,
    ) -> UncertainArray[Time]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Conductance],
        other: QuantityArray[MagneticFlux] | Uncertain[MagneticFlux] | MagneticFlux,
    ) -> UncertainArray[Charge]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Conductance],
        other: QuantityArray[MagneticFluxDensity]
        | Uncertain[MagneticFluxDensity]
        | MagneticFluxDensity,
    ) -> UncertainArray[SurfaceChargeDensity]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Conductance],
        other: QuantityArray[Power] | Uncertain[Power] | Power,
    ) -> UncertainArray[CurrentSquared]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Conductance],
        other: QuantityArray[Proportion] | Uncertain[Proportion] | Proportion,
    ) -> UncertainArray[Conductance]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Conductance],
        other: QuantityArray[Time] | Uncertain[Time] | Time,
    ) -> UncertainArray[Capacitance]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Conductance],
        other: QuantityArray[Voltage] | Uncertain[Voltage] | Voltage,
    ) -> UncertainArray[Current]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Conductance],
        other: QuantityArray[VoltageSquared]
        | Uncertain[VoltageSquared]
        | VoltageSquared,
    ) -> UncertainArray[Power]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Current],
        other: QuantityArray[Current] | Uncertain[Current] | Current,
    ) -> UncertainArray[CurrentSquared]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Current],
        other: QuantityArray[Inductance] | Uncertain[Inductance] | Inductance,
    ) -> UncertainArray[MagneticFlux]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Current],
        other: QuantityArray[MagneticFlux] | Uncertain[MagneticFlux] | MagneticFlux,
    ) -> UncertainArray[Energy]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Current],
        other: QuantityArray[MagneticFluxDensity]
        | Uncertain[MagneticFluxDensity]
        | MagneticFluxDensity,
    ) -> UncertainArray[SurfaceTension]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Current],
        other: QuantityArray[Proportion] | Uncertain[Proportion] | Proportion,
    ) -> UncertainArray[Current]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Current],
        other: QuantityArray[Resistance] | Uncertain[Resistance] | Resistance,
    ) -> UncertainArray[Voltage]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Current],
        other: QuantityArray[ResistancePerLength]
        | Uncertain[ResistancePerLength]
        | ResistancePerLength,
    ) -> UncertainArray[ElectricFieldStrength]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Current],
        other: QuantityArray[Time] | Uncertain[Time] | Time,
    ) -> UncertainArray[Charge]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Current],
        other: QuantityArray[Voltage] | Uncertain[Voltage] | Voltage,
    ) -> UncertainArray[Power]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[CurrentDensity],
        other: QuantityArray[Area] | Uncertain[Area] | Area,
    ) -> UncertainArray[Current]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[CurrentDensity],
        other: QuantityArray[ElectricalResistivity]
        | Uncertain[ElectricalResistivity]
        | ElectricalResistivity,
    ) -> UncertainArray[ElectricFieldStrength]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[CurrentDensity],
        other: QuantityArray[Inductance] | Uncertain[Inductance] | Inductance,
    ) -> UncertainArray[MagneticFluxDensity]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[CurrentDensity],
        other: QuantityArray[Length] | Uncertain[Length] | Length,
    ) -> UncertainArray[MagneticFieldStrength]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[CurrentDensity],
        other: QuantityArray[MagneticFlux] | Uncertain[MagneticFlux] | MagneticFlux,
    ) -> UncertainArray[SurfaceTension]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[CurrentDensity],
        other: QuantityArray[Proportion] | Uncertain[Proportion] | Proportion,
    ) -> UncertainArray[CurrentDensity]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[CurrentDensity],
        other: QuantityArray[Time] | Uncertain[Time] | Time,
    ) -> UncertainArray[SurfaceChargeDensity]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[CurrentDensity],
        other: QuantityArray[Voltage] | Uncertain[Voltage] | Voltage,
    ) -> UncertainArray[HeatFlux]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[CurrentSquared],
        other: QuantityArray[Inductance] | Uncertain[Inductance] | Inductance,
    ) -> UncertainArray[Energy]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[CurrentSquared],
        other: QuantityArray[Permeability] | Uncertain[Permeability] | Permeability,
    ) -> UncertainArray[Force]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[CurrentSquared],
        other: QuantityArray[Proportion] | Uncertain[Proportion] | Proportion,
    ) -> UncertainArray[CurrentSquared]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[CurrentSquared],
        other: QuantityArray[Resistance] | Uncertain[Resistance] | Resistance,
    ) -> UncertainArray[Power]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Data],
        other: QuantityArray[Frequency] | Uncertain[Frequency] | Frequency,
    ) -> UncertainArray[DataRate]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Data],
        other: QuantityArray[Proportion] | Uncertain[Proportion] | Proportion,
    ) -> UncertainArray[Data]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[DataRate],
        other: QuantityArray[Proportion] | Uncertain[Proportion] | Proportion,
    ) -> UncertainArray[DataRate]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[DataRate],
        other: QuantityArray[Time] | Uncertain[Time] | Time,
    ) -> UncertainArray[Data]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Density],
        other: QuantityArray[KinematicViscosity]
        | Uncertain[KinematicViscosity]
        | KinematicViscosity,
    ) -> UncertainArray[DynamicViscosity]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Density],
        other: QuantityArray[Molality] | Uncertain[Molality] | Molality,
    ) -> UncertainArray[MolarConcentration]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Density],
        other: QuantityArray[MolarVolume] | Uncertain[MolarVolume] | MolarVolume,
    ) -> UncertainArray[MolarMass]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Density],
        other: QuantityArray[Proportion] | Uncertain[Proportion] | Proportion,
    ) -> UncertainArray[Density]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Density],
        other: QuantityArray[SpecificActivity]
        | Uncertain[SpecificActivity]
        | SpecificActivity,
    ) -> UncertainArray[ActivityConcentration]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Density],
        other: QuantityArray[SpecificCharge]
        | Uncertain[SpecificCharge]
        | SpecificCharge,
    ) -> UncertainArray[VolumeChargeDensity]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Density],
        other: QuantityArray[SpecificEnergy]
        | Uncertain[SpecificEnergy]
        | SpecificEnergy,
    ) -> UncertainArray[EnergyDensity]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Density],
        other: QuantityArray[VelocitySquared]
        | Uncertain[VelocitySquared]
        | VelocitySquared,
    ) -> UncertainArray[Pressure]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Density],
        other: QuantityArray[Volume] | Uncertain[Volume] | Volume,
    ) -> UncertainArray[Mass]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Density],
        other: QuantityArray[VolumetricFlowRate]
        | Uncertain[VolumetricFlowRate]
        | VolumetricFlowRate,
    ) -> UncertainArray[MassFlowRate]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[DynamicViscosity],
        other: QuantityArray[Acceleration] | Uncertain[Acceleration] | Acceleration,
    ) -> UncertainArray[HeatFlux]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[DynamicViscosity],
        other: QuantityArray[Frequency] | Uncertain[Frequency] | Frequency,
    ) -> UncertainArray[Stress]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[DynamicViscosity],
        other: QuantityArray[KinematicViscosity]
        | Uncertain[KinematicViscosity]
        | KinematicViscosity,
    ) -> UncertainArray[Force]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[DynamicViscosity],
        other: QuantityArray[Length] | Uncertain[Length] | Length,
    ) -> UncertainArray[MassFlowRate]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[DynamicViscosity],
        other: QuantityArray[Proportion] | Uncertain[Proportion] | Proportion,
    ) -> UncertainArray[DynamicViscosity]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[DynamicViscosity],
        other: QuantityArray[SpecificCharge]
        | Uncertain[SpecificCharge]
        | SpecificCharge,
    ) -> UncertainArray[MagneticFieldStrength]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[DynamicViscosity],
        other: QuantityArray[SpecificHeatCapacity]
        | Uncertain[SpecificHeatCapacity]
        | SpecificHeatCapacity,
    ) -> UncertainArray[ThermalConductivity]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[DynamicViscosity],
        other: QuantityArray[Velocity] | Uncertain[Velocity] | Velocity,
    ) -> UncertainArray[SurfaceTension]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[DynamicViscosity],
        other: QuantityArray[VolumetricFlowRate]
        | Uncertain[VolumetricFlowRate]
        | VolumetricFlowRate,
    ) -> UncertainArray[Energy]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[ElectricFieldStrength],
        other: QuantityArray[Capacitance] | Uncertain[Capacitance] | Capacitance,
    ) -> UncertainArray[LinearChargeDensity]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[ElectricFieldStrength],
        other: QuantityArray[Charge] | Uncertain[Charge] | Charge,
    ) -> UncertainArray[Force]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[ElectricFieldStrength],
        other: QuantityArray[Conductance] | Uncertain[Conductance] | Conductance,
    ) -> UncertainArray[MagneticFieldStrength]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[ElectricFieldStrength],
        other: QuantityArray[ElectricFieldStrength]
        | Uncertain[ElectricFieldStrength]
        | ElectricFieldStrength,
    ) -> UncertainArray[ElectricFieldStrengthSquared]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[ElectricFieldStrength],
        other: QuantityArray[ElectricFluxDensity]
        | Uncertain[ElectricFluxDensity]
        | ElectricFluxDensity,
    ) -> UncertainArray[EnergyDensity]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[ElectricFieldStrength],
        other: QuantityArray[ElectricalConductivity]
        | Uncertain[ElectricalConductivity]
        | ElectricalConductivity,
    ) -> UncertainArray[CurrentDensity]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[ElectricFieldStrength],
        other: QuantityArray[Length] | Uncertain[Length] | Length,
    ) -> UncertainArray[Voltage]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[ElectricFieldStrength],
        other: QuantityArray[LinearChargeDensity]
        | Uncertain[LinearChargeDensity]
        | LinearChargeDensity,
    ) -> UncertainArray[SurfaceTension]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[ElectricFieldStrength],
        other: QuantityArray[MagneticFieldStrength]
        | Uncertain[MagneticFieldStrength]
        | MagneticFieldStrength,
    ) -> UncertainArray[HeatFlux]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[ElectricFieldStrength],
        other: QuantityArray[Permittivity] | Uncertain[Permittivity] | Permittivity,
    ) -> UncertainArray[ElectricFluxDensity]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[ElectricFieldStrength],
        other: QuantityArray[Proportion] | Uncertain[Proportion] | Proportion,
    ) -> UncertainArray[ElectricFieldStrength]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[ElectricFieldStrength],
        other: QuantityArray[SpecificCharge]
        | Uncertain[SpecificCharge]
        | SpecificCharge,
    ) -> UncertainArray[Acceleration]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[ElectricFieldStrength],
        other: QuantityArray[SpecificCurrent]
        | Uncertain[SpecificCurrent]
        | SpecificCurrent,
    ) -> UncertainArray[Jerk]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[ElectricFieldStrengthSquared],
        other: QuantityArray[Area] | Uncertain[Area] | Area,
    ) -> UncertainArray[VoltageSquared]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[ElectricFieldStrengthSquared],
        other: QuantityArray[Capacitance] | Uncertain[Capacitance] | Capacitance,
    ) -> UncertainArray[SurfaceTension]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[ElectricFieldStrengthSquared],
        other: QuantityArray[Conductance] | Uncertain[Conductance] | Conductance,
    ) -> UncertainArray[HeatFlux]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[ElectricFieldStrengthSquared],
        other: QuantityArray[Permittivity] | Uncertain[Permittivity] | Permittivity,
    ) -> UncertainArray[EnergyDensity]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[ElectricFieldStrengthSquared],
        other: QuantityArray[Proportion] | Uncertain[Proportion] | Proportion,
    ) -> UncertainArray[ElectricFieldStrengthSquared]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[ElectricFluxDensity],
        other: QuantityArray[Area] | Uncertain[Area] | Area,
    ) -> UncertainArray[Charge]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[ElectricFluxDensity],
        other: QuantityArray[ElectricFieldStrength]
        | Uncertain[ElectricFieldStrength]
        | ElectricFieldStrength,
    ) -> UncertainArray[EnergyDensity]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[ElectricFluxDensity],
        other: QuantityArray[Proportion] | Uncertain[Proportion] | Proportion,
    ) -> UncertainArray[ElectricFluxDensity]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[ElectricalConductivity],
        other: QuantityArray[ElectricFieldStrength]
        | Uncertain[ElectricFieldStrength]
        | ElectricFieldStrength,
    ) -> UncertainArray[CurrentDensity]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[ElectricalConductivity],
        other: QuantityArray[Length] | Uncertain[Length] | Length,
    ) -> UncertainArray[Conductance]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[ElectricalConductivity],
        other: QuantityArray[MagneticFlux] | Uncertain[MagneticFlux] | MagneticFlux,
    ) -> UncertainArray[LinearChargeDensity]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[ElectricalConductivity],
        other: QuantityArray[MagneticFluxDensity]
        | Uncertain[MagneticFluxDensity]
        | MagneticFluxDensity,
    ) -> UncertainArray[VolumeChargeDensity]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[ElectricalConductivity],
        other: QuantityArray[Proportion] | Uncertain[Proportion] | Proportion,
    ) -> UncertainArray[ElectricalConductivity]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[ElectricalConductivity],
        other: QuantityArray[Time] | Uncertain[Time] | Time,
    ) -> UncertainArray[Permittivity]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[ElectricalConductivity],
        other: QuantityArray[Voltage] | Uncertain[Voltage] | Voltage,
    ) -> UncertainArray[MagneticFieldStrength]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[ElectricalResistivity],
        other: QuantityArray[Conductance] | Uncertain[Conductance] | Conductance,
    ) -> UncertainArray[Length]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[ElectricalResistivity],
        other: QuantityArray[CurrentDensity]
        | Uncertain[CurrentDensity]
        | CurrentDensity,
    ) -> UncertainArray[ElectricFieldStrength]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[ElectricalResistivity],
        other: QuantityArray[LinearChargeDensity]
        | Uncertain[LinearChargeDensity]
        | LinearChargeDensity,
    ) -> UncertainArray[MagneticFlux]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[ElectricalResistivity],
        other: QuantityArray[MagneticFieldStrength]
        | Uncertain[MagneticFieldStrength]
        | MagneticFieldStrength,
    ) -> UncertainArray[Voltage]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[ElectricalResistivity],
        other: QuantityArray[Permittivity] | Uncertain[Permittivity] | Permittivity,
    ) -> UncertainArray[Time]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[ElectricalResistivity],
        other: QuantityArray[Proportion] | Uncertain[Proportion] | Proportion,
    ) -> UncertainArray[ElectricalResistivity]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[ElectricalResistivity],
        other: QuantityArray[VolumeChargeDensity]
        | Uncertain[VolumeChargeDensity]
        | VolumeChargeDensity,
    ) -> UncertainArray[MagneticFluxDensity]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Energy],
        other: QuantityArray[EntitiesPerAmount]
        | Uncertain[EntitiesPerAmount]
        | EntitiesPerAmount,
    ) -> UncertainArray[MolarEnergy]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Energy],
        other: QuantityArray[Frequency] | Uncertain[Frequency] | Frequency,
    ) -> UncertainArray[Power]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Energy],
        other: QuantityArray[LuminousEfficacy]
        | Uncertain[LuminousEfficacy]
        | LuminousEfficacy,
    ) -> UncertainArray[LuminousEnergy]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Energy],
        other: QuantityArray[Proportion] | Uncertain[Proportion] | Proportion,
    ) -> UncertainArray[Energy]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Energy],
        other: QuantityArray[ReciprocalTemperature]
        | Uncertain[ReciprocalTemperature]
        | ReciprocalTemperature,
    ) -> UncertainArray[HeatCapacity]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Energy],
        other: QuantityArray[SpecificActivity]
        | Uncertain[SpecificActivity]
        | SpecificActivity,
    ) -> UncertainArray[SpecificPower]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Energy],
        other: QuantityArray[SurfaceActivity]
        | Uncertain[SurfaceActivity]
        | SurfaceActivity,
    ) -> UncertainArray[HeatFlux]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[EnergyDensity],
        other: QuantityArray[Area] | Uncertain[Area] | Area,
    ) -> UncertainArray[Force]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[EnergyDensity],
        other: QuantityArray[Length] | Uncertain[Length] | Length,
    ) -> UncertainArray[SurfaceTension]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[EnergyDensity],
        other: QuantityArray[MolarVolume] | Uncertain[MolarVolume] | MolarVolume,
    ) -> UncertainArray[MolarEnergy]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[EnergyDensity],
        other: QuantityArray[Proportion] | Uncertain[Proportion] | Proportion,
    ) -> UncertainArray[EnergyDensity]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[EnergyDensity],
        other: QuantityArray[Time] | Uncertain[Time] | Time,
    ) -> UncertainArray[DynamicViscosity]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[EnergyDensity],
        other: QuantityArray[Velocity] | Uncertain[Velocity] | Velocity,
    ) -> UncertainArray[HeatFlux]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[EnergyDensity],
        other: QuantityArray[Volume] | Uncertain[Volume] | Volume,
    ) -> UncertainArray[Energy]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[EnergyDensity],
        other: QuantityArray[VolumetricFlowRate]
        | Uncertain[VolumetricFlowRate]
        | VolumetricFlowRate,
    ) -> UncertainArray[Power]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[EntitiesPerAmount],
        other: QuantityArray[Charge] | Uncertain[Charge] | Charge,
    ) -> UncertainArray[MolarCharge]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[EntitiesPerAmount],
        other: QuantityArray[Energy] | Uncertain[Energy] | Energy,
    ) -> UncertainArray[MolarEnergy]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[EntitiesPerAmount],
        other: QuantityArray[Entropy] | Uncertain[Entropy] | Entropy,
    ) -> UncertainArray[MolarEntropy]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[EntitiesPerAmount],
        other: QuantityArray[HeatCapacity] | Uncertain[HeatCapacity] | HeatCapacity,
    ) -> UncertainArray[MolarHeatCapacity]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[EntitiesPerAmount],
        other: QuantityArray[Mass] | Uncertain[Mass] | Mass,
    ) -> UncertainArray[MolarMass]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[EntitiesPerAmount],
        other: QuantityArray[MolarFlowRate] | Uncertain[MolarFlowRate] | MolarFlowRate,
    ) -> UncertainArray[Frequency]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[EntitiesPerAmount],
        other: QuantityArray[Proportion] | Uncertain[Proportion] | Proportion,
    ) -> UncertainArray[EntitiesPerAmount]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[EntitiesPerAmount],
        other: QuantityArray[Volume] | Uncertain[Volume] | Volume,
    ) -> UncertainArray[MolarVolume]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Entropy],
        other: QuantityArray[EntitiesPerAmount]
        | Uncertain[EntitiesPerAmount]
        | EntitiesPerAmount,
    ) -> UncertainArray[MolarEntropy]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Entropy],
        other: QuantityArray[Proportion] | Uncertain[Proportion] | Proportion,
    ) -> UncertainArray[Entropy]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[EquivalentDose],
        other: QuantityArray[Proportion] | Uncertain[Proportion] | Proportion,
    ) -> UncertainArray[EquivalentDose]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[EquivalentDoseRate],
        other: QuantityArray[Proportion] | Uncertain[Proportion] | Proportion,
    ) -> UncertainArray[EquivalentDoseRate]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[EquivalentDoseRate],
        other: QuantityArray[Time] | Uncertain[Time] | Time,
    ) -> UncertainArray[EquivalentDose]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Exposure],
        other: QuantityArray[Proportion] | Uncertain[Proportion] | Proportion,
    ) -> UncertainArray[Exposure]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[ExposureRate],
        other: QuantityArray[Proportion] | Uncertain[Proportion] | Proportion,
    ) -> UncertainArray[ExposureRate]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[ExposureRate],
        other: QuantityArray[Time] | Uncertain[Time] | Time,
    ) -> UncertainArray[Exposure]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[FirstMomentOfMass],
        other: QuantityArray[Acceleration] | Uncertain[Acceleration] | Acceleration,
    ) -> UncertainArray[Energy]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[FirstMomentOfMass],
        other: QuantityArray[AngularVelocity]
        | Uncertain[AngularVelocity]
        | AngularVelocity,
    ) -> UncertainArray[Momentum]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[FirstMomentOfMass],
        other: QuantityArray[Jerk] | Uncertain[Jerk] | Jerk,
    ) -> UncertainArray[Power]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[FirstMomentOfMass],
        other: QuantityArray[Length] | Uncertain[Length] | Length,
    ) -> UncertainArray[MomentOfInertia]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[FirstMomentOfMass],
        other: QuantityArray[Proportion] | Uncertain[Proportion] | Proportion,
    ) -> UncertainArray[FirstMomentOfMass]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[FirstMomentOfMass],
        other: QuantityArray[SpecificActivity]
        | Uncertain[SpecificActivity]
        | SpecificActivity,
    ) -> UncertainArray[Velocity]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[FirstMomentOfMass],
        other: QuantityArray[SurfaceActivity]
        | Uncertain[SurfaceActivity]
        | SurfaceActivity,
    ) -> UncertainArray[DynamicViscosity]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Fluence],
        other: QuantityArray[Area] | Uncertain[Area] | Area,
    ) -> UncertainArray[Energy]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Fluence],
        other: QuantityArray[Proportion] | Uncertain[Proportion] | Proportion,
    ) -> UncertainArray[Fluence]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Force],
        other: QuantityArray[Length] | Uncertain[Length] | Length,
    ) -> UncertainArray[Energy]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Force],
        other: QuantityArray[Proportion] | Uncertain[Proportion] | Proportion,
    ) -> UncertainArray[Force]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Force],
        other: QuantityArray[SpecificActivity]
        | Uncertain[SpecificActivity]
        | SpecificActivity,
    ) -> UncertainArray[Jerk]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Force],
        other: QuantityArray[Time] | Uncertain[Time] | Time,
    ) -> UncertainArray[Impulse]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Force],
        other: QuantityArray[TimeSquared] | Uncertain[TimeSquared] | TimeSquared,
    ) -> UncertainArray[FirstMomentOfMass]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Force],
        other: QuantityArray[Velocity] | Uncertain[Velocity] | Velocity,
    ) -> UncertainArray[Power]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Frequency],
        other: QuantityArray[Acceleration] | Uncertain[Acceleration] | Acceleration,
    ) -> UncertainArray[Jerk]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Frequency],
        other: QuantityArray[AmountOfSubstance]
        | Uncertain[AmountOfSubstance]
        | AmountOfSubstance,
    ) -> UncertainArray[MolarFlowRate]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Frequency],
        other: QuantityArray[AngularAcceleration]
        | Uncertain[AngularAcceleration]
        | AngularAcceleration,
    ) -> UncertainArray[AngularJerk]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Frequency],
        other: QuantityArray[AngularDisplacement]
        | Uncertain[AngularDisplacement]
        | AngularDisplacement,
    ) -> UncertainArray[AngularVelocity]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Frequency],
        other: QuantityArray[AngularMomentum]
        | Uncertain[AngularMomentum]
        | AngularMomentum,
    ) -> UncertainArray[Torque]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Frequency],
        other: QuantityArray[AngularVelocity]
        | Uncertain[AngularVelocity]
        | AngularVelocity,
    ) -> UncertainArray[AngularAcceleration]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Frequency],
        other: QuantityArray[Area] | Uncertain[Area] | Area,
    ) -> UncertainArray[KinematicViscosity]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Frequency],
        other: QuantityArray[Capacitance] | Uncertain[Capacitance] | Capacitance,
    ) -> UncertainArray[Conductance]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Frequency],
        other: QuantityArray[Charge] | Uncertain[Charge] | Charge,
    ) -> UncertainArray[Current]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Frequency],
        other: QuantityArray[Data] | Uncertain[Data] | Data,
    ) -> UncertainArray[DataRate]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Frequency],
        other: QuantityArray[DynamicViscosity]
        | Uncertain[DynamicViscosity]
        | DynamicViscosity,
    ) -> UncertainArray[Stress]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Frequency],
        other: QuantityArray[Energy] | Uncertain[Energy] | Energy,
    ) -> UncertainArray[Power]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Frequency],
        other: QuantityArray[HeatCapacity] | Uncertain[HeatCapacity] | HeatCapacity,
    ) -> UncertainArray[ThermalConductance]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Frequency],
        other: QuantityArray[Impulse]
        | QuantityArray[Momentum]
        | Uncertain[Impulse]
        | Impulse
        | Uncertain[Momentum]
        | Momentum,
    ) -> UncertainArray[Force]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Frequency],
        other: QuantityArray[Inductance] | Uncertain[Inductance] | Inductance,
    ) -> UncertainArray[Resistance]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Frequency],
        other: QuantityArray[Jerk] | Uncertain[Jerk] | Jerk,
    ) -> UncertainArray[Snap]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Frequency],
        other: QuantityArray[Length] | Uncertain[Length] | Length,
    ) -> UncertainArray[Velocity]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Frequency],
        other: QuantityArray[LinearChargeDensity]
        | Uncertain[LinearChargeDensity]
        | LinearChargeDensity,
    ) -> UncertainArray[MagneticFieldStrength]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Frequency],
        other: QuantityArray[LuminousEnergy]
        | Uncertain[LuminousEnergy]
        | LuminousEnergy,
    ) -> UncertainArray[LuminousFlux]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Frequency],
        other: QuantityArray[LuminousExposure]
        | Uncertain[LuminousExposure]
        | LuminousExposure,
    ) -> UncertainArray[Illuminance]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Frequency],
        other: QuantityArray[MagneticFlux] | Uncertain[MagneticFlux] | MagneticFlux,
    ) -> UncertainArray[Voltage]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Frequency],
        other: QuantityArray[Mass] | Uncertain[Mass] | Mass,
    ) -> UncertainArray[MassFlowRate]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Frequency],
        other: QuantityArray[MassFlowRate] | Uncertain[MassFlowRate] | MassFlowRate,
    ) -> UncertainArray[SurfaceTension]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Frequency],
        other: QuantityArray[Permeability] | Uncertain[Permeability] | Permeability,
    ) -> UncertainArray[ResistancePerLength]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Frequency],
        other: QuantityArray[Permittivity] | Uncertain[Permittivity] | Permittivity,
    ) -> UncertainArray[ElectricalConductivity]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Frequency],
        other: QuantityArray[Proportion] | Uncertain[Proportion] | Proportion,
    ) -> UncertainArray[Frequency]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Frequency],
        other: QuantityArray[SpecificCharge]
        | Uncertain[SpecificCharge]
        | SpecificCharge,
    ) -> UncertainArray[SpecificCurrent]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Frequency],
        other: QuantityArray[SpecificEnergy]
        | QuantityArray[VelocitySquared]
        | Uncertain[SpecificEnergy]
        | SpecificEnergy
        | Uncertain[VelocitySquared]
        | VelocitySquared,
    ) -> UncertainArray[SpecificPower]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Frequency],
        other: QuantityArray[SurfaceChargeDensity]
        | Uncertain[SurfaceChargeDensity]
        | SurfaceChargeDensity,
    ) -> UncertainArray[CurrentDensity]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Frequency],
        other: QuantityArray[SurfaceTension]
        | Uncertain[SurfaceTension]
        | SurfaceTension,
    ) -> UncertainArray[HeatFlux]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Frequency],
        other: QuantityArray[TemperatureDelta]
        | Uncertain[TemperatureDelta]
        | TemperatureDelta,
    ) -> UncertainArray[HeatingRate]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Frequency],
        other: QuantityArray[TimeCubed] | Uncertain[TimeCubed] | TimeCubed,
    ) -> UncertainArray[TimeSquared]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Frequency],
        other: QuantityArray[TimeFourthPower]
        | Uncertain[TimeFourthPower]
        | TimeFourthPower,
    ) -> UncertainArray[TimeCubed]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Frequency],
        other: QuantityArray[TimeSquared] | Uncertain[TimeSquared] | TimeSquared,
    ) -> UncertainArray[Time]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Frequency],
        other: QuantityArray[Velocity] | Uncertain[Velocity] | Velocity,
    ) -> UncertainArray[Acceleration]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Frequency],
        other: QuantityArray[Volume] | Uncertain[Volume] | Volume,
    ) -> UncertainArray[VolumetricFlowRate]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[HeatCapacity],
        other: QuantityArray[EntitiesPerAmount]
        | Uncertain[EntitiesPerAmount]
        | EntitiesPerAmount,
    ) -> UncertainArray[MolarHeatCapacity]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[HeatCapacity],
        other: QuantityArray[Frequency] | Uncertain[Frequency] | Frequency,
    ) -> UncertainArray[ThermalConductance]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[HeatCapacity],
        other: QuantityArray[HeatingRate] | Uncertain[HeatingRate] | HeatingRate,
    ) -> UncertainArray[Power]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[HeatCapacity],
        other: QuantityArray[Proportion] | Uncertain[Proportion] | Proportion,
    ) -> UncertainArray[HeatCapacity]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[HeatCapacity],
        other: QuantityArray[TemperatureDelta]
        | Uncertain[TemperatureDelta]
        | TemperatureDelta,
    ) -> UncertainArray[Energy]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[HeatCapacity],
        other: QuantityArray[TemperatureGradient]
        | Uncertain[TemperatureGradient]
        | TemperatureGradient,
    ) -> UncertainArray[Force]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[HeatCapacity],
        other: QuantityArray[ThermalResistance]
        | Uncertain[ThermalResistance]
        | ThermalResistance,
    ) -> UncertainArray[Time]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[HeatFlux],
        other: QuantityArray[Area] | Uncertain[Area] | Area,
    ) -> UncertainArray[Power]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[HeatFlux],
        other: QuantityArray[LuminousEfficacy]
        | Uncertain[LuminousEfficacy]
        | LuminousEfficacy,
    ) -> UncertainArray[Illuminance]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[HeatFlux],
        other: QuantityArray[Proportion] | Uncertain[Proportion] | Proportion,
    ) -> UncertainArray[HeatFlux]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[HeatFlux],
        other: QuantityArray[Resistance] | Uncertain[Resistance] | Resistance,
    ) -> UncertainArray[ElectricFieldStrengthSquared]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[HeatFlux],
        other: QuantityArray[Time] | Uncertain[Time] | Time,
    ) -> UncertainArray[Fluence]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[HeatFlux],
        other: QuantityArray[TimeCubed] | Uncertain[TimeCubed] | TimeCubed,
    ) -> UncertainArray[Mass]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[HeatFlux],
        other: QuantityArray[TimeSquared] | Uncertain[TimeSquared] | TimeSquared,
    ) -> UncertainArray[MassFlowRate]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[HeatingRate],
        other: QuantityArray[HeatCapacity] | Uncertain[HeatCapacity] | HeatCapacity,
    ) -> UncertainArray[Power]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[HeatingRate],
        other: QuantityArray[Proportion] | Uncertain[Proportion] | Proportion,
    ) -> UncertainArray[HeatingRate]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[HeatingRate],
        other: QuantityArray[ReciprocalTemperature]
        | Uncertain[ReciprocalTemperature]
        | ReciprocalTemperature,
    ) -> UncertainArray[Frequency]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[HeatingRate],
        other: QuantityArray[SpecificHeatCapacity]
        | Uncertain[SpecificHeatCapacity]
        | SpecificHeatCapacity,
    ) -> UncertainArray[SpecificPower]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[HeatingRate],
        other: QuantityArray[Time] | Uncertain[Time] | Time,
    ) -> UncertainArray[TemperatureDelta]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Illuminance],
        other: QuantityArray[Area] | Uncertain[Area] | Area,
    ) -> UncertainArray[LuminousFlux]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Illuminance],
        other: QuantityArray[Proportion] | Uncertain[Proportion] | Proportion,
    ) -> UncertainArray[Illuminance]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Illuminance],
        other: QuantityArray[Time] | Uncertain[Time] | Time,
    ) -> UncertainArray[LuminousExposure]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Impedance],
        other: QuantityArray[Proportion] | Uncertain[Proportion] | Proportion,
    ) -> UncertainArray[Impedance]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Impulse],
        other: QuantityArray[Acceleration] | Uncertain[Acceleration] | Acceleration,
    ) -> UncertainArray[Power]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Impulse],
        other: QuantityArray[Frequency] | Uncertain[Frequency] | Frequency,
    ) -> UncertainArray[Force]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Impulse],
        other: QuantityArray[Proportion] | Uncertain[Proportion] | Proportion,
    ) -> UncertainArray[Impulse]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Impulse],
        other: QuantityArray[SpecificActivity]
        | Uncertain[SpecificActivity]
        | SpecificActivity,
    ) -> UncertainArray[Acceleration]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Impulse],
        other: QuantityArray[Time] | Uncertain[Time] | Time,
    ) -> UncertainArray[FirstMomentOfMass]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Impulse],
        other: QuantityArray[Velocity] | Uncertain[Velocity] | Velocity,
    ) -> UncertainArray[Energy]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Inductance],
        other: QuantityArray[Capacitance] | Uncertain[Capacitance] | Capacitance,
    ) -> UncertainArray[TimeSquared]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Inductance],
        other: QuantityArray[Conductance] | Uncertain[Conductance] | Conductance,
    ) -> UncertainArray[Time]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Inductance],
        other: QuantityArray[Current] | Uncertain[Current] | Current,
    ) -> UncertainArray[MagneticFlux]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Inductance],
        other: QuantityArray[CurrentDensity]
        | Uncertain[CurrentDensity]
        | CurrentDensity,
    ) -> UncertainArray[MagneticFluxDensity]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Inductance],
        other: QuantityArray[CurrentSquared]
        | Uncertain[CurrentSquared]
        | CurrentSquared,
    ) -> UncertainArray[Energy]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Inductance],
        other: QuantityArray[Frequency] | Uncertain[Frequency] | Frequency,
    ) -> UncertainArray[Resistance]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Inductance],
        other: QuantityArray[Proportion] | Uncertain[Proportion] | Proportion,
    ) -> UncertainArray[Inductance]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Inductance],
        other: QuantityArray[Velocity] | Uncertain[Velocity] | Velocity,
    ) -> UncertainArray[ElectricalResistivity]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Jerk],
        other: QuantityArray[FirstMomentOfMass]
        | Uncertain[FirstMomentOfMass]
        | FirstMomentOfMass,
    ) -> UncertainArray[Power]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Jerk],
        other: QuantityArray[Frequency] | Uncertain[Frequency] | Frequency,
    ) -> UncertainArray[Snap]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Jerk],
        other: QuantityArray[Length] | Uncertain[Length] | Length,
    ) -> UncertainArray[SpecificPower]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Jerk],
        other: QuantityArray[Proportion] | Uncertain[Proportion] | Proportion,
    ) -> UncertainArray[Jerk]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Jerk],
        other: QuantityArray[Time] | Uncertain[Time] | Time,
    ) -> UncertainArray[Acceleration]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Jerk],
        other: QuantityArray[TimeCubed] | Uncertain[TimeCubed] | TimeCubed,
    ) -> UncertainArray[Length]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Jerk],
        other: QuantityArray[TimeSquared] | Uncertain[TimeSquared] | TimeSquared,
    ) -> UncertainArray[Velocity]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[KinematicViscosity],
        other: QuantityArray[Density] | Uncertain[Density] | Density,
    ) -> UncertainArray[DynamicViscosity]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[KinematicViscosity],
        other: QuantityArray[DynamicViscosity]
        | Uncertain[DynamicViscosity]
        | DynamicViscosity,
    ) -> UncertainArray[Force]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[KinematicViscosity],
        other: QuantityArray[Length] | Uncertain[Length] | Length,
    ) -> UncertainArray[VolumetricFlowRate]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[KinematicViscosity],
        other: QuantityArray[LuminousExposure]
        | Uncertain[LuminousExposure]
        | LuminousExposure,
    ) -> UncertainArray[LuminousFlux]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[KinematicViscosity],
        other: QuantityArray[MagneticFluxDensity]
        | Uncertain[MagneticFluxDensity]
        | MagneticFluxDensity,
    ) -> UncertainArray[Voltage]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[KinematicViscosity],
        other: QuantityArray[MassFlowRate] | Uncertain[MassFlowRate] | MassFlowRate,
    ) -> UncertainArray[Energy]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[KinematicViscosity],
        other: QuantityArray[Permeability] | Uncertain[Permeability] | Permeability,
    ) -> UncertainArray[ElectricalResistivity]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[KinematicViscosity],
        other: QuantityArray[Proportion] | Uncertain[Proportion] | Proportion,
    ) -> UncertainArray[KinematicViscosity]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[KinematicViscosity],
        other: QuantityArray[SurfaceChargeDensity]
        | Uncertain[SurfaceChargeDensity]
        | SurfaceChargeDensity,
    ) -> UncertainArray[Current]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[KinematicViscosity],
        other: QuantityArray[SurfaceTension]
        | Uncertain[SurfaceTension]
        | SurfaceTension,
    ) -> UncertainArray[Power]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[KinematicViscosity],
        other: QuantityArray[Time] | Uncertain[Time] | Time,
    ) -> UncertainArray[Area]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[KinematicViscosity],
        other: QuantityArray[VolumeChargeDensity]
        | Uncertain[VolumeChargeDensity]
        | VolumeChargeDensity,
    ) -> UncertainArray[MagneticFieldStrength]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Length],
        other: QuantityArray[Acceleration] | Uncertain[Acceleration] | Acceleration,
    ) -> UncertainArray[SpecificEnergy]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Length],
        other: QuantityArray[ActivityConcentration]
        | Uncertain[ActivityConcentration]
        | ActivityConcentration,
    ) -> UncertainArray[SurfaceActivity]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Length],
        other: QuantityArray[AngularAcceleration]
        | QuantityArray[AngularVelocitySquared]
        | Uncertain[AngularAcceleration]
        | AngularAcceleration
        | Uncertain[AngularVelocitySquared]
        | AngularVelocitySquared,
    ) -> UncertainArray[Acceleration]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Length],
        other: QuantityArray[AngularDisplacement]
        | QuantityArray[Proportion]
        | Uncertain[AngularDisplacement]
        | AngularDisplacement
        | Uncertain[Proportion]
        | Proportion,
    ) -> UncertainArray[Length]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Length],
        other: QuantityArray[AngularJerk] | Uncertain[AngularJerk] | AngularJerk,
    ) -> UncertainArray[Jerk]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Length],
        other: QuantityArray[AngularVelocity]
        | QuantityArray[Frequency]
        | Uncertain[AngularVelocity]
        | AngularVelocity
        | Uncertain[Frequency]
        | Frequency,
    ) -> UncertainArray[Velocity]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Length],
        other: QuantityArray[Area] | Uncertain[Area] | Area,
    ) -> UncertainArray[Volume]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Length],
        other: QuantityArray[CurrentDensity]
        | Uncertain[CurrentDensity]
        | CurrentDensity,
    ) -> UncertainArray[MagneticFieldStrength]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Length],
        other: QuantityArray[DynamicViscosity]
        | Uncertain[DynamicViscosity]
        | DynamicViscosity,
    ) -> UncertainArray[MassFlowRate]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Length],
        other: QuantityArray[ElectricFieldStrength]
        | Uncertain[ElectricFieldStrength]
        | ElectricFieldStrength,
    ) -> UncertainArray[Voltage]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Length],
        other: QuantityArray[ElectricalConductivity]
        | Uncertain[ElectricalConductivity]
        | ElectricalConductivity,
    ) -> UncertainArray[Conductance]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Length],
        other: QuantityArray[EnergyDensity]
        | QuantityArray[Pressure]
        | Uncertain[EnergyDensity]
        | EnergyDensity
        | Uncertain[Pressure]
        | Pressure,
    ) -> UncertainArray[SurfaceTension]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Length],
        other: QuantityArray[FirstMomentOfMass]
        | Uncertain[FirstMomentOfMass]
        | FirstMomentOfMass,
    ) -> UncertainArray[MomentOfInertia]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Length],
        other: QuantityArray[Force] | Uncertain[Force] | Force,
    ) -> UncertainArray[Energy]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Length],
        other: QuantityArray[Jerk] | Uncertain[Jerk] | Jerk,
    ) -> UncertainArray[SpecificPower]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Length],
        other: QuantityArray[KinematicViscosity]
        | Uncertain[KinematicViscosity]
        | KinematicViscosity,
    ) -> UncertainArray[VolumetricFlowRate]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Length],
        other: QuantityArray[Length] | Uncertain[Length] | Length,
    ) -> UncertainArray[Area]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Length],
        other: QuantityArray[LinearChargeDensity]
        | Uncertain[LinearChargeDensity]
        | LinearChargeDensity,
    ) -> UncertainArray[Charge]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Length],
        other: QuantityArray[MagneticFieldStrength]
        | Uncertain[MagneticFieldStrength]
        | MagneticFieldStrength,
    ) -> UncertainArray[Current]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Length],
        other: QuantityArray[Mass] | Uncertain[Mass] | Mass,
    ) -> UncertainArray[FirstMomentOfMass]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Length],
        other: QuantityArray[Permeability] | Uncertain[Permeability] | Permeability,
    ) -> UncertainArray[Inductance]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Length],
        other: QuantityArray[Permittivity] | Uncertain[Permittivity] | Permittivity,
    ) -> UncertainArray[Capacitance]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Length],
        other: QuantityArray[Resistance] | Uncertain[Resistance] | Resistance,
    ) -> UncertainArray[ElectricalResistivity]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Length],
        other: QuantityArray[ResistancePerLength]
        | Uncertain[ResistancePerLength]
        | ResistancePerLength,
    ) -> UncertainArray[Resistance]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Length],
        other: QuantityArray[SurfaceChargeDensity]
        | Uncertain[SurfaceChargeDensity]
        | SurfaceChargeDensity,
    ) -> UncertainArray[LinearChargeDensity]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Length],
        other: QuantityArray[SurfaceTension]
        | Uncertain[SurfaceTension]
        | SurfaceTension,
    ) -> UncertainArray[Force]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Length],
        other: QuantityArray[TemperatureDelta]
        | Uncertain[TemperatureDelta]
        | TemperatureDelta,
    ) -> UncertainArray[LengthTemperature]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Length],
        other: QuantityArray[TemperatureGradient]
        | Uncertain[TemperatureGradient]
        | TemperatureGradient,
    ) -> UncertainArray[TemperatureDelta]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Length],
        other: QuantityArray[ThermalConductivity]
        | Uncertain[ThermalConductivity]
        | ThermalConductivity,
    ) -> UncertainArray[ThermalConductance]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Length],
        other: QuantityArray[Velocity] | Uncertain[Velocity] | Velocity,
    ) -> UncertainArray[KinematicViscosity]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Length],
        other: QuantityArray[VolumeChargeDensity]
        | Uncertain[VolumeChargeDensity]
        | VolumeChargeDensity,
    ) -> UncertainArray[SurfaceChargeDensity]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[LengthTemperature],
        other: QuantityArray[Proportion] | Uncertain[Proportion] | Proportion,
    ) -> UncertainArray[LengthTemperature]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[LengthTemperature],
        other: QuantityArray[ReciprocalTemperature]
        | Uncertain[ReciprocalTemperature]
        | ReciprocalTemperature,
    ) -> UncertainArray[Length]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[LengthTemperature],
        other: QuantityArray[ThermalConductivity]
        | Uncertain[ThermalConductivity]
        | ThermalConductivity,
    ) -> UncertainArray[Power]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[LinearChargeDensity],
        other: QuantityArray[ElectricFieldStrength]
        | Uncertain[ElectricFieldStrength]
        | ElectricFieldStrength,
    ) -> UncertainArray[SurfaceTension]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[LinearChargeDensity],
        other: QuantityArray[ElectricalResistivity]
        | Uncertain[ElectricalResistivity]
        | ElectricalResistivity,
    ) -> UncertainArray[MagneticFlux]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[LinearChargeDensity],
        other: QuantityArray[Frequency] | Uncertain[Frequency] | Frequency,
    ) -> UncertainArray[MagneticFieldStrength]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[LinearChargeDensity],
        other: QuantityArray[Length] | Uncertain[Length] | Length,
    ) -> UncertainArray[Charge]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[LinearChargeDensity],
        other: QuantityArray[MagneticFluxDensity]
        | Uncertain[MagneticFluxDensity]
        | MagneticFluxDensity,
    ) -> UncertainArray[DynamicViscosity]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[LinearChargeDensity],
        other: QuantityArray[Proportion] | Uncertain[Proportion] | Proportion,
    ) -> UncertainArray[LinearChargeDensity]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[LinearChargeDensity],
        other: QuantityArray[ResistancePerLength]
        | Uncertain[ResistancePerLength]
        | ResistancePerLength,
    ) -> UncertainArray[MagneticFluxDensity]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[LinearChargeDensity],
        other: QuantityArray[Velocity] | Uncertain[Velocity] | Velocity,
    ) -> UncertainArray[Current]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[LinearChargeDensity],
        other: QuantityArray[Voltage] | Uncertain[Voltage] | Voltage,
    ) -> UncertainArray[Force]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Luminance],
        other: QuantityArray[Area] | Uncertain[Area] | Area,
    ) -> UncertainArray[LuminousIntensity]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Luminance],
        other: QuantityArray[Proportion] | Uncertain[Proportion] | Proportion,
    ) -> UncertainArray[Luminance]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Luminance],
        other: QuantityArray[SolidAngle] | Uncertain[SolidAngle] | SolidAngle,
    ) -> UncertainArray[Illuminance]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[LuminousEfficacy],
        other: QuantityArray[Energy] | Uncertain[Energy] | Energy,
    ) -> UncertainArray[LuminousEnergy]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[LuminousEfficacy],
        other: QuantityArray[HeatFlux] | Uncertain[HeatFlux] | HeatFlux,
    ) -> UncertainArray[Illuminance]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[LuminousEfficacy],
        other: QuantityArray[Power] | Uncertain[Power] | Power,
    ) -> UncertainArray[LuminousFlux]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[LuminousEfficacy],
        other: QuantityArray[Proportion] | Uncertain[Proportion] | Proportion,
    ) -> UncertainArray[LuminousEfficacy]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[LuminousEfficacy],
        other: QuantityArray[SurfaceTension]
        | Uncertain[SurfaceTension]
        | SurfaceTension,
    ) -> UncertainArray[LuminousExposure]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[LuminousEnergy],
        other: QuantityArray[Frequency] | Uncertain[Frequency] | Frequency,
    ) -> UncertainArray[LuminousFlux]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[LuminousEnergy],
        other: QuantityArray[Proportion] | Uncertain[Proportion] | Proportion,
    ) -> UncertainArray[LuminousEnergy]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[LuminousEnergy],
        other: QuantityArray[SurfaceActivity]
        | Uncertain[SurfaceActivity]
        | SurfaceActivity,
    ) -> UncertainArray[Illuminance]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[LuminousExposure],
        other: QuantityArray[Area] | Uncertain[Area] | Area,
    ) -> UncertainArray[LuminousEnergy]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[LuminousExposure],
        other: QuantityArray[Frequency] | Uncertain[Frequency] | Frequency,
    ) -> UncertainArray[Illuminance]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[LuminousExposure],
        other: QuantityArray[KinematicViscosity]
        | Uncertain[KinematicViscosity]
        | KinematicViscosity,
    ) -> UncertainArray[LuminousFlux]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[LuminousExposure],
        other: QuantityArray[Proportion] | Uncertain[Proportion] | Proportion,
    ) -> UncertainArray[LuminousExposure]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[LuminousFlux],
        other: QuantityArray[Proportion] | Uncertain[Proportion] | Proportion,
    ) -> UncertainArray[LuminousFlux]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[LuminousFlux],
        other: QuantityArray[Time] | Uncertain[Time] | Time,
    ) -> UncertainArray[LuminousEnergy]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[LuminousIntensity],
        other: QuantityArray[Proportion] | Uncertain[Proportion] | Proportion,
    ) -> UncertainArray[LuminousIntensity]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[LuminousIntensity],
        other: QuantityArray[SolidAngle] | Uncertain[SolidAngle] | SolidAngle,
    ) -> UncertainArray[LuminousFlux]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[MagneticFieldStrength],
        other: QuantityArray[ElectricFieldStrength]
        | Uncertain[ElectricFieldStrength]
        | ElectricFieldStrength,
    ) -> UncertainArray[HeatFlux]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[MagneticFieldStrength],
        other: QuantityArray[ElectricalResistivity]
        | Uncertain[ElectricalResistivity]
        | ElectricalResistivity,
    ) -> UncertainArray[Voltage]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[MagneticFieldStrength],
        other: QuantityArray[Length] | Uncertain[Length] | Length,
    ) -> UncertainArray[Current]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[MagneticFieldStrength],
        other: QuantityArray[MagneticFlux] | Uncertain[MagneticFlux] | MagneticFlux,
    ) -> UncertainArray[Force]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[MagneticFieldStrength],
        other: QuantityArray[MagneticFluxDensity]
        | Uncertain[MagneticFluxDensity]
        | MagneticFluxDensity,
    ) -> UncertainArray[EnergyDensity]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[MagneticFieldStrength],
        other: QuantityArray[Permeability] | Uncertain[Permeability] | Permeability,
    ) -> UncertainArray[MagneticFluxDensity]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[MagneticFieldStrength],
        other: QuantityArray[Proportion] | Uncertain[Proportion] | Proportion,
    ) -> UncertainArray[MagneticFieldStrength]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[MagneticFieldStrength],
        other: QuantityArray[Resistance] | Uncertain[Resistance] | Resistance,
    ) -> UncertainArray[ElectricFieldStrength]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[MagneticFieldStrength],
        other: QuantityArray[Time] | Uncertain[Time] | Time,
    ) -> UncertainArray[LinearChargeDensity]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[MagneticFlux],
        other: QuantityArray[Conductance] | Uncertain[Conductance] | Conductance,
    ) -> UncertainArray[Charge]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[MagneticFlux],
        other: QuantityArray[Current] | Uncertain[Current] | Current,
    ) -> UncertainArray[Energy]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[MagneticFlux],
        other: QuantityArray[CurrentDensity]
        | Uncertain[CurrentDensity]
        | CurrentDensity,
    ) -> UncertainArray[SurfaceTension]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[MagneticFlux],
        other: QuantityArray[ElectricalConductivity]
        | Uncertain[ElectricalConductivity]
        | ElectricalConductivity,
    ) -> UncertainArray[LinearChargeDensity]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[MagneticFlux],
        other: QuantityArray[Frequency] | Uncertain[Frequency] | Frequency,
    ) -> UncertainArray[Voltage]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[MagneticFlux],
        other: QuantityArray[MagneticFieldStrength]
        | Uncertain[MagneticFieldStrength]
        | MagneticFieldStrength,
    ) -> UncertainArray[Force]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[MagneticFlux],
        other: QuantityArray[Proportion] | Uncertain[Proportion] | Proportion,
    ) -> UncertainArray[MagneticFlux]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[MagneticFlux],
        other: QuantityArray[SpecificCharge]
        | Uncertain[SpecificCharge]
        | SpecificCharge,
    ) -> UncertainArray[KinematicViscosity]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[MagneticFlux],
        other: QuantityArray[SurfaceChargeDensity]
        | Uncertain[SurfaceChargeDensity]
        | SurfaceChargeDensity,
    ) -> UncertainArray[MassFlowRate]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[MagneticFlux],
        other: QuantityArray[VolumeChargeDensity]
        | Uncertain[VolumeChargeDensity]
        | VolumeChargeDensity,
    ) -> UncertainArray[DynamicViscosity]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[MagneticFluxDensity],
        other: QuantityArray[Area] | Uncertain[Area] | Area,
    ) -> UncertainArray[MagneticFlux]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[MagneticFluxDensity],
        other: QuantityArray[Charge] | Uncertain[Charge] | Charge,
    ) -> UncertainArray[MassFlowRate]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[MagneticFluxDensity],
        other: QuantityArray[Conductance] | Uncertain[Conductance] | Conductance,
    ) -> UncertainArray[SurfaceChargeDensity]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[MagneticFluxDensity],
        other: QuantityArray[Current] | Uncertain[Current] | Current,
    ) -> UncertainArray[SurfaceTension]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[MagneticFluxDensity],
        other: QuantityArray[ElectricalConductivity]
        | Uncertain[ElectricalConductivity]
        | ElectricalConductivity,
    ) -> UncertainArray[VolumeChargeDensity]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[MagneticFluxDensity],
        other: QuantityArray[KinematicViscosity]
        | Uncertain[KinematicViscosity]
        | KinematicViscosity,
    ) -> UncertainArray[Voltage]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[MagneticFluxDensity],
        other: QuantityArray[LinearChargeDensity]
        | Uncertain[LinearChargeDensity]
        | LinearChargeDensity,
    ) -> UncertainArray[DynamicViscosity]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[MagneticFluxDensity],
        other: QuantityArray[MagneticFieldStrength]
        | Uncertain[MagneticFieldStrength]
        | MagneticFieldStrength,
    ) -> UncertainArray[EnergyDensity]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[MagneticFluxDensity],
        other: QuantityArray[Proportion] | Uncertain[Proportion] | Proportion,
    ) -> UncertainArray[MagneticFluxDensity]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[MagneticFluxDensity],
        other: QuantityArray[SpecificCharge]
        | Uncertain[SpecificCharge]
        | SpecificCharge,
    ) -> UncertainArray[Frequency]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[MagneticFluxDensity],
        other: QuantityArray[Velocity] | Uncertain[Velocity] | Velocity,
    ) -> UncertainArray[ElectricFieldStrength]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Magnetization],
        other: QuantityArray[Proportion] | Uncertain[Proportion] | Proportion,
    ) -> UncertainArray[Magnetization]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Mass],
        other: QuantityArray[Acceleration] | Uncertain[Acceleration] | Acceleration,
    ) -> UncertainArray[Force]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Mass],
        other: QuantityArray[Area] | Uncertain[Area] | Area,
    ) -> UncertainArray[MomentOfInertia]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Mass],
        other: QuantityArray[EntitiesPerAmount]
        | Uncertain[EntitiesPerAmount]
        | EntitiesPerAmount,
    ) -> UncertainArray[MolarMass]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Mass],
        other: QuantityArray[Frequency] | Uncertain[Frequency] | Frequency,
    ) -> UncertainArray[MassFlowRate]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Mass],
        other: QuantityArray[Length] | Uncertain[Length] | Length,
    ) -> UncertainArray[FirstMomentOfMass]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Mass],
        other: QuantityArray[Molality] | Uncertain[Molality] | Molality,
    ) -> UncertainArray[AmountOfSubstance]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Mass],
        other: QuantityArray[Proportion] | Uncertain[Proportion] | Proportion,
    ) -> UncertainArray[Mass]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Mass],
        other: QuantityArray[SpecificActivity]
        | Uncertain[SpecificActivity]
        | SpecificActivity,
    ) -> UncertainArray[Activity]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Mass],
        other: QuantityArray[SpecificCharge]
        | Uncertain[SpecificCharge]
        | SpecificCharge,
    ) -> UncertainArray[Charge]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Mass],
        other: QuantityArray[SpecificCurrent]
        | Uncertain[SpecificCurrent]
        | SpecificCurrent,
    ) -> UncertainArray[Current]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Mass],
        other: QuantityArray[SpecificEnergy]
        | QuantityArray[VelocitySquared]
        | Uncertain[SpecificEnergy]
        | SpecificEnergy
        | Uncertain[VelocitySquared]
        | VelocitySquared,
    ) -> UncertainArray[Energy]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Mass],
        other: QuantityArray[SpecificEntropy]
        | Uncertain[SpecificEntropy]
        | SpecificEntropy,
    ) -> UncertainArray[Entropy]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Mass],
        other: QuantityArray[SpecificHeatCapacity]
        | Uncertain[SpecificHeatCapacity]
        | SpecificHeatCapacity,
    ) -> UncertainArray[HeatCapacity]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Mass],
        other: QuantityArray[SpecificPower] | Uncertain[SpecificPower] | SpecificPower,
    ) -> UncertainArray[Power]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Mass],
        other: QuantityArray[Velocity] | Uncertain[Velocity] | Velocity,
    ) -> UncertainArray[Momentum]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[MassFlowRate],
        other: QuantityArray[Frequency] | Uncertain[Frequency] | Frequency,
    ) -> UncertainArray[SurfaceTension]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[MassFlowRate],
        other: QuantityArray[KinematicViscosity]
        | Uncertain[KinematicViscosity]
        | KinematicViscosity,
    ) -> UncertainArray[Energy]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[MassFlowRate],
        other: QuantityArray[Molality] | Uncertain[Molality] | Molality,
    ) -> UncertainArray[MolarFlowRate]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[MassFlowRate],
        other: QuantityArray[Proportion] | Uncertain[Proportion] | Proportion,
    ) -> UncertainArray[MassFlowRate]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[MassFlowRate],
        other: QuantityArray[SpecificCharge]
        | Uncertain[SpecificCharge]
        | SpecificCharge,
    ) -> UncertainArray[Current]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[MassFlowRate],
        other: QuantityArray[SpecificEnergy]
        | QuantityArray[VelocitySquared]
        | Uncertain[SpecificEnergy]
        | SpecificEnergy
        | Uncertain[VelocitySquared]
        | VelocitySquared,
    ) -> UncertainArray[Power]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[MassFlowRate],
        other: QuantityArray[SpecificHeatCapacity]
        | Uncertain[SpecificHeatCapacity]
        | SpecificHeatCapacity,
    ) -> UncertainArray[ThermalConductance]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[MassFlowRate],
        other: QuantityArray[Time] | Uncertain[Time] | Time,
    ) -> UncertainArray[Mass]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[MassFlowRate],
        other: QuantityArray[Velocity] | Uncertain[Velocity] | Velocity,
    ) -> UncertainArray[Force]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Molality],
        other: QuantityArray[Density] | Uncertain[Density] | Density,
    ) -> UncertainArray[MolarConcentration]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Molality],
        other: QuantityArray[Mass] | Uncertain[Mass] | Mass,
    ) -> UncertainArray[AmountOfSubstance]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Molality],
        other: QuantityArray[MassFlowRate] | Uncertain[MassFlowRate] | MassFlowRate,
    ) -> UncertainArray[MolarFlowRate]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Molality],
        other: QuantityArray[MolarCharge] | Uncertain[MolarCharge] | MolarCharge,
    ) -> UncertainArray[SpecificCharge]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Molality],
        other: QuantityArray[MolarHeatCapacity]
        | Uncertain[MolarHeatCapacity]
        | MolarHeatCapacity,
    ) -> UncertainArray[SpecificHeatCapacity]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Molality],
        other: QuantityArray[Proportion] | Uncertain[Proportion] | Proportion,
    ) -> UncertainArray[Molality]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[MolarCharge],
        other: QuantityArray[AmountOfSubstance]
        | Uncertain[AmountOfSubstance]
        | AmountOfSubstance,
    ) -> UncertainArray[Charge]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[MolarCharge],
        other: QuantityArray[Molality] | Uncertain[Molality] | Molality,
    ) -> UncertainArray[SpecificCharge]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[MolarCharge],
        other: QuantityArray[MolarConcentration]
        | Uncertain[MolarConcentration]
        | MolarConcentration,
    ) -> UncertainArray[VolumeChargeDensity]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[MolarCharge],
        other: QuantityArray[MolarFlowRate] | Uncertain[MolarFlowRate] | MolarFlowRate,
    ) -> UncertainArray[Current]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[MolarCharge],
        other: QuantityArray[Proportion] | Uncertain[Proportion] | Proportion,
    ) -> UncertainArray[MolarCharge]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[MolarCharge],
        other: QuantityArray[Voltage] | Uncertain[Voltage] | Voltage,
    ) -> UncertainArray[MolarEnergy]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[MolarConcentration],
        other: QuantityArray[MolarCharge] | Uncertain[MolarCharge] | MolarCharge,
    ) -> UncertainArray[VolumeChargeDensity]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[MolarConcentration],
        other: QuantityArray[MolarMass] | Uncertain[MolarMass] | MolarMass,
    ) -> UncertainArray[Density]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[MolarConcentration],
        other: QuantityArray[Proportion] | Uncertain[Proportion] | Proportion,
    ) -> UncertainArray[MolarConcentration]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[MolarConcentration],
        other: QuantityArray[Volume] | Uncertain[Volume] | Volume,
    ) -> UncertainArray[AmountOfSubstance]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[MolarConcentration],
        other: QuantityArray[VolumetricFlowRate]
        | Uncertain[VolumetricFlowRate]
        | VolumetricFlowRate,
    ) -> UncertainArray[MolarFlowRate]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[MolarEnergy],
        other: QuantityArray[AmountOfSubstance]
        | Uncertain[AmountOfSubstance]
        | AmountOfSubstance,
    ) -> UncertainArray[Energy]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[MolarEnergy],
        other: QuantityArray[MolarFlowRate] | Uncertain[MolarFlowRate] | MolarFlowRate,
    ) -> UncertainArray[Power]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[MolarEnergy],
        other: QuantityArray[Proportion] | Uncertain[Proportion] | Proportion,
    ) -> UncertainArray[MolarEnergy]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[MolarEnergy],
        other: QuantityArray[ReciprocalTemperature]
        | Uncertain[ReciprocalTemperature]
        | ReciprocalTemperature,
    ) -> UncertainArray[MolarHeatCapacity]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[MolarEntropy],
        other: QuantityArray[AmountOfSubstance]
        | Uncertain[AmountOfSubstance]
        | AmountOfSubstance,
    ) -> UncertainArray[Entropy]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[MolarEntropy],
        other: QuantityArray[Proportion] | Uncertain[Proportion] | Proportion,
    ) -> UncertainArray[MolarEntropy]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[MolarFlowRate],
        other: QuantityArray[EntitiesPerAmount]
        | Uncertain[EntitiesPerAmount]
        | EntitiesPerAmount,
    ) -> UncertainArray[Frequency]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[MolarFlowRate],
        other: QuantityArray[MolarCharge] | Uncertain[MolarCharge] | MolarCharge,
    ) -> UncertainArray[Current]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[MolarFlowRate],
        other: QuantityArray[MolarEnergy] | Uncertain[MolarEnergy] | MolarEnergy,
    ) -> UncertainArray[Power]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[MolarFlowRate],
        other: QuantityArray[MolarHeatCapacity]
        | Uncertain[MolarHeatCapacity]
        | MolarHeatCapacity,
    ) -> UncertainArray[ThermalConductance]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[MolarFlowRate],
        other: QuantityArray[MolarMass] | Uncertain[MolarMass] | MolarMass,
    ) -> UncertainArray[MassFlowRate]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[MolarFlowRate],
        other: QuantityArray[MolarVolume] | Uncertain[MolarVolume] | MolarVolume,
    ) -> UncertainArray[VolumetricFlowRate]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[MolarFlowRate],
        other: QuantityArray[Proportion] | Uncertain[Proportion] | Proportion,
    ) -> UncertainArray[MolarFlowRate]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[MolarFlowRate],
        other: QuantityArray[Time] | Uncertain[Time] | Time,
    ) -> UncertainArray[AmountOfSubstance]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[MolarHeatCapacity],
        other: QuantityArray[AmountOfSubstance]
        | Uncertain[AmountOfSubstance]
        | AmountOfSubstance,
    ) -> UncertainArray[HeatCapacity]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[MolarHeatCapacity],
        other: QuantityArray[Molality] | Uncertain[Molality] | Molality,
    ) -> UncertainArray[SpecificHeatCapacity]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[MolarHeatCapacity],
        other: QuantityArray[MolarFlowRate] | Uncertain[MolarFlowRate] | MolarFlowRate,
    ) -> UncertainArray[ThermalConductance]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[MolarHeatCapacity],
        other: QuantityArray[Proportion] | Uncertain[Proportion] | Proportion,
    ) -> UncertainArray[MolarHeatCapacity]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[MolarHeatCapacity],
        other: QuantityArray[TemperatureDelta]
        | Uncertain[TemperatureDelta]
        | TemperatureDelta,
    ) -> UncertainArray[MolarEnergy]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[MolarMass],
        other: QuantityArray[AmountOfSubstance]
        | Uncertain[AmountOfSubstance]
        | AmountOfSubstance,
    ) -> UncertainArray[Mass]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[MolarMass],
        other: QuantityArray[MolarConcentration]
        | Uncertain[MolarConcentration]
        | MolarConcentration,
    ) -> UncertainArray[Density]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[MolarMass],
        other: QuantityArray[MolarFlowRate] | Uncertain[MolarFlowRate] | MolarFlowRate,
    ) -> UncertainArray[MassFlowRate]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[MolarMass],
        other: QuantityArray[Proportion] | Uncertain[Proportion] | Proportion,
    ) -> UncertainArray[MolarMass]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[MolarMass],
        other: QuantityArray[SpecificCharge]
        | Uncertain[SpecificCharge]
        | SpecificCharge,
    ) -> UncertainArray[MolarCharge]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[MolarMass],
        other: QuantityArray[SpecificEnergy]
        | QuantityArray[VelocitySquared]
        | Uncertain[SpecificEnergy]
        | SpecificEnergy
        | Uncertain[VelocitySquared]
        | VelocitySquared,
    ) -> UncertainArray[MolarEnergy]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[MolarMass],
        other: QuantityArray[SpecificHeatCapacity]
        | Uncertain[SpecificHeatCapacity]
        | SpecificHeatCapacity,
    ) -> UncertainArray[MolarHeatCapacity]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[MolarVolume],
        other: QuantityArray[AmountOfSubstance]
        | Uncertain[AmountOfSubstance]
        | AmountOfSubstance,
    ) -> UncertainArray[Volume]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[MolarVolume],
        other: QuantityArray[Density] | Uncertain[Density] | Density,
    ) -> UncertainArray[MolarMass]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[MolarVolume],
        other: QuantityArray[EnergyDensity]
        | QuantityArray[Pressure]
        | Uncertain[EnergyDensity]
        | EnergyDensity
        | Uncertain[Pressure]
        | Pressure,
    ) -> UncertainArray[MolarEnergy]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[MolarVolume],
        other: QuantityArray[MolarFlowRate] | Uncertain[MolarFlowRate] | MolarFlowRate,
    ) -> UncertainArray[VolumetricFlowRate]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[MolarVolume],
        other: QuantityArray[Proportion] | Uncertain[Proportion] | Proportion,
    ) -> UncertainArray[MolarVolume]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[MolarVolume],
        other: QuantityArray[VolumeChargeDensity]
        | Uncertain[VolumeChargeDensity]
        | VolumeChargeDensity,
    ) -> UncertainArray[MolarCharge]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[MomentOfInertia],
        other: QuantityArray[AngularAcceleration]
        | Uncertain[AngularAcceleration]
        | AngularAcceleration,
    ) -> UncertainArray[Torque]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[MomentOfInertia],
        other: QuantityArray[AngularVelocity]
        | Uncertain[AngularVelocity]
        | AngularVelocity,
    ) -> UncertainArray[AngularMomentum]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[MomentOfInertia],
        other: QuantityArray[AngularVelocitySquared]
        | Uncertain[AngularVelocitySquared]
        | AngularVelocitySquared,
    ) -> UncertainArray[Energy]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[MomentOfInertia],
        other: QuantityArray[Proportion] | Uncertain[Proportion] | Proportion,
    ) -> UncertainArray[MomentOfInertia]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Momentum],
        other: QuantityArray[Acceleration] | Uncertain[Acceleration] | Acceleration,
    ) -> UncertainArray[Power]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Momentum],
        other: QuantityArray[AngularVelocity]
        | QuantityArray[Frequency]
        | Uncertain[AngularVelocity]
        | AngularVelocity
        | Uncertain[Frequency]
        | Frequency,
    ) -> UncertainArray[Force]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Momentum],
        other: QuantityArray[Proportion] | Uncertain[Proportion] | Proportion,
    ) -> UncertainArray[Momentum]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Momentum],
        other: QuantityArray[SpecificActivity]
        | Uncertain[SpecificActivity]
        | SpecificActivity,
    ) -> UncertainArray[Acceleration]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Momentum],
        other: QuantityArray[Time] | Uncertain[Time] | Time,
    ) -> UncertainArray[FirstMomentOfMass]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Momentum],
        other: QuantityArray[Velocity] | Uncertain[Velocity] | Velocity,
    ) -> UncertainArray[Energy]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Permeability],
        other: QuantityArray[CurrentSquared]
        | Uncertain[CurrentSquared]
        | CurrentSquared,
    ) -> UncertainArray[Force]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Permeability],
        other: QuantityArray[Frequency] | Uncertain[Frequency] | Frequency,
    ) -> UncertainArray[ResistancePerLength]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Permeability],
        other: QuantityArray[KinematicViscosity]
        | Uncertain[KinematicViscosity]
        | KinematicViscosity,
    ) -> UncertainArray[ElectricalResistivity]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Permeability],
        other: QuantityArray[Length] | Uncertain[Length] | Length,
    ) -> UncertainArray[Inductance]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Permeability],
        other: QuantityArray[MagneticFieldStrength]
        | Uncertain[MagneticFieldStrength]
        | MagneticFieldStrength,
    ) -> UncertainArray[MagneticFluxDensity]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Permeability],
        other: QuantityArray[Proportion] | Uncertain[Proportion] | Proportion,
    ) -> UncertainArray[Permeability]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Permeability],
        other: QuantityArray[Velocity] | Uncertain[Velocity] | Velocity,
    ) -> UncertainArray[Resistance]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Permittivity],
        other: QuantityArray[ElectricFieldStrength]
        | Uncertain[ElectricFieldStrength]
        | ElectricFieldStrength,
    ) -> UncertainArray[ElectricFluxDensity]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Permittivity],
        other: QuantityArray[ElectricFieldStrengthSquared]
        | Uncertain[ElectricFieldStrengthSquared]
        | ElectricFieldStrengthSquared,
    ) -> UncertainArray[EnergyDensity]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Permittivity],
        other: QuantityArray[ElectricalResistivity]
        | Uncertain[ElectricalResistivity]
        | ElectricalResistivity,
    ) -> UncertainArray[Time]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Permittivity],
        other: QuantityArray[Frequency] | Uncertain[Frequency] | Frequency,
    ) -> UncertainArray[ElectricalConductivity]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Permittivity],
        other: QuantityArray[Length] | Uncertain[Length] | Length,
    ) -> UncertainArray[Capacitance]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Permittivity],
        other: QuantityArray[Proportion] | Uncertain[Proportion] | Proportion,
    ) -> UncertainArray[Permittivity]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Permittivity],
        other: QuantityArray[Velocity] | Uncertain[Velocity] | Velocity,
    ) -> UncertainArray[Conductance]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Permittivity],
        other: QuantityArray[Voltage] | Uncertain[Voltage] | Voltage,
    ) -> UncertainArray[LinearChargeDensity]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Permittivity],
        other: QuantityArray[VoltageSquared]
        | Uncertain[VoltageSquared]
        | VoltageSquared,
    ) -> UncertainArray[Force]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Power],
        other: QuantityArray[Conductance] | Uncertain[Conductance] | Conductance,
    ) -> UncertainArray[CurrentSquared]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Power],
        other: QuantityArray[LuminousEfficacy]
        | Uncertain[LuminousEfficacy]
        | LuminousEfficacy,
    ) -> UncertainArray[LuminousFlux]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Power],
        other: QuantityArray[Proportion] | Uncertain[Proportion] | Proportion,
    ) -> UncertainArray[Power]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Power],
        other: QuantityArray[ReciprocalTemperature]
        | Uncertain[ReciprocalTemperature]
        | ReciprocalTemperature,
    ) -> UncertainArray[ThermalConductance]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Power],
        other: QuantityArray[Resistance] | Uncertain[Resistance] | Resistance,
    ) -> UncertainArray[VoltageSquared]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Power],
        other: QuantityArray[ThermalResistance]
        | Uncertain[ThermalResistance]
        | ThermalResistance,
    ) -> UncertainArray[TemperatureDelta]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Power],
        other: QuantityArray[Time] | Uncertain[Time] | Time,
    ) -> UncertainArray[Energy]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Pressure],
        other: QuantityArray[Area] | Uncertain[Area] | Area,
    ) -> UncertainArray[Force]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Pressure],
        other: QuantityArray[Length] | Uncertain[Length] | Length,
    ) -> UncertainArray[SurfaceTension]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Pressure],
        other: QuantityArray[MolarVolume] | Uncertain[MolarVolume] | MolarVolume,
    ) -> UncertainArray[MolarEnergy]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Pressure],
        other: QuantityArray[Proportion] | Uncertain[Proportion] | Proportion,
    ) -> UncertainArray[Pressure]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Pressure],
        other: QuantityArray[Time] | Uncertain[Time] | Time,
    ) -> UncertainArray[DynamicViscosity]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Pressure],
        other: QuantityArray[Velocity] | Uncertain[Velocity] | Velocity,
    ) -> UncertainArray[HeatFlux]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Pressure],
        other: QuantityArray[Volume] | Uncertain[Volume] | Volume,
    ) -> UncertainArray[Energy]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Pressure],
        other: QuantityArray[VolumetricFlowRate]
        | Uncertain[VolumetricFlowRate]
        | VolumetricFlowRate,
    ) -> UncertainArray[Power]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Proportion],
        other: QuantityArray[AbsorbedDose] | Uncertain[AbsorbedDose] | AbsorbedDose,
    ) -> UncertainArray[AbsorbedDose]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Proportion],
        other: QuantityArray[AbsorbedDoseRate]
        | Uncertain[AbsorbedDoseRate]
        | AbsorbedDoseRate,
    ) -> UncertainArray[AbsorbedDoseRate]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Proportion],
        other: QuantityArray[Acceleration] | Uncertain[Acceleration] | Acceleration,
    ) -> UncertainArray[Acceleration]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Proportion],
        other: QuantityArray[Activity] | Uncertain[Activity] | Activity,
    ) -> UncertainArray[Activity]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Proportion],
        other: QuantityArray[ActivityConcentration]
        | Uncertain[ActivityConcentration]
        | ActivityConcentration,
    ) -> UncertainArray[ActivityConcentration]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Proportion],
        other: QuantityArray[AmountOfSubstance]
        | Uncertain[AmountOfSubstance]
        | AmountOfSubstance,
    ) -> UncertainArray[AmountOfSubstance]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Proportion],
        other: QuantityArray[AngularAcceleration]
        | Uncertain[AngularAcceleration]
        | AngularAcceleration,
    ) -> UncertainArray[AngularAcceleration]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Proportion],
        other: QuantityArray[AngularDisplacement]
        | Uncertain[AngularDisplacement]
        | AngularDisplacement,
    ) -> UncertainArray[AngularDisplacement]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Proportion],
        other: QuantityArray[AngularJerk] | Uncertain[AngularJerk] | AngularJerk,
    ) -> UncertainArray[AngularJerk]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Proportion],
        other: QuantityArray[AngularMomentum]
        | Uncertain[AngularMomentum]
        | AngularMomentum,
    ) -> UncertainArray[AngularMomentum]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Proportion],
        other: QuantityArray[AngularVelocity]
        | Uncertain[AngularVelocity]
        | AngularVelocity,
    ) -> UncertainArray[AngularVelocity]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Proportion],
        other: QuantityArray[AngularVelocitySquared]
        | Uncertain[AngularVelocitySquared]
        | AngularVelocitySquared,
    ) -> UncertainArray[AngularVelocitySquared]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Proportion],
        other: QuantityArray[ApparentPower] | Uncertain[ApparentPower] | ApparentPower,
    ) -> UncertainArray[ApparentPower]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Proportion],
        other: QuantityArray[Area] | Uncertain[Area] | Area,
    ) -> UncertainArray[Area]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Proportion],
        other: QuantityArray[BaudRate] | Uncertain[BaudRate] | BaudRate,
    ) -> UncertainArray[BaudRate]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Proportion],
        other: QuantityArray[Capacitance] | Uncertain[Capacitance] | Capacitance,
    ) -> UncertainArray[Capacitance]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Proportion],
        other: QuantityArray[CatalyticActivity]
        | Uncertain[CatalyticActivity]
        | CatalyticActivity,
    ) -> UncertainArray[CatalyticActivity]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Proportion],
        other: QuantityArray[Charge] | Uncertain[Charge] | Charge,
    ) -> UncertainArray[Charge]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Proportion],
        other: QuantityArray[Conductance] | Uncertain[Conductance] | Conductance,
    ) -> UncertainArray[Conductance]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Proportion],
        other: QuantityArray[Current] | Uncertain[Current] | Current,
    ) -> UncertainArray[Current]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Proportion],
        other: QuantityArray[CurrentDensity]
        | Uncertain[CurrentDensity]
        | CurrentDensity,
    ) -> UncertainArray[CurrentDensity]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Proportion],
        other: QuantityArray[CurrentSquared]
        | Uncertain[CurrentSquared]
        | CurrentSquared,
    ) -> UncertainArray[CurrentSquared]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Proportion],
        other: QuantityArray[Data] | Uncertain[Data] | Data,
    ) -> UncertainArray[Data]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Proportion],
        other: QuantityArray[DataRate] | Uncertain[DataRate] | DataRate,
    ) -> UncertainArray[DataRate]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Proportion],
        other: QuantityArray[Density] | Uncertain[Density] | Density,
    ) -> UncertainArray[Density]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Proportion],
        other: QuantityArray[DynamicViscosity]
        | Uncertain[DynamicViscosity]
        | DynamicViscosity,
    ) -> UncertainArray[DynamicViscosity]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Proportion],
        other: QuantityArray[ElectricFieldStrength]
        | Uncertain[ElectricFieldStrength]
        | ElectricFieldStrength,
    ) -> UncertainArray[ElectricFieldStrength]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Proportion],
        other: QuantityArray[ElectricFieldStrengthSquared]
        | Uncertain[ElectricFieldStrengthSquared]
        | ElectricFieldStrengthSquared,
    ) -> UncertainArray[ElectricFieldStrengthSquared]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Proportion],
        other: QuantityArray[ElectricFluxDensity]
        | Uncertain[ElectricFluxDensity]
        | ElectricFluxDensity,
    ) -> UncertainArray[ElectricFluxDensity]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Proportion],
        other: QuantityArray[ElectricalConductivity]
        | Uncertain[ElectricalConductivity]
        | ElectricalConductivity,
    ) -> UncertainArray[ElectricalConductivity]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Proportion],
        other: QuantityArray[ElectricalResistivity]
        | Uncertain[ElectricalResistivity]
        | ElectricalResistivity,
    ) -> UncertainArray[ElectricalResistivity]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Proportion],
        other: QuantityArray[Energy] | Uncertain[Energy] | Energy,
    ) -> UncertainArray[Energy]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Proportion],
        other: QuantityArray[EnergyDensity] | Uncertain[EnergyDensity] | EnergyDensity,
    ) -> UncertainArray[EnergyDensity]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Proportion],
        other: QuantityArray[EntitiesPerAmount]
        | Uncertain[EntitiesPerAmount]
        | EntitiesPerAmount,
    ) -> UncertainArray[EntitiesPerAmount]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Proportion],
        other: QuantityArray[Entropy] | Uncertain[Entropy] | Entropy,
    ) -> UncertainArray[Entropy]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Proportion],
        other: QuantityArray[EquivalentDose]
        | Uncertain[EquivalentDose]
        | EquivalentDose,
    ) -> UncertainArray[EquivalentDose]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Proportion],
        other: QuantityArray[EquivalentDoseRate]
        | Uncertain[EquivalentDoseRate]
        | EquivalentDoseRate,
    ) -> UncertainArray[EquivalentDoseRate]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Proportion],
        other: QuantityArray[Exposure] | Uncertain[Exposure] | Exposure,
    ) -> UncertainArray[Exposure]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Proportion],
        other: QuantityArray[ExposureRate] | Uncertain[ExposureRate] | ExposureRate,
    ) -> UncertainArray[ExposureRate]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Proportion],
        other: QuantityArray[FirstMomentOfMass]
        | Uncertain[FirstMomentOfMass]
        | FirstMomentOfMass,
    ) -> UncertainArray[FirstMomentOfMass]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Proportion],
        other: QuantityArray[Fluence] | Uncertain[Fluence] | Fluence,
    ) -> UncertainArray[Fluence]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Proportion],
        other: QuantityArray[Force] | Uncertain[Force] | Force,
    ) -> UncertainArray[Force]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Proportion],
        other: QuantityArray[Frequency] | Uncertain[Frequency] | Frequency,
    ) -> UncertainArray[Frequency]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Proportion],
        other: QuantityArray[HeatCapacity] | Uncertain[HeatCapacity] | HeatCapacity,
    ) -> UncertainArray[HeatCapacity]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Proportion],
        other: QuantityArray[HeatFlux] | Uncertain[HeatFlux] | HeatFlux,
    ) -> UncertainArray[HeatFlux]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Proportion],
        other: QuantityArray[HeatingRate] | Uncertain[HeatingRate] | HeatingRate,
    ) -> UncertainArray[HeatingRate]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Proportion],
        other: QuantityArray[Illuminance] | Uncertain[Illuminance] | Illuminance,
    ) -> UncertainArray[Illuminance]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Proportion],
        other: QuantityArray[Impedance] | Uncertain[Impedance] | Impedance,
    ) -> UncertainArray[Impedance]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Proportion],
        other: QuantityArray[Impulse] | Uncertain[Impulse] | Impulse,
    ) -> UncertainArray[Impulse]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Proportion],
        other: QuantityArray[Inductance] | Uncertain[Inductance] | Inductance,
    ) -> UncertainArray[Inductance]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Proportion],
        other: QuantityArray[Jerk] | Uncertain[Jerk] | Jerk,
    ) -> UncertainArray[Jerk]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Proportion],
        other: QuantityArray[KinematicViscosity]
        | Uncertain[KinematicViscosity]
        | KinematicViscosity,
    ) -> UncertainArray[KinematicViscosity]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Proportion],
        other: QuantityArray[Length] | Uncertain[Length] | Length,
    ) -> UncertainArray[Length]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Proportion],
        other: QuantityArray[LengthTemperature]
        | Uncertain[LengthTemperature]
        | LengthTemperature,
    ) -> UncertainArray[LengthTemperature]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Proportion],
        other: QuantityArray[LinearChargeDensity]
        | Uncertain[LinearChargeDensity]
        | LinearChargeDensity,
    ) -> UncertainArray[LinearChargeDensity]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Proportion],
        other: QuantityArray[Luminance] | Uncertain[Luminance] | Luminance,
    ) -> UncertainArray[Luminance]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Proportion],
        other: QuantityArray[LuminousEfficacy]
        | Uncertain[LuminousEfficacy]
        | LuminousEfficacy,
    ) -> UncertainArray[LuminousEfficacy]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Proportion],
        other: QuantityArray[LuminousEnergy]
        | Uncertain[LuminousEnergy]
        | LuminousEnergy,
    ) -> UncertainArray[LuminousEnergy]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Proportion],
        other: QuantityArray[LuminousExposure]
        | Uncertain[LuminousExposure]
        | LuminousExposure,
    ) -> UncertainArray[LuminousExposure]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Proportion],
        other: QuantityArray[LuminousFlux] | Uncertain[LuminousFlux] | LuminousFlux,
    ) -> UncertainArray[LuminousFlux]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Proportion],
        other: QuantityArray[LuminousIntensity]
        | Uncertain[LuminousIntensity]
        | LuminousIntensity,
    ) -> UncertainArray[LuminousIntensity]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Proportion],
        other: QuantityArray[MagneticFieldStrength]
        | Uncertain[MagneticFieldStrength]
        | MagneticFieldStrength,
    ) -> UncertainArray[MagneticFieldStrength]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Proportion],
        other: QuantityArray[MagneticFlux] | Uncertain[MagneticFlux] | MagneticFlux,
    ) -> UncertainArray[MagneticFlux]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Proportion],
        other: QuantityArray[MagneticFluxDensity]
        | Uncertain[MagneticFluxDensity]
        | MagneticFluxDensity,
    ) -> UncertainArray[MagneticFluxDensity]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Proportion],
        other: QuantityArray[Magnetization] | Uncertain[Magnetization] | Magnetization,
    ) -> UncertainArray[Magnetization]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Proportion],
        other: QuantityArray[Mass] | Uncertain[Mass] | Mass,
    ) -> UncertainArray[Mass]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Proportion],
        other: QuantityArray[MassFlowRate] | Uncertain[MassFlowRate] | MassFlowRate,
    ) -> UncertainArray[MassFlowRate]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Proportion],
        other: QuantityArray[Molality] | Uncertain[Molality] | Molality,
    ) -> UncertainArray[Molality]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Proportion],
        other: QuantityArray[MolarCharge] | Uncertain[MolarCharge] | MolarCharge,
    ) -> UncertainArray[MolarCharge]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Proportion],
        other: QuantityArray[MolarConcentration]
        | Uncertain[MolarConcentration]
        | MolarConcentration,
    ) -> UncertainArray[MolarConcentration]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Proportion],
        other: QuantityArray[MolarEnergy] | Uncertain[MolarEnergy] | MolarEnergy,
    ) -> UncertainArray[MolarEnergy]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Proportion],
        other: QuantityArray[MolarEntropy] | Uncertain[MolarEntropy] | MolarEntropy,
    ) -> UncertainArray[MolarEntropy]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Proportion],
        other: QuantityArray[MolarFlowRate] | Uncertain[MolarFlowRate] | MolarFlowRate,
    ) -> UncertainArray[MolarFlowRate]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Proportion],
        other: QuantityArray[MolarHeatCapacity]
        | Uncertain[MolarHeatCapacity]
        | MolarHeatCapacity,
    ) -> UncertainArray[MolarHeatCapacity]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Proportion],
        other: QuantityArray[MolarMass] | Uncertain[MolarMass] | MolarMass,
    ) -> UncertainArray[MolarMass]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Proportion],
        other: QuantityArray[MolarVolume] | Uncertain[MolarVolume] | MolarVolume,
    ) -> UncertainArray[MolarVolume]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Proportion],
        other: QuantityArray[MomentOfInertia]
        | Uncertain[MomentOfInertia]
        | MomentOfInertia,
    ) -> UncertainArray[MomentOfInertia]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Proportion],
        other: QuantityArray[Momentum] | Uncertain[Momentum] | Momentum,
    ) -> UncertainArray[Momentum]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Proportion],
        other: QuantityArray[Permeability] | Uncertain[Permeability] | Permeability,
    ) -> UncertainArray[Permeability]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Proportion],
        other: QuantityArray[Permittivity] | Uncertain[Permittivity] | Permittivity,
    ) -> UncertainArray[Permittivity]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Proportion],
        other: QuantityArray[Power] | Uncertain[Power] | Power,
    ) -> UncertainArray[Power]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Proportion],
        other: QuantityArray[Pressure] | Uncertain[Pressure] | Pressure,
    ) -> UncertainArray[Pressure]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Proportion],
        other: QuantityArray[Proportion] | Uncertain[Proportion] | Proportion,
    ) -> UncertainArray[Proportion]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Proportion],
        other: QuantityArray[Reactance] | Uncertain[Reactance] | Reactance,
    ) -> UncertainArray[Reactance]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Proportion],
        other: QuantityArray[ReactivePower] | Uncertain[ReactivePower] | ReactivePower,
    ) -> UncertainArray[ReactivePower]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Proportion],
        other: QuantityArray[ReciprocalTemperature]
        | Uncertain[ReciprocalTemperature]
        | ReciprocalTemperature,
    ) -> UncertainArray[ReciprocalTemperature]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Proportion],
        other: QuantityArray[Resistance] | Uncertain[Resistance] | Resistance,
    ) -> UncertainArray[Resistance]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Proportion],
        other: QuantityArray[ResistancePerLength]
        | Uncertain[ResistancePerLength]
        | ResistancePerLength,
    ) -> UncertainArray[ResistancePerLength]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Proportion],
        other: QuantityArray[SampleRate] | Uncertain[SampleRate] | SampleRate,
    ) -> UncertainArray[SampleRate]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Proportion],
        other: QuantityArray[SamplingPeriod]
        | Uncertain[SamplingPeriod]
        | SamplingPeriod,
    ) -> UncertainArray[SamplingPeriod]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Proportion],
        other: QuantityArray[Snap] | Uncertain[Snap] | Snap,
    ) -> UncertainArray[Snap]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Proportion],
        other: QuantityArray[SolidAngle] | Uncertain[SolidAngle] | SolidAngle,
    ) -> UncertainArray[SolidAngle]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Proportion],
        other: QuantityArray[SpecificActivity]
        | Uncertain[SpecificActivity]
        | SpecificActivity,
    ) -> UncertainArray[SpecificActivity]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Proportion],
        other: QuantityArray[SpecificCharge]
        | Uncertain[SpecificCharge]
        | SpecificCharge,
    ) -> UncertainArray[SpecificCharge]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Proportion],
        other: QuantityArray[SpecificCurrent]
        | Uncertain[SpecificCurrent]
        | SpecificCurrent,
    ) -> UncertainArray[SpecificCurrent]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Proportion],
        other: QuantityArray[SpecificEnergy]
        | Uncertain[SpecificEnergy]
        | SpecificEnergy,
    ) -> UncertainArray[SpecificEnergy]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Proportion],
        other: QuantityArray[SpecificEntropy]
        | Uncertain[SpecificEntropy]
        | SpecificEntropy,
    ) -> UncertainArray[SpecificEntropy]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Proportion],
        other: QuantityArray[SpecificHeatCapacity]
        | Uncertain[SpecificHeatCapacity]
        | SpecificHeatCapacity,
    ) -> UncertainArray[SpecificHeatCapacity]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Proportion],
        other: QuantityArray[SpecificPower] | Uncertain[SpecificPower] | SpecificPower,
    ) -> UncertainArray[SpecificPower]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Proportion],
        other: QuantityArray[Stress] | Uncertain[Stress] | Stress,
    ) -> UncertainArray[Stress]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Proportion],
        other: QuantityArray[SurfaceActivity]
        | Uncertain[SurfaceActivity]
        | SurfaceActivity,
    ) -> UncertainArray[SurfaceActivity]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Proportion],
        other: QuantityArray[SurfaceChargeDensity]
        | Uncertain[SurfaceChargeDensity]
        | SurfaceChargeDensity,
    ) -> UncertainArray[SurfaceChargeDensity]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Proportion],
        other: QuantityArray[SurfaceTension]
        | Uncertain[SurfaceTension]
        | SurfaceTension,
    ) -> UncertainArray[SurfaceTension]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Proportion],
        other: QuantityArray[TemperatureDelta]
        | Uncertain[TemperatureDelta]
        | TemperatureDelta,
    ) -> UncertainArray[TemperatureDelta]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Proportion],
        other: QuantityArray[TemperatureGradient]
        | Uncertain[TemperatureGradient]
        | TemperatureGradient,
    ) -> UncertainArray[TemperatureGradient]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Proportion],
        other: QuantityArray[ThermalConductance]
        | Uncertain[ThermalConductance]
        | ThermalConductance,
    ) -> UncertainArray[ThermalConductance]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Proportion],
        other: QuantityArray[ThermalConductivity]
        | Uncertain[ThermalConductivity]
        | ThermalConductivity,
    ) -> UncertainArray[ThermalConductivity]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Proportion],
        other: QuantityArray[ThermalResistance]
        | Uncertain[ThermalResistance]
        | ThermalResistance,
    ) -> UncertainArray[ThermalResistance]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Proportion],
        other: QuantityArray[Time] | Uncertain[Time] | Time,
    ) -> UncertainArray[Time]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Proportion],
        other: QuantityArray[TimeCubed] | Uncertain[TimeCubed] | TimeCubed,
    ) -> UncertainArray[TimeCubed]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Proportion],
        other: QuantityArray[TimeFourthPower]
        | Uncertain[TimeFourthPower]
        | TimeFourthPower,
    ) -> UncertainArray[TimeFourthPower]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Proportion],
        other: QuantityArray[TimeSquared] | Uncertain[TimeSquared] | TimeSquared,
    ) -> UncertainArray[TimeSquared]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Proportion],
        other: QuantityArray[Torque] | Uncertain[Torque] | Torque,
    ) -> UncertainArray[Torque]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Proportion],
        other: QuantityArray[Velocity] | Uncertain[Velocity] | Velocity,
    ) -> UncertainArray[Velocity]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Proportion],
        other: QuantityArray[VelocitySquared]
        | Uncertain[VelocitySquared]
        | VelocitySquared,
    ) -> UncertainArray[VelocitySquared]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Proportion],
        other: QuantityArray[Voltage] | Uncertain[Voltage] | Voltage,
    ) -> UncertainArray[Voltage]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Proportion],
        other: QuantityArray[VoltageSquared]
        | Uncertain[VoltageSquared]
        | VoltageSquared,
    ) -> UncertainArray[VoltageSquared]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Proportion],
        other: QuantityArray[Volume] | Uncertain[Volume] | Volume,
    ) -> UncertainArray[Volume]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Proportion],
        other: QuantityArray[VolumeChargeDensity]
        | Uncertain[VolumeChargeDensity]
        | VolumeChargeDensity,
    ) -> UncertainArray[VolumeChargeDensity]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Proportion],
        other: QuantityArray[VolumetricFlowRate]
        | Uncertain[VolumetricFlowRate]
        | VolumetricFlowRate,
    ) -> UncertainArray[VolumetricFlowRate]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Reactance],
        other: QuantityArray[Proportion] | Uncertain[Proportion] | Proportion,
    ) -> UncertainArray[Reactance]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[ReactivePower],
        other: QuantityArray[Proportion] | Uncertain[Proportion] | Proportion,
    ) -> UncertainArray[ReactivePower]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[ReciprocalTemperature],
        other: QuantityArray[Energy] | Uncertain[Energy] | Energy,
    ) -> UncertainArray[HeatCapacity]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[ReciprocalTemperature],
        other: QuantityArray[HeatingRate] | Uncertain[HeatingRate] | HeatingRate,
    ) -> UncertainArray[Frequency]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[ReciprocalTemperature],
        other: QuantityArray[LengthTemperature]
        | Uncertain[LengthTemperature]
        | LengthTemperature,
    ) -> UncertainArray[Length]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[ReciprocalTemperature],
        other: QuantityArray[MolarEnergy] | Uncertain[MolarEnergy] | MolarEnergy,
    ) -> UncertainArray[MolarHeatCapacity]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[ReciprocalTemperature],
        other: QuantityArray[Power] | Uncertain[Power] | Power,
    ) -> UncertainArray[ThermalConductance]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[ReciprocalTemperature],
        other: QuantityArray[Proportion] | Uncertain[Proportion] | Proportion,
    ) -> UncertainArray[ReciprocalTemperature]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[ReciprocalTemperature],
        other: QuantityArray[SpecificEnergy]
        | QuantityArray[VelocitySquared]
        | Uncertain[SpecificEnergy]
        | SpecificEnergy
        | Uncertain[VelocitySquared]
        | VelocitySquared,
    ) -> UncertainArray[SpecificHeatCapacity]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Resistance],
        other: QuantityArray[Capacitance] | Uncertain[Capacitance] | Capacitance,
    ) -> UncertainArray[Time]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Resistance],
        other: QuantityArray[Charge] | Uncertain[Charge] | Charge,
    ) -> UncertainArray[MagneticFlux]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Resistance],
        other: QuantityArray[Current] | Uncertain[Current] | Current,
    ) -> UncertainArray[Voltage]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Resistance],
        other: QuantityArray[CurrentSquared]
        | Uncertain[CurrentSquared]
        | CurrentSquared,
    ) -> UncertainArray[Power]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Resistance],
        other: QuantityArray[HeatFlux] | Uncertain[HeatFlux] | HeatFlux,
    ) -> UncertainArray[ElectricFieldStrengthSquared]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Resistance],
        other: QuantityArray[Length] | Uncertain[Length] | Length,
    ) -> UncertainArray[ElectricalResistivity]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Resistance],
        other: QuantityArray[MagneticFieldStrength]
        | Uncertain[MagneticFieldStrength]
        | MagneticFieldStrength,
    ) -> UncertainArray[ElectricFieldStrength]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Resistance],
        other: QuantityArray[Power] | Uncertain[Power] | Power,
    ) -> UncertainArray[VoltageSquared]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Resistance],
        other: QuantityArray[Proportion] | Uncertain[Proportion] | Proportion,
    ) -> UncertainArray[Resistance]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Resistance],
        other: QuantityArray[SurfaceChargeDensity]
        | Uncertain[SurfaceChargeDensity]
        | SurfaceChargeDensity,
    ) -> UncertainArray[MagneticFluxDensity]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Resistance],
        other: QuantityArray[Time] | Uncertain[Time] | Time,
    ) -> UncertainArray[Inductance]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[ResistancePerLength],
        other: QuantityArray[Area] | Uncertain[Area] | Area,
    ) -> UncertainArray[ElectricalResistivity]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[ResistancePerLength],
        other: QuantityArray[Current] | Uncertain[Current] | Current,
    ) -> UncertainArray[ElectricFieldStrength]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[ResistancePerLength],
        other: QuantityArray[Length] | Uncertain[Length] | Length,
    ) -> UncertainArray[Resistance]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[ResistancePerLength],
        other: QuantityArray[LinearChargeDensity]
        | Uncertain[LinearChargeDensity]
        | LinearChargeDensity,
    ) -> UncertainArray[MagneticFluxDensity]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[ResistancePerLength],
        other: QuantityArray[Proportion] | Uncertain[Proportion] | Proportion,
    ) -> UncertainArray[ResistancePerLength]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[ResistancePerLength],
        other: QuantityArray[Time] | Uncertain[Time] | Time,
    ) -> UncertainArray[Permeability]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[SampleRate],
        other: QuantityArray[Proportion] | Uncertain[Proportion] | Proportion,
    ) -> UncertainArray[SampleRate]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[SamplingPeriod],
        other: QuantityArray[Proportion] | Uncertain[Proportion] | Proportion,
    ) -> UncertainArray[SamplingPeriod]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Snap],
        other: QuantityArray[Proportion] | Uncertain[Proportion] | Proportion,
    ) -> UncertainArray[Snap]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Snap],
        other: QuantityArray[Time] | Uncertain[Time] | Time,
    ) -> UncertainArray[Jerk]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Snap],
        other: QuantityArray[TimeCubed] | Uncertain[TimeCubed] | TimeCubed,
    ) -> UncertainArray[Velocity]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Snap],
        other: QuantityArray[TimeFourthPower]
        | Uncertain[TimeFourthPower]
        | TimeFourthPower,
    ) -> UncertainArray[Length]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Snap],
        other: QuantityArray[TimeSquared] | Uncertain[TimeSquared] | TimeSquared,
    ) -> UncertainArray[Acceleration]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[SolidAngle],
        other: QuantityArray[Luminance] | Uncertain[Luminance] | Luminance,
    ) -> UncertainArray[Illuminance]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[SolidAngle],
        other: QuantityArray[LuminousIntensity]
        | Uncertain[LuminousIntensity]
        | LuminousIntensity,
    ) -> UncertainArray[LuminousFlux]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[SolidAngle],
        other: QuantityArray[Proportion] | Uncertain[Proportion] | Proportion,
    ) -> UncertainArray[SolidAngle]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[SpecificActivity],
        other: QuantityArray[Charge] | Uncertain[Charge] | Charge,
    ) -> UncertainArray[SpecificCurrent]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[SpecificActivity],
        other: QuantityArray[Density] | Uncertain[Density] | Density,
    ) -> UncertainArray[ActivityConcentration]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[SpecificActivity],
        other: QuantityArray[Energy] | Uncertain[Energy] | Energy,
    ) -> UncertainArray[SpecificPower]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[SpecificActivity],
        other: QuantityArray[FirstMomentOfMass]
        | Uncertain[FirstMomentOfMass]
        | FirstMomentOfMass,
    ) -> UncertainArray[Velocity]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[SpecificActivity],
        other: QuantityArray[Force] | Uncertain[Force] | Force,
    ) -> UncertainArray[Jerk]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[SpecificActivity],
        other: QuantityArray[Impulse]
        | QuantityArray[Momentum]
        | Uncertain[Impulse]
        | Impulse
        | Uncertain[Momentum]
        | Momentum,
    ) -> UncertainArray[Acceleration]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[SpecificActivity],
        other: QuantityArray[Mass] | Uncertain[Mass] | Mass,
    ) -> UncertainArray[Activity]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[SpecificActivity],
        other: QuantityArray[Proportion] | Uncertain[Proportion] | Proportion,
    ) -> UncertainArray[SpecificActivity]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[SpecificCharge],
        other: QuantityArray[Density] | Uncertain[Density] | Density,
    ) -> UncertainArray[VolumeChargeDensity]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[SpecificCharge],
        other: QuantityArray[DynamicViscosity]
        | Uncertain[DynamicViscosity]
        | DynamicViscosity,
    ) -> UncertainArray[MagneticFieldStrength]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[SpecificCharge],
        other: QuantityArray[ElectricFieldStrength]
        | Uncertain[ElectricFieldStrength]
        | ElectricFieldStrength,
    ) -> UncertainArray[Acceleration]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[SpecificCharge],
        other: QuantityArray[Frequency] | Uncertain[Frequency] | Frequency,
    ) -> UncertainArray[SpecificCurrent]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[SpecificCharge],
        other: QuantityArray[MagneticFlux] | Uncertain[MagneticFlux] | MagneticFlux,
    ) -> UncertainArray[KinematicViscosity]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[SpecificCharge],
        other: QuantityArray[MagneticFluxDensity]
        | Uncertain[MagneticFluxDensity]
        | MagneticFluxDensity,
    ) -> UncertainArray[Frequency]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[SpecificCharge],
        other: QuantityArray[Mass] | Uncertain[Mass] | Mass,
    ) -> UncertainArray[Charge]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[SpecificCharge],
        other: QuantityArray[MassFlowRate] | Uncertain[MassFlowRate] | MassFlowRate,
    ) -> UncertainArray[Current]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[SpecificCharge],
        other: QuantityArray[MolarMass] | Uncertain[MolarMass] | MolarMass,
    ) -> UncertainArray[MolarCharge]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[SpecificCharge],
        other: QuantityArray[Proportion] | Uncertain[Proportion] | Proportion,
    ) -> UncertainArray[SpecificCharge]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[SpecificCurrent],
        other: QuantityArray[ElectricFieldStrength]
        | Uncertain[ElectricFieldStrength]
        | ElectricFieldStrength,
    ) -> UncertainArray[Jerk]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[SpecificCurrent],
        other: QuantityArray[Mass] | Uncertain[Mass] | Mass,
    ) -> UncertainArray[Current]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[SpecificCurrent],
        other: QuantityArray[Proportion] | Uncertain[Proportion] | Proportion,
    ) -> UncertainArray[SpecificCurrent]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[SpecificCurrent],
        other: QuantityArray[Time] | Uncertain[Time] | Time,
    ) -> UncertainArray[SpecificCharge]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[SpecificCurrent],
        other: QuantityArray[Voltage] | Uncertain[Voltage] | Voltage,
    ) -> UncertainArray[SpecificPower]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[SpecificEnergy],
        other: QuantityArray[Density] | Uncertain[Density] | Density,
    ) -> UncertainArray[EnergyDensity]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[SpecificEnergy],
        other: QuantityArray[Frequency] | Uncertain[Frequency] | Frequency,
    ) -> UncertainArray[SpecificPower]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[SpecificEnergy],
        other: QuantityArray[Mass] | Uncertain[Mass] | Mass,
    ) -> UncertainArray[Energy]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[SpecificEnergy],
        other: QuantityArray[MassFlowRate] | Uncertain[MassFlowRate] | MassFlowRate,
    ) -> UncertainArray[Power]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[SpecificEnergy],
        other: QuantityArray[MolarMass] | Uncertain[MolarMass] | MolarMass,
    ) -> UncertainArray[MolarEnergy]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[SpecificEnergy],
        other: QuantityArray[Proportion] | Uncertain[Proportion] | Proportion,
    ) -> UncertainArray[SpecificEnergy]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[SpecificEnergy],
        other: QuantityArray[ReciprocalTemperature]
        | Uncertain[ReciprocalTemperature]
        | ReciprocalTemperature,
    ) -> UncertainArray[SpecificHeatCapacity]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[SpecificEnergy],
        other: QuantityArray[Time] | Uncertain[Time] | Time,
    ) -> UncertainArray[KinematicViscosity]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[SpecificEnergy],
        other: QuantityArray[TimeSquared] | Uncertain[TimeSquared] | TimeSquared,
    ) -> UncertainArray[Area]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[SpecificEntropy],
        other: QuantityArray[Mass] | Uncertain[Mass] | Mass,
    ) -> UncertainArray[Entropy]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[SpecificEntropy],
        other: QuantityArray[Proportion] | Uncertain[Proportion] | Proportion,
    ) -> UncertainArray[SpecificEntropy]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[SpecificHeatCapacity],
        other: QuantityArray[DynamicViscosity]
        | Uncertain[DynamicViscosity]
        | DynamicViscosity,
    ) -> UncertainArray[ThermalConductivity]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[SpecificHeatCapacity],
        other: QuantityArray[HeatingRate] | Uncertain[HeatingRate] | HeatingRate,
    ) -> UncertainArray[SpecificPower]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[SpecificHeatCapacity],
        other: QuantityArray[Mass] | Uncertain[Mass] | Mass,
    ) -> UncertainArray[HeatCapacity]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[SpecificHeatCapacity],
        other: QuantityArray[MassFlowRate] | Uncertain[MassFlowRate] | MassFlowRate,
    ) -> UncertainArray[ThermalConductance]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[SpecificHeatCapacity],
        other: QuantityArray[MolarMass] | Uncertain[MolarMass] | MolarMass,
    ) -> UncertainArray[MolarHeatCapacity]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[SpecificHeatCapacity],
        other: QuantityArray[Proportion] | Uncertain[Proportion] | Proportion,
    ) -> UncertainArray[SpecificHeatCapacity]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[SpecificHeatCapacity],
        other: QuantityArray[TemperatureDelta]
        | Uncertain[TemperatureDelta]
        | TemperatureDelta,
    ) -> UncertainArray[SpecificEnergy]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[SpecificHeatCapacity],
        other: QuantityArray[TemperatureGradient]
        | Uncertain[TemperatureGradient]
        | TemperatureGradient,
    ) -> UncertainArray[Acceleration]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[SpecificPower],
        other: QuantityArray[Mass] | Uncertain[Mass] | Mass,
    ) -> UncertainArray[Power]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[SpecificPower],
        other: QuantityArray[Proportion] | Uncertain[Proportion] | Proportion,
    ) -> UncertainArray[SpecificPower]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[SpecificPower],
        other: QuantityArray[Time] | Uncertain[Time] | Time,
    ) -> UncertainArray[SpecificEnergy]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[SpecificPower],
        other: QuantityArray[TimeCubed] | Uncertain[TimeCubed] | TimeCubed,
    ) -> UncertainArray[Area]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[SpecificPower],
        other: QuantityArray[TimeSquared] | Uncertain[TimeSquared] | TimeSquared,
    ) -> UncertainArray[KinematicViscosity]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Stress],
        other: QuantityArray[Proportion] | Uncertain[Proportion] | Proportion,
    ) -> UncertainArray[Stress]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Stress],
        other: QuantityArray[Time] | Uncertain[Time] | Time,
    ) -> UncertainArray[DynamicViscosity]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[SurfaceActivity],
        other: QuantityArray[Area] | Uncertain[Area] | Area,
    ) -> UncertainArray[Activity]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[SurfaceActivity],
        other: QuantityArray[Charge] | Uncertain[Charge] | Charge,
    ) -> UncertainArray[CurrentDensity]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[SurfaceActivity],
        other: QuantityArray[Energy] | Uncertain[Energy] | Energy,
    ) -> UncertainArray[HeatFlux]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[SurfaceActivity],
        other: QuantityArray[FirstMomentOfMass]
        | Uncertain[FirstMomentOfMass]
        | FirstMomentOfMass,
    ) -> UncertainArray[DynamicViscosity]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[SurfaceActivity],
        other: QuantityArray[LuminousEnergy]
        | Uncertain[LuminousEnergy]
        | LuminousEnergy,
    ) -> UncertainArray[Illuminance]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[SurfaceActivity],
        other: QuantityArray[Proportion] | Uncertain[Proportion] | Proportion,
    ) -> UncertainArray[SurfaceActivity]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[SurfaceActivity],
        other: QuantityArray[Volume] | Uncertain[Volume] | Volume,
    ) -> UncertainArray[Velocity]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[SurfaceActivity],
        other: QuantityArray[VolumetricFlowRate]
        | Uncertain[VolumetricFlowRate]
        | VolumetricFlowRate,
    ) -> UncertainArray[Acceleration]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[SurfaceChargeDensity],
        other: QuantityArray[Area] | Uncertain[Area] | Area,
    ) -> UncertainArray[Charge]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[SurfaceChargeDensity],
        other: QuantityArray[Frequency] | Uncertain[Frequency] | Frequency,
    ) -> UncertainArray[CurrentDensity]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[SurfaceChargeDensity],
        other: QuantityArray[KinematicViscosity]
        | Uncertain[KinematicViscosity]
        | KinematicViscosity,
    ) -> UncertainArray[Current]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[SurfaceChargeDensity],
        other: QuantityArray[Length] | Uncertain[Length] | Length,
    ) -> UncertainArray[LinearChargeDensity]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[SurfaceChargeDensity],
        other: QuantityArray[MagneticFlux] | Uncertain[MagneticFlux] | MagneticFlux,
    ) -> UncertainArray[MassFlowRate]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[SurfaceChargeDensity],
        other: QuantityArray[Proportion] | Uncertain[Proportion] | Proportion,
    ) -> UncertainArray[SurfaceChargeDensity]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[SurfaceChargeDensity],
        other: QuantityArray[Resistance] | Uncertain[Resistance] | Resistance,
    ) -> UncertainArray[MagneticFluxDensity]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[SurfaceChargeDensity],
        other: QuantityArray[Velocity] | Uncertain[Velocity] | Velocity,
    ) -> UncertainArray[MagneticFieldStrength]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[SurfaceChargeDensity],
        other: QuantityArray[Voltage] | Uncertain[Voltage] | Voltage,
    ) -> UncertainArray[SurfaceTension]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[SurfaceTension],
        other: QuantityArray[Area] | Uncertain[Area] | Area,
    ) -> UncertainArray[Energy]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[SurfaceTension],
        other: QuantityArray[Frequency] | Uncertain[Frequency] | Frequency,
    ) -> UncertainArray[HeatFlux]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[SurfaceTension],
        other: QuantityArray[KinematicViscosity]
        | Uncertain[KinematicViscosity]
        | KinematicViscosity,
    ) -> UncertainArray[Power]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[SurfaceTension],
        other: QuantityArray[Length] | Uncertain[Length] | Length,
    ) -> UncertainArray[Force]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[SurfaceTension],
        other: QuantityArray[LuminousEfficacy]
        | Uncertain[LuminousEfficacy]
        | LuminousEfficacy,
    ) -> UncertainArray[LuminousExposure]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[SurfaceTension],
        other: QuantityArray[Proportion] | Uncertain[Proportion] | Proportion,
    ) -> UncertainArray[SurfaceTension]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[SurfaceTension],
        other: QuantityArray[Time] | Uncertain[Time] | Time,
    ) -> UncertainArray[MassFlowRate]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[SurfaceTension],
        other: QuantityArray[TimeSquared] | Uncertain[TimeSquared] | TimeSquared,
    ) -> UncertainArray[Mass]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[TemperatureDelta],
        other: QuantityArray[Frequency] | Uncertain[Frequency] | Frequency,
    ) -> UncertainArray[HeatingRate]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[TemperatureDelta],
        other: QuantityArray[HeatCapacity] | Uncertain[HeatCapacity] | HeatCapacity,
    ) -> UncertainArray[Energy]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[TemperatureDelta],
        other: QuantityArray[Length] | Uncertain[Length] | Length,
    ) -> UncertainArray[LengthTemperature]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[TemperatureDelta],
        other: QuantityArray[MolarHeatCapacity]
        | Uncertain[MolarHeatCapacity]
        | MolarHeatCapacity,
    ) -> UncertainArray[MolarEnergy]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[TemperatureDelta],
        other: QuantityArray[Proportion] | Uncertain[Proportion] | Proportion,
    ) -> UncertainArray[TemperatureDelta]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[TemperatureDelta],
        other: QuantityArray[SpecificHeatCapacity]
        | Uncertain[SpecificHeatCapacity]
        | SpecificHeatCapacity,
    ) -> UncertainArray[SpecificEnergy]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[TemperatureDelta],
        other: QuantityArray[ThermalConductance]
        | Uncertain[ThermalConductance]
        | ThermalConductance,
    ) -> UncertainArray[Power]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[TemperatureGradient],
        other: QuantityArray[Area] | Uncertain[Area] | Area,
    ) -> UncertainArray[LengthTemperature]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[TemperatureGradient],
        other: QuantityArray[HeatCapacity] | Uncertain[HeatCapacity] | HeatCapacity,
    ) -> UncertainArray[Force]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[TemperatureGradient],
        other: QuantityArray[Length] | Uncertain[Length] | Length,
    ) -> UncertainArray[TemperatureDelta]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[TemperatureGradient],
        other: QuantityArray[Proportion] | Uncertain[Proportion] | Proportion,
    ) -> UncertainArray[TemperatureGradient]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[TemperatureGradient],
        other: QuantityArray[SpecificHeatCapacity]
        | Uncertain[SpecificHeatCapacity]
        | SpecificHeatCapacity,
    ) -> UncertainArray[Acceleration]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[TemperatureGradient],
        other: QuantityArray[ThermalConductivity]
        | Uncertain[ThermalConductivity]
        | ThermalConductivity,
    ) -> UncertainArray[HeatFlux]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[TemperatureGradient],
        other: QuantityArray[Velocity] | Uncertain[Velocity] | Velocity,
    ) -> UncertainArray[HeatingRate]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[ThermalConductance],
        other: QuantityArray[Proportion] | Uncertain[Proportion] | Proportion,
    ) -> UncertainArray[ThermalConductance]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[ThermalConductance],
        other: QuantityArray[TemperatureDelta]
        | Uncertain[TemperatureDelta]
        | TemperatureDelta,
    ) -> UncertainArray[Power]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[ThermalConductance],
        other: QuantityArray[Time] | Uncertain[Time] | Time,
    ) -> UncertainArray[HeatCapacity]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[ThermalConductivity],
        other: QuantityArray[Length] | Uncertain[Length] | Length,
    ) -> UncertainArray[ThermalConductance]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[ThermalConductivity],
        other: QuantityArray[LengthTemperature]
        | Uncertain[LengthTemperature]
        | LengthTemperature,
    ) -> UncertainArray[Power]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[ThermalConductivity],
        other: QuantityArray[Proportion] | Uncertain[Proportion] | Proportion,
    ) -> UncertainArray[ThermalConductivity]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[ThermalConductivity],
        other: QuantityArray[TemperatureGradient]
        | Uncertain[TemperatureGradient]
        | TemperatureGradient,
    ) -> UncertainArray[HeatFlux]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[ThermalResistance],
        other: QuantityArray[HeatCapacity] | Uncertain[HeatCapacity] | HeatCapacity,
    ) -> UncertainArray[Time]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[ThermalResistance],
        other: QuantityArray[Power] | Uncertain[Power] | Power,
    ) -> UncertainArray[TemperatureDelta]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[ThermalResistance],
        other: QuantityArray[Proportion] | Uncertain[Proportion] | Proportion,
    ) -> UncertainArray[ThermalResistance]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Time],
        other: QuantityArray[AbsorbedDoseRate]
        | Uncertain[AbsorbedDoseRate]
        | AbsorbedDoseRate,
    ) -> UncertainArray[AbsorbedDose]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Time],
        other: QuantityArray[Acceleration] | Uncertain[Acceleration] | Acceleration,
    ) -> UncertainArray[Velocity]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Time],
        other: QuantityArray[AngularAcceleration]
        | Uncertain[AngularAcceleration]
        | AngularAcceleration,
    ) -> UncertainArray[AngularVelocity]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Time],
        other: QuantityArray[AngularJerk] | Uncertain[AngularJerk] | AngularJerk,
    ) -> UncertainArray[AngularAcceleration]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Time],
        other: QuantityArray[AngularVelocity]
        | Uncertain[AngularVelocity]
        | AngularVelocity,
    ) -> UncertainArray[AngularDisplacement]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Time],
        other: QuantityArray[Conductance] | Uncertain[Conductance] | Conductance,
    ) -> UncertainArray[Capacitance]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Time],
        other: QuantityArray[Current] | Uncertain[Current] | Current,
    ) -> UncertainArray[Charge]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Time],
        other: QuantityArray[CurrentDensity]
        | Uncertain[CurrentDensity]
        | CurrentDensity,
    ) -> UncertainArray[SurfaceChargeDensity]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Time],
        other: QuantityArray[DataRate] | Uncertain[DataRate] | DataRate,
    ) -> UncertainArray[Data]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Time],
        other: QuantityArray[ElectricalConductivity]
        | Uncertain[ElectricalConductivity]
        | ElectricalConductivity,
    ) -> UncertainArray[Permittivity]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Time],
        other: QuantityArray[EnergyDensity]
        | QuantityArray[Pressure]
        | QuantityArray[Stress]
        | Uncertain[EnergyDensity]
        | EnergyDensity
        | Uncertain[Pressure]
        | Pressure
        | Uncertain[Stress]
        | Stress,
    ) -> UncertainArray[DynamicViscosity]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Time],
        other: QuantityArray[EquivalentDoseRate]
        | Uncertain[EquivalentDoseRate]
        | EquivalentDoseRate,
    ) -> UncertainArray[EquivalentDose]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Time],
        other: QuantityArray[ExposureRate] | Uncertain[ExposureRate] | ExposureRate,
    ) -> UncertainArray[Exposure]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Time],
        other: QuantityArray[Force] | Uncertain[Force] | Force,
    ) -> UncertainArray[Impulse]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Time],
        other: QuantityArray[HeatFlux] | Uncertain[HeatFlux] | HeatFlux,
    ) -> UncertainArray[Fluence]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Time],
        other: QuantityArray[HeatingRate] | Uncertain[HeatingRate] | HeatingRate,
    ) -> UncertainArray[TemperatureDelta]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Time],
        other: QuantityArray[Illuminance] | Uncertain[Illuminance] | Illuminance,
    ) -> UncertainArray[LuminousExposure]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Time],
        other: QuantityArray[Impulse]
        | QuantityArray[Momentum]
        | Uncertain[Impulse]
        | Impulse
        | Uncertain[Momentum]
        | Momentum,
    ) -> UncertainArray[FirstMomentOfMass]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Time],
        other: QuantityArray[Jerk] | Uncertain[Jerk] | Jerk,
    ) -> UncertainArray[Acceleration]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Time],
        other: QuantityArray[KinematicViscosity]
        | Uncertain[KinematicViscosity]
        | KinematicViscosity,
    ) -> UncertainArray[Area]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Time],
        other: QuantityArray[LuminousFlux] | Uncertain[LuminousFlux] | LuminousFlux,
    ) -> UncertainArray[LuminousEnergy]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Time],
        other: QuantityArray[MagneticFieldStrength]
        | Uncertain[MagneticFieldStrength]
        | MagneticFieldStrength,
    ) -> UncertainArray[LinearChargeDensity]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Time],
        other: QuantityArray[MassFlowRate] | Uncertain[MassFlowRate] | MassFlowRate,
    ) -> UncertainArray[Mass]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Time],
        other: QuantityArray[MolarFlowRate] | Uncertain[MolarFlowRate] | MolarFlowRate,
    ) -> UncertainArray[AmountOfSubstance]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Time],
        other: QuantityArray[Power] | Uncertain[Power] | Power,
    ) -> UncertainArray[Energy]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Time],
        other: QuantityArray[Proportion] | Uncertain[Proportion] | Proportion,
    ) -> UncertainArray[Time]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Time],
        other: QuantityArray[Resistance] | Uncertain[Resistance] | Resistance,
    ) -> UncertainArray[Inductance]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Time],
        other: QuantityArray[ResistancePerLength]
        | Uncertain[ResistancePerLength]
        | ResistancePerLength,
    ) -> UncertainArray[Permeability]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Time],
        other: QuantityArray[Snap] | Uncertain[Snap] | Snap,
    ) -> UncertainArray[Jerk]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Time],
        other: QuantityArray[SpecificCurrent]
        | Uncertain[SpecificCurrent]
        | SpecificCurrent,
    ) -> UncertainArray[SpecificCharge]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Time],
        other: QuantityArray[SpecificEnergy]
        | QuantityArray[VelocitySquared]
        | Uncertain[SpecificEnergy]
        | SpecificEnergy
        | Uncertain[VelocitySquared]
        | VelocitySquared,
    ) -> UncertainArray[KinematicViscosity]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Time],
        other: QuantityArray[SpecificPower] | Uncertain[SpecificPower] | SpecificPower,
    ) -> UncertainArray[SpecificEnergy]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Time],
        other: QuantityArray[SurfaceTension]
        | Uncertain[SurfaceTension]
        | SurfaceTension,
    ) -> UncertainArray[MassFlowRate]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Time],
        other: QuantityArray[ThermalConductance]
        | Uncertain[ThermalConductance]
        | ThermalConductance,
    ) -> UncertainArray[HeatCapacity]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Time],
        other: QuantityArray[Time] | Uncertain[Time] | Time,
    ) -> UncertainArray[TimeSquared]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Time],
        other: QuantityArray[TimeCubed] | Uncertain[TimeCubed] | TimeCubed,
    ) -> UncertainArray[TimeFourthPower]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Time],
        other: QuantityArray[TimeSquared] | Uncertain[TimeSquared] | TimeSquared,
    ) -> UncertainArray[TimeCubed]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Time],
        other: QuantityArray[Torque] | Uncertain[Torque] | Torque,
    ) -> UncertainArray[AngularMomentum]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Time],
        other: QuantityArray[Velocity] | Uncertain[Velocity] | Velocity,
    ) -> UncertainArray[Length]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Time],
        other: QuantityArray[Voltage] | Uncertain[Voltage] | Voltage,
    ) -> UncertainArray[MagneticFlux]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Time],
        other: QuantityArray[VolumetricFlowRate]
        | Uncertain[VolumetricFlowRate]
        | VolumetricFlowRate,
    ) -> UncertainArray[Volume]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[TimeCubed],
        other: QuantityArray[AngularJerk] | Uncertain[AngularJerk] | AngularJerk,
    ) -> UncertainArray[AngularDisplacement]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[TimeCubed],
        other: QuantityArray[Frequency] | Uncertain[Frequency] | Frequency,
    ) -> UncertainArray[TimeSquared]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[TimeCubed],
        other: QuantityArray[HeatFlux] | Uncertain[HeatFlux] | HeatFlux,
    ) -> UncertainArray[Mass]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[TimeCubed],
        other: QuantityArray[Jerk] | Uncertain[Jerk] | Jerk,
    ) -> UncertainArray[Length]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[TimeCubed],
        other: QuantityArray[Proportion] | Uncertain[Proportion] | Proportion,
    ) -> UncertainArray[TimeCubed]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[TimeCubed],
        other: QuantityArray[Snap] | Uncertain[Snap] | Snap,
    ) -> UncertainArray[Velocity]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[TimeCubed],
        other: QuantityArray[SpecificPower] | Uncertain[SpecificPower] | SpecificPower,
    ) -> UncertainArray[Area]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[TimeCubed],
        other: QuantityArray[Time] | Uncertain[Time] | Time,
    ) -> UncertainArray[TimeFourthPower]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[TimeFourthPower],
        other: QuantityArray[Frequency] | Uncertain[Frequency] | Frequency,
    ) -> UncertainArray[TimeCubed]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[TimeFourthPower],
        other: QuantityArray[Proportion] | Uncertain[Proportion] | Proportion,
    ) -> UncertainArray[TimeFourthPower]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[TimeFourthPower],
        other: QuantityArray[Snap] | Uncertain[Snap] | Snap,
    ) -> UncertainArray[Length]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[TimeSquared],
        other: QuantityArray[Acceleration] | Uncertain[Acceleration] | Acceleration,
    ) -> UncertainArray[Length]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[TimeSquared],
        other: QuantityArray[AngularAcceleration]
        | Uncertain[AngularAcceleration]
        | AngularAcceleration,
    ) -> UncertainArray[AngularDisplacement]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[TimeSquared],
        other: QuantityArray[AngularJerk] | Uncertain[AngularJerk] | AngularJerk,
    ) -> UncertainArray[AngularVelocity]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[TimeSquared],
        other: QuantityArray[Force] | Uncertain[Force] | Force,
    ) -> UncertainArray[FirstMomentOfMass]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[TimeSquared],
        other: QuantityArray[Frequency] | Uncertain[Frequency] | Frequency,
    ) -> UncertainArray[Time]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[TimeSquared],
        other: QuantityArray[HeatFlux] | Uncertain[HeatFlux] | HeatFlux,
    ) -> UncertainArray[MassFlowRate]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[TimeSquared],
        other: QuantityArray[Jerk] | Uncertain[Jerk] | Jerk,
    ) -> UncertainArray[Velocity]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[TimeSquared],
        other: QuantityArray[Proportion] | Uncertain[Proportion] | Proportion,
    ) -> UncertainArray[TimeSquared]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[TimeSquared],
        other: QuantityArray[Snap] | Uncertain[Snap] | Snap,
    ) -> UncertainArray[Acceleration]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[TimeSquared],
        other: QuantityArray[SpecificEnergy]
        | QuantityArray[VelocitySquared]
        | Uncertain[SpecificEnergy]
        | SpecificEnergy
        | Uncertain[VelocitySquared]
        | VelocitySquared,
    ) -> UncertainArray[Area]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[TimeSquared],
        other: QuantityArray[SpecificPower] | Uncertain[SpecificPower] | SpecificPower,
    ) -> UncertainArray[KinematicViscosity]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[TimeSquared],
        other: QuantityArray[SurfaceTension]
        | Uncertain[SurfaceTension]
        | SurfaceTension,
    ) -> UncertainArray[Mass]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[TimeSquared],
        other: QuantityArray[Time] | Uncertain[Time] | Time,
    ) -> UncertainArray[TimeCubed]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[TimeSquared],
        other: QuantityArray[TimeSquared] | Uncertain[TimeSquared] | TimeSquared,
    ) -> UncertainArray[TimeFourthPower]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Torque],
        other: QuantityArray[AngularDisplacement]
        | Uncertain[AngularDisplacement]
        | AngularDisplacement,
    ) -> UncertainArray[Energy]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Torque],
        other: QuantityArray[AngularVelocity]
        | Uncertain[AngularVelocity]
        | AngularVelocity,
    ) -> UncertainArray[Power]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Torque],
        other: QuantityArray[Proportion] | Uncertain[Proportion] | Proportion,
    ) -> UncertainArray[Torque]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Torque],
        other: QuantityArray[Time] | Uncertain[Time] | Time,
    ) -> UncertainArray[AngularMomentum]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Velocity],
        other: QuantityArray[Acceleration] | Uncertain[Acceleration] | Acceleration,
    ) -> UncertainArray[SpecificPower]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Velocity],
        other: QuantityArray[AngularVelocity]
        | QuantityArray[Frequency]
        | Uncertain[AngularVelocity]
        | AngularVelocity
        | Uncertain[Frequency]
        | Frequency,
    ) -> UncertainArray[Acceleration]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Velocity],
        other: QuantityArray[Area] | Uncertain[Area] | Area,
    ) -> UncertainArray[VolumetricFlowRate]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Velocity],
        other: QuantityArray[DynamicViscosity]
        | Uncertain[DynamicViscosity]
        | DynamicViscosity,
    ) -> UncertainArray[SurfaceTension]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Velocity],
        other: QuantityArray[EnergyDensity]
        | QuantityArray[Pressure]
        | Uncertain[EnergyDensity]
        | EnergyDensity
        | Uncertain[Pressure]
        | Pressure,
    ) -> UncertainArray[HeatFlux]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Velocity],
        other: QuantityArray[Force] | Uncertain[Force] | Force,
    ) -> UncertainArray[Power]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Velocity],
        other: QuantityArray[Impulse]
        | QuantityArray[Momentum]
        | Uncertain[Impulse]
        | Impulse
        | Uncertain[Momentum]
        | Momentum,
    ) -> UncertainArray[Energy]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Velocity],
        other: QuantityArray[Inductance] | Uncertain[Inductance] | Inductance,
    ) -> UncertainArray[ElectricalResistivity]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Velocity],
        other: QuantityArray[Length] | Uncertain[Length] | Length,
    ) -> UncertainArray[KinematicViscosity]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Velocity],
        other: QuantityArray[LinearChargeDensity]
        | Uncertain[LinearChargeDensity]
        | LinearChargeDensity,
    ) -> UncertainArray[Current]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Velocity],
        other: QuantityArray[MagneticFluxDensity]
        | Uncertain[MagneticFluxDensity]
        | MagneticFluxDensity,
    ) -> UncertainArray[ElectricFieldStrength]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Velocity],
        other: QuantityArray[Mass] | Uncertain[Mass] | Mass,
    ) -> UncertainArray[Momentum]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Velocity],
        other: QuantityArray[MassFlowRate] | Uncertain[MassFlowRate] | MassFlowRate,
    ) -> UncertainArray[Force]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Velocity],
        other: QuantityArray[Permeability] | Uncertain[Permeability] | Permeability,
    ) -> UncertainArray[Resistance]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Velocity],
        other: QuantityArray[Permittivity] | Uncertain[Permittivity] | Permittivity,
    ) -> UncertainArray[Conductance]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Velocity],
        other: QuantityArray[Proportion] | Uncertain[Proportion] | Proportion,
    ) -> UncertainArray[Velocity]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Velocity],
        other: QuantityArray[SurfaceChargeDensity]
        | Uncertain[SurfaceChargeDensity]
        | SurfaceChargeDensity,
    ) -> UncertainArray[MagneticFieldStrength]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Velocity],
        other: QuantityArray[TemperatureGradient]
        | Uncertain[TemperatureGradient]
        | TemperatureGradient,
    ) -> UncertainArray[HeatingRate]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Velocity],
        other: QuantityArray[Time] | Uncertain[Time] | Time,
    ) -> UncertainArray[Length]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Velocity],
        other: QuantityArray[Velocity] | Uncertain[Velocity] | Velocity,
    ) -> UncertainArray[VelocitySquared]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Velocity],
        other: QuantityArray[VolumeChargeDensity]
        | Uncertain[VolumeChargeDensity]
        | VolumeChargeDensity,
    ) -> UncertainArray[CurrentDensity]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[VelocitySquared],
        other: QuantityArray[Density] | Uncertain[Density] | Density,
    ) -> UncertainArray[Pressure]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[VelocitySquared],
        other: QuantityArray[Frequency] | Uncertain[Frequency] | Frequency,
    ) -> UncertainArray[SpecificPower]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[VelocitySquared],
        other: QuantityArray[Mass] | Uncertain[Mass] | Mass,
    ) -> UncertainArray[Energy]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[VelocitySquared],
        other: QuantityArray[MassFlowRate] | Uncertain[MassFlowRate] | MassFlowRate,
    ) -> UncertainArray[Power]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[VelocitySquared],
        other: QuantityArray[MolarMass] | Uncertain[MolarMass] | MolarMass,
    ) -> UncertainArray[MolarEnergy]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[VelocitySquared],
        other: QuantityArray[Proportion] | Uncertain[Proportion] | Proportion,
    ) -> UncertainArray[VelocitySquared]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[VelocitySquared],
        other: QuantityArray[ReciprocalTemperature]
        | Uncertain[ReciprocalTemperature]
        | ReciprocalTemperature,
    ) -> UncertainArray[SpecificHeatCapacity]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[VelocitySquared],
        other: QuantityArray[Time] | Uncertain[Time] | Time,
    ) -> UncertainArray[KinematicViscosity]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[VelocitySquared],
        other: QuantityArray[TimeSquared] | Uncertain[TimeSquared] | TimeSquared,
    ) -> UncertainArray[Area]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Voltage],
        other: QuantityArray[Capacitance] | Uncertain[Capacitance] | Capacitance,
    ) -> UncertainArray[Charge]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Voltage],
        other: QuantityArray[Charge] | Uncertain[Charge] | Charge,
    ) -> UncertainArray[Energy]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Voltage],
        other: QuantityArray[Conductance] | Uncertain[Conductance] | Conductance,
    ) -> UncertainArray[Current]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Voltage],
        other: QuantityArray[Current] | Uncertain[Current] | Current,
    ) -> UncertainArray[Power]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Voltage],
        other: QuantityArray[CurrentDensity]
        | Uncertain[CurrentDensity]
        | CurrentDensity,
    ) -> UncertainArray[HeatFlux]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Voltage],
        other: QuantityArray[ElectricalConductivity]
        | Uncertain[ElectricalConductivity]
        | ElectricalConductivity,
    ) -> UncertainArray[MagneticFieldStrength]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Voltage],
        other: QuantityArray[LinearChargeDensity]
        | Uncertain[LinearChargeDensity]
        | LinearChargeDensity,
    ) -> UncertainArray[Force]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Voltage],
        other: QuantityArray[MolarCharge] | Uncertain[MolarCharge] | MolarCharge,
    ) -> UncertainArray[MolarEnergy]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Voltage],
        other: QuantityArray[Permittivity] | Uncertain[Permittivity] | Permittivity,
    ) -> UncertainArray[LinearChargeDensity]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Voltage],
        other: QuantityArray[Proportion] | Uncertain[Proportion] | Proportion,
    ) -> UncertainArray[Voltage]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Voltage],
        other: QuantityArray[SpecificCurrent]
        | Uncertain[SpecificCurrent]
        | SpecificCurrent,
    ) -> UncertainArray[SpecificPower]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Voltage],
        other: QuantityArray[SurfaceChargeDensity]
        | Uncertain[SurfaceChargeDensity]
        | SurfaceChargeDensity,
    ) -> UncertainArray[SurfaceTension]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Voltage],
        other: QuantityArray[Time] | Uncertain[Time] | Time,
    ) -> UncertainArray[MagneticFlux]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Voltage],
        other: QuantityArray[Voltage] | Uncertain[Voltage] | Voltage,
    ) -> UncertainArray[VoltageSquared]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[VoltageSquared],
        other: QuantityArray[Capacitance] | Uncertain[Capacitance] | Capacitance,
    ) -> UncertainArray[Energy]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[VoltageSquared],
        other: QuantityArray[Conductance] | Uncertain[Conductance] | Conductance,
    ) -> UncertainArray[Power]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[VoltageSquared],
        other: QuantityArray[Permittivity] | Uncertain[Permittivity] | Permittivity,
    ) -> UncertainArray[Force]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[VoltageSquared],
        other: QuantityArray[Proportion] | Uncertain[Proportion] | Proportion,
    ) -> UncertainArray[VoltageSquared]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Volume],
        other: QuantityArray[ActivityConcentration]
        | Uncertain[ActivityConcentration]
        | ActivityConcentration,
    ) -> UncertainArray[Activity]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Volume],
        other: QuantityArray[Density] | Uncertain[Density] | Density,
    ) -> UncertainArray[Mass]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Volume],
        other: QuantityArray[EnergyDensity]
        | QuantityArray[Pressure]
        | Uncertain[EnergyDensity]
        | EnergyDensity
        | Uncertain[Pressure]
        | Pressure,
    ) -> UncertainArray[Energy]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Volume],
        other: QuantityArray[EntitiesPerAmount]
        | Uncertain[EntitiesPerAmount]
        | EntitiesPerAmount,
    ) -> UncertainArray[MolarVolume]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Volume],
        other: QuantityArray[Frequency] | Uncertain[Frequency] | Frequency,
    ) -> UncertainArray[VolumetricFlowRate]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Volume],
        other: QuantityArray[MolarConcentration]
        | Uncertain[MolarConcentration]
        | MolarConcentration,
    ) -> UncertainArray[AmountOfSubstance]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Volume],
        other: QuantityArray[Proportion] | Uncertain[Proportion] | Proportion,
    ) -> UncertainArray[Volume]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Volume],
        other: QuantityArray[SurfaceActivity]
        | Uncertain[SurfaceActivity]
        | SurfaceActivity,
    ) -> UncertainArray[Velocity]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[Volume],
        other: QuantityArray[VolumeChargeDensity]
        | Uncertain[VolumeChargeDensity]
        | VolumeChargeDensity,
    ) -> UncertainArray[Charge]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[VolumeChargeDensity],
        other: QuantityArray[Area] | Uncertain[Area] | Area,
    ) -> UncertainArray[LinearChargeDensity]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[VolumeChargeDensity],
        other: QuantityArray[ElectricalResistivity]
        | Uncertain[ElectricalResistivity]
        | ElectricalResistivity,
    ) -> UncertainArray[MagneticFluxDensity]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[VolumeChargeDensity],
        other: QuantityArray[KinematicViscosity]
        | Uncertain[KinematicViscosity]
        | KinematicViscosity,
    ) -> UncertainArray[MagneticFieldStrength]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[VolumeChargeDensity],
        other: QuantityArray[Length] | Uncertain[Length] | Length,
    ) -> UncertainArray[SurfaceChargeDensity]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[VolumeChargeDensity],
        other: QuantityArray[MagneticFlux] | Uncertain[MagneticFlux] | MagneticFlux,
    ) -> UncertainArray[DynamicViscosity]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[VolumeChargeDensity],
        other: QuantityArray[MolarVolume] | Uncertain[MolarVolume] | MolarVolume,
    ) -> UncertainArray[MolarCharge]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[VolumeChargeDensity],
        other: QuantityArray[Proportion] | Uncertain[Proportion] | Proportion,
    ) -> UncertainArray[VolumeChargeDensity]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[VolumeChargeDensity],
        other: QuantityArray[Velocity] | Uncertain[Velocity] | Velocity,
    ) -> UncertainArray[CurrentDensity]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[VolumeChargeDensity],
        other: QuantityArray[Volume] | Uncertain[Volume] | Volume,
    ) -> UncertainArray[Charge]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[VolumeChargeDensity],
        other: QuantityArray[VolumetricFlowRate]
        | Uncertain[VolumetricFlowRate]
        | VolumetricFlowRate,
    ) -> UncertainArray[Current]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[VolumetricFlowRate],
        other: QuantityArray[Density] | Uncertain[Density] | Density,
    ) -> UncertainArray[MassFlowRate]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[VolumetricFlowRate],
        other: QuantityArray[DynamicViscosity]
        | Uncertain[DynamicViscosity]
        | DynamicViscosity,
    ) -> UncertainArray[Energy]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[VolumetricFlowRate],
        other: QuantityArray[EnergyDensity]
        | QuantityArray[Pressure]
        | Uncertain[EnergyDensity]
        | EnergyDensity
        | Uncertain[Pressure]
        | Pressure,
    ) -> UncertainArray[Power]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[VolumetricFlowRate],
        other: QuantityArray[MolarConcentration]
        | Uncertain[MolarConcentration]
        | MolarConcentration,
    ) -> UncertainArray[MolarFlowRate]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[VolumetricFlowRate],
        other: QuantityArray[Proportion] | Uncertain[Proportion] | Proportion,
    ) -> UncertainArray[VolumetricFlowRate]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[VolumetricFlowRate],
        other: QuantityArray[SurfaceActivity]
        | Uncertain[SurfaceActivity]
        | SurfaceActivity,
    ) -> UncertainArray[Acceleration]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[VolumetricFlowRate],
        other: QuantityArray[Time] | Uncertain[Time] | Time,
    ) -> UncertainArray[Volume]: ...
    @overload
    def __rmul__(
        self: _UncertainArrayOperators[VolumetricFlowRate],
        other: QuantityArray[VolumeChargeDensity]
        | Uncertain[VolumeChargeDensity]
        | VolumeChargeDensity,
    ) -> UncertainArray[Current]: ...
    @overload
    def __rmul__(self, other: Numeric | Proportion) -> Self: ...
    def __rmul__(self, other: Any) -> Any:
        return self._operate("__rmul__", other)

    @overload  # type: ignore[performance-limit, unused-ignore]
    def __rtruediv__(
        self: _UncertainArrayOperators[AbsorbedDose],
        other: QuantityArray[AbsorbedDose] | Uncertain[AbsorbedDose] | AbsorbedDose,
    ) -> UncertainArray[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[AbsorbedDoseRate],
        other: QuantityArray[AbsorbedDose] | Uncertain[AbsorbedDose] | AbsorbedDose,
    ) -> UncertainArray[Time]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[AbsorbedDoseRate],
        other: QuantityArray[AbsorbedDoseRate]
        | Uncertain[AbsorbedDoseRate]
        | AbsorbedDoseRate,
    ) -> UncertainArray[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Acceleration],
        other: QuantityArray[Acceleration] | Uncertain[Acceleration] | Acceleration,
    ) -> UncertainArray[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Acceleration],
        other: QuantityArray[Energy] | Uncertain[Energy] | Energy,
    ) -> UncertainArray[FirstMomentOfMass]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Acceleration],
        other: QuantityArray[Force] | Uncertain[Force] | Force,
    ) -> UncertainArray[Mass]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Acceleration],
        other: QuantityArray[HeatFlux] | Uncertain[HeatFlux] | HeatFlux,
    ) -> UncertainArray[DynamicViscosity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Acceleration],
        other: QuantityArray[Jerk] | Uncertain[Jerk] | Jerk,
    ) -> UncertainArray[Frequency]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Acceleration],
        other: QuantityArray[Length] | Uncertain[Length] | Length,
    ) -> UncertainArray[TimeSquared]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Acceleration],
        other: QuantityArray[SpecificEnergy]
        | QuantityArray[VelocitySquared]
        | Uncertain[SpecificEnergy]
        | SpecificEnergy
        | Uncertain[VelocitySquared]
        | VelocitySquared,
    ) -> UncertainArray[Length]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Acceleration],
        other: QuantityArray[SpecificPower] | Uncertain[SpecificPower] | SpecificPower,
    ) -> UncertainArray[Velocity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Acceleration],
        other: QuantityArray[Velocity] | Uncertain[Velocity] | Velocity,
    ) -> UncertainArray[Time]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Activity],
        other: QuantityArray[Activity] | Uncertain[Activity] | Activity,
    ) -> UncertainArray[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[ActivityConcentration],
        other: QuantityArray[Activity]
        | QuantityArray[Frequency]
        | Uncertain[Activity]
        | Activity
        | Uncertain[Frequency]
        | Frequency,
    ) -> UncertainArray[Volume]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[ActivityConcentration],
        other: QuantityArray[ActivityConcentration]
        | Uncertain[ActivityConcentration]
        | ActivityConcentration,
    ) -> UncertainArray[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[ActivityConcentration],
        other: QuantityArray[SurfaceActivity]
        | Uncertain[SurfaceActivity]
        | SurfaceActivity,
    ) -> UncertainArray[Length]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[AmountOfSubstance],
        other: QuantityArray[AmountOfSubstance]
        | Uncertain[AmountOfSubstance]
        | AmountOfSubstance,
    ) -> UncertainArray[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[AmountOfSubstance],
        other: QuantityArray[Charge] | Uncertain[Charge] | Charge,
    ) -> UncertainArray[MolarCharge]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[AmountOfSubstance],
        other: QuantityArray[Energy] | Uncertain[Energy] | Energy,
    ) -> UncertainArray[MolarEnergy]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[AmountOfSubstance],
        other: QuantityArray[Entropy] | Uncertain[Entropy] | Entropy,
    ) -> UncertainArray[MolarEntropy]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[AmountOfSubstance],
        other: QuantityArray[HeatCapacity] | Uncertain[HeatCapacity] | HeatCapacity,
    ) -> UncertainArray[MolarHeatCapacity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[AmountOfSubstance],
        other: QuantityArray[Mass] | Uncertain[Mass] | Mass,
    ) -> UncertainArray[MolarMass]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[AmountOfSubstance],
        other: QuantityArray[MolarFlowRate] | Uncertain[MolarFlowRate] | MolarFlowRate,
    ) -> UncertainArray[Frequency]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[AmountOfSubstance],
        other: QuantityArray[Proportion] | Uncertain[Proportion] | Proportion,
    ) -> UncertainArray[EntitiesPerAmount]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[AmountOfSubstance],
        other: QuantityArray[Volume] | Uncertain[Volume] | Volume,
    ) -> UncertainArray[MolarVolume]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[AngularAcceleration],
        other: QuantityArray[Acceleration] | Uncertain[Acceleration] | Acceleration,
    ) -> UncertainArray[Length]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[AngularAcceleration],
        other: QuantityArray[AngularAcceleration]
        | Uncertain[AngularAcceleration]
        | AngularAcceleration,
    ) -> UncertainArray[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[AngularAcceleration],
        other: QuantityArray[AngularDisplacement]
        | Uncertain[AngularDisplacement]
        | AngularDisplacement,
    ) -> UncertainArray[TimeSquared]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[AngularAcceleration],
        other: QuantityArray[AngularJerk] | Uncertain[AngularJerk] | AngularJerk,
    ) -> UncertainArray[Frequency]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[AngularAcceleration],
        other: QuantityArray[AngularVelocity]
        | Uncertain[AngularVelocity]
        | AngularVelocity,
    ) -> UncertainArray[Time]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[AngularAcceleration],
        other: QuantityArray[AngularVelocitySquared]
        | Uncertain[AngularVelocitySquared]
        | AngularVelocitySquared,
    ) -> UncertainArray[AngularDisplacement]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[AngularAcceleration],
        other: QuantityArray[Power] | Uncertain[Power] | Power,
    ) -> UncertainArray[AngularMomentum]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[AngularAcceleration],
        other: QuantityArray[Torque] | Uncertain[Torque] | Torque,
    ) -> UncertainArray[MomentOfInertia]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[AngularDisplacement],
        other: QuantityArray[AngularDisplacement]
        | Uncertain[AngularDisplacement]
        | AngularDisplacement,
    ) -> UncertainArray[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[AngularDisplacement],
        other: QuantityArray[AngularVelocity]
        | Uncertain[AngularVelocity]
        | AngularVelocity,
    ) -> UncertainArray[Frequency]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[AngularDisplacement],
        other: QuantityArray[AngularVelocitySquared]
        | Uncertain[AngularVelocitySquared]
        | AngularVelocitySquared,
    ) -> UncertainArray[AngularAcceleration]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[AngularDisplacement],
        other: QuantityArray[Energy] | Uncertain[Energy] | Energy,
    ) -> UncertainArray[Torque]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[AngularDisplacement],
        other: QuantityArray[Length] | Uncertain[Length] | Length,
    ) -> UncertainArray[Length]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[AngularJerk],
        other: QuantityArray[AngularAcceleration]
        | Uncertain[AngularAcceleration]
        | AngularAcceleration,
    ) -> UncertainArray[Time]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[AngularJerk],
        other: QuantityArray[AngularDisplacement]
        | Uncertain[AngularDisplacement]
        | AngularDisplacement,
    ) -> UncertainArray[TimeCubed]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[AngularJerk],
        other: QuantityArray[AngularJerk] | Uncertain[AngularJerk] | AngularJerk,
    ) -> UncertainArray[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[AngularJerk],
        other: QuantityArray[AngularVelocity]
        | Uncertain[AngularVelocity]
        | AngularVelocity,
    ) -> UncertainArray[TimeSquared]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[AngularJerk],
        other: QuantityArray[Jerk] | Uncertain[Jerk] | Jerk,
    ) -> UncertainArray[Length]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[AngularMomentum],
        other: QuantityArray[AngularMomentum]
        | Uncertain[AngularMomentum]
        | AngularMomentum,
    ) -> UncertainArray[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[AngularMomentum],
        other: QuantityArray[Energy] | Uncertain[Energy] | Energy,
    ) -> UncertainArray[AngularVelocity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[AngularMomentum],
        other: QuantityArray[Power] | Uncertain[Power] | Power,
    ) -> UncertainArray[AngularAcceleration]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[AngularMomentum],
        other: QuantityArray[Torque] | Uncertain[Torque] | Torque,
    ) -> UncertainArray[Frequency]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[AngularVelocity],
        other: QuantityArray[Acceleration] | Uncertain[Acceleration] | Acceleration,
    ) -> UncertainArray[Velocity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[AngularVelocity],
        other: QuantityArray[AngularAcceleration]
        | Uncertain[AngularAcceleration]
        | AngularAcceleration,
    ) -> UncertainArray[Frequency]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[AngularVelocity],
        other: QuantityArray[AngularDisplacement]
        | Uncertain[AngularDisplacement]
        | AngularDisplacement,
    ) -> UncertainArray[Time]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[AngularVelocity],
        other: QuantityArray[AngularMomentum]
        | Uncertain[AngularMomentum]
        | AngularMomentum,
    ) -> UncertainArray[MomentOfInertia]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[AngularVelocity],
        other: QuantityArray[AngularVelocity]
        | Uncertain[AngularVelocity]
        | AngularVelocity,
    ) -> UncertainArray[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[AngularVelocity],
        other: QuantityArray[AngularVelocitySquared]
        | Uncertain[AngularVelocitySquared]
        | AngularVelocitySquared,
    ) -> UncertainArray[AngularVelocity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[AngularVelocity],
        other: QuantityArray[Energy] | Uncertain[Energy] | Energy,
    ) -> UncertainArray[AngularMomentum]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[AngularVelocity],
        other: QuantityArray[Force] | Uncertain[Force] | Force,
    ) -> UncertainArray[Momentum]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[AngularVelocity],
        other: QuantityArray[Momentum] | Uncertain[Momentum] | Momentum,
    ) -> UncertainArray[FirstMomentOfMass]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[AngularVelocity],
        other: QuantityArray[Power] | Uncertain[Power] | Power,
    ) -> UncertainArray[Torque]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[AngularVelocity],
        other: QuantityArray[Velocity] | Uncertain[Velocity] | Velocity,
    ) -> UncertainArray[Length]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[AngularVelocitySquared],
        other: QuantityArray[Acceleration] | Uncertain[Acceleration] | Acceleration,
    ) -> UncertainArray[Length]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[AngularVelocitySquared],
        other: QuantityArray[AngularVelocitySquared]
        | Uncertain[AngularVelocitySquared]
        | AngularVelocitySquared,
    ) -> UncertainArray[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[AngularVelocitySquared],
        other: QuantityArray[Energy] | Uncertain[Energy] | Energy,
    ) -> UncertainArray[MomentOfInertia]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[ApparentPower],
        other: QuantityArray[ApparentPower] | Uncertain[ApparentPower] | ApparentPower,
    ) -> UncertainArray[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Area],
        other: QuantityArray[Activity]
        | QuantityArray[Frequency]
        | Uncertain[Activity]
        | Activity
        | Uncertain[Frequency]
        | Frequency,
    ) -> UncertainArray[SurfaceActivity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Area],
        other: QuantityArray[Area] | Uncertain[Area] | Area,
    ) -> UncertainArray[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Area],
        other: QuantityArray[Charge] | Uncertain[Charge] | Charge,
    ) -> UncertainArray[SurfaceChargeDensity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Area],
        other: QuantityArray[Current] | Uncertain[Current] | Current,
    ) -> UncertainArray[CurrentDensity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Area],
        other: QuantityArray[ElectricalResistivity]
        | Uncertain[ElectricalResistivity]
        | ElectricalResistivity,
    ) -> UncertainArray[ResistancePerLength]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Area],
        other: QuantityArray[Energy] | Uncertain[Energy] | Energy,
    ) -> UncertainArray[Fluence]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Area],
        other: QuantityArray[Force] | Uncertain[Force] | Force,
    ) -> UncertainArray[Pressure]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Area],
        other: QuantityArray[Impulse]
        | QuantityArray[Momentum]
        | Uncertain[Impulse]
        | Impulse
        | Uncertain[Momentum]
        | Momentum,
    ) -> UncertainArray[DynamicViscosity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Area],
        other: QuantityArray[KinematicViscosity]
        | Uncertain[KinematicViscosity]
        | KinematicViscosity,
    ) -> UncertainArray[Frequency]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Area],
        other: QuantityArray[LengthTemperature]
        | Uncertain[LengthTemperature]
        | LengthTemperature,
    ) -> UncertainArray[TemperatureGradient]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Area],
        other: QuantityArray[LinearChargeDensity]
        | Uncertain[LinearChargeDensity]
        | LinearChargeDensity,
    ) -> UncertainArray[VolumeChargeDensity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Area],
        other: QuantityArray[LuminousEnergy]
        | Uncertain[LuminousEnergy]
        | LuminousEnergy,
    ) -> UncertainArray[LuminousExposure]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Area],
        other: QuantityArray[LuminousFlux] | Uncertain[LuminousFlux] | LuminousFlux,
    ) -> UncertainArray[Illuminance]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Area],
        other: QuantityArray[LuminousIntensity]
        | Uncertain[LuminousIntensity]
        | LuminousIntensity,
    ) -> UncertainArray[Luminance]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Area],
        other: QuantityArray[MagneticFlux] | Uncertain[MagneticFlux] | MagneticFlux,
    ) -> UncertainArray[MagneticFluxDensity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Area],
        other: QuantityArray[MomentOfInertia]
        | Uncertain[MomentOfInertia]
        | MomentOfInertia,
    ) -> UncertainArray[Mass]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Area],
        other: QuantityArray[Power] | Uncertain[Power] | Power,
    ) -> UncertainArray[HeatFlux]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Area],
        other: QuantityArray[VoltageSquared]
        | Uncertain[VoltageSquared]
        | VoltageSquared,
    ) -> UncertainArray[ElectricFieldStrengthSquared]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Area],
        other: QuantityArray[Volume] | Uncertain[Volume] | Volume,
    ) -> UncertainArray[Length]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Area],
        other: QuantityArray[VolumetricFlowRate]
        | Uncertain[VolumetricFlowRate]
        | VolumetricFlowRate,
    ) -> UncertainArray[Velocity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[BaudRate],
        other: QuantityArray[BaudRate] | Uncertain[BaudRate] | BaudRate,
    ) -> UncertainArray[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Capacitance],
        other: QuantityArray[Capacitance] | Uncertain[Capacitance] | Capacitance,
    ) -> UncertainArray[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Capacitance],
        other: QuantityArray[Charge] | Uncertain[Charge] | Charge,
    ) -> UncertainArray[Voltage]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Capacitance],
        other: QuantityArray[Conductance] | Uncertain[Conductance] | Conductance,
    ) -> UncertainArray[Frequency]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Capacitance],
        other: QuantityArray[Energy] | Uncertain[Energy] | Energy,
    ) -> UncertainArray[VoltageSquared]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Capacitance],
        other: QuantityArray[LinearChargeDensity]
        | Uncertain[LinearChargeDensity]
        | LinearChargeDensity,
    ) -> UncertainArray[ElectricFieldStrength]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Capacitance],
        other: QuantityArray[SurfaceTension]
        | Uncertain[SurfaceTension]
        | SurfaceTension,
    ) -> UncertainArray[ElectricFieldStrengthSquared]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Capacitance],
        other: QuantityArray[Time] | Uncertain[Time] | Time,
    ) -> UncertainArray[Resistance]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Capacitance],
        other: QuantityArray[TimeSquared] | Uncertain[TimeSquared] | TimeSquared,
    ) -> UncertainArray[Inductance]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[CatalyticActivity],
        other: QuantityArray[CatalyticActivity]
        | Uncertain[CatalyticActivity]
        | CatalyticActivity,
    ) -> UncertainArray[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Charge],
        other: QuantityArray[Charge] | Uncertain[Charge] | Charge,
    ) -> UncertainArray[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Charge],
        other: QuantityArray[Current] | Uncertain[Current] | Current,
    ) -> UncertainArray[Frequency]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Charge],
        other: QuantityArray[CurrentDensity]
        | Uncertain[CurrentDensity]
        | CurrentDensity,
    ) -> UncertainArray[SurfaceActivity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Charge],
        other: QuantityArray[Energy] | Uncertain[Energy] | Energy,
    ) -> UncertainArray[Voltage]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Charge],
        other: QuantityArray[Force] | Uncertain[Force] | Force,
    ) -> UncertainArray[ElectricFieldStrength]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Charge],
        other: QuantityArray[MagneticFlux] | Uncertain[MagneticFlux] | MagneticFlux,
    ) -> UncertainArray[Resistance]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Charge],
        other: QuantityArray[MassFlowRate] | Uncertain[MassFlowRate] | MassFlowRate,
    ) -> UncertainArray[MagneticFluxDensity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Charge],
        other: QuantityArray[MolarCharge] | Uncertain[MolarCharge] | MolarCharge,
    ) -> UncertainArray[EntitiesPerAmount]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Charge],
        other: QuantityArray[SpecificCurrent]
        | Uncertain[SpecificCurrent]
        | SpecificCurrent,
    ) -> UncertainArray[SpecificActivity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Conductance],
        other: QuantityArray[Capacitance] | Uncertain[Capacitance] | Capacitance,
    ) -> UncertainArray[Time]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Conductance],
        other: QuantityArray[Charge] | Uncertain[Charge] | Charge,
    ) -> UncertainArray[MagneticFlux]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Conductance],
        other: QuantityArray[Conductance] | Uncertain[Conductance] | Conductance,
    ) -> UncertainArray[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Conductance],
        other: QuantityArray[Current] | Uncertain[Current] | Current,
    ) -> UncertainArray[Voltage]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Conductance],
        other: QuantityArray[CurrentSquared]
        | Uncertain[CurrentSquared]
        | CurrentSquared,
    ) -> UncertainArray[Power]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Conductance],
        other: QuantityArray[HeatFlux] | Uncertain[HeatFlux] | HeatFlux,
    ) -> UncertainArray[ElectricFieldStrengthSquared]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Conductance],
        other: QuantityArray[Length] | Uncertain[Length] | Length,
    ) -> UncertainArray[ElectricalResistivity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Conductance],
        other: QuantityArray[MagneticFieldStrength]
        | Uncertain[MagneticFieldStrength]
        | MagneticFieldStrength,
    ) -> UncertainArray[ElectricFieldStrength]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Conductance],
        other: QuantityArray[Power] | Uncertain[Power] | Power,
    ) -> UncertainArray[VoltageSquared]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Conductance],
        other: QuantityArray[Proportion] | Uncertain[Proportion] | Proportion,
    ) -> UncertainArray[Resistance]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Conductance],
        other: QuantityArray[SurfaceChargeDensity]
        | Uncertain[SurfaceChargeDensity]
        | SurfaceChargeDensity,
    ) -> UncertainArray[MagneticFluxDensity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Conductance],
        other: QuantityArray[Time] | Uncertain[Time] | Time,
    ) -> UncertainArray[Inductance]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Current],
        other: QuantityArray[Charge] | Uncertain[Charge] | Charge,
    ) -> UncertainArray[Time]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Current],
        other: QuantityArray[Current] | Uncertain[Current] | Current,
    ) -> UncertainArray[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Current],
        other: QuantityArray[CurrentSquared]
        | Uncertain[CurrentSquared]
        | CurrentSquared,
    ) -> UncertainArray[Current]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Current],
        other: QuantityArray[ElectricFieldStrength]
        | Uncertain[ElectricFieldStrength]
        | ElectricFieldStrength,
    ) -> UncertainArray[ResistancePerLength]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Current],
        other: QuantityArray[Energy] | Uncertain[Energy] | Energy,
    ) -> UncertainArray[MagneticFlux]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Current],
        other: QuantityArray[MagneticFlux] | Uncertain[MagneticFlux] | MagneticFlux,
    ) -> UncertainArray[Inductance]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Current],
        other: QuantityArray[Power] | Uncertain[Power] | Power,
    ) -> UncertainArray[Voltage]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Current],
        other: QuantityArray[SurfaceTension]
        | Uncertain[SurfaceTension]
        | SurfaceTension,
    ) -> UncertainArray[MagneticFluxDensity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Current],
        other: QuantityArray[Voltage] | Uncertain[Voltage] | Voltage,
    ) -> UncertainArray[Resistance]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[CurrentDensity],
        other: QuantityArray[Current] | Uncertain[Current] | Current,
    ) -> UncertainArray[Area]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[CurrentDensity],
        other: QuantityArray[CurrentDensity]
        | Uncertain[CurrentDensity]
        | CurrentDensity,
    ) -> UncertainArray[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[CurrentDensity],
        other: QuantityArray[ElectricFieldStrength]
        | Uncertain[ElectricFieldStrength]
        | ElectricFieldStrength,
    ) -> UncertainArray[ElectricalResistivity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[CurrentDensity],
        other: QuantityArray[HeatFlux] | Uncertain[HeatFlux] | HeatFlux,
    ) -> UncertainArray[Voltage]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[CurrentDensity],
        other: QuantityArray[MagneticFieldStrength]
        | Uncertain[MagneticFieldStrength]
        | MagneticFieldStrength,
    ) -> UncertainArray[Length]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[CurrentDensity],
        other: QuantityArray[MagneticFluxDensity]
        | Uncertain[MagneticFluxDensity]
        | MagneticFluxDensity,
    ) -> UncertainArray[Inductance]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[CurrentDensity],
        other: QuantityArray[SurfaceChargeDensity]
        | Uncertain[SurfaceChargeDensity]
        | SurfaceChargeDensity,
    ) -> UncertainArray[Time]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[CurrentDensity],
        other: QuantityArray[SurfaceTension]
        | Uncertain[SurfaceTension]
        | SurfaceTension,
    ) -> UncertainArray[MagneticFlux]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[CurrentSquared],
        other: QuantityArray[CurrentSquared]
        | Uncertain[CurrentSquared]
        | CurrentSquared,
    ) -> UncertainArray[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[CurrentSquared],
        other: QuantityArray[Energy] | Uncertain[Energy] | Energy,
    ) -> UncertainArray[Inductance]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[CurrentSquared],
        other: QuantityArray[Force] | Uncertain[Force] | Force,
    ) -> UncertainArray[Permeability]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[CurrentSquared],
        other: QuantityArray[Power] | Uncertain[Power] | Power,
    ) -> UncertainArray[Resistance]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Data],
        other: QuantityArray[Data] | Uncertain[Data] | Data,
    ) -> UncertainArray[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Data],
        other: QuantityArray[DataRate] | Uncertain[DataRate] | DataRate,
    ) -> UncertainArray[Frequency]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[DataRate],
        other: QuantityArray[Data] | Uncertain[Data] | Data,
    ) -> UncertainArray[Time]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[DataRate],
        other: QuantityArray[DataRate] | Uncertain[DataRate] | DataRate,
    ) -> UncertainArray[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Density],
        other: QuantityArray[ActivityConcentration]
        | Uncertain[ActivityConcentration]
        | ActivityConcentration,
    ) -> UncertainArray[SpecificActivity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Density],
        other: QuantityArray[Density] | Uncertain[Density] | Density,
    ) -> UncertainArray[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Density],
        other: QuantityArray[DynamicViscosity]
        | Uncertain[DynamicViscosity]
        | DynamicViscosity,
    ) -> UncertainArray[KinematicViscosity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Density],
        other: QuantityArray[EnergyDensity]
        | QuantityArray[Pressure]
        | Uncertain[EnergyDensity]
        | EnergyDensity
        | Uncertain[Pressure]
        | Pressure,
    ) -> UncertainArray[SpecificEnergy]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Density],
        other: QuantityArray[Mass] | Uncertain[Mass] | Mass,
    ) -> UncertainArray[Volume]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Density],
        other: QuantityArray[MassFlowRate] | Uncertain[MassFlowRate] | MassFlowRate,
    ) -> UncertainArray[VolumetricFlowRate]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Density],
        other: QuantityArray[MolarConcentration]
        | Uncertain[MolarConcentration]
        | MolarConcentration,
    ) -> UncertainArray[Molality]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Density],
        other: QuantityArray[MolarMass] | Uncertain[MolarMass] | MolarMass,
    ) -> UncertainArray[MolarVolume]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Density],
        other: QuantityArray[VolumeChargeDensity]
        | Uncertain[VolumeChargeDensity]
        | VolumeChargeDensity,
    ) -> UncertainArray[SpecificCharge]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[DynamicViscosity],
        other: QuantityArray[DynamicViscosity]
        | Uncertain[DynamicViscosity]
        | DynamicViscosity,
    ) -> UncertainArray[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[DynamicViscosity],
        other: QuantityArray[Energy] | Uncertain[Energy] | Energy,
    ) -> UncertainArray[VolumetricFlowRate]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[DynamicViscosity],
        other: QuantityArray[EnergyDensity]
        | QuantityArray[Pressure]
        | QuantityArray[Stress]
        | Uncertain[EnergyDensity]
        | EnergyDensity
        | Uncertain[Pressure]
        | Pressure
        | Uncertain[Stress]
        | Stress,
    ) -> UncertainArray[Frequency]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[DynamicViscosity],
        other: QuantityArray[Force] | Uncertain[Force] | Force,
    ) -> UncertainArray[KinematicViscosity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[DynamicViscosity],
        other: QuantityArray[HeatFlux] | Uncertain[HeatFlux] | HeatFlux,
    ) -> UncertainArray[Acceleration]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[DynamicViscosity],
        other: QuantityArray[Impulse]
        | QuantityArray[Momentum]
        | Uncertain[Impulse]
        | Impulse
        | Uncertain[Momentum]
        | Momentum,
    ) -> UncertainArray[Area]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[DynamicViscosity],
        other: QuantityArray[MagneticFieldStrength]
        | Uncertain[MagneticFieldStrength]
        | MagneticFieldStrength,
    ) -> UncertainArray[SpecificCharge]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[DynamicViscosity],
        other: QuantityArray[MassFlowRate] | Uncertain[MassFlowRate] | MassFlowRate,
    ) -> UncertainArray[Length]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[DynamicViscosity],
        other: QuantityArray[SurfaceTension]
        | Uncertain[SurfaceTension]
        | SurfaceTension,
    ) -> UncertainArray[Velocity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[DynamicViscosity],
        other: QuantityArray[ThermalConductivity]
        | Uncertain[ThermalConductivity]
        | ThermalConductivity,
    ) -> UncertainArray[SpecificHeatCapacity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[ElectricFieldStrength],
        other: QuantityArray[Acceleration] | Uncertain[Acceleration] | Acceleration,
    ) -> UncertainArray[SpecificCharge]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[ElectricFieldStrength],
        other: QuantityArray[CurrentDensity]
        | Uncertain[CurrentDensity]
        | CurrentDensity,
    ) -> UncertainArray[ElectricalConductivity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[ElectricFieldStrength],
        other: QuantityArray[ElectricFieldStrength]
        | Uncertain[ElectricFieldStrength]
        | ElectricFieldStrength,
    ) -> UncertainArray[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[ElectricFieldStrength],
        other: QuantityArray[ElectricFieldStrengthSquared]
        | Uncertain[ElectricFieldStrengthSquared]
        | ElectricFieldStrengthSquared,
    ) -> UncertainArray[ElectricFieldStrength]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[ElectricFieldStrength],
        other: QuantityArray[ElectricFluxDensity]
        | QuantityArray[SurfaceChargeDensity]
        | Uncertain[ElectricFluxDensity]
        | ElectricFluxDensity
        | Uncertain[SurfaceChargeDensity]
        | SurfaceChargeDensity,
    ) -> UncertainArray[Permittivity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[ElectricFieldStrength],
        other: QuantityArray[EnergyDensity]
        | QuantityArray[Pressure]
        | Uncertain[EnergyDensity]
        | EnergyDensity
        | Uncertain[Pressure]
        | Pressure,
    ) -> UncertainArray[SurfaceChargeDensity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[ElectricFieldStrength],
        other: QuantityArray[Force] | Uncertain[Force] | Force,
    ) -> UncertainArray[Charge]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[ElectricFieldStrength],
        other: QuantityArray[HeatFlux] | Uncertain[HeatFlux] | HeatFlux,
    ) -> UncertainArray[MagneticFieldStrength]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[ElectricFieldStrength],
        other: QuantityArray[Jerk] | Uncertain[Jerk] | Jerk,
    ) -> UncertainArray[SpecificCurrent]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[ElectricFieldStrength],
        other: QuantityArray[LinearChargeDensity]
        | Uncertain[LinearChargeDensity]
        | LinearChargeDensity,
    ) -> UncertainArray[Capacitance]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[ElectricFieldStrength],
        other: QuantityArray[MagneticFieldStrength]
        | Uncertain[MagneticFieldStrength]
        | MagneticFieldStrength,
    ) -> UncertainArray[Conductance]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[ElectricFieldStrength],
        other: QuantityArray[SurfaceTension]
        | Uncertain[SurfaceTension]
        | SurfaceTension,
    ) -> UncertainArray[LinearChargeDensity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[ElectricFieldStrength],
        other: QuantityArray[Voltage] | Uncertain[Voltage] | Voltage,
    ) -> UncertainArray[Length]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[ElectricFieldStrengthSquared],
        other: QuantityArray[ElectricFieldStrengthSquared]
        | Uncertain[ElectricFieldStrengthSquared]
        | ElectricFieldStrengthSquared,
    ) -> UncertainArray[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[ElectricFieldStrengthSquared],
        other: QuantityArray[EnergyDensity]
        | QuantityArray[Pressure]
        | Uncertain[EnergyDensity]
        | EnergyDensity
        | Uncertain[Pressure]
        | Pressure,
    ) -> UncertainArray[Permittivity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[ElectricFieldStrengthSquared],
        other: QuantityArray[HeatFlux] | Uncertain[HeatFlux] | HeatFlux,
    ) -> UncertainArray[Conductance]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[ElectricFieldStrengthSquared],
        other: QuantityArray[SurfaceTension]
        | Uncertain[SurfaceTension]
        | SurfaceTension,
    ) -> UncertainArray[Capacitance]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[ElectricFieldStrengthSquared],
        other: QuantityArray[VoltageSquared]
        | Uncertain[VoltageSquared]
        | VoltageSquared,
    ) -> UncertainArray[Area]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[ElectricFluxDensity],
        other: QuantityArray[ElectricFluxDensity]
        | Uncertain[ElectricFluxDensity]
        | ElectricFluxDensity,
    ) -> UncertainArray[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[ElectricalConductivity],
        other: QuantityArray[Conductance] | Uncertain[Conductance] | Conductance,
    ) -> UncertainArray[Length]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[ElectricalConductivity],
        other: QuantityArray[CurrentDensity]
        | Uncertain[CurrentDensity]
        | CurrentDensity,
    ) -> UncertainArray[ElectricFieldStrength]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[ElectricalConductivity],
        other: QuantityArray[ElectricalConductivity]
        | Uncertain[ElectricalConductivity]
        | ElectricalConductivity,
    ) -> UncertainArray[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[ElectricalConductivity],
        other: QuantityArray[LinearChargeDensity]
        | Uncertain[LinearChargeDensity]
        | LinearChargeDensity,
    ) -> UncertainArray[MagneticFlux]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[ElectricalConductivity],
        other: QuantityArray[MagneticFieldStrength]
        | Uncertain[MagneticFieldStrength]
        | MagneticFieldStrength,
    ) -> UncertainArray[Voltage]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[ElectricalConductivity],
        other: QuantityArray[Permittivity] | Uncertain[Permittivity] | Permittivity,
    ) -> UncertainArray[Time]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[ElectricalConductivity],
        other: QuantityArray[Proportion] | Uncertain[Proportion] | Proportion,
    ) -> UncertainArray[ElectricalResistivity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[ElectricalConductivity],
        other: QuantityArray[VolumeChargeDensity]
        | Uncertain[VolumeChargeDensity]
        | VolumeChargeDensity,
    ) -> UncertainArray[MagneticFluxDensity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[ElectricalResistivity],
        other: QuantityArray[ElectricFieldStrength]
        | Uncertain[ElectricFieldStrength]
        | ElectricFieldStrength,
    ) -> UncertainArray[CurrentDensity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[ElectricalResistivity],
        other: QuantityArray[ElectricalResistivity]
        | Uncertain[ElectricalResistivity]
        | ElectricalResistivity,
    ) -> UncertainArray[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[ElectricalResistivity],
        other: QuantityArray[Length] | Uncertain[Length] | Length,
    ) -> UncertainArray[Conductance]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[ElectricalResistivity],
        other: QuantityArray[MagneticFlux] | Uncertain[MagneticFlux] | MagneticFlux,
    ) -> UncertainArray[LinearChargeDensity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[ElectricalResistivity],
        other: QuantityArray[MagneticFluxDensity]
        | Uncertain[MagneticFluxDensity]
        | MagneticFluxDensity,
    ) -> UncertainArray[VolumeChargeDensity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[ElectricalResistivity],
        other: QuantityArray[Proportion] | Uncertain[Proportion] | Proportion,
    ) -> UncertainArray[ElectricalConductivity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[ElectricalResistivity],
        other: QuantityArray[Time] | Uncertain[Time] | Time,
    ) -> UncertainArray[Permittivity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[ElectricalResistivity],
        other: QuantityArray[Voltage] | Uncertain[Voltage] | Voltage,
    ) -> UncertainArray[MagneticFieldStrength]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Energy],
        other: QuantityArray[Energy] | Uncertain[Energy] | Energy,
    ) -> UncertainArray[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Energy],
        other: QuantityArray[HeatCapacity] | Uncertain[HeatCapacity] | HeatCapacity,
    ) -> UncertainArray[ReciprocalTemperature]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Energy],
        other: QuantityArray[HeatFlux] | Uncertain[HeatFlux] | HeatFlux,
    ) -> UncertainArray[SurfaceActivity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Energy],
        other: QuantityArray[LuminousEnergy]
        | Uncertain[LuminousEnergy]
        | LuminousEnergy,
    ) -> UncertainArray[LuminousEfficacy]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Energy],
        other: QuantityArray[MolarEnergy] | Uncertain[MolarEnergy] | MolarEnergy,
    ) -> UncertainArray[EntitiesPerAmount]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Energy],
        other: QuantityArray[Power] | Uncertain[Power] | Power,
    ) -> UncertainArray[Frequency]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Energy],
        other: QuantityArray[SpecificPower] | Uncertain[SpecificPower] | SpecificPower,
    ) -> UncertainArray[SpecificActivity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[EnergyDensity],
        other: QuantityArray[DynamicViscosity]
        | Uncertain[DynamicViscosity]
        | DynamicViscosity,
    ) -> UncertainArray[Time]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[EnergyDensity],
        other: QuantityArray[Energy] | Uncertain[Energy] | Energy,
    ) -> UncertainArray[Volume]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[EnergyDensity],
        other: QuantityArray[EnergyDensity]
        | QuantityArray[Pressure]
        | Uncertain[EnergyDensity]
        | EnergyDensity
        | Uncertain[Pressure]
        | Pressure,
    ) -> UncertainArray[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[EnergyDensity],
        other: QuantityArray[Force] | Uncertain[Force] | Force,
    ) -> UncertainArray[Area]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[EnergyDensity],
        other: QuantityArray[HeatFlux] | Uncertain[HeatFlux] | HeatFlux,
    ) -> UncertainArray[Velocity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[EnergyDensity],
        other: QuantityArray[MolarEnergy] | Uncertain[MolarEnergy] | MolarEnergy,
    ) -> UncertainArray[MolarVolume]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[EnergyDensity],
        other: QuantityArray[Power] | Uncertain[Power] | Power,
    ) -> UncertainArray[VolumetricFlowRate]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[EnergyDensity],
        other: QuantityArray[SurfaceTension]
        | Uncertain[SurfaceTension]
        | SurfaceTension,
    ) -> UncertainArray[Length]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[EntitiesPerAmount],
        other: QuantityArray[EntitiesPerAmount]
        | Uncertain[EntitiesPerAmount]
        | EntitiesPerAmount,
    ) -> UncertainArray[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[EntitiesPerAmount],
        other: QuantityArray[Frequency] | Uncertain[Frequency] | Frequency,
    ) -> UncertainArray[MolarFlowRate]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[EntitiesPerAmount],
        other: QuantityArray[MolarCharge] | Uncertain[MolarCharge] | MolarCharge,
    ) -> UncertainArray[Charge]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[EntitiesPerAmount],
        other: QuantityArray[MolarEnergy] | Uncertain[MolarEnergy] | MolarEnergy,
    ) -> UncertainArray[Energy]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[EntitiesPerAmount],
        other: QuantityArray[MolarEntropy] | Uncertain[MolarEntropy] | MolarEntropy,
    ) -> UncertainArray[Entropy]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[EntitiesPerAmount],
        other: QuantityArray[MolarHeatCapacity]
        | Uncertain[MolarHeatCapacity]
        | MolarHeatCapacity,
    ) -> UncertainArray[HeatCapacity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[EntitiesPerAmount],
        other: QuantityArray[MolarMass] | Uncertain[MolarMass] | MolarMass,
    ) -> UncertainArray[Mass]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[EntitiesPerAmount],
        other: QuantityArray[MolarVolume] | Uncertain[MolarVolume] | MolarVolume,
    ) -> UncertainArray[Volume]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[EntitiesPerAmount],
        other: QuantityArray[Proportion] | Uncertain[Proportion] | Proportion,
    ) -> UncertainArray[AmountOfSubstance]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Entropy],
        other: QuantityArray[Entropy] | Uncertain[Entropy] | Entropy,
    ) -> UncertainArray[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Entropy],
        other: QuantityArray[MolarEntropy] | Uncertain[MolarEntropy] | MolarEntropy,
    ) -> UncertainArray[EntitiesPerAmount]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[EquivalentDose],
        other: QuantityArray[EquivalentDose]
        | Uncertain[EquivalentDose]
        | EquivalentDose,
    ) -> UncertainArray[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[EquivalentDoseRate],
        other: QuantityArray[EquivalentDose]
        | Uncertain[EquivalentDose]
        | EquivalentDose,
    ) -> UncertainArray[Time]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[EquivalentDoseRate],
        other: QuantityArray[EquivalentDoseRate]
        | Uncertain[EquivalentDoseRate]
        | EquivalentDoseRate,
    ) -> UncertainArray[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Exposure],
        other: QuantityArray[Exposure] | Uncertain[Exposure] | Exposure,
    ) -> UncertainArray[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[ExposureRate],
        other: QuantityArray[Exposure] | Uncertain[Exposure] | Exposure,
    ) -> UncertainArray[Time]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[ExposureRate],
        other: QuantityArray[ExposureRate] | Uncertain[ExposureRate] | ExposureRate,
    ) -> UncertainArray[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[FirstMomentOfMass],
        other: QuantityArray[DynamicViscosity]
        | Uncertain[DynamicViscosity]
        | DynamicViscosity,
    ) -> UncertainArray[SurfaceActivity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[FirstMomentOfMass],
        other: QuantityArray[Energy] | Uncertain[Energy] | Energy,
    ) -> UncertainArray[Acceleration]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[FirstMomentOfMass],
        other: QuantityArray[FirstMomentOfMass]
        | Uncertain[FirstMomentOfMass]
        | FirstMomentOfMass,
    ) -> UncertainArray[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[FirstMomentOfMass],
        other: QuantityArray[Impulse]
        | QuantityArray[Momentum]
        | Uncertain[Impulse]
        | Impulse
        | Uncertain[Momentum]
        | Momentum,
    ) -> UncertainArray[Frequency]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[FirstMomentOfMass],
        other: QuantityArray[MomentOfInertia]
        | Uncertain[MomentOfInertia]
        | MomentOfInertia,
    ) -> UncertainArray[Length]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[FirstMomentOfMass],
        other: QuantityArray[Power] | Uncertain[Power] | Power,
    ) -> UncertainArray[Jerk]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[FirstMomentOfMass],
        other: QuantityArray[Velocity] | Uncertain[Velocity] | Velocity,
    ) -> UncertainArray[SpecificActivity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Fluence],
        other: QuantityArray[Energy] | Uncertain[Energy] | Energy,
    ) -> UncertainArray[Area]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Fluence],
        other: QuantityArray[Fluence] | Uncertain[Fluence] | Fluence,
    ) -> UncertainArray[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Force],
        other: QuantityArray[Energy]
        | QuantityArray[Torque]
        | Uncertain[Energy]
        | Energy
        | Uncertain[Torque]
        | Torque,
    ) -> UncertainArray[Length]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Force],
        other: QuantityArray[FirstMomentOfMass]
        | Uncertain[FirstMomentOfMass]
        | FirstMomentOfMass,
    ) -> UncertainArray[TimeSquared]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Force],
        other: QuantityArray[Force] | Uncertain[Force] | Force,
    ) -> UncertainArray[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Force],
        other: QuantityArray[Impulse]
        | QuantityArray[Momentum]
        | Uncertain[Impulse]
        | Impulse
        | Uncertain[Momentum]
        | Momentum,
    ) -> UncertainArray[Time]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Force],
        other: QuantityArray[Jerk] | Uncertain[Jerk] | Jerk,
    ) -> UncertainArray[SpecificActivity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Force],
        other: QuantityArray[Power] | Uncertain[Power] | Power,
    ) -> UncertainArray[Velocity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Frequency],
        other: QuantityArray[Acceleration] | Uncertain[Acceleration] | Acceleration,
    ) -> UncertainArray[Velocity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Frequency],
        other: QuantityArray[AngularAcceleration]
        | Uncertain[AngularAcceleration]
        | AngularAcceleration,
    ) -> UncertainArray[AngularVelocity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Frequency],
        other: QuantityArray[AngularJerk] | Uncertain[AngularJerk] | AngularJerk,
    ) -> UncertainArray[AngularAcceleration]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Frequency],
        other: QuantityArray[AngularVelocity]
        | Uncertain[AngularVelocity]
        | AngularVelocity,
    ) -> UncertainArray[AngularDisplacement]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Frequency],
        other: QuantityArray[Conductance] | Uncertain[Conductance] | Conductance,
    ) -> UncertainArray[Capacitance]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Frequency],
        other: QuantityArray[Current] | Uncertain[Current] | Current,
    ) -> UncertainArray[Charge]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Frequency],
        other: QuantityArray[CurrentDensity]
        | Uncertain[CurrentDensity]
        | CurrentDensity,
    ) -> UncertainArray[SurfaceChargeDensity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Frequency],
        other: QuantityArray[DataRate] | Uncertain[DataRate] | DataRate,
    ) -> UncertainArray[Data]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Frequency],
        other: QuantityArray[ElectricalConductivity]
        | Uncertain[ElectricalConductivity]
        | ElectricalConductivity,
    ) -> UncertainArray[Permittivity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Frequency],
        other: QuantityArray[EnergyDensity]
        | QuantityArray[Pressure]
        | QuantityArray[Stress]
        | Uncertain[EnergyDensity]
        | EnergyDensity
        | Uncertain[Pressure]
        | Pressure
        | Uncertain[Stress]
        | Stress,
    ) -> UncertainArray[DynamicViscosity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Frequency],
        other: QuantityArray[Force] | Uncertain[Force] | Force,
    ) -> UncertainArray[Impulse]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Frequency],
        other: QuantityArray[Frequency] | Uncertain[Frequency] | Frequency,
    ) -> UncertainArray[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Frequency],
        other: QuantityArray[HeatFlux] | Uncertain[HeatFlux] | HeatFlux,
    ) -> UncertainArray[SurfaceTension]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Frequency],
        other: QuantityArray[HeatingRate] | Uncertain[HeatingRate] | HeatingRate,
    ) -> UncertainArray[TemperatureDelta]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Frequency],
        other: QuantityArray[Illuminance] | Uncertain[Illuminance] | Illuminance,
    ) -> UncertainArray[LuminousExposure]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Frequency],
        other: QuantityArray[Impulse]
        | QuantityArray[Momentum]
        | Uncertain[Impulse]
        | Impulse
        | Uncertain[Momentum]
        | Momentum,
    ) -> UncertainArray[FirstMomentOfMass]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Frequency],
        other: QuantityArray[Jerk] | Uncertain[Jerk] | Jerk,
    ) -> UncertainArray[Acceleration]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Frequency],
        other: QuantityArray[KinematicViscosity]
        | Uncertain[KinematicViscosity]
        | KinematicViscosity,
    ) -> UncertainArray[Area]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Frequency],
        other: QuantityArray[LuminousFlux] | Uncertain[LuminousFlux] | LuminousFlux,
    ) -> UncertainArray[LuminousEnergy]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Frequency],
        other: QuantityArray[MagneticFieldStrength]
        | Uncertain[MagneticFieldStrength]
        | MagneticFieldStrength,
    ) -> UncertainArray[LinearChargeDensity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Frequency],
        other: QuantityArray[MassFlowRate] | Uncertain[MassFlowRate] | MassFlowRate,
    ) -> UncertainArray[Mass]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Frequency],
        other: QuantityArray[MolarFlowRate] | Uncertain[MolarFlowRate] | MolarFlowRate,
    ) -> UncertainArray[AmountOfSubstance]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Frequency],
        other: QuantityArray[Power] | Uncertain[Power] | Power,
    ) -> UncertainArray[Energy]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Frequency],
        other: QuantityArray[Proportion] | Uncertain[Proportion] | Proportion,
    ) -> UncertainArray[Time]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Frequency],
        other: QuantityArray[Resistance] | Uncertain[Resistance] | Resistance,
    ) -> UncertainArray[Inductance]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Frequency],
        other: QuantityArray[ResistancePerLength]
        | Uncertain[ResistancePerLength]
        | ResistancePerLength,
    ) -> UncertainArray[Permeability]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Frequency],
        other: QuantityArray[Snap] | Uncertain[Snap] | Snap,
    ) -> UncertainArray[Jerk]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Frequency],
        other: QuantityArray[SpecificCurrent]
        | Uncertain[SpecificCurrent]
        | SpecificCurrent,
    ) -> UncertainArray[SpecificCharge]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Frequency],
        other: QuantityArray[SpecificEnergy]
        | QuantityArray[VelocitySquared]
        | Uncertain[SpecificEnergy]
        | SpecificEnergy
        | Uncertain[VelocitySquared]
        | VelocitySquared,
    ) -> UncertainArray[KinematicViscosity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Frequency],
        other: QuantityArray[SurfaceTension]
        | Uncertain[SurfaceTension]
        | SurfaceTension,
    ) -> UncertainArray[MassFlowRate]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Frequency],
        other: QuantityArray[ThermalConductance]
        | Uncertain[ThermalConductance]
        | ThermalConductance,
    ) -> UncertainArray[HeatCapacity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Frequency],
        other: QuantityArray[Time] | Uncertain[Time] | Time,
    ) -> UncertainArray[TimeSquared]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Frequency],
        other: QuantityArray[TimeCubed] | Uncertain[TimeCubed] | TimeCubed,
    ) -> UncertainArray[TimeFourthPower]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Frequency],
        other: QuantityArray[TimeSquared] | Uncertain[TimeSquared] | TimeSquared,
    ) -> UncertainArray[TimeCubed]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Frequency],
        other: QuantityArray[Torque] | Uncertain[Torque] | Torque,
    ) -> UncertainArray[AngularMomentum]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Frequency],
        other: QuantityArray[Velocity] | Uncertain[Velocity] | Velocity,
    ) -> UncertainArray[Length]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Frequency],
        other: QuantityArray[Voltage] | Uncertain[Voltage] | Voltage,
    ) -> UncertainArray[MagneticFlux]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Frequency],
        other: QuantityArray[VolumetricFlowRate]
        | Uncertain[VolumetricFlowRate]
        | VolumetricFlowRate,
    ) -> UncertainArray[Volume]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[HeatCapacity],
        other: QuantityArray[Energy] | Uncertain[Energy] | Energy,
    ) -> UncertainArray[TemperatureDelta]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[HeatCapacity],
        other: QuantityArray[Force] | Uncertain[Force] | Force,
    ) -> UncertainArray[TemperatureGradient]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[HeatCapacity],
        other: QuantityArray[HeatCapacity] | Uncertain[HeatCapacity] | HeatCapacity,
    ) -> UncertainArray[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[HeatCapacity],
        other: QuantityArray[MolarHeatCapacity]
        | Uncertain[MolarHeatCapacity]
        | MolarHeatCapacity,
    ) -> UncertainArray[EntitiesPerAmount]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[HeatCapacity],
        other: QuantityArray[Power] | Uncertain[Power] | Power,
    ) -> UncertainArray[HeatingRate]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[HeatCapacity],
        other: QuantityArray[ThermalConductance]
        | Uncertain[ThermalConductance]
        | ThermalConductance,
    ) -> UncertainArray[Frequency]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[HeatCapacity],
        other: QuantityArray[Time] | Uncertain[Time] | Time,
    ) -> UncertainArray[ThermalResistance]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[HeatFlux],
        other: QuantityArray[ElectricFieldStrengthSquared]
        | Uncertain[ElectricFieldStrengthSquared]
        | ElectricFieldStrengthSquared,
    ) -> UncertainArray[Resistance]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[HeatFlux],
        other: QuantityArray[Fluence]
        | QuantityArray[SurfaceTension]
        | Uncertain[Fluence]
        | Fluence
        | Uncertain[SurfaceTension]
        | SurfaceTension,
    ) -> UncertainArray[Time]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[HeatFlux],
        other: QuantityArray[HeatFlux] | Uncertain[HeatFlux] | HeatFlux,
    ) -> UncertainArray[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[HeatFlux],
        other: QuantityArray[Illuminance] | Uncertain[Illuminance] | Illuminance,
    ) -> UncertainArray[LuminousEfficacy]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[HeatFlux],
        other: QuantityArray[Mass] | Uncertain[Mass] | Mass,
    ) -> UncertainArray[TimeCubed]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[HeatFlux],
        other: QuantityArray[MassFlowRate] | Uncertain[MassFlowRate] | MassFlowRate,
    ) -> UncertainArray[TimeSquared]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[HeatFlux],
        other: QuantityArray[Power] | Uncertain[Power] | Power,
    ) -> UncertainArray[Area]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[HeatingRate],
        other: QuantityArray[Frequency] | Uncertain[Frequency] | Frequency,
    ) -> UncertainArray[ReciprocalTemperature]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[HeatingRate],
        other: QuantityArray[HeatingRate] | Uncertain[HeatingRate] | HeatingRate,
    ) -> UncertainArray[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[HeatingRate],
        other: QuantityArray[Power] | Uncertain[Power] | Power,
    ) -> UncertainArray[HeatCapacity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[HeatingRate],
        other: QuantityArray[SpecificPower] | Uncertain[SpecificPower] | SpecificPower,
    ) -> UncertainArray[SpecificHeatCapacity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[HeatingRate],
        other: QuantityArray[TemperatureDelta]
        | Uncertain[TemperatureDelta]
        | TemperatureDelta,
    ) -> UncertainArray[Time]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Illuminance],
        other: QuantityArray[Illuminance] | Uncertain[Illuminance] | Illuminance,
    ) -> UncertainArray[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Illuminance],
        other: QuantityArray[LuminousExposure]
        | Uncertain[LuminousExposure]
        | LuminousExposure,
    ) -> UncertainArray[Time]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Illuminance],
        other: QuantityArray[LuminousFlux] | Uncertain[LuminousFlux] | LuminousFlux,
    ) -> UncertainArray[Area]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Impedance],
        other: QuantityArray[Impedance] | Uncertain[Impedance] | Impedance,
    ) -> UncertainArray[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Impulse],
        other: QuantityArray[Acceleration] | Uncertain[Acceleration] | Acceleration,
    ) -> UncertainArray[SpecificActivity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Impulse],
        other: QuantityArray[Energy] | Uncertain[Energy] | Energy,
    ) -> UncertainArray[Velocity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Impulse],
        other: QuantityArray[EnergyDensity]
        | QuantityArray[Pressure]
        | Uncertain[EnergyDensity]
        | EnergyDensity
        | Uncertain[Pressure]
        | Pressure,
    ) -> UncertainArray[SurfaceActivity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Impulse],
        other: QuantityArray[FirstMomentOfMass]
        | Uncertain[FirstMomentOfMass]
        | FirstMomentOfMass,
    ) -> UncertainArray[Time]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Impulse],
        other: QuantityArray[Force] | Uncertain[Force] | Force,
    ) -> UncertainArray[Frequency]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Impulse],
        other: QuantityArray[Impulse]
        | QuantityArray[Momentum]
        | Uncertain[Impulse]
        | Impulse
        | Uncertain[Momentum]
        | Momentum,
    ) -> UncertainArray[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Impulse],
        other: QuantityArray[Power] | Uncertain[Power] | Power,
    ) -> UncertainArray[Acceleration]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Inductance],
        other: QuantityArray[ElectricalResistivity]
        | Uncertain[ElectricalResistivity]
        | ElectricalResistivity,
    ) -> UncertainArray[Velocity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Inductance],
        other: QuantityArray[Energy] | Uncertain[Energy] | Energy,
    ) -> UncertainArray[CurrentSquared]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Inductance],
        other: QuantityArray[Inductance] | Uncertain[Inductance] | Inductance,
    ) -> UncertainArray[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Inductance],
        other: QuantityArray[MagneticFlux] | Uncertain[MagneticFlux] | MagneticFlux,
    ) -> UncertainArray[Current]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Inductance],
        other: QuantityArray[MagneticFluxDensity]
        | Uncertain[MagneticFluxDensity]
        | MagneticFluxDensity,
    ) -> UncertainArray[CurrentDensity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Inductance],
        other: QuantityArray[Resistance] | Uncertain[Resistance] | Resistance,
    ) -> UncertainArray[Frequency]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Inductance],
        other: QuantityArray[Time] | Uncertain[Time] | Time,
    ) -> UncertainArray[Conductance]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Inductance],
        other: QuantityArray[TimeSquared] | Uncertain[TimeSquared] | TimeSquared,
    ) -> UncertainArray[Capacitance]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Jerk],
        other: QuantityArray[Acceleration] | Uncertain[Acceleration] | Acceleration,
    ) -> UncertainArray[Time]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Jerk],
        other: QuantityArray[Jerk] | Uncertain[Jerk] | Jerk,
    ) -> UncertainArray[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Jerk],
        other: QuantityArray[Length] | Uncertain[Length] | Length,
    ) -> UncertainArray[TimeCubed]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Jerk],
        other: QuantityArray[Power] | Uncertain[Power] | Power,
    ) -> UncertainArray[FirstMomentOfMass]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Jerk],
        other: QuantityArray[Snap] | Uncertain[Snap] | Snap,
    ) -> UncertainArray[Frequency]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Jerk],
        other: QuantityArray[SpecificPower] | Uncertain[SpecificPower] | SpecificPower,
    ) -> UncertainArray[Length]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Jerk],
        other: QuantityArray[Velocity] | Uncertain[Velocity] | Velocity,
    ) -> UncertainArray[TimeSquared]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[KinematicViscosity],
        other: QuantityArray[Area] | Uncertain[Area] | Area,
    ) -> UncertainArray[Time]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[KinematicViscosity],
        other: QuantityArray[Current] | Uncertain[Current] | Current,
    ) -> UncertainArray[SurfaceChargeDensity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[KinematicViscosity],
        other: QuantityArray[DynamicViscosity]
        | Uncertain[DynamicViscosity]
        | DynamicViscosity,
    ) -> UncertainArray[Density]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[KinematicViscosity],
        other: QuantityArray[ElectricalResistivity]
        | Uncertain[ElectricalResistivity]
        | ElectricalResistivity,
    ) -> UncertainArray[Permeability]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[KinematicViscosity],
        other: QuantityArray[Energy] | Uncertain[Energy] | Energy,
    ) -> UncertainArray[MassFlowRate]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[KinematicViscosity],
        other: QuantityArray[Force] | Uncertain[Force] | Force,
    ) -> UncertainArray[DynamicViscosity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[KinematicViscosity],
        other: QuantityArray[KinematicViscosity]
        | Uncertain[KinematicViscosity]
        | KinematicViscosity,
    ) -> UncertainArray[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[KinematicViscosity],
        other: QuantityArray[LuminousFlux] | Uncertain[LuminousFlux] | LuminousFlux,
    ) -> UncertainArray[LuminousExposure]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[KinematicViscosity],
        other: QuantityArray[MagneticFieldStrength]
        | Uncertain[MagneticFieldStrength]
        | MagneticFieldStrength,
    ) -> UncertainArray[VolumeChargeDensity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[KinematicViscosity],
        other: QuantityArray[Power] | Uncertain[Power] | Power,
    ) -> UncertainArray[SurfaceTension]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[KinematicViscosity],
        other: QuantityArray[SpecificEnergy]
        | QuantityArray[VelocitySquared]
        | Uncertain[SpecificEnergy]
        | SpecificEnergy
        | Uncertain[VelocitySquared]
        | VelocitySquared,
    ) -> UncertainArray[Frequency]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[KinematicViscosity],
        other: QuantityArray[Voltage] | Uncertain[Voltage] | Voltage,
    ) -> UncertainArray[MagneticFluxDensity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[KinematicViscosity],
        other: QuantityArray[VolumetricFlowRate]
        | Uncertain[VolumetricFlowRate]
        | VolumetricFlowRate,
    ) -> UncertainArray[Length]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Length],
        other: QuantityArray[Area] | Uncertain[Area] | Area,
    ) -> UncertainArray[Length]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Length],
        other: QuantityArray[Capacitance] | Uncertain[Capacitance] | Capacitance,
    ) -> UncertainArray[Permittivity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Length],
        other: QuantityArray[Charge] | Uncertain[Charge] | Charge,
    ) -> UncertainArray[LinearChargeDensity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Length],
        other: QuantityArray[Conductance] | Uncertain[Conductance] | Conductance,
    ) -> UncertainArray[ElectricalConductivity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Length],
        other: QuantityArray[Current] | Uncertain[Current] | Current,
    ) -> UncertainArray[MagneticFieldStrength]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Length],
        other: QuantityArray[ElectricalResistivity]
        | Uncertain[ElectricalResistivity]
        | ElectricalResistivity,
    ) -> UncertainArray[Resistance]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Length],
        other: QuantityArray[Energy]
        | QuantityArray[Torque]
        | Uncertain[Energy]
        | Energy
        | Uncertain[Torque]
        | Torque,
    ) -> UncertainArray[Force]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Length],
        other: QuantityArray[FirstMomentOfMass]
        | Uncertain[FirstMomentOfMass]
        | FirstMomentOfMass,
    ) -> UncertainArray[Mass]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Length],
        other: QuantityArray[Force] | Uncertain[Force] | Force,
    ) -> UncertainArray[SurfaceTension]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Length],
        other: QuantityArray[Impulse]
        | QuantityArray[Momentum]
        | Uncertain[Impulse]
        | Impulse
        | Uncertain[Momentum]
        | Momentum,
    ) -> UncertainArray[MassFlowRate]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Length],
        other: QuantityArray[Inductance] | Uncertain[Inductance] | Inductance,
    ) -> UncertainArray[Permeability]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Length],
        other: QuantityArray[KinematicViscosity]
        | Uncertain[KinematicViscosity]
        | KinematicViscosity,
    ) -> UncertainArray[Velocity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Length],
        other: QuantityArray[Length] | Uncertain[Length] | Length,
    ) -> UncertainArray[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Length],
        other: QuantityArray[LengthTemperature]
        | Uncertain[LengthTemperature]
        | LengthTemperature,
    ) -> UncertainArray[TemperatureDelta]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Length],
        other: QuantityArray[LinearChargeDensity]
        | Uncertain[LinearChargeDensity]
        | LinearChargeDensity,
    ) -> UncertainArray[SurfaceChargeDensity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Length],
        other: QuantityArray[MagneticFieldStrength]
        | Uncertain[MagneticFieldStrength]
        | MagneticFieldStrength,
    ) -> UncertainArray[CurrentDensity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Length],
        other: QuantityArray[MassFlowRate] | Uncertain[MassFlowRate] | MassFlowRate,
    ) -> UncertainArray[DynamicViscosity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Length],
        other: QuantityArray[MomentOfInertia]
        | Uncertain[MomentOfInertia]
        | MomentOfInertia,
    ) -> UncertainArray[FirstMomentOfMass]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Length],
        other: QuantityArray[Resistance] | Uncertain[Resistance] | Resistance,
    ) -> UncertainArray[ResistancePerLength]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Length],
        other: QuantityArray[SpecificEnergy]
        | QuantityArray[VelocitySquared]
        | Uncertain[SpecificEnergy]
        | SpecificEnergy
        | Uncertain[VelocitySquared]
        | VelocitySquared,
    ) -> UncertainArray[Acceleration]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Length],
        other: QuantityArray[SpecificPower] | Uncertain[SpecificPower] | SpecificPower,
    ) -> UncertainArray[Jerk]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Length],
        other: QuantityArray[SurfaceActivity]
        | Uncertain[SurfaceActivity]
        | SurfaceActivity,
    ) -> UncertainArray[ActivityConcentration]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Length],
        other: QuantityArray[SurfaceChargeDensity]
        | Uncertain[SurfaceChargeDensity]
        | SurfaceChargeDensity,
    ) -> UncertainArray[VolumeChargeDensity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Length],
        other: QuantityArray[SurfaceTension]
        | Uncertain[SurfaceTension]
        | SurfaceTension,
    ) -> UncertainArray[Pressure]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Length],
        other: QuantityArray[TemperatureDelta]
        | Uncertain[TemperatureDelta]
        | TemperatureDelta,
    ) -> UncertainArray[TemperatureGradient]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Length],
        other: QuantityArray[ThermalConductance]
        | Uncertain[ThermalConductance]
        | ThermalConductance,
    ) -> UncertainArray[ThermalConductivity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Length],
        other: QuantityArray[Velocity] | Uncertain[Velocity] | Velocity,
    ) -> UncertainArray[Frequency]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Length],
        other: QuantityArray[Voltage] | Uncertain[Voltage] | Voltage,
    ) -> UncertainArray[ElectricFieldStrength]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Length],
        other: QuantityArray[Volume] | Uncertain[Volume] | Volume,
    ) -> UncertainArray[Area]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Length],
        other: QuantityArray[VolumetricFlowRate]
        | Uncertain[VolumetricFlowRate]
        | VolumetricFlowRate,
    ) -> UncertainArray[KinematicViscosity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[LengthTemperature],
        other: QuantityArray[Length] | Uncertain[Length] | Length,
    ) -> UncertainArray[ReciprocalTemperature]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[LengthTemperature],
        other: QuantityArray[LengthTemperature]
        | Uncertain[LengthTemperature]
        | LengthTemperature,
    ) -> UncertainArray[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[LengthTemperature],
        other: QuantityArray[Power] | Uncertain[Power] | Power,
    ) -> UncertainArray[ThermalConductivity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[LinearChargeDensity],
        other: QuantityArray[Charge] | Uncertain[Charge] | Charge,
    ) -> UncertainArray[Length]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[LinearChargeDensity],
        other: QuantityArray[Current] | Uncertain[Current] | Current,
    ) -> UncertainArray[Velocity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[LinearChargeDensity],
        other: QuantityArray[DynamicViscosity]
        | Uncertain[DynamicViscosity]
        | DynamicViscosity,
    ) -> UncertainArray[MagneticFluxDensity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[LinearChargeDensity],
        other: QuantityArray[Force] | Uncertain[Force] | Force,
    ) -> UncertainArray[Voltage]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[LinearChargeDensity],
        other: QuantityArray[Impulse]
        | QuantityArray[Momentum]
        | Uncertain[Impulse]
        | Impulse
        | Uncertain[Momentum]
        | Momentum,
    ) -> UncertainArray[MagneticFlux]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[LinearChargeDensity],
        other: QuantityArray[LinearChargeDensity]
        | Uncertain[LinearChargeDensity]
        | LinearChargeDensity,
    ) -> UncertainArray[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[LinearChargeDensity],
        other: QuantityArray[MagneticFieldStrength]
        | Uncertain[MagneticFieldStrength]
        | MagneticFieldStrength,
    ) -> UncertainArray[Frequency]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[LinearChargeDensity],
        other: QuantityArray[MagneticFlux] | Uncertain[MagneticFlux] | MagneticFlux,
    ) -> UncertainArray[ElectricalResistivity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[LinearChargeDensity],
        other: QuantityArray[MagneticFluxDensity]
        | Uncertain[MagneticFluxDensity]
        | MagneticFluxDensity,
    ) -> UncertainArray[ResistancePerLength]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[LinearChargeDensity],
        other: QuantityArray[SurfaceTension]
        | Uncertain[SurfaceTension]
        | SurfaceTension,
    ) -> UncertainArray[ElectricFieldStrength]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Luminance],
        other: QuantityArray[Illuminance] | Uncertain[Illuminance] | Illuminance,
    ) -> UncertainArray[SolidAngle]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Luminance],
        other: QuantityArray[Luminance] | Uncertain[Luminance] | Luminance,
    ) -> UncertainArray[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Luminance],
        other: QuantityArray[LuminousIntensity]
        | Uncertain[LuminousIntensity]
        | LuminousIntensity,
    ) -> UncertainArray[Area]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[LuminousEfficacy],
        other: QuantityArray[Illuminance] | Uncertain[Illuminance] | Illuminance,
    ) -> UncertainArray[HeatFlux]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[LuminousEfficacy],
        other: QuantityArray[LuminousEfficacy]
        | Uncertain[LuminousEfficacy]
        | LuminousEfficacy,
    ) -> UncertainArray[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[LuminousEfficacy],
        other: QuantityArray[LuminousEnergy]
        | Uncertain[LuminousEnergy]
        | LuminousEnergy,
    ) -> UncertainArray[Energy]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[LuminousEfficacy],
        other: QuantityArray[LuminousExposure]
        | Uncertain[LuminousExposure]
        | LuminousExposure,
    ) -> UncertainArray[SurfaceTension]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[LuminousEfficacy],
        other: QuantityArray[LuminousFlux] | Uncertain[LuminousFlux] | LuminousFlux,
    ) -> UncertainArray[Power]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[LuminousEnergy],
        other: QuantityArray[Illuminance] | Uncertain[Illuminance] | Illuminance,
    ) -> UncertainArray[SurfaceActivity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[LuminousEnergy],
        other: QuantityArray[LuminousEnergy]
        | Uncertain[LuminousEnergy]
        | LuminousEnergy,
    ) -> UncertainArray[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[LuminousEnergy],
        other: QuantityArray[LuminousFlux] | Uncertain[LuminousFlux] | LuminousFlux,
    ) -> UncertainArray[Frequency]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[LuminousExposure],
        other: QuantityArray[Illuminance] | Uncertain[Illuminance] | Illuminance,
    ) -> UncertainArray[Frequency]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[LuminousExposure],
        other: QuantityArray[LuminousEnergy]
        | Uncertain[LuminousEnergy]
        | LuminousEnergy,
    ) -> UncertainArray[Area]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[LuminousExposure],
        other: QuantityArray[LuminousExposure]
        | Uncertain[LuminousExposure]
        | LuminousExposure,
    ) -> UncertainArray[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[LuminousExposure],
        other: QuantityArray[LuminousFlux] | Uncertain[LuminousFlux] | LuminousFlux,
    ) -> UncertainArray[KinematicViscosity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[LuminousFlux],
        other: QuantityArray[LuminousEnergy]
        | Uncertain[LuminousEnergy]
        | LuminousEnergy,
    ) -> UncertainArray[Time]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[LuminousFlux],
        other: QuantityArray[LuminousFlux] | Uncertain[LuminousFlux] | LuminousFlux,
    ) -> UncertainArray[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[LuminousIntensity],
        other: QuantityArray[LuminousFlux] | Uncertain[LuminousFlux] | LuminousFlux,
    ) -> UncertainArray[SolidAngle]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[LuminousIntensity],
        other: QuantityArray[LuminousIntensity]
        | Uncertain[LuminousIntensity]
        | LuminousIntensity,
    ) -> UncertainArray[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[MagneticFieldStrength],
        other: QuantityArray[Current] | Uncertain[Current] | Current,
    ) -> UncertainArray[Length]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[MagneticFieldStrength],
        other: QuantityArray[ElectricFieldStrength]
        | Uncertain[ElectricFieldStrength]
        | ElectricFieldStrength,
    ) -> UncertainArray[Resistance]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[MagneticFieldStrength],
        other: QuantityArray[EnergyDensity]
        | QuantityArray[Pressure]
        | Uncertain[EnergyDensity]
        | EnergyDensity
        | Uncertain[Pressure]
        | Pressure,
    ) -> UncertainArray[MagneticFluxDensity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[MagneticFieldStrength],
        other: QuantityArray[Force] | Uncertain[Force] | Force,
    ) -> UncertainArray[MagneticFlux]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[MagneticFieldStrength],
        other: QuantityArray[HeatFlux] | Uncertain[HeatFlux] | HeatFlux,
    ) -> UncertainArray[ElectricFieldStrength]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[MagneticFieldStrength],
        other: QuantityArray[LinearChargeDensity]
        | Uncertain[LinearChargeDensity]
        | LinearChargeDensity,
    ) -> UncertainArray[Time]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[MagneticFieldStrength],
        other: QuantityArray[MagneticFieldStrength]
        | Uncertain[MagneticFieldStrength]
        | MagneticFieldStrength,
    ) -> UncertainArray[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[MagneticFieldStrength],
        other: QuantityArray[MagneticFluxDensity]
        | Uncertain[MagneticFluxDensity]
        | MagneticFluxDensity,
    ) -> UncertainArray[Permeability]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[MagneticFieldStrength],
        other: QuantityArray[Voltage] | Uncertain[Voltage] | Voltage,
    ) -> UncertainArray[ElectricalResistivity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[MagneticFlux],
        other: QuantityArray[Charge] | Uncertain[Charge] | Charge,
    ) -> UncertainArray[Conductance]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[MagneticFlux],
        other: QuantityArray[DynamicViscosity]
        | Uncertain[DynamicViscosity]
        | DynamicViscosity,
    ) -> UncertainArray[VolumeChargeDensity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[MagneticFlux],
        other: QuantityArray[Energy] | Uncertain[Energy] | Energy,
    ) -> UncertainArray[Current]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[MagneticFlux],
        other: QuantityArray[Force] | Uncertain[Force] | Force,
    ) -> UncertainArray[MagneticFieldStrength]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[MagneticFlux],
        other: QuantityArray[Impulse]
        | QuantityArray[Momentum]
        | Uncertain[Impulse]
        | Impulse
        | Uncertain[Momentum]
        | Momentum,
    ) -> UncertainArray[LinearChargeDensity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[MagneticFlux],
        other: QuantityArray[KinematicViscosity]
        | Uncertain[KinematicViscosity]
        | KinematicViscosity,
    ) -> UncertainArray[SpecificCharge]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[MagneticFlux],
        other: QuantityArray[LinearChargeDensity]
        | Uncertain[LinearChargeDensity]
        | LinearChargeDensity,
    ) -> UncertainArray[ElectricalConductivity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[MagneticFlux],
        other: QuantityArray[MagneticFlux] | Uncertain[MagneticFlux] | MagneticFlux,
    ) -> UncertainArray[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[MagneticFlux],
        other: QuantityArray[MassFlowRate] | Uncertain[MassFlowRate] | MassFlowRate,
    ) -> UncertainArray[SurfaceChargeDensity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[MagneticFlux],
        other: QuantityArray[SpecificEnergy]
        | QuantityArray[VelocitySquared]
        | Uncertain[SpecificEnergy]
        | SpecificEnergy
        | Uncertain[VelocitySquared]
        | VelocitySquared,
    ) -> UncertainArray[SpecificCurrent]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[MagneticFlux],
        other: QuantityArray[SurfaceTension]
        | Uncertain[SurfaceTension]
        | SurfaceTension,
    ) -> UncertainArray[CurrentDensity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[MagneticFlux],
        other: QuantityArray[Voltage] | Uncertain[Voltage] | Voltage,
    ) -> UncertainArray[Frequency]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[MagneticFluxDensity],
        other: QuantityArray[DynamicViscosity]
        | Uncertain[DynamicViscosity]
        | DynamicViscosity,
    ) -> UncertainArray[LinearChargeDensity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[MagneticFluxDensity],
        other: QuantityArray[ElectricFieldStrength]
        | Uncertain[ElectricFieldStrength]
        | ElectricFieldStrength,
    ) -> UncertainArray[Velocity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[MagneticFluxDensity],
        other: QuantityArray[EnergyDensity]
        | QuantityArray[Pressure]
        | Uncertain[EnergyDensity]
        | EnergyDensity
        | Uncertain[Pressure]
        | Pressure,
    ) -> UncertainArray[MagneticFieldStrength]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[MagneticFluxDensity],
        other: QuantityArray[Frequency] | Uncertain[Frequency] | Frequency,
    ) -> UncertainArray[SpecificCharge]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[MagneticFluxDensity],
        other: QuantityArray[MagneticFlux] | Uncertain[MagneticFlux] | MagneticFlux,
    ) -> UncertainArray[Area]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[MagneticFluxDensity],
        other: QuantityArray[MagneticFluxDensity]
        | Uncertain[MagneticFluxDensity]
        | MagneticFluxDensity,
    ) -> UncertainArray[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[MagneticFluxDensity],
        other: QuantityArray[MassFlowRate] | Uncertain[MassFlowRate] | MassFlowRate,
    ) -> UncertainArray[Charge]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[MagneticFluxDensity],
        other: QuantityArray[SurfaceChargeDensity]
        | Uncertain[SurfaceChargeDensity]
        | SurfaceChargeDensity,
    ) -> UncertainArray[Conductance]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[MagneticFluxDensity],
        other: QuantityArray[SurfaceTension]
        | Uncertain[SurfaceTension]
        | SurfaceTension,
    ) -> UncertainArray[Current]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[MagneticFluxDensity],
        other: QuantityArray[Voltage] | Uncertain[Voltage] | Voltage,
    ) -> UncertainArray[KinematicViscosity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[MagneticFluxDensity],
        other: QuantityArray[VolumeChargeDensity]
        | Uncertain[VolumeChargeDensity]
        | VolumeChargeDensity,
    ) -> UncertainArray[ElectricalConductivity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Magnetization],
        other: QuantityArray[Magnetization] | Uncertain[Magnetization] | Magnetization,
    ) -> UncertainArray[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Mass],
        other: QuantityArray[Activity]
        | QuantityArray[Frequency]
        | Uncertain[Activity]
        | Activity
        | Uncertain[Frequency]
        | Frequency,
    ) -> UncertainArray[SpecificActivity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Mass],
        other: QuantityArray[AmountOfSubstance]
        | Uncertain[AmountOfSubstance]
        | AmountOfSubstance,
    ) -> UncertainArray[Molality]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Mass],
        other: QuantityArray[Charge] | Uncertain[Charge] | Charge,
    ) -> UncertainArray[SpecificCharge]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Mass],
        other: QuantityArray[Current] | Uncertain[Current] | Current,
    ) -> UncertainArray[SpecificCurrent]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Mass],
        other: QuantityArray[Energy] | Uncertain[Energy] | Energy,
    ) -> UncertainArray[SpecificEnergy]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Mass],
        other: QuantityArray[Entropy] | Uncertain[Entropy] | Entropy,
    ) -> UncertainArray[SpecificEntropy]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Mass],
        other: QuantityArray[FirstMomentOfMass]
        | Uncertain[FirstMomentOfMass]
        | FirstMomentOfMass,
    ) -> UncertainArray[Length]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Mass],
        other: QuantityArray[Force] | Uncertain[Force] | Force,
    ) -> UncertainArray[Acceleration]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Mass],
        other: QuantityArray[HeatCapacity] | Uncertain[HeatCapacity] | HeatCapacity,
    ) -> UncertainArray[SpecificHeatCapacity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Mass],
        other: QuantityArray[Impulse]
        | QuantityArray[Momentum]
        | Uncertain[Impulse]
        | Impulse
        | Uncertain[Momentum]
        | Momentum,
    ) -> UncertainArray[Velocity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Mass],
        other: QuantityArray[Mass] | Uncertain[Mass] | Mass,
    ) -> UncertainArray[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Mass],
        other: QuantityArray[MassFlowRate] | Uncertain[MassFlowRate] | MassFlowRate,
    ) -> UncertainArray[Frequency]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Mass],
        other: QuantityArray[MolarMass] | Uncertain[MolarMass] | MolarMass,
    ) -> UncertainArray[EntitiesPerAmount]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Mass],
        other: QuantityArray[MomentOfInertia]
        | Uncertain[MomentOfInertia]
        | MomentOfInertia,
    ) -> UncertainArray[Area]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Mass],
        other: QuantityArray[Power] | Uncertain[Power] | Power,
    ) -> UncertainArray[SpecificPower]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[MassFlowRate],
        other: QuantityArray[Current] | Uncertain[Current] | Current,
    ) -> UncertainArray[SpecificCharge]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[MassFlowRate],
        other: QuantityArray[Energy] | Uncertain[Energy] | Energy,
    ) -> UncertainArray[KinematicViscosity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[MassFlowRate],
        other: QuantityArray[Force] | Uncertain[Force] | Force,
    ) -> UncertainArray[Velocity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[MassFlowRate],
        other: QuantityArray[Impulse]
        | QuantityArray[Momentum]
        | Uncertain[Impulse]
        | Impulse
        | Uncertain[Momentum]
        | Momentum,
    ) -> UncertainArray[Length]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[MassFlowRate],
        other: QuantityArray[Mass] | Uncertain[Mass] | Mass,
    ) -> UncertainArray[Time]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[MassFlowRate],
        other: QuantityArray[MassFlowRate] | Uncertain[MassFlowRate] | MassFlowRate,
    ) -> UncertainArray[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[MassFlowRate],
        other: QuantityArray[MolarFlowRate] | Uncertain[MolarFlowRate] | MolarFlowRate,
    ) -> UncertainArray[Molality]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[MassFlowRate],
        other: QuantityArray[SurfaceTension]
        | Uncertain[SurfaceTension]
        | SurfaceTension,
    ) -> UncertainArray[Frequency]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[MassFlowRate],
        other: QuantityArray[ThermalConductance]
        | Uncertain[ThermalConductance]
        | ThermalConductance,
    ) -> UncertainArray[SpecificHeatCapacity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Molality],
        other: QuantityArray[AmountOfSubstance]
        | Uncertain[AmountOfSubstance]
        | AmountOfSubstance,
    ) -> UncertainArray[Mass]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Molality],
        other: QuantityArray[Molality] | Uncertain[Molality] | Molality,
    ) -> UncertainArray[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Molality],
        other: QuantityArray[MolarConcentration]
        | Uncertain[MolarConcentration]
        | MolarConcentration,
    ) -> UncertainArray[Density]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Molality],
        other: QuantityArray[MolarFlowRate] | Uncertain[MolarFlowRate] | MolarFlowRate,
    ) -> UncertainArray[MassFlowRate]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Molality],
        other: QuantityArray[Proportion] | Uncertain[Proportion] | Proportion,
    ) -> UncertainArray[MolarMass]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Molality],
        other: QuantityArray[SpecificCharge]
        | Uncertain[SpecificCharge]
        | SpecificCharge,
    ) -> UncertainArray[MolarCharge]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Molality],
        other: QuantityArray[SpecificEnergy]
        | QuantityArray[VelocitySquared]
        | Uncertain[SpecificEnergy]
        | SpecificEnergy
        | Uncertain[VelocitySquared]
        | VelocitySquared,
    ) -> UncertainArray[MolarEnergy]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Molality],
        other: QuantityArray[SpecificHeatCapacity]
        | Uncertain[SpecificHeatCapacity]
        | SpecificHeatCapacity,
    ) -> UncertainArray[MolarHeatCapacity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[MolarCharge],
        other: QuantityArray[Charge] | Uncertain[Charge] | Charge,
    ) -> UncertainArray[AmountOfSubstance]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[MolarCharge],
        other: QuantityArray[Current] | Uncertain[Current] | Current,
    ) -> UncertainArray[MolarFlowRate]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[MolarCharge],
        other: QuantityArray[MolarCharge] | Uncertain[MolarCharge] | MolarCharge,
    ) -> UncertainArray[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[MolarCharge],
        other: QuantityArray[MolarEnergy] | Uncertain[MolarEnergy] | MolarEnergy,
    ) -> UncertainArray[Voltage]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[MolarCharge],
        other: QuantityArray[SpecificCharge]
        | Uncertain[SpecificCharge]
        | SpecificCharge,
    ) -> UncertainArray[Molality]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[MolarCharge],
        other: QuantityArray[VolumeChargeDensity]
        | Uncertain[VolumeChargeDensity]
        | VolumeChargeDensity,
    ) -> UncertainArray[MolarConcentration]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[MolarConcentration],
        other: QuantityArray[AmountOfSubstance]
        | Uncertain[AmountOfSubstance]
        | AmountOfSubstance,
    ) -> UncertainArray[Volume]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[MolarConcentration],
        other: QuantityArray[Density] | Uncertain[Density] | Density,
    ) -> UncertainArray[MolarMass]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[MolarConcentration],
        other: QuantityArray[EnergyDensity]
        | QuantityArray[Pressure]
        | Uncertain[EnergyDensity]
        | EnergyDensity
        | Uncertain[Pressure]
        | Pressure,
    ) -> UncertainArray[MolarEnergy]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[MolarConcentration],
        other: QuantityArray[MolarConcentration]
        | Uncertain[MolarConcentration]
        | MolarConcentration,
    ) -> UncertainArray[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[MolarConcentration],
        other: QuantityArray[MolarFlowRate] | Uncertain[MolarFlowRate] | MolarFlowRate,
    ) -> UncertainArray[VolumetricFlowRate]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[MolarConcentration],
        other: QuantityArray[Proportion] | Uncertain[Proportion] | Proportion,
    ) -> UncertainArray[MolarVolume]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[MolarConcentration],
        other: QuantityArray[VolumeChargeDensity]
        | Uncertain[VolumeChargeDensity]
        | VolumeChargeDensity,
    ) -> UncertainArray[MolarCharge]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[MolarEnergy],
        other: QuantityArray[Energy] | Uncertain[Energy] | Energy,
    ) -> UncertainArray[AmountOfSubstance]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[MolarEnergy],
        other: QuantityArray[EnergyDensity]
        | QuantityArray[Pressure]
        | Uncertain[EnergyDensity]
        | EnergyDensity
        | Uncertain[Pressure]
        | Pressure,
    ) -> UncertainArray[MolarConcentration]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[MolarEnergy],
        other: QuantityArray[MolarEnergy] | Uncertain[MolarEnergy] | MolarEnergy,
    ) -> UncertainArray[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[MolarEnergy],
        other: QuantityArray[MolarHeatCapacity]
        | Uncertain[MolarHeatCapacity]
        | MolarHeatCapacity,
    ) -> UncertainArray[ReciprocalTemperature]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[MolarEnergy],
        other: QuantityArray[Power] | Uncertain[Power] | Power,
    ) -> UncertainArray[MolarFlowRate]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[MolarEnergy],
        other: QuantityArray[SpecificEnergy]
        | QuantityArray[VelocitySquared]
        | Uncertain[SpecificEnergy]
        | SpecificEnergy
        | Uncertain[VelocitySquared]
        | VelocitySquared,
    ) -> UncertainArray[Molality]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[MolarEntropy],
        other: QuantityArray[Entropy] | Uncertain[Entropy] | Entropy,
    ) -> UncertainArray[AmountOfSubstance]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[MolarEntropy],
        other: QuantityArray[MolarEntropy] | Uncertain[MolarEntropy] | MolarEntropy,
    ) -> UncertainArray[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[MolarFlowRate],
        other: QuantityArray[AmountOfSubstance]
        | Uncertain[AmountOfSubstance]
        | AmountOfSubstance,
    ) -> UncertainArray[Time]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[MolarFlowRate],
        other: QuantityArray[Current] | Uncertain[Current] | Current,
    ) -> UncertainArray[MolarCharge]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[MolarFlowRate],
        other: QuantityArray[Frequency] | Uncertain[Frequency] | Frequency,
    ) -> UncertainArray[EntitiesPerAmount]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[MolarFlowRate],
        other: QuantityArray[MassFlowRate] | Uncertain[MassFlowRate] | MassFlowRate,
    ) -> UncertainArray[MolarMass]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[MolarFlowRate],
        other: QuantityArray[MolarFlowRate] | Uncertain[MolarFlowRate] | MolarFlowRate,
    ) -> UncertainArray[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[MolarFlowRate],
        other: QuantityArray[Power] | Uncertain[Power] | Power,
    ) -> UncertainArray[MolarEnergy]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[MolarFlowRate],
        other: QuantityArray[ThermalConductance]
        | Uncertain[ThermalConductance]
        | ThermalConductance,
    ) -> UncertainArray[MolarHeatCapacity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[MolarFlowRate],
        other: QuantityArray[VolumetricFlowRate]
        | Uncertain[VolumetricFlowRate]
        | VolumetricFlowRate,
    ) -> UncertainArray[MolarVolume]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[MolarHeatCapacity],
        other: QuantityArray[HeatCapacity] | Uncertain[HeatCapacity] | HeatCapacity,
    ) -> UncertainArray[AmountOfSubstance]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[MolarHeatCapacity],
        other: QuantityArray[MolarEnergy] | Uncertain[MolarEnergy] | MolarEnergy,
    ) -> UncertainArray[TemperatureDelta]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[MolarHeatCapacity],
        other: QuantityArray[MolarHeatCapacity]
        | Uncertain[MolarHeatCapacity]
        | MolarHeatCapacity,
    ) -> UncertainArray[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[MolarHeatCapacity],
        other: QuantityArray[SpecificHeatCapacity]
        | Uncertain[SpecificHeatCapacity]
        | SpecificHeatCapacity,
    ) -> UncertainArray[Molality]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[MolarHeatCapacity],
        other: QuantityArray[ThermalConductance]
        | Uncertain[ThermalConductance]
        | ThermalConductance,
    ) -> UncertainArray[MolarFlowRate]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[MolarMass],
        other: QuantityArray[Density] | Uncertain[Density] | Density,
    ) -> UncertainArray[MolarConcentration]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[MolarMass],
        other: QuantityArray[Mass] | Uncertain[Mass] | Mass,
    ) -> UncertainArray[AmountOfSubstance]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[MolarMass],
        other: QuantityArray[MassFlowRate] | Uncertain[MassFlowRate] | MassFlowRate,
    ) -> UncertainArray[MolarFlowRate]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[MolarMass],
        other: QuantityArray[MolarCharge] | Uncertain[MolarCharge] | MolarCharge,
    ) -> UncertainArray[SpecificCharge]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[MolarMass],
        other: QuantityArray[MolarHeatCapacity]
        | Uncertain[MolarHeatCapacity]
        | MolarHeatCapacity,
    ) -> UncertainArray[SpecificHeatCapacity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[MolarMass],
        other: QuantityArray[MolarMass] | Uncertain[MolarMass] | MolarMass,
    ) -> UncertainArray[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[MolarMass],
        other: QuantityArray[Proportion] | Uncertain[Proportion] | Proportion,
    ) -> UncertainArray[Molality]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[MolarVolume],
        other: QuantityArray[MolarCharge] | Uncertain[MolarCharge] | MolarCharge,
    ) -> UncertainArray[VolumeChargeDensity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[MolarVolume],
        other: QuantityArray[MolarMass] | Uncertain[MolarMass] | MolarMass,
    ) -> UncertainArray[Density]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[MolarVolume],
        other: QuantityArray[MolarVolume] | Uncertain[MolarVolume] | MolarVolume,
    ) -> UncertainArray[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[MolarVolume],
        other: QuantityArray[Proportion] | Uncertain[Proportion] | Proportion,
    ) -> UncertainArray[MolarConcentration]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[MolarVolume],
        other: QuantityArray[Volume] | Uncertain[Volume] | Volume,
    ) -> UncertainArray[AmountOfSubstance]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[MolarVolume],
        other: QuantityArray[VolumetricFlowRate]
        | Uncertain[VolumetricFlowRate]
        | VolumetricFlowRate,
    ) -> UncertainArray[MolarFlowRate]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[MomentOfInertia],
        other: QuantityArray[AngularMomentum]
        | Uncertain[AngularMomentum]
        | AngularMomentum,
    ) -> UncertainArray[AngularVelocity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[MomentOfInertia],
        other: QuantityArray[Energy] | Uncertain[Energy] | Energy,
    ) -> UncertainArray[AngularVelocitySquared]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[MomentOfInertia],
        other: QuantityArray[MomentOfInertia]
        | Uncertain[MomentOfInertia]
        | MomentOfInertia,
    ) -> UncertainArray[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[MomentOfInertia],
        other: QuantityArray[Torque] | Uncertain[Torque] | Torque,
    ) -> UncertainArray[AngularAcceleration]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Momentum],
        other: QuantityArray[Acceleration] | Uncertain[Acceleration] | Acceleration,
    ) -> UncertainArray[SpecificActivity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Momentum],
        other: QuantityArray[Energy] | Uncertain[Energy] | Energy,
    ) -> UncertainArray[Velocity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Momentum],
        other: QuantityArray[EnergyDensity]
        | QuantityArray[Pressure]
        | Uncertain[EnergyDensity]
        | EnergyDensity
        | Uncertain[Pressure]
        | Pressure,
    ) -> UncertainArray[SurfaceActivity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Momentum],
        other: QuantityArray[FirstMomentOfMass]
        | Uncertain[FirstMomentOfMass]
        | FirstMomentOfMass,
    ) -> UncertainArray[Time]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Momentum],
        other: QuantityArray[Force] | Uncertain[Force] | Force,
    ) -> UncertainArray[Frequency]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Momentum],
        other: QuantityArray[Impulse]
        | QuantityArray[Momentum]
        | Uncertain[Impulse]
        | Impulse
        | Uncertain[Momentum]
        | Momentum,
    ) -> UncertainArray[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Momentum],
        other: QuantityArray[Power] | Uncertain[Power] | Power,
    ) -> UncertainArray[Acceleration]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Permeability],
        other: QuantityArray[ElectricalResistivity]
        | Uncertain[ElectricalResistivity]
        | ElectricalResistivity,
    ) -> UncertainArray[KinematicViscosity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Permeability],
        other: QuantityArray[Force] | Uncertain[Force] | Force,
    ) -> UncertainArray[CurrentSquared]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Permeability],
        other: QuantityArray[Inductance] | Uncertain[Inductance] | Inductance,
    ) -> UncertainArray[Length]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Permeability],
        other: QuantityArray[MagneticFluxDensity]
        | Uncertain[MagneticFluxDensity]
        | MagneticFluxDensity,
    ) -> UncertainArray[MagneticFieldStrength]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Permeability],
        other: QuantityArray[Permeability] | Uncertain[Permeability] | Permeability,
    ) -> UncertainArray[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Permeability],
        other: QuantityArray[Resistance] | Uncertain[Resistance] | Resistance,
    ) -> UncertainArray[Velocity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Permeability],
        other: QuantityArray[ResistancePerLength]
        | Uncertain[ResistancePerLength]
        | ResistancePerLength,
    ) -> UncertainArray[Frequency]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Permittivity],
        other: QuantityArray[Capacitance] | Uncertain[Capacitance] | Capacitance,
    ) -> UncertainArray[Length]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Permittivity],
        other: QuantityArray[Conductance] | Uncertain[Conductance] | Conductance,
    ) -> UncertainArray[Velocity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Permittivity],
        other: QuantityArray[ElectricFluxDensity]
        | QuantityArray[SurfaceChargeDensity]
        | Uncertain[ElectricFluxDensity]
        | ElectricFluxDensity
        | Uncertain[SurfaceChargeDensity]
        | SurfaceChargeDensity,
    ) -> UncertainArray[ElectricFieldStrength]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Permittivity],
        other: QuantityArray[ElectricalConductivity]
        | Uncertain[ElectricalConductivity]
        | ElectricalConductivity,
    ) -> UncertainArray[Frequency]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Permittivity],
        other: QuantityArray[EnergyDensity]
        | QuantityArray[Pressure]
        | Uncertain[EnergyDensity]
        | EnergyDensity
        | Uncertain[Pressure]
        | Pressure,
    ) -> UncertainArray[ElectricFieldStrengthSquared]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Permittivity],
        other: QuantityArray[Force] | Uncertain[Force] | Force,
    ) -> UncertainArray[VoltageSquared]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Permittivity],
        other: QuantityArray[LinearChargeDensity]
        | Uncertain[LinearChargeDensity]
        | LinearChargeDensity,
    ) -> UncertainArray[Voltage]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Permittivity],
        other: QuantityArray[Permittivity] | Uncertain[Permittivity] | Permittivity,
    ) -> UncertainArray[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Permittivity],
        other: QuantityArray[Time] | Uncertain[Time] | Time,
    ) -> UncertainArray[ElectricalResistivity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Power],
        other: QuantityArray[CurrentSquared]
        | Uncertain[CurrentSquared]
        | CurrentSquared,
    ) -> UncertainArray[Conductance]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Power],
        other: QuantityArray[Energy] | Uncertain[Energy] | Energy,
    ) -> UncertainArray[Time]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Power],
        other: QuantityArray[LuminousFlux] | Uncertain[LuminousFlux] | LuminousFlux,
    ) -> UncertainArray[LuminousEfficacy]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Power],
        other: QuantityArray[Power] | Uncertain[Power] | Power,
    ) -> UncertainArray[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Power],
        other: QuantityArray[TemperatureDelta]
        | Uncertain[TemperatureDelta]
        | TemperatureDelta,
    ) -> UncertainArray[ThermalResistance]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Power],
        other: QuantityArray[ThermalConductance]
        | Uncertain[ThermalConductance]
        | ThermalConductance,
    ) -> UncertainArray[ReciprocalTemperature]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Power],
        other: QuantityArray[VoltageSquared]
        | Uncertain[VoltageSquared]
        | VoltageSquared,
    ) -> UncertainArray[Resistance]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Pressure],
        other: QuantityArray[DynamicViscosity]
        | Uncertain[DynamicViscosity]
        | DynamicViscosity,
    ) -> UncertainArray[Time]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Pressure],
        other: QuantityArray[Energy] | Uncertain[Energy] | Energy,
    ) -> UncertainArray[Volume]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Pressure],
        other: QuantityArray[EnergyDensity]
        | QuantityArray[Pressure]
        | Uncertain[EnergyDensity]
        | EnergyDensity
        | Uncertain[Pressure]
        | Pressure,
    ) -> UncertainArray[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Pressure],
        other: QuantityArray[Force] | Uncertain[Force] | Force,
    ) -> UncertainArray[Area]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Pressure],
        other: QuantityArray[HeatFlux] | Uncertain[HeatFlux] | HeatFlux,
    ) -> UncertainArray[Velocity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Pressure],
        other: QuantityArray[MolarEnergy] | Uncertain[MolarEnergy] | MolarEnergy,
    ) -> UncertainArray[MolarVolume]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Pressure],
        other: QuantityArray[Power] | Uncertain[Power] | Power,
    ) -> UncertainArray[VolumetricFlowRate]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Pressure],
        other: QuantityArray[SurfaceTension]
        | Uncertain[SurfaceTension]
        | SurfaceTension,
    ) -> UncertainArray[Length]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Proportion],
        other: QuantityArray[AbsorbedDose] | Uncertain[AbsorbedDose] | AbsorbedDose,
    ) -> UncertainArray[AbsorbedDose]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Proportion],
        other: QuantityArray[AbsorbedDoseRate]
        | Uncertain[AbsorbedDoseRate]
        | AbsorbedDoseRate,
    ) -> UncertainArray[AbsorbedDoseRate]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Proportion],
        other: QuantityArray[Acceleration] | Uncertain[Acceleration] | Acceleration,
    ) -> UncertainArray[Acceleration]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Proportion],
        other: QuantityArray[Activity] | Uncertain[Activity] | Activity,
    ) -> UncertainArray[Activity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Proportion],
        other: QuantityArray[ActivityConcentration]
        | Uncertain[ActivityConcentration]
        | ActivityConcentration,
    ) -> UncertainArray[ActivityConcentration]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Proportion],
        other: QuantityArray[AmountOfSubstance]
        | Uncertain[AmountOfSubstance]
        | AmountOfSubstance,
    ) -> UncertainArray[AmountOfSubstance]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Proportion],
        other: QuantityArray[AngularAcceleration]
        | Uncertain[AngularAcceleration]
        | AngularAcceleration,
    ) -> UncertainArray[AngularAcceleration]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Proportion],
        other: QuantityArray[AngularDisplacement]
        | Uncertain[AngularDisplacement]
        | AngularDisplacement,
    ) -> UncertainArray[AngularDisplacement]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Proportion],
        other: QuantityArray[AngularJerk] | Uncertain[AngularJerk] | AngularJerk,
    ) -> UncertainArray[AngularJerk]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Proportion],
        other: QuantityArray[AngularMomentum]
        | Uncertain[AngularMomentum]
        | AngularMomentum,
    ) -> UncertainArray[AngularMomentum]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Proportion],
        other: QuantityArray[AngularVelocity]
        | Uncertain[AngularVelocity]
        | AngularVelocity,
    ) -> UncertainArray[AngularVelocity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Proportion],
        other: QuantityArray[AngularVelocitySquared]
        | Uncertain[AngularVelocitySquared]
        | AngularVelocitySquared,
    ) -> UncertainArray[AngularVelocitySquared]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Proportion],
        other: QuantityArray[ApparentPower] | Uncertain[ApparentPower] | ApparentPower,
    ) -> UncertainArray[ApparentPower]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Proportion],
        other: QuantityArray[Area] | Uncertain[Area] | Area,
    ) -> UncertainArray[Area]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Proportion],
        other: QuantityArray[BaudRate] | Uncertain[BaudRate] | BaudRate,
    ) -> UncertainArray[BaudRate]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Proportion],
        other: QuantityArray[Capacitance] | Uncertain[Capacitance] | Capacitance,
    ) -> UncertainArray[Capacitance]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Proportion],
        other: QuantityArray[CatalyticActivity]
        | Uncertain[CatalyticActivity]
        | CatalyticActivity,
    ) -> UncertainArray[CatalyticActivity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Proportion],
        other: QuantityArray[Charge] | Uncertain[Charge] | Charge,
    ) -> UncertainArray[Charge]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Proportion],
        other: QuantityArray[Conductance] | Uncertain[Conductance] | Conductance,
    ) -> UncertainArray[Conductance]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Proportion],
        other: QuantityArray[Current] | Uncertain[Current] | Current,
    ) -> UncertainArray[Current]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Proportion],
        other: QuantityArray[CurrentDensity]
        | Uncertain[CurrentDensity]
        | CurrentDensity,
    ) -> UncertainArray[CurrentDensity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Proportion],
        other: QuantityArray[CurrentSquared]
        | Uncertain[CurrentSquared]
        | CurrentSquared,
    ) -> UncertainArray[CurrentSquared]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Proportion],
        other: QuantityArray[Data] | Uncertain[Data] | Data,
    ) -> UncertainArray[Data]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Proportion],
        other: QuantityArray[DataRate] | Uncertain[DataRate] | DataRate,
    ) -> UncertainArray[DataRate]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Proportion],
        other: QuantityArray[Density] | Uncertain[Density] | Density,
    ) -> UncertainArray[Density]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Proportion],
        other: QuantityArray[DynamicViscosity]
        | Uncertain[DynamicViscosity]
        | DynamicViscosity,
    ) -> UncertainArray[DynamicViscosity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Proportion],
        other: QuantityArray[ElectricFieldStrength]
        | Uncertain[ElectricFieldStrength]
        | ElectricFieldStrength,
    ) -> UncertainArray[ElectricFieldStrength]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Proportion],
        other: QuantityArray[ElectricFieldStrengthSquared]
        | Uncertain[ElectricFieldStrengthSquared]
        | ElectricFieldStrengthSquared,
    ) -> UncertainArray[ElectricFieldStrengthSquared]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Proportion],
        other: QuantityArray[ElectricFluxDensity]
        | Uncertain[ElectricFluxDensity]
        | ElectricFluxDensity,
    ) -> UncertainArray[ElectricFluxDensity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Proportion],
        other: QuantityArray[ElectricalConductivity]
        | Uncertain[ElectricalConductivity]
        | ElectricalConductivity,
    ) -> UncertainArray[ElectricalConductivity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Proportion],
        other: QuantityArray[ElectricalResistivity]
        | Uncertain[ElectricalResistivity]
        | ElectricalResistivity,
    ) -> UncertainArray[ElectricalResistivity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Proportion],
        other: QuantityArray[Energy] | Uncertain[Energy] | Energy,
    ) -> UncertainArray[Energy]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Proportion],
        other: QuantityArray[EnergyDensity] | Uncertain[EnergyDensity] | EnergyDensity,
    ) -> UncertainArray[EnergyDensity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Proportion],
        other: QuantityArray[EntitiesPerAmount]
        | Uncertain[EntitiesPerAmount]
        | EntitiesPerAmount,
    ) -> UncertainArray[EntitiesPerAmount]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Proportion],
        other: QuantityArray[Entropy] | Uncertain[Entropy] | Entropy,
    ) -> UncertainArray[Entropy]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Proportion],
        other: QuantityArray[EquivalentDose]
        | Uncertain[EquivalentDose]
        | EquivalentDose,
    ) -> UncertainArray[EquivalentDose]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Proportion],
        other: QuantityArray[EquivalentDoseRate]
        | Uncertain[EquivalentDoseRate]
        | EquivalentDoseRate,
    ) -> UncertainArray[EquivalentDoseRate]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Proportion],
        other: QuantityArray[Exposure] | Uncertain[Exposure] | Exposure,
    ) -> UncertainArray[Exposure]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Proportion],
        other: QuantityArray[ExposureRate] | Uncertain[ExposureRate] | ExposureRate,
    ) -> UncertainArray[ExposureRate]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Proportion],
        other: QuantityArray[FirstMomentOfMass]
        | Uncertain[FirstMomentOfMass]
        | FirstMomentOfMass,
    ) -> UncertainArray[FirstMomentOfMass]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Proportion],
        other: QuantityArray[Fluence] | Uncertain[Fluence] | Fluence,
    ) -> UncertainArray[Fluence]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Proportion],
        other: QuantityArray[Force] | Uncertain[Force] | Force,
    ) -> UncertainArray[Force]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Proportion],
        other: QuantityArray[Frequency] | Uncertain[Frequency] | Frequency,
    ) -> UncertainArray[Frequency]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Proportion],
        other: QuantityArray[HeatCapacity] | Uncertain[HeatCapacity] | HeatCapacity,
    ) -> UncertainArray[HeatCapacity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Proportion],
        other: QuantityArray[HeatFlux] | Uncertain[HeatFlux] | HeatFlux,
    ) -> UncertainArray[HeatFlux]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Proportion],
        other: QuantityArray[HeatingRate] | Uncertain[HeatingRate] | HeatingRate,
    ) -> UncertainArray[HeatingRate]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Proportion],
        other: QuantityArray[Illuminance] | Uncertain[Illuminance] | Illuminance,
    ) -> UncertainArray[Illuminance]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Proportion],
        other: QuantityArray[Impedance] | Uncertain[Impedance] | Impedance,
    ) -> UncertainArray[Impedance]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Proportion],
        other: QuantityArray[Impulse] | Uncertain[Impulse] | Impulse,
    ) -> UncertainArray[Impulse]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Proportion],
        other: QuantityArray[Inductance] | Uncertain[Inductance] | Inductance,
    ) -> UncertainArray[Inductance]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Proportion],
        other: QuantityArray[Jerk] | Uncertain[Jerk] | Jerk,
    ) -> UncertainArray[Jerk]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Proportion],
        other: QuantityArray[KinematicViscosity]
        | Uncertain[KinematicViscosity]
        | KinematicViscosity,
    ) -> UncertainArray[KinematicViscosity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Proportion],
        other: QuantityArray[Length] | Uncertain[Length] | Length,
    ) -> UncertainArray[Length]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Proportion],
        other: QuantityArray[LengthTemperature]
        | Uncertain[LengthTemperature]
        | LengthTemperature,
    ) -> UncertainArray[LengthTemperature]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Proportion],
        other: QuantityArray[LinearChargeDensity]
        | Uncertain[LinearChargeDensity]
        | LinearChargeDensity,
    ) -> UncertainArray[LinearChargeDensity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Proportion],
        other: QuantityArray[Luminance] | Uncertain[Luminance] | Luminance,
    ) -> UncertainArray[Luminance]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Proportion],
        other: QuantityArray[LuminousEfficacy]
        | Uncertain[LuminousEfficacy]
        | LuminousEfficacy,
    ) -> UncertainArray[LuminousEfficacy]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Proportion],
        other: QuantityArray[LuminousEnergy]
        | Uncertain[LuminousEnergy]
        | LuminousEnergy,
    ) -> UncertainArray[LuminousEnergy]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Proportion],
        other: QuantityArray[LuminousExposure]
        | Uncertain[LuminousExposure]
        | LuminousExposure,
    ) -> UncertainArray[LuminousExposure]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Proportion],
        other: QuantityArray[LuminousFlux] | Uncertain[LuminousFlux] | LuminousFlux,
    ) -> UncertainArray[LuminousFlux]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Proportion],
        other: QuantityArray[LuminousIntensity]
        | Uncertain[LuminousIntensity]
        | LuminousIntensity,
    ) -> UncertainArray[LuminousIntensity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Proportion],
        other: QuantityArray[MagneticFieldStrength]
        | Uncertain[MagneticFieldStrength]
        | MagneticFieldStrength,
    ) -> UncertainArray[MagneticFieldStrength]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Proportion],
        other: QuantityArray[MagneticFlux] | Uncertain[MagneticFlux] | MagneticFlux,
    ) -> UncertainArray[MagneticFlux]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Proportion],
        other: QuantityArray[MagneticFluxDensity]
        | Uncertain[MagneticFluxDensity]
        | MagneticFluxDensity,
    ) -> UncertainArray[MagneticFluxDensity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Proportion],
        other: QuantityArray[Magnetization] | Uncertain[Magnetization] | Magnetization,
    ) -> UncertainArray[Magnetization]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Proportion],
        other: QuantityArray[Mass] | Uncertain[Mass] | Mass,
    ) -> UncertainArray[Mass]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Proportion],
        other: QuantityArray[MassFlowRate] | Uncertain[MassFlowRate] | MassFlowRate,
    ) -> UncertainArray[MassFlowRate]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Proportion],
        other: QuantityArray[Molality] | Uncertain[Molality] | Molality,
    ) -> UncertainArray[Molality]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Proportion],
        other: QuantityArray[MolarCharge] | Uncertain[MolarCharge] | MolarCharge,
    ) -> UncertainArray[MolarCharge]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Proportion],
        other: QuantityArray[MolarConcentration]
        | Uncertain[MolarConcentration]
        | MolarConcentration,
    ) -> UncertainArray[MolarConcentration]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Proportion],
        other: QuantityArray[MolarEnergy] | Uncertain[MolarEnergy] | MolarEnergy,
    ) -> UncertainArray[MolarEnergy]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Proportion],
        other: QuantityArray[MolarEntropy] | Uncertain[MolarEntropy] | MolarEntropy,
    ) -> UncertainArray[MolarEntropy]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Proportion],
        other: QuantityArray[MolarFlowRate] | Uncertain[MolarFlowRate] | MolarFlowRate,
    ) -> UncertainArray[MolarFlowRate]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Proportion],
        other: QuantityArray[MolarHeatCapacity]
        | Uncertain[MolarHeatCapacity]
        | MolarHeatCapacity,
    ) -> UncertainArray[MolarHeatCapacity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Proportion],
        other: QuantityArray[MolarMass] | Uncertain[MolarMass] | MolarMass,
    ) -> UncertainArray[MolarMass]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Proportion],
        other: QuantityArray[MolarVolume] | Uncertain[MolarVolume] | MolarVolume,
    ) -> UncertainArray[MolarVolume]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Proportion],
        other: QuantityArray[MomentOfInertia]
        | Uncertain[MomentOfInertia]
        | MomentOfInertia,
    ) -> UncertainArray[MomentOfInertia]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Proportion],
        other: QuantityArray[Momentum] | Uncertain[Momentum] | Momentum,
    ) -> UncertainArray[Momentum]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Proportion],
        other: QuantityArray[Permeability] | Uncertain[Permeability] | Permeability,
    ) -> UncertainArray[Permeability]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Proportion],
        other: QuantityArray[Permittivity] | Uncertain[Permittivity] | Permittivity,
    ) -> UncertainArray[Permittivity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Proportion],
        other: QuantityArray[Power] | Uncertain[Power] | Power,
    ) -> UncertainArray[Power]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Proportion],
        other: QuantityArray[Pressure] | Uncertain[Pressure] | Pressure,
    ) -> UncertainArray[Pressure]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Proportion],
        other: QuantityArray[Proportion] | Uncertain[Proportion] | Proportion,
    ) -> UncertainArray[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Proportion],
        other: QuantityArray[Reactance] | Uncertain[Reactance] | Reactance,
    ) -> UncertainArray[Reactance]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Proportion],
        other: QuantityArray[ReactivePower] | Uncertain[ReactivePower] | ReactivePower,
    ) -> UncertainArray[ReactivePower]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Proportion],
        other: QuantityArray[ReciprocalTemperature]
        | Uncertain[ReciprocalTemperature]
        | ReciprocalTemperature,
    ) -> UncertainArray[ReciprocalTemperature]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Proportion],
        other: QuantityArray[Resistance] | Uncertain[Resistance] | Resistance,
    ) -> UncertainArray[Resistance]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Proportion],
        other: QuantityArray[ResistancePerLength]
        | Uncertain[ResistancePerLength]
        | ResistancePerLength,
    ) -> UncertainArray[ResistancePerLength]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Proportion],
        other: QuantityArray[SampleRate] | Uncertain[SampleRate] | SampleRate,
    ) -> UncertainArray[SampleRate]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Proportion],
        other: QuantityArray[SamplingPeriod]
        | Uncertain[SamplingPeriod]
        | SamplingPeriod,
    ) -> UncertainArray[SamplingPeriod]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Proportion],
        other: QuantityArray[Snap] | Uncertain[Snap] | Snap,
    ) -> UncertainArray[Snap]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Proportion],
        other: QuantityArray[SolidAngle] | Uncertain[SolidAngle] | SolidAngle,
    ) -> UncertainArray[SolidAngle]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Proportion],
        other: QuantityArray[SpecificActivity]
        | Uncertain[SpecificActivity]
        | SpecificActivity,
    ) -> UncertainArray[SpecificActivity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Proportion],
        other: QuantityArray[SpecificCharge]
        | Uncertain[SpecificCharge]
        | SpecificCharge,
    ) -> UncertainArray[SpecificCharge]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Proportion],
        other: QuantityArray[SpecificCurrent]
        | Uncertain[SpecificCurrent]
        | SpecificCurrent,
    ) -> UncertainArray[SpecificCurrent]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Proportion],
        other: QuantityArray[SpecificEnergy]
        | Uncertain[SpecificEnergy]
        | SpecificEnergy,
    ) -> UncertainArray[SpecificEnergy]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Proportion],
        other: QuantityArray[SpecificEntropy]
        | Uncertain[SpecificEntropy]
        | SpecificEntropy,
    ) -> UncertainArray[SpecificEntropy]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Proportion],
        other: QuantityArray[SpecificHeatCapacity]
        | Uncertain[SpecificHeatCapacity]
        | SpecificHeatCapacity,
    ) -> UncertainArray[SpecificHeatCapacity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Proportion],
        other: QuantityArray[SpecificPower] | Uncertain[SpecificPower] | SpecificPower,
    ) -> UncertainArray[SpecificPower]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Proportion],
        other: QuantityArray[Stress] | Uncertain[Stress] | Stress,
    ) -> UncertainArray[Stress]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Proportion],
        other: QuantityArray[SurfaceActivity]
        | Uncertain[SurfaceActivity]
        | SurfaceActivity,
    ) -> UncertainArray[SurfaceActivity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Proportion],
        other: QuantityArray[SurfaceChargeDensity]
        | Uncertain[SurfaceChargeDensity]
        | SurfaceChargeDensity,
    ) -> UncertainArray[SurfaceChargeDensity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Proportion],
        other: QuantityArray[SurfaceTension]
        | Uncertain[SurfaceTension]
        | SurfaceTension,
    ) -> UncertainArray[SurfaceTension]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Proportion],
        other: QuantityArray[TemperatureDelta]
        | Uncertain[TemperatureDelta]
        | TemperatureDelta,
    ) -> UncertainArray[TemperatureDelta]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Proportion],
        other: QuantityArray[TemperatureGradient]
        | Uncertain[TemperatureGradient]
        | TemperatureGradient,
    ) -> UncertainArray[TemperatureGradient]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Proportion],
        other: QuantityArray[ThermalConductance]
        | Uncertain[ThermalConductance]
        | ThermalConductance,
    ) -> UncertainArray[ThermalConductance]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Proportion],
        other: QuantityArray[ThermalConductivity]
        | Uncertain[ThermalConductivity]
        | ThermalConductivity,
    ) -> UncertainArray[ThermalConductivity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Proportion],
        other: QuantityArray[ThermalResistance]
        | Uncertain[ThermalResistance]
        | ThermalResistance,
    ) -> UncertainArray[ThermalResistance]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Proportion],
        other: QuantityArray[Time] | Uncertain[Time] | Time,
    ) -> UncertainArray[Time]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Proportion],
        other: QuantityArray[TimeCubed] | Uncertain[TimeCubed] | TimeCubed,
    ) -> UncertainArray[TimeCubed]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Proportion],
        other: QuantityArray[TimeFourthPower]
        | Uncertain[TimeFourthPower]
        | TimeFourthPower,
    ) -> UncertainArray[TimeFourthPower]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Proportion],
        other: QuantityArray[TimeSquared] | Uncertain[TimeSquared] | TimeSquared,
    ) -> UncertainArray[TimeSquared]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Proportion],
        other: QuantityArray[Torque] | Uncertain[Torque] | Torque,
    ) -> UncertainArray[Torque]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Proportion],
        other: QuantityArray[Velocity] | Uncertain[Velocity] | Velocity,
    ) -> UncertainArray[Velocity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Proportion],
        other: QuantityArray[VelocitySquared]
        | Uncertain[VelocitySquared]
        | VelocitySquared,
    ) -> UncertainArray[VelocitySquared]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Proportion],
        other: QuantityArray[Voltage] | Uncertain[Voltage] | Voltage,
    ) -> UncertainArray[Voltage]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Proportion],
        other: QuantityArray[VoltageSquared]
        | Uncertain[VoltageSquared]
        | VoltageSquared,
    ) -> UncertainArray[VoltageSquared]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Proportion],
        other: QuantityArray[Volume] | Uncertain[Volume] | Volume,
    ) -> UncertainArray[Volume]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Proportion],
        other: QuantityArray[VolumeChargeDensity]
        | Uncertain[VolumeChargeDensity]
        | VolumeChargeDensity,
    ) -> UncertainArray[VolumeChargeDensity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Proportion],
        other: QuantityArray[VolumetricFlowRate]
        | Uncertain[VolumetricFlowRate]
        | VolumetricFlowRate,
    ) -> UncertainArray[VolumetricFlowRate]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Reactance],
        other: QuantityArray[Reactance] | Uncertain[Reactance] | Reactance,
    ) -> UncertainArray[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[ReactivePower],
        other: QuantityArray[ReactivePower] | Uncertain[ReactivePower] | ReactivePower,
    ) -> UncertainArray[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[ReciprocalTemperature],
        other: QuantityArray[Frequency] | Uncertain[Frequency] | Frequency,
    ) -> UncertainArray[HeatingRate]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[ReciprocalTemperature],
        other: QuantityArray[HeatCapacity] | Uncertain[HeatCapacity] | HeatCapacity,
    ) -> UncertainArray[Energy]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[ReciprocalTemperature],
        other: QuantityArray[Length] | Uncertain[Length] | Length,
    ) -> UncertainArray[LengthTemperature]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[ReciprocalTemperature],
        other: QuantityArray[MolarHeatCapacity]
        | Uncertain[MolarHeatCapacity]
        | MolarHeatCapacity,
    ) -> UncertainArray[MolarEnergy]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[ReciprocalTemperature],
        other: QuantityArray[Proportion] | Uncertain[Proportion] | Proportion,
    ) -> UncertainArray[TemperatureDelta]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[ReciprocalTemperature],
        other: QuantityArray[ReciprocalTemperature]
        | Uncertain[ReciprocalTemperature]
        | ReciprocalTemperature,
    ) -> UncertainArray[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[ReciprocalTemperature],
        other: QuantityArray[ThermalConductance]
        | Uncertain[ThermalConductance]
        | ThermalConductance,
    ) -> UncertainArray[Power]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Resistance],
        other: QuantityArray[ElectricFieldStrength]
        | Uncertain[ElectricFieldStrength]
        | ElectricFieldStrength,
    ) -> UncertainArray[MagneticFieldStrength]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Resistance],
        other: QuantityArray[ElectricFieldStrengthSquared]
        | Uncertain[ElectricFieldStrengthSquared]
        | ElectricFieldStrengthSquared,
    ) -> UncertainArray[HeatFlux]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Resistance],
        other: QuantityArray[ElectricalResistivity]
        | Uncertain[ElectricalResistivity]
        | ElectricalResistivity,
    ) -> UncertainArray[Length]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Resistance],
        other: QuantityArray[Inductance] | Uncertain[Inductance] | Inductance,
    ) -> UncertainArray[Time]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Resistance],
        other: QuantityArray[MagneticFlux] | Uncertain[MagneticFlux] | MagneticFlux,
    ) -> UncertainArray[Charge]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Resistance],
        other: QuantityArray[MagneticFluxDensity]
        | Uncertain[MagneticFluxDensity]
        | MagneticFluxDensity,
    ) -> UncertainArray[SurfaceChargeDensity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Resistance],
        other: QuantityArray[Power] | Uncertain[Power] | Power,
    ) -> UncertainArray[CurrentSquared]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Resistance],
        other: QuantityArray[Proportion] | Uncertain[Proportion] | Proportion,
    ) -> UncertainArray[Conductance]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Resistance],
        other: QuantityArray[Resistance] | Uncertain[Resistance] | Resistance,
    ) -> UncertainArray[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Resistance],
        other: QuantityArray[Time] | Uncertain[Time] | Time,
    ) -> UncertainArray[Capacitance]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Resistance],
        other: QuantityArray[Voltage] | Uncertain[Voltage] | Voltage,
    ) -> UncertainArray[Current]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Resistance],
        other: QuantityArray[VoltageSquared]
        | Uncertain[VoltageSquared]
        | VoltageSquared,
    ) -> UncertainArray[Power]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[ResistancePerLength],
        other: QuantityArray[ElectricFieldStrength]
        | Uncertain[ElectricFieldStrength]
        | ElectricFieldStrength,
    ) -> UncertainArray[Current]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[ResistancePerLength],
        other: QuantityArray[ElectricalResistivity]
        | Uncertain[ElectricalResistivity]
        | ElectricalResistivity,
    ) -> UncertainArray[Area]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[ResistancePerLength],
        other: QuantityArray[MagneticFluxDensity]
        | Uncertain[MagneticFluxDensity]
        | MagneticFluxDensity,
    ) -> UncertainArray[LinearChargeDensity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[ResistancePerLength],
        other: QuantityArray[Permeability] | Uncertain[Permeability] | Permeability,
    ) -> UncertainArray[Time]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[ResistancePerLength],
        other: QuantityArray[Resistance] | Uncertain[Resistance] | Resistance,
    ) -> UncertainArray[Length]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[ResistancePerLength],
        other: QuantityArray[ResistancePerLength]
        | Uncertain[ResistancePerLength]
        | ResistancePerLength,
    ) -> UncertainArray[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[SampleRate],
        other: QuantityArray[Proportion] | Uncertain[Proportion] | Proportion,
    ) -> UncertainArray[SamplingPeriod]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[SampleRate],
        other: QuantityArray[SampleRate] | Uncertain[SampleRate] | SampleRate,
    ) -> UncertainArray[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[SamplingPeriod],
        other: QuantityArray[Proportion] | Uncertain[Proportion] | Proportion,
    ) -> UncertainArray[SampleRate]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[SamplingPeriod],
        other: QuantityArray[SamplingPeriod]
        | Uncertain[SamplingPeriod]
        | SamplingPeriod,
    ) -> UncertainArray[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Snap],
        other: QuantityArray[Acceleration] | Uncertain[Acceleration] | Acceleration,
    ) -> UncertainArray[TimeSquared]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Snap],
        other: QuantityArray[Jerk] | Uncertain[Jerk] | Jerk,
    ) -> UncertainArray[Time]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Snap],
        other: QuantityArray[Length] | Uncertain[Length] | Length,
    ) -> UncertainArray[TimeFourthPower]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Snap],
        other: QuantityArray[Snap] | Uncertain[Snap] | Snap,
    ) -> UncertainArray[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Snap],
        other: QuantityArray[Velocity] | Uncertain[Velocity] | Velocity,
    ) -> UncertainArray[TimeCubed]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[SolidAngle],
        other: QuantityArray[Illuminance] | Uncertain[Illuminance] | Illuminance,
    ) -> UncertainArray[Luminance]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[SolidAngle],
        other: QuantityArray[LuminousFlux] | Uncertain[LuminousFlux] | LuminousFlux,
    ) -> UncertainArray[LuminousIntensity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[SolidAngle],
        other: QuantityArray[SolidAngle] | Uncertain[SolidAngle] | SolidAngle,
    ) -> UncertainArray[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[SpecificActivity],
        other: QuantityArray[Activity]
        | QuantityArray[Frequency]
        | Uncertain[Activity]
        | Activity
        | Uncertain[Frequency]
        | Frequency,
    ) -> UncertainArray[Mass]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[SpecificActivity],
        other: QuantityArray[ActivityConcentration]
        | Uncertain[ActivityConcentration]
        | ActivityConcentration,
    ) -> UncertainArray[Density]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[SpecificActivity],
        other: QuantityArray[Jerk] | Uncertain[Jerk] | Jerk,
    ) -> UncertainArray[Force]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[SpecificActivity],
        other: QuantityArray[SpecificActivity]
        | Uncertain[SpecificActivity]
        | SpecificActivity,
    ) -> UncertainArray[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[SpecificActivity],
        other: QuantityArray[SpecificCurrent]
        | Uncertain[SpecificCurrent]
        | SpecificCurrent,
    ) -> UncertainArray[Charge]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[SpecificActivity],
        other: QuantityArray[SpecificPower] | Uncertain[SpecificPower] | SpecificPower,
    ) -> UncertainArray[Energy]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[SpecificActivity],
        other: QuantityArray[Velocity] | Uncertain[Velocity] | Velocity,
    ) -> UncertainArray[FirstMomentOfMass]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[SpecificCharge],
        other: QuantityArray[Acceleration] | Uncertain[Acceleration] | Acceleration,
    ) -> UncertainArray[ElectricFieldStrength]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[SpecificCharge],
        other: QuantityArray[Charge] | Uncertain[Charge] | Charge,
    ) -> UncertainArray[Mass]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[SpecificCharge],
        other: QuantityArray[Current] | Uncertain[Current] | Current,
    ) -> UncertainArray[MassFlowRate]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[SpecificCharge],
        other: QuantityArray[Frequency] | Uncertain[Frequency] | Frequency,
    ) -> UncertainArray[MagneticFluxDensity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[SpecificCharge],
        other: QuantityArray[KinematicViscosity]
        | Uncertain[KinematicViscosity]
        | KinematicViscosity,
    ) -> UncertainArray[MagneticFlux]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[SpecificCharge],
        other: QuantityArray[MagneticFieldStrength]
        | Uncertain[MagneticFieldStrength]
        | MagneticFieldStrength,
    ) -> UncertainArray[DynamicViscosity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[SpecificCharge],
        other: QuantityArray[MolarCharge] | Uncertain[MolarCharge] | MolarCharge,
    ) -> UncertainArray[MolarMass]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[SpecificCharge],
        other: QuantityArray[SpecificCharge]
        | Uncertain[SpecificCharge]
        | SpecificCharge,
    ) -> UncertainArray[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[SpecificCharge],
        other: QuantityArray[SpecificCurrent]
        | Uncertain[SpecificCurrent]
        | SpecificCurrent,
    ) -> UncertainArray[Frequency]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[SpecificCharge],
        other: QuantityArray[SpecificEnergy]
        | QuantityArray[VelocitySquared]
        | Uncertain[SpecificEnergy]
        | SpecificEnergy
        | Uncertain[VelocitySquared]
        | VelocitySquared,
    ) -> UncertainArray[Voltage]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[SpecificCharge],
        other: QuantityArray[VolumeChargeDensity]
        | Uncertain[VolumeChargeDensity]
        | VolumeChargeDensity,
    ) -> UncertainArray[Density]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[SpecificCurrent],
        other: QuantityArray[Current] | Uncertain[Current] | Current,
    ) -> UncertainArray[Mass]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[SpecificCurrent],
        other: QuantityArray[Jerk] | Uncertain[Jerk] | Jerk,
    ) -> UncertainArray[ElectricFieldStrength]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[SpecificCurrent],
        other: QuantityArray[SpecificCharge]
        | Uncertain[SpecificCharge]
        | SpecificCharge,
    ) -> UncertainArray[Time]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[SpecificCurrent],
        other: QuantityArray[SpecificCurrent]
        | Uncertain[SpecificCurrent]
        | SpecificCurrent,
    ) -> UncertainArray[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[SpecificCurrent],
        other: QuantityArray[SpecificEnergy]
        | QuantityArray[VelocitySquared]
        | Uncertain[SpecificEnergy]
        | SpecificEnergy
        | Uncertain[VelocitySquared]
        | VelocitySquared,
    ) -> UncertainArray[MagneticFlux]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[SpecificCurrent],
        other: QuantityArray[SpecificPower] | Uncertain[SpecificPower] | SpecificPower,
    ) -> UncertainArray[Voltage]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[SpecificEnergy],
        other: QuantityArray[Area] | Uncertain[Area] | Area,
    ) -> UncertainArray[TimeSquared]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[SpecificEnergy],
        other: QuantityArray[Energy] | Uncertain[Energy] | Energy,
    ) -> UncertainArray[Mass]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[SpecificEnergy],
        other: QuantityArray[EnergyDensity]
        | QuantityArray[Pressure]
        | Uncertain[EnergyDensity]
        | EnergyDensity
        | Uncertain[Pressure]
        | Pressure,
    ) -> UncertainArray[Density]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[SpecificEnergy],
        other: QuantityArray[KinematicViscosity]
        | Uncertain[KinematicViscosity]
        | KinematicViscosity,
    ) -> UncertainArray[Time]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[SpecificEnergy],
        other: QuantityArray[MolarEnergy] | Uncertain[MolarEnergy] | MolarEnergy,
    ) -> UncertainArray[MolarMass]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[SpecificEnergy],
        other: QuantityArray[Power] | Uncertain[Power] | Power,
    ) -> UncertainArray[MassFlowRate]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[SpecificEnergy],
        other: QuantityArray[SpecificEnergy]
        | QuantityArray[VelocitySquared]
        | Uncertain[SpecificEnergy]
        | SpecificEnergy
        | Uncertain[VelocitySquared]
        | VelocitySquared,
    ) -> UncertainArray[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[SpecificEnergy],
        other: QuantityArray[SpecificHeatCapacity]
        | Uncertain[SpecificHeatCapacity]
        | SpecificHeatCapacity,
    ) -> UncertainArray[ReciprocalTemperature]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[SpecificEnergy],
        other: QuantityArray[SpecificPower] | Uncertain[SpecificPower] | SpecificPower,
    ) -> UncertainArray[Frequency]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[SpecificEntropy],
        other: QuantityArray[Entropy] | Uncertain[Entropy] | Entropy,
    ) -> UncertainArray[Mass]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[SpecificEntropy],
        other: QuantityArray[SpecificEntropy]
        | Uncertain[SpecificEntropy]
        | SpecificEntropy,
    ) -> UncertainArray[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[SpecificHeatCapacity],
        other: QuantityArray[Acceleration] | Uncertain[Acceleration] | Acceleration,
    ) -> UncertainArray[TemperatureGradient]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[SpecificHeatCapacity],
        other: QuantityArray[HeatCapacity] | Uncertain[HeatCapacity] | HeatCapacity,
    ) -> UncertainArray[Mass]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[SpecificHeatCapacity],
        other: QuantityArray[MolarHeatCapacity]
        | Uncertain[MolarHeatCapacity]
        | MolarHeatCapacity,
    ) -> UncertainArray[MolarMass]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[SpecificHeatCapacity],
        other: QuantityArray[SpecificEnergy]
        | QuantityArray[VelocitySquared]
        | Uncertain[SpecificEnergy]
        | SpecificEnergy
        | Uncertain[VelocitySquared]
        | VelocitySquared,
    ) -> UncertainArray[TemperatureDelta]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[SpecificHeatCapacity],
        other: QuantityArray[SpecificHeatCapacity]
        | Uncertain[SpecificHeatCapacity]
        | SpecificHeatCapacity,
    ) -> UncertainArray[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[SpecificHeatCapacity],
        other: QuantityArray[SpecificPower] | Uncertain[SpecificPower] | SpecificPower,
    ) -> UncertainArray[HeatingRate]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[SpecificHeatCapacity],
        other: QuantityArray[ThermalConductance]
        | Uncertain[ThermalConductance]
        | ThermalConductance,
    ) -> UncertainArray[MassFlowRate]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[SpecificHeatCapacity],
        other: QuantityArray[ThermalConductivity]
        | Uncertain[ThermalConductivity]
        | ThermalConductivity,
    ) -> UncertainArray[DynamicViscosity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[SpecificPower],
        other: QuantityArray[Area] | Uncertain[Area] | Area,
    ) -> UncertainArray[TimeCubed]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[SpecificPower],
        other: QuantityArray[KinematicViscosity]
        | Uncertain[KinematicViscosity]
        | KinematicViscosity,
    ) -> UncertainArray[TimeSquared]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[SpecificPower],
        other: QuantityArray[Power] | Uncertain[Power] | Power,
    ) -> UncertainArray[Mass]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[SpecificPower],
        other: QuantityArray[SpecificEnergy]
        | QuantityArray[VelocitySquared]
        | Uncertain[SpecificEnergy]
        | SpecificEnergy
        | Uncertain[VelocitySquared]
        | VelocitySquared,
    ) -> UncertainArray[Time]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[SpecificPower],
        other: QuantityArray[SpecificPower] | Uncertain[SpecificPower] | SpecificPower,
    ) -> UncertainArray[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Stress],
        other: QuantityArray[Stress] | Uncertain[Stress] | Stress,
    ) -> UncertainArray[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[SurfaceActivity],
        other: QuantityArray[Acceleration] | Uncertain[Acceleration] | Acceleration,
    ) -> UncertainArray[VolumetricFlowRate]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[SurfaceActivity],
        other: QuantityArray[Activity]
        | QuantityArray[Frequency]
        | Uncertain[Activity]
        | Activity
        | Uncertain[Frequency]
        | Frequency,
    ) -> UncertainArray[Area]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[SurfaceActivity],
        other: QuantityArray[CurrentDensity]
        | Uncertain[CurrentDensity]
        | CurrentDensity,
    ) -> UncertainArray[Charge]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[SurfaceActivity],
        other: QuantityArray[DynamicViscosity]
        | Uncertain[DynamicViscosity]
        | DynamicViscosity,
    ) -> UncertainArray[FirstMomentOfMass]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[SurfaceActivity],
        other: QuantityArray[HeatFlux] | Uncertain[HeatFlux] | HeatFlux,
    ) -> UncertainArray[Energy]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[SurfaceActivity],
        other: QuantityArray[Illuminance] | Uncertain[Illuminance] | Illuminance,
    ) -> UncertainArray[LuminousEnergy]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[SurfaceActivity],
        other: QuantityArray[SurfaceActivity]
        | Uncertain[SurfaceActivity]
        | SurfaceActivity,
    ) -> UncertainArray[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[SurfaceActivity],
        other: QuantityArray[Velocity] | Uncertain[Velocity] | Velocity,
    ) -> UncertainArray[Volume]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[SurfaceChargeDensity],
        other: QuantityArray[Charge] | Uncertain[Charge] | Charge,
    ) -> UncertainArray[Area]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[SurfaceChargeDensity],
        other: QuantityArray[Current] | Uncertain[Current] | Current,
    ) -> UncertainArray[KinematicViscosity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[SurfaceChargeDensity],
        other: QuantityArray[CurrentDensity]
        | Uncertain[CurrentDensity]
        | CurrentDensity,
    ) -> UncertainArray[Frequency]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[SurfaceChargeDensity],
        other: QuantityArray[EnergyDensity]
        | QuantityArray[Pressure]
        | Uncertain[EnergyDensity]
        | EnergyDensity
        | Uncertain[Pressure]
        | Pressure,
    ) -> UncertainArray[ElectricFieldStrength]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[SurfaceChargeDensity],
        other: QuantityArray[LinearChargeDensity]
        | Uncertain[LinearChargeDensity]
        | LinearChargeDensity,
    ) -> UncertainArray[Length]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[SurfaceChargeDensity],
        other: QuantityArray[MagneticFieldStrength]
        | Uncertain[MagneticFieldStrength]
        | MagneticFieldStrength,
    ) -> UncertainArray[Velocity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[SurfaceChargeDensity],
        other: QuantityArray[MagneticFluxDensity]
        | Uncertain[MagneticFluxDensity]
        | MagneticFluxDensity,
    ) -> UncertainArray[Resistance]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[SurfaceChargeDensity],
        other: QuantityArray[MassFlowRate] | Uncertain[MassFlowRate] | MassFlowRate,
    ) -> UncertainArray[MagneticFlux]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[SurfaceChargeDensity],
        other: QuantityArray[SurfaceChargeDensity]
        | Uncertain[SurfaceChargeDensity]
        | SurfaceChargeDensity,
    ) -> UncertainArray[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[SurfaceChargeDensity],
        other: QuantityArray[SurfaceTension]
        | Uncertain[SurfaceTension]
        | SurfaceTension,
    ) -> UncertainArray[Voltage]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[SurfaceTension],
        other: QuantityArray[Energy] | Uncertain[Energy] | Energy,
    ) -> UncertainArray[Area]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[SurfaceTension],
        other: QuantityArray[Force] | Uncertain[Force] | Force,
    ) -> UncertainArray[Length]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[SurfaceTension],
        other: QuantityArray[HeatFlux] | Uncertain[HeatFlux] | HeatFlux,
    ) -> UncertainArray[Frequency]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[SurfaceTension],
        other: QuantityArray[LuminousExposure]
        | Uncertain[LuminousExposure]
        | LuminousExposure,
    ) -> UncertainArray[LuminousEfficacy]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[SurfaceTension],
        other: QuantityArray[Mass] | Uncertain[Mass] | Mass,
    ) -> UncertainArray[TimeSquared]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[SurfaceTension],
        other: QuantityArray[MassFlowRate] | Uncertain[MassFlowRate] | MassFlowRate,
    ) -> UncertainArray[Time]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[SurfaceTension],
        other: QuantityArray[Power] | Uncertain[Power] | Power,
    ) -> UncertainArray[KinematicViscosity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[SurfaceTension],
        other: QuantityArray[SurfaceTension]
        | Uncertain[SurfaceTension]
        | SurfaceTension,
    ) -> UncertainArray[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[TemperatureDelta],
        other: QuantityArray[Energy] | Uncertain[Energy] | Energy,
    ) -> UncertainArray[HeatCapacity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[TemperatureDelta],
        other: QuantityArray[HeatingRate] | Uncertain[HeatingRate] | HeatingRate,
    ) -> UncertainArray[Frequency]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[TemperatureDelta],
        other: QuantityArray[LengthTemperature]
        | Uncertain[LengthTemperature]
        | LengthTemperature,
    ) -> UncertainArray[Length]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[TemperatureDelta],
        other: QuantityArray[MolarEnergy] | Uncertain[MolarEnergy] | MolarEnergy,
    ) -> UncertainArray[MolarHeatCapacity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[TemperatureDelta],
        other: QuantityArray[Power] | Uncertain[Power] | Power,
    ) -> UncertainArray[ThermalConductance]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[TemperatureDelta],
        other: QuantityArray[Proportion] | Uncertain[Proportion] | Proportion,
    ) -> UncertainArray[ReciprocalTemperature]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[TemperatureDelta],
        other: QuantityArray[SpecificEnergy]
        | QuantityArray[VelocitySquared]
        | Uncertain[SpecificEnergy]
        | SpecificEnergy
        | Uncertain[VelocitySquared]
        | VelocitySquared,
    ) -> UncertainArray[SpecificHeatCapacity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[TemperatureDelta],
        other: QuantityArray[TemperatureDelta]
        | Uncertain[TemperatureDelta]
        | TemperatureDelta,
    ) -> UncertainArray[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[TemperatureGradient],
        other: QuantityArray[Acceleration] | Uncertain[Acceleration] | Acceleration,
    ) -> UncertainArray[SpecificHeatCapacity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[TemperatureGradient],
        other: QuantityArray[Force] | Uncertain[Force] | Force,
    ) -> UncertainArray[HeatCapacity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[TemperatureGradient],
        other: QuantityArray[HeatFlux] | Uncertain[HeatFlux] | HeatFlux,
    ) -> UncertainArray[ThermalConductivity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[TemperatureGradient],
        other: QuantityArray[HeatingRate] | Uncertain[HeatingRate] | HeatingRate,
    ) -> UncertainArray[Velocity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[TemperatureGradient],
        other: QuantityArray[LengthTemperature]
        | Uncertain[LengthTemperature]
        | LengthTemperature,
    ) -> UncertainArray[Area]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[TemperatureGradient],
        other: QuantityArray[TemperatureDelta]
        | Uncertain[TemperatureDelta]
        | TemperatureDelta,
    ) -> UncertainArray[Length]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[TemperatureGradient],
        other: QuantityArray[TemperatureGradient]
        | Uncertain[TemperatureGradient]
        | TemperatureGradient,
    ) -> UncertainArray[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[ThermalConductance],
        other: QuantityArray[HeatCapacity] | Uncertain[HeatCapacity] | HeatCapacity,
    ) -> UncertainArray[Time]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[ThermalConductance],
        other: QuantityArray[Power] | Uncertain[Power] | Power,
    ) -> UncertainArray[TemperatureDelta]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[ThermalConductance],
        other: QuantityArray[Proportion] | Uncertain[Proportion] | Proportion,
    ) -> UncertainArray[ThermalResistance]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[ThermalConductance],
        other: QuantityArray[ThermalConductance]
        | Uncertain[ThermalConductance]
        | ThermalConductance,
    ) -> UncertainArray[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[ThermalConductivity],
        other: QuantityArray[HeatFlux] | Uncertain[HeatFlux] | HeatFlux,
    ) -> UncertainArray[TemperatureGradient]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[ThermalConductivity],
        other: QuantityArray[Power] | Uncertain[Power] | Power,
    ) -> UncertainArray[LengthTemperature]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[ThermalConductivity],
        other: QuantityArray[ThermalConductance]
        | Uncertain[ThermalConductance]
        | ThermalConductance,
    ) -> UncertainArray[Length]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[ThermalConductivity],
        other: QuantityArray[ThermalConductivity]
        | Uncertain[ThermalConductivity]
        | ThermalConductivity,
    ) -> UncertainArray[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[ThermalResistance],
        other: QuantityArray[Proportion] | Uncertain[Proportion] | Proportion,
    ) -> UncertainArray[ThermalConductance]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[ThermalResistance],
        other: QuantityArray[TemperatureDelta]
        | Uncertain[TemperatureDelta]
        | TemperatureDelta,
    ) -> UncertainArray[Power]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[ThermalResistance],
        other: QuantityArray[ThermalResistance]
        | Uncertain[ThermalResistance]
        | ThermalResistance,
    ) -> UncertainArray[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[ThermalResistance],
        other: QuantityArray[Time] | Uncertain[Time] | Time,
    ) -> UncertainArray[HeatCapacity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Time],
        other: QuantityArray[AbsorbedDose] | Uncertain[AbsorbedDose] | AbsorbedDose,
    ) -> UncertainArray[AbsorbedDoseRate]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Time],
        other: QuantityArray[Acceleration] | Uncertain[Acceleration] | Acceleration,
    ) -> UncertainArray[Jerk]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Time],
        other: QuantityArray[AmountOfSubstance]
        | Uncertain[AmountOfSubstance]
        | AmountOfSubstance,
    ) -> UncertainArray[MolarFlowRate]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Time],
        other: QuantityArray[AngularAcceleration]
        | Uncertain[AngularAcceleration]
        | AngularAcceleration,
    ) -> UncertainArray[AngularJerk]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Time],
        other: QuantityArray[AngularDisplacement]
        | Uncertain[AngularDisplacement]
        | AngularDisplacement,
    ) -> UncertainArray[AngularVelocity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Time],
        other: QuantityArray[AngularMomentum]
        | Uncertain[AngularMomentum]
        | AngularMomentum,
    ) -> UncertainArray[Torque]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Time],
        other: QuantityArray[AngularVelocity]
        | Uncertain[AngularVelocity]
        | AngularVelocity,
    ) -> UncertainArray[AngularAcceleration]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Time],
        other: QuantityArray[Area] | Uncertain[Area] | Area,
    ) -> UncertainArray[KinematicViscosity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Time],
        other: QuantityArray[Capacitance] | Uncertain[Capacitance] | Capacitance,
    ) -> UncertainArray[Conductance]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Time],
        other: QuantityArray[Charge] | Uncertain[Charge] | Charge,
    ) -> UncertainArray[Current]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Time],
        other: QuantityArray[Data] | Uncertain[Data] | Data,
    ) -> UncertainArray[DataRate]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Time],
        other: QuantityArray[Energy] | Uncertain[Energy] | Energy,
    ) -> UncertainArray[Power]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Time],
        other: QuantityArray[EquivalentDose]
        | Uncertain[EquivalentDose]
        | EquivalentDose,
    ) -> UncertainArray[EquivalentDoseRate]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Time],
        other: QuantityArray[Exposure] | Uncertain[Exposure] | Exposure,
    ) -> UncertainArray[ExposureRate]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Time],
        other: QuantityArray[Fluence]
        | QuantityArray[SurfaceTension]
        | Uncertain[Fluence]
        | Fluence
        | Uncertain[SurfaceTension]
        | SurfaceTension,
    ) -> UncertainArray[HeatFlux]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Time],
        other: QuantityArray[HeatCapacity] | Uncertain[HeatCapacity] | HeatCapacity,
    ) -> UncertainArray[ThermalConductance]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Time],
        other: QuantityArray[Impulse]
        | QuantityArray[Momentum]
        | Uncertain[Impulse]
        | Impulse
        | Uncertain[Momentum]
        | Momentum,
    ) -> UncertainArray[Force]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Time],
        other: QuantityArray[Inductance] | Uncertain[Inductance] | Inductance,
    ) -> UncertainArray[Resistance]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Time],
        other: QuantityArray[Jerk] | Uncertain[Jerk] | Jerk,
    ) -> UncertainArray[Snap]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Time],
        other: QuantityArray[Length] | Uncertain[Length] | Length,
    ) -> UncertainArray[Velocity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Time],
        other: QuantityArray[LinearChargeDensity]
        | Uncertain[LinearChargeDensity]
        | LinearChargeDensity,
    ) -> UncertainArray[MagneticFieldStrength]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Time],
        other: QuantityArray[LuminousEnergy]
        | Uncertain[LuminousEnergy]
        | LuminousEnergy,
    ) -> UncertainArray[LuminousFlux]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Time],
        other: QuantityArray[LuminousExposure]
        | Uncertain[LuminousExposure]
        | LuminousExposure,
    ) -> UncertainArray[Illuminance]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Time],
        other: QuantityArray[MagneticFlux] | Uncertain[MagneticFlux] | MagneticFlux,
    ) -> UncertainArray[Voltage]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Time],
        other: QuantityArray[Mass] | Uncertain[Mass] | Mass,
    ) -> UncertainArray[MassFlowRate]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Time],
        other: QuantityArray[MassFlowRate] | Uncertain[MassFlowRate] | MassFlowRate,
    ) -> UncertainArray[SurfaceTension]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Time],
        other: QuantityArray[Permeability] | Uncertain[Permeability] | Permeability,
    ) -> UncertainArray[ResistancePerLength]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Time],
        other: QuantityArray[Permittivity] | Uncertain[Permittivity] | Permittivity,
    ) -> UncertainArray[ElectricalConductivity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Time],
        other: QuantityArray[Proportion] | Uncertain[Proportion] | Proportion,
    ) -> UncertainArray[Frequency]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Time],
        other: QuantityArray[SpecificCharge]
        | Uncertain[SpecificCharge]
        | SpecificCharge,
    ) -> UncertainArray[SpecificCurrent]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Time],
        other: QuantityArray[SpecificEnergy]
        | QuantityArray[VelocitySquared]
        | Uncertain[SpecificEnergy]
        | SpecificEnergy
        | Uncertain[VelocitySquared]
        | VelocitySquared,
    ) -> UncertainArray[SpecificPower]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Time],
        other: QuantityArray[SurfaceChargeDensity]
        | Uncertain[SurfaceChargeDensity]
        | SurfaceChargeDensity,
    ) -> UncertainArray[CurrentDensity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Time],
        other: QuantityArray[TemperatureDelta]
        | Uncertain[TemperatureDelta]
        | TemperatureDelta,
    ) -> UncertainArray[HeatingRate]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Time],
        other: QuantityArray[Time] | Uncertain[Time] | Time,
    ) -> UncertainArray[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Time],
        other: QuantityArray[TimeCubed] | Uncertain[TimeCubed] | TimeCubed,
    ) -> UncertainArray[TimeSquared]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Time],
        other: QuantityArray[TimeFourthPower]
        | Uncertain[TimeFourthPower]
        | TimeFourthPower,
    ) -> UncertainArray[TimeCubed]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Time],
        other: QuantityArray[TimeSquared] | Uncertain[TimeSquared] | TimeSquared,
    ) -> UncertainArray[Time]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Time],
        other: QuantityArray[Velocity] | Uncertain[Velocity] | Velocity,
    ) -> UncertainArray[Acceleration]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Time],
        other: QuantityArray[Volume] | Uncertain[Volume] | Volume,
    ) -> UncertainArray[VolumetricFlowRate]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[TimeCubed],
        other: QuantityArray[AngularDisplacement]
        | Uncertain[AngularDisplacement]
        | AngularDisplacement,
    ) -> UncertainArray[AngularJerk]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[TimeCubed],
        other: QuantityArray[Area] | Uncertain[Area] | Area,
    ) -> UncertainArray[SpecificPower]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[TimeCubed],
        other: QuantityArray[Length] | Uncertain[Length] | Length,
    ) -> UncertainArray[Jerk]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[TimeCubed],
        other: QuantityArray[Mass] | Uncertain[Mass] | Mass,
    ) -> UncertainArray[HeatFlux]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[TimeCubed],
        other: QuantityArray[TimeCubed] | Uncertain[TimeCubed] | TimeCubed,
    ) -> UncertainArray[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[TimeCubed],
        other: QuantityArray[TimeFourthPower]
        | Uncertain[TimeFourthPower]
        | TimeFourthPower,
    ) -> UncertainArray[Time]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[TimeCubed],
        other: QuantityArray[TimeSquared] | Uncertain[TimeSquared] | TimeSquared,
    ) -> UncertainArray[Frequency]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[TimeCubed],
        other: QuantityArray[Velocity] | Uncertain[Velocity] | Velocity,
    ) -> UncertainArray[Snap]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[TimeFourthPower],
        other: QuantityArray[Length] | Uncertain[Length] | Length,
    ) -> UncertainArray[Snap]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[TimeFourthPower],
        other: QuantityArray[TimeCubed] | Uncertain[TimeCubed] | TimeCubed,
    ) -> UncertainArray[Frequency]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[TimeFourthPower],
        other: QuantityArray[TimeFourthPower]
        | Uncertain[TimeFourthPower]
        | TimeFourthPower,
    ) -> UncertainArray[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[TimeSquared],
        other: QuantityArray[Acceleration] | Uncertain[Acceleration] | Acceleration,
    ) -> UncertainArray[Snap]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[TimeSquared],
        other: QuantityArray[AngularDisplacement]
        | Uncertain[AngularDisplacement]
        | AngularDisplacement,
    ) -> UncertainArray[AngularAcceleration]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[TimeSquared],
        other: QuantityArray[AngularVelocity]
        | Uncertain[AngularVelocity]
        | AngularVelocity,
    ) -> UncertainArray[AngularJerk]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[TimeSquared],
        other: QuantityArray[FirstMomentOfMass]
        | Uncertain[FirstMomentOfMass]
        | FirstMomentOfMass,
    ) -> UncertainArray[Force]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[TimeSquared],
        other: QuantityArray[KinematicViscosity]
        | Uncertain[KinematicViscosity]
        | KinematicViscosity,
    ) -> UncertainArray[SpecificPower]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[TimeSquared],
        other: QuantityArray[Length] | Uncertain[Length] | Length,
    ) -> UncertainArray[Acceleration]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[TimeSquared],
        other: QuantityArray[Mass] | Uncertain[Mass] | Mass,
    ) -> UncertainArray[SurfaceTension]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[TimeSquared],
        other: QuantityArray[MassFlowRate] | Uncertain[MassFlowRate] | MassFlowRate,
    ) -> UncertainArray[HeatFlux]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[TimeSquared],
        other: QuantityArray[Time] | Uncertain[Time] | Time,
    ) -> UncertainArray[Frequency]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[TimeSquared],
        other: QuantityArray[TimeCubed] | Uncertain[TimeCubed] | TimeCubed,
    ) -> UncertainArray[Time]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[TimeSquared],
        other: QuantityArray[TimeFourthPower]
        | Uncertain[TimeFourthPower]
        | TimeFourthPower,
    ) -> UncertainArray[TimeSquared]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[TimeSquared],
        other: QuantityArray[TimeSquared] | Uncertain[TimeSquared] | TimeSquared,
    ) -> UncertainArray[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[TimeSquared],
        other: QuantityArray[Velocity] | Uncertain[Velocity] | Velocity,
    ) -> UncertainArray[Jerk]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Torque],
        other: QuantityArray[AngularMomentum]
        | Uncertain[AngularMomentum]
        | AngularMomentum,
    ) -> UncertainArray[Time]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Torque],
        other: QuantityArray[Energy] | Uncertain[Energy] | Energy,
    ) -> UncertainArray[AngularDisplacement]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Torque],
        other: QuantityArray[Power] | Uncertain[Power] | Power,
    ) -> UncertainArray[AngularVelocity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Torque],
        other: QuantityArray[Torque] | Uncertain[Torque] | Torque,
    ) -> UncertainArray[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Velocity],
        other: QuantityArray[Acceleration] | Uncertain[Acceleration] | Acceleration,
    ) -> UncertainArray[Frequency]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Velocity],
        other: QuantityArray[Conductance] | Uncertain[Conductance] | Conductance,
    ) -> UncertainArray[Permittivity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Velocity],
        other: QuantityArray[Current] | Uncertain[Current] | Current,
    ) -> UncertainArray[LinearChargeDensity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Velocity],
        other: QuantityArray[CurrentDensity]
        | Uncertain[CurrentDensity]
        | CurrentDensity,
    ) -> UncertainArray[VolumeChargeDensity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Velocity],
        other: QuantityArray[ElectricFieldStrength]
        | Uncertain[ElectricFieldStrength]
        | ElectricFieldStrength,
    ) -> UncertainArray[MagneticFluxDensity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Velocity],
        other: QuantityArray[ElectricalResistivity]
        | Uncertain[ElectricalResistivity]
        | ElectricalResistivity,
    ) -> UncertainArray[Inductance]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Velocity],
        other: QuantityArray[Force] | Uncertain[Force] | Force,
    ) -> UncertainArray[MassFlowRate]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Velocity],
        other: QuantityArray[HeatingRate] | Uncertain[HeatingRate] | HeatingRate,
    ) -> UncertainArray[TemperatureGradient]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Velocity],
        other: QuantityArray[Impulse]
        | QuantityArray[Momentum]
        | Uncertain[Impulse]
        | Impulse
        | Uncertain[Momentum]
        | Momentum,
    ) -> UncertainArray[Mass]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Velocity],
        other: QuantityArray[KinematicViscosity]
        | Uncertain[KinematicViscosity]
        | KinematicViscosity,
    ) -> UncertainArray[Length]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Velocity],
        other: QuantityArray[Length] | Uncertain[Length] | Length,
    ) -> UncertainArray[Time]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Velocity],
        other: QuantityArray[MagneticFieldStrength]
        | Uncertain[MagneticFieldStrength]
        | MagneticFieldStrength,
    ) -> UncertainArray[SurfaceChargeDensity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Velocity],
        other: QuantityArray[Power] | Uncertain[Power] | Power,
    ) -> UncertainArray[Force]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Velocity],
        other: QuantityArray[Resistance] | Uncertain[Resistance] | Resistance,
    ) -> UncertainArray[Permeability]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Velocity],
        other: QuantityArray[SpecificEnergy]
        | QuantityArray[VelocitySquared]
        | Uncertain[SpecificEnergy]
        | SpecificEnergy
        | Uncertain[VelocitySquared]
        | VelocitySquared,
    ) -> UncertainArray[Velocity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Velocity],
        other: QuantityArray[SpecificPower] | Uncertain[SpecificPower] | SpecificPower,
    ) -> UncertainArray[Acceleration]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Velocity],
        other: QuantityArray[SurfaceTension]
        | Uncertain[SurfaceTension]
        | SurfaceTension,
    ) -> UncertainArray[DynamicViscosity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Velocity],
        other: QuantityArray[Velocity] | Uncertain[Velocity] | Velocity,
    ) -> UncertainArray[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Velocity],
        other: QuantityArray[VolumetricFlowRate]
        | Uncertain[VolumetricFlowRate]
        | VolumetricFlowRate,
    ) -> UncertainArray[Area]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[VelocitySquared],
        other: QuantityArray[Area] | Uncertain[Area] | Area,
    ) -> UncertainArray[TimeSquared]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[VelocitySquared],
        other: QuantityArray[Energy] | Uncertain[Energy] | Energy,
    ) -> UncertainArray[Mass]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[VelocitySquared],
        other: QuantityArray[EnergyDensity]
        | QuantityArray[Pressure]
        | Uncertain[EnergyDensity]
        | EnergyDensity
        | Uncertain[Pressure]
        | Pressure,
    ) -> UncertainArray[Density]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[VelocitySquared],
        other: QuantityArray[KinematicViscosity]
        | Uncertain[KinematicViscosity]
        | KinematicViscosity,
    ) -> UncertainArray[Time]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[VelocitySquared],
        other: QuantityArray[MolarEnergy] | Uncertain[MolarEnergy] | MolarEnergy,
    ) -> UncertainArray[MolarMass]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[VelocitySquared],
        other: QuantityArray[Power] | Uncertain[Power] | Power,
    ) -> UncertainArray[MassFlowRate]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[VelocitySquared],
        other: QuantityArray[SpecificEnergy]
        | QuantityArray[VelocitySquared]
        | Uncertain[SpecificEnergy]
        | SpecificEnergy
        | Uncertain[VelocitySquared]
        | VelocitySquared,
    ) -> UncertainArray[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[VelocitySquared],
        other: QuantityArray[SpecificHeatCapacity]
        | Uncertain[SpecificHeatCapacity]
        | SpecificHeatCapacity,
    ) -> UncertainArray[ReciprocalTemperature]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[VelocitySquared],
        other: QuantityArray[SpecificPower] | Uncertain[SpecificPower] | SpecificPower,
    ) -> UncertainArray[Frequency]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Voltage],
        other: QuantityArray[Charge] | Uncertain[Charge] | Charge,
    ) -> UncertainArray[Capacitance]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Voltage],
        other: QuantityArray[Current] | Uncertain[Current] | Current,
    ) -> UncertainArray[Conductance]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Voltage],
        other: QuantityArray[Energy] | Uncertain[Energy] | Energy,
    ) -> UncertainArray[Charge]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Voltage],
        other: QuantityArray[EnergyDensity]
        | QuantityArray[Pressure]
        | Uncertain[EnergyDensity]
        | EnergyDensity
        | Uncertain[Pressure]
        | Pressure,
    ) -> UncertainArray[VolumeChargeDensity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Voltage],
        other: QuantityArray[Force] | Uncertain[Force] | Force,
    ) -> UncertainArray[LinearChargeDensity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Voltage],
        other: QuantityArray[HeatFlux] | Uncertain[HeatFlux] | HeatFlux,
    ) -> UncertainArray[CurrentDensity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Voltage],
        other: QuantityArray[LinearChargeDensity]
        | Uncertain[LinearChargeDensity]
        | LinearChargeDensity,
    ) -> UncertainArray[Permittivity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Voltage],
        other: QuantityArray[MagneticFieldStrength]
        | Uncertain[MagneticFieldStrength]
        | MagneticFieldStrength,
    ) -> UncertainArray[ElectricalConductivity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Voltage],
        other: QuantityArray[MagneticFlux] | Uncertain[MagneticFlux] | MagneticFlux,
    ) -> UncertainArray[Time]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Voltage],
        other: QuantityArray[MolarEnergy] | Uncertain[MolarEnergy] | MolarEnergy,
    ) -> UncertainArray[MolarCharge]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Voltage],
        other: QuantityArray[Power] | Uncertain[Power] | Power,
    ) -> UncertainArray[Current]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Voltage],
        other: QuantityArray[SpecificEnergy]
        | QuantityArray[VelocitySquared]
        | Uncertain[SpecificEnergy]
        | SpecificEnergy
        | Uncertain[VelocitySquared]
        | VelocitySquared,
    ) -> UncertainArray[SpecificCharge]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Voltage],
        other: QuantityArray[SpecificPower] | Uncertain[SpecificPower] | SpecificPower,
    ) -> UncertainArray[SpecificCurrent]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Voltage],
        other: QuantityArray[SurfaceTension]
        | Uncertain[SurfaceTension]
        | SurfaceTension,
    ) -> UncertainArray[SurfaceChargeDensity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Voltage],
        other: QuantityArray[Voltage] | Uncertain[Voltage] | Voltage,
    ) -> UncertainArray[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Voltage],
        other: QuantityArray[VoltageSquared]
        | Uncertain[VoltageSquared]
        | VoltageSquared,
    ) -> UncertainArray[Voltage]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[VoltageSquared],
        other: QuantityArray[Energy] | Uncertain[Energy] | Energy,
    ) -> UncertainArray[Capacitance]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[VoltageSquared],
        other: QuantityArray[Force] | Uncertain[Force] | Force,
    ) -> UncertainArray[Permittivity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[VoltageSquared],
        other: QuantityArray[Power] | Uncertain[Power] | Power,
    ) -> UncertainArray[Conductance]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[VoltageSquared],
        other: QuantityArray[VoltageSquared]
        | Uncertain[VoltageSquared]
        | VoltageSquared,
    ) -> UncertainArray[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Volume],
        other: QuantityArray[Activity]
        | QuantityArray[Frequency]
        | Uncertain[Activity]
        | Activity
        | Uncertain[Frequency]
        | Frequency,
    ) -> UncertainArray[ActivityConcentration]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Volume],
        other: QuantityArray[AmountOfSubstance]
        | Uncertain[AmountOfSubstance]
        | AmountOfSubstance,
    ) -> UncertainArray[MolarConcentration]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Volume],
        other: QuantityArray[Charge] | Uncertain[Charge] | Charge,
    ) -> UncertainArray[VolumeChargeDensity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Volume],
        other: QuantityArray[Energy] | Uncertain[Energy] | Energy,
    ) -> UncertainArray[EnergyDensity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Volume],
        other: QuantityArray[Mass] | Uncertain[Mass] | Mass,
    ) -> UncertainArray[Density]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Volume],
        other: QuantityArray[MolarVolume] | Uncertain[MolarVolume] | MolarVolume,
    ) -> UncertainArray[EntitiesPerAmount]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Volume],
        other: QuantityArray[Velocity] | Uncertain[Velocity] | Velocity,
    ) -> UncertainArray[SurfaceActivity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Volume],
        other: QuantityArray[Volume] | Uncertain[Volume] | Volume,
    ) -> UncertainArray[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Volume],
        other: QuantityArray[VolumetricFlowRate]
        | Uncertain[VolumetricFlowRate]
        | VolumetricFlowRate,
    ) -> UncertainArray[Frequency]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[VolumeChargeDensity],
        other: QuantityArray[Charge] | Uncertain[Charge] | Charge,
    ) -> UncertainArray[Volume]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[VolumeChargeDensity],
        other: QuantityArray[Current] | Uncertain[Current] | Current,
    ) -> UncertainArray[VolumetricFlowRate]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[VolumeChargeDensity],
        other: QuantityArray[CurrentDensity]
        | Uncertain[CurrentDensity]
        | CurrentDensity,
    ) -> UncertainArray[Velocity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[VolumeChargeDensity],
        other: QuantityArray[DynamicViscosity]
        | Uncertain[DynamicViscosity]
        | DynamicViscosity,
    ) -> UncertainArray[MagneticFlux]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[VolumeChargeDensity],
        other: QuantityArray[EnergyDensity]
        | QuantityArray[Pressure]
        | Uncertain[EnergyDensity]
        | EnergyDensity
        | Uncertain[Pressure]
        | Pressure,
    ) -> UncertainArray[Voltage]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[VolumeChargeDensity],
        other: QuantityArray[LinearChargeDensity]
        | Uncertain[LinearChargeDensity]
        | LinearChargeDensity,
    ) -> UncertainArray[Area]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[VolumeChargeDensity],
        other: QuantityArray[MagneticFieldStrength]
        | Uncertain[MagneticFieldStrength]
        | MagneticFieldStrength,
    ) -> UncertainArray[KinematicViscosity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[VolumeChargeDensity],
        other: QuantityArray[MagneticFluxDensity]
        | Uncertain[MagneticFluxDensity]
        | MagneticFluxDensity,
    ) -> UncertainArray[ElectricalResistivity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[VolumeChargeDensity],
        other: QuantityArray[MolarCharge] | Uncertain[MolarCharge] | MolarCharge,
    ) -> UncertainArray[MolarVolume]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[VolumeChargeDensity],
        other: QuantityArray[SurfaceChargeDensity]
        | Uncertain[SurfaceChargeDensity]
        | SurfaceChargeDensity,
    ) -> UncertainArray[Length]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[VolumeChargeDensity],
        other: QuantityArray[VolumeChargeDensity]
        | Uncertain[VolumeChargeDensity]
        | VolumeChargeDensity,
    ) -> UncertainArray[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[VolumetricFlowRate],
        other: QuantityArray[Acceleration] | Uncertain[Acceleration] | Acceleration,
    ) -> UncertainArray[SurfaceActivity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[VolumetricFlowRate],
        other: QuantityArray[Current] | Uncertain[Current] | Current,
    ) -> UncertainArray[VolumeChargeDensity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[VolumetricFlowRate],
        other: QuantityArray[Energy] | Uncertain[Energy] | Energy,
    ) -> UncertainArray[DynamicViscosity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[VolumetricFlowRate],
        other: QuantityArray[MassFlowRate] | Uncertain[MassFlowRate] | MassFlowRate,
    ) -> UncertainArray[Density]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[VolumetricFlowRate],
        other: QuantityArray[MolarFlowRate] | Uncertain[MolarFlowRate] | MolarFlowRate,
    ) -> UncertainArray[MolarConcentration]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[VolumetricFlowRate],
        other: QuantityArray[Volume] | Uncertain[Volume] | Volume,
    ) -> UncertainArray[Time]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[VolumetricFlowRate],
        other: QuantityArray[VolumetricFlowRate]
        | Uncertain[VolumetricFlowRate]
        | VolumetricFlowRate,
    ) -> UncertainArray[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[AmountOfSubstance], other: Numeric
    ) -> UncertainArray[EntitiesPerAmount]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Conductance], other: Numeric
    ) -> UncertainArray[Resistance]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[ElectricalConductivity], other: Numeric
    ) -> UncertainArray[ElectricalResistivity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[ElectricalResistivity], other: Numeric
    ) -> UncertainArray[ElectricalConductivity]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[EntitiesPerAmount], other: Numeric
    ) -> UncertainArray[AmountOfSubstance]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Frequency], other: Numeric
    ) -> UncertainArray[Time]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Molality], other: Numeric
    ) -> UncertainArray[MolarMass]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[MolarConcentration], other: Numeric
    ) -> UncertainArray[MolarVolume]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[MolarMass], other: Numeric
    ) -> UncertainArray[Molality]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[MolarVolume], other: Numeric
    ) -> UncertainArray[MolarConcentration]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[ReciprocalTemperature], other: Numeric
    ) -> UncertainArray[TemperatureDelta]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Resistance], other: Numeric
    ) -> UncertainArray[Conductance]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[SampleRate], other: Numeric
    ) -> UncertainArray[SamplingPeriod]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[SamplingPeriod], other: Numeric
    ) -> UncertainArray[SampleRate]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[TemperatureDelta], other: Numeric
    ) -> UncertainArray[ReciprocalTemperature]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[ThermalConductance], other: Numeric
    ) -> UncertainArray[ThermalResistance]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[ThermalResistance], other: Numeric
    ) -> UncertainArray[ThermalConductance]: ...
    @overload
    def __rtruediv__(
        self: _UncertainArrayOperators[Time], other: Numeric
    ) -> UncertainArray[Frequency]: ...
    def __rtruediv__(self, other: Any) -> Any:
        return self._operate("__rtruediv__", other)

    @overload  # type: ignore[performance-limit, unused-ignore]
    def __truediv__(
        self: _UncertainArrayOperators[AbsorbedDose],
        other: UncertainArray[AbsorbedDose]
        | QuantityArray[AbsorbedDose]
        | Uncertain[AbsorbedDose]
        | AbsorbedDose,
    ) -> UncertainArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[AbsorbedDose],
        other: UncertainArray[AbsorbedDoseRate]
        | QuantityArray[AbsorbedDoseRate]
        | Uncertain[AbsorbedDoseRate]
        | AbsorbedDoseRate,
    ) -> UncertainArray[Time]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[AbsorbedDose],
        other: UncertainArray[Proportion]
        | QuantityArray[Proportion]
        | Uncertain[Proportion]
        | Proportion,
    ) -> UncertainArray[AbsorbedDose]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[AbsorbedDose],
        other: UncertainArray[Time] | QuantityArray[Time] | Uncertain[Time] | Time,
    ) -> UncertainArray[AbsorbedDoseRate]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[AbsorbedDoseRate],
        other: UncertainArray[AbsorbedDoseRate]
        | QuantityArray[AbsorbedDoseRate]
        | Uncertain[AbsorbedDoseRate]
        | AbsorbedDoseRate,
    ) -> UncertainArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[AbsorbedDoseRate],
        other: UncertainArray[Proportion]
        | QuantityArray[Proportion]
        | Uncertain[Proportion]
        | Proportion,
    ) -> UncertainArray[AbsorbedDoseRate]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Acceleration],
        other: UncertainArray[Acceleration]
        | QuantityArray[Acceleration]
        | Uncertain[Acceleration]
        | Acceleration,
    ) -> UncertainArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Acceleration],
        other: UncertainArray[AngularAcceleration]
        | QuantityArray[AngularAcceleration]
        | UncertainArray[AngularVelocitySquared]
        | QuantityArray[AngularVelocitySquared]
        | Uncertain[AngularAcceleration]
        | AngularAcceleration
        | Uncertain[AngularVelocitySquared]
        | AngularVelocitySquared,
    ) -> UncertainArray[Length]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Acceleration],
        other: UncertainArray[AngularVelocity]
        | QuantityArray[AngularVelocity]
        | UncertainArray[Frequency]
        | QuantityArray[Frequency]
        | Uncertain[AngularVelocity]
        | AngularVelocity
        | Uncertain[Frequency]
        | Frequency,
    ) -> UncertainArray[Velocity]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Acceleration],
        other: UncertainArray[ElectricFieldStrength]
        | QuantityArray[ElectricFieldStrength]
        | Uncertain[ElectricFieldStrength]
        | ElectricFieldStrength,
    ) -> UncertainArray[SpecificCharge]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Acceleration],
        other: UncertainArray[Impulse]
        | QuantityArray[Impulse]
        | UncertainArray[Momentum]
        | QuantityArray[Momentum]
        | Uncertain[Impulse]
        | Impulse
        | Uncertain[Momentum]
        | Momentum,
    ) -> UncertainArray[SpecificActivity]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Acceleration],
        other: UncertainArray[Jerk] | QuantityArray[Jerk] | Uncertain[Jerk] | Jerk,
    ) -> UncertainArray[Time]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Acceleration],
        other: UncertainArray[Proportion]
        | QuantityArray[Proportion]
        | Uncertain[Proportion]
        | Proportion,
    ) -> UncertainArray[Acceleration]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Acceleration],
        other: UncertainArray[Snap] | QuantityArray[Snap] | Uncertain[Snap] | Snap,
    ) -> UncertainArray[TimeSquared]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Acceleration],
        other: UncertainArray[SpecificCharge]
        | QuantityArray[SpecificCharge]
        | Uncertain[SpecificCharge]
        | SpecificCharge,
    ) -> UncertainArray[ElectricFieldStrength]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Acceleration],
        other: UncertainArray[SpecificHeatCapacity]
        | QuantityArray[SpecificHeatCapacity]
        | Uncertain[SpecificHeatCapacity]
        | SpecificHeatCapacity,
    ) -> UncertainArray[TemperatureGradient]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Acceleration],
        other: UncertainArray[SurfaceActivity]
        | QuantityArray[SurfaceActivity]
        | Uncertain[SurfaceActivity]
        | SurfaceActivity,
    ) -> UncertainArray[VolumetricFlowRate]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Acceleration],
        other: UncertainArray[TemperatureGradient]
        | QuantityArray[TemperatureGradient]
        | Uncertain[TemperatureGradient]
        | TemperatureGradient,
    ) -> UncertainArray[SpecificHeatCapacity]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Acceleration],
        other: UncertainArray[Time] | QuantityArray[Time] | Uncertain[Time] | Time,
    ) -> UncertainArray[Jerk]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Acceleration],
        other: UncertainArray[TimeSquared]
        | QuantityArray[TimeSquared]
        | Uncertain[TimeSquared]
        | TimeSquared,
    ) -> UncertainArray[Snap]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Acceleration],
        other: UncertainArray[Velocity]
        | QuantityArray[Velocity]
        | Uncertain[Velocity]
        | Velocity,
    ) -> UncertainArray[Frequency]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Acceleration],
        other: UncertainArray[VolumetricFlowRate]
        | QuantityArray[VolumetricFlowRate]
        | Uncertain[VolumetricFlowRate]
        | VolumetricFlowRate,
    ) -> UncertainArray[SurfaceActivity]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Activity],
        other: UncertainArray[Activity]
        | QuantityArray[Activity]
        | Uncertain[Activity]
        | Activity,
    ) -> UncertainArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Activity],
        other: UncertainArray[ActivityConcentration]
        | QuantityArray[ActivityConcentration]
        | Uncertain[ActivityConcentration]
        | ActivityConcentration,
    ) -> UncertainArray[Volume]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Activity],
        other: UncertainArray[Area] | QuantityArray[Area] | Uncertain[Area] | Area,
    ) -> UncertainArray[SurfaceActivity]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Activity],
        other: UncertainArray[Mass] | QuantityArray[Mass] | Uncertain[Mass] | Mass,
    ) -> UncertainArray[SpecificActivity]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Activity],
        other: UncertainArray[Proportion]
        | QuantityArray[Proportion]
        | Uncertain[Proportion]
        | Proportion,
    ) -> UncertainArray[Activity]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Activity],
        other: UncertainArray[SpecificActivity]
        | QuantityArray[SpecificActivity]
        | Uncertain[SpecificActivity]
        | SpecificActivity,
    ) -> UncertainArray[Mass]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Activity],
        other: UncertainArray[SurfaceActivity]
        | QuantityArray[SurfaceActivity]
        | Uncertain[SurfaceActivity]
        | SurfaceActivity,
    ) -> UncertainArray[Area]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Activity],
        other: UncertainArray[Volume]
        | QuantityArray[Volume]
        | Uncertain[Volume]
        | Volume,
    ) -> UncertainArray[ActivityConcentration]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[ActivityConcentration],
        other: UncertainArray[ActivityConcentration]
        | QuantityArray[ActivityConcentration]
        | Uncertain[ActivityConcentration]
        | ActivityConcentration,
    ) -> UncertainArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[ActivityConcentration],
        other: UncertainArray[Density]
        | QuantityArray[Density]
        | Uncertain[Density]
        | Density,
    ) -> UncertainArray[SpecificActivity]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[ActivityConcentration],
        other: UncertainArray[Proportion]
        | QuantityArray[Proportion]
        | Uncertain[Proportion]
        | Proportion,
    ) -> UncertainArray[ActivityConcentration]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[ActivityConcentration],
        other: UncertainArray[SpecificActivity]
        | QuantityArray[SpecificActivity]
        | Uncertain[SpecificActivity]
        | SpecificActivity,
    ) -> UncertainArray[Density]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[AmountOfSubstance],
        other: UncertainArray[AmountOfSubstance]
        | QuantityArray[AmountOfSubstance]
        | Uncertain[AmountOfSubstance]
        | AmountOfSubstance,
    ) -> UncertainArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[AmountOfSubstance],
        other: UncertainArray[Mass] | QuantityArray[Mass] | Uncertain[Mass] | Mass,
    ) -> UncertainArray[Molality]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[AmountOfSubstance],
        other: UncertainArray[Molality]
        | QuantityArray[Molality]
        | Uncertain[Molality]
        | Molality,
    ) -> UncertainArray[Mass]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[AmountOfSubstance],
        other: UncertainArray[MolarConcentration]
        | QuantityArray[MolarConcentration]
        | Uncertain[MolarConcentration]
        | MolarConcentration,
    ) -> UncertainArray[Volume]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[AmountOfSubstance],
        other: UncertainArray[MolarFlowRate]
        | QuantityArray[MolarFlowRate]
        | Uncertain[MolarFlowRate]
        | MolarFlowRate,
    ) -> UncertainArray[Time]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[AmountOfSubstance],
        other: UncertainArray[Proportion]
        | QuantityArray[Proportion]
        | Uncertain[Proportion]
        | Proportion,
    ) -> UncertainArray[AmountOfSubstance]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[AmountOfSubstance],
        other: UncertainArray[Time] | QuantityArray[Time] | Uncertain[Time] | Time,
    ) -> UncertainArray[MolarFlowRate]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[AmountOfSubstance],
        other: UncertainArray[Volume]
        | QuantityArray[Volume]
        | Uncertain[Volume]
        | Volume,
    ) -> UncertainArray[MolarConcentration]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[AngularAcceleration],
        other: UncertainArray[AngularAcceleration]
        | QuantityArray[AngularAcceleration]
        | Uncertain[AngularAcceleration]
        | AngularAcceleration,
    ) -> UncertainArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[AngularAcceleration],
        other: UncertainArray[AngularJerk]
        | QuantityArray[AngularJerk]
        | Uncertain[AngularJerk]
        | AngularJerk,
    ) -> UncertainArray[Time]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[AngularAcceleration],
        other: UncertainArray[AngularVelocity]
        | QuantityArray[AngularVelocity]
        | Uncertain[AngularVelocity]
        | AngularVelocity,
    ) -> UncertainArray[Frequency]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[AngularAcceleration],
        other: UncertainArray[Frequency]
        | QuantityArray[Frequency]
        | Uncertain[Frequency]
        | Frequency,
    ) -> UncertainArray[AngularVelocity]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[AngularAcceleration],
        other: UncertainArray[Proportion]
        | QuantityArray[Proportion]
        | Uncertain[Proportion]
        | Proportion,
    ) -> UncertainArray[AngularAcceleration]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[AngularAcceleration],
        other: UncertainArray[Time] | QuantityArray[Time] | Uncertain[Time] | Time,
    ) -> UncertainArray[AngularJerk]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[AngularDisplacement],
        other: UncertainArray[AngularAcceleration]
        | QuantityArray[AngularAcceleration]
        | Uncertain[AngularAcceleration]
        | AngularAcceleration,
    ) -> UncertainArray[TimeSquared]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[AngularDisplacement],
        other: UncertainArray[AngularDisplacement]
        | QuantityArray[AngularDisplacement]
        | Uncertain[AngularDisplacement]
        | AngularDisplacement,
    ) -> UncertainArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[AngularDisplacement],
        other: UncertainArray[AngularJerk]
        | QuantityArray[AngularJerk]
        | Uncertain[AngularJerk]
        | AngularJerk,
    ) -> UncertainArray[TimeCubed]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[AngularDisplacement],
        other: UncertainArray[AngularVelocity]
        | QuantityArray[AngularVelocity]
        | Uncertain[AngularVelocity]
        | AngularVelocity,
    ) -> UncertainArray[Time]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[AngularDisplacement],
        other: UncertainArray[Proportion]
        | QuantityArray[Proportion]
        | Uncertain[Proportion]
        | Proportion,
    ) -> UncertainArray[AngularDisplacement]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[AngularDisplacement],
        other: UncertainArray[Time] | QuantityArray[Time] | Uncertain[Time] | Time,
    ) -> UncertainArray[AngularVelocity]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[AngularDisplacement],
        other: UncertainArray[TimeCubed]
        | QuantityArray[TimeCubed]
        | Uncertain[TimeCubed]
        | TimeCubed,
    ) -> UncertainArray[AngularJerk]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[AngularDisplacement],
        other: UncertainArray[TimeSquared]
        | QuantityArray[TimeSquared]
        | Uncertain[TimeSquared]
        | TimeSquared,
    ) -> UncertainArray[AngularAcceleration]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[AngularJerk],
        other: UncertainArray[AngularAcceleration]
        | QuantityArray[AngularAcceleration]
        | Uncertain[AngularAcceleration]
        | AngularAcceleration,
    ) -> UncertainArray[Frequency]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[AngularJerk],
        other: UncertainArray[AngularJerk]
        | QuantityArray[AngularJerk]
        | Uncertain[AngularJerk]
        | AngularJerk,
    ) -> UncertainArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[AngularJerk],
        other: UncertainArray[Frequency]
        | QuantityArray[Frequency]
        | Uncertain[Frequency]
        | Frequency,
    ) -> UncertainArray[AngularAcceleration]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[AngularJerk],
        other: UncertainArray[Proportion]
        | QuantityArray[Proportion]
        | Uncertain[Proportion]
        | Proportion,
    ) -> UncertainArray[AngularJerk]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[AngularMomentum],
        other: UncertainArray[AngularMomentum]
        | QuantityArray[AngularMomentum]
        | Uncertain[AngularMomentum]
        | AngularMomentum,
    ) -> UncertainArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[AngularMomentum],
        other: UncertainArray[AngularVelocity]
        | QuantityArray[AngularVelocity]
        | Uncertain[AngularVelocity]
        | AngularVelocity,
    ) -> UncertainArray[MomentOfInertia]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[AngularMomentum],
        other: UncertainArray[MomentOfInertia]
        | QuantityArray[MomentOfInertia]
        | Uncertain[MomentOfInertia]
        | MomentOfInertia,
    ) -> UncertainArray[AngularVelocity]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[AngularMomentum],
        other: UncertainArray[Proportion]
        | QuantityArray[Proportion]
        | Uncertain[Proportion]
        | Proportion,
    ) -> UncertainArray[AngularMomentum]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[AngularMomentum],
        other: UncertainArray[Time] | QuantityArray[Time] | Uncertain[Time] | Time,
    ) -> UncertainArray[Torque]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[AngularMomentum],
        other: UncertainArray[Torque]
        | QuantityArray[Torque]
        | Uncertain[Torque]
        | Torque,
    ) -> UncertainArray[Time]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[AngularVelocity],
        other: UncertainArray[AngularAcceleration]
        | QuantityArray[AngularAcceleration]
        | Uncertain[AngularAcceleration]
        | AngularAcceleration,
    ) -> UncertainArray[Time]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[AngularVelocity],
        other: UncertainArray[AngularDisplacement]
        | QuantityArray[AngularDisplacement]
        | Uncertain[AngularDisplacement]
        | AngularDisplacement,
    ) -> UncertainArray[Frequency]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[AngularVelocity],
        other: UncertainArray[AngularJerk]
        | QuantityArray[AngularJerk]
        | Uncertain[AngularJerk]
        | AngularJerk,
    ) -> UncertainArray[TimeSquared]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[AngularVelocity],
        other: UncertainArray[AngularVelocity]
        | QuantityArray[AngularVelocity]
        | Uncertain[AngularVelocity]
        | AngularVelocity,
    ) -> UncertainArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[AngularVelocity],
        other: UncertainArray[Frequency]
        | QuantityArray[Frequency]
        | Uncertain[Frequency]
        | Frequency,
    ) -> UncertainArray[AngularDisplacement]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[AngularVelocity],
        other: UncertainArray[Proportion]
        | QuantityArray[Proportion]
        | Uncertain[Proportion]
        | Proportion,
    ) -> UncertainArray[AngularVelocity]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[AngularVelocity],
        other: UncertainArray[Time] | QuantityArray[Time] | Uncertain[Time] | Time,
    ) -> UncertainArray[AngularAcceleration]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[AngularVelocity],
        other: UncertainArray[TimeSquared]
        | QuantityArray[TimeSquared]
        | Uncertain[TimeSquared]
        | TimeSquared,
    ) -> UncertainArray[AngularJerk]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[AngularVelocitySquared],
        other: UncertainArray[AngularAcceleration]
        | QuantityArray[AngularAcceleration]
        | Uncertain[AngularAcceleration]
        | AngularAcceleration,
    ) -> UncertainArray[AngularDisplacement]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[AngularVelocitySquared],
        other: UncertainArray[AngularDisplacement]
        | QuantityArray[AngularDisplacement]
        | Uncertain[AngularDisplacement]
        | AngularDisplacement,
    ) -> UncertainArray[AngularAcceleration]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[AngularVelocitySquared],
        other: UncertainArray[AngularVelocity]
        | QuantityArray[AngularVelocity]
        | Uncertain[AngularVelocity]
        | AngularVelocity,
    ) -> UncertainArray[AngularVelocity]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[AngularVelocitySquared],
        other: UncertainArray[AngularVelocitySquared]
        | QuantityArray[AngularVelocitySquared]
        | Uncertain[AngularVelocitySquared]
        | AngularVelocitySquared,
    ) -> UncertainArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[AngularVelocitySquared],
        other: UncertainArray[Proportion]
        | QuantityArray[Proportion]
        | Uncertain[Proportion]
        | Proportion,
    ) -> UncertainArray[AngularVelocitySquared]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[ApparentPower],
        other: UncertainArray[ApparentPower]
        | QuantityArray[ApparentPower]
        | Uncertain[ApparentPower]
        | ApparentPower,
    ) -> UncertainArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[ApparentPower],
        other: UncertainArray[Proportion]
        | QuantityArray[Proportion]
        | Uncertain[Proportion]
        | Proportion,
    ) -> UncertainArray[ApparentPower]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Area],
        other: UncertainArray[Area] | QuantityArray[Area] | Uncertain[Area] | Area,
    ) -> UncertainArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Area],
        other: UncertainArray[KinematicViscosity]
        | QuantityArray[KinematicViscosity]
        | Uncertain[KinematicViscosity]
        | KinematicViscosity,
    ) -> UncertainArray[Time]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Area],
        other: UncertainArray[Length]
        | QuantityArray[Length]
        | Uncertain[Length]
        | Length,
    ) -> UncertainArray[Length]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Area],
        other: UncertainArray[Proportion]
        | QuantityArray[Proportion]
        | Uncertain[Proportion]
        | Proportion,
    ) -> UncertainArray[Area]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Area],
        other: UncertainArray[SpecificEnergy]
        | QuantityArray[SpecificEnergy]
        | UncertainArray[VelocitySquared]
        | QuantityArray[VelocitySquared]
        | Uncertain[SpecificEnergy]
        | SpecificEnergy
        | Uncertain[VelocitySquared]
        | VelocitySquared,
    ) -> UncertainArray[TimeSquared]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Area],
        other: UncertainArray[SpecificPower]
        | QuantityArray[SpecificPower]
        | Uncertain[SpecificPower]
        | SpecificPower,
    ) -> UncertainArray[TimeCubed]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Area],
        other: UncertainArray[Time] | QuantityArray[Time] | Uncertain[Time] | Time,
    ) -> UncertainArray[KinematicViscosity]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Area],
        other: UncertainArray[TimeCubed]
        | QuantityArray[TimeCubed]
        | Uncertain[TimeCubed]
        | TimeCubed,
    ) -> UncertainArray[SpecificPower]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[BaudRate],
        other: UncertainArray[BaudRate]
        | QuantityArray[BaudRate]
        | Uncertain[BaudRate]
        | BaudRate,
    ) -> UncertainArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[BaudRate],
        other: UncertainArray[Proportion]
        | QuantityArray[Proportion]
        | Uncertain[Proportion]
        | Proportion,
    ) -> UncertainArray[BaudRate]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Capacitance],
        other: UncertainArray[Capacitance]
        | QuantityArray[Capacitance]
        | Uncertain[Capacitance]
        | Capacitance,
    ) -> UncertainArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Capacitance],
        other: UncertainArray[Conductance]
        | QuantityArray[Conductance]
        | Uncertain[Conductance]
        | Conductance,
    ) -> UncertainArray[Time]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Capacitance],
        other: UncertainArray[Length]
        | QuantityArray[Length]
        | Uncertain[Length]
        | Length,
    ) -> UncertainArray[Permittivity]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Capacitance],
        other: UncertainArray[Permittivity]
        | QuantityArray[Permittivity]
        | Uncertain[Permittivity]
        | Permittivity,
    ) -> UncertainArray[Length]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Capacitance],
        other: UncertainArray[Proportion]
        | QuantityArray[Proportion]
        | Uncertain[Proportion]
        | Proportion,
    ) -> UncertainArray[Capacitance]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Capacitance],
        other: UncertainArray[Time] | QuantityArray[Time] | Uncertain[Time] | Time,
    ) -> UncertainArray[Conductance]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[CatalyticActivity],
        other: UncertainArray[CatalyticActivity]
        | QuantityArray[CatalyticActivity]
        | Uncertain[CatalyticActivity]
        | CatalyticActivity,
    ) -> UncertainArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[CatalyticActivity],
        other: UncertainArray[Proportion]
        | QuantityArray[Proportion]
        | Uncertain[Proportion]
        | Proportion,
    ) -> UncertainArray[CatalyticActivity]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Charge],
        other: UncertainArray[AmountOfSubstance]
        | QuantityArray[AmountOfSubstance]
        | Uncertain[AmountOfSubstance]
        | AmountOfSubstance,
    ) -> UncertainArray[MolarCharge]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Charge],
        other: UncertainArray[Area] | QuantityArray[Area] | Uncertain[Area] | Area,
    ) -> UncertainArray[SurfaceChargeDensity]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Charge],
        other: UncertainArray[Capacitance]
        | QuantityArray[Capacitance]
        | Uncertain[Capacitance]
        | Capacitance,
    ) -> UncertainArray[Voltage]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Charge],
        other: UncertainArray[Charge]
        | QuantityArray[Charge]
        | Uncertain[Charge]
        | Charge,
    ) -> UncertainArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Charge],
        other: UncertainArray[Conductance]
        | QuantityArray[Conductance]
        | Uncertain[Conductance]
        | Conductance,
    ) -> UncertainArray[MagneticFlux]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Charge],
        other: UncertainArray[Current]
        | QuantityArray[Current]
        | Uncertain[Current]
        | Current,
    ) -> UncertainArray[Time]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Charge],
        other: UncertainArray[Length]
        | QuantityArray[Length]
        | Uncertain[Length]
        | Length,
    ) -> UncertainArray[LinearChargeDensity]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Charge],
        other: UncertainArray[LinearChargeDensity]
        | QuantityArray[LinearChargeDensity]
        | Uncertain[LinearChargeDensity]
        | LinearChargeDensity,
    ) -> UncertainArray[Length]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Charge],
        other: UncertainArray[MagneticFlux]
        | QuantityArray[MagneticFlux]
        | Uncertain[MagneticFlux]
        | MagneticFlux,
    ) -> UncertainArray[Conductance]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Charge],
        other: UncertainArray[Mass] | QuantityArray[Mass] | Uncertain[Mass] | Mass,
    ) -> UncertainArray[SpecificCharge]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Charge],
        other: UncertainArray[MolarCharge]
        | QuantityArray[MolarCharge]
        | Uncertain[MolarCharge]
        | MolarCharge,
    ) -> UncertainArray[AmountOfSubstance]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Charge],
        other: UncertainArray[Proportion]
        | QuantityArray[Proportion]
        | Uncertain[Proportion]
        | Proportion,
    ) -> UncertainArray[Charge]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Charge],
        other: UncertainArray[SpecificCharge]
        | QuantityArray[SpecificCharge]
        | Uncertain[SpecificCharge]
        | SpecificCharge,
    ) -> UncertainArray[Mass]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Charge],
        other: UncertainArray[SurfaceChargeDensity]
        | QuantityArray[SurfaceChargeDensity]
        | Uncertain[SurfaceChargeDensity]
        | SurfaceChargeDensity,
    ) -> UncertainArray[Area]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Charge],
        other: UncertainArray[Time] | QuantityArray[Time] | Uncertain[Time] | Time,
    ) -> UncertainArray[Current]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Charge],
        other: UncertainArray[Voltage]
        | QuantityArray[Voltage]
        | Uncertain[Voltage]
        | Voltage,
    ) -> UncertainArray[Capacitance]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Charge],
        other: UncertainArray[Volume]
        | QuantityArray[Volume]
        | Uncertain[Volume]
        | Volume,
    ) -> UncertainArray[VolumeChargeDensity]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Charge],
        other: UncertainArray[VolumeChargeDensity]
        | QuantityArray[VolumeChargeDensity]
        | Uncertain[VolumeChargeDensity]
        | VolumeChargeDensity,
    ) -> UncertainArray[Volume]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Conductance],
        other: UncertainArray[Capacitance]
        | QuantityArray[Capacitance]
        | Uncertain[Capacitance]
        | Capacitance,
    ) -> UncertainArray[Frequency]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Conductance],
        other: UncertainArray[Conductance]
        | QuantityArray[Conductance]
        | Uncertain[Conductance]
        | Conductance,
    ) -> UncertainArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Conductance],
        other: UncertainArray[ElectricalConductivity]
        | QuantityArray[ElectricalConductivity]
        | Uncertain[ElectricalConductivity]
        | ElectricalConductivity,
    ) -> UncertainArray[Length]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Conductance],
        other: UncertainArray[Frequency]
        | QuantityArray[Frequency]
        | Uncertain[Frequency]
        | Frequency,
    ) -> UncertainArray[Capacitance]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Conductance],
        other: UncertainArray[Length]
        | QuantityArray[Length]
        | Uncertain[Length]
        | Length,
    ) -> UncertainArray[ElectricalConductivity]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Conductance],
        other: UncertainArray[Permittivity]
        | QuantityArray[Permittivity]
        | Uncertain[Permittivity]
        | Permittivity,
    ) -> UncertainArray[Velocity]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Conductance],
        other: UncertainArray[Proportion]
        | QuantityArray[Proportion]
        | Uncertain[Proportion]
        | Proportion,
    ) -> UncertainArray[Conductance]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Conductance],
        other: UncertainArray[Velocity]
        | QuantityArray[Velocity]
        | Uncertain[Velocity]
        | Velocity,
    ) -> UncertainArray[Permittivity]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Current],
        other: UncertainArray[Area] | QuantityArray[Area] | Uncertain[Area] | Area,
    ) -> UncertainArray[CurrentDensity]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Current],
        other: UncertainArray[Charge]
        | QuantityArray[Charge]
        | Uncertain[Charge]
        | Charge,
    ) -> UncertainArray[Frequency]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Current],
        other: UncertainArray[Conductance]
        | QuantityArray[Conductance]
        | Uncertain[Conductance]
        | Conductance,
    ) -> UncertainArray[Voltage]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Current],
        other: UncertainArray[Current]
        | QuantityArray[Current]
        | Uncertain[Current]
        | Current,
    ) -> UncertainArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Current],
        other: UncertainArray[CurrentDensity]
        | QuantityArray[CurrentDensity]
        | Uncertain[CurrentDensity]
        | CurrentDensity,
    ) -> UncertainArray[Area]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Current],
        other: UncertainArray[Frequency]
        | QuantityArray[Frequency]
        | Uncertain[Frequency]
        | Frequency,
    ) -> UncertainArray[Charge]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Current],
        other: UncertainArray[KinematicViscosity]
        | QuantityArray[KinematicViscosity]
        | Uncertain[KinematicViscosity]
        | KinematicViscosity,
    ) -> UncertainArray[SurfaceChargeDensity]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Current],
        other: UncertainArray[Length]
        | QuantityArray[Length]
        | Uncertain[Length]
        | Length,
    ) -> UncertainArray[MagneticFieldStrength]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Current],
        other: UncertainArray[LinearChargeDensity]
        | QuantityArray[LinearChargeDensity]
        | Uncertain[LinearChargeDensity]
        | LinearChargeDensity,
    ) -> UncertainArray[Velocity]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Current],
        other: UncertainArray[MagneticFieldStrength]
        | QuantityArray[MagneticFieldStrength]
        | Uncertain[MagneticFieldStrength]
        | MagneticFieldStrength,
    ) -> UncertainArray[Length]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Current],
        other: UncertainArray[Mass] | QuantityArray[Mass] | Uncertain[Mass] | Mass,
    ) -> UncertainArray[SpecificCurrent]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Current],
        other: UncertainArray[MassFlowRate]
        | QuantityArray[MassFlowRate]
        | Uncertain[MassFlowRate]
        | MassFlowRate,
    ) -> UncertainArray[SpecificCharge]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Current],
        other: UncertainArray[MolarCharge]
        | QuantityArray[MolarCharge]
        | Uncertain[MolarCharge]
        | MolarCharge,
    ) -> UncertainArray[MolarFlowRate]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Current],
        other: UncertainArray[MolarFlowRate]
        | QuantityArray[MolarFlowRate]
        | Uncertain[MolarFlowRate]
        | MolarFlowRate,
    ) -> UncertainArray[MolarCharge]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Current],
        other: UncertainArray[Proportion]
        | QuantityArray[Proportion]
        | Uncertain[Proportion]
        | Proportion,
    ) -> UncertainArray[Current]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Current],
        other: UncertainArray[SpecificCharge]
        | QuantityArray[SpecificCharge]
        | Uncertain[SpecificCharge]
        | SpecificCharge,
    ) -> UncertainArray[MassFlowRate]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Current],
        other: UncertainArray[SpecificCurrent]
        | QuantityArray[SpecificCurrent]
        | Uncertain[SpecificCurrent]
        | SpecificCurrent,
    ) -> UncertainArray[Mass]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Current],
        other: UncertainArray[SurfaceChargeDensity]
        | QuantityArray[SurfaceChargeDensity]
        | Uncertain[SurfaceChargeDensity]
        | SurfaceChargeDensity,
    ) -> UncertainArray[KinematicViscosity]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Current],
        other: UncertainArray[Velocity]
        | QuantityArray[Velocity]
        | Uncertain[Velocity]
        | Velocity,
    ) -> UncertainArray[LinearChargeDensity]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Current],
        other: UncertainArray[Voltage]
        | QuantityArray[Voltage]
        | Uncertain[Voltage]
        | Voltage,
    ) -> UncertainArray[Conductance]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Current],
        other: UncertainArray[VolumeChargeDensity]
        | QuantityArray[VolumeChargeDensity]
        | Uncertain[VolumeChargeDensity]
        | VolumeChargeDensity,
    ) -> UncertainArray[VolumetricFlowRate]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Current],
        other: UncertainArray[VolumetricFlowRate]
        | QuantityArray[VolumetricFlowRate]
        | Uncertain[VolumetricFlowRate]
        | VolumetricFlowRate,
    ) -> UncertainArray[VolumeChargeDensity]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[CurrentDensity],
        other: UncertainArray[Charge]
        | QuantityArray[Charge]
        | Uncertain[Charge]
        | Charge,
    ) -> UncertainArray[SurfaceActivity]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[CurrentDensity],
        other: UncertainArray[CurrentDensity]
        | QuantityArray[CurrentDensity]
        | Uncertain[CurrentDensity]
        | CurrentDensity,
    ) -> UncertainArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[CurrentDensity],
        other: UncertainArray[ElectricFieldStrength]
        | QuantityArray[ElectricFieldStrength]
        | Uncertain[ElectricFieldStrength]
        | ElectricFieldStrength,
    ) -> UncertainArray[ElectricalConductivity]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[CurrentDensity],
        other: UncertainArray[ElectricalConductivity]
        | QuantityArray[ElectricalConductivity]
        | Uncertain[ElectricalConductivity]
        | ElectricalConductivity,
    ) -> UncertainArray[ElectricFieldStrength]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[CurrentDensity],
        other: UncertainArray[Frequency]
        | QuantityArray[Frequency]
        | Uncertain[Frequency]
        | Frequency,
    ) -> UncertainArray[SurfaceChargeDensity]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[CurrentDensity],
        other: UncertainArray[Proportion]
        | QuantityArray[Proportion]
        | Uncertain[Proportion]
        | Proportion,
    ) -> UncertainArray[CurrentDensity]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[CurrentDensity],
        other: UncertainArray[SurfaceActivity]
        | QuantityArray[SurfaceActivity]
        | Uncertain[SurfaceActivity]
        | SurfaceActivity,
    ) -> UncertainArray[Charge]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[CurrentDensity],
        other: UncertainArray[SurfaceChargeDensity]
        | QuantityArray[SurfaceChargeDensity]
        | Uncertain[SurfaceChargeDensity]
        | SurfaceChargeDensity,
    ) -> UncertainArray[Frequency]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[CurrentDensity],
        other: UncertainArray[Velocity]
        | QuantityArray[Velocity]
        | Uncertain[Velocity]
        | Velocity,
    ) -> UncertainArray[VolumeChargeDensity]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[CurrentDensity],
        other: UncertainArray[VolumeChargeDensity]
        | QuantityArray[VolumeChargeDensity]
        | Uncertain[VolumeChargeDensity]
        | VolumeChargeDensity,
    ) -> UncertainArray[Velocity]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[CurrentSquared],
        other: UncertainArray[Conductance]
        | QuantityArray[Conductance]
        | Uncertain[Conductance]
        | Conductance,
    ) -> UncertainArray[Power]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[CurrentSquared],
        other: UncertainArray[Current]
        | QuantityArray[Current]
        | Uncertain[Current]
        | Current,
    ) -> UncertainArray[Current]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[CurrentSquared],
        other: UncertainArray[CurrentSquared]
        | QuantityArray[CurrentSquared]
        | Uncertain[CurrentSquared]
        | CurrentSquared,
    ) -> UncertainArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[CurrentSquared],
        other: UncertainArray[Power] | QuantityArray[Power] | Uncertain[Power] | Power,
    ) -> UncertainArray[Conductance]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[CurrentSquared],
        other: UncertainArray[Proportion]
        | QuantityArray[Proportion]
        | Uncertain[Proportion]
        | Proportion,
    ) -> UncertainArray[CurrentSquared]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Data],
        other: UncertainArray[Data] | QuantityArray[Data] | Uncertain[Data] | Data,
    ) -> UncertainArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Data],
        other: UncertainArray[DataRate]
        | QuantityArray[DataRate]
        | Uncertain[DataRate]
        | DataRate,
    ) -> UncertainArray[Time]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Data],
        other: UncertainArray[Proportion]
        | QuantityArray[Proportion]
        | Uncertain[Proportion]
        | Proportion,
    ) -> UncertainArray[Data]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Data],
        other: UncertainArray[Time] | QuantityArray[Time] | Uncertain[Time] | Time,
    ) -> UncertainArray[DataRate]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[DataRate],
        other: UncertainArray[Data] | QuantityArray[Data] | Uncertain[Data] | Data,
    ) -> UncertainArray[Frequency]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[DataRate],
        other: UncertainArray[DataRate]
        | QuantityArray[DataRate]
        | Uncertain[DataRate]
        | DataRate,
    ) -> UncertainArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[DataRate],
        other: UncertainArray[Frequency]
        | QuantityArray[Frequency]
        | Uncertain[Frequency]
        | Frequency,
    ) -> UncertainArray[Data]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[DataRate],
        other: UncertainArray[Proportion]
        | QuantityArray[Proportion]
        | Uncertain[Proportion]
        | Proportion,
    ) -> UncertainArray[DataRate]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Density],
        other: UncertainArray[Density]
        | QuantityArray[Density]
        | Uncertain[Density]
        | Density,
    ) -> UncertainArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Density],
        other: UncertainArray[MolarConcentration]
        | QuantityArray[MolarConcentration]
        | Uncertain[MolarConcentration]
        | MolarConcentration,
    ) -> UncertainArray[MolarMass]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Density],
        other: UncertainArray[MolarMass]
        | QuantityArray[MolarMass]
        | Uncertain[MolarMass]
        | MolarMass,
    ) -> UncertainArray[MolarConcentration]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Density],
        other: UncertainArray[Proportion]
        | QuantityArray[Proportion]
        | Uncertain[Proportion]
        | Proportion,
    ) -> UncertainArray[Density]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[DynamicViscosity],
        other: UncertainArray[Density]
        | QuantityArray[Density]
        | Uncertain[Density]
        | Density,
    ) -> UncertainArray[KinematicViscosity]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[DynamicViscosity],
        other: UncertainArray[DynamicViscosity]
        | QuantityArray[DynamicViscosity]
        | Uncertain[DynamicViscosity]
        | DynamicViscosity,
    ) -> UncertainArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[DynamicViscosity],
        other: UncertainArray[EnergyDensity]
        | QuantityArray[EnergyDensity]
        | UncertainArray[Pressure]
        | QuantityArray[Pressure]
        | Uncertain[EnergyDensity]
        | EnergyDensity
        | Uncertain[Pressure]
        | Pressure,
    ) -> UncertainArray[Time]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[DynamicViscosity],
        other: UncertainArray[FirstMomentOfMass]
        | QuantityArray[FirstMomentOfMass]
        | Uncertain[FirstMomentOfMass]
        | FirstMomentOfMass,
    ) -> UncertainArray[SurfaceActivity]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[DynamicViscosity],
        other: UncertainArray[KinematicViscosity]
        | QuantityArray[KinematicViscosity]
        | Uncertain[KinematicViscosity]
        | KinematicViscosity,
    ) -> UncertainArray[Density]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[DynamicViscosity],
        other: UncertainArray[LinearChargeDensity]
        | QuantityArray[LinearChargeDensity]
        | Uncertain[LinearChargeDensity]
        | LinearChargeDensity,
    ) -> UncertainArray[MagneticFluxDensity]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[DynamicViscosity],
        other: UncertainArray[MagneticFlux]
        | QuantityArray[MagneticFlux]
        | Uncertain[MagneticFlux]
        | MagneticFlux,
    ) -> UncertainArray[VolumeChargeDensity]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[DynamicViscosity],
        other: UncertainArray[MagneticFluxDensity]
        | QuantityArray[MagneticFluxDensity]
        | Uncertain[MagneticFluxDensity]
        | MagneticFluxDensity,
    ) -> UncertainArray[LinearChargeDensity]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[DynamicViscosity],
        other: UncertainArray[Proportion]
        | QuantityArray[Proportion]
        | Uncertain[Proportion]
        | Proportion,
    ) -> UncertainArray[DynamicViscosity]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[DynamicViscosity],
        other: UncertainArray[SurfaceActivity]
        | QuantityArray[SurfaceActivity]
        | Uncertain[SurfaceActivity]
        | SurfaceActivity,
    ) -> UncertainArray[FirstMomentOfMass]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[DynamicViscosity],
        other: UncertainArray[VolumeChargeDensity]
        | QuantityArray[VolumeChargeDensity]
        | Uncertain[VolumeChargeDensity]
        | VolumeChargeDensity,
    ) -> UncertainArray[MagneticFlux]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[ElectricFieldStrength],
        other: UncertainArray[Current]
        | QuantityArray[Current]
        | Uncertain[Current]
        | Current,
    ) -> UncertainArray[ResistancePerLength]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[ElectricFieldStrength],
        other: UncertainArray[CurrentDensity]
        | QuantityArray[CurrentDensity]
        | Uncertain[CurrentDensity]
        | CurrentDensity,
    ) -> UncertainArray[ElectricalResistivity]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[ElectricFieldStrength],
        other: UncertainArray[ElectricFieldStrength]
        | QuantityArray[ElectricFieldStrength]
        | Uncertain[ElectricFieldStrength]
        | ElectricFieldStrength,
    ) -> UncertainArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[ElectricFieldStrength],
        other: UncertainArray[ElectricalResistivity]
        | QuantityArray[ElectricalResistivity]
        | Uncertain[ElectricalResistivity]
        | ElectricalResistivity,
    ) -> UncertainArray[CurrentDensity]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[ElectricFieldStrength],
        other: UncertainArray[MagneticFieldStrength]
        | QuantityArray[MagneticFieldStrength]
        | Uncertain[MagneticFieldStrength]
        | MagneticFieldStrength,
    ) -> UncertainArray[Resistance]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[ElectricFieldStrength],
        other: UncertainArray[MagneticFluxDensity]
        | QuantityArray[MagneticFluxDensity]
        | Uncertain[MagneticFluxDensity]
        | MagneticFluxDensity,
    ) -> UncertainArray[Velocity]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[ElectricFieldStrength],
        other: UncertainArray[Proportion]
        | QuantityArray[Proportion]
        | Uncertain[Proportion]
        | Proportion,
    ) -> UncertainArray[ElectricFieldStrength]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[ElectricFieldStrength],
        other: UncertainArray[Resistance]
        | QuantityArray[Resistance]
        | Uncertain[Resistance]
        | Resistance,
    ) -> UncertainArray[MagneticFieldStrength]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[ElectricFieldStrength],
        other: UncertainArray[ResistancePerLength]
        | QuantityArray[ResistancePerLength]
        | Uncertain[ResistancePerLength]
        | ResistancePerLength,
    ) -> UncertainArray[Current]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[ElectricFieldStrength],
        other: UncertainArray[Velocity]
        | QuantityArray[Velocity]
        | Uncertain[Velocity]
        | Velocity,
    ) -> UncertainArray[MagneticFluxDensity]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[ElectricFieldStrengthSquared],
        other: UncertainArray[ElectricFieldStrength]
        | QuantityArray[ElectricFieldStrength]
        | Uncertain[ElectricFieldStrength]
        | ElectricFieldStrength,
    ) -> UncertainArray[ElectricFieldStrength]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[ElectricFieldStrengthSquared],
        other: UncertainArray[ElectricFieldStrengthSquared]
        | QuantityArray[ElectricFieldStrengthSquared]
        | Uncertain[ElectricFieldStrengthSquared]
        | ElectricFieldStrengthSquared,
    ) -> UncertainArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[ElectricFieldStrengthSquared],
        other: UncertainArray[HeatFlux]
        | QuantityArray[HeatFlux]
        | Uncertain[HeatFlux]
        | HeatFlux,
    ) -> UncertainArray[Resistance]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[ElectricFieldStrengthSquared],
        other: UncertainArray[Proportion]
        | QuantityArray[Proportion]
        | Uncertain[Proportion]
        | Proportion,
    ) -> UncertainArray[ElectricFieldStrengthSquared]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[ElectricFieldStrengthSquared],
        other: UncertainArray[Resistance]
        | QuantityArray[Resistance]
        | Uncertain[Resistance]
        | Resistance,
    ) -> UncertainArray[HeatFlux]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[ElectricFluxDensity],
        other: UncertainArray[ElectricFieldStrength]
        | QuantityArray[ElectricFieldStrength]
        | Uncertain[ElectricFieldStrength]
        | ElectricFieldStrength,
    ) -> UncertainArray[Permittivity]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[ElectricFluxDensity],
        other: UncertainArray[ElectricFluxDensity]
        | QuantityArray[ElectricFluxDensity]
        | Uncertain[ElectricFluxDensity]
        | ElectricFluxDensity,
    ) -> UncertainArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[ElectricFluxDensity],
        other: UncertainArray[Permittivity]
        | QuantityArray[Permittivity]
        | Uncertain[Permittivity]
        | Permittivity,
    ) -> UncertainArray[ElectricFieldStrength]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[ElectricFluxDensity],
        other: UncertainArray[Proportion]
        | QuantityArray[Proportion]
        | Uncertain[Proportion]
        | Proportion,
    ) -> UncertainArray[ElectricFluxDensity]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[ElectricalConductivity],
        other: UncertainArray[ElectricalConductivity]
        | QuantityArray[ElectricalConductivity]
        | Uncertain[ElectricalConductivity]
        | ElectricalConductivity,
    ) -> UncertainArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[ElectricalConductivity],
        other: UncertainArray[Frequency]
        | QuantityArray[Frequency]
        | Uncertain[Frequency]
        | Frequency,
    ) -> UncertainArray[Permittivity]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[ElectricalConductivity],
        other: UncertainArray[Permittivity]
        | QuantityArray[Permittivity]
        | Uncertain[Permittivity]
        | Permittivity,
    ) -> UncertainArray[Frequency]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[ElectricalConductivity],
        other: UncertainArray[Proportion]
        | QuantityArray[Proportion]
        | Uncertain[Proportion]
        | Proportion,
    ) -> UncertainArray[ElectricalConductivity]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[ElectricalResistivity],
        other: UncertainArray[Area] | QuantityArray[Area] | Uncertain[Area] | Area,
    ) -> UncertainArray[ResistancePerLength]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[ElectricalResistivity],
        other: UncertainArray[ElectricalResistivity]
        | QuantityArray[ElectricalResistivity]
        | Uncertain[ElectricalResistivity]
        | ElectricalResistivity,
    ) -> UncertainArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[ElectricalResistivity],
        other: UncertainArray[Inductance]
        | QuantityArray[Inductance]
        | Uncertain[Inductance]
        | Inductance,
    ) -> UncertainArray[Velocity]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[ElectricalResistivity],
        other: UncertainArray[KinematicViscosity]
        | QuantityArray[KinematicViscosity]
        | Uncertain[KinematicViscosity]
        | KinematicViscosity,
    ) -> UncertainArray[Permeability]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[ElectricalResistivity],
        other: UncertainArray[Length]
        | QuantityArray[Length]
        | Uncertain[Length]
        | Length,
    ) -> UncertainArray[Resistance]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[ElectricalResistivity],
        other: UncertainArray[Permeability]
        | QuantityArray[Permeability]
        | Uncertain[Permeability]
        | Permeability,
    ) -> UncertainArray[KinematicViscosity]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[ElectricalResistivity],
        other: UncertainArray[Proportion]
        | QuantityArray[Proportion]
        | Uncertain[Proportion]
        | Proportion,
    ) -> UncertainArray[ElectricalResistivity]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[ElectricalResistivity],
        other: UncertainArray[Resistance]
        | QuantityArray[Resistance]
        | Uncertain[Resistance]
        | Resistance,
    ) -> UncertainArray[Length]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[ElectricalResistivity],
        other: UncertainArray[ResistancePerLength]
        | QuantityArray[ResistancePerLength]
        | Uncertain[ResistancePerLength]
        | ResistancePerLength,
    ) -> UncertainArray[Area]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[ElectricalResistivity],
        other: UncertainArray[Velocity]
        | QuantityArray[Velocity]
        | Uncertain[Velocity]
        | Velocity,
    ) -> UncertainArray[Inductance]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Energy],
        other: UncertainArray[Acceleration]
        | QuantityArray[Acceleration]
        | Uncertain[Acceleration]
        | Acceleration,
    ) -> UncertainArray[FirstMomentOfMass]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Energy],
        other: UncertainArray[AmountOfSubstance]
        | QuantityArray[AmountOfSubstance]
        | Uncertain[AmountOfSubstance]
        | AmountOfSubstance,
    ) -> UncertainArray[MolarEnergy]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Energy],
        other: UncertainArray[AngularDisplacement]
        | QuantityArray[AngularDisplacement]
        | Uncertain[AngularDisplacement]
        | AngularDisplacement,
    ) -> UncertainArray[Torque]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Energy],
        other: UncertainArray[AngularMomentum]
        | QuantityArray[AngularMomentum]
        | Uncertain[AngularMomentum]
        | AngularMomentum,
    ) -> UncertainArray[AngularVelocity]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Energy],
        other: UncertainArray[AngularVelocity]
        | QuantityArray[AngularVelocity]
        | Uncertain[AngularVelocity]
        | AngularVelocity,
    ) -> UncertainArray[AngularMomentum]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Energy],
        other: UncertainArray[AngularVelocitySquared]
        | QuantityArray[AngularVelocitySquared]
        | Uncertain[AngularVelocitySquared]
        | AngularVelocitySquared,
    ) -> UncertainArray[MomentOfInertia]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Energy],
        other: UncertainArray[Area] | QuantityArray[Area] | Uncertain[Area] | Area,
    ) -> UncertainArray[Fluence]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Energy],
        other: UncertainArray[Capacitance]
        | QuantityArray[Capacitance]
        | Uncertain[Capacitance]
        | Capacitance,
    ) -> UncertainArray[VoltageSquared]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Energy],
        other: UncertainArray[Charge]
        | QuantityArray[Charge]
        | Uncertain[Charge]
        | Charge,
    ) -> UncertainArray[Voltage]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Energy],
        other: UncertainArray[Current]
        | QuantityArray[Current]
        | Uncertain[Current]
        | Current,
    ) -> UncertainArray[MagneticFlux]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Energy],
        other: UncertainArray[CurrentSquared]
        | QuantityArray[CurrentSquared]
        | Uncertain[CurrentSquared]
        | CurrentSquared,
    ) -> UncertainArray[Inductance]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Energy],
        other: UncertainArray[DynamicViscosity]
        | QuantityArray[DynamicViscosity]
        | Uncertain[DynamicViscosity]
        | DynamicViscosity,
    ) -> UncertainArray[VolumetricFlowRate]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Energy],
        other: UncertainArray[Energy]
        | QuantityArray[Energy]
        | Uncertain[Energy]
        | Energy,
    ) -> UncertainArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Energy],
        other: UncertainArray[EnergyDensity]
        | QuantityArray[EnergyDensity]
        | UncertainArray[Pressure]
        | QuantityArray[Pressure]
        | Uncertain[EnergyDensity]
        | EnergyDensity
        | Uncertain[Pressure]
        | Pressure,
    ) -> UncertainArray[Volume]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Energy],
        other: UncertainArray[FirstMomentOfMass]
        | QuantityArray[FirstMomentOfMass]
        | Uncertain[FirstMomentOfMass]
        | FirstMomentOfMass,
    ) -> UncertainArray[Acceleration]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Energy],
        other: UncertainArray[Fluence]
        | QuantityArray[Fluence]
        | UncertainArray[SurfaceTension]
        | QuantityArray[SurfaceTension]
        | Uncertain[Fluence]
        | Fluence
        | Uncertain[SurfaceTension]
        | SurfaceTension,
    ) -> UncertainArray[Area]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Energy],
        other: UncertainArray[Force] | QuantityArray[Force] | Uncertain[Force] | Force,
    ) -> UncertainArray[Length]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Energy],
        other: UncertainArray[HeatCapacity]
        | QuantityArray[HeatCapacity]
        | Uncertain[HeatCapacity]
        | HeatCapacity,
    ) -> UncertainArray[TemperatureDelta]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Energy],
        other: UncertainArray[Impulse]
        | QuantityArray[Impulse]
        | UncertainArray[Momentum]
        | QuantityArray[Momentum]
        | Uncertain[Impulse]
        | Impulse
        | Uncertain[Momentum]
        | Momentum,
    ) -> UncertainArray[Velocity]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Energy],
        other: UncertainArray[Inductance]
        | QuantityArray[Inductance]
        | Uncertain[Inductance]
        | Inductance,
    ) -> UncertainArray[CurrentSquared]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Energy],
        other: UncertainArray[KinematicViscosity]
        | QuantityArray[KinematicViscosity]
        | Uncertain[KinematicViscosity]
        | KinematicViscosity,
    ) -> UncertainArray[MassFlowRate]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Energy],
        other: UncertainArray[Length]
        | QuantityArray[Length]
        | Uncertain[Length]
        | Length,
    ) -> UncertainArray[Force]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Energy],
        other: UncertainArray[MagneticFlux]
        | QuantityArray[MagneticFlux]
        | Uncertain[MagneticFlux]
        | MagneticFlux,
    ) -> UncertainArray[Current]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Energy],
        other: UncertainArray[Mass] | QuantityArray[Mass] | Uncertain[Mass] | Mass,
    ) -> UncertainArray[SpecificEnergy]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Energy],
        other: UncertainArray[MassFlowRate]
        | QuantityArray[MassFlowRate]
        | Uncertain[MassFlowRate]
        | MassFlowRate,
    ) -> UncertainArray[KinematicViscosity]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Energy],
        other: UncertainArray[MolarEnergy]
        | QuantityArray[MolarEnergy]
        | Uncertain[MolarEnergy]
        | MolarEnergy,
    ) -> UncertainArray[AmountOfSubstance]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Energy],
        other: UncertainArray[MomentOfInertia]
        | QuantityArray[MomentOfInertia]
        | Uncertain[MomentOfInertia]
        | MomentOfInertia,
    ) -> UncertainArray[AngularVelocitySquared]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Energy],
        other: UncertainArray[Power] | QuantityArray[Power] | Uncertain[Power] | Power,
    ) -> UncertainArray[Time]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Energy],
        other: UncertainArray[Proportion]
        | QuantityArray[Proportion]
        | Uncertain[Proportion]
        | Proportion,
    ) -> UncertainArray[Energy]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Energy],
        other: UncertainArray[SpecificEnergy]
        | QuantityArray[SpecificEnergy]
        | UncertainArray[VelocitySquared]
        | QuantityArray[VelocitySquared]
        | Uncertain[SpecificEnergy]
        | SpecificEnergy
        | Uncertain[VelocitySquared]
        | VelocitySquared,
    ) -> UncertainArray[Mass]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Energy],
        other: UncertainArray[TemperatureDelta]
        | QuantityArray[TemperatureDelta]
        | Uncertain[TemperatureDelta]
        | TemperatureDelta,
    ) -> UncertainArray[HeatCapacity]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Energy],
        other: UncertainArray[Time] | QuantityArray[Time] | Uncertain[Time] | Time,
    ) -> UncertainArray[Power]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Energy],
        other: UncertainArray[Torque]
        | QuantityArray[Torque]
        | Uncertain[Torque]
        | Torque,
    ) -> UncertainArray[AngularDisplacement]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Energy],
        other: UncertainArray[Voltage]
        | QuantityArray[Voltage]
        | Uncertain[Voltage]
        | Voltage,
    ) -> UncertainArray[Charge]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Energy],
        other: UncertainArray[VoltageSquared]
        | QuantityArray[VoltageSquared]
        | Uncertain[VoltageSquared]
        | VoltageSquared,
    ) -> UncertainArray[Capacitance]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Energy],
        other: UncertainArray[Volume]
        | QuantityArray[Volume]
        | Uncertain[Volume]
        | Volume,
    ) -> UncertainArray[EnergyDensity]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Energy],
        other: UncertainArray[VolumetricFlowRate]
        | QuantityArray[VolumetricFlowRate]
        | Uncertain[VolumetricFlowRate]
        | VolumetricFlowRate,
    ) -> UncertainArray[DynamicViscosity]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[EnergyDensity],
        other: UncertainArray[Density]
        | QuantityArray[Density]
        | Uncertain[Density]
        | Density,
    ) -> UncertainArray[SpecificEnergy]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[EnergyDensity],
        other: UncertainArray[DynamicViscosity]
        | QuantityArray[DynamicViscosity]
        | Uncertain[DynamicViscosity]
        | DynamicViscosity,
    ) -> UncertainArray[Frequency]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[EnergyDensity],
        other: UncertainArray[ElectricFieldStrength]
        | QuantityArray[ElectricFieldStrength]
        | Uncertain[ElectricFieldStrength]
        | ElectricFieldStrength,
    ) -> UncertainArray[SurfaceChargeDensity]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[EnergyDensity],
        other: UncertainArray[ElectricFieldStrengthSquared]
        | QuantityArray[ElectricFieldStrengthSquared]
        | Uncertain[ElectricFieldStrengthSquared]
        | ElectricFieldStrengthSquared,
    ) -> UncertainArray[Permittivity]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[EnergyDensity],
        other: UncertainArray[EnergyDensity]
        | QuantityArray[EnergyDensity]
        | UncertainArray[Pressure]
        | QuantityArray[Pressure]
        | Uncertain[EnergyDensity]
        | EnergyDensity
        | Uncertain[Pressure]
        | Pressure,
    ) -> UncertainArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[EnergyDensity],
        other: UncertainArray[Frequency]
        | QuantityArray[Frequency]
        | Uncertain[Frequency]
        | Frequency,
    ) -> UncertainArray[DynamicViscosity]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[EnergyDensity],
        other: UncertainArray[Impulse]
        | QuantityArray[Impulse]
        | UncertainArray[Momentum]
        | QuantityArray[Momentum]
        | Uncertain[Impulse]
        | Impulse
        | Uncertain[Momentum]
        | Momentum,
    ) -> UncertainArray[SurfaceActivity]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[EnergyDensity],
        other: UncertainArray[MagneticFieldStrength]
        | QuantityArray[MagneticFieldStrength]
        | Uncertain[MagneticFieldStrength]
        | MagneticFieldStrength,
    ) -> UncertainArray[MagneticFluxDensity]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[EnergyDensity],
        other: UncertainArray[MagneticFluxDensity]
        | QuantityArray[MagneticFluxDensity]
        | Uncertain[MagneticFluxDensity]
        | MagneticFluxDensity,
    ) -> UncertainArray[MagneticFieldStrength]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[EnergyDensity],
        other: UncertainArray[MolarConcentration]
        | QuantityArray[MolarConcentration]
        | Uncertain[MolarConcentration]
        | MolarConcentration,
    ) -> UncertainArray[MolarEnergy]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[EnergyDensity],
        other: UncertainArray[MolarEnergy]
        | QuantityArray[MolarEnergy]
        | Uncertain[MolarEnergy]
        | MolarEnergy,
    ) -> UncertainArray[MolarConcentration]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[EnergyDensity],
        other: UncertainArray[Permittivity]
        | QuantityArray[Permittivity]
        | Uncertain[Permittivity]
        | Permittivity,
    ) -> UncertainArray[ElectricFieldStrengthSquared]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[EnergyDensity],
        other: UncertainArray[Proportion]
        | QuantityArray[Proportion]
        | Uncertain[Proportion]
        | Proportion,
    ) -> UncertainArray[EnergyDensity]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[EnergyDensity],
        other: UncertainArray[SpecificEnergy]
        | QuantityArray[SpecificEnergy]
        | UncertainArray[VelocitySquared]
        | QuantityArray[VelocitySquared]
        | Uncertain[SpecificEnergy]
        | SpecificEnergy
        | Uncertain[VelocitySquared]
        | VelocitySquared,
    ) -> UncertainArray[Density]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[EnergyDensity],
        other: UncertainArray[SurfaceChargeDensity]
        | QuantityArray[SurfaceChargeDensity]
        | Uncertain[SurfaceChargeDensity]
        | SurfaceChargeDensity,
    ) -> UncertainArray[ElectricFieldStrength]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[EnergyDensity],
        other: UncertainArray[Voltage]
        | QuantityArray[Voltage]
        | Uncertain[Voltage]
        | Voltage,
    ) -> UncertainArray[VolumeChargeDensity]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[EnergyDensity],
        other: UncertainArray[VolumeChargeDensity]
        | QuantityArray[VolumeChargeDensity]
        | Uncertain[VolumeChargeDensity]
        | VolumeChargeDensity,
    ) -> UncertainArray[Voltage]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[EntitiesPerAmount],
        other: UncertainArray[EntitiesPerAmount]
        | QuantityArray[EntitiesPerAmount]
        | Uncertain[EntitiesPerAmount]
        | EntitiesPerAmount,
    ) -> UncertainArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[EntitiesPerAmount],
        other: UncertainArray[Proportion]
        | QuantityArray[Proportion]
        | Uncertain[Proportion]
        | Proportion,
    ) -> UncertainArray[EntitiesPerAmount]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Entropy],
        other: UncertainArray[AmountOfSubstance]
        | QuantityArray[AmountOfSubstance]
        | Uncertain[AmountOfSubstance]
        | AmountOfSubstance,
    ) -> UncertainArray[MolarEntropy]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Entropy],
        other: UncertainArray[Entropy]
        | QuantityArray[Entropy]
        | Uncertain[Entropy]
        | Entropy,
    ) -> UncertainArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Entropy],
        other: UncertainArray[Mass] | QuantityArray[Mass] | Uncertain[Mass] | Mass,
    ) -> UncertainArray[SpecificEntropy]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Entropy],
        other: UncertainArray[MolarEntropy]
        | QuantityArray[MolarEntropy]
        | Uncertain[MolarEntropy]
        | MolarEntropy,
    ) -> UncertainArray[AmountOfSubstance]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Entropy],
        other: UncertainArray[Proportion]
        | QuantityArray[Proportion]
        | Uncertain[Proportion]
        | Proportion,
    ) -> UncertainArray[Entropy]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Entropy],
        other: UncertainArray[SpecificEntropy]
        | QuantityArray[SpecificEntropy]
        | Uncertain[SpecificEntropy]
        | SpecificEntropy,
    ) -> UncertainArray[Mass]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[EquivalentDose],
        other: UncertainArray[EquivalentDose]
        | QuantityArray[EquivalentDose]
        | Uncertain[EquivalentDose]
        | EquivalentDose,
    ) -> UncertainArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[EquivalentDose],
        other: UncertainArray[EquivalentDoseRate]
        | QuantityArray[EquivalentDoseRate]
        | Uncertain[EquivalentDoseRate]
        | EquivalentDoseRate,
    ) -> UncertainArray[Time]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[EquivalentDose],
        other: UncertainArray[Proportion]
        | QuantityArray[Proportion]
        | Uncertain[Proportion]
        | Proportion,
    ) -> UncertainArray[EquivalentDose]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[EquivalentDose],
        other: UncertainArray[Time] | QuantityArray[Time] | Uncertain[Time] | Time,
    ) -> UncertainArray[EquivalentDoseRate]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[EquivalentDoseRate],
        other: UncertainArray[EquivalentDoseRate]
        | QuantityArray[EquivalentDoseRate]
        | Uncertain[EquivalentDoseRate]
        | EquivalentDoseRate,
    ) -> UncertainArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[EquivalentDoseRate],
        other: UncertainArray[Proportion]
        | QuantityArray[Proportion]
        | Uncertain[Proportion]
        | Proportion,
    ) -> UncertainArray[EquivalentDoseRate]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Exposure],
        other: UncertainArray[Exposure]
        | QuantityArray[Exposure]
        | Uncertain[Exposure]
        | Exposure,
    ) -> UncertainArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Exposure],
        other: UncertainArray[ExposureRate]
        | QuantityArray[ExposureRate]
        | Uncertain[ExposureRate]
        | ExposureRate,
    ) -> UncertainArray[Time]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Exposure],
        other: UncertainArray[Proportion]
        | QuantityArray[Proportion]
        | Uncertain[Proportion]
        | Proportion,
    ) -> UncertainArray[Exposure]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Exposure],
        other: UncertainArray[Time] | QuantityArray[Time] | Uncertain[Time] | Time,
    ) -> UncertainArray[ExposureRate]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[ExposureRate],
        other: UncertainArray[ExposureRate]
        | QuantityArray[ExposureRate]
        | Uncertain[ExposureRate]
        | ExposureRate,
    ) -> UncertainArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[ExposureRate],
        other: UncertainArray[Proportion]
        | QuantityArray[Proportion]
        | Uncertain[Proportion]
        | Proportion,
    ) -> UncertainArray[ExposureRate]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[FirstMomentOfMass],
        other: UncertainArray[FirstMomentOfMass]
        | QuantityArray[FirstMomentOfMass]
        | Uncertain[FirstMomentOfMass]
        | FirstMomentOfMass,
    ) -> UncertainArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[FirstMomentOfMass],
        other: UncertainArray[Force] | QuantityArray[Force] | Uncertain[Force] | Force,
    ) -> UncertainArray[TimeSquared]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[FirstMomentOfMass],
        other: UncertainArray[Impulse]
        | QuantityArray[Impulse]
        | UncertainArray[Momentum]
        | QuantityArray[Momentum]
        | Uncertain[Impulse]
        | Impulse
        | Uncertain[Momentum]
        | Momentum,
    ) -> UncertainArray[Time]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[FirstMomentOfMass],
        other: UncertainArray[Length]
        | QuantityArray[Length]
        | Uncertain[Length]
        | Length,
    ) -> UncertainArray[Mass]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[FirstMomentOfMass],
        other: UncertainArray[Mass] | QuantityArray[Mass] | Uncertain[Mass] | Mass,
    ) -> UncertainArray[Length]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[FirstMomentOfMass],
        other: UncertainArray[Proportion]
        | QuantityArray[Proportion]
        | Uncertain[Proportion]
        | Proportion,
    ) -> UncertainArray[FirstMomentOfMass]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[FirstMomentOfMass],
        other: UncertainArray[TimeSquared]
        | QuantityArray[TimeSquared]
        | Uncertain[TimeSquared]
        | TimeSquared,
    ) -> UncertainArray[Force]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Fluence],
        other: UncertainArray[Fluence]
        | QuantityArray[Fluence]
        | Uncertain[Fluence]
        | Fluence,
    ) -> UncertainArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Fluence],
        other: UncertainArray[HeatFlux]
        | QuantityArray[HeatFlux]
        | Uncertain[HeatFlux]
        | HeatFlux,
    ) -> UncertainArray[Time]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Fluence],
        other: UncertainArray[Proportion]
        | QuantityArray[Proportion]
        | Uncertain[Proportion]
        | Proportion,
    ) -> UncertainArray[Fluence]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Fluence],
        other: UncertainArray[Time] | QuantityArray[Time] | Uncertain[Time] | Time,
    ) -> UncertainArray[HeatFlux]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Force],
        other: UncertainArray[Acceleration]
        | QuantityArray[Acceleration]
        | Uncertain[Acceleration]
        | Acceleration,
    ) -> UncertainArray[Mass]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Force],
        other: UncertainArray[AngularVelocity]
        | QuantityArray[AngularVelocity]
        | Uncertain[AngularVelocity]
        | AngularVelocity,
    ) -> UncertainArray[Momentum]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Force],
        other: UncertainArray[Area] | QuantityArray[Area] | Uncertain[Area] | Area,
    ) -> UncertainArray[Pressure]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Force],
        other: UncertainArray[Charge]
        | QuantityArray[Charge]
        | Uncertain[Charge]
        | Charge,
    ) -> UncertainArray[ElectricFieldStrength]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Force],
        other: UncertainArray[CurrentSquared]
        | QuantityArray[CurrentSquared]
        | Uncertain[CurrentSquared]
        | CurrentSquared,
    ) -> UncertainArray[Permeability]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Force],
        other: UncertainArray[DynamicViscosity]
        | QuantityArray[DynamicViscosity]
        | Uncertain[DynamicViscosity]
        | DynamicViscosity,
    ) -> UncertainArray[KinematicViscosity]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Force],
        other: UncertainArray[ElectricFieldStrength]
        | QuantityArray[ElectricFieldStrength]
        | Uncertain[ElectricFieldStrength]
        | ElectricFieldStrength,
    ) -> UncertainArray[Charge]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Force],
        other: UncertainArray[EnergyDensity]
        | QuantityArray[EnergyDensity]
        | UncertainArray[Pressure]
        | QuantityArray[Pressure]
        | Uncertain[EnergyDensity]
        | EnergyDensity
        | Uncertain[Pressure]
        | Pressure,
    ) -> UncertainArray[Area]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Force],
        other: UncertainArray[Force] | QuantityArray[Force] | Uncertain[Force] | Force,
    ) -> UncertainArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Force],
        other: UncertainArray[Frequency]
        | QuantityArray[Frequency]
        | Uncertain[Frequency]
        | Frequency,
    ) -> UncertainArray[Impulse]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Force],
        other: UncertainArray[HeatCapacity]
        | QuantityArray[HeatCapacity]
        | Uncertain[HeatCapacity]
        | HeatCapacity,
    ) -> UncertainArray[TemperatureGradient]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Force],
        other: UncertainArray[Impulse]
        | QuantityArray[Impulse]
        | UncertainArray[Momentum]
        | QuantityArray[Momentum]
        | Uncertain[Impulse]
        | Impulse
        | Uncertain[Momentum]
        | Momentum,
    ) -> UncertainArray[Frequency]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Force],
        other: UncertainArray[KinematicViscosity]
        | QuantityArray[KinematicViscosity]
        | Uncertain[KinematicViscosity]
        | KinematicViscosity,
    ) -> UncertainArray[DynamicViscosity]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Force],
        other: UncertainArray[Length]
        | QuantityArray[Length]
        | Uncertain[Length]
        | Length,
    ) -> UncertainArray[SurfaceTension]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Force],
        other: UncertainArray[LinearChargeDensity]
        | QuantityArray[LinearChargeDensity]
        | Uncertain[LinearChargeDensity]
        | LinearChargeDensity,
    ) -> UncertainArray[Voltage]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Force],
        other: UncertainArray[MagneticFieldStrength]
        | QuantityArray[MagneticFieldStrength]
        | Uncertain[MagneticFieldStrength]
        | MagneticFieldStrength,
    ) -> UncertainArray[MagneticFlux]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Force],
        other: UncertainArray[MagneticFlux]
        | QuantityArray[MagneticFlux]
        | Uncertain[MagneticFlux]
        | MagneticFlux,
    ) -> UncertainArray[MagneticFieldStrength]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Force],
        other: UncertainArray[Mass] | QuantityArray[Mass] | Uncertain[Mass] | Mass,
    ) -> UncertainArray[Acceleration]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Force],
        other: UncertainArray[MassFlowRate]
        | QuantityArray[MassFlowRate]
        | Uncertain[MassFlowRate]
        | MassFlowRate,
    ) -> UncertainArray[Velocity]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Force],
        other: UncertainArray[Permeability]
        | QuantityArray[Permeability]
        | Uncertain[Permeability]
        | Permeability,
    ) -> UncertainArray[CurrentSquared]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Force],
        other: UncertainArray[Permittivity]
        | QuantityArray[Permittivity]
        | Uncertain[Permittivity]
        | Permittivity,
    ) -> UncertainArray[VoltageSquared]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Force],
        other: UncertainArray[Proportion]
        | QuantityArray[Proportion]
        | Uncertain[Proportion]
        | Proportion,
    ) -> UncertainArray[Force]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Force],
        other: UncertainArray[SurfaceTension]
        | QuantityArray[SurfaceTension]
        | Uncertain[SurfaceTension]
        | SurfaceTension,
    ) -> UncertainArray[Length]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Force],
        other: UncertainArray[TemperatureGradient]
        | QuantityArray[TemperatureGradient]
        | Uncertain[TemperatureGradient]
        | TemperatureGradient,
    ) -> UncertainArray[HeatCapacity]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Force],
        other: UncertainArray[Velocity]
        | QuantityArray[Velocity]
        | Uncertain[Velocity]
        | Velocity,
    ) -> UncertainArray[MassFlowRate]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Force],
        other: UncertainArray[Voltage]
        | QuantityArray[Voltage]
        | Uncertain[Voltage]
        | Voltage,
    ) -> UncertainArray[LinearChargeDensity]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Force],
        other: UncertainArray[VoltageSquared]
        | QuantityArray[VoltageSquared]
        | Uncertain[VoltageSquared]
        | VoltageSquared,
    ) -> UncertainArray[Permittivity]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Frequency],
        other: UncertainArray[ActivityConcentration]
        | QuantityArray[ActivityConcentration]
        | Uncertain[ActivityConcentration]
        | ActivityConcentration,
    ) -> UncertainArray[Volume]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Frequency],
        other: UncertainArray[Area] | QuantityArray[Area] | Uncertain[Area] | Area,
    ) -> UncertainArray[SurfaceActivity]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Frequency],
        other: UncertainArray[EntitiesPerAmount]
        | QuantityArray[EntitiesPerAmount]
        | Uncertain[EntitiesPerAmount]
        | EntitiesPerAmount,
    ) -> UncertainArray[MolarFlowRate]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Frequency],
        other: UncertainArray[Frequency]
        | QuantityArray[Frequency]
        | Uncertain[Frequency]
        | Frequency,
    ) -> UncertainArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Frequency],
        other: UncertainArray[HeatingRate]
        | QuantityArray[HeatingRate]
        | Uncertain[HeatingRate]
        | HeatingRate,
    ) -> UncertainArray[ReciprocalTemperature]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Frequency],
        other: UncertainArray[MagneticFluxDensity]
        | QuantityArray[MagneticFluxDensity]
        | Uncertain[MagneticFluxDensity]
        | MagneticFluxDensity,
    ) -> UncertainArray[SpecificCharge]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Frequency],
        other: UncertainArray[Mass] | QuantityArray[Mass] | Uncertain[Mass] | Mass,
    ) -> UncertainArray[SpecificActivity]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Frequency],
        other: UncertainArray[MolarFlowRate]
        | QuantityArray[MolarFlowRate]
        | Uncertain[MolarFlowRate]
        | MolarFlowRate,
    ) -> UncertainArray[EntitiesPerAmount]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Frequency],
        other: UncertainArray[Proportion]
        | QuantityArray[Proportion]
        | Uncertain[Proportion]
        | Proportion,
    ) -> UncertainArray[Frequency]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Frequency],
        other: UncertainArray[ReciprocalTemperature]
        | QuantityArray[ReciprocalTemperature]
        | Uncertain[ReciprocalTemperature]
        | ReciprocalTemperature,
    ) -> UncertainArray[HeatingRate]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Frequency],
        other: UncertainArray[SpecificActivity]
        | QuantityArray[SpecificActivity]
        | Uncertain[SpecificActivity]
        | SpecificActivity,
    ) -> UncertainArray[Mass]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Frequency],
        other: UncertainArray[SpecificCharge]
        | QuantityArray[SpecificCharge]
        | Uncertain[SpecificCharge]
        | SpecificCharge,
    ) -> UncertainArray[MagneticFluxDensity]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Frequency],
        other: UncertainArray[SurfaceActivity]
        | QuantityArray[SurfaceActivity]
        | Uncertain[SurfaceActivity]
        | SurfaceActivity,
    ) -> UncertainArray[Area]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Frequency],
        other: UncertainArray[Volume]
        | QuantityArray[Volume]
        | Uncertain[Volume]
        | Volume,
    ) -> UncertainArray[ActivityConcentration]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[HeatCapacity],
        other: UncertainArray[AmountOfSubstance]
        | QuantityArray[AmountOfSubstance]
        | Uncertain[AmountOfSubstance]
        | AmountOfSubstance,
    ) -> UncertainArray[MolarHeatCapacity]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[HeatCapacity],
        other: UncertainArray[Energy]
        | QuantityArray[Energy]
        | Uncertain[Energy]
        | Energy,
    ) -> UncertainArray[ReciprocalTemperature]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[HeatCapacity],
        other: UncertainArray[HeatCapacity]
        | QuantityArray[HeatCapacity]
        | Uncertain[HeatCapacity]
        | HeatCapacity,
    ) -> UncertainArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[HeatCapacity],
        other: UncertainArray[Mass] | QuantityArray[Mass] | Uncertain[Mass] | Mass,
    ) -> UncertainArray[SpecificHeatCapacity]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[HeatCapacity],
        other: UncertainArray[MolarHeatCapacity]
        | QuantityArray[MolarHeatCapacity]
        | Uncertain[MolarHeatCapacity]
        | MolarHeatCapacity,
    ) -> UncertainArray[AmountOfSubstance]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[HeatCapacity],
        other: UncertainArray[Proportion]
        | QuantityArray[Proportion]
        | Uncertain[Proportion]
        | Proportion,
    ) -> UncertainArray[HeatCapacity]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[HeatCapacity],
        other: UncertainArray[ReciprocalTemperature]
        | QuantityArray[ReciprocalTemperature]
        | Uncertain[ReciprocalTemperature]
        | ReciprocalTemperature,
    ) -> UncertainArray[Energy]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[HeatCapacity],
        other: UncertainArray[SpecificHeatCapacity]
        | QuantityArray[SpecificHeatCapacity]
        | Uncertain[SpecificHeatCapacity]
        | SpecificHeatCapacity,
    ) -> UncertainArray[Mass]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[HeatCapacity],
        other: UncertainArray[ThermalConductance]
        | QuantityArray[ThermalConductance]
        | Uncertain[ThermalConductance]
        | ThermalConductance,
    ) -> UncertainArray[Time]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[HeatCapacity],
        other: UncertainArray[Time] | QuantityArray[Time] | Uncertain[Time] | Time,
    ) -> UncertainArray[ThermalConductance]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[HeatFlux],
        other: UncertainArray[Acceleration]
        | QuantityArray[Acceleration]
        | Uncertain[Acceleration]
        | Acceleration,
    ) -> UncertainArray[DynamicViscosity]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[HeatFlux],
        other: UncertainArray[Conductance]
        | QuantityArray[Conductance]
        | Uncertain[Conductance]
        | Conductance,
    ) -> UncertainArray[ElectricFieldStrengthSquared]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[HeatFlux],
        other: UncertainArray[CurrentDensity]
        | QuantityArray[CurrentDensity]
        | Uncertain[CurrentDensity]
        | CurrentDensity,
    ) -> UncertainArray[Voltage]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[HeatFlux],
        other: UncertainArray[DynamicViscosity]
        | QuantityArray[DynamicViscosity]
        | Uncertain[DynamicViscosity]
        | DynamicViscosity,
    ) -> UncertainArray[Acceleration]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[HeatFlux],
        other: UncertainArray[ElectricFieldStrength]
        | QuantityArray[ElectricFieldStrength]
        | Uncertain[ElectricFieldStrength]
        | ElectricFieldStrength,
    ) -> UncertainArray[MagneticFieldStrength]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[HeatFlux],
        other: UncertainArray[ElectricFieldStrengthSquared]
        | QuantityArray[ElectricFieldStrengthSquared]
        | Uncertain[ElectricFieldStrengthSquared]
        | ElectricFieldStrengthSquared,
    ) -> UncertainArray[Conductance]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[HeatFlux],
        other: UncertainArray[Energy]
        | QuantityArray[Energy]
        | Uncertain[Energy]
        | Energy,
    ) -> UncertainArray[SurfaceActivity]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[HeatFlux],
        other: UncertainArray[EnergyDensity]
        | QuantityArray[EnergyDensity]
        | UncertainArray[Pressure]
        | QuantityArray[Pressure]
        | Uncertain[EnergyDensity]
        | EnergyDensity
        | Uncertain[Pressure]
        | Pressure,
    ) -> UncertainArray[Velocity]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[HeatFlux],
        other: UncertainArray[Frequency]
        | QuantityArray[Frequency]
        | Uncertain[Frequency]
        | Frequency,
    ) -> UncertainArray[SurfaceTension]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[HeatFlux],
        other: UncertainArray[HeatFlux]
        | QuantityArray[HeatFlux]
        | Uncertain[HeatFlux]
        | HeatFlux,
    ) -> UncertainArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[HeatFlux],
        other: UncertainArray[MagneticFieldStrength]
        | QuantityArray[MagneticFieldStrength]
        | Uncertain[MagneticFieldStrength]
        | MagneticFieldStrength,
    ) -> UncertainArray[ElectricFieldStrength]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[HeatFlux],
        other: UncertainArray[Proportion]
        | QuantityArray[Proportion]
        | Uncertain[Proportion]
        | Proportion,
    ) -> UncertainArray[HeatFlux]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[HeatFlux],
        other: UncertainArray[SurfaceActivity]
        | QuantityArray[SurfaceActivity]
        | Uncertain[SurfaceActivity]
        | SurfaceActivity,
    ) -> UncertainArray[Energy]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[HeatFlux],
        other: UncertainArray[SurfaceTension]
        | QuantityArray[SurfaceTension]
        | Uncertain[SurfaceTension]
        | SurfaceTension,
    ) -> UncertainArray[Frequency]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[HeatFlux],
        other: UncertainArray[TemperatureGradient]
        | QuantityArray[TemperatureGradient]
        | Uncertain[TemperatureGradient]
        | TemperatureGradient,
    ) -> UncertainArray[ThermalConductivity]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[HeatFlux],
        other: UncertainArray[ThermalConductivity]
        | QuantityArray[ThermalConductivity]
        | Uncertain[ThermalConductivity]
        | ThermalConductivity,
    ) -> UncertainArray[TemperatureGradient]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[HeatFlux],
        other: UncertainArray[Voltage]
        | QuantityArray[Voltage]
        | Uncertain[Voltage]
        | Voltage,
    ) -> UncertainArray[CurrentDensity]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[HeatingRate],
        other: UncertainArray[Frequency]
        | QuantityArray[Frequency]
        | Uncertain[Frequency]
        | Frequency,
    ) -> UncertainArray[TemperatureDelta]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[HeatingRate],
        other: UncertainArray[HeatingRate]
        | QuantityArray[HeatingRate]
        | Uncertain[HeatingRate]
        | HeatingRate,
    ) -> UncertainArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[HeatingRate],
        other: UncertainArray[Proportion]
        | QuantityArray[Proportion]
        | Uncertain[Proportion]
        | Proportion,
    ) -> UncertainArray[HeatingRate]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[HeatingRate],
        other: UncertainArray[TemperatureDelta]
        | QuantityArray[TemperatureDelta]
        | Uncertain[TemperatureDelta]
        | TemperatureDelta,
    ) -> UncertainArray[Frequency]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[HeatingRate],
        other: UncertainArray[TemperatureGradient]
        | QuantityArray[TemperatureGradient]
        | Uncertain[TemperatureGradient]
        | TemperatureGradient,
    ) -> UncertainArray[Velocity]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[HeatingRate],
        other: UncertainArray[Velocity]
        | QuantityArray[Velocity]
        | Uncertain[Velocity]
        | Velocity,
    ) -> UncertainArray[TemperatureGradient]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Illuminance],
        other: UncertainArray[Frequency]
        | QuantityArray[Frequency]
        | Uncertain[Frequency]
        | Frequency,
    ) -> UncertainArray[LuminousExposure]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Illuminance],
        other: UncertainArray[HeatFlux]
        | QuantityArray[HeatFlux]
        | Uncertain[HeatFlux]
        | HeatFlux,
    ) -> UncertainArray[LuminousEfficacy]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Illuminance],
        other: UncertainArray[Illuminance]
        | QuantityArray[Illuminance]
        | Uncertain[Illuminance]
        | Illuminance,
    ) -> UncertainArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Illuminance],
        other: UncertainArray[Luminance]
        | QuantityArray[Luminance]
        | Uncertain[Luminance]
        | Luminance,
    ) -> UncertainArray[SolidAngle]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Illuminance],
        other: UncertainArray[LuminousEfficacy]
        | QuantityArray[LuminousEfficacy]
        | Uncertain[LuminousEfficacy]
        | LuminousEfficacy,
    ) -> UncertainArray[HeatFlux]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Illuminance],
        other: UncertainArray[LuminousEnergy]
        | QuantityArray[LuminousEnergy]
        | Uncertain[LuminousEnergy]
        | LuminousEnergy,
    ) -> UncertainArray[SurfaceActivity]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Illuminance],
        other: UncertainArray[LuminousExposure]
        | QuantityArray[LuminousExposure]
        | Uncertain[LuminousExposure]
        | LuminousExposure,
    ) -> UncertainArray[Frequency]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Illuminance],
        other: UncertainArray[Proportion]
        | QuantityArray[Proportion]
        | Uncertain[Proportion]
        | Proportion,
    ) -> UncertainArray[Illuminance]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Illuminance],
        other: UncertainArray[SolidAngle]
        | QuantityArray[SolidAngle]
        | Uncertain[SolidAngle]
        | SolidAngle,
    ) -> UncertainArray[Luminance]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Illuminance],
        other: UncertainArray[SurfaceActivity]
        | QuantityArray[SurfaceActivity]
        | Uncertain[SurfaceActivity]
        | SurfaceActivity,
    ) -> UncertainArray[LuminousEnergy]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Impedance],
        other: UncertainArray[Impedance]
        | QuantityArray[Impedance]
        | Uncertain[Impedance]
        | Impedance,
    ) -> UncertainArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Impedance],
        other: UncertainArray[Proportion]
        | QuantityArray[Proportion]
        | Uncertain[Proportion]
        | Proportion,
    ) -> UncertainArray[Impedance]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Impulse],
        other: UncertainArray[Area] | QuantityArray[Area] | Uncertain[Area] | Area,
    ) -> UncertainArray[DynamicViscosity]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Impulse],
        other: UncertainArray[DynamicViscosity]
        | QuantityArray[DynamicViscosity]
        | Uncertain[DynamicViscosity]
        | DynamicViscosity,
    ) -> UncertainArray[Area]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Impulse],
        other: UncertainArray[FirstMomentOfMass]
        | QuantityArray[FirstMomentOfMass]
        | Uncertain[FirstMomentOfMass]
        | FirstMomentOfMass,
    ) -> UncertainArray[Frequency]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Impulse],
        other: UncertainArray[Force] | QuantityArray[Force] | Uncertain[Force] | Force,
    ) -> UncertainArray[Time]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Impulse],
        other: UncertainArray[Frequency]
        | QuantityArray[Frequency]
        | Uncertain[Frequency]
        | Frequency,
    ) -> UncertainArray[FirstMomentOfMass]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Impulse],
        other: UncertainArray[Impulse]
        | QuantityArray[Impulse]
        | UncertainArray[Momentum]
        | QuantityArray[Momentum]
        | Uncertain[Impulse]
        | Impulse
        | Uncertain[Momentum]
        | Momentum,
    ) -> UncertainArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Impulse],
        other: UncertainArray[Length]
        | QuantityArray[Length]
        | Uncertain[Length]
        | Length,
    ) -> UncertainArray[MassFlowRate]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Impulse],
        other: UncertainArray[LinearChargeDensity]
        | QuantityArray[LinearChargeDensity]
        | Uncertain[LinearChargeDensity]
        | LinearChargeDensity,
    ) -> UncertainArray[MagneticFlux]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Impulse],
        other: UncertainArray[MagneticFlux]
        | QuantityArray[MagneticFlux]
        | Uncertain[MagneticFlux]
        | MagneticFlux,
    ) -> UncertainArray[LinearChargeDensity]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Impulse],
        other: UncertainArray[Mass] | QuantityArray[Mass] | Uncertain[Mass] | Mass,
    ) -> UncertainArray[Velocity]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Impulse],
        other: UncertainArray[MassFlowRate]
        | QuantityArray[MassFlowRate]
        | Uncertain[MassFlowRate]
        | MassFlowRate,
    ) -> UncertainArray[Length]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Impulse],
        other: UncertainArray[Proportion]
        | QuantityArray[Proportion]
        | Uncertain[Proportion]
        | Proportion,
    ) -> UncertainArray[Impulse]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Impulse],
        other: UncertainArray[Time] | QuantityArray[Time] | Uncertain[Time] | Time,
    ) -> UncertainArray[Force]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Impulse],
        other: UncertainArray[Velocity]
        | QuantityArray[Velocity]
        | Uncertain[Velocity]
        | Velocity,
    ) -> UncertainArray[Mass]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Inductance],
        other: UncertainArray[Inductance]
        | QuantityArray[Inductance]
        | Uncertain[Inductance]
        | Inductance,
    ) -> UncertainArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Inductance],
        other: UncertainArray[Length]
        | QuantityArray[Length]
        | Uncertain[Length]
        | Length,
    ) -> UncertainArray[Permeability]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Inductance],
        other: UncertainArray[Permeability]
        | QuantityArray[Permeability]
        | Uncertain[Permeability]
        | Permeability,
    ) -> UncertainArray[Length]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Inductance],
        other: UncertainArray[Proportion]
        | QuantityArray[Proportion]
        | Uncertain[Proportion]
        | Proportion,
    ) -> UncertainArray[Inductance]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Inductance],
        other: UncertainArray[Resistance]
        | QuantityArray[Resistance]
        | Uncertain[Resistance]
        | Resistance,
    ) -> UncertainArray[Time]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Inductance],
        other: UncertainArray[Time] | QuantityArray[Time] | Uncertain[Time] | Time,
    ) -> UncertainArray[Resistance]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Jerk],
        other: UncertainArray[Acceleration]
        | QuantityArray[Acceleration]
        | Uncertain[Acceleration]
        | Acceleration,
    ) -> UncertainArray[Frequency]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Jerk],
        other: UncertainArray[AngularJerk]
        | QuantityArray[AngularJerk]
        | Uncertain[AngularJerk]
        | AngularJerk,
    ) -> UncertainArray[Length]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Jerk],
        other: UncertainArray[ElectricFieldStrength]
        | QuantityArray[ElectricFieldStrength]
        | Uncertain[ElectricFieldStrength]
        | ElectricFieldStrength,
    ) -> UncertainArray[SpecificCurrent]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Jerk],
        other: UncertainArray[Force] | QuantityArray[Force] | Uncertain[Force] | Force,
    ) -> UncertainArray[SpecificActivity]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Jerk],
        other: UncertainArray[Frequency]
        | QuantityArray[Frequency]
        | Uncertain[Frequency]
        | Frequency,
    ) -> UncertainArray[Acceleration]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Jerk],
        other: UncertainArray[Jerk] | QuantityArray[Jerk] | Uncertain[Jerk] | Jerk,
    ) -> UncertainArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Jerk],
        other: UncertainArray[Proportion]
        | QuantityArray[Proportion]
        | Uncertain[Proportion]
        | Proportion,
    ) -> UncertainArray[Jerk]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Jerk],
        other: UncertainArray[Snap] | QuantityArray[Snap] | Uncertain[Snap] | Snap,
    ) -> UncertainArray[Time]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Jerk],
        other: UncertainArray[SpecificActivity]
        | QuantityArray[SpecificActivity]
        | Uncertain[SpecificActivity]
        | SpecificActivity,
    ) -> UncertainArray[Force]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Jerk],
        other: UncertainArray[SpecificCurrent]
        | QuantityArray[SpecificCurrent]
        | Uncertain[SpecificCurrent]
        | SpecificCurrent,
    ) -> UncertainArray[ElectricFieldStrength]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Jerk],
        other: UncertainArray[Time] | QuantityArray[Time] | Uncertain[Time] | Time,
    ) -> UncertainArray[Snap]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[KinematicViscosity],
        other: UncertainArray[Area] | QuantityArray[Area] | Uncertain[Area] | Area,
    ) -> UncertainArray[Frequency]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[KinematicViscosity],
        other: UncertainArray[Frequency]
        | QuantityArray[Frequency]
        | Uncertain[Frequency]
        | Frequency,
    ) -> UncertainArray[Area]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[KinematicViscosity],
        other: UncertainArray[KinematicViscosity]
        | QuantityArray[KinematicViscosity]
        | Uncertain[KinematicViscosity]
        | KinematicViscosity,
    ) -> UncertainArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[KinematicViscosity],
        other: UncertainArray[Length]
        | QuantityArray[Length]
        | Uncertain[Length]
        | Length,
    ) -> UncertainArray[Velocity]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[KinematicViscosity],
        other: UncertainArray[MagneticFlux]
        | QuantityArray[MagneticFlux]
        | Uncertain[MagneticFlux]
        | MagneticFlux,
    ) -> UncertainArray[SpecificCharge]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[KinematicViscosity],
        other: UncertainArray[Proportion]
        | QuantityArray[Proportion]
        | Uncertain[Proportion]
        | Proportion,
    ) -> UncertainArray[KinematicViscosity]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[KinematicViscosity],
        other: UncertainArray[SpecificCharge]
        | QuantityArray[SpecificCharge]
        | Uncertain[SpecificCharge]
        | SpecificCharge,
    ) -> UncertainArray[MagneticFlux]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[KinematicViscosity],
        other: UncertainArray[SpecificEnergy]
        | QuantityArray[SpecificEnergy]
        | UncertainArray[VelocitySquared]
        | QuantityArray[VelocitySquared]
        | Uncertain[SpecificEnergy]
        | SpecificEnergy
        | Uncertain[VelocitySquared]
        | VelocitySquared,
    ) -> UncertainArray[Time]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[KinematicViscosity],
        other: UncertainArray[SpecificPower]
        | QuantityArray[SpecificPower]
        | Uncertain[SpecificPower]
        | SpecificPower,
    ) -> UncertainArray[TimeSquared]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[KinematicViscosity],
        other: UncertainArray[TimeSquared]
        | QuantityArray[TimeSquared]
        | Uncertain[TimeSquared]
        | TimeSquared,
    ) -> UncertainArray[SpecificPower]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[KinematicViscosity],
        other: UncertainArray[Velocity]
        | QuantityArray[Velocity]
        | Uncertain[Velocity]
        | Velocity,
    ) -> UncertainArray[Length]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Length],
        other: UncertainArray[Acceleration]
        | QuantityArray[Acceleration]
        | Uncertain[Acceleration]
        | Acceleration,
    ) -> UncertainArray[TimeSquared]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Length],
        other: UncertainArray[AngularDisplacement]
        | QuantityArray[AngularDisplacement]
        | UncertainArray[Proportion]
        | QuantityArray[Proportion]
        | Uncertain[AngularDisplacement]
        | AngularDisplacement
        | Uncertain[Proportion]
        | Proportion,
    ) -> UncertainArray[Length]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Length],
        other: UncertainArray[Conductance]
        | QuantityArray[Conductance]
        | Uncertain[Conductance]
        | Conductance,
    ) -> UncertainArray[ElectricalResistivity]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Length],
        other: UncertainArray[ElectricalResistivity]
        | QuantityArray[ElectricalResistivity]
        | Uncertain[ElectricalResistivity]
        | ElectricalResistivity,
    ) -> UncertainArray[Conductance]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Length],
        other: UncertainArray[Jerk] | QuantityArray[Jerk] | Uncertain[Jerk] | Jerk,
    ) -> UncertainArray[TimeCubed]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Length],
        other: UncertainArray[Length]
        | QuantityArray[Length]
        | Uncertain[Length]
        | Length,
    ) -> UncertainArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Length],
        other: UncertainArray[LengthTemperature]
        | QuantityArray[LengthTemperature]
        | Uncertain[LengthTemperature]
        | LengthTemperature,
    ) -> UncertainArray[ReciprocalTemperature]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Length],
        other: UncertainArray[ReciprocalTemperature]
        | QuantityArray[ReciprocalTemperature]
        | Uncertain[ReciprocalTemperature]
        | ReciprocalTemperature,
    ) -> UncertainArray[LengthTemperature]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Length],
        other: UncertainArray[Snap] | QuantityArray[Snap] | Uncertain[Snap] | Snap,
    ) -> UncertainArray[TimeFourthPower]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Length],
        other: UncertainArray[Time] | QuantityArray[Time] | Uncertain[Time] | Time,
    ) -> UncertainArray[Velocity]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Length],
        other: UncertainArray[TimeCubed]
        | QuantityArray[TimeCubed]
        | Uncertain[TimeCubed]
        | TimeCubed,
    ) -> UncertainArray[Jerk]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Length],
        other: UncertainArray[TimeFourthPower]
        | QuantityArray[TimeFourthPower]
        | Uncertain[TimeFourthPower]
        | TimeFourthPower,
    ) -> UncertainArray[Snap]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Length],
        other: UncertainArray[TimeSquared]
        | QuantityArray[TimeSquared]
        | Uncertain[TimeSquared]
        | TimeSquared,
    ) -> UncertainArray[Acceleration]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Length],
        other: UncertainArray[Velocity]
        | QuantityArray[Velocity]
        | Uncertain[Velocity]
        | Velocity,
    ) -> UncertainArray[Time]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[LengthTemperature],
        other: UncertainArray[Area] | QuantityArray[Area] | Uncertain[Area] | Area,
    ) -> UncertainArray[TemperatureGradient]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[LengthTemperature],
        other: UncertainArray[Length]
        | QuantityArray[Length]
        | Uncertain[Length]
        | Length,
    ) -> UncertainArray[TemperatureDelta]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[LengthTemperature],
        other: UncertainArray[LengthTemperature]
        | QuantityArray[LengthTemperature]
        | Uncertain[LengthTemperature]
        | LengthTemperature,
    ) -> UncertainArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[LengthTemperature],
        other: UncertainArray[Proportion]
        | QuantityArray[Proportion]
        | Uncertain[Proportion]
        | Proportion,
    ) -> UncertainArray[LengthTemperature]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[LengthTemperature],
        other: UncertainArray[TemperatureDelta]
        | QuantityArray[TemperatureDelta]
        | Uncertain[TemperatureDelta]
        | TemperatureDelta,
    ) -> UncertainArray[Length]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[LengthTemperature],
        other: UncertainArray[TemperatureGradient]
        | QuantityArray[TemperatureGradient]
        | Uncertain[TemperatureGradient]
        | TemperatureGradient,
    ) -> UncertainArray[Area]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[LinearChargeDensity],
        other: UncertainArray[Area] | QuantityArray[Area] | Uncertain[Area] | Area,
    ) -> UncertainArray[VolumeChargeDensity]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[LinearChargeDensity],
        other: UncertainArray[Capacitance]
        | QuantityArray[Capacitance]
        | Uncertain[Capacitance]
        | Capacitance,
    ) -> UncertainArray[ElectricFieldStrength]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[LinearChargeDensity],
        other: UncertainArray[ElectricFieldStrength]
        | QuantityArray[ElectricFieldStrength]
        | Uncertain[ElectricFieldStrength]
        | ElectricFieldStrength,
    ) -> UncertainArray[Capacitance]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[LinearChargeDensity],
        other: UncertainArray[ElectricalConductivity]
        | QuantityArray[ElectricalConductivity]
        | Uncertain[ElectricalConductivity]
        | ElectricalConductivity,
    ) -> UncertainArray[MagneticFlux]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[LinearChargeDensity],
        other: UncertainArray[Length]
        | QuantityArray[Length]
        | Uncertain[Length]
        | Length,
    ) -> UncertainArray[SurfaceChargeDensity]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[LinearChargeDensity],
        other: UncertainArray[LinearChargeDensity]
        | QuantityArray[LinearChargeDensity]
        | Uncertain[LinearChargeDensity]
        | LinearChargeDensity,
    ) -> UncertainArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[LinearChargeDensity],
        other: UncertainArray[MagneticFieldStrength]
        | QuantityArray[MagneticFieldStrength]
        | Uncertain[MagneticFieldStrength]
        | MagneticFieldStrength,
    ) -> UncertainArray[Time]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[LinearChargeDensity],
        other: UncertainArray[MagneticFlux]
        | QuantityArray[MagneticFlux]
        | Uncertain[MagneticFlux]
        | MagneticFlux,
    ) -> UncertainArray[ElectricalConductivity]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[LinearChargeDensity],
        other: UncertainArray[Permittivity]
        | QuantityArray[Permittivity]
        | Uncertain[Permittivity]
        | Permittivity,
    ) -> UncertainArray[Voltage]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[LinearChargeDensity],
        other: UncertainArray[Proportion]
        | QuantityArray[Proportion]
        | Uncertain[Proportion]
        | Proportion,
    ) -> UncertainArray[LinearChargeDensity]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[LinearChargeDensity],
        other: UncertainArray[SurfaceChargeDensity]
        | QuantityArray[SurfaceChargeDensity]
        | Uncertain[SurfaceChargeDensity]
        | SurfaceChargeDensity,
    ) -> UncertainArray[Length]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[LinearChargeDensity],
        other: UncertainArray[Time] | QuantityArray[Time] | Uncertain[Time] | Time,
    ) -> UncertainArray[MagneticFieldStrength]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[LinearChargeDensity],
        other: UncertainArray[Voltage]
        | QuantityArray[Voltage]
        | Uncertain[Voltage]
        | Voltage,
    ) -> UncertainArray[Permittivity]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[LinearChargeDensity],
        other: UncertainArray[VolumeChargeDensity]
        | QuantityArray[VolumeChargeDensity]
        | Uncertain[VolumeChargeDensity]
        | VolumeChargeDensity,
    ) -> UncertainArray[Area]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Luminance],
        other: UncertainArray[Luminance]
        | QuantityArray[Luminance]
        | Uncertain[Luminance]
        | Luminance,
    ) -> UncertainArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Luminance],
        other: UncertainArray[Proportion]
        | QuantityArray[Proportion]
        | Uncertain[Proportion]
        | Proportion,
    ) -> UncertainArray[Luminance]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[LuminousEfficacy],
        other: UncertainArray[LuminousEfficacy]
        | QuantityArray[LuminousEfficacy]
        | Uncertain[LuminousEfficacy]
        | LuminousEfficacy,
    ) -> UncertainArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[LuminousEfficacy],
        other: UncertainArray[Proportion]
        | QuantityArray[Proportion]
        | Uncertain[Proportion]
        | Proportion,
    ) -> UncertainArray[LuminousEfficacy]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[LuminousEnergy],
        other: UncertainArray[Area] | QuantityArray[Area] | Uncertain[Area] | Area,
    ) -> UncertainArray[LuminousExposure]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[LuminousEnergy],
        other: UncertainArray[Energy]
        | QuantityArray[Energy]
        | Uncertain[Energy]
        | Energy,
    ) -> UncertainArray[LuminousEfficacy]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[LuminousEnergy],
        other: UncertainArray[LuminousEfficacy]
        | QuantityArray[LuminousEfficacy]
        | Uncertain[LuminousEfficacy]
        | LuminousEfficacy,
    ) -> UncertainArray[Energy]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[LuminousEnergy],
        other: UncertainArray[LuminousEnergy]
        | QuantityArray[LuminousEnergy]
        | Uncertain[LuminousEnergy]
        | LuminousEnergy,
    ) -> UncertainArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[LuminousEnergy],
        other: UncertainArray[LuminousExposure]
        | QuantityArray[LuminousExposure]
        | Uncertain[LuminousExposure]
        | LuminousExposure,
    ) -> UncertainArray[Area]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[LuminousEnergy],
        other: UncertainArray[LuminousFlux]
        | QuantityArray[LuminousFlux]
        | Uncertain[LuminousFlux]
        | LuminousFlux,
    ) -> UncertainArray[Time]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[LuminousEnergy],
        other: UncertainArray[Proportion]
        | QuantityArray[Proportion]
        | Uncertain[Proportion]
        | Proportion,
    ) -> UncertainArray[LuminousEnergy]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[LuminousEnergy],
        other: UncertainArray[Time] | QuantityArray[Time] | Uncertain[Time] | Time,
    ) -> UncertainArray[LuminousFlux]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[LuminousExposure],
        other: UncertainArray[Illuminance]
        | QuantityArray[Illuminance]
        | Uncertain[Illuminance]
        | Illuminance,
    ) -> UncertainArray[Time]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[LuminousExposure],
        other: UncertainArray[LuminousEfficacy]
        | QuantityArray[LuminousEfficacy]
        | Uncertain[LuminousEfficacy]
        | LuminousEfficacy,
    ) -> UncertainArray[SurfaceTension]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[LuminousExposure],
        other: UncertainArray[LuminousExposure]
        | QuantityArray[LuminousExposure]
        | Uncertain[LuminousExposure]
        | LuminousExposure,
    ) -> UncertainArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[LuminousExposure],
        other: UncertainArray[Proportion]
        | QuantityArray[Proportion]
        | Uncertain[Proportion]
        | Proportion,
    ) -> UncertainArray[LuminousExposure]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[LuminousExposure],
        other: UncertainArray[SurfaceTension]
        | QuantityArray[SurfaceTension]
        | Uncertain[SurfaceTension]
        | SurfaceTension,
    ) -> UncertainArray[LuminousEfficacy]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[LuminousExposure],
        other: UncertainArray[Time] | QuantityArray[Time] | Uncertain[Time] | Time,
    ) -> UncertainArray[Illuminance]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[LuminousFlux],
        other: UncertainArray[Area] | QuantityArray[Area] | Uncertain[Area] | Area,
    ) -> UncertainArray[Illuminance]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[LuminousFlux],
        other: UncertainArray[Frequency]
        | QuantityArray[Frequency]
        | Uncertain[Frequency]
        | Frequency,
    ) -> UncertainArray[LuminousEnergy]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[LuminousFlux],
        other: UncertainArray[Illuminance]
        | QuantityArray[Illuminance]
        | Uncertain[Illuminance]
        | Illuminance,
    ) -> UncertainArray[Area]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[LuminousFlux],
        other: UncertainArray[KinematicViscosity]
        | QuantityArray[KinematicViscosity]
        | Uncertain[KinematicViscosity]
        | KinematicViscosity,
    ) -> UncertainArray[LuminousExposure]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[LuminousFlux],
        other: UncertainArray[LuminousEfficacy]
        | QuantityArray[LuminousEfficacy]
        | Uncertain[LuminousEfficacy]
        | LuminousEfficacy,
    ) -> UncertainArray[Power]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[LuminousFlux],
        other: UncertainArray[LuminousEnergy]
        | QuantityArray[LuminousEnergy]
        | Uncertain[LuminousEnergy]
        | LuminousEnergy,
    ) -> UncertainArray[Frequency]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[LuminousFlux],
        other: UncertainArray[LuminousExposure]
        | QuantityArray[LuminousExposure]
        | Uncertain[LuminousExposure]
        | LuminousExposure,
    ) -> UncertainArray[KinematicViscosity]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[LuminousFlux],
        other: UncertainArray[LuminousFlux]
        | QuantityArray[LuminousFlux]
        | Uncertain[LuminousFlux]
        | LuminousFlux,
    ) -> UncertainArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[LuminousFlux],
        other: UncertainArray[LuminousIntensity]
        | QuantityArray[LuminousIntensity]
        | Uncertain[LuminousIntensity]
        | LuminousIntensity,
    ) -> UncertainArray[SolidAngle]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[LuminousFlux],
        other: UncertainArray[Power] | QuantityArray[Power] | Uncertain[Power] | Power,
    ) -> UncertainArray[LuminousEfficacy]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[LuminousFlux],
        other: UncertainArray[Proportion]
        | QuantityArray[Proportion]
        | Uncertain[Proportion]
        | Proportion,
    ) -> UncertainArray[LuminousFlux]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[LuminousFlux],
        other: UncertainArray[SolidAngle]
        | QuantityArray[SolidAngle]
        | Uncertain[SolidAngle]
        | SolidAngle,
    ) -> UncertainArray[LuminousIntensity]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[LuminousIntensity],
        other: UncertainArray[Area] | QuantityArray[Area] | Uncertain[Area] | Area,
    ) -> UncertainArray[Luminance]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[LuminousIntensity],
        other: UncertainArray[Luminance]
        | QuantityArray[Luminance]
        | Uncertain[Luminance]
        | Luminance,
    ) -> UncertainArray[Area]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[LuminousIntensity],
        other: UncertainArray[LuminousIntensity]
        | QuantityArray[LuminousIntensity]
        | Uncertain[LuminousIntensity]
        | LuminousIntensity,
    ) -> UncertainArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[LuminousIntensity],
        other: UncertainArray[Proportion]
        | QuantityArray[Proportion]
        | Uncertain[Proportion]
        | Proportion,
    ) -> UncertainArray[LuminousIntensity]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[MagneticFieldStrength],
        other: UncertainArray[Conductance]
        | QuantityArray[Conductance]
        | Uncertain[Conductance]
        | Conductance,
    ) -> UncertainArray[ElectricFieldStrength]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[MagneticFieldStrength],
        other: UncertainArray[CurrentDensity]
        | QuantityArray[CurrentDensity]
        | Uncertain[CurrentDensity]
        | CurrentDensity,
    ) -> UncertainArray[Length]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[MagneticFieldStrength],
        other: UncertainArray[DynamicViscosity]
        | QuantityArray[DynamicViscosity]
        | Uncertain[DynamicViscosity]
        | DynamicViscosity,
    ) -> UncertainArray[SpecificCharge]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[MagneticFieldStrength],
        other: UncertainArray[ElectricFieldStrength]
        | QuantityArray[ElectricFieldStrength]
        | Uncertain[ElectricFieldStrength]
        | ElectricFieldStrength,
    ) -> UncertainArray[Conductance]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[MagneticFieldStrength],
        other: UncertainArray[ElectricalConductivity]
        | QuantityArray[ElectricalConductivity]
        | Uncertain[ElectricalConductivity]
        | ElectricalConductivity,
    ) -> UncertainArray[Voltage]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[MagneticFieldStrength],
        other: UncertainArray[Frequency]
        | QuantityArray[Frequency]
        | Uncertain[Frequency]
        | Frequency,
    ) -> UncertainArray[LinearChargeDensity]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[MagneticFieldStrength],
        other: UncertainArray[KinematicViscosity]
        | QuantityArray[KinematicViscosity]
        | Uncertain[KinematicViscosity]
        | KinematicViscosity,
    ) -> UncertainArray[VolumeChargeDensity]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[MagneticFieldStrength],
        other: UncertainArray[Length]
        | QuantityArray[Length]
        | Uncertain[Length]
        | Length,
    ) -> UncertainArray[CurrentDensity]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[MagneticFieldStrength],
        other: UncertainArray[LinearChargeDensity]
        | QuantityArray[LinearChargeDensity]
        | Uncertain[LinearChargeDensity]
        | LinearChargeDensity,
    ) -> UncertainArray[Frequency]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[MagneticFieldStrength],
        other: UncertainArray[MagneticFieldStrength]
        | QuantityArray[MagneticFieldStrength]
        | Uncertain[MagneticFieldStrength]
        | MagneticFieldStrength,
    ) -> UncertainArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[MagneticFieldStrength],
        other: UncertainArray[Proportion]
        | QuantityArray[Proportion]
        | Uncertain[Proportion]
        | Proportion,
    ) -> UncertainArray[MagneticFieldStrength]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[MagneticFieldStrength],
        other: UncertainArray[SpecificCharge]
        | QuantityArray[SpecificCharge]
        | Uncertain[SpecificCharge]
        | SpecificCharge,
    ) -> UncertainArray[DynamicViscosity]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[MagneticFieldStrength],
        other: UncertainArray[SurfaceChargeDensity]
        | QuantityArray[SurfaceChargeDensity]
        | Uncertain[SurfaceChargeDensity]
        | SurfaceChargeDensity,
    ) -> UncertainArray[Velocity]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[MagneticFieldStrength],
        other: UncertainArray[Velocity]
        | QuantityArray[Velocity]
        | Uncertain[Velocity]
        | Velocity,
    ) -> UncertainArray[SurfaceChargeDensity]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[MagneticFieldStrength],
        other: UncertainArray[Voltage]
        | QuantityArray[Voltage]
        | Uncertain[Voltage]
        | Voltage,
    ) -> UncertainArray[ElectricalConductivity]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[MagneticFieldStrength],
        other: UncertainArray[VolumeChargeDensity]
        | QuantityArray[VolumeChargeDensity]
        | Uncertain[VolumeChargeDensity]
        | VolumeChargeDensity,
    ) -> UncertainArray[KinematicViscosity]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[MagneticFlux],
        other: UncertainArray[Area] | QuantityArray[Area] | Uncertain[Area] | Area,
    ) -> UncertainArray[MagneticFluxDensity]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[MagneticFlux],
        other: UncertainArray[Charge]
        | QuantityArray[Charge]
        | Uncertain[Charge]
        | Charge,
    ) -> UncertainArray[Resistance]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[MagneticFlux],
        other: UncertainArray[Current]
        | QuantityArray[Current]
        | Uncertain[Current]
        | Current,
    ) -> UncertainArray[Inductance]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[MagneticFlux],
        other: UncertainArray[ElectricalResistivity]
        | QuantityArray[ElectricalResistivity]
        | Uncertain[ElectricalResistivity]
        | ElectricalResistivity,
    ) -> UncertainArray[LinearChargeDensity]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[MagneticFlux],
        other: UncertainArray[Inductance]
        | QuantityArray[Inductance]
        | Uncertain[Inductance]
        | Inductance,
    ) -> UncertainArray[Current]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[MagneticFlux],
        other: UncertainArray[LinearChargeDensity]
        | QuantityArray[LinearChargeDensity]
        | Uncertain[LinearChargeDensity]
        | LinearChargeDensity,
    ) -> UncertainArray[ElectricalResistivity]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[MagneticFlux],
        other: UncertainArray[MagneticFlux]
        | QuantityArray[MagneticFlux]
        | Uncertain[MagneticFlux]
        | MagneticFlux,
    ) -> UncertainArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[MagneticFlux],
        other: UncertainArray[MagneticFluxDensity]
        | QuantityArray[MagneticFluxDensity]
        | Uncertain[MagneticFluxDensity]
        | MagneticFluxDensity,
    ) -> UncertainArray[Area]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[MagneticFlux],
        other: UncertainArray[Proportion]
        | QuantityArray[Proportion]
        | Uncertain[Proportion]
        | Proportion,
    ) -> UncertainArray[MagneticFlux]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[MagneticFlux],
        other: UncertainArray[Resistance]
        | QuantityArray[Resistance]
        | Uncertain[Resistance]
        | Resistance,
    ) -> UncertainArray[Charge]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[MagneticFlux],
        other: UncertainArray[Time] | QuantityArray[Time] | Uncertain[Time] | Time,
    ) -> UncertainArray[Voltage]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[MagneticFlux],
        other: UncertainArray[Voltage]
        | QuantityArray[Voltage]
        | Uncertain[Voltage]
        | Voltage,
    ) -> UncertainArray[Time]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[MagneticFluxDensity],
        other: UncertainArray[CurrentDensity]
        | QuantityArray[CurrentDensity]
        | Uncertain[CurrentDensity]
        | CurrentDensity,
    ) -> UncertainArray[Inductance]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[MagneticFluxDensity],
        other: UncertainArray[ElectricalResistivity]
        | QuantityArray[ElectricalResistivity]
        | Uncertain[ElectricalResistivity]
        | ElectricalResistivity,
    ) -> UncertainArray[VolumeChargeDensity]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[MagneticFluxDensity],
        other: UncertainArray[Inductance]
        | QuantityArray[Inductance]
        | Uncertain[Inductance]
        | Inductance,
    ) -> UncertainArray[CurrentDensity]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[MagneticFluxDensity],
        other: UncertainArray[LinearChargeDensity]
        | QuantityArray[LinearChargeDensity]
        | Uncertain[LinearChargeDensity]
        | LinearChargeDensity,
    ) -> UncertainArray[ResistancePerLength]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[MagneticFluxDensity],
        other: UncertainArray[MagneticFieldStrength]
        | QuantityArray[MagneticFieldStrength]
        | Uncertain[MagneticFieldStrength]
        | MagneticFieldStrength,
    ) -> UncertainArray[Permeability]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[MagneticFluxDensity],
        other: UncertainArray[MagneticFluxDensity]
        | QuantityArray[MagneticFluxDensity]
        | Uncertain[MagneticFluxDensity]
        | MagneticFluxDensity,
    ) -> UncertainArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[MagneticFluxDensity],
        other: UncertainArray[Permeability]
        | QuantityArray[Permeability]
        | Uncertain[Permeability]
        | Permeability,
    ) -> UncertainArray[MagneticFieldStrength]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[MagneticFluxDensity],
        other: UncertainArray[Proportion]
        | QuantityArray[Proportion]
        | Uncertain[Proportion]
        | Proportion,
    ) -> UncertainArray[MagneticFluxDensity]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[MagneticFluxDensity],
        other: UncertainArray[Resistance]
        | QuantityArray[Resistance]
        | Uncertain[Resistance]
        | Resistance,
    ) -> UncertainArray[SurfaceChargeDensity]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[MagneticFluxDensity],
        other: UncertainArray[ResistancePerLength]
        | QuantityArray[ResistancePerLength]
        | Uncertain[ResistancePerLength]
        | ResistancePerLength,
    ) -> UncertainArray[LinearChargeDensity]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[MagneticFluxDensity],
        other: UncertainArray[SurfaceChargeDensity]
        | QuantityArray[SurfaceChargeDensity]
        | Uncertain[SurfaceChargeDensity]
        | SurfaceChargeDensity,
    ) -> UncertainArray[Resistance]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[MagneticFluxDensity],
        other: UncertainArray[VolumeChargeDensity]
        | QuantityArray[VolumeChargeDensity]
        | Uncertain[VolumeChargeDensity]
        | VolumeChargeDensity,
    ) -> UncertainArray[ElectricalResistivity]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Magnetization],
        other: UncertainArray[Magnetization]
        | QuantityArray[Magnetization]
        | Uncertain[Magnetization]
        | Magnetization,
    ) -> UncertainArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Magnetization],
        other: UncertainArray[Proportion]
        | QuantityArray[Proportion]
        | Uncertain[Proportion]
        | Proportion,
    ) -> UncertainArray[Magnetization]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Mass],
        other: UncertainArray[AmountOfSubstance]
        | QuantityArray[AmountOfSubstance]
        | Uncertain[AmountOfSubstance]
        | AmountOfSubstance,
    ) -> UncertainArray[MolarMass]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Mass],
        other: UncertainArray[Density]
        | QuantityArray[Density]
        | Uncertain[Density]
        | Density,
    ) -> UncertainArray[Volume]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Mass],
        other: UncertainArray[HeatFlux]
        | QuantityArray[HeatFlux]
        | Uncertain[HeatFlux]
        | HeatFlux,
    ) -> UncertainArray[TimeCubed]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Mass],
        other: UncertainArray[Mass] | QuantityArray[Mass] | Uncertain[Mass] | Mass,
    ) -> UncertainArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Mass],
        other: UncertainArray[MassFlowRate]
        | QuantityArray[MassFlowRate]
        | Uncertain[MassFlowRate]
        | MassFlowRate,
    ) -> UncertainArray[Time]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Mass],
        other: UncertainArray[MolarMass]
        | QuantityArray[MolarMass]
        | Uncertain[MolarMass]
        | MolarMass,
    ) -> UncertainArray[AmountOfSubstance]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Mass],
        other: UncertainArray[Proportion]
        | QuantityArray[Proportion]
        | Uncertain[Proportion]
        | Proportion,
    ) -> UncertainArray[Mass]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Mass],
        other: UncertainArray[SurfaceTension]
        | QuantityArray[SurfaceTension]
        | Uncertain[SurfaceTension]
        | SurfaceTension,
    ) -> UncertainArray[TimeSquared]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Mass],
        other: UncertainArray[Time] | QuantityArray[Time] | Uncertain[Time] | Time,
    ) -> UncertainArray[MassFlowRate]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Mass],
        other: UncertainArray[TimeCubed]
        | QuantityArray[TimeCubed]
        | Uncertain[TimeCubed]
        | TimeCubed,
    ) -> UncertainArray[HeatFlux]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Mass],
        other: UncertainArray[TimeSquared]
        | QuantityArray[TimeSquared]
        | Uncertain[TimeSquared]
        | TimeSquared,
    ) -> UncertainArray[SurfaceTension]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Mass],
        other: UncertainArray[Volume]
        | QuantityArray[Volume]
        | Uncertain[Volume]
        | Volume,
    ) -> UncertainArray[Density]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[MassFlowRate],
        other: UncertainArray[Charge]
        | QuantityArray[Charge]
        | Uncertain[Charge]
        | Charge,
    ) -> UncertainArray[MagneticFluxDensity]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[MassFlowRate],
        other: UncertainArray[Density]
        | QuantityArray[Density]
        | Uncertain[Density]
        | Density,
    ) -> UncertainArray[VolumetricFlowRate]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[MassFlowRate],
        other: UncertainArray[DynamicViscosity]
        | QuantityArray[DynamicViscosity]
        | Uncertain[DynamicViscosity]
        | DynamicViscosity,
    ) -> UncertainArray[Length]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[MassFlowRate],
        other: UncertainArray[Frequency]
        | QuantityArray[Frequency]
        | Uncertain[Frequency]
        | Frequency,
    ) -> UncertainArray[Mass]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[MassFlowRate],
        other: UncertainArray[HeatFlux]
        | QuantityArray[HeatFlux]
        | Uncertain[HeatFlux]
        | HeatFlux,
    ) -> UncertainArray[TimeSquared]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[MassFlowRate],
        other: UncertainArray[Length]
        | QuantityArray[Length]
        | Uncertain[Length]
        | Length,
    ) -> UncertainArray[DynamicViscosity]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[MassFlowRate],
        other: UncertainArray[MagneticFlux]
        | QuantityArray[MagneticFlux]
        | Uncertain[MagneticFlux]
        | MagneticFlux,
    ) -> UncertainArray[SurfaceChargeDensity]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[MassFlowRate],
        other: UncertainArray[MagneticFluxDensity]
        | QuantityArray[MagneticFluxDensity]
        | Uncertain[MagneticFluxDensity]
        | MagneticFluxDensity,
    ) -> UncertainArray[Charge]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[MassFlowRate],
        other: UncertainArray[Mass] | QuantityArray[Mass] | Uncertain[Mass] | Mass,
    ) -> UncertainArray[Frequency]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[MassFlowRate],
        other: UncertainArray[MassFlowRate]
        | QuantityArray[MassFlowRate]
        | Uncertain[MassFlowRate]
        | MassFlowRate,
    ) -> UncertainArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[MassFlowRate],
        other: UncertainArray[MolarFlowRate]
        | QuantityArray[MolarFlowRate]
        | Uncertain[MolarFlowRate]
        | MolarFlowRate,
    ) -> UncertainArray[MolarMass]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[MassFlowRate],
        other: UncertainArray[MolarMass]
        | QuantityArray[MolarMass]
        | Uncertain[MolarMass]
        | MolarMass,
    ) -> UncertainArray[MolarFlowRate]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[MassFlowRate],
        other: UncertainArray[Proportion]
        | QuantityArray[Proportion]
        | Uncertain[Proportion]
        | Proportion,
    ) -> UncertainArray[MassFlowRate]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[MassFlowRate],
        other: UncertainArray[SurfaceChargeDensity]
        | QuantityArray[SurfaceChargeDensity]
        | Uncertain[SurfaceChargeDensity]
        | SurfaceChargeDensity,
    ) -> UncertainArray[MagneticFlux]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[MassFlowRate],
        other: UncertainArray[SurfaceTension]
        | QuantityArray[SurfaceTension]
        | Uncertain[SurfaceTension]
        | SurfaceTension,
    ) -> UncertainArray[Time]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[MassFlowRate],
        other: UncertainArray[Time] | QuantityArray[Time] | Uncertain[Time] | Time,
    ) -> UncertainArray[SurfaceTension]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[MassFlowRate],
        other: UncertainArray[TimeSquared]
        | QuantityArray[TimeSquared]
        | Uncertain[TimeSquared]
        | TimeSquared,
    ) -> UncertainArray[HeatFlux]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[MassFlowRate],
        other: UncertainArray[VolumetricFlowRate]
        | QuantityArray[VolumetricFlowRate]
        | Uncertain[VolumetricFlowRate]
        | VolumetricFlowRate,
    ) -> UncertainArray[Density]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Molality],
        other: UncertainArray[Molality]
        | QuantityArray[Molality]
        | Uncertain[Molality]
        | Molality,
    ) -> UncertainArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Molality],
        other: UncertainArray[Proportion]
        | QuantityArray[Proportion]
        | Uncertain[Proportion]
        | Proportion,
    ) -> UncertainArray[Molality]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[MolarCharge],
        other: UncertainArray[Charge]
        | QuantityArray[Charge]
        | Uncertain[Charge]
        | Charge,
    ) -> UncertainArray[EntitiesPerAmount]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[MolarCharge],
        other: UncertainArray[EntitiesPerAmount]
        | QuantityArray[EntitiesPerAmount]
        | Uncertain[EntitiesPerAmount]
        | EntitiesPerAmount,
    ) -> UncertainArray[Charge]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[MolarCharge],
        other: UncertainArray[MolarCharge]
        | QuantityArray[MolarCharge]
        | Uncertain[MolarCharge]
        | MolarCharge,
    ) -> UncertainArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[MolarCharge],
        other: UncertainArray[MolarMass]
        | QuantityArray[MolarMass]
        | Uncertain[MolarMass]
        | MolarMass,
    ) -> UncertainArray[SpecificCharge]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[MolarCharge],
        other: UncertainArray[MolarVolume]
        | QuantityArray[MolarVolume]
        | Uncertain[MolarVolume]
        | MolarVolume,
    ) -> UncertainArray[VolumeChargeDensity]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[MolarCharge],
        other: UncertainArray[Proportion]
        | QuantityArray[Proportion]
        | Uncertain[Proportion]
        | Proportion,
    ) -> UncertainArray[MolarCharge]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[MolarCharge],
        other: UncertainArray[SpecificCharge]
        | QuantityArray[SpecificCharge]
        | Uncertain[SpecificCharge]
        | SpecificCharge,
    ) -> UncertainArray[MolarMass]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[MolarCharge],
        other: UncertainArray[VolumeChargeDensity]
        | QuantityArray[VolumeChargeDensity]
        | Uncertain[VolumeChargeDensity]
        | VolumeChargeDensity,
    ) -> UncertainArray[MolarVolume]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[MolarConcentration],
        other: UncertainArray[Density]
        | QuantityArray[Density]
        | Uncertain[Density]
        | Density,
    ) -> UncertainArray[Molality]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[MolarConcentration],
        other: UncertainArray[Molality]
        | QuantityArray[Molality]
        | Uncertain[Molality]
        | Molality,
    ) -> UncertainArray[Density]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[MolarConcentration],
        other: UncertainArray[MolarConcentration]
        | QuantityArray[MolarConcentration]
        | Uncertain[MolarConcentration]
        | MolarConcentration,
    ) -> UncertainArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[MolarConcentration],
        other: UncertainArray[Proportion]
        | QuantityArray[Proportion]
        | Uncertain[Proportion]
        | Proportion,
    ) -> UncertainArray[MolarConcentration]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[MolarEnergy],
        other: UncertainArray[Energy]
        | QuantityArray[Energy]
        | Uncertain[Energy]
        | Energy,
    ) -> UncertainArray[EntitiesPerAmount]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[MolarEnergy],
        other: UncertainArray[EnergyDensity]
        | QuantityArray[EnergyDensity]
        | UncertainArray[Pressure]
        | QuantityArray[Pressure]
        | Uncertain[EnergyDensity]
        | EnergyDensity
        | Uncertain[Pressure]
        | Pressure,
    ) -> UncertainArray[MolarVolume]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[MolarEnergy],
        other: UncertainArray[EntitiesPerAmount]
        | QuantityArray[EntitiesPerAmount]
        | Uncertain[EntitiesPerAmount]
        | EntitiesPerAmount,
    ) -> UncertainArray[Energy]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[MolarEnergy],
        other: UncertainArray[MolarCharge]
        | QuantityArray[MolarCharge]
        | Uncertain[MolarCharge]
        | MolarCharge,
    ) -> UncertainArray[Voltage]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[MolarEnergy],
        other: UncertainArray[MolarEnergy]
        | QuantityArray[MolarEnergy]
        | Uncertain[MolarEnergy]
        | MolarEnergy,
    ) -> UncertainArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[MolarEnergy],
        other: UncertainArray[MolarHeatCapacity]
        | QuantityArray[MolarHeatCapacity]
        | Uncertain[MolarHeatCapacity]
        | MolarHeatCapacity,
    ) -> UncertainArray[TemperatureDelta]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[MolarEnergy],
        other: UncertainArray[Proportion]
        | QuantityArray[Proportion]
        | Uncertain[Proportion]
        | Proportion,
    ) -> UncertainArray[MolarEnergy]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[MolarEnergy],
        other: UncertainArray[SpecificEnergy]
        | QuantityArray[SpecificEnergy]
        | UncertainArray[VelocitySquared]
        | QuantityArray[VelocitySquared]
        | Uncertain[SpecificEnergy]
        | SpecificEnergy
        | Uncertain[VelocitySquared]
        | VelocitySquared,
    ) -> UncertainArray[MolarMass]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[MolarEnergy],
        other: UncertainArray[TemperatureDelta]
        | QuantityArray[TemperatureDelta]
        | Uncertain[TemperatureDelta]
        | TemperatureDelta,
    ) -> UncertainArray[MolarHeatCapacity]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[MolarEnergy],
        other: UncertainArray[Voltage]
        | QuantityArray[Voltage]
        | Uncertain[Voltage]
        | Voltage,
    ) -> UncertainArray[MolarCharge]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[MolarEntropy],
        other: UncertainArray[EntitiesPerAmount]
        | QuantityArray[EntitiesPerAmount]
        | Uncertain[EntitiesPerAmount]
        | EntitiesPerAmount,
    ) -> UncertainArray[Entropy]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[MolarEntropy],
        other: UncertainArray[Entropy]
        | QuantityArray[Entropy]
        | Uncertain[Entropy]
        | Entropy,
    ) -> UncertainArray[EntitiesPerAmount]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[MolarEntropy],
        other: UncertainArray[MolarEntropy]
        | QuantityArray[MolarEntropy]
        | Uncertain[MolarEntropy]
        | MolarEntropy,
    ) -> UncertainArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[MolarEntropy],
        other: UncertainArray[Proportion]
        | QuantityArray[Proportion]
        | Uncertain[Proportion]
        | Proportion,
    ) -> UncertainArray[MolarEntropy]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[MolarFlowRate],
        other: UncertainArray[AmountOfSubstance]
        | QuantityArray[AmountOfSubstance]
        | Uncertain[AmountOfSubstance]
        | AmountOfSubstance,
    ) -> UncertainArray[Frequency]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[MolarFlowRate],
        other: UncertainArray[Frequency]
        | QuantityArray[Frequency]
        | Uncertain[Frequency]
        | Frequency,
    ) -> UncertainArray[AmountOfSubstance]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[MolarFlowRate],
        other: UncertainArray[MassFlowRate]
        | QuantityArray[MassFlowRate]
        | Uncertain[MassFlowRate]
        | MassFlowRate,
    ) -> UncertainArray[Molality]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[MolarFlowRate],
        other: UncertainArray[Molality]
        | QuantityArray[Molality]
        | Uncertain[Molality]
        | Molality,
    ) -> UncertainArray[MassFlowRate]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[MolarFlowRate],
        other: UncertainArray[MolarConcentration]
        | QuantityArray[MolarConcentration]
        | Uncertain[MolarConcentration]
        | MolarConcentration,
    ) -> UncertainArray[VolumetricFlowRate]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[MolarFlowRate],
        other: UncertainArray[MolarFlowRate]
        | QuantityArray[MolarFlowRate]
        | Uncertain[MolarFlowRate]
        | MolarFlowRate,
    ) -> UncertainArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[MolarFlowRate],
        other: UncertainArray[Proportion]
        | QuantityArray[Proportion]
        | Uncertain[Proportion]
        | Proportion,
    ) -> UncertainArray[MolarFlowRate]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[MolarFlowRate],
        other: UncertainArray[VolumetricFlowRate]
        | QuantityArray[VolumetricFlowRate]
        | Uncertain[VolumetricFlowRate]
        | VolumetricFlowRate,
    ) -> UncertainArray[MolarConcentration]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[MolarHeatCapacity],
        other: UncertainArray[EntitiesPerAmount]
        | QuantityArray[EntitiesPerAmount]
        | Uncertain[EntitiesPerAmount]
        | EntitiesPerAmount,
    ) -> UncertainArray[HeatCapacity]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[MolarHeatCapacity],
        other: UncertainArray[HeatCapacity]
        | QuantityArray[HeatCapacity]
        | Uncertain[HeatCapacity]
        | HeatCapacity,
    ) -> UncertainArray[EntitiesPerAmount]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[MolarHeatCapacity],
        other: UncertainArray[MolarEnergy]
        | QuantityArray[MolarEnergy]
        | Uncertain[MolarEnergy]
        | MolarEnergy,
    ) -> UncertainArray[ReciprocalTemperature]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[MolarHeatCapacity],
        other: UncertainArray[MolarHeatCapacity]
        | QuantityArray[MolarHeatCapacity]
        | Uncertain[MolarHeatCapacity]
        | MolarHeatCapacity,
    ) -> UncertainArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[MolarHeatCapacity],
        other: UncertainArray[MolarMass]
        | QuantityArray[MolarMass]
        | Uncertain[MolarMass]
        | MolarMass,
    ) -> UncertainArray[SpecificHeatCapacity]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[MolarHeatCapacity],
        other: UncertainArray[Proportion]
        | QuantityArray[Proportion]
        | Uncertain[Proportion]
        | Proportion,
    ) -> UncertainArray[MolarHeatCapacity]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[MolarHeatCapacity],
        other: UncertainArray[ReciprocalTemperature]
        | QuantityArray[ReciprocalTemperature]
        | Uncertain[ReciprocalTemperature]
        | ReciprocalTemperature,
    ) -> UncertainArray[MolarEnergy]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[MolarHeatCapacity],
        other: UncertainArray[SpecificHeatCapacity]
        | QuantityArray[SpecificHeatCapacity]
        | Uncertain[SpecificHeatCapacity]
        | SpecificHeatCapacity,
    ) -> UncertainArray[MolarMass]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[MolarMass],
        other: UncertainArray[Density]
        | QuantityArray[Density]
        | Uncertain[Density]
        | Density,
    ) -> UncertainArray[MolarVolume]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[MolarMass],
        other: UncertainArray[EntitiesPerAmount]
        | QuantityArray[EntitiesPerAmount]
        | Uncertain[EntitiesPerAmount]
        | EntitiesPerAmount,
    ) -> UncertainArray[Mass]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[MolarMass],
        other: UncertainArray[Mass] | QuantityArray[Mass] | Uncertain[Mass] | Mass,
    ) -> UncertainArray[EntitiesPerAmount]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[MolarMass],
        other: UncertainArray[MolarMass]
        | QuantityArray[MolarMass]
        | Uncertain[MolarMass]
        | MolarMass,
    ) -> UncertainArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[MolarMass],
        other: UncertainArray[MolarVolume]
        | QuantityArray[MolarVolume]
        | Uncertain[MolarVolume]
        | MolarVolume,
    ) -> UncertainArray[Density]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[MolarMass],
        other: UncertainArray[Proportion]
        | QuantityArray[Proportion]
        | Uncertain[Proportion]
        | Proportion,
    ) -> UncertainArray[MolarMass]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[MolarVolume],
        other: UncertainArray[EntitiesPerAmount]
        | QuantityArray[EntitiesPerAmount]
        | Uncertain[EntitiesPerAmount]
        | EntitiesPerAmount,
    ) -> UncertainArray[Volume]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[MolarVolume],
        other: UncertainArray[MolarVolume]
        | QuantityArray[MolarVolume]
        | Uncertain[MolarVolume]
        | MolarVolume,
    ) -> UncertainArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[MolarVolume],
        other: UncertainArray[Proportion]
        | QuantityArray[Proportion]
        | Uncertain[Proportion]
        | Proportion,
    ) -> UncertainArray[MolarVolume]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[MolarVolume],
        other: UncertainArray[Volume]
        | QuantityArray[Volume]
        | Uncertain[Volume]
        | Volume,
    ) -> UncertainArray[EntitiesPerAmount]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[MomentOfInertia],
        other: UncertainArray[Area] | QuantityArray[Area] | Uncertain[Area] | Area,
    ) -> UncertainArray[Mass]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[MomentOfInertia],
        other: UncertainArray[FirstMomentOfMass]
        | QuantityArray[FirstMomentOfMass]
        | Uncertain[FirstMomentOfMass]
        | FirstMomentOfMass,
    ) -> UncertainArray[Length]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[MomentOfInertia],
        other: UncertainArray[Length]
        | QuantityArray[Length]
        | Uncertain[Length]
        | Length,
    ) -> UncertainArray[FirstMomentOfMass]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[MomentOfInertia],
        other: UncertainArray[Mass] | QuantityArray[Mass] | Uncertain[Mass] | Mass,
    ) -> UncertainArray[Area]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[MomentOfInertia],
        other: UncertainArray[MomentOfInertia]
        | QuantityArray[MomentOfInertia]
        | Uncertain[MomentOfInertia]
        | MomentOfInertia,
    ) -> UncertainArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[MomentOfInertia],
        other: UncertainArray[Proportion]
        | QuantityArray[Proportion]
        | Uncertain[Proportion]
        | Proportion,
    ) -> UncertainArray[MomentOfInertia]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Momentum],
        other: UncertainArray[AngularVelocity]
        | QuantityArray[AngularVelocity]
        | UncertainArray[Frequency]
        | QuantityArray[Frequency]
        | Uncertain[AngularVelocity]
        | AngularVelocity
        | Uncertain[Frequency]
        | Frequency,
    ) -> UncertainArray[FirstMomentOfMass]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Momentum],
        other: UncertainArray[Area] | QuantityArray[Area] | Uncertain[Area] | Area,
    ) -> UncertainArray[DynamicViscosity]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Momentum],
        other: UncertainArray[DynamicViscosity]
        | QuantityArray[DynamicViscosity]
        | Uncertain[DynamicViscosity]
        | DynamicViscosity,
    ) -> UncertainArray[Area]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Momentum],
        other: UncertainArray[FirstMomentOfMass]
        | QuantityArray[FirstMomentOfMass]
        | Uncertain[FirstMomentOfMass]
        | FirstMomentOfMass,
    ) -> UncertainArray[Frequency]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Momentum],
        other: UncertainArray[Force] | QuantityArray[Force] | Uncertain[Force] | Force,
    ) -> UncertainArray[Time]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Momentum],
        other: UncertainArray[Impulse]
        | QuantityArray[Impulse]
        | UncertainArray[Momentum]
        | QuantityArray[Momentum]
        | Uncertain[Impulse]
        | Impulse
        | Uncertain[Momentum]
        | Momentum,
    ) -> UncertainArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Momentum],
        other: UncertainArray[Length]
        | QuantityArray[Length]
        | Uncertain[Length]
        | Length,
    ) -> UncertainArray[MassFlowRate]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Momentum],
        other: UncertainArray[LinearChargeDensity]
        | QuantityArray[LinearChargeDensity]
        | Uncertain[LinearChargeDensity]
        | LinearChargeDensity,
    ) -> UncertainArray[MagneticFlux]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Momentum],
        other: UncertainArray[MagneticFlux]
        | QuantityArray[MagneticFlux]
        | Uncertain[MagneticFlux]
        | MagneticFlux,
    ) -> UncertainArray[LinearChargeDensity]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Momentum],
        other: UncertainArray[Mass] | QuantityArray[Mass] | Uncertain[Mass] | Mass,
    ) -> UncertainArray[Velocity]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Momentum],
        other: UncertainArray[MassFlowRate]
        | QuantityArray[MassFlowRate]
        | Uncertain[MassFlowRate]
        | MassFlowRate,
    ) -> UncertainArray[Length]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Momentum],
        other: UncertainArray[Proportion]
        | QuantityArray[Proportion]
        | Uncertain[Proportion]
        | Proportion,
    ) -> UncertainArray[Momentum]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Momentum],
        other: UncertainArray[Time] | QuantityArray[Time] | Uncertain[Time] | Time,
    ) -> UncertainArray[Force]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Momentum],
        other: UncertainArray[Velocity]
        | QuantityArray[Velocity]
        | Uncertain[Velocity]
        | Velocity,
    ) -> UncertainArray[Mass]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Permeability],
        other: UncertainArray[Permeability]
        | QuantityArray[Permeability]
        | Uncertain[Permeability]
        | Permeability,
    ) -> UncertainArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Permeability],
        other: UncertainArray[Proportion]
        | QuantityArray[Proportion]
        | Uncertain[Proportion]
        | Proportion,
    ) -> UncertainArray[Permeability]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Permeability],
        other: UncertainArray[ResistancePerLength]
        | QuantityArray[ResistancePerLength]
        | Uncertain[ResistancePerLength]
        | ResistancePerLength,
    ) -> UncertainArray[Time]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Permeability],
        other: UncertainArray[Time] | QuantityArray[Time] | Uncertain[Time] | Time,
    ) -> UncertainArray[ResistancePerLength]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Permittivity],
        other: UncertainArray[ElectricalConductivity]
        | QuantityArray[ElectricalConductivity]
        | Uncertain[ElectricalConductivity]
        | ElectricalConductivity,
    ) -> UncertainArray[Time]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Permittivity],
        other: UncertainArray[Permittivity]
        | QuantityArray[Permittivity]
        | Uncertain[Permittivity]
        | Permittivity,
    ) -> UncertainArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Permittivity],
        other: UncertainArray[Proportion]
        | QuantityArray[Proportion]
        | Uncertain[Proportion]
        | Proportion,
    ) -> UncertainArray[Permittivity]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Permittivity],
        other: UncertainArray[Time] | QuantityArray[Time] | Uncertain[Time] | Time,
    ) -> UncertainArray[ElectricalConductivity]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Power],
        other: UncertainArray[AngularAcceleration]
        | QuantityArray[AngularAcceleration]
        | Uncertain[AngularAcceleration]
        | AngularAcceleration,
    ) -> UncertainArray[AngularMomentum]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Power],
        other: UncertainArray[AngularMomentum]
        | QuantityArray[AngularMomentum]
        | Uncertain[AngularMomentum]
        | AngularMomentum,
    ) -> UncertainArray[AngularAcceleration]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Power],
        other: UncertainArray[AngularVelocity]
        | QuantityArray[AngularVelocity]
        | Uncertain[AngularVelocity]
        | AngularVelocity,
    ) -> UncertainArray[Torque]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Power],
        other: UncertainArray[Area] | QuantityArray[Area] | Uncertain[Area] | Area,
    ) -> UncertainArray[HeatFlux]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Power],
        other: UncertainArray[Conductance]
        | QuantityArray[Conductance]
        | Uncertain[Conductance]
        | Conductance,
    ) -> UncertainArray[VoltageSquared]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Power],
        other: UncertainArray[Current]
        | QuantityArray[Current]
        | Uncertain[Current]
        | Current,
    ) -> UncertainArray[Voltage]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Power],
        other: UncertainArray[CurrentSquared]
        | QuantityArray[CurrentSquared]
        | Uncertain[CurrentSquared]
        | CurrentSquared,
    ) -> UncertainArray[Resistance]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Power],
        other: UncertainArray[Energy]
        | QuantityArray[Energy]
        | Uncertain[Energy]
        | Energy,
    ) -> UncertainArray[Frequency]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Power],
        other: UncertainArray[EnergyDensity]
        | QuantityArray[EnergyDensity]
        | UncertainArray[Pressure]
        | QuantityArray[Pressure]
        | Uncertain[EnergyDensity]
        | EnergyDensity
        | Uncertain[Pressure]
        | Pressure,
    ) -> UncertainArray[VolumetricFlowRate]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Power],
        other: UncertainArray[FirstMomentOfMass]
        | QuantityArray[FirstMomentOfMass]
        | Uncertain[FirstMomentOfMass]
        | FirstMomentOfMass,
    ) -> UncertainArray[Jerk]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Power],
        other: UncertainArray[Force] | QuantityArray[Force] | Uncertain[Force] | Force,
    ) -> UncertainArray[Velocity]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Power],
        other: UncertainArray[Frequency]
        | QuantityArray[Frequency]
        | Uncertain[Frequency]
        | Frequency,
    ) -> UncertainArray[Energy]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Power],
        other: UncertainArray[HeatCapacity]
        | QuantityArray[HeatCapacity]
        | Uncertain[HeatCapacity]
        | HeatCapacity,
    ) -> UncertainArray[HeatingRate]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Power],
        other: UncertainArray[HeatFlux]
        | QuantityArray[HeatFlux]
        | Uncertain[HeatFlux]
        | HeatFlux,
    ) -> UncertainArray[Area]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Power],
        other: UncertainArray[HeatingRate]
        | QuantityArray[HeatingRate]
        | Uncertain[HeatingRate]
        | HeatingRate,
    ) -> UncertainArray[HeatCapacity]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Power],
        other: UncertainArray[Impulse]
        | QuantityArray[Impulse]
        | UncertainArray[Momentum]
        | QuantityArray[Momentum]
        | Uncertain[Impulse]
        | Impulse
        | Uncertain[Momentum]
        | Momentum,
    ) -> UncertainArray[Acceleration]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Power],
        other: UncertainArray[Jerk] | QuantityArray[Jerk] | Uncertain[Jerk] | Jerk,
    ) -> UncertainArray[FirstMomentOfMass]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Power],
        other: UncertainArray[KinematicViscosity]
        | QuantityArray[KinematicViscosity]
        | Uncertain[KinematicViscosity]
        | KinematicViscosity,
    ) -> UncertainArray[SurfaceTension]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Power],
        other: UncertainArray[LengthTemperature]
        | QuantityArray[LengthTemperature]
        | Uncertain[LengthTemperature]
        | LengthTemperature,
    ) -> UncertainArray[ThermalConductivity]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Power],
        other: UncertainArray[Mass] | QuantityArray[Mass] | Uncertain[Mass] | Mass,
    ) -> UncertainArray[SpecificPower]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Power],
        other: UncertainArray[MolarEnergy]
        | QuantityArray[MolarEnergy]
        | Uncertain[MolarEnergy]
        | MolarEnergy,
    ) -> UncertainArray[MolarFlowRate]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Power],
        other: UncertainArray[MolarFlowRate]
        | QuantityArray[MolarFlowRate]
        | Uncertain[MolarFlowRate]
        | MolarFlowRate,
    ) -> UncertainArray[MolarEnergy]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Power],
        other: UncertainArray[Power] | QuantityArray[Power] | Uncertain[Power] | Power,
    ) -> UncertainArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Power],
        other: UncertainArray[Proportion]
        | QuantityArray[Proportion]
        | Uncertain[Proportion]
        | Proportion,
    ) -> UncertainArray[Power]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Power],
        other: UncertainArray[Resistance]
        | QuantityArray[Resistance]
        | Uncertain[Resistance]
        | Resistance,
    ) -> UncertainArray[CurrentSquared]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Power],
        other: UncertainArray[SpecificEnergy]
        | QuantityArray[SpecificEnergy]
        | UncertainArray[VelocitySquared]
        | QuantityArray[VelocitySquared]
        | Uncertain[SpecificEnergy]
        | SpecificEnergy
        | Uncertain[VelocitySquared]
        | VelocitySquared,
    ) -> UncertainArray[MassFlowRate]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Power],
        other: UncertainArray[SpecificPower]
        | QuantityArray[SpecificPower]
        | Uncertain[SpecificPower]
        | SpecificPower,
    ) -> UncertainArray[Mass]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Power],
        other: UncertainArray[SurfaceTension]
        | QuantityArray[SurfaceTension]
        | Uncertain[SurfaceTension]
        | SurfaceTension,
    ) -> UncertainArray[KinematicViscosity]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Power],
        other: UncertainArray[TemperatureDelta]
        | QuantityArray[TemperatureDelta]
        | Uncertain[TemperatureDelta]
        | TemperatureDelta,
    ) -> UncertainArray[ThermalConductance]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Power],
        other: UncertainArray[ThermalConductance]
        | QuantityArray[ThermalConductance]
        | Uncertain[ThermalConductance]
        | ThermalConductance,
    ) -> UncertainArray[TemperatureDelta]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Power],
        other: UncertainArray[ThermalConductivity]
        | QuantityArray[ThermalConductivity]
        | Uncertain[ThermalConductivity]
        | ThermalConductivity,
    ) -> UncertainArray[LengthTemperature]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Power],
        other: UncertainArray[Torque]
        | QuantityArray[Torque]
        | Uncertain[Torque]
        | Torque,
    ) -> UncertainArray[AngularVelocity]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Power],
        other: UncertainArray[Velocity]
        | QuantityArray[Velocity]
        | Uncertain[Velocity]
        | Velocity,
    ) -> UncertainArray[Force]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Power],
        other: UncertainArray[Voltage]
        | QuantityArray[Voltage]
        | Uncertain[Voltage]
        | Voltage,
    ) -> UncertainArray[Current]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Power],
        other: UncertainArray[VoltageSquared]
        | QuantityArray[VoltageSquared]
        | Uncertain[VoltageSquared]
        | VoltageSquared,
    ) -> UncertainArray[Conductance]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Pressure],
        other: UncertainArray[Density]
        | QuantityArray[Density]
        | Uncertain[Density]
        | Density,
    ) -> UncertainArray[SpecificEnergy]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Pressure],
        other: UncertainArray[DynamicViscosity]
        | QuantityArray[DynamicViscosity]
        | Uncertain[DynamicViscosity]
        | DynamicViscosity,
    ) -> UncertainArray[Frequency]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Pressure],
        other: UncertainArray[ElectricFieldStrength]
        | QuantityArray[ElectricFieldStrength]
        | Uncertain[ElectricFieldStrength]
        | ElectricFieldStrength,
    ) -> UncertainArray[SurfaceChargeDensity]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Pressure],
        other: UncertainArray[ElectricFieldStrengthSquared]
        | QuantityArray[ElectricFieldStrengthSquared]
        | Uncertain[ElectricFieldStrengthSquared]
        | ElectricFieldStrengthSquared,
    ) -> UncertainArray[Permittivity]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Pressure],
        other: UncertainArray[EnergyDensity]
        | QuantityArray[EnergyDensity]
        | UncertainArray[Pressure]
        | QuantityArray[Pressure]
        | Uncertain[EnergyDensity]
        | EnergyDensity
        | Uncertain[Pressure]
        | Pressure,
    ) -> UncertainArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Pressure],
        other: UncertainArray[Frequency]
        | QuantityArray[Frequency]
        | Uncertain[Frequency]
        | Frequency,
    ) -> UncertainArray[DynamicViscosity]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Pressure],
        other: UncertainArray[Impulse]
        | QuantityArray[Impulse]
        | UncertainArray[Momentum]
        | QuantityArray[Momentum]
        | Uncertain[Impulse]
        | Impulse
        | Uncertain[Momentum]
        | Momentum,
    ) -> UncertainArray[SurfaceActivity]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Pressure],
        other: UncertainArray[MagneticFieldStrength]
        | QuantityArray[MagneticFieldStrength]
        | Uncertain[MagneticFieldStrength]
        | MagneticFieldStrength,
    ) -> UncertainArray[MagneticFluxDensity]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Pressure],
        other: UncertainArray[MagneticFluxDensity]
        | QuantityArray[MagneticFluxDensity]
        | Uncertain[MagneticFluxDensity]
        | MagneticFluxDensity,
    ) -> UncertainArray[MagneticFieldStrength]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Pressure],
        other: UncertainArray[MolarConcentration]
        | QuantityArray[MolarConcentration]
        | Uncertain[MolarConcentration]
        | MolarConcentration,
    ) -> UncertainArray[MolarEnergy]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Pressure],
        other: UncertainArray[MolarEnergy]
        | QuantityArray[MolarEnergy]
        | Uncertain[MolarEnergy]
        | MolarEnergy,
    ) -> UncertainArray[MolarConcentration]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Pressure],
        other: UncertainArray[Permittivity]
        | QuantityArray[Permittivity]
        | Uncertain[Permittivity]
        | Permittivity,
    ) -> UncertainArray[ElectricFieldStrengthSquared]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Pressure],
        other: UncertainArray[Proportion]
        | QuantityArray[Proportion]
        | Uncertain[Proportion]
        | Proportion,
    ) -> UncertainArray[Pressure]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Pressure],
        other: UncertainArray[SpecificEnergy]
        | QuantityArray[SpecificEnergy]
        | UncertainArray[VelocitySquared]
        | QuantityArray[VelocitySquared]
        | Uncertain[SpecificEnergy]
        | SpecificEnergy
        | Uncertain[VelocitySquared]
        | VelocitySquared,
    ) -> UncertainArray[Density]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Pressure],
        other: UncertainArray[SurfaceChargeDensity]
        | QuantityArray[SurfaceChargeDensity]
        | Uncertain[SurfaceChargeDensity]
        | SurfaceChargeDensity,
    ) -> UncertainArray[ElectricFieldStrength]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Pressure],
        other: UncertainArray[Voltage]
        | QuantityArray[Voltage]
        | Uncertain[Voltage]
        | Voltage,
    ) -> UncertainArray[VolumeChargeDensity]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Pressure],
        other: UncertainArray[VolumeChargeDensity]
        | QuantityArray[VolumeChargeDensity]
        | Uncertain[VolumeChargeDensity]
        | VolumeChargeDensity,
    ) -> UncertainArray[Voltage]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Proportion],
        other: UncertainArray[AmountOfSubstance]
        | QuantityArray[AmountOfSubstance]
        | Uncertain[AmountOfSubstance]
        | AmountOfSubstance,
    ) -> UncertainArray[EntitiesPerAmount]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Proportion],
        other: UncertainArray[Conductance]
        | QuantityArray[Conductance]
        | Uncertain[Conductance]
        | Conductance,
    ) -> UncertainArray[Resistance]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Proportion],
        other: UncertainArray[ElectricalConductivity]
        | QuantityArray[ElectricalConductivity]
        | Uncertain[ElectricalConductivity]
        | ElectricalConductivity,
    ) -> UncertainArray[ElectricalResistivity]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Proportion],
        other: UncertainArray[ElectricalResistivity]
        | QuantityArray[ElectricalResistivity]
        | Uncertain[ElectricalResistivity]
        | ElectricalResistivity,
    ) -> UncertainArray[ElectricalConductivity]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Proportion],
        other: UncertainArray[EntitiesPerAmount]
        | QuantityArray[EntitiesPerAmount]
        | Uncertain[EntitiesPerAmount]
        | EntitiesPerAmount,
    ) -> UncertainArray[AmountOfSubstance]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Proportion],
        other: UncertainArray[Frequency]
        | QuantityArray[Frequency]
        | Uncertain[Frequency]
        | Frequency,
    ) -> UncertainArray[Time]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Proportion],
        other: UncertainArray[Molality]
        | QuantityArray[Molality]
        | Uncertain[Molality]
        | Molality,
    ) -> UncertainArray[MolarMass]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Proportion],
        other: UncertainArray[MolarConcentration]
        | QuantityArray[MolarConcentration]
        | Uncertain[MolarConcentration]
        | MolarConcentration,
    ) -> UncertainArray[MolarVolume]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Proportion],
        other: UncertainArray[MolarMass]
        | QuantityArray[MolarMass]
        | Uncertain[MolarMass]
        | MolarMass,
    ) -> UncertainArray[Molality]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Proportion],
        other: UncertainArray[MolarVolume]
        | QuantityArray[MolarVolume]
        | Uncertain[MolarVolume]
        | MolarVolume,
    ) -> UncertainArray[MolarConcentration]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Proportion],
        other: UncertainArray[Proportion]
        | QuantityArray[Proportion]
        | Uncertain[Proportion]
        | Proportion,
    ) -> UncertainArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Proportion],
        other: UncertainArray[ReciprocalTemperature]
        | QuantityArray[ReciprocalTemperature]
        | Uncertain[ReciprocalTemperature]
        | ReciprocalTemperature,
    ) -> UncertainArray[TemperatureDelta]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Proportion],
        other: UncertainArray[Resistance]
        | QuantityArray[Resistance]
        | Uncertain[Resistance]
        | Resistance,
    ) -> UncertainArray[Conductance]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Proportion],
        other: UncertainArray[SampleRate]
        | QuantityArray[SampleRate]
        | Uncertain[SampleRate]
        | SampleRate,
    ) -> UncertainArray[SamplingPeriod]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Proportion],
        other: UncertainArray[SamplingPeriod]
        | QuantityArray[SamplingPeriod]
        | Uncertain[SamplingPeriod]
        | SamplingPeriod,
    ) -> UncertainArray[SampleRate]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Proportion],
        other: UncertainArray[TemperatureDelta]
        | QuantityArray[TemperatureDelta]
        | Uncertain[TemperatureDelta]
        | TemperatureDelta,
    ) -> UncertainArray[ReciprocalTemperature]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Proportion],
        other: UncertainArray[ThermalConductance]
        | QuantityArray[ThermalConductance]
        | Uncertain[ThermalConductance]
        | ThermalConductance,
    ) -> UncertainArray[ThermalResistance]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Proportion],
        other: UncertainArray[ThermalResistance]
        | QuantityArray[ThermalResistance]
        | Uncertain[ThermalResistance]
        | ThermalResistance,
    ) -> UncertainArray[ThermalConductance]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Proportion],
        other: UncertainArray[Time] | QuantityArray[Time] | Uncertain[Time] | Time,
    ) -> UncertainArray[Frequency]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Reactance],
        other: UncertainArray[Proportion]
        | QuantityArray[Proportion]
        | Uncertain[Proportion]
        | Proportion,
    ) -> UncertainArray[Reactance]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Reactance],
        other: UncertainArray[Reactance]
        | QuantityArray[Reactance]
        | Uncertain[Reactance]
        | Reactance,
    ) -> UncertainArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[ReactivePower],
        other: UncertainArray[Proportion]
        | QuantityArray[Proportion]
        | Uncertain[Proportion]
        | Proportion,
    ) -> UncertainArray[ReactivePower]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[ReactivePower],
        other: UncertainArray[ReactivePower]
        | QuantityArray[ReactivePower]
        | Uncertain[ReactivePower]
        | ReactivePower,
    ) -> UncertainArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[ReciprocalTemperature],
        other: UncertainArray[Proportion]
        | QuantityArray[Proportion]
        | Uncertain[Proportion]
        | Proportion,
    ) -> UncertainArray[ReciprocalTemperature]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[ReciprocalTemperature],
        other: UncertainArray[ReciprocalTemperature]
        | QuantityArray[ReciprocalTemperature]
        | Uncertain[ReciprocalTemperature]
        | ReciprocalTemperature,
    ) -> UncertainArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Resistance],
        other: UncertainArray[Frequency]
        | QuantityArray[Frequency]
        | Uncertain[Frequency]
        | Frequency,
    ) -> UncertainArray[Inductance]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Resistance],
        other: UncertainArray[Inductance]
        | QuantityArray[Inductance]
        | Uncertain[Inductance]
        | Inductance,
    ) -> UncertainArray[Frequency]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Resistance],
        other: UncertainArray[Length]
        | QuantityArray[Length]
        | Uncertain[Length]
        | Length,
    ) -> UncertainArray[ResistancePerLength]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Resistance],
        other: UncertainArray[Permeability]
        | QuantityArray[Permeability]
        | Uncertain[Permeability]
        | Permeability,
    ) -> UncertainArray[Velocity]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Resistance],
        other: UncertainArray[Proportion]
        | QuantityArray[Proportion]
        | Uncertain[Proportion]
        | Proportion,
    ) -> UncertainArray[Resistance]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Resistance],
        other: UncertainArray[Resistance]
        | QuantityArray[Resistance]
        | Uncertain[Resistance]
        | Resistance,
    ) -> UncertainArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Resistance],
        other: UncertainArray[ResistancePerLength]
        | QuantityArray[ResistancePerLength]
        | Uncertain[ResistancePerLength]
        | ResistancePerLength,
    ) -> UncertainArray[Length]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Resistance],
        other: UncertainArray[Velocity]
        | QuantityArray[Velocity]
        | Uncertain[Velocity]
        | Velocity,
    ) -> UncertainArray[Permeability]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[ResistancePerLength],
        other: UncertainArray[Frequency]
        | QuantityArray[Frequency]
        | Uncertain[Frequency]
        | Frequency,
    ) -> UncertainArray[Permeability]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[ResistancePerLength],
        other: UncertainArray[Permeability]
        | QuantityArray[Permeability]
        | Uncertain[Permeability]
        | Permeability,
    ) -> UncertainArray[Frequency]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[ResistancePerLength],
        other: UncertainArray[Proportion]
        | QuantityArray[Proportion]
        | Uncertain[Proportion]
        | Proportion,
    ) -> UncertainArray[ResistancePerLength]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[ResistancePerLength],
        other: UncertainArray[ResistancePerLength]
        | QuantityArray[ResistancePerLength]
        | Uncertain[ResistancePerLength]
        | ResistancePerLength,
    ) -> UncertainArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[SampleRate],
        other: UncertainArray[Proportion]
        | QuantityArray[Proportion]
        | Uncertain[Proportion]
        | Proportion,
    ) -> UncertainArray[SampleRate]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[SampleRate],
        other: UncertainArray[SampleRate]
        | QuantityArray[SampleRate]
        | Uncertain[SampleRate]
        | SampleRate,
    ) -> UncertainArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[SamplingPeriod],
        other: UncertainArray[Proportion]
        | QuantityArray[Proportion]
        | Uncertain[Proportion]
        | Proportion,
    ) -> UncertainArray[SamplingPeriod]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[SamplingPeriod],
        other: UncertainArray[SamplingPeriod]
        | QuantityArray[SamplingPeriod]
        | Uncertain[SamplingPeriod]
        | SamplingPeriod,
    ) -> UncertainArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Snap],
        other: UncertainArray[Frequency]
        | QuantityArray[Frequency]
        | Uncertain[Frequency]
        | Frequency,
    ) -> UncertainArray[Jerk]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Snap],
        other: UncertainArray[Jerk] | QuantityArray[Jerk] | Uncertain[Jerk] | Jerk,
    ) -> UncertainArray[Frequency]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Snap],
        other: UncertainArray[Proportion]
        | QuantityArray[Proportion]
        | Uncertain[Proportion]
        | Proportion,
    ) -> UncertainArray[Snap]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Snap],
        other: UncertainArray[Snap] | QuantityArray[Snap] | Uncertain[Snap] | Snap,
    ) -> UncertainArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[SolidAngle],
        other: UncertainArray[Proportion]
        | QuantityArray[Proportion]
        | Uncertain[Proportion]
        | Proportion,
    ) -> UncertainArray[SolidAngle]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[SolidAngle],
        other: UncertainArray[SolidAngle]
        | QuantityArray[SolidAngle]
        | Uncertain[SolidAngle]
        | SolidAngle,
    ) -> UncertainArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[SpecificActivity],
        other: UncertainArray[Proportion]
        | QuantityArray[Proportion]
        | Uncertain[Proportion]
        | Proportion,
    ) -> UncertainArray[SpecificActivity]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[SpecificActivity],
        other: UncertainArray[SpecificActivity]
        | QuantityArray[SpecificActivity]
        | Uncertain[SpecificActivity]
        | SpecificActivity,
    ) -> UncertainArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[SpecificCharge],
        other: UncertainArray[Molality]
        | QuantityArray[Molality]
        | Uncertain[Molality]
        | Molality,
    ) -> UncertainArray[MolarCharge]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[SpecificCharge],
        other: UncertainArray[MolarCharge]
        | QuantityArray[MolarCharge]
        | Uncertain[MolarCharge]
        | MolarCharge,
    ) -> UncertainArray[Molality]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[SpecificCharge],
        other: UncertainArray[Proportion]
        | QuantityArray[Proportion]
        | Uncertain[Proportion]
        | Proportion,
    ) -> UncertainArray[SpecificCharge]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[SpecificCharge],
        other: UncertainArray[SpecificCharge]
        | QuantityArray[SpecificCharge]
        | Uncertain[SpecificCharge]
        | SpecificCharge,
    ) -> UncertainArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[SpecificCharge],
        other: UncertainArray[SpecificCurrent]
        | QuantityArray[SpecificCurrent]
        | Uncertain[SpecificCurrent]
        | SpecificCurrent,
    ) -> UncertainArray[Time]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[SpecificCharge],
        other: UncertainArray[Time] | QuantityArray[Time] | Uncertain[Time] | Time,
    ) -> UncertainArray[SpecificCurrent]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[SpecificCurrent],
        other: UncertainArray[Charge]
        | QuantityArray[Charge]
        | Uncertain[Charge]
        | Charge,
    ) -> UncertainArray[SpecificActivity]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[SpecificCurrent],
        other: UncertainArray[Frequency]
        | QuantityArray[Frequency]
        | Uncertain[Frequency]
        | Frequency,
    ) -> UncertainArray[SpecificCharge]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[SpecificCurrent],
        other: UncertainArray[Proportion]
        | QuantityArray[Proportion]
        | Uncertain[Proportion]
        | Proportion,
    ) -> UncertainArray[SpecificCurrent]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[SpecificCurrent],
        other: UncertainArray[SpecificActivity]
        | QuantityArray[SpecificActivity]
        | Uncertain[SpecificActivity]
        | SpecificActivity,
    ) -> UncertainArray[Charge]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[SpecificCurrent],
        other: UncertainArray[SpecificCharge]
        | QuantityArray[SpecificCharge]
        | Uncertain[SpecificCharge]
        | SpecificCharge,
    ) -> UncertainArray[Frequency]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[SpecificCurrent],
        other: UncertainArray[SpecificCurrent]
        | QuantityArray[SpecificCurrent]
        | Uncertain[SpecificCurrent]
        | SpecificCurrent,
    ) -> UncertainArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[SpecificEnergy],
        other: UncertainArray[Acceleration]
        | QuantityArray[Acceleration]
        | Uncertain[Acceleration]
        | Acceleration,
    ) -> UncertainArray[Length]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[SpecificEnergy],
        other: UncertainArray[Frequency]
        | QuantityArray[Frequency]
        | Uncertain[Frequency]
        | Frequency,
    ) -> UncertainArray[KinematicViscosity]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[SpecificEnergy],
        other: UncertainArray[KinematicViscosity]
        | QuantityArray[KinematicViscosity]
        | Uncertain[KinematicViscosity]
        | KinematicViscosity,
    ) -> UncertainArray[Frequency]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[SpecificEnergy],
        other: UncertainArray[Length]
        | QuantityArray[Length]
        | Uncertain[Length]
        | Length,
    ) -> UncertainArray[Acceleration]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[SpecificEnergy],
        other: UncertainArray[MagneticFlux]
        | QuantityArray[MagneticFlux]
        | Uncertain[MagneticFlux]
        | MagneticFlux,
    ) -> UncertainArray[SpecificCurrent]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[SpecificEnergy],
        other: UncertainArray[Molality]
        | QuantityArray[Molality]
        | Uncertain[Molality]
        | Molality,
    ) -> UncertainArray[MolarEnergy]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[SpecificEnergy],
        other: UncertainArray[MolarEnergy]
        | QuantityArray[MolarEnergy]
        | Uncertain[MolarEnergy]
        | MolarEnergy,
    ) -> UncertainArray[Molality]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[SpecificEnergy],
        other: UncertainArray[Proportion]
        | QuantityArray[Proportion]
        | Uncertain[Proportion]
        | Proportion,
    ) -> UncertainArray[SpecificEnergy]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[SpecificEnergy],
        other: UncertainArray[SpecificCharge]
        | QuantityArray[SpecificCharge]
        | Uncertain[SpecificCharge]
        | SpecificCharge,
    ) -> UncertainArray[Voltage]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[SpecificEnergy],
        other: UncertainArray[SpecificCurrent]
        | QuantityArray[SpecificCurrent]
        | Uncertain[SpecificCurrent]
        | SpecificCurrent,
    ) -> UncertainArray[MagneticFlux]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[SpecificEnergy],
        other: UncertainArray[SpecificEnergy]
        | QuantityArray[SpecificEnergy]
        | UncertainArray[VelocitySquared]
        | QuantityArray[VelocitySquared]
        | Uncertain[SpecificEnergy]
        | SpecificEnergy
        | Uncertain[VelocitySquared]
        | VelocitySquared,
    ) -> UncertainArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[SpecificEnergy],
        other: UncertainArray[SpecificHeatCapacity]
        | QuantityArray[SpecificHeatCapacity]
        | Uncertain[SpecificHeatCapacity]
        | SpecificHeatCapacity,
    ) -> UncertainArray[TemperatureDelta]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[SpecificEnergy],
        other: UncertainArray[SpecificPower]
        | QuantityArray[SpecificPower]
        | Uncertain[SpecificPower]
        | SpecificPower,
    ) -> UncertainArray[Time]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[SpecificEnergy],
        other: UncertainArray[TemperatureDelta]
        | QuantityArray[TemperatureDelta]
        | Uncertain[TemperatureDelta]
        | TemperatureDelta,
    ) -> UncertainArray[SpecificHeatCapacity]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[SpecificEnergy],
        other: UncertainArray[Time] | QuantityArray[Time] | Uncertain[Time] | Time,
    ) -> UncertainArray[SpecificPower]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[SpecificEnergy],
        other: UncertainArray[Velocity]
        | QuantityArray[Velocity]
        | Uncertain[Velocity]
        | Velocity,
    ) -> UncertainArray[Velocity]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[SpecificEnergy],
        other: UncertainArray[Voltage]
        | QuantityArray[Voltage]
        | Uncertain[Voltage]
        | Voltage,
    ) -> UncertainArray[SpecificCharge]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[SpecificEntropy],
        other: UncertainArray[Proportion]
        | QuantityArray[Proportion]
        | Uncertain[Proportion]
        | Proportion,
    ) -> UncertainArray[SpecificEntropy]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[SpecificEntropy],
        other: UncertainArray[SpecificEntropy]
        | QuantityArray[SpecificEntropy]
        | Uncertain[SpecificEntropy]
        | SpecificEntropy,
    ) -> UncertainArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[SpecificHeatCapacity],
        other: UncertainArray[Molality]
        | QuantityArray[Molality]
        | Uncertain[Molality]
        | Molality,
    ) -> UncertainArray[MolarHeatCapacity]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[SpecificHeatCapacity],
        other: UncertainArray[MolarHeatCapacity]
        | QuantityArray[MolarHeatCapacity]
        | Uncertain[MolarHeatCapacity]
        | MolarHeatCapacity,
    ) -> UncertainArray[Molality]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[SpecificHeatCapacity],
        other: UncertainArray[Proportion]
        | QuantityArray[Proportion]
        | Uncertain[Proportion]
        | Proportion,
    ) -> UncertainArray[SpecificHeatCapacity]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[SpecificHeatCapacity],
        other: UncertainArray[SpecificEnergy]
        | QuantityArray[SpecificEnergy]
        | UncertainArray[VelocitySquared]
        | QuantityArray[VelocitySquared]
        | Uncertain[SpecificEnergy]
        | SpecificEnergy
        | Uncertain[VelocitySquared]
        | VelocitySquared,
    ) -> UncertainArray[ReciprocalTemperature]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[SpecificHeatCapacity],
        other: UncertainArray[SpecificHeatCapacity]
        | QuantityArray[SpecificHeatCapacity]
        | Uncertain[SpecificHeatCapacity]
        | SpecificHeatCapacity,
    ) -> UncertainArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[SpecificPower],
        other: UncertainArray[Acceleration]
        | QuantityArray[Acceleration]
        | Uncertain[Acceleration]
        | Acceleration,
    ) -> UncertainArray[Velocity]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[SpecificPower],
        other: UncertainArray[Energy]
        | QuantityArray[Energy]
        | Uncertain[Energy]
        | Energy,
    ) -> UncertainArray[SpecificActivity]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[SpecificPower],
        other: UncertainArray[HeatingRate]
        | QuantityArray[HeatingRate]
        | Uncertain[HeatingRate]
        | HeatingRate,
    ) -> UncertainArray[SpecificHeatCapacity]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[SpecificPower],
        other: UncertainArray[Jerk] | QuantityArray[Jerk] | Uncertain[Jerk] | Jerk,
    ) -> UncertainArray[Length]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[SpecificPower],
        other: UncertainArray[Length]
        | QuantityArray[Length]
        | Uncertain[Length]
        | Length,
    ) -> UncertainArray[Jerk]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[SpecificPower],
        other: UncertainArray[Proportion]
        | QuantityArray[Proportion]
        | Uncertain[Proportion]
        | Proportion,
    ) -> UncertainArray[SpecificPower]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[SpecificPower],
        other: UncertainArray[SpecificActivity]
        | QuantityArray[SpecificActivity]
        | Uncertain[SpecificActivity]
        | SpecificActivity,
    ) -> UncertainArray[Energy]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[SpecificPower],
        other: UncertainArray[SpecificCurrent]
        | QuantityArray[SpecificCurrent]
        | Uncertain[SpecificCurrent]
        | SpecificCurrent,
    ) -> UncertainArray[Voltage]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[SpecificPower],
        other: UncertainArray[SpecificEnergy]
        | QuantityArray[SpecificEnergy]
        | UncertainArray[VelocitySquared]
        | QuantityArray[VelocitySquared]
        | Uncertain[SpecificEnergy]
        | SpecificEnergy
        | Uncertain[VelocitySquared]
        | VelocitySquared,
    ) -> UncertainArray[Frequency]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[SpecificPower],
        other: UncertainArray[SpecificHeatCapacity]
        | QuantityArray[SpecificHeatCapacity]
        | Uncertain[SpecificHeatCapacity]
        | SpecificHeatCapacity,
    ) -> UncertainArray[HeatingRate]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[SpecificPower],
        other: UncertainArray[SpecificPower]
        | QuantityArray[SpecificPower]
        | Uncertain[SpecificPower]
        | SpecificPower,
    ) -> UncertainArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[SpecificPower],
        other: UncertainArray[Velocity]
        | QuantityArray[Velocity]
        | Uncertain[Velocity]
        | Velocity,
    ) -> UncertainArray[Acceleration]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[SpecificPower],
        other: UncertainArray[Voltage]
        | QuantityArray[Voltage]
        | Uncertain[Voltage]
        | Voltage,
    ) -> UncertainArray[SpecificCurrent]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Stress],
        other: UncertainArray[DynamicViscosity]
        | QuantityArray[DynamicViscosity]
        | Uncertain[DynamicViscosity]
        | DynamicViscosity,
    ) -> UncertainArray[Frequency]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Stress],
        other: UncertainArray[Frequency]
        | QuantityArray[Frequency]
        | Uncertain[Frequency]
        | Frequency,
    ) -> UncertainArray[DynamicViscosity]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Stress],
        other: UncertainArray[Proportion]
        | QuantityArray[Proportion]
        | Uncertain[Proportion]
        | Proportion,
    ) -> UncertainArray[Stress]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Stress],
        other: UncertainArray[Stress]
        | QuantityArray[Stress]
        | Uncertain[Stress]
        | Stress,
    ) -> UncertainArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[SurfaceActivity],
        other: UncertainArray[ActivityConcentration]
        | QuantityArray[ActivityConcentration]
        | Uncertain[ActivityConcentration]
        | ActivityConcentration,
    ) -> UncertainArray[Length]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[SurfaceActivity],
        other: UncertainArray[Length]
        | QuantityArray[Length]
        | Uncertain[Length]
        | Length,
    ) -> UncertainArray[ActivityConcentration]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[SurfaceActivity],
        other: UncertainArray[Proportion]
        | QuantityArray[Proportion]
        | Uncertain[Proportion]
        | Proportion,
    ) -> UncertainArray[SurfaceActivity]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[SurfaceActivity],
        other: UncertainArray[SurfaceActivity]
        | QuantityArray[SurfaceActivity]
        | Uncertain[SurfaceActivity]
        | SurfaceActivity,
    ) -> UncertainArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[SurfaceChargeDensity],
        other: UncertainArray[Conductance]
        | QuantityArray[Conductance]
        | Uncertain[Conductance]
        | Conductance,
    ) -> UncertainArray[MagneticFluxDensity]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[SurfaceChargeDensity],
        other: UncertainArray[CurrentDensity]
        | QuantityArray[CurrentDensity]
        | Uncertain[CurrentDensity]
        | CurrentDensity,
    ) -> UncertainArray[Time]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[SurfaceChargeDensity],
        other: UncertainArray[ElectricFieldStrength]
        | QuantityArray[ElectricFieldStrength]
        | Uncertain[ElectricFieldStrength]
        | ElectricFieldStrength,
    ) -> UncertainArray[Permittivity]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[SurfaceChargeDensity],
        other: UncertainArray[Length]
        | QuantityArray[Length]
        | Uncertain[Length]
        | Length,
    ) -> UncertainArray[VolumeChargeDensity]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[SurfaceChargeDensity],
        other: UncertainArray[MagneticFluxDensity]
        | QuantityArray[MagneticFluxDensity]
        | Uncertain[MagneticFluxDensity]
        | MagneticFluxDensity,
    ) -> UncertainArray[Conductance]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[SurfaceChargeDensity],
        other: UncertainArray[Permittivity]
        | QuantityArray[Permittivity]
        | Uncertain[Permittivity]
        | Permittivity,
    ) -> UncertainArray[ElectricFieldStrength]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[SurfaceChargeDensity],
        other: UncertainArray[Proportion]
        | QuantityArray[Proportion]
        | Uncertain[Proportion]
        | Proportion,
    ) -> UncertainArray[SurfaceChargeDensity]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[SurfaceChargeDensity],
        other: UncertainArray[SurfaceChargeDensity]
        | QuantityArray[SurfaceChargeDensity]
        | Uncertain[SurfaceChargeDensity]
        | SurfaceChargeDensity,
    ) -> UncertainArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[SurfaceChargeDensity],
        other: UncertainArray[Time] | QuantityArray[Time] | Uncertain[Time] | Time,
    ) -> UncertainArray[CurrentDensity]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[SurfaceChargeDensity],
        other: UncertainArray[VolumeChargeDensity]
        | QuantityArray[VolumeChargeDensity]
        | Uncertain[VolumeChargeDensity]
        | VolumeChargeDensity,
    ) -> UncertainArray[Length]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[SurfaceTension],
        other: UncertainArray[Capacitance]
        | QuantityArray[Capacitance]
        | Uncertain[Capacitance]
        | Capacitance,
    ) -> UncertainArray[ElectricFieldStrengthSquared]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[SurfaceTension],
        other: UncertainArray[Current]
        | QuantityArray[Current]
        | Uncertain[Current]
        | Current,
    ) -> UncertainArray[MagneticFluxDensity]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[SurfaceTension],
        other: UncertainArray[CurrentDensity]
        | QuantityArray[CurrentDensity]
        | Uncertain[CurrentDensity]
        | CurrentDensity,
    ) -> UncertainArray[MagneticFlux]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[SurfaceTension],
        other: UncertainArray[DynamicViscosity]
        | QuantityArray[DynamicViscosity]
        | Uncertain[DynamicViscosity]
        | DynamicViscosity,
    ) -> UncertainArray[Velocity]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[SurfaceTension],
        other: UncertainArray[ElectricFieldStrength]
        | QuantityArray[ElectricFieldStrength]
        | Uncertain[ElectricFieldStrength]
        | ElectricFieldStrength,
    ) -> UncertainArray[LinearChargeDensity]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[SurfaceTension],
        other: UncertainArray[ElectricFieldStrengthSquared]
        | QuantityArray[ElectricFieldStrengthSquared]
        | Uncertain[ElectricFieldStrengthSquared]
        | ElectricFieldStrengthSquared,
    ) -> UncertainArray[Capacitance]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[SurfaceTension],
        other: UncertainArray[EnergyDensity]
        | QuantityArray[EnergyDensity]
        | UncertainArray[Pressure]
        | QuantityArray[Pressure]
        | Uncertain[EnergyDensity]
        | EnergyDensity
        | Uncertain[Pressure]
        | Pressure,
    ) -> UncertainArray[Length]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[SurfaceTension],
        other: UncertainArray[Frequency]
        | QuantityArray[Frequency]
        | Uncertain[Frequency]
        | Frequency,
    ) -> UncertainArray[MassFlowRate]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[SurfaceTension],
        other: UncertainArray[HeatFlux]
        | QuantityArray[HeatFlux]
        | Uncertain[HeatFlux]
        | HeatFlux,
    ) -> UncertainArray[Time]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[SurfaceTension],
        other: UncertainArray[Length]
        | QuantityArray[Length]
        | Uncertain[Length]
        | Length,
    ) -> UncertainArray[Pressure]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[SurfaceTension],
        other: UncertainArray[LinearChargeDensity]
        | QuantityArray[LinearChargeDensity]
        | Uncertain[LinearChargeDensity]
        | LinearChargeDensity,
    ) -> UncertainArray[ElectricFieldStrength]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[SurfaceTension],
        other: UncertainArray[MagneticFlux]
        | QuantityArray[MagneticFlux]
        | Uncertain[MagneticFlux]
        | MagneticFlux,
    ) -> UncertainArray[CurrentDensity]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[SurfaceTension],
        other: UncertainArray[MagneticFluxDensity]
        | QuantityArray[MagneticFluxDensity]
        | Uncertain[MagneticFluxDensity]
        | MagneticFluxDensity,
    ) -> UncertainArray[Current]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[SurfaceTension],
        other: UncertainArray[MassFlowRate]
        | QuantityArray[MassFlowRate]
        | Uncertain[MassFlowRate]
        | MassFlowRate,
    ) -> UncertainArray[Frequency]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[SurfaceTension],
        other: UncertainArray[Proportion]
        | QuantityArray[Proportion]
        | Uncertain[Proportion]
        | Proportion,
    ) -> UncertainArray[SurfaceTension]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[SurfaceTension],
        other: UncertainArray[SurfaceChargeDensity]
        | QuantityArray[SurfaceChargeDensity]
        | Uncertain[SurfaceChargeDensity]
        | SurfaceChargeDensity,
    ) -> UncertainArray[Voltage]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[SurfaceTension],
        other: UncertainArray[SurfaceTension]
        | QuantityArray[SurfaceTension]
        | Uncertain[SurfaceTension]
        | SurfaceTension,
    ) -> UncertainArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[SurfaceTension],
        other: UncertainArray[Time] | QuantityArray[Time] | Uncertain[Time] | Time,
    ) -> UncertainArray[HeatFlux]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[SurfaceTension],
        other: UncertainArray[Velocity]
        | QuantityArray[Velocity]
        | Uncertain[Velocity]
        | Velocity,
    ) -> UncertainArray[DynamicViscosity]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[SurfaceTension],
        other: UncertainArray[Voltage]
        | QuantityArray[Voltage]
        | Uncertain[Voltage]
        | Voltage,
    ) -> UncertainArray[SurfaceChargeDensity]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[TemperatureDelta],
        other: UncertainArray[HeatingRate]
        | QuantityArray[HeatingRate]
        | Uncertain[HeatingRate]
        | HeatingRate,
    ) -> UncertainArray[Time]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[TemperatureDelta],
        other: UncertainArray[Length]
        | QuantityArray[Length]
        | Uncertain[Length]
        | Length,
    ) -> UncertainArray[TemperatureGradient]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[TemperatureDelta],
        other: UncertainArray[Power] | QuantityArray[Power] | Uncertain[Power] | Power,
    ) -> UncertainArray[ThermalResistance]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[TemperatureDelta],
        other: UncertainArray[Proportion]
        | QuantityArray[Proportion]
        | Uncertain[Proportion]
        | Proportion,
    ) -> UncertainArray[TemperatureDelta]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[TemperatureDelta],
        other: UncertainArray[TemperatureDelta]
        | QuantityArray[TemperatureDelta]
        | Uncertain[TemperatureDelta]
        | TemperatureDelta,
    ) -> UncertainArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[TemperatureDelta],
        other: UncertainArray[TemperatureGradient]
        | QuantityArray[TemperatureGradient]
        | Uncertain[TemperatureGradient]
        | TemperatureGradient,
    ) -> UncertainArray[Length]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[TemperatureDelta],
        other: UncertainArray[ThermalResistance]
        | QuantityArray[ThermalResistance]
        | Uncertain[ThermalResistance]
        | ThermalResistance,
    ) -> UncertainArray[Power]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[TemperatureDelta],
        other: UncertainArray[Time] | QuantityArray[Time] | Uncertain[Time] | Time,
    ) -> UncertainArray[HeatingRate]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[TemperatureGradient],
        other: UncertainArray[Proportion]
        | QuantityArray[Proportion]
        | Uncertain[Proportion]
        | Proportion,
    ) -> UncertainArray[TemperatureGradient]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[TemperatureGradient],
        other: UncertainArray[TemperatureGradient]
        | QuantityArray[TemperatureGradient]
        | Uncertain[TemperatureGradient]
        | TemperatureGradient,
    ) -> UncertainArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[ThermalConductance],
        other: UncertainArray[Frequency]
        | QuantityArray[Frequency]
        | Uncertain[Frequency]
        | Frequency,
    ) -> UncertainArray[HeatCapacity]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[ThermalConductance],
        other: UncertainArray[HeatCapacity]
        | QuantityArray[HeatCapacity]
        | Uncertain[HeatCapacity]
        | HeatCapacity,
    ) -> UncertainArray[Frequency]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[ThermalConductance],
        other: UncertainArray[Length]
        | QuantityArray[Length]
        | Uncertain[Length]
        | Length,
    ) -> UncertainArray[ThermalConductivity]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[ThermalConductance],
        other: UncertainArray[MassFlowRate]
        | QuantityArray[MassFlowRate]
        | Uncertain[MassFlowRate]
        | MassFlowRate,
    ) -> UncertainArray[SpecificHeatCapacity]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[ThermalConductance],
        other: UncertainArray[MolarFlowRate]
        | QuantityArray[MolarFlowRate]
        | Uncertain[MolarFlowRate]
        | MolarFlowRate,
    ) -> UncertainArray[MolarHeatCapacity]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[ThermalConductance],
        other: UncertainArray[MolarHeatCapacity]
        | QuantityArray[MolarHeatCapacity]
        | Uncertain[MolarHeatCapacity]
        | MolarHeatCapacity,
    ) -> UncertainArray[MolarFlowRate]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[ThermalConductance],
        other: UncertainArray[Power] | QuantityArray[Power] | Uncertain[Power] | Power,
    ) -> UncertainArray[ReciprocalTemperature]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[ThermalConductance],
        other: UncertainArray[Proportion]
        | QuantityArray[Proportion]
        | Uncertain[Proportion]
        | Proportion,
    ) -> UncertainArray[ThermalConductance]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[ThermalConductance],
        other: UncertainArray[ReciprocalTemperature]
        | QuantityArray[ReciprocalTemperature]
        | Uncertain[ReciprocalTemperature]
        | ReciprocalTemperature,
    ) -> UncertainArray[Power]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[ThermalConductance],
        other: UncertainArray[SpecificHeatCapacity]
        | QuantityArray[SpecificHeatCapacity]
        | Uncertain[SpecificHeatCapacity]
        | SpecificHeatCapacity,
    ) -> UncertainArray[MassFlowRate]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[ThermalConductance],
        other: UncertainArray[ThermalConductance]
        | QuantityArray[ThermalConductance]
        | Uncertain[ThermalConductance]
        | ThermalConductance,
    ) -> UncertainArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[ThermalConductance],
        other: UncertainArray[ThermalConductivity]
        | QuantityArray[ThermalConductivity]
        | Uncertain[ThermalConductivity]
        | ThermalConductivity,
    ) -> UncertainArray[Length]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[ThermalConductivity],
        other: UncertainArray[DynamicViscosity]
        | QuantityArray[DynamicViscosity]
        | Uncertain[DynamicViscosity]
        | DynamicViscosity,
    ) -> UncertainArray[SpecificHeatCapacity]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[ThermalConductivity],
        other: UncertainArray[Proportion]
        | QuantityArray[Proportion]
        | Uncertain[Proportion]
        | Proportion,
    ) -> UncertainArray[ThermalConductivity]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[ThermalConductivity],
        other: UncertainArray[SpecificHeatCapacity]
        | QuantityArray[SpecificHeatCapacity]
        | Uncertain[SpecificHeatCapacity]
        | SpecificHeatCapacity,
    ) -> UncertainArray[DynamicViscosity]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[ThermalConductivity],
        other: UncertainArray[ThermalConductivity]
        | QuantityArray[ThermalConductivity]
        | Uncertain[ThermalConductivity]
        | ThermalConductivity,
    ) -> UncertainArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[ThermalResistance],
        other: UncertainArray[Proportion]
        | QuantityArray[Proportion]
        | Uncertain[Proportion]
        | Proportion,
    ) -> UncertainArray[ThermalResistance]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[ThermalResistance],
        other: UncertainArray[ThermalResistance]
        | QuantityArray[ThermalResistance]
        | Uncertain[ThermalResistance]
        | ThermalResistance,
    ) -> UncertainArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Time],
        other: UncertainArray[Capacitance]
        | QuantityArray[Capacitance]
        | Uncertain[Capacitance]
        | Capacitance,
    ) -> UncertainArray[Resistance]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Time],
        other: UncertainArray[Conductance]
        | QuantityArray[Conductance]
        | Uncertain[Conductance]
        | Conductance,
    ) -> UncertainArray[Inductance]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Time],
        other: UncertainArray[ElectricalResistivity]
        | QuantityArray[ElectricalResistivity]
        | Uncertain[ElectricalResistivity]
        | ElectricalResistivity,
    ) -> UncertainArray[Permittivity]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Time],
        other: UncertainArray[Frequency]
        | QuantityArray[Frequency]
        | Uncertain[Frequency]
        | Frequency,
    ) -> UncertainArray[TimeSquared]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Time],
        other: UncertainArray[HeatCapacity]
        | QuantityArray[HeatCapacity]
        | Uncertain[HeatCapacity]
        | HeatCapacity,
    ) -> UncertainArray[ThermalResistance]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Time],
        other: UncertainArray[Inductance]
        | QuantityArray[Inductance]
        | Uncertain[Inductance]
        | Inductance,
    ) -> UncertainArray[Conductance]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Time],
        other: UncertainArray[Permittivity]
        | QuantityArray[Permittivity]
        | Uncertain[Permittivity]
        | Permittivity,
    ) -> UncertainArray[ElectricalResistivity]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Time],
        other: UncertainArray[Proportion]
        | QuantityArray[Proportion]
        | Uncertain[Proportion]
        | Proportion,
    ) -> UncertainArray[Time]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Time],
        other: UncertainArray[Resistance]
        | QuantityArray[Resistance]
        | Uncertain[Resistance]
        | Resistance,
    ) -> UncertainArray[Capacitance]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Time],
        other: UncertainArray[ThermalResistance]
        | QuantityArray[ThermalResistance]
        | Uncertain[ThermalResistance]
        | ThermalResistance,
    ) -> UncertainArray[HeatCapacity]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Time],
        other: UncertainArray[Time] | QuantityArray[Time] | Uncertain[Time] | Time,
    ) -> UncertainArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Time],
        other: UncertainArray[TimeSquared]
        | QuantityArray[TimeSquared]
        | Uncertain[TimeSquared]
        | TimeSquared,
    ) -> UncertainArray[Frequency]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[TimeCubed],
        other: UncertainArray[Frequency]
        | QuantityArray[Frequency]
        | Uncertain[Frequency]
        | Frequency,
    ) -> UncertainArray[TimeFourthPower]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[TimeCubed],
        other: UncertainArray[Proportion]
        | QuantityArray[Proportion]
        | Uncertain[Proportion]
        | Proportion,
    ) -> UncertainArray[TimeCubed]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[TimeCubed],
        other: UncertainArray[Time] | QuantityArray[Time] | Uncertain[Time] | Time,
    ) -> UncertainArray[TimeSquared]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[TimeCubed],
        other: UncertainArray[TimeCubed]
        | QuantityArray[TimeCubed]
        | Uncertain[TimeCubed]
        | TimeCubed,
    ) -> UncertainArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[TimeCubed],
        other: UncertainArray[TimeFourthPower]
        | QuantityArray[TimeFourthPower]
        | Uncertain[TimeFourthPower]
        | TimeFourthPower,
    ) -> UncertainArray[Frequency]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[TimeCubed],
        other: UncertainArray[TimeSquared]
        | QuantityArray[TimeSquared]
        | Uncertain[TimeSquared]
        | TimeSquared,
    ) -> UncertainArray[Time]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[TimeFourthPower],
        other: UncertainArray[Proportion]
        | QuantityArray[Proportion]
        | Uncertain[Proportion]
        | Proportion,
    ) -> UncertainArray[TimeFourthPower]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[TimeFourthPower],
        other: UncertainArray[Time] | QuantityArray[Time] | Uncertain[Time] | Time,
    ) -> UncertainArray[TimeCubed]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[TimeFourthPower],
        other: UncertainArray[TimeCubed]
        | QuantityArray[TimeCubed]
        | Uncertain[TimeCubed]
        | TimeCubed,
    ) -> UncertainArray[Time]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[TimeFourthPower],
        other: UncertainArray[TimeFourthPower]
        | QuantityArray[TimeFourthPower]
        | Uncertain[TimeFourthPower]
        | TimeFourthPower,
    ) -> UncertainArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[TimeFourthPower],
        other: UncertainArray[TimeSquared]
        | QuantityArray[TimeSquared]
        | Uncertain[TimeSquared]
        | TimeSquared,
    ) -> UncertainArray[TimeSquared]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[TimeSquared],
        other: UncertainArray[Capacitance]
        | QuantityArray[Capacitance]
        | Uncertain[Capacitance]
        | Capacitance,
    ) -> UncertainArray[Inductance]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[TimeSquared],
        other: UncertainArray[Frequency]
        | QuantityArray[Frequency]
        | Uncertain[Frequency]
        | Frequency,
    ) -> UncertainArray[TimeCubed]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[TimeSquared],
        other: UncertainArray[Inductance]
        | QuantityArray[Inductance]
        | Uncertain[Inductance]
        | Inductance,
    ) -> UncertainArray[Capacitance]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[TimeSquared],
        other: UncertainArray[Proportion]
        | QuantityArray[Proportion]
        | Uncertain[Proportion]
        | Proportion,
    ) -> UncertainArray[TimeSquared]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[TimeSquared],
        other: UncertainArray[Time] | QuantityArray[Time] | Uncertain[Time] | Time,
    ) -> UncertainArray[Time]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[TimeSquared],
        other: UncertainArray[TimeCubed]
        | QuantityArray[TimeCubed]
        | Uncertain[TimeCubed]
        | TimeCubed,
    ) -> UncertainArray[Frequency]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[TimeSquared],
        other: UncertainArray[TimeSquared]
        | QuantityArray[TimeSquared]
        | Uncertain[TimeSquared]
        | TimeSquared,
    ) -> UncertainArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Torque],
        other: UncertainArray[AngularAcceleration]
        | QuantityArray[AngularAcceleration]
        | Uncertain[AngularAcceleration]
        | AngularAcceleration,
    ) -> UncertainArray[MomentOfInertia]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Torque],
        other: UncertainArray[AngularMomentum]
        | QuantityArray[AngularMomentum]
        | Uncertain[AngularMomentum]
        | AngularMomentum,
    ) -> UncertainArray[Frequency]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Torque],
        other: UncertainArray[Force] | QuantityArray[Force] | Uncertain[Force] | Force,
    ) -> UncertainArray[Length]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Torque],
        other: UncertainArray[Frequency]
        | QuantityArray[Frequency]
        | Uncertain[Frequency]
        | Frequency,
    ) -> UncertainArray[AngularMomentum]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Torque],
        other: UncertainArray[Length]
        | QuantityArray[Length]
        | Uncertain[Length]
        | Length,
    ) -> UncertainArray[Force]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Torque],
        other: UncertainArray[MomentOfInertia]
        | QuantityArray[MomentOfInertia]
        | Uncertain[MomentOfInertia]
        | MomentOfInertia,
    ) -> UncertainArray[AngularAcceleration]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Torque],
        other: UncertainArray[Proportion]
        | QuantityArray[Proportion]
        | Uncertain[Proportion]
        | Proportion,
    ) -> UncertainArray[Torque]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Torque],
        other: UncertainArray[Torque]
        | QuantityArray[Torque]
        | Uncertain[Torque]
        | Torque,
    ) -> UncertainArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Velocity],
        other: UncertainArray[Acceleration]
        | QuantityArray[Acceleration]
        | Uncertain[Acceleration]
        | Acceleration,
    ) -> UncertainArray[Time]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Velocity],
        other: UncertainArray[AngularVelocity]
        | QuantityArray[AngularVelocity]
        | UncertainArray[Frequency]
        | QuantityArray[Frequency]
        | Uncertain[AngularVelocity]
        | AngularVelocity
        | Uncertain[Frequency]
        | Frequency,
    ) -> UncertainArray[Length]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Velocity],
        other: UncertainArray[FirstMomentOfMass]
        | QuantityArray[FirstMomentOfMass]
        | Uncertain[FirstMomentOfMass]
        | FirstMomentOfMass,
    ) -> UncertainArray[SpecificActivity]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Velocity],
        other: UncertainArray[Jerk] | QuantityArray[Jerk] | Uncertain[Jerk] | Jerk,
    ) -> UncertainArray[TimeSquared]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Velocity],
        other: UncertainArray[Length]
        | QuantityArray[Length]
        | Uncertain[Length]
        | Length,
    ) -> UncertainArray[Frequency]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Velocity],
        other: UncertainArray[Proportion]
        | QuantityArray[Proportion]
        | Uncertain[Proportion]
        | Proportion,
    ) -> UncertainArray[Velocity]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Velocity],
        other: UncertainArray[Snap] | QuantityArray[Snap] | Uncertain[Snap] | Snap,
    ) -> UncertainArray[TimeCubed]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Velocity],
        other: UncertainArray[SpecificActivity]
        | QuantityArray[SpecificActivity]
        | Uncertain[SpecificActivity]
        | SpecificActivity,
    ) -> UncertainArray[FirstMomentOfMass]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Velocity],
        other: UncertainArray[SurfaceActivity]
        | QuantityArray[SurfaceActivity]
        | Uncertain[SurfaceActivity]
        | SurfaceActivity,
    ) -> UncertainArray[Volume]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Velocity],
        other: UncertainArray[Time] | QuantityArray[Time] | Uncertain[Time] | Time,
    ) -> UncertainArray[Acceleration]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Velocity],
        other: UncertainArray[TimeCubed]
        | QuantityArray[TimeCubed]
        | Uncertain[TimeCubed]
        | TimeCubed,
    ) -> UncertainArray[Snap]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Velocity],
        other: UncertainArray[TimeSquared]
        | QuantityArray[TimeSquared]
        | Uncertain[TimeSquared]
        | TimeSquared,
    ) -> UncertainArray[Jerk]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Velocity],
        other: UncertainArray[Velocity]
        | QuantityArray[Velocity]
        | Uncertain[Velocity]
        | Velocity,
    ) -> UncertainArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Velocity],
        other: UncertainArray[Volume]
        | QuantityArray[Volume]
        | Uncertain[Volume]
        | Volume,
    ) -> UncertainArray[SurfaceActivity]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[VelocitySquared],
        other: UncertainArray[Acceleration]
        | QuantityArray[Acceleration]
        | Uncertain[Acceleration]
        | Acceleration,
    ) -> UncertainArray[Length]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[VelocitySquared],
        other: UncertainArray[Frequency]
        | QuantityArray[Frequency]
        | Uncertain[Frequency]
        | Frequency,
    ) -> UncertainArray[KinematicViscosity]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[VelocitySquared],
        other: UncertainArray[KinematicViscosity]
        | QuantityArray[KinematicViscosity]
        | Uncertain[KinematicViscosity]
        | KinematicViscosity,
    ) -> UncertainArray[Frequency]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[VelocitySquared],
        other: UncertainArray[Length]
        | QuantityArray[Length]
        | Uncertain[Length]
        | Length,
    ) -> UncertainArray[Acceleration]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[VelocitySquared],
        other: UncertainArray[MagneticFlux]
        | QuantityArray[MagneticFlux]
        | Uncertain[MagneticFlux]
        | MagneticFlux,
    ) -> UncertainArray[SpecificCurrent]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[VelocitySquared],
        other: UncertainArray[Molality]
        | QuantityArray[Molality]
        | Uncertain[Molality]
        | Molality,
    ) -> UncertainArray[MolarEnergy]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[VelocitySquared],
        other: UncertainArray[MolarEnergy]
        | QuantityArray[MolarEnergy]
        | Uncertain[MolarEnergy]
        | MolarEnergy,
    ) -> UncertainArray[Molality]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[VelocitySquared],
        other: UncertainArray[Proportion]
        | QuantityArray[Proportion]
        | Uncertain[Proportion]
        | Proportion,
    ) -> UncertainArray[VelocitySquared]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[VelocitySquared],
        other: UncertainArray[SpecificCharge]
        | QuantityArray[SpecificCharge]
        | Uncertain[SpecificCharge]
        | SpecificCharge,
    ) -> UncertainArray[Voltage]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[VelocitySquared],
        other: UncertainArray[SpecificCurrent]
        | QuantityArray[SpecificCurrent]
        | Uncertain[SpecificCurrent]
        | SpecificCurrent,
    ) -> UncertainArray[MagneticFlux]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[VelocitySquared],
        other: UncertainArray[SpecificEnergy]
        | QuantityArray[SpecificEnergy]
        | UncertainArray[VelocitySquared]
        | QuantityArray[VelocitySquared]
        | Uncertain[SpecificEnergy]
        | SpecificEnergy
        | Uncertain[VelocitySquared]
        | VelocitySquared,
    ) -> UncertainArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[VelocitySquared],
        other: UncertainArray[SpecificHeatCapacity]
        | QuantityArray[SpecificHeatCapacity]
        | Uncertain[SpecificHeatCapacity]
        | SpecificHeatCapacity,
    ) -> UncertainArray[TemperatureDelta]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[VelocitySquared],
        other: UncertainArray[SpecificPower]
        | QuantityArray[SpecificPower]
        | Uncertain[SpecificPower]
        | SpecificPower,
    ) -> UncertainArray[Time]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[VelocitySquared],
        other: UncertainArray[TemperatureDelta]
        | QuantityArray[TemperatureDelta]
        | Uncertain[TemperatureDelta]
        | TemperatureDelta,
    ) -> UncertainArray[SpecificHeatCapacity]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[VelocitySquared],
        other: UncertainArray[Time] | QuantityArray[Time] | Uncertain[Time] | Time,
    ) -> UncertainArray[SpecificPower]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[VelocitySquared],
        other: UncertainArray[Velocity]
        | QuantityArray[Velocity]
        | Uncertain[Velocity]
        | Velocity,
    ) -> UncertainArray[Velocity]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[VelocitySquared],
        other: UncertainArray[Voltage]
        | QuantityArray[Voltage]
        | Uncertain[Voltage]
        | Voltage,
    ) -> UncertainArray[SpecificCharge]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Voltage],
        other: UncertainArray[Current]
        | QuantityArray[Current]
        | Uncertain[Current]
        | Current,
    ) -> UncertainArray[Resistance]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Voltage],
        other: UncertainArray[ElectricFieldStrength]
        | QuantityArray[ElectricFieldStrength]
        | Uncertain[ElectricFieldStrength]
        | ElectricFieldStrength,
    ) -> UncertainArray[Length]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Voltage],
        other: UncertainArray[ElectricalResistivity]
        | QuantityArray[ElectricalResistivity]
        | Uncertain[ElectricalResistivity]
        | ElectricalResistivity,
    ) -> UncertainArray[MagneticFieldStrength]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Voltage],
        other: UncertainArray[Frequency]
        | QuantityArray[Frequency]
        | Uncertain[Frequency]
        | Frequency,
    ) -> UncertainArray[MagneticFlux]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Voltage],
        other: UncertainArray[KinematicViscosity]
        | QuantityArray[KinematicViscosity]
        | Uncertain[KinematicViscosity]
        | KinematicViscosity,
    ) -> UncertainArray[MagneticFluxDensity]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Voltage],
        other: UncertainArray[Length]
        | QuantityArray[Length]
        | Uncertain[Length]
        | Length,
    ) -> UncertainArray[ElectricFieldStrength]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Voltage],
        other: UncertainArray[MagneticFieldStrength]
        | QuantityArray[MagneticFieldStrength]
        | Uncertain[MagneticFieldStrength]
        | MagneticFieldStrength,
    ) -> UncertainArray[ElectricalResistivity]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Voltage],
        other: UncertainArray[MagneticFlux]
        | QuantityArray[MagneticFlux]
        | Uncertain[MagneticFlux]
        | MagneticFlux,
    ) -> UncertainArray[Frequency]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Voltage],
        other: UncertainArray[MagneticFluxDensity]
        | QuantityArray[MagneticFluxDensity]
        | Uncertain[MagneticFluxDensity]
        | MagneticFluxDensity,
    ) -> UncertainArray[KinematicViscosity]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Voltage],
        other: UncertainArray[Proportion]
        | QuantityArray[Proportion]
        | Uncertain[Proportion]
        | Proportion,
    ) -> UncertainArray[Voltage]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Voltage],
        other: UncertainArray[Resistance]
        | QuantityArray[Resistance]
        | Uncertain[Resistance]
        | Resistance,
    ) -> UncertainArray[Current]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Voltage],
        other: UncertainArray[Voltage]
        | QuantityArray[Voltage]
        | Uncertain[Voltage]
        | Voltage,
    ) -> UncertainArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[VoltageSquared],
        other: UncertainArray[Area] | QuantityArray[Area] | Uncertain[Area] | Area,
    ) -> UncertainArray[ElectricFieldStrengthSquared]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[VoltageSquared],
        other: UncertainArray[ElectricFieldStrengthSquared]
        | QuantityArray[ElectricFieldStrengthSquared]
        | Uncertain[ElectricFieldStrengthSquared]
        | ElectricFieldStrengthSquared,
    ) -> UncertainArray[Area]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[VoltageSquared],
        other: UncertainArray[Power] | QuantityArray[Power] | Uncertain[Power] | Power,
    ) -> UncertainArray[Resistance]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[VoltageSquared],
        other: UncertainArray[Proportion]
        | QuantityArray[Proportion]
        | Uncertain[Proportion]
        | Proportion,
    ) -> UncertainArray[VoltageSquared]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[VoltageSquared],
        other: UncertainArray[Resistance]
        | QuantityArray[Resistance]
        | Uncertain[Resistance]
        | Resistance,
    ) -> UncertainArray[Power]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[VoltageSquared],
        other: UncertainArray[Voltage]
        | QuantityArray[Voltage]
        | Uncertain[Voltage]
        | Voltage,
    ) -> UncertainArray[Voltage]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[VoltageSquared],
        other: UncertainArray[VoltageSquared]
        | QuantityArray[VoltageSquared]
        | Uncertain[VoltageSquared]
        | VoltageSquared,
    ) -> UncertainArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Volume],
        other: UncertainArray[AmountOfSubstance]
        | QuantityArray[AmountOfSubstance]
        | Uncertain[AmountOfSubstance]
        | AmountOfSubstance,
    ) -> UncertainArray[MolarVolume]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Volume],
        other: UncertainArray[Area] | QuantityArray[Area] | Uncertain[Area] | Area,
    ) -> UncertainArray[Length]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Volume],
        other: UncertainArray[Length]
        | QuantityArray[Length]
        | Uncertain[Length]
        | Length,
    ) -> UncertainArray[Area]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Volume],
        other: UncertainArray[MolarVolume]
        | QuantityArray[MolarVolume]
        | Uncertain[MolarVolume]
        | MolarVolume,
    ) -> UncertainArray[AmountOfSubstance]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Volume],
        other: UncertainArray[Proportion]
        | QuantityArray[Proportion]
        | Uncertain[Proportion]
        | Proportion,
    ) -> UncertainArray[Volume]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Volume],
        other: UncertainArray[Time] | QuantityArray[Time] | Uncertain[Time] | Time,
    ) -> UncertainArray[VolumetricFlowRate]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Volume],
        other: UncertainArray[Volume]
        | QuantityArray[Volume]
        | Uncertain[Volume]
        | Volume,
    ) -> UncertainArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[Volume],
        other: UncertainArray[VolumetricFlowRate]
        | QuantityArray[VolumetricFlowRate]
        | Uncertain[VolumetricFlowRate]
        | VolumetricFlowRate,
    ) -> UncertainArray[Time]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[VolumeChargeDensity],
        other: UncertainArray[Density]
        | QuantityArray[Density]
        | Uncertain[Density]
        | Density,
    ) -> UncertainArray[SpecificCharge]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[VolumeChargeDensity],
        other: UncertainArray[ElectricalConductivity]
        | QuantityArray[ElectricalConductivity]
        | Uncertain[ElectricalConductivity]
        | ElectricalConductivity,
    ) -> UncertainArray[MagneticFluxDensity]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[VolumeChargeDensity],
        other: UncertainArray[MagneticFluxDensity]
        | QuantityArray[MagneticFluxDensity]
        | Uncertain[MagneticFluxDensity]
        | MagneticFluxDensity,
    ) -> UncertainArray[ElectricalConductivity]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[VolumeChargeDensity],
        other: UncertainArray[MolarCharge]
        | QuantityArray[MolarCharge]
        | Uncertain[MolarCharge]
        | MolarCharge,
    ) -> UncertainArray[MolarConcentration]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[VolumeChargeDensity],
        other: UncertainArray[MolarConcentration]
        | QuantityArray[MolarConcentration]
        | Uncertain[MolarConcentration]
        | MolarConcentration,
    ) -> UncertainArray[MolarCharge]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[VolumeChargeDensity],
        other: UncertainArray[Proportion]
        | QuantityArray[Proportion]
        | Uncertain[Proportion]
        | Proportion,
    ) -> UncertainArray[VolumeChargeDensity]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[VolumeChargeDensity],
        other: UncertainArray[SpecificCharge]
        | QuantityArray[SpecificCharge]
        | Uncertain[SpecificCharge]
        | SpecificCharge,
    ) -> UncertainArray[Density]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[VolumeChargeDensity],
        other: UncertainArray[VolumeChargeDensity]
        | QuantityArray[VolumeChargeDensity]
        | Uncertain[VolumeChargeDensity]
        | VolumeChargeDensity,
    ) -> UncertainArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[VolumetricFlowRate],
        other: UncertainArray[Area] | QuantityArray[Area] | Uncertain[Area] | Area,
    ) -> UncertainArray[Velocity]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[VolumetricFlowRate],
        other: UncertainArray[Frequency]
        | QuantityArray[Frequency]
        | Uncertain[Frequency]
        | Frequency,
    ) -> UncertainArray[Volume]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[VolumetricFlowRate],
        other: UncertainArray[KinematicViscosity]
        | QuantityArray[KinematicViscosity]
        | Uncertain[KinematicViscosity]
        | KinematicViscosity,
    ) -> UncertainArray[Length]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[VolumetricFlowRate],
        other: UncertainArray[Length]
        | QuantityArray[Length]
        | Uncertain[Length]
        | Length,
    ) -> UncertainArray[KinematicViscosity]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[VolumetricFlowRate],
        other: UncertainArray[MolarFlowRate]
        | QuantityArray[MolarFlowRate]
        | Uncertain[MolarFlowRate]
        | MolarFlowRate,
    ) -> UncertainArray[MolarVolume]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[VolumetricFlowRate],
        other: UncertainArray[MolarVolume]
        | QuantityArray[MolarVolume]
        | Uncertain[MolarVolume]
        | MolarVolume,
    ) -> UncertainArray[MolarFlowRate]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[VolumetricFlowRate],
        other: UncertainArray[Proportion]
        | QuantityArray[Proportion]
        | Uncertain[Proportion]
        | Proportion,
    ) -> UncertainArray[VolumetricFlowRate]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[VolumetricFlowRate],
        other: UncertainArray[Velocity]
        | QuantityArray[Velocity]
        | Uncertain[Velocity]
        | Velocity,
    ) -> UncertainArray[Area]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[VolumetricFlowRate],
        other: UncertainArray[Volume]
        | QuantityArray[Volume]
        | Uncertain[Volume]
        | Volume,
    ) -> UncertainArray[Frequency]: ...
    @overload
    def __truediv__(
        self: _UncertainArrayOperators[VolumetricFlowRate],
        other: UncertainArray[VolumetricFlowRate]
        | QuantityArray[VolumetricFlowRate]
        | Uncertain[VolumetricFlowRate]
        | VolumetricFlowRate,
    ) -> UncertainArray[Proportion]: ...
    @overload
    def __truediv__(self, other: Numeric | Proportion) -> Self: ...
    def __truediv__(self, other: Any) -> Any:
        return self._operate("__truediv__", other)
