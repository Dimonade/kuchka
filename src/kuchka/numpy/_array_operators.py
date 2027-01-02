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


class _QuantityArrayOperators(Generic[_LinearT]):
    """The operators of `QuantityArray`, implemented by its `_operate`."""

    __slots__ = ()

    def _operate(self, method: str, other: object) -> Any:
        """Return what the operator `method` gives with `other`."""
        raise NotImplementedError

    @overload
    def __mul__(
        self: _QuantityArrayOperators[AbsorbedDose],
        other: QuantityArray[Proportion] | Proportion,
    ) -> QuantityArray[AbsorbedDose]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[AbsorbedDoseRate],
        other: QuantityArray[Proportion] | Proportion,
    ) -> QuantityArray[AbsorbedDoseRate]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[AbsorbedDoseRate],
        other: QuantityArray[Time] | Time,
    ) -> QuantityArray[AbsorbedDose]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Acceleration],
        other: QuantityArray[DynamicViscosity] | DynamicViscosity,
    ) -> QuantityArray[HeatFlux]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Acceleration],
        other: QuantityArray[FirstMomentOfMass] | FirstMomentOfMass,
    ) -> QuantityArray[Energy]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Acceleration],
        other: QuantityArray[Frequency] | Frequency,
    ) -> QuantityArray[Jerk]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Acceleration],
        other: QuantityArray[FrequencySquared] | FrequencySquared,
    ) -> QuantityArray[Snap]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Acceleration],
        other: QuantityArray[Impulse] | QuantityArray[Momentum] | Impulse | Momentum,
    ) -> QuantityArray[Power]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Acceleration],
        other: QuantityArray[Length] | Length,
    ) -> QuantityArray[SpecificEnergy]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Acceleration], other: QuantityArray[Mass] | Mass
    ) -> QuantityArray[Force]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Acceleration],
        other: QuantityArray[Proportion] | Proportion,
    ) -> QuantityArray[Acceleration]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Acceleration], other: QuantityArray[Time] | Time
    ) -> QuantityArray[Velocity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Acceleration],
        other: QuantityArray[TimeSquared] | TimeSquared,
    ) -> QuantityArray[Length]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Acceleration],
        other: QuantityArray[Velocity] | Velocity,
    ) -> QuantityArray[SpecificPower]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Activity],
        other: QuantityArray[Proportion] | Proportion,
    ) -> QuantityArray[Activity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[ActivityConcentration],
        other: QuantityArray[Length] | Length,
    ) -> QuantityArray[SurfaceActivity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[ActivityConcentration],
        other: QuantityArray[Proportion] | Proportion,
    ) -> QuantityArray[ActivityConcentration]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[ActivityConcentration],
        other: QuantityArray[Volume] | Volume,
    ) -> QuantityArray[Activity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[ActivityConcentration],
        other: QuantityArray[VolumetricFlowRate] | VolumetricFlowRate,
    ) -> QuantityArray[FrequencySquared]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[AmountOfSubstance],
        other: QuantityArray[EntitiesPerAmount] | EntitiesPerAmount,
    ) -> NDArray[np.float64]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[AmountOfSubstance],
        other: QuantityArray[Frequency] | Frequency,
    ) -> QuantityArray[MolarFlowRate]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[AmountOfSubstance],
        other: QuantityArray[MolarCharge] | MolarCharge,
    ) -> QuantityArray[Charge]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[AmountOfSubstance],
        other: QuantityArray[MolarEnergy] | MolarEnergy,
    ) -> QuantityArray[Energy]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[AmountOfSubstance],
        other: QuantityArray[MolarEntropy] | MolarEntropy,
    ) -> QuantityArray[Entropy]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[AmountOfSubstance],
        other: QuantityArray[MolarHeatCapacity] | MolarHeatCapacity,
    ) -> QuantityArray[HeatCapacity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[AmountOfSubstance],
        other: QuantityArray[MolarMass] | MolarMass,
    ) -> QuantityArray[Mass]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[AmountOfSubstance],
        other: QuantityArray[MolarVolume] | MolarVolume,
    ) -> QuantityArray[Volume]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[AmountOfSubstance],
        other: QuantityArray[Proportion] | Proportion,
    ) -> QuantityArray[AmountOfSubstance]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[AngularAcceleration],
        other: QuantityArray[AngularDisplacement] | AngularDisplacement,
    ) -> QuantityArray[AngularVelocitySquared]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[AngularAcceleration],
        other: QuantityArray[AngularMomentum] | AngularMomentum,
    ) -> QuantityArray[Power]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[AngularAcceleration],
        other: QuantityArray[Frequency] | Frequency,
    ) -> QuantityArray[AngularJerk]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[AngularAcceleration],
        other: QuantityArray[Length] | Length,
    ) -> QuantityArray[Acceleration]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[AngularAcceleration],
        other: QuantityArray[MomentOfInertia] | MomentOfInertia,
    ) -> QuantityArray[Torque]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[AngularAcceleration],
        other: QuantityArray[Proportion] | Proportion,
    ) -> QuantityArray[AngularAcceleration]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[AngularAcceleration],
        other: QuantityArray[Time] | Time,
    ) -> QuantityArray[AngularVelocity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[AngularAcceleration],
        other: QuantityArray[TimeSquared] | TimeSquared,
    ) -> QuantityArray[AngularDisplacement]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[AngularDisplacement],
        other: QuantityArray[AngularAcceleration] | AngularAcceleration,
    ) -> QuantityArray[AngularVelocitySquared]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[AngularDisplacement],
        other: QuantityArray[Frequency] | Frequency,
    ) -> QuantityArray[AngularVelocity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[AngularDisplacement],
        other: QuantityArray[FrequencySquared] | FrequencySquared,
    ) -> QuantityArray[AngularAcceleration]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[AngularDisplacement],
        other: QuantityArray[Length] | Length,
    ) -> QuantityArray[Length]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[AngularDisplacement],
        other: QuantityArray[Proportion] | Proportion,
    ) -> QuantityArray[AngularDisplacement]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[AngularDisplacement],
        other: QuantityArray[Torque] | Torque,
    ) -> QuantityArray[Energy]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[AngularJerk],
        other: QuantityArray[Length] | Length,
    ) -> QuantityArray[Jerk]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[AngularJerk],
        other: QuantityArray[Proportion] | Proportion,
    ) -> QuantityArray[AngularJerk]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[AngularJerk], other: QuantityArray[Time] | Time
    ) -> QuantityArray[AngularAcceleration]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[AngularJerk],
        other: QuantityArray[TimeCubed] | TimeCubed,
    ) -> QuantityArray[AngularDisplacement]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[AngularJerk],
        other: QuantityArray[TimeSquared] | TimeSquared,
    ) -> QuantityArray[AngularVelocity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[AngularMomentum],
        other: QuantityArray[AngularAcceleration] | AngularAcceleration,
    ) -> QuantityArray[Power]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[AngularMomentum],
        other: QuantityArray[AngularVelocity] | AngularVelocity,
    ) -> QuantityArray[Energy]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[AngularMomentum],
        other: QuantityArray[Frequency] | Frequency,
    ) -> QuantityArray[Torque]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[AngularMomentum],
        other: QuantityArray[Proportion] | Proportion,
    ) -> QuantityArray[AngularMomentum]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[AngularVelocity],
        other: QuantityArray[AngularMomentum] | AngularMomentum,
    ) -> QuantityArray[Energy]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[AngularVelocity],
        other: QuantityArray[AngularVelocity] | AngularVelocity,
    ) -> QuantityArray[AngularVelocitySquared]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[AngularVelocity],
        other: QuantityArray[FirstMomentOfMass] | FirstMomentOfMass,
    ) -> QuantityArray[Momentum]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[AngularVelocity],
        other: QuantityArray[Frequency] | Frequency,
    ) -> QuantityArray[AngularAcceleration]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[AngularVelocity],
        other: QuantityArray[FrequencySquared] | FrequencySquared,
    ) -> QuantityArray[AngularJerk]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[AngularVelocity],
        other: QuantityArray[Length] | Length,
    ) -> QuantityArray[Velocity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[AngularVelocity],
        other: QuantityArray[MomentOfInertia] | MomentOfInertia,
    ) -> QuantityArray[AngularMomentum]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[AngularVelocity],
        other: QuantityArray[Momentum] | Momentum,
    ) -> QuantityArray[Force]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[AngularVelocity],
        other: QuantityArray[Proportion] | Proportion,
    ) -> QuantityArray[AngularVelocity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[AngularVelocity],
        other: QuantityArray[Time] | Time,
    ) -> QuantityArray[AngularDisplacement]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[AngularVelocity],
        other: QuantityArray[Torque] | Torque,
    ) -> QuantityArray[Power]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[AngularVelocity],
        other: QuantityArray[Velocity] | Velocity,
    ) -> QuantityArray[Acceleration]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[AngularVelocitySquared],
        other: QuantityArray[Length] | Length,
    ) -> QuantityArray[Acceleration]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[AngularVelocitySquared],
        other: QuantityArray[MomentOfInertia] | MomentOfInertia,
    ) -> QuantityArray[Energy]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[AngularVelocitySquared],
        other: QuantityArray[Proportion] | Proportion,
    ) -> QuantityArray[AngularVelocitySquared]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[ApparentPower],
        other: QuantityArray[Proportion] | Proportion,
    ) -> QuantityArray[ApparentPower]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Area],
        other: QuantityArray[CurrentDensity] | CurrentDensity,
    ) -> QuantityArray[Current]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Area],
        other: QuantityArray[ElectricFieldStrengthSquared]
        | ElectricFieldStrengthSquared,
    ) -> QuantityArray[VoltageSquared]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Area],
        other: QuantityArray[ElectricFluxDensity]
        | QuantityArray[SurfaceChargeDensity]
        | ElectricFluxDensity
        | SurfaceChargeDensity,
    ) -> QuantityArray[Charge]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Area],
        other: QuantityArray[EnergyDensity]
        | QuantityArray[Pressure]
        | EnergyDensity
        | Pressure,
    ) -> QuantityArray[Force]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Area],
        other: QuantityArray[Fluence]
        | QuantityArray[SurfaceTension]
        | Fluence
        | SurfaceTension,
    ) -> QuantityArray[Energy]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Area], other: QuantityArray[Frequency] | Frequency
    ) -> QuantityArray[KinematicViscosity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Area], other: QuantityArray[HeatFlux] | HeatFlux
    ) -> QuantityArray[Power]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Area],
        other: QuantityArray[Illuminance] | Illuminance,
    ) -> QuantityArray[LuminousFlux]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Area], other: QuantityArray[Length] | Length
    ) -> QuantityArray[Volume]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Area], other: QuantityArray[Luminance] | Luminance
    ) -> QuantityArray[LuminousIntensity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Area],
        other: QuantityArray[LuminousExposure] | LuminousExposure,
    ) -> QuantityArray[LuminousEnergy]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Area],
        other: QuantityArray[MagneticFluxDensity] | MagneticFluxDensity,
    ) -> QuantityArray[MagneticFlux]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Area], other: QuantityArray[Mass] | Mass
    ) -> QuantityArray[MomentOfInertia]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Area],
        other: QuantityArray[Proportion] | Proportion,
    ) -> QuantityArray[Area]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Area],
        other: QuantityArray[ReciprocalArea] | ReciprocalArea,
    ) -> NDArray[np.float64]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Area],
        other: QuantityArray[ResistancePerLength] | ResistancePerLength,
    ) -> QuantityArray[ElectricalResistivity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Area],
        other: QuantityArray[SurfaceActivity] | SurfaceActivity,
    ) -> QuantityArray[Activity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Area],
        other: QuantityArray[TemperatureGradient] | TemperatureGradient,
    ) -> QuantityArray[LengthTemperature]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Area], other: QuantityArray[Velocity] | Velocity
    ) -> QuantityArray[VolumetricFlowRate]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Area],
        other: QuantityArray[VolumeChargeDensity] | VolumeChargeDensity,
    ) -> QuantityArray[LinearChargeDensity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[BaudRate],
        other: QuantityArray[Proportion] | Proportion,
    ) -> QuantityArray[BaudRate]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[BaudRate], other: QuantityArray[Time] | Time
    ) -> NDArray[np.float64]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Capacitance],
        other: QuantityArray[ElectricFieldStrength] | ElectricFieldStrength,
    ) -> QuantityArray[LinearChargeDensity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Capacitance],
        other: QuantityArray[ElectricFieldStrengthSquared]
        | ElectricFieldStrengthSquared,
    ) -> QuantityArray[SurfaceTension]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Capacitance],
        other: QuantityArray[Frequency] | Frequency,
    ) -> QuantityArray[Conductance]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Capacitance],
        other: QuantityArray[Inductance] | Inductance,
    ) -> QuantityArray[TimeSquared]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Capacitance],
        other: QuantityArray[Proportion] | Proportion,
    ) -> QuantityArray[Capacitance]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Capacitance],
        other: QuantityArray[Resistance] | Resistance,
    ) -> QuantityArray[Time]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Capacitance],
        other: QuantityArray[Voltage] | Voltage,
    ) -> QuantityArray[Charge]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Capacitance],
        other: QuantityArray[VoltageSquared] | VoltageSquared,
    ) -> QuantityArray[Energy]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[CatalyticActivity],
        other: QuantityArray[Proportion] | Proportion,
    ) -> QuantityArray[CatalyticActivity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Charge],
        other: QuantityArray[ElectricFieldStrength] | ElectricFieldStrength,
    ) -> QuantityArray[Force]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Charge],
        other: QuantityArray[EntitiesPerAmount] | EntitiesPerAmount,
    ) -> QuantityArray[MolarCharge]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Charge],
        other: QuantityArray[Frequency] | Frequency,
    ) -> QuantityArray[Current]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Charge],
        other: QuantityArray[MagneticFluxDensity] | MagneticFluxDensity,
    ) -> QuantityArray[MassFlowRate]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Charge],
        other: QuantityArray[Proportion] | Proportion,
    ) -> QuantityArray[Charge]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Charge],
        other: QuantityArray[ReciprocalArea] | ReciprocalArea,
    ) -> QuantityArray[SurfaceChargeDensity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Charge],
        other: QuantityArray[Resistance] | Resistance,
    ) -> QuantityArray[MagneticFlux]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Charge],
        other: QuantityArray[SpecificActivity] | SpecificActivity,
    ) -> QuantityArray[SpecificCurrent]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Charge],
        other: QuantityArray[SurfaceActivity] | SurfaceActivity,
    ) -> QuantityArray[CurrentDensity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Charge], other: QuantityArray[Voltage] | Voltage
    ) -> QuantityArray[Energy]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Conductance],
        other: QuantityArray[ElectricFieldStrength] | ElectricFieldStrength,
    ) -> QuantityArray[MagneticFieldStrength]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Conductance],
        other: QuantityArray[ElectricFieldStrengthSquared]
        | ElectricFieldStrengthSquared,
    ) -> QuantityArray[HeatFlux]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Conductance],
        other: QuantityArray[ElectricalResistivity] | ElectricalResistivity,
    ) -> QuantityArray[Length]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Conductance],
        other: QuantityArray[Inductance] | Inductance,
    ) -> QuantityArray[Time]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Conductance],
        other: QuantityArray[MagneticFlux] | MagneticFlux,
    ) -> QuantityArray[Charge]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Conductance],
        other: QuantityArray[MagneticFluxDensity] | MagneticFluxDensity,
    ) -> QuantityArray[SurfaceChargeDensity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Conductance], other: QuantityArray[Power] | Power
    ) -> QuantityArray[CurrentSquared]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Conductance],
        other: QuantityArray[Proportion] | Proportion,
    ) -> QuantityArray[Conductance]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Conductance],
        other: QuantityArray[Resistance] | Resistance,
    ) -> NDArray[np.float64]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Conductance], other: QuantityArray[Time] | Time
    ) -> QuantityArray[Capacitance]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Conductance],
        other: QuantityArray[Voltage] | Voltage,
    ) -> QuantityArray[Current]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Conductance],
        other: QuantityArray[VoltageSquared] | VoltageSquared,
    ) -> QuantityArray[Power]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Current], other: QuantityArray[Current] | Current
    ) -> QuantityArray[CurrentSquared]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Current],
        other: QuantityArray[Inductance] | Inductance,
    ) -> QuantityArray[MagneticFlux]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Current],
        other: QuantityArray[MagneticFlux] | MagneticFlux,
    ) -> QuantityArray[Energy]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Current],
        other: QuantityArray[MagneticFluxDensity] | MagneticFluxDensity,
    ) -> QuantityArray[SurfaceTension]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Current],
        other: QuantityArray[Proportion] | Proportion,
    ) -> QuantityArray[Current]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Current],
        other: QuantityArray[ReciprocalArea] | ReciprocalArea,
    ) -> QuantityArray[CurrentDensity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Current],
        other: QuantityArray[Resistance] | Resistance,
    ) -> QuantityArray[Voltage]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Current],
        other: QuantityArray[ResistancePerLength] | ResistancePerLength,
    ) -> QuantityArray[ElectricFieldStrength]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Current], other: QuantityArray[Time] | Time
    ) -> QuantityArray[Charge]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Current], other: QuantityArray[Voltage] | Voltage
    ) -> QuantityArray[Power]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[CurrentDensity], other: QuantityArray[Area] | Area
    ) -> QuantityArray[Current]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[CurrentDensity],
        other: QuantityArray[ElectricalResistivity] | ElectricalResistivity,
    ) -> QuantityArray[ElectricFieldStrength]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[CurrentDensity],
        other: QuantityArray[Inductance] | Inductance,
    ) -> QuantityArray[MagneticFluxDensity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[CurrentDensity],
        other: QuantityArray[Length] | Length,
    ) -> QuantityArray[MagneticFieldStrength]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[CurrentDensity],
        other: QuantityArray[MagneticFlux] | MagneticFlux,
    ) -> QuantityArray[SurfaceTension]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[CurrentDensity],
        other: QuantityArray[Proportion] | Proportion,
    ) -> QuantityArray[CurrentDensity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[CurrentDensity], other: QuantityArray[Time] | Time
    ) -> QuantityArray[SurfaceChargeDensity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[CurrentDensity],
        other: QuantityArray[Voltage] | Voltage,
    ) -> QuantityArray[HeatFlux]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[CurrentSquared],
        other: QuantityArray[Inductance] | Inductance,
    ) -> QuantityArray[Energy]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[CurrentSquared],
        other: QuantityArray[Permeability] | Permeability,
    ) -> QuantityArray[Force]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[CurrentSquared],
        other: QuantityArray[Proportion] | Proportion,
    ) -> QuantityArray[CurrentSquared]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[CurrentSquared],
        other: QuantityArray[Resistance] | Resistance,
    ) -> QuantityArray[Power]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Data], other: QuantityArray[Frequency] | Frequency
    ) -> QuantityArray[DataRate]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Data],
        other: QuantityArray[Proportion] | Proportion,
    ) -> QuantityArray[Data]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[DataRate],
        other: QuantityArray[Proportion] | Proportion,
    ) -> QuantityArray[DataRate]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[DataRate], other: QuantityArray[Time] | Time
    ) -> QuantityArray[Data]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Density],
        other: QuantityArray[KinematicViscosity] | KinematicViscosity,
    ) -> QuantityArray[DynamicViscosity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Density],
        other: QuantityArray[Molality] | Molality,
    ) -> QuantityArray[MolarConcentration]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Density],
        other: QuantityArray[MolarVolume] | MolarVolume,
    ) -> QuantityArray[MolarMass]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Density],
        other: QuantityArray[Proportion] | Proportion,
    ) -> QuantityArray[Density]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Density],
        other: QuantityArray[SpecificActivity] | SpecificActivity,
    ) -> QuantityArray[ActivityConcentration]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Density],
        other: QuantityArray[SpecificCharge] | SpecificCharge,
    ) -> QuantityArray[VolumeChargeDensity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Density],
        other: QuantityArray[SpecificEnergy] | SpecificEnergy,
    ) -> QuantityArray[EnergyDensity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Density],
        other: QuantityArray[VelocitySquared] | VelocitySquared,
    ) -> QuantityArray[Pressure]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Density], other: QuantityArray[Volume] | Volume
    ) -> QuantityArray[Mass]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Density],
        other: QuantityArray[VolumetricFlowRate] | VolumetricFlowRate,
    ) -> QuantityArray[MassFlowRate]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[DynamicViscosity],
        other: QuantityArray[Acceleration] | Acceleration,
    ) -> QuantityArray[HeatFlux]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[DynamicViscosity],
        other: QuantityArray[Frequency] | Frequency,
    ) -> QuantityArray[Stress]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[DynamicViscosity],
        other: QuantityArray[KinematicViscosity] | KinematicViscosity,
    ) -> QuantityArray[Force]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[DynamicViscosity],
        other: QuantityArray[Length] | Length,
    ) -> QuantityArray[MassFlowRate]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[DynamicViscosity],
        other: QuantityArray[Proportion] | Proportion,
    ) -> QuantityArray[DynamicViscosity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[DynamicViscosity],
        other: QuantityArray[SpecificCharge] | SpecificCharge,
    ) -> QuantityArray[MagneticFieldStrength]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[DynamicViscosity],
        other: QuantityArray[SpecificHeatCapacity] | SpecificHeatCapacity,
    ) -> QuantityArray[ThermalConductivity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[DynamicViscosity],
        other: QuantityArray[Velocity] | Velocity,
    ) -> QuantityArray[SurfaceTension]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[DynamicViscosity],
        other: QuantityArray[VolumetricFlowRate] | VolumetricFlowRate,
    ) -> QuantityArray[Energy]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[ElectricFieldStrength],
        other: QuantityArray[Capacitance] | Capacitance,
    ) -> QuantityArray[LinearChargeDensity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[ElectricFieldStrength],
        other: QuantityArray[Charge] | Charge,
    ) -> QuantityArray[Force]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[ElectricFieldStrength],
        other: QuantityArray[Conductance] | Conductance,
    ) -> QuantityArray[MagneticFieldStrength]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[ElectricFieldStrength],
        other: QuantityArray[ElectricFieldStrength] | ElectricFieldStrength,
    ) -> QuantityArray[ElectricFieldStrengthSquared]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[ElectricFieldStrength],
        other: QuantityArray[ElectricFluxDensity] | ElectricFluxDensity,
    ) -> QuantityArray[EnergyDensity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[ElectricFieldStrength],
        other: QuantityArray[ElectricalConductivity] | ElectricalConductivity,
    ) -> QuantityArray[CurrentDensity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[ElectricFieldStrength],
        other: QuantityArray[Length] | Length,
    ) -> QuantityArray[Voltage]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[ElectricFieldStrength],
        other: QuantityArray[LinearChargeDensity] | LinearChargeDensity,
    ) -> QuantityArray[SurfaceTension]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[ElectricFieldStrength],
        other: QuantityArray[MagneticFieldStrength] | MagneticFieldStrength,
    ) -> QuantityArray[HeatFlux]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[ElectricFieldStrength],
        other: QuantityArray[Permittivity] | Permittivity,
    ) -> QuantityArray[ElectricFluxDensity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[ElectricFieldStrength],
        other: QuantityArray[Proportion] | Proportion,
    ) -> QuantityArray[ElectricFieldStrength]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[ElectricFieldStrength],
        other: QuantityArray[SpecificCharge] | SpecificCharge,
    ) -> QuantityArray[Acceleration]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[ElectricFieldStrength],
        other: QuantityArray[SpecificCurrent] | SpecificCurrent,
    ) -> QuantityArray[Jerk]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[ElectricFieldStrengthSquared],
        other: QuantityArray[Area] | Area,
    ) -> QuantityArray[VoltageSquared]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[ElectricFieldStrengthSquared],
        other: QuantityArray[Capacitance] | Capacitance,
    ) -> QuantityArray[SurfaceTension]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[ElectricFieldStrengthSquared],
        other: QuantityArray[Conductance] | Conductance,
    ) -> QuantityArray[HeatFlux]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[ElectricFieldStrengthSquared],
        other: QuantityArray[Permittivity] | Permittivity,
    ) -> QuantityArray[EnergyDensity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[ElectricFieldStrengthSquared],
        other: QuantityArray[Proportion] | Proportion,
    ) -> QuantityArray[ElectricFieldStrengthSquared]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[ElectricFluxDensity],
        other: QuantityArray[Area] | Area,
    ) -> QuantityArray[Charge]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[ElectricFluxDensity],
        other: QuantityArray[ElectricFieldStrength] | ElectricFieldStrength,
    ) -> QuantityArray[EnergyDensity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[ElectricFluxDensity],
        other: QuantityArray[Proportion] | Proportion,
    ) -> QuantityArray[ElectricFluxDensity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[ElectricalConductivity],
        other: QuantityArray[ElectricFieldStrength] | ElectricFieldStrength,
    ) -> QuantityArray[CurrentDensity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[ElectricalConductivity],
        other: QuantityArray[ElectricalResistivity] | ElectricalResistivity,
    ) -> NDArray[np.float64]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[ElectricalConductivity],
        other: QuantityArray[Length] | Length,
    ) -> QuantityArray[Conductance]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[ElectricalConductivity],
        other: QuantityArray[MagneticFlux] | MagneticFlux,
    ) -> QuantityArray[LinearChargeDensity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[ElectricalConductivity],
        other: QuantityArray[MagneticFluxDensity] | MagneticFluxDensity,
    ) -> QuantityArray[VolumeChargeDensity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[ElectricalConductivity],
        other: QuantityArray[Proportion] | Proportion,
    ) -> QuantityArray[ElectricalConductivity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[ElectricalConductivity],
        other: QuantityArray[ResistancePerLength] | ResistancePerLength,
    ) -> QuantityArray[ReciprocalArea]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[ElectricalConductivity],
        other: QuantityArray[Time] | Time,
    ) -> QuantityArray[Permittivity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[ElectricalConductivity],
        other: QuantityArray[Voltage] | Voltage,
    ) -> QuantityArray[MagneticFieldStrength]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[ElectricalResistivity],
        other: QuantityArray[Conductance] | Conductance,
    ) -> QuantityArray[Length]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[ElectricalResistivity],
        other: QuantityArray[CurrentDensity] | CurrentDensity,
    ) -> QuantityArray[ElectricFieldStrength]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[ElectricalResistivity],
        other: QuantityArray[ElectricalConductivity] | ElectricalConductivity,
    ) -> NDArray[np.float64]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[ElectricalResistivity],
        other: QuantityArray[LinearChargeDensity] | LinearChargeDensity,
    ) -> QuantityArray[MagneticFlux]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[ElectricalResistivity],
        other: QuantityArray[MagneticFieldStrength] | MagneticFieldStrength,
    ) -> QuantityArray[Voltage]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[ElectricalResistivity],
        other: QuantityArray[Permittivity] | Permittivity,
    ) -> QuantityArray[Time]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[ElectricalResistivity],
        other: QuantityArray[Proportion] | Proportion,
    ) -> QuantityArray[ElectricalResistivity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[ElectricalResistivity],
        other: QuantityArray[ReciprocalArea] | ReciprocalArea,
    ) -> QuantityArray[ResistancePerLength]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[ElectricalResistivity],
        other: QuantityArray[VolumeChargeDensity] | VolumeChargeDensity,
    ) -> QuantityArray[MagneticFluxDensity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Energy],
        other: QuantityArray[EntitiesPerAmount] | EntitiesPerAmount,
    ) -> QuantityArray[MolarEnergy]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Energy],
        other: QuantityArray[Frequency] | Frequency,
    ) -> QuantityArray[Power]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Energy],
        other: QuantityArray[LuminousEfficacy] | LuminousEfficacy,
    ) -> QuantityArray[LuminousEnergy]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Energy],
        other: QuantityArray[Proportion] | Proportion,
    ) -> QuantityArray[Energy]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Energy],
        other: QuantityArray[ReciprocalArea] | ReciprocalArea,
    ) -> QuantityArray[SurfaceTension]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Energy],
        other: QuantityArray[ReciprocalTemperature] | ReciprocalTemperature,
    ) -> QuantityArray[HeatCapacity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Energy],
        other: QuantityArray[SpecificActivity] | SpecificActivity,
    ) -> QuantityArray[SpecificPower]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Energy],
        other: QuantityArray[SurfaceActivity] | SurfaceActivity,
    ) -> QuantityArray[HeatFlux]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[EnergyDensity], other: QuantityArray[Area] | Area
    ) -> QuantityArray[Force]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[EnergyDensity],
        other: QuantityArray[Length] | Length,
    ) -> QuantityArray[SurfaceTension]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[EnergyDensity],
        other: QuantityArray[MolarVolume] | MolarVolume,
    ) -> QuantityArray[MolarEnergy]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[EnergyDensity],
        other: QuantityArray[Proportion] | Proportion,
    ) -> QuantityArray[EnergyDensity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[EnergyDensity], other: QuantityArray[Time] | Time
    ) -> QuantityArray[DynamicViscosity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[EnergyDensity],
        other: QuantityArray[Velocity] | Velocity,
    ) -> QuantityArray[HeatFlux]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[EnergyDensity],
        other: QuantityArray[Volume] | Volume,
    ) -> QuantityArray[Energy]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[EnergyDensity],
        other: QuantityArray[VolumetricFlowRate] | VolumetricFlowRate,
    ) -> QuantityArray[Power]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[EntitiesPerAmount],
        other: QuantityArray[AmountOfSubstance] | AmountOfSubstance,
    ) -> NDArray[np.float64]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[EntitiesPerAmount],
        other: QuantityArray[Charge] | Charge,
    ) -> QuantityArray[MolarCharge]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[EntitiesPerAmount],
        other: QuantityArray[Energy] | Energy,
    ) -> QuantityArray[MolarEnergy]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[EntitiesPerAmount],
        other: QuantityArray[Entropy] | Entropy,
    ) -> QuantityArray[MolarEntropy]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[EntitiesPerAmount],
        other: QuantityArray[HeatCapacity] | HeatCapacity,
    ) -> QuantityArray[MolarHeatCapacity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[EntitiesPerAmount],
        other: QuantityArray[Mass] | Mass,
    ) -> QuantityArray[MolarMass]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[EntitiesPerAmount],
        other: QuantityArray[MolarFlowRate] | MolarFlowRate,
    ) -> QuantityArray[Frequency]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[EntitiesPerAmount],
        other: QuantityArray[Proportion] | Proportion,
    ) -> QuantityArray[EntitiesPerAmount]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[EntitiesPerAmount],
        other: QuantityArray[Volume] | Volume,
    ) -> QuantityArray[MolarVolume]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Entropy],
        other: QuantityArray[EntitiesPerAmount] | EntitiesPerAmount,
    ) -> QuantityArray[MolarEntropy]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Entropy],
        other: QuantityArray[Proportion] | Proportion,
    ) -> QuantityArray[Entropy]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[EquivalentDose],
        other: QuantityArray[Proportion] | Proportion,
    ) -> QuantityArray[EquivalentDose]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[EquivalentDoseRate],
        other: QuantityArray[Proportion] | Proportion,
    ) -> QuantityArray[EquivalentDoseRate]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[EquivalentDoseRate],
        other: QuantityArray[Time] | Time,
    ) -> QuantityArray[EquivalentDose]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Exposure],
        other: QuantityArray[Proportion] | Proportion,
    ) -> QuantityArray[Exposure]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[ExposureRate],
        other: QuantityArray[Proportion] | Proportion,
    ) -> QuantityArray[ExposureRate]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[ExposureRate], other: QuantityArray[Time] | Time
    ) -> QuantityArray[Exposure]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[FirstMomentOfMass],
        other: QuantityArray[Acceleration] | Acceleration,
    ) -> QuantityArray[Energy]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[FirstMomentOfMass],
        other: QuantityArray[AngularVelocity] | AngularVelocity,
    ) -> QuantityArray[Momentum]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[FirstMomentOfMass],
        other: QuantityArray[FrequencySquared] | FrequencySquared,
    ) -> QuantityArray[Force]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[FirstMomentOfMass],
        other: QuantityArray[Jerk] | Jerk,
    ) -> QuantityArray[Power]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[FirstMomentOfMass],
        other: QuantityArray[Length] | Length,
    ) -> QuantityArray[MomentOfInertia]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[FirstMomentOfMass],
        other: QuantityArray[Proportion] | Proportion,
    ) -> QuantityArray[FirstMomentOfMass]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[FirstMomentOfMass],
        other: QuantityArray[SpecificActivity] | SpecificActivity,
    ) -> QuantityArray[Velocity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[FirstMomentOfMass],
        other: QuantityArray[SurfaceActivity] | SurfaceActivity,
    ) -> QuantityArray[DynamicViscosity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Fluence], other: QuantityArray[Area] | Area
    ) -> QuantityArray[Energy]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Fluence],
        other: QuantityArray[Proportion] | Proportion,
    ) -> QuantityArray[Fluence]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Force], other: QuantityArray[Length] | Length
    ) -> QuantityArray[Energy]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Force],
        other: QuantityArray[Proportion] | Proportion,
    ) -> QuantityArray[Force]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Force],
        other: QuantityArray[SpecificActivity] | SpecificActivity,
    ) -> QuantityArray[Jerk]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Force], other: QuantityArray[Time] | Time
    ) -> QuantityArray[Impulse]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Force],
        other: QuantityArray[TimeSquared] | TimeSquared,
    ) -> QuantityArray[FirstMomentOfMass]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Force], other: QuantityArray[Velocity] | Velocity
    ) -> QuantityArray[Power]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Frequency],
        other: QuantityArray[Acceleration] | Acceleration,
    ) -> QuantityArray[Jerk]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Frequency],
        other: QuantityArray[AmountOfSubstance] | AmountOfSubstance,
    ) -> QuantityArray[MolarFlowRate]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Frequency],
        other: QuantityArray[AngularAcceleration] | AngularAcceleration,
    ) -> QuantityArray[AngularJerk]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Frequency],
        other: QuantityArray[AngularDisplacement] | AngularDisplacement,
    ) -> QuantityArray[AngularVelocity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Frequency],
        other: QuantityArray[AngularMomentum] | AngularMomentum,
    ) -> QuantityArray[Torque]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Frequency],
        other: QuantityArray[AngularVelocity] | AngularVelocity,
    ) -> QuantityArray[AngularAcceleration]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Frequency], other: QuantityArray[Area] | Area
    ) -> QuantityArray[KinematicViscosity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Frequency],
        other: QuantityArray[Capacitance] | Capacitance,
    ) -> QuantityArray[Conductance]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Frequency], other: QuantityArray[Charge] | Charge
    ) -> QuantityArray[Current]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Frequency], other: QuantityArray[Data] | Data
    ) -> QuantityArray[DataRate]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Frequency],
        other: QuantityArray[DynamicViscosity] | DynamicViscosity,
    ) -> QuantityArray[Stress]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Frequency], other: QuantityArray[Energy] | Energy
    ) -> QuantityArray[Power]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Frequency],
        other: QuantityArray[Frequency] | Frequency,
    ) -> QuantityArray[FrequencySquared]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Frequency],
        other: QuantityArray[HeatCapacity] | HeatCapacity,
    ) -> QuantityArray[ThermalConductance]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Frequency],
        other: QuantityArray[Impulse] | QuantityArray[Momentum] | Impulse | Momentum,
    ) -> QuantityArray[Force]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Frequency],
        other: QuantityArray[Inductance] | Inductance,
    ) -> QuantityArray[Resistance]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Frequency], other: QuantityArray[Jerk] | Jerk
    ) -> QuantityArray[Snap]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Frequency], other: QuantityArray[Length] | Length
    ) -> QuantityArray[Velocity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Frequency],
        other: QuantityArray[LinearChargeDensity] | LinearChargeDensity,
    ) -> QuantityArray[MagneticFieldStrength]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Frequency],
        other: QuantityArray[LuminousEnergy] | LuminousEnergy,
    ) -> QuantityArray[LuminousFlux]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Frequency],
        other: QuantityArray[LuminousExposure] | LuminousExposure,
    ) -> QuantityArray[Illuminance]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Frequency],
        other: QuantityArray[MagneticFlux] | MagneticFlux,
    ) -> QuantityArray[Voltage]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Frequency], other: QuantityArray[Mass] | Mass
    ) -> QuantityArray[MassFlowRate]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Frequency],
        other: QuantityArray[MassFlowRate] | MassFlowRate,
    ) -> QuantityArray[SurfaceTension]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Frequency],
        other: QuantityArray[Permeability] | Permeability,
    ) -> QuantityArray[ResistancePerLength]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Frequency],
        other: QuantityArray[Permittivity] | Permittivity,
    ) -> QuantityArray[ElectricalConductivity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Frequency],
        other: QuantityArray[Proportion] | Proportion,
    ) -> QuantityArray[Frequency]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Frequency],
        other: QuantityArray[ReciprocalArea] | ReciprocalArea,
    ) -> QuantityArray[SurfaceActivity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Frequency],
        other: QuantityArray[SpecificCharge] | SpecificCharge,
    ) -> QuantityArray[SpecificCurrent]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Frequency],
        other: QuantityArray[SpecificEnergy]
        | QuantityArray[VelocitySquared]
        | SpecificEnergy
        | VelocitySquared,
    ) -> QuantityArray[SpecificPower]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Frequency],
        other: QuantityArray[SurfaceChargeDensity] | SurfaceChargeDensity,
    ) -> QuantityArray[CurrentDensity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Frequency],
        other: QuantityArray[SurfaceTension] | SurfaceTension,
    ) -> QuantityArray[HeatFlux]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Frequency],
        other: QuantityArray[TemperatureDelta] | TemperatureDelta,
    ) -> QuantityArray[HeatingRate]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Frequency], other: QuantityArray[Time] | Time
    ) -> NDArray[np.float64]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Frequency],
        other: QuantityArray[TimeCubed] | TimeCubed,
    ) -> QuantityArray[TimeSquared]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Frequency],
        other: QuantityArray[TimeFourthPower] | TimeFourthPower,
    ) -> QuantityArray[TimeCubed]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Frequency],
        other: QuantityArray[TimeSquared] | TimeSquared,
    ) -> QuantityArray[Time]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Frequency],
        other: QuantityArray[Velocity] | Velocity,
    ) -> QuantityArray[Acceleration]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Frequency], other: QuantityArray[Volume] | Volume
    ) -> QuantityArray[VolumetricFlowRate]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[FrequencyDrift],
        other: QuantityArray[Length] | Length,
    ) -> QuantityArray[Acceleration]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[FrequencyDrift],
        other: QuantityArray[Proportion] | Proportion,
    ) -> QuantityArray[FrequencyDrift]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[FrequencyDrift], other: QuantityArray[Time] | Time
    ) -> QuantityArray[Frequency]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[FrequencySquared],
        other: QuantityArray[Acceleration] | Acceleration,
    ) -> QuantityArray[Snap]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[FrequencySquared],
        other: QuantityArray[AngularDisplacement] | AngularDisplacement,
    ) -> QuantityArray[AngularAcceleration]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[FrequencySquared],
        other: QuantityArray[AngularVelocity] | AngularVelocity,
    ) -> QuantityArray[AngularJerk]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[FrequencySquared],
        other: QuantityArray[FirstMomentOfMass] | FirstMomentOfMass,
    ) -> QuantityArray[Force]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[FrequencySquared],
        other: QuantityArray[KinematicViscosity] | KinematicViscosity,
    ) -> QuantityArray[SpecificPower]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[FrequencySquared],
        other: QuantityArray[Length] | Length,
    ) -> QuantityArray[Acceleration]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[FrequencySquared],
        other: QuantityArray[Mass] | Mass,
    ) -> QuantityArray[SurfaceTension]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[FrequencySquared],
        other: QuantityArray[MassFlowRate] | MassFlowRate,
    ) -> QuantityArray[HeatFlux]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[FrequencySquared],
        other: QuantityArray[Proportion] | Proportion,
    ) -> QuantityArray[FrequencySquared]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[FrequencySquared],
        other: QuantityArray[Time] | Time,
    ) -> QuantityArray[Frequency]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[FrequencySquared],
        other: QuantityArray[TimeCubed] | TimeCubed,
    ) -> QuantityArray[Time]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[FrequencySquared],
        other: QuantityArray[TimeFourthPower] | TimeFourthPower,
    ) -> QuantityArray[TimeSquared]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[FrequencySquared],
        other: QuantityArray[TimeSquared] | TimeSquared,
    ) -> NDArray[np.float64]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[FrequencySquared],
        other: QuantityArray[Velocity] | Velocity,
    ) -> QuantityArray[Jerk]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[FuelConsumption],
        other: QuantityArray[FuelEconomy] | FuelEconomy,
    ) -> NDArray[np.float64]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[FuelConsumption],
        other: QuantityArray[Length] | Length,
    ) -> QuantityArray[Volume]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[FuelConsumption],
        other: QuantityArray[Proportion] | Proportion,
    ) -> QuantityArray[FuelConsumption]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[FuelEconomy],
        other: QuantityArray[FuelConsumption] | FuelConsumption,
    ) -> NDArray[np.float64]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[FuelEconomy],
        other: QuantityArray[Proportion] | Proportion,
    ) -> QuantityArray[FuelEconomy]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[FuelEconomy],
        other: QuantityArray[Volume] | Volume,
    ) -> QuantityArray[Length]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[HeatCapacity],
        other: QuantityArray[EntitiesPerAmount] | EntitiesPerAmount,
    ) -> QuantityArray[MolarHeatCapacity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[HeatCapacity],
        other: QuantityArray[Frequency] | Frequency,
    ) -> QuantityArray[ThermalConductance]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[HeatCapacity],
        other: QuantityArray[HeatingRate] | HeatingRate,
    ) -> QuantityArray[Power]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[HeatCapacity],
        other: QuantityArray[Proportion] | Proportion,
    ) -> QuantityArray[HeatCapacity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[HeatCapacity],
        other: QuantityArray[TemperatureDelta] | TemperatureDelta,
    ) -> QuantityArray[Energy]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[HeatCapacity],
        other: QuantityArray[TemperatureGradient] | TemperatureGradient,
    ) -> QuantityArray[Force]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[HeatCapacity],
        other: QuantityArray[ThermalResistance] | ThermalResistance,
    ) -> QuantityArray[Time]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[HeatFlux], other: QuantityArray[Area] | Area
    ) -> QuantityArray[Power]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[HeatFlux],
        other: QuantityArray[LuminousEfficacy] | LuminousEfficacy,
    ) -> QuantityArray[Illuminance]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[HeatFlux],
        other: QuantityArray[Proportion] | Proportion,
    ) -> QuantityArray[HeatFlux]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[HeatFlux],
        other: QuantityArray[Resistance] | Resistance,
    ) -> QuantityArray[ElectricFieldStrengthSquared]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[HeatFlux], other: QuantityArray[Time] | Time
    ) -> QuantityArray[Fluence]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[HeatFlux],
        other: QuantityArray[TimeCubed] | TimeCubed,
    ) -> QuantityArray[Mass]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[HeatFlux],
        other: QuantityArray[TimeSquared] | TimeSquared,
    ) -> QuantityArray[MassFlowRate]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[HeatingRate],
        other: QuantityArray[HeatCapacity] | HeatCapacity,
    ) -> QuantityArray[Power]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[HeatingRate],
        other: QuantityArray[Proportion] | Proportion,
    ) -> QuantityArray[HeatingRate]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[HeatingRate],
        other: QuantityArray[ReciprocalTemperature] | ReciprocalTemperature,
    ) -> QuantityArray[Frequency]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[HeatingRate],
        other: QuantityArray[SpecificHeatCapacity] | SpecificHeatCapacity,
    ) -> QuantityArray[SpecificPower]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[HeatingRate], other: QuantityArray[Time] | Time
    ) -> QuantityArray[TemperatureDelta]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Illuminance], other: QuantityArray[Area] | Area
    ) -> QuantityArray[LuminousFlux]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Illuminance],
        other: QuantityArray[Proportion] | Proportion,
    ) -> QuantityArray[Illuminance]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Illuminance], other: QuantityArray[Time] | Time
    ) -> QuantityArray[LuminousExposure]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Impedance],
        other: QuantityArray[Proportion] | Proportion,
    ) -> QuantityArray[Impedance]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Impulse],
        other: QuantityArray[Acceleration] | Acceleration,
    ) -> QuantityArray[Power]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Impulse],
        other: QuantityArray[Frequency] | Frequency,
    ) -> QuantityArray[Force]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Impulse],
        other: QuantityArray[Proportion] | Proportion,
    ) -> QuantityArray[Impulse]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Impulse],
        other: QuantityArray[ReciprocalArea] | ReciprocalArea,
    ) -> QuantityArray[DynamicViscosity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Impulse],
        other: QuantityArray[SpecificActivity] | SpecificActivity,
    ) -> QuantityArray[Acceleration]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Impulse], other: QuantityArray[Time] | Time
    ) -> QuantityArray[FirstMomentOfMass]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Impulse],
        other: QuantityArray[Velocity] | Velocity,
    ) -> QuantityArray[Energy]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Inductance],
        other: QuantityArray[Capacitance] | Capacitance,
    ) -> QuantityArray[TimeSquared]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Inductance],
        other: QuantityArray[Conductance] | Conductance,
    ) -> QuantityArray[Time]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Inductance],
        other: QuantityArray[Current] | Current,
    ) -> QuantityArray[MagneticFlux]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Inductance],
        other: QuantityArray[CurrentDensity] | CurrentDensity,
    ) -> QuantityArray[MagneticFluxDensity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Inductance],
        other: QuantityArray[CurrentSquared] | CurrentSquared,
    ) -> QuantityArray[Energy]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Inductance],
        other: QuantityArray[Frequency] | Frequency,
    ) -> QuantityArray[Resistance]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Inductance],
        other: QuantityArray[Proportion] | Proportion,
    ) -> QuantityArray[Inductance]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Inductance],
        other: QuantityArray[Velocity] | Velocity,
    ) -> QuantityArray[ElectricalResistivity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Jerk],
        other: QuantityArray[FirstMomentOfMass] | FirstMomentOfMass,
    ) -> QuantityArray[Power]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Jerk], other: QuantityArray[Frequency] | Frequency
    ) -> QuantityArray[Snap]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Jerk], other: QuantityArray[Length] | Length
    ) -> QuantityArray[SpecificPower]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Jerk],
        other: QuantityArray[Proportion] | Proportion,
    ) -> QuantityArray[Jerk]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Jerk], other: QuantityArray[Time] | Time
    ) -> QuantityArray[Acceleration]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Jerk], other: QuantityArray[TimeCubed] | TimeCubed
    ) -> QuantityArray[Length]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Jerk],
        other: QuantityArray[TimeSquared] | TimeSquared,
    ) -> QuantityArray[Velocity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[KinematicViscosity],
        other: QuantityArray[Density] | Density,
    ) -> QuantityArray[DynamicViscosity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[KinematicViscosity],
        other: QuantityArray[DynamicViscosity] | DynamicViscosity,
    ) -> QuantityArray[Force]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[KinematicViscosity],
        other: QuantityArray[FrequencySquared] | FrequencySquared,
    ) -> QuantityArray[SpecificPower]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[KinematicViscosity],
        other: QuantityArray[Length] | Length,
    ) -> QuantityArray[VolumetricFlowRate]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[KinematicViscosity],
        other: QuantityArray[LuminousExposure] | LuminousExposure,
    ) -> QuantityArray[LuminousFlux]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[KinematicViscosity],
        other: QuantityArray[MagneticFluxDensity] | MagneticFluxDensity,
    ) -> QuantityArray[Voltage]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[KinematicViscosity],
        other: QuantityArray[MassFlowRate] | MassFlowRate,
    ) -> QuantityArray[Energy]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[KinematicViscosity],
        other: QuantityArray[Permeability] | Permeability,
    ) -> QuantityArray[ElectricalResistivity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[KinematicViscosity],
        other: QuantityArray[Proportion] | Proportion,
    ) -> QuantityArray[KinematicViscosity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[KinematicViscosity],
        other: QuantityArray[ReciprocalArea] | ReciprocalArea,
    ) -> QuantityArray[Frequency]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[KinematicViscosity],
        other: QuantityArray[SurfaceActivity] | SurfaceActivity,
    ) -> QuantityArray[FrequencySquared]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[KinematicViscosity],
        other: QuantityArray[SurfaceChargeDensity] | SurfaceChargeDensity,
    ) -> QuantityArray[Current]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[KinematicViscosity],
        other: QuantityArray[SurfaceTension] | SurfaceTension,
    ) -> QuantityArray[Power]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[KinematicViscosity],
        other: QuantityArray[Time] | Time,
    ) -> QuantityArray[Area]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[KinematicViscosity],
        other: QuantityArray[VolumeChargeDensity] | VolumeChargeDensity,
    ) -> QuantityArray[MagneticFieldStrength]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Length],
        other: QuantityArray[Acceleration] | Acceleration,
    ) -> QuantityArray[SpecificEnergy]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Length],
        other: QuantityArray[ActivityConcentration] | ActivityConcentration,
    ) -> QuantityArray[SurfaceActivity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Length],
        other: QuantityArray[AngularAcceleration]
        | QuantityArray[AngularVelocitySquared]
        | QuantityArray[FrequencyDrift]
        | QuantityArray[FrequencySquared]
        | AngularAcceleration
        | AngularVelocitySquared
        | FrequencyDrift
        | FrequencySquared,
    ) -> QuantityArray[Acceleration]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Length],
        other: QuantityArray[AngularDisplacement]
        | QuantityArray[Proportion]
        | AngularDisplacement
        | Proportion,
    ) -> QuantityArray[Length]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Length],
        other: QuantityArray[AngularJerk] | AngularJerk,
    ) -> QuantityArray[Jerk]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Length],
        other: QuantityArray[AngularVelocity]
        | QuantityArray[Frequency]
        | AngularVelocity
        | Frequency,
    ) -> QuantityArray[Velocity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Length],
        other: QuantityArray[Area]
        | QuantityArray[FuelConsumption]
        | Area
        | FuelConsumption,
    ) -> QuantityArray[Volume]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Length],
        other: QuantityArray[CurrentDensity] | CurrentDensity,
    ) -> QuantityArray[MagneticFieldStrength]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Length],
        other: QuantityArray[DynamicViscosity] | DynamicViscosity,
    ) -> QuantityArray[MassFlowRate]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Length],
        other: QuantityArray[ElectricFieldStrength] | ElectricFieldStrength,
    ) -> QuantityArray[Voltage]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Length],
        other: QuantityArray[ElectricalConductivity] | ElectricalConductivity,
    ) -> QuantityArray[Conductance]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Length],
        other: QuantityArray[EnergyDensity]
        | QuantityArray[Pressure]
        | EnergyDensity
        | Pressure,
    ) -> QuantityArray[SurfaceTension]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Length],
        other: QuantityArray[FirstMomentOfMass] | FirstMomentOfMass,
    ) -> QuantityArray[MomentOfInertia]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Length], other: QuantityArray[Force] | Force
    ) -> QuantityArray[Energy]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Length], other: QuantityArray[Jerk] | Jerk
    ) -> QuantityArray[SpecificPower]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Length],
        other: QuantityArray[KinematicViscosity] | KinematicViscosity,
    ) -> QuantityArray[VolumetricFlowRate]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Length], other: QuantityArray[Length] | Length
    ) -> QuantityArray[Area]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Length],
        other: QuantityArray[LinearChargeDensity] | LinearChargeDensity,
    ) -> QuantityArray[Charge]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Length],
        other: QuantityArray[MagneticFieldStrength] | MagneticFieldStrength,
    ) -> QuantityArray[Current]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Length], other: QuantityArray[Mass] | Mass
    ) -> QuantityArray[FirstMomentOfMass]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Length],
        other: QuantityArray[Permeability] | Permeability,
    ) -> QuantityArray[Inductance]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Length],
        other: QuantityArray[Permittivity] | Permittivity,
    ) -> QuantityArray[Capacitance]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Length],
        other: QuantityArray[Resistance] | Resistance,
    ) -> QuantityArray[ElectricalResistivity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Length],
        other: QuantityArray[ResistancePerLength] | ResistancePerLength,
    ) -> QuantityArray[Resistance]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Length],
        other: QuantityArray[SurfaceChargeDensity] | SurfaceChargeDensity,
    ) -> QuantityArray[LinearChargeDensity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Length],
        other: QuantityArray[SurfaceTension] | SurfaceTension,
    ) -> QuantityArray[Force]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Length],
        other: QuantityArray[TemperatureDelta] | TemperatureDelta,
    ) -> QuantityArray[LengthTemperature]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Length],
        other: QuantityArray[TemperatureGradient] | TemperatureGradient,
    ) -> QuantityArray[TemperatureDelta]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Length],
        other: QuantityArray[ThermalConductivity] | ThermalConductivity,
    ) -> QuantityArray[ThermalConductance]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Length], other: QuantityArray[Velocity] | Velocity
    ) -> QuantityArray[KinematicViscosity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Length],
        other: QuantityArray[VolumeChargeDensity] | VolumeChargeDensity,
    ) -> QuantityArray[SurfaceChargeDensity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[LengthTemperature],
        other: QuantityArray[Proportion] | Proportion,
    ) -> QuantityArray[LengthTemperature]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[LengthTemperature],
        other: QuantityArray[ReciprocalArea] | ReciprocalArea,
    ) -> QuantityArray[TemperatureGradient]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[LengthTemperature],
        other: QuantityArray[ReciprocalTemperature] | ReciprocalTemperature,
    ) -> QuantityArray[Length]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[LengthTemperature],
        other: QuantityArray[ThermalConductivity] | ThermalConductivity,
    ) -> QuantityArray[Power]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[LinearChargeDensity],
        other: QuantityArray[ElectricFieldStrength] | ElectricFieldStrength,
    ) -> QuantityArray[SurfaceTension]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[LinearChargeDensity],
        other: QuantityArray[ElectricalResistivity] | ElectricalResistivity,
    ) -> QuantityArray[MagneticFlux]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[LinearChargeDensity],
        other: QuantityArray[Frequency] | Frequency,
    ) -> QuantityArray[MagneticFieldStrength]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[LinearChargeDensity],
        other: QuantityArray[Length] | Length,
    ) -> QuantityArray[Charge]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[LinearChargeDensity],
        other: QuantityArray[MagneticFluxDensity] | MagneticFluxDensity,
    ) -> QuantityArray[DynamicViscosity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[LinearChargeDensity],
        other: QuantityArray[Proportion] | Proportion,
    ) -> QuantityArray[LinearChargeDensity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[LinearChargeDensity],
        other: QuantityArray[ReciprocalArea] | ReciprocalArea,
    ) -> QuantityArray[VolumeChargeDensity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[LinearChargeDensity],
        other: QuantityArray[ResistancePerLength] | ResistancePerLength,
    ) -> QuantityArray[MagneticFluxDensity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[LinearChargeDensity],
        other: QuantityArray[Velocity] | Velocity,
    ) -> QuantityArray[Current]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[LinearChargeDensity],
        other: QuantityArray[Voltage] | Voltage,
    ) -> QuantityArray[Force]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Luminance], other: QuantityArray[Area] | Area
    ) -> QuantityArray[LuminousIntensity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Luminance],
        other: QuantityArray[Proportion] | Proportion,
    ) -> QuantityArray[Luminance]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Luminance],
        other: QuantityArray[SolidAngle] | SolidAngle,
    ) -> QuantityArray[Illuminance]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[LuminousEfficacy],
        other: QuantityArray[Energy] | Energy,
    ) -> QuantityArray[LuminousEnergy]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[LuminousEfficacy],
        other: QuantityArray[HeatFlux] | HeatFlux,
    ) -> QuantityArray[Illuminance]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[LuminousEfficacy],
        other: QuantityArray[Power] | Power,
    ) -> QuantityArray[LuminousFlux]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[LuminousEfficacy],
        other: QuantityArray[Proportion] | Proportion,
    ) -> QuantityArray[LuminousEfficacy]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[LuminousEfficacy],
        other: QuantityArray[SurfaceTension] | SurfaceTension,
    ) -> QuantityArray[LuminousExposure]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[LuminousEnergy],
        other: QuantityArray[Frequency] | Frequency,
    ) -> QuantityArray[LuminousFlux]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[LuminousEnergy],
        other: QuantityArray[Proportion] | Proportion,
    ) -> QuantityArray[LuminousEnergy]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[LuminousEnergy],
        other: QuantityArray[ReciprocalArea] | ReciprocalArea,
    ) -> QuantityArray[LuminousExposure]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[LuminousEnergy],
        other: QuantityArray[SurfaceActivity] | SurfaceActivity,
    ) -> QuantityArray[Illuminance]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[LuminousExposure],
        other: QuantityArray[Area] | Area,
    ) -> QuantityArray[LuminousEnergy]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[LuminousExposure],
        other: QuantityArray[Frequency] | Frequency,
    ) -> QuantityArray[Illuminance]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[LuminousExposure],
        other: QuantityArray[KinematicViscosity] | KinematicViscosity,
    ) -> QuantityArray[LuminousFlux]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[LuminousExposure],
        other: QuantityArray[Proportion] | Proportion,
    ) -> QuantityArray[LuminousExposure]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[LuminousFlux],
        other: QuantityArray[Proportion] | Proportion,
    ) -> QuantityArray[LuminousFlux]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[LuminousFlux],
        other: QuantityArray[ReciprocalArea] | ReciprocalArea,
    ) -> QuantityArray[Illuminance]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[LuminousFlux], other: QuantityArray[Time] | Time
    ) -> QuantityArray[LuminousEnergy]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[LuminousIntensity],
        other: QuantityArray[Proportion] | Proportion,
    ) -> QuantityArray[LuminousIntensity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[LuminousIntensity],
        other: QuantityArray[ReciprocalArea] | ReciprocalArea,
    ) -> QuantityArray[Luminance]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[LuminousIntensity],
        other: QuantityArray[SolidAngle] | SolidAngle,
    ) -> QuantityArray[LuminousFlux]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[MagneticFieldStrength],
        other: QuantityArray[ElectricFieldStrength] | ElectricFieldStrength,
    ) -> QuantityArray[HeatFlux]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[MagneticFieldStrength],
        other: QuantityArray[ElectricalResistivity] | ElectricalResistivity,
    ) -> QuantityArray[Voltage]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[MagneticFieldStrength],
        other: QuantityArray[Length] | Length,
    ) -> QuantityArray[Current]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[MagneticFieldStrength],
        other: QuantityArray[MagneticFlux] | MagneticFlux,
    ) -> QuantityArray[Force]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[MagneticFieldStrength],
        other: QuantityArray[MagneticFluxDensity] | MagneticFluxDensity,
    ) -> QuantityArray[EnergyDensity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[MagneticFieldStrength],
        other: QuantityArray[Permeability] | Permeability,
    ) -> QuantityArray[MagneticFluxDensity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[MagneticFieldStrength],
        other: QuantityArray[Proportion] | Proportion,
    ) -> QuantityArray[MagneticFieldStrength]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[MagneticFieldStrength],
        other: QuantityArray[Resistance] | Resistance,
    ) -> QuantityArray[ElectricFieldStrength]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[MagneticFieldStrength],
        other: QuantityArray[Time] | Time,
    ) -> QuantityArray[LinearChargeDensity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[MagneticFlux],
        other: QuantityArray[Conductance] | Conductance,
    ) -> QuantityArray[Charge]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[MagneticFlux],
        other: QuantityArray[Current] | Current,
    ) -> QuantityArray[Energy]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[MagneticFlux],
        other: QuantityArray[CurrentDensity] | CurrentDensity,
    ) -> QuantityArray[SurfaceTension]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[MagneticFlux],
        other: QuantityArray[ElectricalConductivity] | ElectricalConductivity,
    ) -> QuantityArray[LinearChargeDensity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[MagneticFlux],
        other: QuantityArray[Frequency] | Frequency,
    ) -> QuantityArray[Voltage]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[MagneticFlux],
        other: QuantityArray[MagneticFieldStrength] | MagneticFieldStrength,
    ) -> QuantityArray[Force]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[MagneticFlux],
        other: QuantityArray[Proportion] | Proportion,
    ) -> QuantityArray[MagneticFlux]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[MagneticFlux],
        other: QuantityArray[ReciprocalArea] | ReciprocalArea,
    ) -> QuantityArray[MagneticFluxDensity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[MagneticFlux],
        other: QuantityArray[SpecificCharge] | SpecificCharge,
    ) -> QuantityArray[KinematicViscosity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[MagneticFlux],
        other: QuantityArray[SurfaceChargeDensity] | SurfaceChargeDensity,
    ) -> QuantityArray[MassFlowRate]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[MagneticFlux],
        other: QuantityArray[VolumeChargeDensity] | VolumeChargeDensity,
    ) -> QuantityArray[DynamicViscosity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[MagneticFluxDensity],
        other: QuantityArray[Area] | Area,
    ) -> QuantityArray[MagneticFlux]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[MagneticFluxDensity],
        other: QuantityArray[Charge] | Charge,
    ) -> QuantityArray[MassFlowRate]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[MagneticFluxDensity],
        other: QuantityArray[Conductance] | Conductance,
    ) -> QuantityArray[SurfaceChargeDensity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[MagneticFluxDensity],
        other: QuantityArray[Current] | Current,
    ) -> QuantityArray[SurfaceTension]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[MagneticFluxDensity],
        other: QuantityArray[ElectricalConductivity] | ElectricalConductivity,
    ) -> QuantityArray[VolumeChargeDensity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[MagneticFluxDensity],
        other: QuantityArray[KinematicViscosity] | KinematicViscosity,
    ) -> QuantityArray[Voltage]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[MagneticFluxDensity],
        other: QuantityArray[LinearChargeDensity] | LinearChargeDensity,
    ) -> QuantityArray[DynamicViscosity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[MagneticFluxDensity],
        other: QuantityArray[MagneticFieldStrength] | MagneticFieldStrength,
    ) -> QuantityArray[EnergyDensity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[MagneticFluxDensity],
        other: QuantityArray[Proportion] | Proportion,
    ) -> QuantityArray[MagneticFluxDensity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[MagneticFluxDensity],
        other: QuantityArray[SpecificCharge] | SpecificCharge,
    ) -> QuantityArray[Frequency]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[MagneticFluxDensity],
        other: QuantityArray[SpecificCurrent] | SpecificCurrent,
    ) -> QuantityArray[FrequencySquared]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[MagneticFluxDensity],
        other: QuantityArray[Velocity] | Velocity,
    ) -> QuantityArray[ElectricFieldStrength]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Magnetization],
        other: QuantityArray[Proportion] | Proportion,
    ) -> QuantityArray[Magnetization]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Mass],
        other: QuantityArray[Acceleration] | Acceleration,
    ) -> QuantityArray[Force]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Mass], other: QuantityArray[Area] | Area
    ) -> QuantityArray[MomentOfInertia]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Mass],
        other: QuantityArray[EntitiesPerAmount] | EntitiesPerAmount,
    ) -> QuantityArray[MolarMass]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Mass], other: QuantityArray[Frequency] | Frequency
    ) -> QuantityArray[MassFlowRate]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Mass],
        other: QuantityArray[FrequencySquared] | FrequencySquared,
    ) -> QuantityArray[SurfaceTension]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Mass], other: QuantityArray[Length] | Length
    ) -> QuantityArray[FirstMomentOfMass]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Mass], other: QuantityArray[Molality] | Molality
    ) -> QuantityArray[AmountOfSubstance]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Mass],
        other: QuantityArray[Proportion] | Proportion,
    ) -> QuantityArray[Mass]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Mass],
        other: QuantityArray[SpecificActivity] | SpecificActivity,
    ) -> QuantityArray[Activity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Mass],
        other: QuantityArray[SpecificCharge] | SpecificCharge,
    ) -> QuantityArray[Charge]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Mass],
        other: QuantityArray[SpecificCurrent] | SpecificCurrent,
    ) -> QuantityArray[Current]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Mass],
        other: QuantityArray[SpecificEnergy]
        | QuantityArray[VelocitySquared]
        | SpecificEnergy
        | VelocitySquared,
    ) -> QuantityArray[Energy]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Mass],
        other: QuantityArray[SpecificEntropy] | SpecificEntropy,
    ) -> QuantityArray[Entropy]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Mass],
        other: QuantityArray[SpecificHeatCapacity] | SpecificHeatCapacity,
    ) -> QuantityArray[HeatCapacity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Mass],
        other: QuantityArray[SpecificPower] | SpecificPower,
    ) -> QuantityArray[Power]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Mass], other: QuantityArray[Velocity] | Velocity
    ) -> QuantityArray[Momentum]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[MassFlowRate],
        other: QuantityArray[Frequency] | Frequency,
    ) -> QuantityArray[SurfaceTension]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[MassFlowRate],
        other: QuantityArray[FrequencySquared] | FrequencySquared,
    ) -> QuantityArray[HeatFlux]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[MassFlowRate],
        other: QuantityArray[KinematicViscosity] | KinematicViscosity,
    ) -> QuantityArray[Energy]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[MassFlowRate],
        other: QuantityArray[Molality] | Molality,
    ) -> QuantityArray[MolarFlowRate]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[MassFlowRate],
        other: QuantityArray[Proportion] | Proportion,
    ) -> QuantityArray[MassFlowRate]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[MassFlowRate],
        other: QuantityArray[SpecificActivity] | SpecificActivity,
    ) -> QuantityArray[FrequencySquared]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[MassFlowRate],
        other: QuantityArray[SpecificCharge] | SpecificCharge,
    ) -> QuantityArray[Current]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[MassFlowRate],
        other: QuantityArray[SpecificEnergy]
        | QuantityArray[VelocitySquared]
        | SpecificEnergy
        | VelocitySquared,
    ) -> QuantityArray[Power]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[MassFlowRate],
        other: QuantityArray[SpecificHeatCapacity] | SpecificHeatCapacity,
    ) -> QuantityArray[ThermalConductance]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[MassFlowRate], other: QuantityArray[Time] | Time
    ) -> QuantityArray[Mass]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[MassFlowRate],
        other: QuantityArray[Velocity] | Velocity,
    ) -> QuantityArray[Force]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Molality], other: QuantityArray[Density] | Density
    ) -> QuantityArray[MolarConcentration]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Molality], other: QuantityArray[Mass] | Mass
    ) -> QuantityArray[AmountOfSubstance]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Molality],
        other: QuantityArray[MassFlowRate] | MassFlowRate,
    ) -> QuantityArray[MolarFlowRate]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Molality],
        other: QuantityArray[MolarCharge] | MolarCharge,
    ) -> QuantityArray[SpecificCharge]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Molality],
        other: QuantityArray[MolarHeatCapacity] | MolarHeatCapacity,
    ) -> QuantityArray[SpecificHeatCapacity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Molality],
        other: QuantityArray[MolarMass] | MolarMass,
    ) -> NDArray[np.float64]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Molality],
        other: QuantityArray[Proportion] | Proportion,
    ) -> QuantityArray[Molality]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[MolarCharge],
        other: QuantityArray[AmountOfSubstance] | AmountOfSubstance,
    ) -> QuantityArray[Charge]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[MolarCharge],
        other: QuantityArray[Molality] | Molality,
    ) -> QuantityArray[SpecificCharge]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[MolarCharge],
        other: QuantityArray[MolarConcentration] | MolarConcentration,
    ) -> QuantityArray[VolumeChargeDensity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[MolarCharge],
        other: QuantityArray[MolarFlowRate] | MolarFlowRate,
    ) -> QuantityArray[Current]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[MolarCharge],
        other: QuantityArray[Proportion] | Proportion,
    ) -> QuantityArray[MolarCharge]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[MolarCharge],
        other: QuantityArray[Voltage] | Voltage,
    ) -> QuantityArray[MolarEnergy]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[MolarConcentration],
        other: QuantityArray[MolarCharge] | MolarCharge,
    ) -> QuantityArray[VolumeChargeDensity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[MolarConcentration],
        other: QuantityArray[MolarMass] | MolarMass,
    ) -> QuantityArray[Density]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[MolarConcentration],
        other: QuantityArray[MolarVolume] | MolarVolume,
    ) -> NDArray[np.float64]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[MolarConcentration],
        other: QuantityArray[Proportion] | Proportion,
    ) -> QuantityArray[MolarConcentration]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[MolarConcentration],
        other: QuantityArray[Volume] | Volume,
    ) -> QuantityArray[AmountOfSubstance]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[MolarConcentration],
        other: QuantityArray[VolumetricFlowRate] | VolumetricFlowRate,
    ) -> QuantityArray[MolarFlowRate]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[MolarEnergy],
        other: QuantityArray[AmountOfSubstance] | AmountOfSubstance,
    ) -> QuantityArray[Energy]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[MolarEnergy],
        other: QuantityArray[MolarFlowRate] | MolarFlowRate,
    ) -> QuantityArray[Power]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[MolarEnergy],
        other: QuantityArray[Proportion] | Proportion,
    ) -> QuantityArray[MolarEnergy]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[MolarEnergy],
        other: QuantityArray[ReciprocalTemperature] | ReciprocalTemperature,
    ) -> QuantityArray[MolarHeatCapacity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[MolarEntropy],
        other: QuantityArray[AmountOfSubstance] | AmountOfSubstance,
    ) -> QuantityArray[Entropy]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[MolarEntropy],
        other: QuantityArray[Proportion] | Proportion,
    ) -> QuantityArray[MolarEntropy]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[MolarFlowRate],
        other: QuantityArray[EntitiesPerAmount] | EntitiesPerAmount,
    ) -> QuantityArray[Frequency]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[MolarFlowRate],
        other: QuantityArray[MolarCharge] | MolarCharge,
    ) -> QuantityArray[Current]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[MolarFlowRate],
        other: QuantityArray[MolarEnergy] | MolarEnergy,
    ) -> QuantityArray[Power]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[MolarFlowRate],
        other: QuantityArray[MolarHeatCapacity] | MolarHeatCapacity,
    ) -> QuantityArray[ThermalConductance]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[MolarFlowRate],
        other: QuantityArray[MolarMass] | MolarMass,
    ) -> QuantityArray[MassFlowRate]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[MolarFlowRate],
        other: QuantityArray[MolarVolume] | MolarVolume,
    ) -> QuantityArray[VolumetricFlowRate]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[MolarFlowRate],
        other: QuantityArray[Proportion] | Proportion,
    ) -> QuantityArray[MolarFlowRate]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[MolarFlowRate], other: QuantityArray[Time] | Time
    ) -> QuantityArray[AmountOfSubstance]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[MolarHeatCapacity],
        other: QuantityArray[AmountOfSubstance] | AmountOfSubstance,
    ) -> QuantityArray[HeatCapacity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[MolarHeatCapacity],
        other: QuantityArray[Molality] | Molality,
    ) -> QuantityArray[SpecificHeatCapacity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[MolarHeatCapacity],
        other: QuantityArray[MolarFlowRate] | MolarFlowRate,
    ) -> QuantityArray[ThermalConductance]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[MolarHeatCapacity],
        other: QuantityArray[Proportion] | Proportion,
    ) -> QuantityArray[MolarHeatCapacity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[MolarHeatCapacity],
        other: QuantityArray[TemperatureDelta] | TemperatureDelta,
    ) -> QuantityArray[MolarEnergy]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[MolarMass],
        other: QuantityArray[AmountOfSubstance] | AmountOfSubstance,
    ) -> QuantityArray[Mass]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[MolarMass],
        other: QuantityArray[Molality] | Molality,
    ) -> NDArray[np.float64]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[MolarMass],
        other: QuantityArray[MolarConcentration] | MolarConcentration,
    ) -> QuantityArray[Density]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[MolarMass],
        other: QuantityArray[MolarFlowRate] | MolarFlowRate,
    ) -> QuantityArray[MassFlowRate]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[MolarMass],
        other: QuantityArray[Proportion] | Proportion,
    ) -> QuantityArray[MolarMass]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[MolarMass],
        other: QuantityArray[SpecificCharge] | SpecificCharge,
    ) -> QuantityArray[MolarCharge]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[MolarMass],
        other: QuantityArray[SpecificEnergy]
        | QuantityArray[VelocitySquared]
        | SpecificEnergy
        | VelocitySquared,
    ) -> QuantityArray[MolarEnergy]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[MolarMass],
        other: QuantityArray[SpecificHeatCapacity] | SpecificHeatCapacity,
    ) -> QuantityArray[MolarHeatCapacity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[MolarVolume],
        other: QuantityArray[AmountOfSubstance] | AmountOfSubstance,
    ) -> QuantityArray[Volume]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[MolarVolume],
        other: QuantityArray[Density] | Density,
    ) -> QuantityArray[MolarMass]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[MolarVolume],
        other: QuantityArray[EnergyDensity]
        | QuantityArray[Pressure]
        | EnergyDensity
        | Pressure,
    ) -> QuantityArray[MolarEnergy]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[MolarVolume],
        other: QuantityArray[MolarConcentration] | MolarConcentration,
    ) -> NDArray[np.float64]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[MolarVolume],
        other: QuantityArray[MolarFlowRate] | MolarFlowRate,
    ) -> QuantityArray[VolumetricFlowRate]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[MolarVolume],
        other: QuantityArray[Proportion] | Proportion,
    ) -> QuantityArray[MolarVolume]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[MolarVolume],
        other: QuantityArray[VolumeChargeDensity] | VolumeChargeDensity,
    ) -> QuantityArray[MolarCharge]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[MomentOfInertia],
        other: QuantityArray[AngularAcceleration] | AngularAcceleration,
    ) -> QuantityArray[Torque]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[MomentOfInertia],
        other: QuantityArray[AngularVelocity] | AngularVelocity,
    ) -> QuantityArray[AngularMomentum]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[MomentOfInertia],
        other: QuantityArray[AngularVelocitySquared] | AngularVelocitySquared,
    ) -> QuantityArray[Energy]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[MomentOfInertia],
        other: QuantityArray[Proportion] | Proportion,
    ) -> QuantityArray[MomentOfInertia]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Momentum],
        other: QuantityArray[Acceleration] | Acceleration,
    ) -> QuantityArray[Power]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Momentum],
        other: QuantityArray[AngularVelocity]
        | QuantityArray[Frequency]
        | AngularVelocity
        | Frequency,
    ) -> QuantityArray[Force]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Momentum],
        other: QuantityArray[Proportion] | Proportion,
    ) -> QuantityArray[Momentum]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Momentum],
        other: QuantityArray[ReciprocalArea] | ReciprocalArea,
    ) -> QuantityArray[DynamicViscosity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Momentum],
        other: QuantityArray[SpecificActivity] | SpecificActivity,
    ) -> QuantityArray[Acceleration]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Momentum], other: QuantityArray[Time] | Time
    ) -> QuantityArray[FirstMomentOfMass]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Momentum],
        other: QuantityArray[Velocity] | Velocity,
    ) -> QuantityArray[Energy]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Permeability],
        other: QuantityArray[CurrentSquared] | CurrentSquared,
    ) -> QuantityArray[Force]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Permeability],
        other: QuantityArray[Frequency] | Frequency,
    ) -> QuantityArray[ResistancePerLength]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Permeability],
        other: QuantityArray[KinematicViscosity] | KinematicViscosity,
    ) -> QuantityArray[ElectricalResistivity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Permeability],
        other: QuantityArray[Length] | Length,
    ) -> QuantityArray[Inductance]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Permeability],
        other: QuantityArray[MagneticFieldStrength] | MagneticFieldStrength,
    ) -> QuantityArray[MagneticFluxDensity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Permeability],
        other: QuantityArray[Proportion] | Proportion,
    ) -> QuantityArray[Permeability]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Permeability],
        other: QuantityArray[Velocity] | Velocity,
    ) -> QuantityArray[Resistance]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Permittivity],
        other: QuantityArray[ElectricFieldStrength] | ElectricFieldStrength,
    ) -> QuantityArray[ElectricFluxDensity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Permittivity],
        other: QuantityArray[ElectricFieldStrengthSquared]
        | ElectricFieldStrengthSquared,
    ) -> QuantityArray[EnergyDensity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Permittivity],
        other: QuantityArray[ElectricalResistivity] | ElectricalResistivity,
    ) -> QuantityArray[Time]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Permittivity],
        other: QuantityArray[Frequency] | Frequency,
    ) -> QuantityArray[ElectricalConductivity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Permittivity],
        other: QuantityArray[Length] | Length,
    ) -> QuantityArray[Capacitance]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Permittivity],
        other: QuantityArray[Proportion] | Proportion,
    ) -> QuantityArray[Permittivity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Permittivity],
        other: QuantityArray[Velocity] | Velocity,
    ) -> QuantityArray[Conductance]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Permittivity],
        other: QuantityArray[Voltage] | Voltage,
    ) -> QuantityArray[LinearChargeDensity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Permittivity],
        other: QuantityArray[VoltageSquared] | VoltageSquared,
    ) -> QuantityArray[Force]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Power],
        other: QuantityArray[Conductance] | Conductance,
    ) -> QuantityArray[CurrentSquared]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Power],
        other: QuantityArray[LuminousEfficacy] | LuminousEfficacy,
    ) -> QuantityArray[LuminousFlux]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Power],
        other: QuantityArray[Proportion] | Proportion,
    ) -> QuantityArray[Power]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Power],
        other: QuantityArray[ReciprocalArea] | ReciprocalArea,
    ) -> QuantityArray[HeatFlux]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Power],
        other: QuantityArray[ReciprocalTemperature] | ReciprocalTemperature,
    ) -> QuantityArray[ThermalConductance]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Power],
        other: QuantityArray[Resistance] | Resistance,
    ) -> QuantityArray[VoltageSquared]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Power],
        other: QuantityArray[ThermalResistance] | ThermalResistance,
    ) -> QuantityArray[TemperatureDelta]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Power], other: QuantityArray[Time] | Time
    ) -> QuantityArray[Energy]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Pressure], other: QuantityArray[Area] | Area
    ) -> QuantityArray[Force]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Pressure], other: QuantityArray[Length] | Length
    ) -> QuantityArray[SurfaceTension]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Pressure],
        other: QuantityArray[MolarVolume] | MolarVolume,
    ) -> QuantityArray[MolarEnergy]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Pressure],
        other: QuantityArray[Proportion] | Proportion,
    ) -> QuantityArray[Pressure]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Pressure], other: QuantityArray[Time] | Time
    ) -> QuantityArray[DynamicViscosity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Pressure],
        other: QuantityArray[Velocity] | Velocity,
    ) -> QuantityArray[HeatFlux]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Pressure], other: QuantityArray[Volume] | Volume
    ) -> QuantityArray[Energy]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Pressure],
        other: QuantityArray[VolumetricFlowRate] | VolumetricFlowRate,
    ) -> QuantityArray[Power]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion],
        other: QuantityArray[AbsorbedDose] | AbsorbedDose,
    ) -> QuantityArray[AbsorbedDose]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion],
        other: QuantityArray[AbsorbedDoseRate] | AbsorbedDoseRate,
    ) -> QuantityArray[AbsorbedDoseRate]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion],
        other: QuantityArray[Acceleration] | Acceleration,
    ) -> QuantityArray[Acceleration]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion],
        other: QuantityArray[Activity] | Activity,
    ) -> QuantityArray[Activity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion],
        other: QuantityArray[ActivityConcentration] | ActivityConcentration,
    ) -> QuantityArray[ActivityConcentration]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion],
        other: QuantityArray[AmountOfSubstance] | AmountOfSubstance,
    ) -> QuantityArray[AmountOfSubstance]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion],
        other: QuantityArray[AngularAcceleration] | AngularAcceleration,
    ) -> QuantityArray[AngularAcceleration]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion],
        other: QuantityArray[AngularDisplacement] | AngularDisplacement,
    ) -> QuantityArray[AngularDisplacement]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion],
        other: QuantityArray[AngularJerk] | AngularJerk,
    ) -> QuantityArray[AngularJerk]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion],
        other: QuantityArray[AngularMomentum] | AngularMomentum,
    ) -> QuantityArray[AngularMomentum]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion],
        other: QuantityArray[AngularVelocity] | AngularVelocity,
    ) -> QuantityArray[AngularVelocity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion],
        other: QuantityArray[AngularVelocitySquared] | AngularVelocitySquared,
    ) -> QuantityArray[AngularVelocitySquared]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion],
        other: QuantityArray[ApparentPower] | ApparentPower,
    ) -> QuantityArray[ApparentPower]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion], other: QuantityArray[Area] | Area
    ) -> QuantityArray[Area]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion],
        other: QuantityArray[BaudRate] | BaudRate,
    ) -> QuantityArray[BaudRate]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion],
        other: QuantityArray[Capacitance] | Capacitance,
    ) -> QuantityArray[Capacitance]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion],
        other: QuantityArray[CatalyticActivity] | CatalyticActivity,
    ) -> QuantityArray[CatalyticActivity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion], other: QuantityArray[Charge] | Charge
    ) -> QuantityArray[Charge]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion],
        other: QuantityArray[Conductance] | Conductance,
    ) -> QuantityArray[Conductance]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion],
        other: QuantityArray[Current] | Current,
    ) -> QuantityArray[Current]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion],
        other: QuantityArray[CurrentDensity] | CurrentDensity,
    ) -> QuantityArray[CurrentDensity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion],
        other: QuantityArray[CurrentSquared] | CurrentSquared,
    ) -> QuantityArray[CurrentSquared]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion], other: QuantityArray[Data] | Data
    ) -> QuantityArray[Data]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion],
        other: QuantityArray[DataRate] | DataRate,
    ) -> QuantityArray[DataRate]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion],
        other: QuantityArray[Density] | Density,
    ) -> QuantityArray[Density]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion],
        other: QuantityArray[DynamicViscosity] | DynamicViscosity,
    ) -> QuantityArray[DynamicViscosity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion],
        other: QuantityArray[ElectricFieldStrength] | ElectricFieldStrength,
    ) -> QuantityArray[ElectricFieldStrength]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion],
        other: QuantityArray[ElectricFieldStrengthSquared]
        | ElectricFieldStrengthSquared,
    ) -> QuantityArray[ElectricFieldStrengthSquared]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion],
        other: QuantityArray[ElectricFluxDensity] | ElectricFluxDensity,
    ) -> QuantityArray[ElectricFluxDensity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion],
        other: QuantityArray[ElectricalConductivity] | ElectricalConductivity,
    ) -> QuantityArray[ElectricalConductivity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion],
        other: QuantityArray[ElectricalResistivity] | ElectricalResistivity,
    ) -> QuantityArray[ElectricalResistivity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion], other: QuantityArray[Energy] | Energy
    ) -> QuantityArray[Energy]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion],
        other: QuantityArray[EnergyDensity] | EnergyDensity,
    ) -> QuantityArray[EnergyDensity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion],
        other: QuantityArray[EntitiesPerAmount] | EntitiesPerAmount,
    ) -> QuantityArray[EntitiesPerAmount]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion],
        other: QuantityArray[Entropy] | Entropy,
    ) -> QuantityArray[Entropy]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion],
        other: QuantityArray[EquivalentDose] | EquivalentDose,
    ) -> QuantityArray[EquivalentDose]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion],
        other: QuantityArray[EquivalentDoseRate] | EquivalentDoseRate,
    ) -> QuantityArray[EquivalentDoseRate]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion],
        other: QuantityArray[Exposure] | Exposure,
    ) -> QuantityArray[Exposure]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion],
        other: QuantityArray[ExposureRate] | ExposureRate,
    ) -> QuantityArray[ExposureRate]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion],
        other: QuantityArray[FirstMomentOfMass] | FirstMomentOfMass,
    ) -> QuantityArray[FirstMomentOfMass]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion],
        other: QuantityArray[Fluence] | Fluence,
    ) -> QuantityArray[Fluence]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion], other: QuantityArray[Force] | Force
    ) -> QuantityArray[Force]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion],
        other: QuantityArray[Frequency] | Frequency,
    ) -> QuantityArray[Frequency]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion],
        other: QuantityArray[FrequencyDrift] | FrequencyDrift,
    ) -> QuantityArray[FrequencyDrift]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion],
        other: QuantityArray[FrequencySquared] | FrequencySquared,
    ) -> QuantityArray[FrequencySquared]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion],
        other: QuantityArray[FuelConsumption] | FuelConsumption,
    ) -> QuantityArray[FuelConsumption]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion],
        other: QuantityArray[FuelEconomy] | FuelEconomy,
    ) -> QuantityArray[FuelEconomy]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion],
        other: QuantityArray[HeatCapacity] | HeatCapacity,
    ) -> QuantityArray[HeatCapacity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion],
        other: QuantityArray[HeatFlux] | HeatFlux,
    ) -> QuantityArray[HeatFlux]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion],
        other: QuantityArray[HeatingRate] | HeatingRate,
    ) -> QuantityArray[HeatingRate]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion],
        other: QuantityArray[Illuminance] | Illuminance,
    ) -> QuantityArray[Illuminance]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion],
        other: QuantityArray[Impedance] | Impedance,
    ) -> QuantityArray[Impedance]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion],
        other: QuantityArray[Impulse] | Impulse,
    ) -> QuantityArray[Impulse]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion],
        other: QuantityArray[Inductance] | Inductance,
    ) -> QuantityArray[Inductance]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion], other: QuantityArray[Jerk] | Jerk
    ) -> QuantityArray[Jerk]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion],
        other: QuantityArray[KinematicViscosity] | KinematicViscosity,
    ) -> QuantityArray[KinematicViscosity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion], other: QuantityArray[Length] | Length
    ) -> QuantityArray[Length]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion],
        other: QuantityArray[LengthTemperature] | LengthTemperature,
    ) -> QuantityArray[LengthTemperature]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion],
        other: QuantityArray[LinearChargeDensity] | LinearChargeDensity,
    ) -> QuantityArray[LinearChargeDensity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion],
        other: QuantityArray[Luminance] | Luminance,
    ) -> QuantityArray[Luminance]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion],
        other: QuantityArray[LuminousEfficacy] | LuminousEfficacy,
    ) -> QuantityArray[LuminousEfficacy]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion],
        other: QuantityArray[LuminousEnergy] | LuminousEnergy,
    ) -> QuantityArray[LuminousEnergy]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion],
        other: QuantityArray[LuminousExposure] | LuminousExposure,
    ) -> QuantityArray[LuminousExposure]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion],
        other: QuantityArray[LuminousFlux] | LuminousFlux,
    ) -> QuantityArray[LuminousFlux]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion],
        other: QuantityArray[LuminousIntensity] | LuminousIntensity,
    ) -> QuantityArray[LuminousIntensity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion],
        other: QuantityArray[MagneticFieldStrength] | MagneticFieldStrength,
    ) -> QuantityArray[MagneticFieldStrength]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion],
        other: QuantityArray[MagneticFlux] | MagneticFlux,
    ) -> QuantityArray[MagneticFlux]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion],
        other: QuantityArray[MagneticFluxDensity] | MagneticFluxDensity,
    ) -> QuantityArray[MagneticFluxDensity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion],
        other: QuantityArray[Magnetization] | Magnetization,
    ) -> QuantityArray[Magnetization]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion], other: QuantityArray[Mass] | Mass
    ) -> QuantityArray[Mass]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion],
        other: QuantityArray[MassFlowRate] | MassFlowRate,
    ) -> QuantityArray[MassFlowRate]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion],
        other: QuantityArray[Molality] | Molality,
    ) -> QuantityArray[Molality]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion],
        other: QuantityArray[MolarCharge] | MolarCharge,
    ) -> QuantityArray[MolarCharge]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion],
        other: QuantityArray[MolarConcentration] | MolarConcentration,
    ) -> QuantityArray[MolarConcentration]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion],
        other: QuantityArray[MolarEnergy] | MolarEnergy,
    ) -> QuantityArray[MolarEnergy]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion],
        other: QuantityArray[MolarEntropy] | MolarEntropy,
    ) -> QuantityArray[MolarEntropy]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion],
        other: QuantityArray[MolarFlowRate] | MolarFlowRate,
    ) -> QuantityArray[MolarFlowRate]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion],
        other: QuantityArray[MolarHeatCapacity] | MolarHeatCapacity,
    ) -> QuantityArray[MolarHeatCapacity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion],
        other: QuantityArray[MolarMass] | MolarMass,
    ) -> QuantityArray[MolarMass]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion],
        other: QuantityArray[MolarVolume] | MolarVolume,
    ) -> QuantityArray[MolarVolume]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion],
        other: QuantityArray[MomentOfInertia] | MomentOfInertia,
    ) -> QuantityArray[MomentOfInertia]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion],
        other: QuantityArray[Momentum] | Momentum,
    ) -> QuantityArray[Momentum]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion],
        other: QuantityArray[Permeability] | Permeability,
    ) -> QuantityArray[Permeability]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion],
        other: QuantityArray[Permittivity] | Permittivity,
    ) -> QuantityArray[Permittivity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion], other: QuantityArray[Power] | Power
    ) -> QuantityArray[Power]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion],
        other: QuantityArray[Pressure] | Pressure,
    ) -> QuantityArray[Pressure]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion],
        other: QuantityArray[Proportion] | Proportion,
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion],
        other: QuantityArray[Reactance] | Reactance,
    ) -> QuantityArray[Reactance]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion],
        other: QuantityArray[ReactivePower] | ReactivePower,
    ) -> QuantityArray[ReactivePower]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion],
        other: QuantityArray[ReciprocalArea] | ReciprocalArea,
    ) -> QuantityArray[ReciprocalArea]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion],
        other: QuantityArray[ReciprocalTemperature] | ReciprocalTemperature,
    ) -> QuantityArray[ReciprocalTemperature]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion],
        other: QuantityArray[Resistance] | Resistance,
    ) -> QuantityArray[Resistance]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion],
        other: QuantityArray[ResistancePerLength] | ResistancePerLength,
    ) -> QuantityArray[ResistancePerLength]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion],
        other: QuantityArray[SampleRate] | SampleRate,
    ) -> QuantityArray[SampleRate]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion],
        other: QuantityArray[SamplingPeriod] | SamplingPeriod,
    ) -> QuantityArray[SamplingPeriod]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion], other: QuantityArray[Snap] | Snap
    ) -> QuantityArray[Snap]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion],
        other: QuantityArray[SolidAngle] | SolidAngle,
    ) -> QuantityArray[SolidAngle]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion],
        other: QuantityArray[SpecificActivity] | SpecificActivity,
    ) -> QuantityArray[SpecificActivity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion],
        other: QuantityArray[SpecificCharge] | SpecificCharge,
    ) -> QuantityArray[SpecificCharge]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion],
        other: QuantityArray[SpecificCurrent] | SpecificCurrent,
    ) -> QuantityArray[SpecificCurrent]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion],
        other: QuantityArray[SpecificEnergy] | SpecificEnergy,
    ) -> QuantityArray[SpecificEnergy]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion],
        other: QuantityArray[SpecificEntropy] | SpecificEntropy,
    ) -> QuantityArray[SpecificEntropy]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion],
        other: QuantityArray[SpecificHeatCapacity] | SpecificHeatCapacity,
    ) -> QuantityArray[SpecificHeatCapacity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion],
        other: QuantityArray[SpecificPower] | SpecificPower,
    ) -> QuantityArray[SpecificPower]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion], other: QuantityArray[Stress] | Stress
    ) -> QuantityArray[Stress]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion],
        other: QuantityArray[SurfaceActivity] | SurfaceActivity,
    ) -> QuantityArray[SurfaceActivity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion],
        other: QuantityArray[SurfaceChargeDensity] | SurfaceChargeDensity,
    ) -> QuantityArray[SurfaceChargeDensity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion],
        other: QuantityArray[SurfaceTension] | SurfaceTension,
    ) -> QuantityArray[SurfaceTension]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion],
        other: QuantityArray[TemperatureDelta] | TemperatureDelta,
    ) -> QuantityArray[TemperatureDelta]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion],
        other: QuantityArray[TemperatureGradient] | TemperatureGradient,
    ) -> QuantityArray[TemperatureGradient]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion],
        other: QuantityArray[ThermalConductance] | ThermalConductance,
    ) -> QuantityArray[ThermalConductance]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion],
        other: QuantityArray[ThermalConductivity] | ThermalConductivity,
    ) -> QuantityArray[ThermalConductivity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion],
        other: QuantityArray[ThermalResistance] | ThermalResistance,
    ) -> QuantityArray[ThermalResistance]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion], other: QuantityArray[Time] | Time
    ) -> QuantityArray[Time]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion],
        other: QuantityArray[TimeCubed] | TimeCubed,
    ) -> QuantityArray[TimeCubed]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion],
        other: QuantityArray[TimeFourthPower] | TimeFourthPower,
    ) -> QuantityArray[TimeFourthPower]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion],
        other: QuantityArray[TimeSquared] | TimeSquared,
    ) -> QuantityArray[TimeSquared]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion], other: QuantityArray[Torque] | Torque
    ) -> QuantityArray[Torque]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion],
        other: QuantityArray[Velocity] | Velocity,
    ) -> QuantityArray[Velocity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion],
        other: QuantityArray[VelocitySquared] | VelocitySquared,
    ) -> QuantityArray[VelocitySquared]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion],
        other: QuantityArray[Voltage] | Voltage,
    ) -> QuantityArray[Voltage]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion],
        other: QuantityArray[VoltageSquared] | VoltageSquared,
    ) -> QuantityArray[VoltageSquared]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion], other: QuantityArray[Volume] | Volume
    ) -> QuantityArray[Volume]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion],
        other: QuantityArray[VolumeChargeDensity] | VolumeChargeDensity,
    ) -> QuantityArray[VolumeChargeDensity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Proportion],
        other: QuantityArray[VolumetricFlowRate] | VolumetricFlowRate,
    ) -> QuantityArray[VolumetricFlowRate]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Reactance],
        other: QuantityArray[Proportion] | Proportion,
    ) -> QuantityArray[Reactance]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[ReactivePower],
        other: QuantityArray[Proportion] | Proportion,
    ) -> QuantityArray[ReactivePower]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[ReciprocalArea], other: QuantityArray[Area] | Area
    ) -> NDArray[np.float64]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[ReciprocalArea],
        other: QuantityArray[Charge] | Charge,
    ) -> QuantityArray[SurfaceChargeDensity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[ReciprocalArea],
        other: QuantityArray[Current] | Current,
    ) -> QuantityArray[CurrentDensity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[ReciprocalArea],
        other: QuantityArray[ElectricalResistivity] | ElectricalResistivity,
    ) -> QuantityArray[ResistancePerLength]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[ReciprocalArea],
        other: QuantityArray[Energy] | Energy,
    ) -> QuantityArray[SurfaceTension]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[ReciprocalArea],
        other: QuantityArray[Frequency] | Frequency,
    ) -> QuantityArray[SurfaceActivity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[ReciprocalArea],
        other: QuantityArray[Impulse] | QuantityArray[Momentum] | Impulse | Momentum,
    ) -> QuantityArray[DynamicViscosity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[ReciprocalArea],
        other: QuantityArray[KinematicViscosity] | KinematicViscosity,
    ) -> QuantityArray[Frequency]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[ReciprocalArea],
        other: QuantityArray[LengthTemperature] | LengthTemperature,
    ) -> QuantityArray[TemperatureGradient]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[ReciprocalArea],
        other: QuantityArray[LinearChargeDensity] | LinearChargeDensity,
    ) -> QuantityArray[VolumeChargeDensity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[ReciprocalArea],
        other: QuantityArray[LuminousEnergy] | LuminousEnergy,
    ) -> QuantityArray[LuminousExposure]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[ReciprocalArea],
        other: QuantityArray[LuminousFlux] | LuminousFlux,
    ) -> QuantityArray[Illuminance]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[ReciprocalArea],
        other: QuantityArray[LuminousIntensity] | LuminousIntensity,
    ) -> QuantityArray[Luminance]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[ReciprocalArea],
        other: QuantityArray[MagneticFlux] | MagneticFlux,
    ) -> QuantityArray[MagneticFluxDensity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[ReciprocalArea],
        other: QuantityArray[Power] | Power,
    ) -> QuantityArray[HeatFlux]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[ReciprocalArea],
        other: QuantityArray[Proportion] | Proportion,
    ) -> QuantityArray[ReciprocalArea]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[ReciprocalArea],
        other: QuantityArray[SpecificEnergy]
        | QuantityArray[VelocitySquared]
        | SpecificEnergy
        | VelocitySquared,
    ) -> QuantityArray[FrequencySquared]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[ReciprocalArea],
        other: QuantityArray[VoltageSquared] | VoltageSquared,
    ) -> QuantityArray[ElectricFieldStrengthSquared]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[ReciprocalArea],
        other: QuantityArray[Volume] | Volume,
    ) -> QuantityArray[Length]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[ReciprocalArea],
        other: QuantityArray[VolumetricFlowRate] | VolumetricFlowRate,
    ) -> QuantityArray[Velocity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[ReciprocalTemperature],
        other: QuantityArray[Energy] | Energy,
    ) -> QuantityArray[HeatCapacity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[ReciprocalTemperature],
        other: QuantityArray[HeatingRate] | HeatingRate,
    ) -> QuantityArray[Frequency]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[ReciprocalTemperature],
        other: QuantityArray[LengthTemperature] | LengthTemperature,
    ) -> QuantityArray[Length]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[ReciprocalTemperature],
        other: QuantityArray[MolarEnergy] | MolarEnergy,
    ) -> QuantityArray[MolarHeatCapacity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[ReciprocalTemperature],
        other: QuantityArray[Power] | Power,
    ) -> QuantityArray[ThermalConductance]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[ReciprocalTemperature],
        other: QuantityArray[Proportion] | Proportion,
    ) -> QuantityArray[ReciprocalTemperature]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[ReciprocalTemperature],
        other: QuantityArray[SpecificEnergy]
        | QuantityArray[VelocitySquared]
        | SpecificEnergy
        | VelocitySquared,
    ) -> QuantityArray[SpecificHeatCapacity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[ReciprocalTemperature],
        other: QuantityArray[TemperatureDelta] | TemperatureDelta,
    ) -> NDArray[np.float64]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Resistance],
        other: QuantityArray[Capacitance] | Capacitance,
    ) -> QuantityArray[Time]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Resistance], other: QuantityArray[Charge] | Charge
    ) -> QuantityArray[MagneticFlux]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Resistance],
        other: QuantityArray[Conductance] | Conductance,
    ) -> NDArray[np.float64]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Resistance],
        other: QuantityArray[Current] | Current,
    ) -> QuantityArray[Voltage]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Resistance],
        other: QuantityArray[CurrentSquared] | CurrentSquared,
    ) -> QuantityArray[Power]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Resistance],
        other: QuantityArray[HeatFlux] | HeatFlux,
    ) -> QuantityArray[ElectricFieldStrengthSquared]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Resistance], other: QuantityArray[Length] | Length
    ) -> QuantityArray[ElectricalResistivity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Resistance],
        other: QuantityArray[MagneticFieldStrength] | MagneticFieldStrength,
    ) -> QuantityArray[ElectricFieldStrength]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Resistance], other: QuantityArray[Power] | Power
    ) -> QuantityArray[VoltageSquared]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Resistance],
        other: QuantityArray[Proportion] | Proportion,
    ) -> QuantityArray[Resistance]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Resistance],
        other: QuantityArray[SurfaceChargeDensity] | SurfaceChargeDensity,
    ) -> QuantityArray[MagneticFluxDensity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Resistance], other: QuantityArray[Time] | Time
    ) -> QuantityArray[Inductance]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[ResistancePerLength],
        other: QuantityArray[Area] | Area,
    ) -> QuantityArray[ElectricalResistivity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[ResistancePerLength],
        other: QuantityArray[Current] | Current,
    ) -> QuantityArray[ElectricFieldStrength]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[ResistancePerLength],
        other: QuantityArray[ElectricalConductivity] | ElectricalConductivity,
    ) -> QuantityArray[ReciprocalArea]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[ResistancePerLength],
        other: QuantityArray[Length] | Length,
    ) -> QuantityArray[Resistance]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[ResistancePerLength],
        other: QuantityArray[LinearChargeDensity] | LinearChargeDensity,
    ) -> QuantityArray[MagneticFluxDensity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[ResistancePerLength],
        other: QuantityArray[Proportion] | Proportion,
    ) -> QuantityArray[ResistancePerLength]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[ResistancePerLength],
        other: QuantityArray[Time] | Time,
    ) -> QuantityArray[Permeability]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[SampleRate],
        other: QuantityArray[Proportion] | Proportion,
    ) -> QuantityArray[SampleRate]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[SampleRate],
        other: QuantityArray[SamplingPeriod]
        | QuantityArray[Time]
        | SamplingPeriod
        | Time,
    ) -> NDArray[np.float64]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[SamplingPeriod],
        other: QuantityArray[Proportion] | Proportion,
    ) -> QuantityArray[SamplingPeriod]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[SamplingPeriod],
        other: QuantityArray[SampleRate] | SampleRate,
    ) -> NDArray[np.float64]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Snap],
        other: QuantityArray[Proportion] | Proportion,
    ) -> QuantityArray[Snap]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Snap], other: QuantityArray[Time] | Time
    ) -> QuantityArray[Jerk]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Snap], other: QuantityArray[TimeCubed] | TimeCubed
    ) -> QuantityArray[Velocity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Snap],
        other: QuantityArray[TimeFourthPower] | TimeFourthPower,
    ) -> QuantityArray[Length]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Snap],
        other: QuantityArray[TimeSquared] | TimeSquared,
    ) -> QuantityArray[Acceleration]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[SolidAngle],
        other: QuantityArray[Luminance] | Luminance,
    ) -> QuantityArray[Illuminance]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[SolidAngle],
        other: QuantityArray[LuminousIntensity] | LuminousIntensity,
    ) -> QuantityArray[LuminousFlux]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[SolidAngle],
        other: QuantityArray[Proportion] | Proportion,
    ) -> QuantityArray[SolidAngle]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[SpecificActivity],
        other: QuantityArray[Charge] | Charge,
    ) -> QuantityArray[SpecificCurrent]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[SpecificActivity],
        other: QuantityArray[Density] | Density,
    ) -> QuantityArray[ActivityConcentration]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[SpecificActivity],
        other: QuantityArray[Energy] | Energy,
    ) -> QuantityArray[SpecificPower]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[SpecificActivity],
        other: QuantityArray[FirstMomentOfMass] | FirstMomentOfMass,
    ) -> QuantityArray[Velocity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[SpecificActivity],
        other: QuantityArray[Force] | Force,
    ) -> QuantityArray[Jerk]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[SpecificActivity],
        other: QuantityArray[Impulse] | QuantityArray[Momentum] | Impulse | Momentum,
    ) -> QuantityArray[Acceleration]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[SpecificActivity],
        other: QuantityArray[Mass] | Mass,
    ) -> QuantityArray[Activity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[SpecificActivity],
        other: QuantityArray[MassFlowRate] | MassFlowRate,
    ) -> QuantityArray[FrequencySquared]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[SpecificActivity],
        other: QuantityArray[Proportion] | Proportion,
    ) -> QuantityArray[SpecificActivity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[SpecificCharge],
        other: QuantityArray[Density] | Density,
    ) -> QuantityArray[VolumeChargeDensity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[SpecificCharge],
        other: QuantityArray[DynamicViscosity] | DynamicViscosity,
    ) -> QuantityArray[MagneticFieldStrength]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[SpecificCharge],
        other: QuantityArray[ElectricFieldStrength] | ElectricFieldStrength,
    ) -> QuantityArray[Acceleration]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[SpecificCharge],
        other: QuantityArray[Frequency] | Frequency,
    ) -> QuantityArray[SpecificCurrent]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[SpecificCharge],
        other: QuantityArray[MagneticFlux] | MagneticFlux,
    ) -> QuantityArray[KinematicViscosity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[SpecificCharge],
        other: QuantityArray[MagneticFluxDensity] | MagneticFluxDensity,
    ) -> QuantityArray[Frequency]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[SpecificCharge], other: QuantityArray[Mass] | Mass
    ) -> QuantityArray[Charge]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[SpecificCharge],
        other: QuantityArray[MassFlowRate] | MassFlowRate,
    ) -> QuantityArray[Current]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[SpecificCharge],
        other: QuantityArray[MolarMass] | MolarMass,
    ) -> QuantityArray[MolarCharge]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[SpecificCharge],
        other: QuantityArray[Proportion] | Proportion,
    ) -> QuantityArray[SpecificCharge]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[SpecificCurrent],
        other: QuantityArray[ElectricFieldStrength] | ElectricFieldStrength,
    ) -> QuantityArray[Jerk]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[SpecificCurrent],
        other: QuantityArray[MagneticFluxDensity] | MagneticFluxDensity,
    ) -> QuantityArray[FrequencySquared]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[SpecificCurrent],
        other: QuantityArray[Mass] | Mass,
    ) -> QuantityArray[Current]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[SpecificCurrent],
        other: QuantityArray[Proportion] | Proportion,
    ) -> QuantityArray[SpecificCurrent]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[SpecificCurrent],
        other: QuantityArray[Time] | Time,
    ) -> QuantityArray[SpecificCharge]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[SpecificCurrent],
        other: QuantityArray[Voltage] | Voltage,
    ) -> QuantityArray[SpecificPower]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[SpecificEnergy],
        other: QuantityArray[Density] | Density,
    ) -> QuantityArray[EnergyDensity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[SpecificEnergy],
        other: QuantityArray[Frequency] | Frequency,
    ) -> QuantityArray[SpecificPower]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[SpecificEnergy], other: QuantityArray[Mass] | Mass
    ) -> QuantityArray[Energy]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[SpecificEnergy],
        other: QuantityArray[MassFlowRate] | MassFlowRate,
    ) -> QuantityArray[Power]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[SpecificEnergy],
        other: QuantityArray[MolarMass] | MolarMass,
    ) -> QuantityArray[MolarEnergy]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[SpecificEnergy],
        other: QuantityArray[Proportion] | Proportion,
    ) -> QuantityArray[SpecificEnergy]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[SpecificEnergy],
        other: QuantityArray[ReciprocalArea] | ReciprocalArea,
    ) -> QuantityArray[FrequencySquared]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[SpecificEnergy],
        other: QuantityArray[ReciprocalTemperature] | ReciprocalTemperature,
    ) -> QuantityArray[SpecificHeatCapacity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[SpecificEnergy], other: QuantityArray[Time] | Time
    ) -> QuantityArray[KinematicViscosity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[SpecificEnergy],
        other: QuantityArray[TimeSquared] | TimeSquared,
    ) -> QuantityArray[Area]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[SpecificEntropy],
        other: QuantityArray[Mass] | Mass,
    ) -> QuantityArray[Entropy]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[SpecificEntropy],
        other: QuantityArray[Proportion] | Proportion,
    ) -> QuantityArray[SpecificEntropy]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[SpecificHeatCapacity],
        other: QuantityArray[DynamicViscosity] | DynamicViscosity,
    ) -> QuantityArray[ThermalConductivity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[SpecificHeatCapacity],
        other: QuantityArray[HeatingRate] | HeatingRate,
    ) -> QuantityArray[SpecificPower]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[SpecificHeatCapacity],
        other: QuantityArray[Mass] | Mass,
    ) -> QuantityArray[HeatCapacity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[SpecificHeatCapacity],
        other: QuantityArray[MassFlowRate] | MassFlowRate,
    ) -> QuantityArray[ThermalConductance]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[SpecificHeatCapacity],
        other: QuantityArray[MolarMass] | MolarMass,
    ) -> QuantityArray[MolarHeatCapacity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[SpecificHeatCapacity],
        other: QuantityArray[Proportion] | Proportion,
    ) -> QuantityArray[SpecificHeatCapacity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[SpecificHeatCapacity],
        other: QuantityArray[TemperatureDelta] | TemperatureDelta,
    ) -> QuantityArray[SpecificEnergy]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[SpecificHeatCapacity],
        other: QuantityArray[TemperatureGradient] | TemperatureGradient,
    ) -> QuantityArray[Acceleration]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[SpecificPower], other: QuantityArray[Mass] | Mass
    ) -> QuantityArray[Power]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[SpecificPower],
        other: QuantityArray[Proportion] | Proportion,
    ) -> QuantityArray[SpecificPower]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[SpecificPower], other: QuantityArray[Time] | Time
    ) -> QuantityArray[SpecificEnergy]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[SpecificPower],
        other: QuantityArray[TimeCubed] | TimeCubed,
    ) -> QuantityArray[Area]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[SpecificPower],
        other: QuantityArray[TimeSquared] | TimeSquared,
    ) -> QuantityArray[KinematicViscosity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Stress],
        other: QuantityArray[Proportion] | Proportion,
    ) -> QuantityArray[Stress]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Stress], other: QuantityArray[Time] | Time
    ) -> QuantityArray[DynamicViscosity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[SurfaceActivity],
        other: QuantityArray[Area] | Area,
    ) -> QuantityArray[Activity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[SurfaceActivity],
        other: QuantityArray[Charge] | Charge,
    ) -> QuantityArray[CurrentDensity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[SurfaceActivity],
        other: QuantityArray[Energy] | Energy,
    ) -> QuantityArray[HeatFlux]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[SurfaceActivity],
        other: QuantityArray[FirstMomentOfMass] | FirstMomentOfMass,
    ) -> QuantityArray[DynamicViscosity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[SurfaceActivity],
        other: QuantityArray[KinematicViscosity] | KinematicViscosity,
    ) -> QuantityArray[FrequencySquared]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[SurfaceActivity],
        other: QuantityArray[LuminousEnergy] | LuminousEnergy,
    ) -> QuantityArray[Illuminance]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[SurfaceActivity],
        other: QuantityArray[Proportion] | Proportion,
    ) -> QuantityArray[SurfaceActivity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[SurfaceActivity],
        other: QuantityArray[Time] | Time,
    ) -> QuantityArray[ReciprocalArea]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[SurfaceActivity],
        other: QuantityArray[Volume] | Volume,
    ) -> QuantityArray[Velocity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[SurfaceActivity],
        other: QuantityArray[VolumetricFlowRate] | VolumetricFlowRate,
    ) -> QuantityArray[Acceleration]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[SurfaceChargeDensity],
        other: QuantityArray[Area] | Area,
    ) -> QuantityArray[Charge]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[SurfaceChargeDensity],
        other: QuantityArray[Frequency] | Frequency,
    ) -> QuantityArray[CurrentDensity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[SurfaceChargeDensity],
        other: QuantityArray[KinematicViscosity] | KinematicViscosity,
    ) -> QuantityArray[Current]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[SurfaceChargeDensity],
        other: QuantityArray[Length] | Length,
    ) -> QuantityArray[LinearChargeDensity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[SurfaceChargeDensity],
        other: QuantityArray[MagneticFlux] | MagneticFlux,
    ) -> QuantityArray[MassFlowRate]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[SurfaceChargeDensity],
        other: QuantityArray[Proportion] | Proportion,
    ) -> QuantityArray[SurfaceChargeDensity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[SurfaceChargeDensity],
        other: QuantityArray[Resistance] | Resistance,
    ) -> QuantityArray[MagneticFluxDensity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[SurfaceChargeDensity],
        other: QuantityArray[Velocity] | Velocity,
    ) -> QuantityArray[MagneticFieldStrength]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[SurfaceChargeDensity],
        other: QuantityArray[Voltage] | Voltage,
    ) -> QuantityArray[SurfaceTension]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[SurfaceTension], other: QuantityArray[Area] | Area
    ) -> QuantityArray[Energy]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[SurfaceTension],
        other: QuantityArray[Frequency] | Frequency,
    ) -> QuantityArray[HeatFlux]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[SurfaceTension],
        other: QuantityArray[KinematicViscosity] | KinematicViscosity,
    ) -> QuantityArray[Power]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[SurfaceTension],
        other: QuantityArray[Length] | Length,
    ) -> QuantityArray[Force]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[SurfaceTension],
        other: QuantityArray[LuminousEfficacy] | LuminousEfficacy,
    ) -> QuantityArray[LuminousExposure]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[SurfaceTension],
        other: QuantityArray[Proportion] | Proportion,
    ) -> QuantityArray[SurfaceTension]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[SurfaceTension], other: QuantityArray[Time] | Time
    ) -> QuantityArray[MassFlowRate]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[SurfaceTension],
        other: QuantityArray[TimeSquared] | TimeSquared,
    ) -> QuantityArray[Mass]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[TemperatureDelta],
        other: QuantityArray[Frequency] | Frequency,
    ) -> QuantityArray[HeatingRate]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[TemperatureDelta],
        other: QuantityArray[HeatCapacity] | HeatCapacity,
    ) -> QuantityArray[Energy]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[TemperatureDelta],
        other: QuantityArray[Length] | Length,
    ) -> QuantityArray[LengthTemperature]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[TemperatureDelta],
        other: QuantityArray[MolarHeatCapacity] | MolarHeatCapacity,
    ) -> QuantityArray[MolarEnergy]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[TemperatureDelta],
        other: QuantityArray[Proportion] | Proportion,
    ) -> QuantityArray[TemperatureDelta]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[TemperatureDelta],
        other: QuantityArray[ReciprocalTemperature] | ReciprocalTemperature,
    ) -> NDArray[np.float64]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[TemperatureDelta],
        other: QuantityArray[SpecificHeatCapacity] | SpecificHeatCapacity,
    ) -> QuantityArray[SpecificEnergy]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[TemperatureDelta],
        other: QuantityArray[ThermalConductance] | ThermalConductance,
    ) -> QuantityArray[Power]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[TemperatureGradient],
        other: QuantityArray[Area] | Area,
    ) -> QuantityArray[LengthTemperature]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[TemperatureGradient],
        other: QuantityArray[HeatCapacity] | HeatCapacity,
    ) -> QuantityArray[Force]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[TemperatureGradient],
        other: QuantityArray[Length] | Length,
    ) -> QuantityArray[TemperatureDelta]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[TemperatureGradient],
        other: QuantityArray[Proportion] | Proportion,
    ) -> QuantityArray[TemperatureGradient]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[TemperatureGradient],
        other: QuantityArray[SpecificHeatCapacity] | SpecificHeatCapacity,
    ) -> QuantityArray[Acceleration]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[TemperatureGradient],
        other: QuantityArray[ThermalConductivity] | ThermalConductivity,
    ) -> QuantityArray[HeatFlux]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[TemperatureGradient],
        other: QuantityArray[Velocity] | Velocity,
    ) -> QuantityArray[HeatingRate]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[ThermalConductance],
        other: QuantityArray[Proportion] | Proportion,
    ) -> QuantityArray[ThermalConductance]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[ThermalConductance],
        other: QuantityArray[TemperatureDelta] | TemperatureDelta,
    ) -> QuantityArray[Power]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[ThermalConductance],
        other: QuantityArray[ThermalResistance] | ThermalResistance,
    ) -> NDArray[np.float64]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[ThermalConductance],
        other: QuantityArray[Time] | Time,
    ) -> QuantityArray[HeatCapacity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[ThermalConductivity],
        other: QuantityArray[Length] | Length,
    ) -> QuantityArray[ThermalConductance]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[ThermalConductivity],
        other: QuantityArray[LengthTemperature] | LengthTemperature,
    ) -> QuantityArray[Power]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[ThermalConductivity],
        other: QuantityArray[Proportion] | Proportion,
    ) -> QuantityArray[ThermalConductivity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[ThermalConductivity],
        other: QuantityArray[TemperatureGradient] | TemperatureGradient,
    ) -> QuantityArray[HeatFlux]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[ThermalResistance],
        other: QuantityArray[HeatCapacity] | HeatCapacity,
    ) -> QuantityArray[Time]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[ThermalResistance],
        other: QuantityArray[Power] | Power,
    ) -> QuantityArray[TemperatureDelta]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[ThermalResistance],
        other: QuantityArray[Proportion] | Proportion,
    ) -> QuantityArray[ThermalResistance]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[ThermalResistance],
        other: QuantityArray[ThermalConductance] | ThermalConductance,
    ) -> NDArray[np.float64]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Time],
        other: QuantityArray[AbsorbedDoseRate] | AbsorbedDoseRate,
    ) -> QuantityArray[AbsorbedDose]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Time],
        other: QuantityArray[Acceleration] | Acceleration,
    ) -> QuantityArray[Velocity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Time],
        other: QuantityArray[AngularAcceleration] | AngularAcceleration,
    ) -> QuantityArray[AngularVelocity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Time],
        other: QuantityArray[AngularJerk] | AngularJerk,
    ) -> QuantityArray[AngularAcceleration]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Time],
        other: QuantityArray[AngularVelocity] | AngularVelocity,
    ) -> QuantityArray[AngularDisplacement]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Time],
        other: QuantityArray[BaudRate]
        | QuantityArray[Frequency]
        | QuantityArray[SampleRate]
        | BaudRate
        | Frequency
        | SampleRate,
    ) -> NDArray[np.float64]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Time],
        other: QuantityArray[Conductance] | Conductance,
    ) -> QuantityArray[Capacitance]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Time], other: QuantityArray[Current] | Current
    ) -> QuantityArray[Charge]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Time],
        other: QuantityArray[CurrentDensity] | CurrentDensity,
    ) -> QuantityArray[SurfaceChargeDensity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Time], other: QuantityArray[DataRate] | DataRate
    ) -> QuantityArray[Data]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Time],
        other: QuantityArray[ElectricalConductivity] | ElectricalConductivity,
    ) -> QuantityArray[Permittivity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Time],
        other: QuantityArray[EnergyDensity]
        | QuantityArray[Pressure]
        | QuantityArray[Stress]
        | EnergyDensity
        | Pressure
        | Stress,
    ) -> QuantityArray[DynamicViscosity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Time],
        other: QuantityArray[EquivalentDoseRate] | EquivalentDoseRate,
    ) -> QuantityArray[EquivalentDose]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Time],
        other: QuantityArray[ExposureRate] | ExposureRate,
    ) -> QuantityArray[Exposure]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Time], other: QuantityArray[Force] | Force
    ) -> QuantityArray[Impulse]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Time],
        other: QuantityArray[FrequencyDrift]
        | QuantityArray[FrequencySquared]
        | FrequencyDrift
        | FrequencySquared,
    ) -> QuantityArray[Frequency]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Time], other: QuantityArray[HeatFlux] | HeatFlux
    ) -> QuantityArray[Fluence]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Time],
        other: QuantityArray[HeatingRate] | HeatingRate,
    ) -> QuantityArray[TemperatureDelta]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Time],
        other: QuantityArray[Illuminance] | Illuminance,
    ) -> QuantityArray[LuminousExposure]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Time],
        other: QuantityArray[Impulse] | QuantityArray[Momentum] | Impulse | Momentum,
    ) -> QuantityArray[FirstMomentOfMass]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Time], other: QuantityArray[Jerk] | Jerk
    ) -> QuantityArray[Acceleration]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Time],
        other: QuantityArray[KinematicViscosity] | KinematicViscosity,
    ) -> QuantityArray[Area]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Time],
        other: QuantityArray[LuminousFlux] | LuminousFlux,
    ) -> QuantityArray[LuminousEnergy]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Time],
        other: QuantityArray[MagneticFieldStrength] | MagneticFieldStrength,
    ) -> QuantityArray[LinearChargeDensity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Time],
        other: QuantityArray[MassFlowRate] | MassFlowRate,
    ) -> QuantityArray[Mass]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Time],
        other: QuantityArray[MolarFlowRate] | MolarFlowRate,
    ) -> QuantityArray[AmountOfSubstance]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Time], other: QuantityArray[Power] | Power
    ) -> QuantityArray[Energy]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Time],
        other: QuantityArray[Proportion] | Proportion,
    ) -> QuantityArray[Time]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Time],
        other: QuantityArray[Resistance] | Resistance,
    ) -> QuantityArray[Inductance]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Time],
        other: QuantityArray[ResistancePerLength] | ResistancePerLength,
    ) -> QuantityArray[Permeability]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Time], other: QuantityArray[Snap] | Snap
    ) -> QuantityArray[Jerk]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Time],
        other: QuantityArray[SpecificCurrent] | SpecificCurrent,
    ) -> QuantityArray[SpecificCharge]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Time],
        other: QuantityArray[SpecificEnergy]
        | QuantityArray[VelocitySquared]
        | SpecificEnergy
        | VelocitySquared,
    ) -> QuantityArray[KinematicViscosity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Time],
        other: QuantityArray[SpecificPower] | SpecificPower,
    ) -> QuantityArray[SpecificEnergy]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Time],
        other: QuantityArray[SurfaceActivity] | SurfaceActivity,
    ) -> QuantityArray[ReciprocalArea]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Time],
        other: QuantityArray[SurfaceTension] | SurfaceTension,
    ) -> QuantityArray[MassFlowRate]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Time],
        other: QuantityArray[ThermalConductance] | ThermalConductance,
    ) -> QuantityArray[HeatCapacity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Time], other: QuantityArray[Time] | Time
    ) -> QuantityArray[TimeSquared]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Time], other: QuantityArray[TimeCubed] | TimeCubed
    ) -> QuantityArray[TimeFourthPower]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Time],
        other: QuantityArray[TimeSquared] | TimeSquared,
    ) -> QuantityArray[TimeCubed]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Time], other: QuantityArray[Torque] | Torque
    ) -> QuantityArray[AngularMomentum]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Time], other: QuantityArray[Velocity] | Velocity
    ) -> QuantityArray[Length]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Time], other: QuantityArray[Voltage] | Voltage
    ) -> QuantityArray[MagneticFlux]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Time],
        other: QuantityArray[VolumetricFlowRate] | VolumetricFlowRate,
    ) -> QuantityArray[Volume]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[TimeCubed],
        other: QuantityArray[AngularJerk] | AngularJerk,
    ) -> QuantityArray[AngularDisplacement]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[TimeCubed],
        other: QuantityArray[Frequency] | Frequency,
    ) -> QuantityArray[TimeSquared]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[TimeCubed],
        other: QuantityArray[FrequencySquared] | FrequencySquared,
    ) -> QuantityArray[Time]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[TimeCubed],
        other: QuantityArray[HeatFlux] | HeatFlux,
    ) -> QuantityArray[Mass]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[TimeCubed], other: QuantityArray[Jerk] | Jerk
    ) -> QuantityArray[Length]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[TimeCubed],
        other: QuantityArray[Proportion] | Proportion,
    ) -> QuantityArray[TimeCubed]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[TimeCubed], other: QuantityArray[Snap] | Snap
    ) -> QuantityArray[Velocity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[TimeCubed],
        other: QuantityArray[SpecificPower] | SpecificPower,
    ) -> QuantityArray[Area]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[TimeCubed], other: QuantityArray[Time] | Time
    ) -> QuantityArray[TimeFourthPower]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[TimeFourthPower],
        other: QuantityArray[Frequency] | Frequency,
    ) -> QuantityArray[TimeCubed]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[TimeFourthPower],
        other: QuantityArray[FrequencySquared] | FrequencySquared,
    ) -> QuantityArray[TimeSquared]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[TimeFourthPower],
        other: QuantityArray[Proportion] | Proportion,
    ) -> QuantityArray[TimeFourthPower]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[TimeFourthPower],
        other: QuantityArray[Snap] | Snap,
    ) -> QuantityArray[Length]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[TimeSquared],
        other: QuantityArray[Acceleration] | Acceleration,
    ) -> QuantityArray[Length]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[TimeSquared],
        other: QuantityArray[AngularAcceleration] | AngularAcceleration,
    ) -> QuantityArray[AngularDisplacement]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[TimeSquared],
        other: QuantityArray[AngularJerk] | AngularJerk,
    ) -> QuantityArray[AngularVelocity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[TimeSquared], other: QuantityArray[Force] | Force
    ) -> QuantityArray[FirstMomentOfMass]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[TimeSquared],
        other: QuantityArray[Frequency] | Frequency,
    ) -> QuantityArray[Time]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[TimeSquared],
        other: QuantityArray[FrequencySquared] | FrequencySquared,
    ) -> NDArray[np.float64]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[TimeSquared],
        other: QuantityArray[HeatFlux] | HeatFlux,
    ) -> QuantityArray[MassFlowRate]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[TimeSquared], other: QuantityArray[Jerk] | Jerk
    ) -> QuantityArray[Velocity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[TimeSquared],
        other: QuantityArray[Proportion] | Proportion,
    ) -> QuantityArray[TimeSquared]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[TimeSquared], other: QuantityArray[Snap] | Snap
    ) -> QuantityArray[Acceleration]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[TimeSquared],
        other: QuantityArray[SpecificEnergy]
        | QuantityArray[VelocitySquared]
        | SpecificEnergy
        | VelocitySquared,
    ) -> QuantityArray[Area]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[TimeSquared],
        other: QuantityArray[SpecificPower] | SpecificPower,
    ) -> QuantityArray[KinematicViscosity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[TimeSquared],
        other: QuantityArray[SurfaceTension] | SurfaceTension,
    ) -> QuantityArray[Mass]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[TimeSquared], other: QuantityArray[Time] | Time
    ) -> QuantityArray[TimeCubed]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[TimeSquared],
        other: QuantityArray[TimeSquared] | TimeSquared,
    ) -> QuantityArray[TimeFourthPower]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Torque],
        other: QuantityArray[AngularDisplacement] | AngularDisplacement,
    ) -> QuantityArray[Energy]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Torque],
        other: QuantityArray[AngularVelocity] | AngularVelocity,
    ) -> QuantityArray[Power]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Torque],
        other: QuantityArray[Proportion] | Proportion,
    ) -> QuantityArray[Torque]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Torque], other: QuantityArray[Time] | Time
    ) -> QuantityArray[AngularMomentum]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Velocity],
        other: QuantityArray[Acceleration] | Acceleration,
    ) -> QuantityArray[SpecificPower]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Velocity],
        other: QuantityArray[AngularVelocity]
        | QuantityArray[Frequency]
        | AngularVelocity
        | Frequency,
    ) -> QuantityArray[Acceleration]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Velocity], other: QuantityArray[Area] | Area
    ) -> QuantityArray[VolumetricFlowRate]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Velocity],
        other: QuantityArray[DynamicViscosity] | DynamicViscosity,
    ) -> QuantityArray[SurfaceTension]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Velocity],
        other: QuantityArray[EnergyDensity]
        | QuantityArray[Pressure]
        | EnergyDensity
        | Pressure,
    ) -> QuantityArray[HeatFlux]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Velocity], other: QuantityArray[Force] | Force
    ) -> QuantityArray[Power]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Velocity],
        other: QuantityArray[FrequencySquared] | FrequencySquared,
    ) -> QuantityArray[Jerk]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Velocity],
        other: QuantityArray[Impulse] | QuantityArray[Momentum] | Impulse | Momentum,
    ) -> QuantityArray[Energy]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Velocity],
        other: QuantityArray[Inductance] | Inductance,
    ) -> QuantityArray[ElectricalResistivity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Velocity], other: QuantityArray[Length] | Length
    ) -> QuantityArray[KinematicViscosity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Velocity],
        other: QuantityArray[LinearChargeDensity] | LinearChargeDensity,
    ) -> QuantityArray[Current]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Velocity],
        other: QuantityArray[MagneticFluxDensity] | MagneticFluxDensity,
    ) -> QuantityArray[ElectricFieldStrength]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Velocity], other: QuantityArray[Mass] | Mass
    ) -> QuantityArray[Momentum]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Velocity],
        other: QuantityArray[MassFlowRate] | MassFlowRate,
    ) -> QuantityArray[Force]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Velocity],
        other: QuantityArray[Permeability] | Permeability,
    ) -> QuantityArray[Resistance]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Velocity],
        other: QuantityArray[Permittivity] | Permittivity,
    ) -> QuantityArray[Conductance]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Velocity],
        other: QuantityArray[Proportion] | Proportion,
    ) -> QuantityArray[Velocity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Velocity],
        other: QuantityArray[SurfaceChargeDensity] | SurfaceChargeDensity,
    ) -> QuantityArray[MagneticFieldStrength]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Velocity],
        other: QuantityArray[TemperatureGradient] | TemperatureGradient,
    ) -> QuantityArray[HeatingRate]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Velocity], other: QuantityArray[Time] | Time
    ) -> QuantityArray[Length]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Velocity],
        other: QuantityArray[Velocity] | Velocity,
    ) -> QuantityArray[VelocitySquared]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Velocity],
        other: QuantityArray[VolumeChargeDensity] | VolumeChargeDensity,
    ) -> QuantityArray[CurrentDensity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[VelocitySquared],
        other: QuantityArray[Density] | Density,
    ) -> QuantityArray[Pressure]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[VelocitySquared],
        other: QuantityArray[Frequency] | Frequency,
    ) -> QuantityArray[SpecificPower]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[VelocitySquared],
        other: QuantityArray[Mass] | Mass,
    ) -> QuantityArray[Energy]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[VelocitySquared],
        other: QuantityArray[MassFlowRate] | MassFlowRate,
    ) -> QuantityArray[Power]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[VelocitySquared],
        other: QuantityArray[MolarMass] | MolarMass,
    ) -> QuantityArray[MolarEnergy]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[VelocitySquared],
        other: QuantityArray[Proportion] | Proportion,
    ) -> QuantityArray[VelocitySquared]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[VelocitySquared],
        other: QuantityArray[ReciprocalArea] | ReciprocalArea,
    ) -> QuantityArray[FrequencySquared]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[VelocitySquared],
        other: QuantityArray[ReciprocalTemperature] | ReciprocalTemperature,
    ) -> QuantityArray[SpecificHeatCapacity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[VelocitySquared],
        other: QuantityArray[Time] | Time,
    ) -> QuantityArray[KinematicViscosity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[VelocitySquared],
        other: QuantityArray[TimeSquared] | TimeSquared,
    ) -> QuantityArray[Area]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Voltage],
        other: QuantityArray[Capacitance] | Capacitance,
    ) -> QuantityArray[Charge]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Voltage], other: QuantityArray[Charge] | Charge
    ) -> QuantityArray[Energy]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Voltage],
        other: QuantityArray[Conductance] | Conductance,
    ) -> QuantityArray[Current]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Voltage], other: QuantityArray[Current] | Current
    ) -> QuantityArray[Power]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Voltage],
        other: QuantityArray[CurrentDensity] | CurrentDensity,
    ) -> QuantityArray[HeatFlux]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Voltage],
        other: QuantityArray[ElectricalConductivity] | ElectricalConductivity,
    ) -> QuantityArray[MagneticFieldStrength]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Voltage],
        other: QuantityArray[LinearChargeDensity] | LinearChargeDensity,
    ) -> QuantityArray[Force]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Voltage],
        other: QuantityArray[MolarCharge] | MolarCharge,
    ) -> QuantityArray[MolarEnergy]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Voltage],
        other: QuantityArray[Permittivity] | Permittivity,
    ) -> QuantityArray[LinearChargeDensity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Voltage],
        other: QuantityArray[Proportion] | Proportion,
    ) -> QuantityArray[Voltage]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Voltage],
        other: QuantityArray[SpecificCurrent] | SpecificCurrent,
    ) -> QuantityArray[SpecificPower]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Voltage],
        other: QuantityArray[SurfaceChargeDensity] | SurfaceChargeDensity,
    ) -> QuantityArray[SurfaceTension]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Voltage], other: QuantityArray[Time] | Time
    ) -> QuantityArray[MagneticFlux]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Voltage], other: QuantityArray[Voltage] | Voltage
    ) -> QuantityArray[VoltageSquared]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[VoltageSquared],
        other: QuantityArray[Capacitance] | Capacitance,
    ) -> QuantityArray[Energy]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[VoltageSquared],
        other: QuantityArray[Conductance] | Conductance,
    ) -> QuantityArray[Power]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[VoltageSquared],
        other: QuantityArray[Permittivity] | Permittivity,
    ) -> QuantityArray[Force]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[VoltageSquared],
        other: QuantityArray[Proportion] | Proportion,
    ) -> QuantityArray[VoltageSquared]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[VoltageSquared],
        other: QuantityArray[ReciprocalArea] | ReciprocalArea,
    ) -> QuantityArray[ElectricFieldStrengthSquared]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Volume],
        other: QuantityArray[ActivityConcentration] | ActivityConcentration,
    ) -> QuantityArray[Activity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Volume], other: QuantityArray[Density] | Density
    ) -> QuantityArray[Mass]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Volume],
        other: QuantityArray[EnergyDensity]
        | QuantityArray[Pressure]
        | EnergyDensity
        | Pressure,
    ) -> QuantityArray[Energy]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Volume],
        other: QuantityArray[EntitiesPerAmount] | EntitiesPerAmount,
    ) -> QuantityArray[MolarVolume]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Volume],
        other: QuantityArray[Frequency] | Frequency,
    ) -> QuantityArray[VolumetricFlowRate]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Volume],
        other: QuantityArray[FuelEconomy]
        | QuantityArray[ReciprocalArea]
        | FuelEconomy
        | ReciprocalArea,
    ) -> QuantityArray[Length]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Volume],
        other: QuantityArray[MolarConcentration] | MolarConcentration,
    ) -> QuantityArray[AmountOfSubstance]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Volume],
        other: QuantityArray[Proportion] | Proportion,
    ) -> QuantityArray[Volume]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Volume],
        other: QuantityArray[SurfaceActivity] | SurfaceActivity,
    ) -> QuantityArray[Velocity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[Volume],
        other: QuantityArray[VolumeChargeDensity] | VolumeChargeDensity,
    ) -> QuantityArray[Charge]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[VolumeChargeDensity],
        other: QuantityArray[Area] | Area,
    ) -> QuantityArray[LinearChargeDensity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[VolumeChargeDensity],
        other: QuantityArray[ElectricalResistivity] | ElectricalResistivity,
    ) -> QuantityArray[MagneticFluxDensity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[VolumeChargeDensity],
        other: QuantityArray[KinematicViscosity] | KinematicViscosity,
    ) -> QuantityArray[MagneticFieldStrength]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[VolumeChargeDensity],
        other: QuantityArray[Length] | Length,
    ) -> QuantityArray[SurfaceChargeDensity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[VolumeChargeDensity],
        other: QuantityArray[MagneticFlux] | MagneticFlux,
    ) -> QuantityArray[DynamicViscosity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[VolumeChargeDensity],
        other: QuantityArray[MolarVolume] | MolarVolume,
    ) -> QuantityArray[MolarCharge]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[VolumeChargeDensity],
        other: QuantityArray[Proportion] | Proportion,
    ) -> QuantityArray[VolumeChargeDensity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[VolumeChargeDensity],
        other: QuantityArray[Velocity] | Velocity,
    ) -> QuantityArray[CurrentDensity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[VolumeChargeDensity],
        other: QuantityArray[Volume] | Volume,
    ) -> QuantityArray[Charge]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[VolumeChargeDensity],
        other: QuantityArray[VolumetricFlowRate] | VolumetricFlowRate,
    ) -> QuantityArray[Current]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[VolumetricFlowRate],
        other: QuantityArray[ActivityConcentration] | ActivityConcentration,
    ) -> QuantityArray[FrequencySquared]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[VolumetricFlowRate],
        other: QuantityArray[Density] | Density,
    ) -> QuantityArray[MassFlowRate]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[VolumetricFlowRate],
        other: QuantityArray[DynamicViscosity] | DynamicViscosity,
    ) -> QuantityArray[Energy]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[VolumetricFlowRate],
        other: QuantityArray[EnergyDensity]
        | QuantityArray[Pressure]
        | EnergyDensity
        | Pressure,
    ) -> QuantityArray[Power]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[VolumetricFlowRate],
        other: QuantityArray[MolarConcentration] | MolarConcentration,
    ) -> QuantityArray[MolarFlowRate]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[VolumetricFlowRate],
        other: QuantityArray[Proportion] | Proportion,
    ) -> QuantityArray[VolumetricFlowRate]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[VolumetricFlowRate],
        other: QuantityArray[ReciprocalArea] | ReciprocalArea,
    ) -> QuantityArray[Velocity]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[VolumetricFlowRate],
        other: QuantityArray[SurfaceActivity] | SurfaceActivity,
    ) -> QuantityArray[Acceleration]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[VolumetricFlowRate],
        other: QuantityArray[Time] | Time,
    ) -> QuantityArray[Volume]: ...
    @overload
    def __mul__(
        self: _QuantityArrayOperators[VolumetricFlowRate],
        other: QuantityArray[VolumeChargeDensity] | VolumeChargeDensity,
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
        self: _QuantityArrayOperators[Frequency], exponent: Literal[2]
    ) -> QuantityArray[FrequencySquared]: ...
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

    @overload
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
        self: _QuantityArrayOperators[Acceleration], other: FrequencySquared
    ) -> QuantityArray[Snap]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Acceleration], other: Impulse | Momentum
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
        self: _QuantityArrayOperators[ActivityConcentration], other: VolumetricFlowRate
    ) -> QuantityArray[FrequencySquared]: ...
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
        self: _QuantityArrayOperators[AngularDisplacement], other: FrequencySquared
    ) -> QuantityArray[AngularAcceleration]: ...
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
        self: _QuantityArrayOperators[AngularVelocity], other: FrequencySquared
    ) -> QuantityArray[AngularJerk]: ...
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
        self: _QuantityArrayOperators[Area],
        other: ElectricFluxDensity | SurfaceChargeDensity,
    ) -> QuantityArray[Charge]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Area], other: EnergyDensity | Pressure
    ) -> QuantityArray[Force]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Area], other: Fluence | SurfaceTension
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
        self: _QuantityArrayOperators[Area], other: Proportion
    ) -> QuantityArray[Area]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Area], other: ReciprocalArea
    ) -> NDArray[np.float64]: ...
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
        self: _QuantityArrayOperators[Charge], other: ReciprocalArea
    ) -> QuantityArray[SurfaceChargeDensity]: ...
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
        self: _QuantityArrayOperators[Current], other: ReciprocalArea
    ) -> QuantityArray[CurrentDensity]: ...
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
        self: _QuantityArrayOperators[ElectricalConductivity],
        other: ResistancePerLength,
    ) -> QuantityArray[ReciprocalArea]: ...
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
        self: _QuantityArrayOperators[ElectricalResistivity], other: ReciprocalArea
    ) -> QuantityArray[ResistancePerLength]: ...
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
        self: _QuantityArrayOperators[Energy], other: ReciprocalArea
    ) -> QuantityArray[SurfaceTension]: ...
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
        self: _QuantityArrayOperators[FirstMomentOfMass], other: FrequencySquared
    ) -> QuantityArray[Force]: ...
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
        self: _QuantityArrayOperators[Frequency], other: Frequency
    ) -> QuantityArray[FrequencySquared]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Frequency], other: HeatCapacity
    ) -> QuantityArray[ThermalConductance]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Frequency], other: Impulse | Momentum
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
        self: _QuantityArrayOperators[Frequency], other: ReciprocalArea
    ) -> QuantityArray[SurfaceActivity]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Frequency], other: SpecificCharge
    ) -> QuantityArray[SpecificCurrent]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Frequency],
        other: SpecificEnergy | VelocitySquared,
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
        self: _QuantityArrayOperators[Frequency], other: Volume
    ) -> QuantityArray[VolumetricFlowRate]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[FrequencyDrift], other: Length
    ) -> QuantityArray[Acceleration]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[FrequencyDrift], other: Proportion
    ) -> QuantityArray[FrequencyDrift]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[FrequencyDrift], other: Time
    ) -> QuantityArray[Frequency]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[FrequencySquared], other: Acceleration
    ) -> QuantityArray[Snap]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[FrequencySquared], other: AngularDisplacement
    ) -> QuantityArray[AngularAcceleration]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[FrequencySquared], other: AngularVelocity
    ) -> QuantityArray[AngularJerk]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[FrequencySquared], other: FirstMomentOfMass
    ) -> QuantityArray[Force]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[FrequencySquared], other: KinematicViscosity
    ) -> QuantityArray[SpecificPower]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[FrequencySquared], other: Length
    ) -> QuantityArray[Acceleration]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[FrequencySquared], other: Mass
    ) -> QuantityArray[SurfaceTension]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[FrequencySquared], other: MassFlowRate
    ) -> QuantityArray[HeatFlux]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[FrequencySquared], other: Proportion
    ) -> QuantityArray[FrequencySquared]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[FrequencySquared], other: Time
    ) -> QuantityArray[Frequency]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[FrequencySquared], other: TimeCubed
    ) -> QuantityArray[Time]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[FrequencySquared], other: TimeFourthPower
    ) -> QuantityArray[TimeSquared]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[FrequencySquared], other: TimeSquared
    ) -> NDArray[np.float64]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[FrequencySquared], other: Velocity
    ) -> QuantityArray[Jerk]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[FuelConsumption], other: FuelEconomy
    ) -> NDArray[np.float64]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[FuelConsumption], other: Length
    ) -> QuantityArray[Volume]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[FuelConsumption], other: Proportion
    ) -> QuantityArray[FuelConsumption]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[FuelEconomy], other: FuelConsumption
    ) -> NDArray[np.float64]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[FuelEconomy], other: Proportion
    ) -> QuantityArray[FuelEconomy]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[FuelEconomy], other: Volume
    ) -> QuantityArray[Length]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[HeatCapacity], other: EntitiesPerAmount
    ) -> QuantityArray[MolarHeatCapacity]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[HeatCapacity], other: Frequency
    ) -> QuantityArray[ThermalConductance]: ...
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
        self: _QuantityArrayOperators[HeatCapacity], other: ThermalResistance
    ) -> QuantityArray[Time]: ...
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
        self: _QuantityArrayOperators[Impulse], other: ReciprocalArea
    ) -> QuantityArray[DynamicViscosity]: ...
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
        self: _QuantityArrayOperators[KinematicViscosity], other: FrequencySquared
    ) -> QuantityArray[SpecificPower]: ...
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
        self: _QuantityArrayOperators[KinematicViscosity], other: ReciprocalArea
    ) -> QuantityArray[Frequency]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[KinematicViscosity], other: SurfaceActivity
    ) -> QuantityArray[FrequencySquared]: ...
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
        self: _QuantityArrayOperators[Length],
        other: AngularAcceleration
        | AngularVelocitySquared
        | FrequencyDrift
        | FrequencySquared,
    ) -> QuantityArray[Acceleration]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Length], other: AngularDisplacement | Proportion
    ) -> QuantityArray[Length]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Length], other: AngularJerk
    ) -> QuantityArray[Jerk]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Length], other: AngularVelocity | Frequency
    ) -> QuantityArray[Velocity]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Length], other: Area | FuelConsumption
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
        self: _QuantityArrayOperators[Length], other: EnergyDensity | Pressure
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
        self: _QuantityArrayOperators[Length], other: ThermalConductivity
    ) -> QuantityArray[ThermalConductance]: ...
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
        self: _QuantityArrayOperators[LengthTemperature], other: ReciprocalArea
    ) -> QuantityArray[TemperatureGradient]: ...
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
        self: _QuantityArrayOperators[LinearChargeDensity], other: ReciprocalArea
    ) -> QuantityArray[VolumeChargeDensity]: ...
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
        self: _QuantityArrayOperators[LuminousEnergy], other: ReciprocalArea
    ) -> QuantityArray[LuminousExposure]: ...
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
        self: _QuantityArrayOperators[LuminousFlux], other: ReciprocalArea
    ) -> QuantityArray[Illuminance]: ...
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
        self: _QuantityArrayOperators[LuminousIntensity], other: ReciprocalArea
    ) -> QuantityArray[Luminance]: ...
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
        self: _QuantityArrayOperators[MagneticFlux], other: ReciprocalArea
    ) -> QuantityArray[MagneticFluxDensity]: ...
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
        self: _QuantityArrayOperators[MagneticFluxDensity], other: SpecificCurrent
    ) -> QuantityArray[FrequencySquared]: ...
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
        self: _QuantityArrayOperators[Mass], other: FrequencySquared
    ) -> QuantityArray[SurfaceTension]: ...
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
        self: _QuantityArrayOperators[Mass], other: SpecificEnergy | VelocitySquared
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
        self: _QuantityArrayOperators[MassFlowRate], other: Frequency
    ) -> QuantityArray[SurfaceTension]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[MassFlowRate], other: FrequencySquared
    ) -> QuantityArray[HeatFlux]: ...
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
        self: _QuantityArrayOperators[MassFlowRate], other: SpecificActivity
    ) -> QuantityArray[FrequencySquared]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[MassFlowRate], other: SpecificCharge
    ) -> QuantityArray[Current]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[MassFlowRate],
        other: SpecificEnergy | VelocitySquared,
    ) -> QuantityArray[Power]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[MassFlowRate], other: SpecificHeatCapacity
    ) -> QuantityArray[ThermalConductance]: ...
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
        self: _QuantityArrayOperators[MolarFlowRate], other: MolarHeatCapacity
    ) -> QuantityArray[ThermalConductance]: ...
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
        self: _QuantityArrayOperators[MolarHeatCapacity], other: MolarFlowRate
    ) -> QuantityArray[ThermalConductance]: ...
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
        self: _QuantityArrayOperators[MolarMass],
        other: SpecificEnergy | VelocitySquared,
    ) -> QuantityArray[MolarEnergy]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[MolarMass], other: SpecificHeatCapacity
    ) -> QuantityArray[MolarHeatCapacity]: ...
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
        self: _QuantityArrayOperators[MolarVolume], other: EnergyDensity | Pressure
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
        self: _QuantityArrayOperators[Momentum], other: AngularVelocity | Frequency
    ) -> QuantityArray[Force]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Momentum], other: Proportion
    ) -> QuantityArray[Momentum]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Momentum], other: ReciprocalArea
    ) -> QuantityArray[DynamicViscosity]: ...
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
        self: _QuantityArrayOperators[Power], other: ReciprocalArea
    ) -> QuantityArray[HeatFlux]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Power], other: ReciprocalTemperature
    ) -> QuantityArray[ThermalConductance]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Power], other: Resistance
    ) -> QuantityArray[VoltageSquared]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Power], other: ThermalResistance
    ) -> QuantityArray[TemperatureDelta]: ...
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
        self: _QuantityArrayOperators[Proportion], other: FrequencyDrift
    ) -> QuantityArray[FrequencyDrift]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Proportion], other: FrequencySquared
    ) -> QuantityArray[FrequencySquared]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Proportion], other: FuelConsumption
    ) -> QuantityArray[FuelConsumption]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Proportion], other: FuelEconomy
    ) -> QuantityArray[FuelEconomy]: ...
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
        self: _QuantityArrayOperators[Proportion], other: ReciprocalArea
    ) -> QuantityArray[ReciprocalArea]: ...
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
        self: _QuantityArrayOperators[Proportion], other: ThermalConductance
    ) -> QuantityArray[ThermalConductance]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Proportion], other: ThermalConductivity
    ) -> QuantityArray[ThermalConductivity]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Proportion], other: ThermalResistance
    ) -> QuantityArray[ThermalResistance]: ...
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
        self: _QuantityArrayOperators[ReciprocalArea], other: Area
    ) -> NDArray[np.float64]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[ReciprocalArea], other: Charge
    ) -> QuantityArray[SurfaceChargeDensity]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[ReciprocalArea], other: Current
    ) -> QuantityArray[CurrentDensity]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[ReciprocalArea], other: ElectricalResistivity
    ) -> QuantityArray[ResistancePerLength]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[ReciprocalArea], other: Energy
    ) -> QuantityArray[SurfaceTension]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[ReciprocalArea], other: Frequency
    ) -> QuantityArray[SurfaceActivity]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[ReciprocalArea], other: Impulse | Momentum
    ) -> QuantityArray[DynamicViscosity]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[ReciprocalArea], other: KinematicViscosity
    ) -> QuantityArray[Frequency]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[ReciprocalArea], other: LengthTemperature
    ) -> QuantityArray[TemperatureGradient]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[ReciprocalArea], other: LinearChargeDensity
    ) -> QuantityArray[VolumeChargeDensity]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[ReciprocalArea], other: LuminousEnergy
    ) -> QuantityArray[LuminousExposure]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[ReciprocalArea], other: LuminousFlux
    ) -> QuantityArray[Illuminance]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[ReciprocalArea], other: LuminousIntensity
    ) -> QuantityArray[Luminance]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[ReciprocalArea], other: MagneticFlux
    ) -> QuantityArray[MagneticFluxDensity]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[ReciprocalArea], other: Power
    ) -> QuantityArray[HeatFlux]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[ReciprocalArea], other: Proportion
    ) -> QuantityArray[ReciprocalArea]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[ReciprocalArea],
        other: SpecificEnergy | VelocitySquared,
    ) -> QuantityArray[FrequencySquared]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[ReciprocalArea], other: VoltageSquared
    ) -> QuantityArray[ElectricFieldStrengthSquared]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[ReciprocalArea], other: Volume
    ) -> QuantityArray[Length]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[ReciprocalArea], other: VolumetricFlowRate
    ) -> QuantityArray[Velocity]: ...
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
        self: _QuantityArrayOperators[ReciprocalTemperature], other: Power
    ) -> QuantityArray[ThermalConductance]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[ReciprocalTemperature], other: Proportion
    ) -> QuantityArray[ReciprocalTemperature]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[ReciprocalTemperature],
        other: SpecificEnergy | VelocitySquared,
    ) -> QuantityArray[SpecificHeatCapacity]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[ReciprocalTemperature], other: TemperatureDelta
    ) -> NDArray[np.float64]: ...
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
        self: _QuantityArrayOperators[ResistancePerLength],
        other: ElectricalConductivity,
    ) -> QuantityArray[ReciprocalArea]: ...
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
        self: _QuantityArrayOperators[SampleRate], other: SamplingPeriod | Time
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
        self: _QuantityArrayOperators[SpecificActivity], other: Impulse | Momentum
    ) -> QuantityArray[Acceleration]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[SpecificActivity], other: Mass
    ) -> QuantityArray[Activity]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[SpecificActivity], other: MassFlowRate
    ) -> QuantityArray[FrequencySquared]: ...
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
        self: _QuantityArrayOperators[SpecificCurrent], other: MagneticFluxDensity
    ) -> QuantityArray[FrequencySquared]: ...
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
        self: _QuantityArrayOperators[SpecificEnergy], other: ReciprocalArea
    ) -> QuantityArray[FrequencySquared]: ...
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
        self: _QuantityArrayOperators[SpecificHeatCapacity], other: MassFlowRate
    ) -> QuantityArray[ThermalConductance]: ...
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
        self: _QuantityArrayOperators[SurfaceActivity], other: KinematicViscosity
    ) -> QuantityArray[FrequencySquared]: ...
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
        self: _QuantityArrayOperators[SurfaceActivity], other: Time
    ) -> QuantityArray[ReciprocalArea]: ...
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
        self: _QuantityArrayOperators[TemperatureDelta], other: ThermalConductance
    ) -> QuantityArray[Power]: ...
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
        self: _QuantityArrayOperators[ThermalConductance], other: Proportion
    ) -> QuantityArray[ThermalConductance]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[ThermalConductance], other: TemperatureDelta
    ) -> QuantityArray[Power]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[ThermalConductance], other: ThermalResistance
    ) -> NDArray[np.float64]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[ThermalConductance], other: Time
    ) -> QuantityArray[HeatCapacity]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[ThermalConductivity], other: Length
    ) -> QuantityArray[ThermalConductance]: ...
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
        self: _QuantityArrayOperators[ThermalResistance], other: HeatCapacity
    ) -> QuantityArray[Time]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[ThermalResistance], other: Power
    ) -> QuantityArray[TemperatureDelta]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[ThermalResistance], other: Proportion
    ) -> QuantityArray[ThermalResistance]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[ThermalResistance], other: ThermalConductance
    ) -> NDArray[np.float64]: ...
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
        self: _QuantityArrayOperators[Time], other: BaudRate | Frequency | SampleRate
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
        self: _QuantityArrayOperators[Time], other: EnergyDensity | Pressure | Stress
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
        self: _QuantityArrayOperators[Time], other: FrequencyDrift | FrequencySquared
    ) -> QuantityArray[Frequency]: ...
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
        self: _QuantityArrayOperators[Time], other: Impulse | Momentum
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
        self: _QuantityArrayOperators[Time], other: Power
    ) -> QuantityArray[Energy]: ...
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
        self: _QuantityArrayOperators[Time], other: Snap
    ) -> QuantityArray[Jerk]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Time], other: SpecificCurrent
    ) -> QuantityArray[SpecificCharge]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Time], other: SpecificEnergy | VelocitySquared
    ) -> QuantityArray[KinematicViscosity]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Time], other: SpecificPower
    ) -> QuantityArray[SpecificEnergy]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Time], other: SurfaceActivity
    ) -> QuantityArray[ReciprocalArea]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Time], other: SurfaceTension
    ) -> QuantityArray[MassFlowRate]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Time], other: ThermalConductance
    ) -> QuantityArray[HeatCapacity]: ...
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
        self: _QuantityArrayOperators[TimeCubed], other: FrequencySquared
    ) -> QuantityArray[Time]: ...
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
        self: _QuantityArrayOperators[TimeFourthPower], other: FrequencySquared
    ) -> QuantityArray[TimeSquared]: ...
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
        self: _QuantityArrayOperators[TimeSquared], other: FrequencySquared
    ) -> NDArray[np.float64]: ...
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
        self: _QuantityArrayOperators[TimeSquared],
        other: SpecificEnergy | VelocitySquared,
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
        self: _QuantityArrayOperators[Velocity], other: AngularVelocity | Frequency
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
        self: _QuantityArrayOperators[Velocity], other: EnergyDensity | Pressure
    ) -> QuantityArray[HeatFlux]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Velocity], other: Force
    ) -> QuantityArray[Power]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Velocity], other: FrequencySquared
    ) -> QuantityArray[Jerk]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Velocity], other: Impulse | Momentum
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
        self: _QuantityArrayOperators[Velocity], other: Permeability
    ) -> QuantityArray[Resistance]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Velocity], other: Permittivity
    ) -> QuantityArray[Conductance]: ...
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
        self: _QuantityArrayOperators[VelocitySquared], other: ReciprocalArea
    ) -> QuantityArray[FrequencySquared]: ...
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
        self: _QuantityArrayOperators[VoltageSquared], other: ReciprocalArea
    ) -> QuantityArray[ElectricFieldStrengthSquared]: ...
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
        self: _QuantityArrayOperators[Volume], other: EnergyDensity | Pressure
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
        self: _QuantityArrayOperators[Volume], other: FuelEconomy | ReciprocalArea
    ) -> QuantityArray[Length]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[Volume], other: MolarConcentration
    ) -> QuantityArray[AmountOfSubstance]: ...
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
        self: _QuantityArrayOperators[VolumetricFlowRate], other: ActivityConcentration
    ) -> QuantityArray[FrequencySquared]: ...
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
        self: _QuantityArrayOperators[VolumetricFlowRate],
        other: EnergyDensity | Pressure,
    ) -> QuantityArray[Power]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[VolumetricFlowRate], other: MolarConcentration
    ) -> QuantityArray[MolarFlowRate]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[VolumetricFlowRate], other: Proportion
    ) -> QuantityArray[VolumetricFlowRate]: ...
    @overload
    def __rmul__(
        self: _QuantityArrayOperators[VolumetricFlowRate], other: ReciprocalArea
    ) -> QuantityArray[Velocity]: ...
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

    @overload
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
        self: _QuantityArrayOperators[Acceleration], other: Snap
    ) -> QuantityArray[FrequencySquared]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Acceleration],
        other: SpecificEnergy | VelocitySquared,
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
        self: _QuantityArrayOperators[Activity], other: Activity
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[ActivityConcentration],
        other: Activity | Frequency,
    ) -> QuantityArray[Volume]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[ActivityConcentration],
        other: ActivityConcentration,
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[ActivityConcentration], other: FrequencySquared
    ) -> QuantityArray[VolumetricFlowRate]: ...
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
        self: _QuantityArrayOperators[AngularDisplacement], other: AngularAcceleration
    ) -> QuantityArray[FrequencySquared]: ...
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
        self: _QuantityArrayOperators[AngularVelocity], other: AngularJerk
    ) -> QuantityArray[FrequencySquared]: ...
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
        self: _QuantityArrayOperators[Area], other: Activity | Frequency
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
        self: _QuantityArrayOperators[Area], other: Impulse | Momentum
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
        self: _QuantityArrayOperators[Area], other: Power
    ) -> QuantityArray[HeatFlux]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Area], other: Proportion
    ) -> QuantityArray[ReciprocalArea]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Area], other: SpecificEnergy | VelocitySquared
    ) -> QuantityArray[FrequencySquared]: ...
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
        self: _QuantityArrayOperators[Charge], other: SurfaceChargeDensity
    ) -> QuantityArray[ReciprocalArea]: ...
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
        self: _QuantityArrayOperators[Current], other: CurrentDensity
    ) -> QuantityArray[ReciprocalArea]: ...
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
        self: _QuantityArrayOperators[Density], other: EnergyDensity | Pressure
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
        self: _QuantityArrayOperators[DynamicViscosity],
        other: EnergyDensity | Pressure | Stress,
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
        self: _QuantityArrayOperators[DynamicViscosity], other: Impulse | Momentum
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
        self: _QuantityArrayOperators[ElectricFieldStrength],
        other: ElectricFluxDensity | SurfaceChargeDensity,
    ) -> QuantityArray[Permittivity]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[ElectricFieldStrength],
        other: EnergyDensity | Pressure,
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
        other: EnergyDensity | Pressure,
    ) -> QuantityArray[Permittivity]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[ElectricFieldStrengthSquared], other: HeatFlux
    ) -> QuantityArray[Conductance]: ...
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
        self: _QuantityArrayOperators[ElectricalConductivity], other: ReciprocalArea
    ) -> QuantityArray[ResistancePerLength]: ...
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
        self: _QuantityArrayOperators[ElectricalResistivity], other: ResistancePerLength
    ) -> QuantityArray[ReciprocalArea]: ...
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
        self: _QuantityArrayOperators[Energy], other: SurfaceTension
    ) -> QuantityArray[ReciprocalArea]: ...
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
        self: _QuantityArrayOperators[EnergyDensity], other: EnergyDensity | Pressure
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
        self: _QuantityArrayOperators[FirstMomentOfMass], other: Force
    ) -> QuantityArray[FrequencySquared]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[FirstMomentOfMass], other: Impulse | Momentum
    ) -> QuantityArray[Frequency]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[FirstMomentOfMass], other: MomentOfInertia
    ) -> QuantityArray[Length]: ...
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
        self: _QuantityArrayOperators[Force], other: Energy | Torque
    ) -> QuantityArray[Length]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Force], other: EnergyDensity | Pressure
    ) -> QuantityArray[ReciprocalArea]: ...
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
        self: _QuantityArrayOperators[Force], other: Impulse | Momentum
    ) -> QuantityArray[Time]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Force], other: Jerk
    ) -> QuantityArray[SpecificActivity]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Force], other: Power
    ) -> QuantityArray[Velocity]: ...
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
        self: _QuantityArrayOperators[Frequency],
        other: EnergyDensity | Pressure | Stress,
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
        self: _QuantityArrayOperators[Frequency], other: FrequencySquared
    ) -> QuantityArray[Frequency]: ...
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
        self: _QuantityArrayOperators[Frequency], other: Impulse | Momentum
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
        self: _QuantityArrayOperators[Frequency], other: Power
    ) -> QuantityArray[Energy]: ...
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
        self: _QuantityArrayOperators[Frequency],
        other: SpecificEnergy | VelocitySquared,
    ) -> QuantityArray[KinematicViscosity]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Frequency], other: SurfaceActivity
    ) -> QuantityArray[ReciprocalArea]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Frequency], other: SurfaceTension
    ) -> QuantityArray[MassFlowRate]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Frequency], other: ThermalConductance
    ) -> QuantityArray[HeatCapacity]: ...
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
        self: _QuantityArrayOperators[Frequency], other: Voltage
    ) -> QuantityArray[MagneticFlux]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Frequency], other: VolumetricFlowRate
    ) -> QuantityArray[Volume]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[FrequencyDrift], other: Acceleration
    ) -> QuantityArray[Length]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[FrequencyDrift], other: Frequency
    ) -> QuantityArray[Time]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[FrequencyDrift], other: FrequencyDrift
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[FrequencySquared], other: Acceleration
    ) -> QuantityArray[Length]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[FrequencySquared], other: AngularAcceleration
    ) -> QuantityArray[AngularDisplacement]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[FrequencySquared], other: AngularJerk
    ) -> QuantityArray[AngularVelocity]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[FrequencySquared], other: Force
    ) -> QuantityArray[FirstMomentOfMass]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[FrequencySquared], other: Frequency
    ) -> QuantityArray[Time]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[FrequencySquared], other: FrequencySquared
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[FrequencySquared], other: HeatFlux
    ) -> QuantityArray[MassFlowRate]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[FrequencySquared], other: Jerk
    ) -> QuantityArray[Velocity]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[FrequencySquared], other: Proportion
    ) -> QuantityArray[TimeSquared]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[FrequencySquared], other: Snap
    ) -> QuantityArray[Acceleration]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[FrequencySquared],
        other: SpecificEnergy | VelocitySquared,
    ) -> QuantityArray[Area]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[FrequencySquared], other: SpecificPower
    ) -> QuantityArray[KinematicViscosity]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[FrequencySquared], other: SurfaceTension
    ) -> QuantityArray[Mass]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[FrequencySquared], other: Time
    ) -> QuantityArray[TimeCubed]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[FrequencySquared], other: TimeSquared
    ) -> QuantityArray[TimeFourthPower]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[FuelConsumption], other: FuelConsumption
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[FuelConsumption], other: Proportion
    ) -> QuantityArray[FuelEconomy]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[FuelConsumption], other: Volume
    ) -> QuantityArray[Length]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[FuelEconomy], other: FuelEconomy
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[FuelEconomy], other: Length
    ) -> QuantityArray[Volume]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[FuelEconomy], other: Proportion
    ) -> QuantityArray[FuelConsumption]: ...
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
        self: _QuantityArrayOperators[HeatCapacity], other: ThermalConductance
    ) -> QuantityArray[Frequency]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[HeatCapacity], other: Time
    ) -> QuantityArray[ThermalResistance]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[HeatFlux], other: ElectricFieldStrengthSquared
    ) -> QuantityArray[Resistance]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[HeatFlux], other: Fluence | SurfaceTension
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
        self: _QuantityArrayOperators[Impulse], other: DynamicViscosity
    ) -> QuantityArray[ReciprocalArea]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Impulse], other: Energy
    ) -> QuantityArray[Velocity]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Impulse], other: EnergyDensity | Pressure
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
        self: _QuantityArrayOperators[Impulse], other: Impulse | Momentum
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Impulse], other: Power
    ) -> QuantityArray[Acceleration]: ...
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
        self: _QuantityArrayOperators[KinematicViscosity], other: Frequency
    ) -> QuantityArray[ReciprocalArea]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[KinematicViscosity], other: FrequencySquared
    ) -> QuantityArray[SurfaceActivity]: ...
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
        self: _QuantityArrayOperators[KinematicViscosity],
        other: SpecificEnergy | VelocitySquared,
    ) -> QuantityArray[Frequency]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[KinematicViscosity], other: SpecificPower
    ) -> QuantityArray[FrequencySquared]: ...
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
        self: _QuantityArrayOperators[Length], other: Acceleration
    ) -> QuantityArray[FrequencySquared]: ...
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
        self: _QuantityArrayOperators[Length], other: Energy | Torque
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
        self: _QuantityArrayOperators[Length], other: Impulse | Momentum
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
        self: _QuantityArrayOperators[Length], other: Resistance
    ) -> QuantityArray[ResistancePerLength]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Length], other: SpecificEnergy | VelocitySquared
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
        self: _QuantityArrayOperators[Length], other: ThermalConductance
    ) -> QuantityArray[ThermalConductivity]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Length], other: Velocity
    ) -> QuantityArray[Frequency]: ...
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
        self: _QuantityArrayOperators[LengthTemperature], other: TemperatureGradient
    ) -> QuantityArray[ReciprocalArea]: ...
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
        self: _QuantityArrayOperators[LinearChargeDensity], other: Impulse | Momentum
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
        self: _QuantityArrayOperators[LinearChargeDensity], other: SurfaceTension
    ) -> QuantityArray[ElectricFieldStrength]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[LinearChargeDensity], other: VolumeChargeDensity
    ) -> QuantityArray[ReciprocalArea]: ...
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
        self: _QuantityArrayOperators[LuminousEnergy], other: LuminousExposure
    ) -> QuantityArray[ReciprocalArea]: ...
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
        self: _QuantityArrayOperators[LuminousFlux], other: Illuminance
    ) -> QuantityArray[ReciprocalArea]: ...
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
        self: _QuantityArrayOperators[LuminousIntensity], other: Luminance
    ) -> QuantityArray[ReciprocalArea]: ...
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
        self: _QuantityArrayOperators[MagneticFieldStrength],
        other: EnergyDensity | Pressure,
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
        self: _QuantityArrayOperators[MagneticFlux], other: Impulse | Momentum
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
        self: _QuantityArrayOperators[MagneticFlux], other: MagneticFluxDensity
    ) -> QuantityArray[ReciprocalArea]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[MagneticFlux], other: MassFlowRate
    ) -> QuantityArray[SurfaceChargeDensity]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[MagneticFlux],
        other: SpecificEnergy | VelocitySquared,
    ) -> QuantityArray[SpecificCurrent]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[MagneticFlux], other: SurfaceTension
    ) -> QuantityArray[CurrentDensity]: ...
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
        self: _QuantityArrayOperators[MagneticFluxDensity],
        other: EnergyDensity | Pressure,
    ) -> QuantityArray[MagneticFieldStrength]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[MagneticFluxDensity], other: Frequency
    ) -> QuantityArray[SpecificCharge]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[MagneticFluxDensity], other: FrequencySquared
    ) -> QuantityArray[SpecificCurrent]: ...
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
        self: _QuantityArrayOperators[Mass], other: Activity | Frequency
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
        self: _QuantityArrayOperators[Mass], other: HeatCapacity
    ) -> QuantityArray[SpecificHeatCapacity]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Mass], other: Impulse | Momentum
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
        self: _QuantityArrayOperators[Mass], other: Power
    ) -> QuantityArray[SpecificPower]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Mass], other: SurfaceTension
    ) -> QuantityArray[FrequencySquared]: ...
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
        self: _QuantityArrayOperators[MassFlowRate], other: FrequencySquared
    ) -> QuantityArray[SpecificActivity]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[MassFlowRate], other: HeatFlux
    ) -> QuantityArray[FrequencySquared]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[MassFlowRate], other: Impulse | Momentum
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
        self: _QuantityArrayOperators[MassFlowRate], other: SurfaceTension
    ) -> QuantityArray[Frequency]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[MassFlowRate], other: ThermalConductance
    ) -> QuantityArray[SpecificHeatCapacity]: ...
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
        self: _QuantityArrayOperators[Molality], other: SpecificEnergy | VelocitySquared
    ) -> QuantityArray[MolarEnergy]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Molality], other: SpecificHeatCapacity
    ) -> QuantityArray[MolarHeatCapacity]: ...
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
        self: _QuantityArrayOperators[MolarConcentration],
        other: EnergyDensity | Pressure,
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
        self: _QuantityArrayOperators[MolarEnergy], other: EnergyDensity | Pressure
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
        self: _QuantityArrayOperators[MolarEnergy],
        other: SpecificEnergy | VelocitySquared,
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
        self: _QuantityArrayOperators[MolarFlowRate], other: ThermalConductance
    ) -> QuantityArray[MolarHeatCapacity]: ...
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
        self: _QuantityArrayOperators[MolarHeatCapacity], other: ThermalConductance
    ) -> QuantityArray[MolarFlowRate]: ...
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
        self: _QuantityArrayOperators[Momentum], other: DynamicViscosity
    ) -> QuantityArray[ReciprocalArea]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Momentum], other: Energy
    ) -> QuantityArray[Velocity]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Momentum], other: EnergyDensity | Pressure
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
        self: _QuantityArrayOperators[Momentum], other: Impulse | Momentum
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Momentum], other: Power
    ) -> QuantityArray[Acceleration]: ...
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
        self: _QuantityArrayOperators[Permittivity],
        other: ElectricFluxDensity | SurfaceChargeDensity,
    ) -> QuantityArray[ElectricFieldStrength]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Permittivity], other: ElectricalConductivity
    ) -> QuantityArray[Frequency]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Permittivity], other: EnergyDensity | Pressure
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
        self: _QuantityArrayOperators[Power], other: HeatFlux
    ) -> QuantityArray[ReciprocalArea]: ...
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
        self: _QuantityArrayOperators[Power], other: TemperatureDelta
    ) -> QuantityArray[ThermalResistance]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Power], other: ThermalConductance
    ) -> QuantityArray[ReciprocalTemperature]: ...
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
        self: _QuantityArrayOperators[Pressure], other: EnergyDensity | Pressure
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
        self: _QuantityArrayOperators[Proportion], other: FrequencyDrift
    ) -> QuantityArray[FrequencyDrift]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Proportion], other: FrequencySquared
    ) -> QuantityArray[FrequencySquared]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Proportion], other: FuelConsumption
    ) -> QuantityArray[FuelConsumption]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Proportion], other: FuelEconomy
    ) -> QuantityArray[FuelEconomy]: ...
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
        self: _QuantityArrayOperators[Proportion], other: ReciprocalArea
    ) -> QuantityArray[ReciprocalArea]: ...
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
        self: _QuantityArrayOperators[Proportion], other: ThermalConductance
    ) -> QuantityArray[ThermalConductance]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Proportion], other: ThermalConductivity
    ) -> QuantityArray[ThermalConductivity]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Proportion], other: ThermalResistance
    ) -> QuantityArray[ThermalResistance]: ...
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
        self: _QuantityArrayOperators[ReciprocalArea], other: CurrentDensity
    ) -> QuantityArray[Current]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[ReciprocalArea],
        other: ElectricFieldStrengthSquared,
    ) -> QuantityArray[VoltageSquared]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[ReciprocalArea], other: EnergyDensity | Pressure
    ) -> QuantityArray[Force]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[ReciprocalArea], other: Frequency
    ) -> QuantityArray[KinematicViscosity]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[ReciprocalArea], other: HeatFlux
    ) -> QuantityArray[Power]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[ReciprocalArea], other: Illuminance
    ) -> QuantityArray[LuminousFlux]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[ReciprocalArea], other: Length
    ) -> QuantityArray[Volume]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[ReciprocalArea], other: Luminance
    ) -> QuantityArray[LuminousIntensity]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[ReciprocalArea], other: LuminousExposure
    ) -> QuantityArray[LuminousEnergy]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[ReciprocalArea], other: MagneticFluxDensity
    ) -> QuantityArray[MagneticFlux]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[ReciprocalArea], other: Proportion
    ) -> QuantityArray[Area]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[ReciprocalArea], other: ReciprocalArea
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[ReciprocalArea], other: ResistancePerLength
    ) -> QuantityArray[ElectricalResistivity]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[ReciprocalArea], other: SurfaceActivity
    ) -> QuantityArray[Frequency]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[ReciprocalArea], other: SurfaceChargeDensity
    ) -> QuantityArray[Charge]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[ReciprocalArea], other: SurfaceTension
    ) -> QuantityArray[Energy]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[ReciprocalArea], other: TemperatureGradient
    ) -> QuantityArray[LengthTemperature]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[ReciprocalArea], other: Velocity
    ) -> QuantityArray[VolumetricFlowRate]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[ReciprocalArea], other: VolumeChargeDensity
    ) -> QuantityArray[LinearChargeDensity]: ...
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
        self: _QuantityArrayOperators[ReciprocalTemperature], other: ThermalConductance
    ) -> QuantityArray[Power]: ...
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
        self: _QuantityArrayOperators[ResistancePerLength], other: ReciprocalArea
    ) -> QuantityArray[ElectricalConductivity]: ...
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
        self: _QuantityArrayOperators[SpecificActivity], other: Activity | Frequency
    ) -> QuantityArray[Mass]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[SpecificActivity], other: ActivityConcentration
    ) -> QuantityArray[Density]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[SpecificActivity], other: FrequencySquared
    ) -> QuantityArray[MassFlowRate]: ...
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
        self: _QuantityArrayOperators[SpecificCharge],
        other: SpecificEnergy | VelocitySquared,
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
        self: _QuantityArrayOperators[SpecificCurrent], other: FrequencySquared
    ) -> QuantityArray[MagneticFluxDensity]: ...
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
        self: _QuantityArrayOperators[SpecificCurrent],
        other: SpecificEnergy | VelocitySquared,
    ) -> QuantityArray[MagneticFlux]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[SpecificCurrent], other: SpecificPower
    ) -> QuantityArray[Voltage]: ...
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
        self: _QuantityArrayOperators[SpecificEnergy], other: EnergyDensity | Pressure
    ) -> QuantityArray[Density]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[SpecificEnergy], other: FrequencySquared
    ) -> QuantityArray[ReciprocalArea]: ...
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
        self: _QuantityArrayOperators[SpecificEnergy],
        other: SpecificEnergy | VelocitySquared,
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
        self: _QuantityArrayOperators[SpecificHeatCapacity],
        other: SpecificEnergy | VelocitySquared,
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
        self: _QuantityArrayOperators[SpecificHeatCapacity], other: ThermalConductance
    ) -> QuantityArray[MassFlowRate]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[SpecificHeatCapacity], other: ThermalConductivity
    ) -> QuantityArray[DynamicViscosity]: ...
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
        self: _QuantityArrayOperators[SpecificPower],
        other: SpecificEnergy | VelocitySquared,
    ) -> QuantityArray[Time]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[SpecificPower], other: SpecificPower
    ) -> QuantityArray[Proportion]: ...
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
        self: _QuantityArrayOperators[SurfaceActivity], other: Activity | Frequency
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
        self: _QuantityArrayOperators[SurfaceActivity], other: FrequencySquared
    ) -> QuantityArray[KinematicViscosity]: ...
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
        self: _QuantityArrayOperators[SurfaceActivity], other: ReciprocalArea
    ) -> QuantityArray[Time]: ...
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
        self: _QuantityArrayOperators[SurfaceChargeDensity],
        other: EnergyDensity | Pressure,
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
        self: _QuantityArrayOperators[TemperatureDelta], other: Power
    ) -> QuantityArray[ThermalConductance]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[TemperatureDelta], other: Proportion
    ) -> QuantityArray[ReciprocalTemperature]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[TemperatureDelta],
        other: SpecificEnergy | VelocitySquared,
    ) -> QuantityArray[SpecificHeatCapacity]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[TemperatureDelta], other: TemperatureDelta
    ) -> QuantityArray[Proportion]: ...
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
        self: _QuantityArrayOperators[ThermalConductance], other: HeatCapacity
    ) -> QuantityArray[Time]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[ThermalConductance], other: Power
    ) -> QuantityArray[TemperatureDelta]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[ThermalConductance], other: Proportion
    ) -> QuantityArray[ThermalResistance]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[ThermalConductance], other: ThermalConductance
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
        self: _QuantityArrayOperators[ThermalConductivity], other: ThermalConductance
    ) -> QuantityArray[Length]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[ThermalConductivity], other: ThermalConductivity
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[ThermalResistance], other: Proportion
    ) -> QuantityArray[ThermalConductance]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[ThermalResistance], other: TemperatureDelta
    ) -> QuantityArray[Power]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[ThermalResistance], other: ThermalResistance
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[ThermalResistance], other: Time
    ) -> QuantityArray[HeatCapacity]: ...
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
        self: _QuantityArrayOperators[Time], other: Fluence | SurfaceTension
    ) -> QuantityArray[HeatFlux]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Time], other: Frequency
    ) -> QuantityArray[FrequencyDrift]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Time], other: HeatCapacity
    ) -> QuantityArray[ThermalConductance]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Time], other: Impulse | Momentum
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
        self: _QuantityArrayOperators[Time], other: ReciprocalArea
    ) -> QuantityArray[SurfaceActivity]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Time], other: SpecificCharge
    ) -> QuantityArray[SpecificCurrent]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Time], other: SpecificEnergy | VelocitySquared
    ) -> QuantityArray[SpecificPower]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Time], other: SurfaceChargeDensity
    ) -> QuantityArray[CurrentDensity]: ...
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
        self: _QuantityArrayOperators[TimeCubed], other: Time
    ) -> QuantityArray[FrequencySquared]: ...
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
        self: _QuantityArrayOperators[TimeFourthPower], other: TimeSquared
    ) -> QuantityArray[FrequencySquared]: ...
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
        self: _QuantityArrayOperators[TimeSquared], other: Proportion
    ) -> QuantityArray[FrequencySquared]: ...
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
        self: _QuantityArrayOperators[Velocity], other: Impulse | Momentum
    ) -> QuantityArray[Mass]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Velocity], other: Jerk
    ) -> QuantityArray[FrequencySquared]: ...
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
        self: _QuantityArrayOperators[Velocity], other: Power
    ) -> QuantityArray[Force]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Velocity], other: Resistance
    ) -> QuantityArray[Permeability]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Velocity], other: SpecificEnergy | VelocitySquared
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
        self: _QuantityArrayOperators[VelocitySquared], other: EnergyDensity | Pressure
    ) -> QuantityArray[Density]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[VelocitySquared], other: FrequencySquared
    ) -> QuantityArray[ReciprocalArea]: ...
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
        self: _QuantityArrayOperators[VelocitySquared],
        other: SpecificEnergy | VelocitySquared,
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
        self: _QuantityArrayOperators[Voltage], other: EnergyDensity | Pressure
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
        self: _QuantityArrayOperators[Voltage], other: SpecificEnergy | VelocitySquared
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
        self: _QuantityArrayOperators[Voltage], other: Voltage
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Voltage], other: VoltageSquared
    ) -> QuantityArray[Voltage]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[VoltageSquared],
        other: ElectricFieldStrengthSquared,
    ) -> QuantityArray[ReciprocalArea]: ...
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
        self: _QuantityArrayOperators[Volume], other: Activity | Frequency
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
        self: _QuantityArrayOperators[Volume], other: Length
    ) -> QuantityArray[ReciprocalArea]: ...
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
        self: _QuantityArrayOperators[VolumeChargeDensity],
        other: EnergyDensity | Pressure,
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
        self: _QuantityArrayOperators[VolumetricFlowRate], other: FrequencySquared
    ) -> QuantityArray[ActivityConcentration]: ...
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
        self: _QuantityArrayOperators[VolumetricFlowRate], other: Velocity
    ) -> QuantityArray[ReciprocalArea]: ...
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
        self: _QuantityArrayOperators[Area], other: Numeric
    ) -> QuantityArray[ReciprocalArea]: ...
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
        self: _QuantityArrayOperators[FrequencySquared], other: Numeric
    ) -> QuantityArray[TimeSquared]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[FuelConsumption], other: Numeric
    ) -> QuantityArray[FuelEconomy]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[FuelEconomy], other: Numeric
    ) -> QuantityArray[FuelConsumption]: ...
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
        self: _QuantityArrayOperators[ReciprocalArea], other: Numeric
    ) -> QuantityArray[Area]: ...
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
        self: _QuantityArrayOperators[ThermalConductance], other: Numeric
    ) -> QuantityArray[ThermalResistance]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[ThermalResistance], other: Numeric
    ) -> QuantityArray[ThermalConductance]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[Time], other: Numeric
    ) -> QuantityArray[Frequency]: ...
    @overload
    def __rtruediv__(
        self: _QuantityArrayOperators[TimeSquared], other: Numeric
    ) -> QuantityArray[FrequencySquared]: ...
    def __rtruediv__(self, other: Any) -> Any:
        return self._operate("__rtruediv__", other)

    @overload
    def __truediv__(
        self: _QuantityArrayOperators[AbsorbedDose],
        other: QuantityArray[AbsorbedDose] | AbsorbedDose,
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[AbsorbedDose],
        other: QuantityArray[AbsorbedDoseRate] | AbsorbedDoseRate,
    ) -> QuantityArray[Time]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[AbsorbedDose],
        other: QuantityArray[Proportion] | Proportion,
    ) -> QuantityArray[AbsorbedDose]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[AbsorbedDose], other: QuantityArray[Time] | Time
    ) -> QuantityArray[AbsorbedDoseRate]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[AbsorbedDoseRate],
        other: QuantityArray[AbsorbedDoseRate] | AbsorbedDoseRate,
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[AbsorbedDoseRate],
        other: QuantityArray[Proportion] | Proportion,
    ) -> QuantityArray[AbsorbedDoseRate]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Acceleration],
        other: QuantityArray[Acceleration] | Acceleration,
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Acceleration],
        other: QuantityArray[AngularAcceleration]
        | QuantityArray[AngularVelocitySquared]
        | QuantityArray[FrequencyDrift]
        | QuantityArray[FrequencySquared]
        | AngularAcceleration
        | AngularVelocitySquared
        | FrequencyDrift
        | FrequencySquared,
    ) -> QuantityArray[Length]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Acceleration],
        other: QuantityArray[AngularVelocity]
        | QuantityArray[Frequency]
        | AngularVelocity
        | Frequency,
    ) -> QuantityArray[Velocity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Acceleration],
        other: QuantityArray[ElectricFieldStrength] | ElectricFieldStrength,
    ) -> QuantityArray[SpecificCharge]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Acceleration],
        other: QuantityArray[Impulse] | QuantityArray[Momentum] | Impulse | Momentum,
    ) -> QuantityArray[SpecificActivity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Acceleration], other: QuantityArray[Jerk] | Jerk
    ) -> QuantityArray[Time]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Acceleration],
        other: QuantityArray[Length] | Length,
    ) -> QuantityArray[FrequencySquared]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Acceleration],
        other: QuantityArray[Proportion] | Proportion,
    ) -> QuantityArray[Acceleration]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Acceleration], other: QuantityArray[Snap] | Snap
    ) -> QuantityArray[TimeSquared]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Acceleration],
        other: QuantityArray[SpecificCharge] | SpecificCharge,
    ) -> QuantityArray[ElectricFieldStrength]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Acceleration],
        other: QuantityArray[SpecificHeatCapacity] | SpecificHeatCapacity,
    ) -> QuantityArray[TemperatureGradient]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Acceleration],
        other: QuantityArray[SurfaceActivity] | SurfaceActivity,
    ) -> QuantityArray[VolumetricFlowRate]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Acceleration],
        other: QuantityArray[TemperatureGradient] | TemperatureGradient,
    ) -> QuantityArray[SpecificHeatCapacity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Acceleration], other: QuantityArray[Time] | Time
    ) -> QuantityArray[Jerk]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Acceleration],
        other: QuantityArray[TimeSquared] | TimeSquared,
    ) -> QuantityArray[Snap]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Acceleration],
        other: QuantityArray[Velocity] | Velocity,
    ) -> QuantityArray[Frequency]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Acceleration],
        other: QuantityArray[VolumetricFlowRate] | VolumetricFlowRate,
    ) -> QuantityArray[SurfaceActivity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Activity],
        other: QuantityArray[Activity] | Activity,
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Activity],
        other: QuantityArray[ActivityConcentration] | ActivityConcentration,
    ) -> QuantityArray[Volume]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Activity], other: QuantityArray[Area] | Area
    ) -> QuantityArray[SurfaceActivity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Activity], other: QuantityArray[Mass] | Mass
    ) -> QuantityArray[SpecificActivity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Activity],
        other: QuantityArray[Proportion] | Proportion,
    ) -> QuantityArray[Activity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Activity],
        other: QuantityArray[SpecificActivity] | SpecificActivity,
    ) -> QuantityArray[Mass]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Activity],
        other: QuantityArray[SurfaceActivity] | SurfaceActivity,
    ) -> QuantityArray[Area]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Activity], other: QuantityArray[Volume] | Volume
    ) -> QuantityArray[ActivityConcentration]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[ActivityConcentration],
        other: QuantityArray[ActivityConcentration] | ActivityConcentration,
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[ActivityConcentration],
        other: QuantityArray[Density] | Density,
    ) -> QuantityArray[SpecificActivity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[ActivityConcentration],
        other: QuantityArray[Proportion] | Proportion,
    ) -> QuantityArray[ActivityConcentration]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[ActivityConcentration],
        other: QuantityArray[SpecificActivity] | SpecificActivity,
    ) -> QuantityArray[Density]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[AmountOfSubstance],
        other: QuantityArray[AmountOfSubstance] | AmountOfSubstance,
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[AmountOfSubstance],
        other: QuantityArray[Mass] | Mass,
    ) -> QuantityArray[Molality]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[AmountOfSubstance],
        other: QuantityArray[Molality] | Molality,
    ) -> QuantityArray[Mass]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[AmountOfSubstance],
        other: QuantityArray[MolarConcentration] | MolarConcentration,
    ) -> QuantityArray[Volume]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[AmountOfSubstance],
        other: QuantityArray[MolarFlowRate] | MolarFlowRate,
    ) -> QuantityArray[Time]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[AmountOfSubstance],
        other: QuantityArray[Proportion] | Proportion,
    ) -> QuantityArray[AmountOfSubstance]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[AmountOfSubstance],
        other: QuantityArray[Time] | Time,
    ) -> QuantityArray[MolarFlowRate]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[AmountOfSubstance],
        other: QuantityArray[Volume] | Volume,
    ) -> QuantityArray[MolarConcentration]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[AngularAcceleration],
        other: QuantityArray[AngularAcceleration] | AngularAcceleration,
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[AngularAcceleration],
        other: QuantityArray[AngularDisplacement] | AngularDisplacement,
    ) -> QuantityArray[FrequencySquared]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[AngularAcceleration],
        other: QuantityArray[AngularJerk] | AngularJerk,
    ) -> QuantityArray[Time]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[AngularAcceleration],
        other: QuantityArray[AngularVelocity] | AngularVelocity,
    ) -> QuantityArray[Frequency]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[AngularAcceleration],
        other: QuantityArray[Frequency] | Frequency,
    ) -> QuantityArray[AngularVelocity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[AngularAcceleration],
        other: QuantityArray[FrequencySquared] | FrequencySquared,
    ) -> QuantityArray[AngularDisplacement]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[AngularAcceleration],
        other: QuantityArray[Proportion] | Proportion,
    ) -> QuantityArray[AngularAcceleration]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[AngularAcceleration],
        other: QuantityArray[Time] | Time,
    ) -> QuantityArray[AngularJerk]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[AngularDisplacement],
        other: QuantityArray[AngularAcceleration] | AngularAcceleration,
    ) -> QuantityArray[TimeSquared]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[AngularDisplacement],
        other: QuantityArray[AngularDisplacement] | AngularDisplacement,
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[AngularDisplacement],
        other: QuantityArray[AngularJerk] | AngularJerk,
    ) -> QuantityArray[TimeCubed]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[AngularDisplacement],
        other: QuantityArray[AngularVelocity] | AngularVelocity,
    ) -> QuantityArray[Time]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[AngularDisplacement],
        other: QuantityArray[Proportion] | Proportion,
    ) -> QuantityArray[AngularDisplacement]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[AngularDisplacement],
        other: QuantityArray[Time] | Time,
    ) -> QuantityArray[AngularVelocity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[AngularDisplacement],
        other: QuantityArray[TimeCubed] | TimeCubed,
    ) -> QuantityArray[AngularJerk]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[AngularDisplacement],
        other: QuantityArray[TimeSquared] | TimeSquared,
    ) -> QuantityArray[AngularAcceleration]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[AngularJerk],
        other: QuantityArray[AngularAcceleration] | AngularAcceleration,
    ) -> QuantityArray[Frequency]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[AngularJerk],
        other: QuantityArray[AngularJerk] | AngularJerk,
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[AngularJerk],
        other: QuantityArray[AngularVelocity] | AngularVelocity,
    ) -> QuantityArray[FrequencySquared]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[AngularJerk],
        other: QuantityArray[Frequency] | Frequency,
    ) -> QuantityArray[AngularAcceleration]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[AngularJerk],
        other: QuantityArray[FrequencySquared] | FrequencySquared,
    ) -> QuantityArray[AngularVelocity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[AngularJerk],
        other: QuantityArray[Proportion] | Proportion,
    ) -> QuantityArray[AngularJerk]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[AngularMomentum],
        other: QuantityArray[AngularMomentum] | AngularMomentum,
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[AngularMomentum],
        other: QuantityArray[AngularVelocity] | AngularVelocity,
    ) -> QuantityArray[MomentOfInertia]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[AngularMomentum],
        other: QuantityArray[MomentOfInertia] | MomentOfInertia,
    ) -> QuantityArray[AngularVelocity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[AngularMomentum],
        other: QuantityArray[Proportion] | Proportion,
    ) -> QuantityArray[AngularMomentum]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[AngularMomentum],
        other: QuantityArray[Time] | Time,
    ) -> QuantityArray[Torque]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[AngularMomentum],
        other: QuantityArray[Torque] | Torque,
    ) -> QuantityArray[Time]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[AngularVelocity],
        other: QuantityArray[AngularAcceleration] | AngularAcceleration,
    ) -> QuantityArray[Time]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[AngularVelocity],
        other: QuantityArray[AngularDisplacement] | AngularDisplacement,
    ) -> QuantityArray[Frequency]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[AngularVelocity],
        other: QuantityArray[AngularJerk] | AngularJerk,
    ) -> QuantityArray[TimeSquared]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[AngularVelocity],
        other: QuantityArray[AngularVelocity] | AngularVelocity,
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[AngularVelocity],
        other: QuantityArray[Frequency] | Frequency,
    ) -> QuantityArray[AngularDisplacement]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[AngularVelocity],
        other: QuantityArray[Proportion] | Proportion,
    ) -> QuantityArray[AngularVelocity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[AngularVelocity],
        other: QuantityArray[Time] | Time,
    ) -> QuantityArray[AngularAcceleration]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[AngularVelocity],
        other: QuantityArray[TimeSquared] | TimeSquared,
    ) -> QuantityArray[AngularJerk]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[AngularVelocitySquared],
        other: QuantityArray[AngularAcceleration] | AngularAcceleration,
    ) -> QuantityArray[AngularDisplacement]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[AngularVelocitySquared],
        other: QuantityArray[AngularDisplacement] | AngularDisplacement,
    ) -> QuantityArray[AngularAcceleration]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[AngularVelocitySquared],
        other: QuantityArray[AngularVelocity] | AngularVelocity,
    ) -> QuantityArray[AngularVelocity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[AngularVelocitySquared],
        other: QuantityArray[AngularVelocitySquared] | AngularVelocitySquared,
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[AngularVelocitySquared],
        other: QuantityArray[Proportion] | Proportion,
    ) -> QuantityArray[AngularVelocitySquared]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[ApparentPower],
        other: QuantityArray[ApparentPower] | ApparentPower,
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[ApparentPower],
        other: QuantityArray[Proportion] | Proportion,
    ) -> QuantityArray[ApparentPower]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Area], other: QuantityArray[Area] | Area
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Area],
        other: QuantityArray[KinematicViscosity] | KinematicViscosity,
    ) -> QuantityArray[Time]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Area], other: QuantityArray[Length] | Length
    ) -> QuantityArray[Length]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Area],
        other: QuantityArray[Proportion] | Proportion,
    ) -> QuantityArray[Area]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Area],
        other: QuantityArray[SpecificEnergy]
        | QuantityArray[VelocitySquared]
        | SpecificEnergy
        | VelocitySquared,
    ) -> QuantityArray[TimeSquared]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Area],
        other: QuantityArray[SpecificPower] | SpecificPower,
    ) -> QuantityArray[TimeCubed]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Area], other: QuantityArray[Time] | Time
    ) -> QuantityArray[KinematicViscosity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Area], other: QuantityArray[TimeCubed] | TimeCubed
    ) -> QuantityArray[SpecificPower]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[BaudRate],
        other: QuantityArray[BaudRate] | BaudRate,
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[BaudRate],
        other: QuantityArray[Proportion] | Proportion,
    ) -> QuantityArray[BaudRate]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Capacitance],
        other: QuantityArray[Capacitance] | Capacitance,
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Capacitance],
        other: QuantityArray[Conductance] | Conductance,
    ) -> QuantityArray[Time]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Capacitance],
        other: QuantityArray[Length] | Length,
    ) -> QuantityArray[Permittivity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Capacitance],
        other: QuantityArray[Permittivity] | Permittivity,
    ) -> QuantityArray[Length]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Capacitance],
        other: QuantityArray[Proportion] | Proportion,
    ) -> QuantityArray[Capacitance]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Capacitance], other: QuantityArray[Time] | Time
    ) -> QuantityArray[Conductance]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[CatalyticActivity],
        other: QuantityArray[CatalyticActivity] | CatalyticActivity,
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[CatalyticActivity],
        other: QuantityArray[Proportion] | Proportion,
    ) -> QuantityArray[CatalyticActivity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Charge],
        other: QuantityArray[AmountOfSubstance] | AmountOfSubstance,
    ) -> QuantityArray[MolarCharge]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Charge], other: QuantityArray[Area] | Area
    ) -> QuantityArray[SurfaceChargeDensity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Charge],
        other: QuantityArray[Capacitance] | Capacitance,
    ) -> QuantityArray[Voltage]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Charge], other: QuantityArray[Charge] | Charge
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Charge],
        other: QuantityArray[Conductance] | Conductance,
    ) -> QuantityArray[MagneticFlux]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Charge], other: QuantityArray[Current] | Current
    ) -> QuantityArray[Time]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Charge], other: QuantityArray[Length] | Length
    ) -> QuantityArray[LinearChargeDensity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Charge],
        other: QuantityArray[LinearChargeDensity] | LinearChargeDensity,
    ) -> QuantityArray[Length]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Charge],
        other: QuantityArray[MagneticFlux] | MagneticFlux,
    ) -> QuantityArray[Conductance]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Charge], other: QuantityArray[Mass] | Mass
    ) -> QuantityArray[SpecificCharge]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Charge],
        other: QuantityArray[MolarCharge] | MolarCharge,
    ) -> QuantityArray[AmountOfSubstance]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Charge],
        other: QuantityArray[Proportion] | Proportion,
    ) -> QuantityArray[Charge]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Charge],
        other: QuantityArray[SpecificCharge] | SpecificCharge,
    ) -> QuantityArray[Mass]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Charge],
        other: QuantityArray[SurfaceChargeDensity] | SurfaceChargeDensity,
    ) -> QuantityArray[Area]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Charge], other: QuantityArray[Time] | Time
    ) -> QuantityArray[Current]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Charge], other: QuantityArray[Voltage] | Voltage
    ) -> QuantityArray[Capacitance]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Charge], other: QuantityArray[Volume] | Volume
    ) -> QuantityArray[VolumeChargeDensity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Charge],
        other: QuantityArray[VolumeChargeDensity] | VolumeChargeDensity,
    ) -> QuantityArray[Volume]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Conductance],
        other: QuantityArray[Capacitance] | Capacitance,
    ) -> QuantityArray[Frequency]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Conductance],
        other: QuantityArray[Conductance] | Conductance,
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Conductance],
        other: QuantityArray[ElectricalConductivity] | ElectricalConductivity,
    ) -> QuantityArray[Length]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Conductance],
        other: QuantityArray[Frequency] | Frequency,
    ) -> QuantityArray[Capacitance]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Conductance],
        other: QuantityArray[Length] | Length,
    ) -> QuantityArray[ElectricalConductivity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Conductance],
        other: QuantityArray[Permittivity] | Permittivity,
    ) -> QuantityArray[Velocity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Conductance],
        other: QuantityArray[Proportion] | Proportion,
    ) -> QuantityArray[Conductance]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Conductance],
        other: QuantityArray[Velocity] | Velocity,
    ) -> QuantityArray[Permittivity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Current], other: QuantityArray[Area] | Area
    ) -> QuantityArray[CurrentDensity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Current], other: QuantityArray[Charge] | Charge
    ) -> QuantityArray[Frequency]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Current],
        other: QuantityArray[Conductance] | Conductance,
    ) -> QuantityArray[Voltage]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Current], other: QuantityArray[Current] | Current
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Current],
        other: QuantityArray[CurrentDensity] | CurrentDensity,
    ) -> QuantityArray[Area]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Current],
        other: QuantityArray[Frequency] | Frequency,
    ) -> QuantityArray[Charge]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Current],
        other: QuantityArray[KinematicViscosity] | KinematicViscosity,
    ) -> QuantityArray[SurfaceChargeDensity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Current], other: QuantityArray[Length] | Length
    ) -> QuantityArray[MagneticFieldStrength]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Current],
        other: QuantityArray[LinearChargeDensity] | LinearChargeDensity,
    ) -> QuantityArray[Velocity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Current],
        other: QuantityArray[MagneticFieldStrength] | MagneticFieldStrength,
    ) -> QuantityArray[Length]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Current], other: QuantityArray[Mass] | Mass
    ) -> QuantityArray[SpecificCurrent]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Current],
        other: QuantityArray[MassFlowRate] | MassFlowRate,
    ) -> QuantityArray[SpecificCharge]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Current],
        other: QuantityArray[MolarCharge] | MolarCharge,
    ) -> QuantityArray[MolarFlowRate]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Current],
        other: QuantityArray[MolarFlowRate] | MolarFlowRate,
    ) -> QuantityArray[MolarCharge]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Current],
        other: QuantityArray[Proportion] | Proportion,
    ) -> QuantityArray[Current]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Current],
        other: QuantityArray[SpecificCharge] | SpecificCharge,
    ) -> QuantityArray[MassFlowRate]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Current],
        other: QuantityArray[SpecificCurrent] | SpecificCurrent,
    ) -> QuantityArray[Mass]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Current],
        other: QuantityArray[SurfaceChargeDensity] | SurfaceChargeDensity,
    ) -> QuantityArray[KinematicViscosity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Current],
        other: QuantityArray[Velocity] | Velocity,
    ) -> QuantityArray[LinearChargeDensity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Current], other: QuantityArray[Voltage] | Voltage
    ) -> QuantityArray[Conductance]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Current],
        other: QuantityArray[VolumeChargeDensity] | VolumeChargeDensity,
    ) -> QuantityArray[VolumetricFlowRate]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Current],
        other: QuantityArray[VolumetricFlowRate] | VolumetricFlowRate,
    ) -> QuantityArray[VolumeChargeDensity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[CurrentDensity],
        other: QuantityArray[Charge] | Charge,
    ) -> QuantityArray[SurfaceActivity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[CurrentDensity],
        other: QuantityArray[Current] | Current,
    ) -> QuantityArray[ReciprocalArea]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[CurrentDensity],
        other: QuantityArray[CurrentDensity] | CurrentDensity,
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[CurrentDensity],
        other: QuantityArray[ElectricFieldStrength] | ElectricFieldStrength,
    ) -> QuantityArray[ElectricalConductivity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[CurrentDensity],
        other: QuantityArray[ElectricalConductivity] | ElectricalConductivity,
    ) -> QuantityArray[ElectricFieldStrength]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[CurrentDensity],
        other: QuantityArray[Frequency] | Frequency,
    ) -> QuantityArray[SurfaceChargeDensity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[CurrentDensity],
        other: QuantityArray[Proportion] | Proportion,
    ) -> QuantityArray[CurrentDensity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[CurrentDensity],
        other: QuantityArray[ReciprocalArea] | ReciprocalArea,
    ) -> QuantityArray[Current]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[CurrentDensity],
        other: QuantityArray[SurfaceActivity] | SurfaceActivity,
    ) -> QuantityArray[Charge]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[CurrentDensity],
        other: QuantityArray[SurfaceChargeDensity] | SurfaceChargeDensity,
    ) -> QuantityArray[Frequency]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[CurrentDensity],
        other: QuantityArray[Velocity] | Velocity,
    ) -> QuantityArray[VolumeChargeDensity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[CurrentDensity],
        other: QuantityArray[VolumeChargeDensity] | VolumeChargeDensity,
    ) -> QuantityArray[Velocity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[CurrentSquared],
        other: QuantityArray[Conductance] | Conductance,
    ) -> QuantityArray[Power]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[CurrentSquared],
        other: QuantityArray[Current] | Current,
    ) -> QuantityArray[Current]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[CurrentSquared],
        other: QuantityArray[CurrentSquared] | CurrentSquared,
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[CurrentSquared],
        other: QuantityArray[Power] | Power,
    ) -> QuantityArray[Conductance]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[CurrentSquared],
        other: QuantityArray[Proportion] | Proportion,
    ) -> QuantityArray[CurrentSquared]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Data], other: QuantityArray[Data] | Data
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Data], other: QuantityArray[DataRate] | DataRate
    ) -> QuantityArray[Time]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Data],
        other: QuantityArray[Proportion] | Proportion,
    ) -> QuantityArray[Data]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Data], other: QuantityArray[Time] | Time
    ) -> QuantityArray[DataRate]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[DataRate], other: QuantityArray[Data] | Data
    ) -> QuantityArray[Frequency]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[DataRate],
        other: QuantityArray[DataRate] | DataRate,
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[DataRate],
        other: QuantityArray[Frequency] | Frequency,
    ) -> QuantityArray[Data]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[DataRate],
        other: QuantityArray[Proportion] | Proportion,
    ) -> QuantityArray[DataRate]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Density], other: QuantityArray[Density] | Density
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Density],
        other: QuantityArray[MolarConcentration] | MolarConcentration,
    ) -> QuantityArray[MolarMass]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Density],
        other: QuantityArray[MolarMass] | MolarMass,
    ) -> QuantityArray[MolarConcentration]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Density],
        other: QuantityArray[Proportion] | Proportion,
    ) -> QuantityArray[Density]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[DynamicViscosity],
        other: QuantityArray[Density] | Density,
    ) -> QuantityArray[KinematicViscosity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[DynamicViscosity],
        other: QuantityArray[DynamicViscosity] | DynamicViscosity,
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[DynamicViscosity],
        other: QuantityArray[EnergyDensity]
        | QuantityArray[Pressure]
        | EnergyDensity
        | Pressure,
    ) -> QuantityArray[Time]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[DynamicViscosity],
        other: QuantityArray[FirstMomentOfMass] | FirstMomentOfMass,
    ) -> QuantityArray[SurfaceActivity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[DynamicViscosity],
        other: QuantityArray[Impulse] | QuantityArray[Momentum] | Impulse | Momentum,
    ) -> QuantityArray[ReciprocalArea]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[DynamicViscosity],
        other: QuantityArray[KinematicViscosity] | KinematicViscosity,
    ) -> QuantityArray[Density]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[DynamicViscosity],
        other: QuantityArray[LinearChargeDensity] | LinearChargeDensity,
    ) -> QuantityArray[MagneticFluxDensity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[DynamicViscosity],
        other: QuantityArray[MagneticFlux] | MagneticFlux,
    ) -> QuantityArray[VolumeChargeDensity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[DynamicViscosity],
        other: QuantityArray[MagneticFluxDensity] | MagneticFluxDensity,
    ) -> QuantityArray[LinearChargeDensity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[DynamicViscosity],
        other: QuantityArray[Proportion] | Proportion,
    ) -> QuantityArray[DynamicViscosity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[DynamicViscosity],
        other: QuantityArray[SurfaceActivity] | SurfaceActivity,
    ) -> QuantityArray[FirstMomentOfMass]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[DynamicViscosity],
        other: QuantityArray[VolumeChargeDensity] | VolumeChargeDensity,
    ) -> QuantityArray[MagneticFlux]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[ElectricFieldStrength],
        other: QuantityArray[Current] | Current,
    ) -> QuantityArray[ResistancePerLength]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[ElectricFieldStrength],
        other: QuantityArray[CurrentDensity] | CurrentDensity,
    ) -> QuantityArray[ElectricalResistivity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[ElectricFieldStrength],
        other: QuantityArray[ElectricFieldStrength] | ElectricFieldStrength,
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[ElectricFieldStrength],
        other: QuantityArray[ElectricalResistivity] | ElectricalResistivity,
    ) -> QuantityArray[CurrentDensity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[ElectricFieldStrength],
        other: QuantityArray[MagneticFieldStrength] | MagneticFieldStrength,
    ) -> QuantityArray[Resistance]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[ElectricFieldStrength],
        other: QuantityArray[MagneticFluxDensity] | MagneticFluxDensity,
    ) -> QuantityArray[Velocity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[ElectricFieldStrength],
        other: QuantityArray[Proportion] | Proportion,
    ) -> QuantityArray[ElectricFieldStrength]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[ElectricFieldStrength],
        other: QuantityArray[Resistance] | Resistance,
    ) -> QuantityArray[MagneticFieldStrength]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[ElectricFieldStrength],
        other: QuantityArray[ResistancePerLength] | ResistancePerLength,
    ) -> QuantityArray[Current]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[ElectricFieldStrength],
        other: QuantityArray[Velocity] | Velocity,
    ) -> QuantityArray[MagneticFluxDensity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[ElectricFieldStrengthSquared],
        other: QuantityArray[ElectricFieldStrength] | ElectricFieldStrength,
    ) -> QuantityArray[ElectricFieldStrength]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[ElectricFieldStrengthSquared],
        other: QuantityArray[ElectricFieldStrengthSquared]
        | ElectricFieldStrengthSquared,
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[ElectricFieldStrengthSquared],
        other: QuantityArray[HeatFlux] | HeatFlux,
    ) -> QuantityArray[Resistance]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[ElectricFieldStrengthSquared],
        other: QuantityArray[Proportion] | Proportion,
    ) -> QuantityArray[ElectricFieldStrengthSquared]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[ElectricFieldStrengthSquared],
        other: QuantityArray[ReciprocalArea] | ReciprocalArea,
    ) -> QuantityArray[VoltageSquared]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[ElectricFieldStrengthSquared],
        other: QuantityArray[Resistance] | Resistance,
    ) -> QuantityArray[HeatFlux]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[ElectricFieldStrengthSquared],
        other: QuantityArray[VoltageSquared] | VoltageSquared,
    ) -> QuantityArray[ReciprocalArea]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[ElectricFluxDensity],
        other: QuantityArray[ElectricFieldStrength] | ElectricFieldStrength,
    ) -> QuantityArray[Permittivity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[ElectricFluxDensity],
        other: QuantityArray[ElectricFluxDensity] | ElectricFluxDensity,
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[ElectricFluxDensity],
        other: QuantityArray[Permittivity] | Permittivity,
    ) -> QuantityArray[ElectricFieldStrength]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[ElectricFluxDensity],
        other: QuantityArray[Proportion] | Proportion,
    ) -> QuantityArray[ElectricFluxDensity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[ElectricalConductivity],
        other: QuantityArray[ElectricalConductivity] | ElectricalConductivity,
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[ElectricalConductivity],
        other: QuantityArray[Frequency] | Frequency,
    ) -> QuantityArray[Permittivity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[ElectricalConductivity],
        other: QuantityArray[Permittivity] | Permittivity,
    ) -> QuantityArray[Frequency]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[ElectricalConductivity],
        other: QuantityArray[Proportion] | Proportion,
    ) -> QuantityArray[ElectricalConductivity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[ElectricalResistivity],
        other: QuantityArray[Area] | Area,
    ) -> QuantityArray[ResistancePerLength]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[ElectricalResistivity],
        other: QuantityArray[ElectricalResistivity] | ElectricalResistivity,
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[ElectricalResistivity],
        other: QuantityArray[Inductance] | Inductance,
    ) -> QuantityArray[Velocity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[ElectricalResistivity],
        other: QuantityArray[KinematicViscosity] | KinematicViscosity,
    ) -> QuantityArray[Permeability]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[ElectricalResistivity],
        other: QuantityArray[Length] | Length,
    ) -> QuantityArray[Resistance]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[ElectricalResistivity],
        other: QuantityArray[Permeability] | Permeability,
    ) -> QuantityArray[KinematicViscosity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[ElectricalResistivity],
        other: QuantityArray[Proportion] | Proportion,
    ) -> QuantityArray[ElectricalResistivity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[ElectricalResistivity],
        other: QuantityArray[Resistance] | Resistance,
    ) -> QuantityArray[Length]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[ElectricalResistivity],
        other: QuantityArray[ResistancePerLength] | ResistancePerLength,
    ) -> QuantityArray[Area]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[ElectricalResistivity],
        other: QuantityArray[Velocity] | Velocity,
    ) -> QuantityArray[Inductance]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Energy],
        other: QuantityArray[Acceleration] | Acceleration,
    ) -> QuantityArray[FirstMomentOfMass]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Energy],
        other: QuantityArray[AmountOfSubstance] | AmountOfSubstance,
    ) -> QuantityArray[MolarEnergy]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Energy],
        other: QuantityArray[AngularDisplacement] | AngularDisplacement,
    ) -> QuantityArray[Torque]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Energy],
        other: QuantityArray[AngularMomentum] | AngularMomentum,
    ) -> QuantityArray[AngularVelocity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Energy],
        other: QuantityArray[AngularVelocity] | AngularVelocity,
    ) -> QuantityArray[AngularMomentum]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Energy],
        other: QuantityArray[AngularVelocitySquared] | AngularVelocitySquared,
    ) -> QuantityArray[MomentOfInertia]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Energy], other: QuantityArray[Area] | Area
    ) -> QuantityArray[Fluence]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Energy],
        other: QuantityArray[Capacitance] | Capacitance,
    ) -> QuantityArray[VoltageSquared]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Energy], other: QuantityArray[Charge] | Charge
    ) -> QuantityArray[Voltage]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Energy], other: QuantityArray[Current] | Current
    ) -> QuantityArray[MagneticFlux]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Energy],
        other: QuantityArray[CurrentSquared] | CurrentSquared,
    ) -> QuantityArray[Inductance]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Energy],
        other: QuantityArray[DynamicViscosity] | DynamicViscosity,
    ) -> QuantityArray[VolumetricFlowRate]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Energy], other: QuantityArray[Energy] | Energy
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Energy],
        other: QuantityArray[EnergyDensity]
        | QuantityArray[Pressure]
        | EnergyDensity
        | Pressure,
    ) -> QuantityArray[Volume]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Energy],
        other: QuantityArray[FirstMomentOfMass] | FirstMomentOfMass,
    ) -> QuantityArray[Acceleration]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Energy],
        other: QuantityArray[Fluence]
        | QuantityArray[SurfaceTension]
        | Fluence
        | SurfaceTension,
    ) -> QuantityArray[Area]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Energy], other: QuantityArray[Force] | Force
    ) -> QuantityArray[Length]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Energy],
        other: QuantityArray[HeatCapacity] | HeatCapacity,
    ) -> QuantityArray[TemperatureDelta]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Energy],
        other: QuantityArray[Impulse] | QuantityArray[Momentum] | Impulse | Momentum,
    ) -> QuantityArray[Velocity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Energy],
        other: QuantityArray[Inductance] | Inductance,
    ) -> QuantityArray[CurrentSquared]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Energy],
        other: QuantityArray[KinematicViscosity] | KinematicViscosity,
    ) -> QuantityArray[MassFlowRate]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Energy], other: QuantityArray[Length] | Length
    ) -> QuantityArray[Force]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Energy],
        other: QuantityArray[MagneticFlux] | MagneticFlux,
    ) -> QuantityArray[Current]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Energy], other: QuantityArray[Mass] | Mass
    ) -> QuantityArray[SpecificEnergy]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Energy],
        other: QuantityArray[MassFlowRate] | MassFlowRate,
    ) -> QuantityArray[KinematicViscosity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Energy],
        other: QuantityArray[MolarEnergy] | MolarEnergy,
    ) -> QuantityArray[AmountOfSubstance]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Energy],
        other: QuantityArray[MomentOfInertia] | MomentOfInertia,
    ) -> QuantityArray[AngularVelocitySquared]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Energy], other: QuantityArray[Power] | Power
    ) -> QuantityArray[Time]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Energy],
        other: QuantityArray[Proportion] | Proportion,
    ) -> QuantityArray[Energy]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Energy],
        other: QuantityArray[SpecificEnergy]
        | QuantityArray[VelocitySquared]
        | SpecificEnergy
        | VelocitySquared,
    ) -> QuantityArray[Mass]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Energy],
        other: QuantityArray[TemperatureDelta] | TemperatureDelta,
    ) -> QuantityArray[HeatCapacity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Energy], other: QuantityArray[Time] | Time
    ) -> QuantityArray[Power]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Energy], other: QuantityArray[Torque] | Torque
    ) -> QuantityArray[AngularDisplacement]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Energy], other: QuantityArray[Voltage] | Voltage
    ) -> QuantityArray[Charge]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Energy],
        other: QuantityArray[VoltageSquared] | VoltageSquared,
    ) -> QuantityArray[Capacitance]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Energy], other: QuantityArray[Volume] | Volume
    ) -> QuantityArray[EnergyDensity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Energy],
        other: QuantityArray[VolumetricFlowRate] | VolumetricFlowRate,
    ) -> QuantityArray[DynamicViscosity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[EnergyDensity],
        other: QuantityArray[Density] | Density,
    ) -> QuantityArray[SpecificEnergy]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[EnergyDensity],
        other: QuantityArray[DynamicViscosity] | DynamicViscosity,
    ) -> QuantityArray[Frequency]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[EnergyDensity],
        other: QuantityArray[ElectricFieldStrength] | ElectricFieldStrength,
    ) -> QuantityArray[SurfaceChargeDensity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[EnergyDensity],
        other: QuantityArray[ElectricFieldStrengthSquared]
        | ElectricFieldStrengthSquared,
    ) -> QuantityArray[Permittivity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[EnergyDensity],
        other: QuantityArray[EnergyDensity]
        | QuantityArray[Pressure]
        | EnergyDensity
        | Pressure,
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[EnergyDensity],
        other: QuantityArray[Force] | Force,
    ) -> QuantityArray[ReciprocalArea]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[EnergyDensity],
        other: QuantityArray[Frequency] | Frequency,
    ) -> QuantityArray[DynamicViscosity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[EnergyDensity],
        other: QuantityArray[Impulse] | QuantityArray[Momentum] | Impulse | Momentum,
    ) -> QuantityArray[SurfaceActivity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[EnergyDensity],
        other: QuantityArray[MagneticFieldStrength] | MagneticFieldStrength,
    ) -> QuantityArray[MagneticFluxDensity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[EnergyDensity],
        other: QuantityArray[MagneticFluxDensity] | MagneticFluxDensity,
    ) -> QuantityArray[MagneticFieldStrength]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[EnergyDensity],
        other: QuantityArray[MolarConcentration] | MolarConcentration,
    ) -> QuantityArray[MolarEnergy]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[EnergyDensity],
        other: QuantityArray[MolarEnergy] | MolarEnergy,
    ) -> QuantityArray[MolarConcentration]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[EnergyDensity],
        other: QuantityArray[Permittivity] | Permittivity,
    ) -> QuantityArray[ElectricFieldStrengthSquared]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[EnergyDensity],
        other: QuantityArray[Proportion] | Proportion,
    ) -> QuantityArray[EnergyDensity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[EnergyDensity],
        other: QuantityArray[ReciprocalArea] | ReciprocalArea,
    ) -> QuantityArray[Force]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[EnergyDensity],
        other: QuantityArray[SpecificEnergy]
        | QuantityArray[VelocitySquared]
        | SpecificEnergy
        | VelocitySquared,
    ) -> QuantityArray[Density]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[EnergyDensity],
        other: QuantityArray[SurfaceChargeDensity] | SurfaceChargeDensity,
    ) -> QuantityArray[ElectricFieldStrength]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[EnergyDensity],
        other: QuantityArray[Voltage] | Voltage,
    ) -> QuantityArray[VolumeChargeDensity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[EnergyDensity],
        other: QuantityArray[VolumeChargeDensity] | VolumeChargeDensity,
    ) -> QuantityArray[Voltage]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[EntitiesPerAmount],
        other: QuantityArray[EntitiesPerAmount] | EntitiesPerAmount,
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[EntitiesPerAmount],
        other: QuantityArray[Proportion] | Proportion,
    ) -> QuantityArray[EntitiesPerAmount]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Entropy],
        other: QuantityArray[AmountOfSubstance] | AmountOfSubstance,
    ) -> QuantityArray[MolarEntropy]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Entropy], other: QuantityArray[Entropy] | Entropy
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Entropy], other: QuantityArray[Mass] | Mass
    ) -> QuantityArray[SpecificEntropy]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Entropy],
        other: QuantityArray[MolarEntropy] | MolarEntropy,
    ) -> QuantityArray[AmountOfSubstance]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Entropy],
        other: QuantityArray[Proportion] | Proportion,
    ) -> QuantityArray[Entropy]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Entropy],
        other: QuantityArray[SpecificEntropy] | SpecificEntropy,
    ) -> QuantityArray[Mass]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[EquivalentDose],
        other: QuantityArray[EquivalentDose] | EquivalentDose,
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[EquivalentDose],
        other: QuantityArray[EquivalentDoseRate] | EquivalentDoseRate,
    ) -> QuantityArray[Time]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[EquivalentDose],
        other: QuantityArray[Proportion] | Proportion,
    ) -> QuantityArray[EquivalentDose]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[EquivalentDose], other: QuantityArray[Time] | Time
    ) -> QuantityArray[EquivalentDoseRate]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[EquivalentDoseRate],
        other: QuantityArray[EquivalentDoseRate] | EquivalentDoseRate,
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[EquivalentDoseRate],
        other: QuantityArray[Proportion] | Proportion,
    ) -> QuantityArray[EquivalentDoseRate]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Exposure],
        other: QuantityArray[Exposure] | Exposure,
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Exposure],
        other: QuantityArray[ExposureRate] | ExposureRate,
    ) -> QuantityArray[Time]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Exposure],
        other: QuantityArray[Proportion] | Proportion,
    ) -> QuantityArray[Exposure]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Exposure], other: QuantityArray[Time] | Time
    ) -> QuantityArray[ExposureRate]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[ExposureRate],
        other: QuantityArray[ExposureRate] | ExposureRate,
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[ExposureRate],
        other: QuantityArray[Proportion] | Proportion,
    ) -> QuantityArray[ExposureRate]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[FirstMomentOfMass],
        other: QuantityArray[FirstMomentOfMass] | FirstMomentOfMass,
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[FirstMomentOfMass],
        other: QuantityArray[Force] | Force,
    ) -> QuantityArray[TimeSquared]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[FirstMomentOfMass],
        other: QuantityArray[Impulse] | QuantityArray[Momentum] | Impulse | Momentum,
    ) -> QuantityArray[Time]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[FirstMomentOfMass],
        other: QuantityArray[Length] | Length,
    ) -> QuantityArray[Mass]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[FirstMomentOfMass],
        other: QuantityArray[Mass] | Mass,
    ) -> QuantityArray[Length]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[FirstMomentOfMass],
        other: QuantityArray[Proportion] | Proportion,
    ) -> QuantityArray[FirstMomentOfMass]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[FirstMomentOfMass],
        other: QuantityArray[TimeSquared] | TimeSquared,
    ) -> QuantityArray[Force]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Fluence], other: QuantityArray[Fluence] | Fluence
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Fluence],
        other: QuantityArray[HeatFlux] | HeatFlux,
    ) -> QuantityArray[Time]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Fluence],
        other: QuantityArray[Proportion] | Proportion,
    ) -> QuantityArray[Fluence]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Fluence], other: QuantityArray[Time] | Time
    ) -> QuantityArray[HeatFlux]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Force],
        other: QuantityArray[Acceleration] | Acceleration,
    ) -> QuantityArray[Mass]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Force],
        other: QuantityArray[AngularVelocity] | AngularVelocity,
    ) -> QuantityArray[Momentum]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Force], other: QuantityArray[Area] | Area
    ) -> QuantityArray[Pressure]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Force], other: QuantityArray[Charge] | Charge
    ) -> QuantityArray[ElectricFieldStrength]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Force],
        other: QuantityArray[CurrentSquared] | CurrentSquared,
    ) -> QuantityArray[Permeability]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Force],
        other: QuantityArray[DynamicViscosity] | DynamicViscosity,
    ) -> QuantityArray[KinematicViscosity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Force],
        other: QuantityArray[ElectricFieldStrength] | ElectricFieldStrength,
    ) -> QuantityArray[Charge]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Force],
        other: QuantityArray[EnergyDensity]
        | QuantityArray[Pressure]
        | EnergyDensity
        | Pressure,
    ) -> QuantityArray[Area]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Force],
        other: QuantityArray[FirstMomentOfMass] | FirstMomentOfMass,
    ) -> QuantityArray[FrequencySquared]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Force], other: QuantityArray[Force] | Force
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Force],
        other: QuantityArray[Frequency] | Frequency,
    ) -> QuantityArray[Impulse]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Force],
        other: QuantityArray[FrequencySquared] | FrequencySquared,
    ) -> QuantityArray[FirstMomentOfMass]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Force],
        other: QuantityArray[HeatCapacity] | HeatCapacity,
    ) -> QuantityArray[TemperatureGradient]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Force],
        other: QuantityArray[Impulse] | QuantityArray[Momentum] | Impulse | Momentum,
    ) -> QuantityArray[Frequency]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Force],
        other: QuantityArray[KinematicViscosity] | KinematicViscosity,
    ) -> QuantityArray[DynamicViscosity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Force], other: QuantityArray[Length] | Length
    ) -> QuantityArray[SurfaceTension]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Force],
        other: QuantityArray[LinearChargeDensity] | LinearChargeDensity,
    ) -> QuantityArray[Voltage]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Force],
        other: QuantityArray[MagneticFieldStrength] | MagneticFieldStrength,
    ) -> QuantityArray[MagneticFlux]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Force],
        other: QuantityArray[MagneticFlux] | MagneticFlux,
    ) -> QuantityArray[MagneticFieldStrength]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Force], other: QuantityArray[Mass] | Mass
    ) -> QuantityArray[Acceleration]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Force],
        other: QuantityArray[MassFlowRate] | MassFlowRate,
    ) -> QuantityArray[Velocity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Force],
        other: QuantityArray[Permeability] | Permeability,
    ) -> QuantityArray[CurrentSquared]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Force],
        other: QuantityArray[Permittivity] | Permittivity,
    ) -> QuantityArray[VoltageSquared]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Force],
        other: QuantityArray[Proportion] | Proportion,
    ) -> QuantityArray[Force]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Force],
        other: QuantityArray[SurfaceTension] | SurfaceTension,
    ) -> QuantityArray[Length]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Force],
        other: QuantityArray[TemperatureGradient] | TemperatureGradient,
    ) -> QuantityArray[HeatCapacity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Force], other: QuantityArray[Velocity] | Velocity
    ) -> QuantityArray[MassFlowRate]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Force], other: QuantityArray[Voltage] | Voltage
    ) -> QuantityArray[LinearChargeDensity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Force],
        other: QuantityArray[VoltageSquared] | VoltageSquared,
    ) -> QuantityArray[Permittivity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Frequency],
        other: QuantityArray[ActivityConcentration] | ActivityConcentration,
    ) -> QuantityArray[Volume]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Frequency], other: QuantityArray[Area] | Area
    ) -> QuantityArray[SurfaceActivity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Frequency],
        other: QuantityArray[EntitiesPerAmount] | EntitiesPerAmount,
    ) -> QuantityArray[MolarFlowRate]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Frequency],
        other: QuantityArray[Frequency] | Frequency,
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Frequency],
        other: QuantityArray[FrequencyDrift]
        | QuantityArray[FrequencySquared]
        | FrequencyDrift
        | FrequencySquared,
    ) -> QuantityArray[Time]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Frequency],
        other: QuantityArray[HeatingRate] | HeatingRate,
    ) -> QuantityArray[ReciprocalTemperature]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Frequency],
        other: QuantityArray[KinematicViscosity] | KinematicViscosity,
    ) -> QuantityArray[ReciprocalArea]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Frequency],
        other: QuantityArray[MagneticFluxDensity] | MagneticFluxDensity,
    ) -> QuantityArray[SpecificCharge]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Frequency], other: QuantityArray[Mass] | Mass
    ) -> QuantityArray[SpecificActivity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Frequency],
        other: QuantityArray[MolarFlowRate] | MolarFlowRate,
    ) -> QuantityArray[EntitiesPerAmount]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Frequency],
        other: QuantityArray[Proportion] | Proportion,
    ) -> QuantityArray[Frequency]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Frequency],
        other: QuantityArray[ReciprocalArea] | ReciprocalArea,
    ) -> QuantityArray[KinematicViscosity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Frequency],
        other: QuantityArray[ReciprocalTemperature] | ReciprocalTemperature,
    ) -> QuantityArray[HeatingRate]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Frequency],
        other: QuantityArray[SpecificActivity] | SpecificActivity,
    ) -> QuantityArray[Mass]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Frequency],
        other: QuantityArray[SpecificCharge] | SpecificCharge,
    ) -> QuantityArray[MagneticFluxDensity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Frequency],
        other: QuantityArray[SurfaceActivity] | SurfaceActivity,
    ) -> QuantityArray[Area]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Frequency], other: QuantityArray[Time] | Time
    ) -> QuantityArray[FrequencyDrift]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Frequency], other: QuantityArray[Volume] | Volume
    ) -> QuantityArray[ActivityConcentration]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[FrequencyDrift],
        other: QuantityArray[FrequencyDrift] | FrequencyDrift,
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[FrequencyDrift],
        other: QuantityArray[Proportion] | Proportion,
    ) -> QuantityArray[FrequencyDrift]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[FrequencySquared],
        other: QuantityArray[ActivityConcentration] | ActivityConcentration,
    ) -> QuantityArray[VolumetricFlowRate]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[FrequencySquared],
        other: QuantityArray[Frequency] | Frequency,
    ) -> QuantityArray[Frequency]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[FrequencySquared],
        other: QuantityArray[FrequencySquared] | FrequencySquared,
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[FrequencySquared],
        other: QuantityArray[KinematicViscosity] | KinematicViscosity,
    ) -> QuantityArray[SurfaceActivity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[FrequencySquared],
        other: QuantityArray[MagneticFluxDensity] | MagneticFluxDensity,
    ) -> QuantityArray[SpecificCurrent]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[FrequencySquared],
        other: QuantityArray[MassFlowRate] | MassFlowRate,
    ) -> QuantityArray[SpecificActivity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[FrequencySquared],
        other: QuantityArray[Proportion] | Proportion,
    ) -> QuantityArray[FrequencySquared]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[FrequencySquared],
        other: QuantityArray[SpecificActivity] | SpecificActivity,
    ) -> QuantityArray[MassFlowRate]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[FrequencySquared],
        other: QuantityArray[SpecificCurrent] | SpecificCurrent,
    ) -> QuantityArray[MagneticFluxDensity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[FrequencySquared],
        other: QuantityArray[SpecificEnergy]
        | QuantityArray[VelocitySquared]
        | SpecificEnergy
        | VelocitySquared,
    ) -> QuantityArray[ReciprocalArea]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[FrequencySquared],
        other: QuantityArray[SurfaceActivity] | SurfaceActivity,
    ) -> QuantityArray[KinematicViscosity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[FrequencySquared],
        other: QuantityArray[VolumetricFlowRate] | VolumetricFlowRate,
    ) -> QuantityArray[ActivityConcentration]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[FuelConsumption],
        other: QuantityArray[FuelConsumption] | FuelConsumption,
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[FuelConsumption],
        other: QuantityArray[Proportion] | Proportion,
    ) -> QuantityArray[FuelConsumption]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[FuelEconomy],
        other: QuantityArray[FuelEconomy] | FuelEconomy,
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[FuelEconomy],
        other: QuantityArray[Proportion] | Proportion,
    ) -> QuantityArray[FuelEconomy]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[HeatCapacity],
        other: QuantityArray[AmountOfSubstance] | AmountOfSubstance,
    ) -> QuantityArray[MolarHeatCapacity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[HeatCapacity],
        other: QuantityArray[Energy] | Energy,
    ) -> QuantityArray[ReciprocalTemperature]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[HeatCapacity],
        other: QuantityArray[HeatCapacity] | HeatCapacity,
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[HeatCapacity], other: QuantityArray[Mass] | Mass
    ) -> QuantityArray[SpecificHeatCapacity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[HeatCapacity],
        other: QuantityArray[MolarHeatCapacity] | MolarHeatCapacity,
    ) -> QuantityArray[AmountOfSubstance]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[HeatCapacity],
        other: QuantityArray[Proportion] | Proportion,
    ) -> QuantityArray[HeatCapacity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[HeatCapacity],
        other: QuantityArray[ReciprocalTemperature] | ReciprocalTemperature,
    ) -> QuantityArray[Energy]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[HeatCapacity],
        other: QuantityArray[SpecificHeatCapacity] | SpecificHeatCapacity,
    ) -> QuantityArray[Mass]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[HeatCapacity],
        other: QuantityArray[ThermalConductance] | ThermalConductance,
    ) -> QuantityArray[Time]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[HeatCapacity], other: QuantityArray[Time] | Time
    ) -> QuantityArray[ThermalConductance]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[HeatFlux],
        other: QuantityArray[Acceleration] | Acceleration,
    ) -> QuantityArray[DynamicViscosity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[HeatFlux],
        other: QuantityArray[Conductance] | Conductance,
    ) -> QuantityArray[ElectricFieldStrengthSquared]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[HeatFlux],
        other: QuantityArray[CurrentDensity] | CurrentDensity,
    ) -> QuantityArray[Voltage]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[HeatFlux],
        other: QuantityArray[DynamicViscosity] | DynamicViscosity,
    ) -> QuantityArray[Acceleration]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[HeatFlux],
        other: QuantityArray[ElectricFieldStrength] | ElectricFieldStrength,
    ) -> QuantityArray[MagneticFieldStrength]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[HeatFlux],
        other: QuantityArray[ElectricFieldStrengthSquared]
        | ElectricFieldStrengthSquared,
    ) -> QuantityArray[Conductance]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[HeatFlux], other: QuantityArray[Energy] | Energy
    ) -> QuantityArray[SurfaceActivity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[HeatFlux],
        other: QuantityArray[EnergyDensity]
        | QuantityArray[Pressure]
        | EnergyDensity
        | Pressure,
    ) -> QuantityArray[Velocity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[HeatFlux],
        other: QuantityArray[Frequency] | Frequency,
    ) -> QuantityArray[SurfaceTension]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[HeatFlux],
        other: QuantityArray[FrequencySquared] | FrequencySquared,
    ) -> QuantityArray[MassFlowRate]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[HeatFlux],
        other: QuantityArray[HeatFlux] | HeatFlux,
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[HeatFlux],
        other: QuantityArray[MagneticFieldStrength] | MagneticFieldStrength,
    ) -> QuantityArray[ElectricFieldStrength]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[HeatFlux],
        other: QuantityArray[MassFlowRate] | MassFlowRate,
    ) -> QuantityArray[FrequencySquared]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[HeatFlux], other: QuantityArray[Power] | Power
    ) -> QuantityArray[ReciprocalArea]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[HeatFlux],
        other: QuantityArray[Proportion] | Proportion,
    ) -> QuantityArray[HeatFlux]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[HeatFlux],
        other: QuantityArray[ReciprocalArea] | ReciprocalArea,
    ) -> QuantityArray[Power]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[HeatFlux],
        other: QuantityArray[SurfaceActivity] | SurfaceActivity,
    ) -> QuantityArray[Energy]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[HeatFlux],
        other: QuantityArray[SurfaceTension] | SurfaceTension,
    ) -> QuantityArray[Frequency]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[HeatFlux],
        other: QuantityArray[TemperatureGradient] | TemperatureGradient,
    ) -> QuantityArray[ThermalConductivity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[HeatFlux],
        other: QuantityArray[ThermalConductivity] | ThermalConductivity,
    ) -> QuantityArray[TemperatureGradient]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[HeatFlux], other: QuantityArray[Voltage] | Voltage
    ) -> QuantityArray[CurrentDensity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[HeatingRate],
        other: QuantityArray[Frequency] | Frequency,
    ) -> QuantityArray[TemperatureDelta]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[HeatingRate],
        other: QuantityArray[HeatingRate] | HeatingRate,
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[HeatingRate],
        other: QuantityArray[Proportion] | Proportion,
    ) -> QuantityArray[HeatingRate]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[HeatingRate],
        other: QuantityArray[TemperatureDelta] | TemperatureDelta,
    ) -> QuantityArray[Frequency]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[HeatingRate],
        other: QuantityArray[TemperatureGradient] | TemperatureGradient,
    ) -> QuantityArray[Velocity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[HeatingRate],
        other: QuantityArray[Velocity] | Velocity,
    ) -> QuantityArray[TemperatureGradient]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Illuminance],
        other: QuantityArray[Frequency] | Frequency,
    ) -> QuantityArray[LuminousExposure]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Illuminance],
        other: QuantityArray[HeatFlux] | HeatFlux,
    ) -> QuantityArray[LuminousEfficacy]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Illuminance],
        other: QuantityArray[Illuminance] | Illuminance,
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Illuminance],
        other: QuantityArray[Luminance] | Luminance,
    ) -> QuantityArray[SolidAngle]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Illuminance],
        other: QuantityArray[LuminousEfficacy] | LuminousEfficacy,
    ) -> QuantityArray[HeatFlux]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Illuminance],
        other: QuantityArray[LuminousEnergy] | LuminousEnergy,
    ) -> QuantityArray[SurfaceActivity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Illuminance],
        other: QuantityArray[LuminousExposure] | LuminousExposure,
    ) -> QuantityArray[Frequency]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Illuminance],
        other: QuantityArray[LuminousFlux] | LuminousFlux,
    ) -> QuantityArray[ReciprocalArea]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Illuminance],
        other: QuantityArray[Proportion] | Proportion,
    ) -> QuantityArray[Illuminance]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Illuminance],
        other: QuantityArray[ReciprocalArea] | ReciprocalArea,
    ) -> QuantityArray[LuminousFlux]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Illuminance],
        other: QuantityArray[SolidAngle] | SolidAngle,
    ) -> QuantityArray[Luminance]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Illuminance],
        other: QuantityArray[SurfaceActivity] | SurfaceActivity,
    ) -> QuantityArray[LuminousEnergy]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Impedance],
        other: QuantityArray[Impedance] | Impedance,
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Impedance],
        other: QuantityArray[Proportion] | Proportion,
    ) -> QuantityArray[Impedance]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Impulse], other: QuantityArray[Area] | Area
    ) -> QuantityArray[DynamicViscosity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Impulse],
        other: QuantityArray[DynamicViscosity] | DynamicViscosity,
    ) -> QuantityArray[Area]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Impulse],
        other: QuantityArray[FirstMomentOfMass] | FirstMomentOfMass,
    ) -> QuantityArray[Frequency]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Impulse], other: QuantityArray[Force] | Force
    ) -> QuantityArray[Time]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Impulse],
        other: QuantityArray[Frequency] | Frequency,
    ) -> QuantityArray[FirstMomentOfMass]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Impulse],
        other: QuantityArray[Impulse] | QuantityArray[Momentum] | Impulse | Momentum,
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Impulse], other: QuantityArray[Length] | Length
    ) -> QuantityArray[MassFlowRate]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Impulse],
        other: QuantityArray[LinearChargeDensity] | LinearChargeDensity,
    ) -> QuantityArray[MagneticFlux]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Impulse],
        other: QuantityArray[MagneticFlux] | MagneticFlux,
    ) -> QuantityArray[LinearChargeDensity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Impulse], other: QuantityArray[Mass] | Mass
    ) -> QuantityArray[Velocity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Impulse],
        other: QuantityArray[MassFlowRate] | MassFlowRate,
    ) -> QuantityArray[Length]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Impulse],
        other: QuantityArray[Proportion] | Proportion,
    ) -> QuantityArray[Impulse]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Impulse], other: QuantityArray[Time] | Time
    ) -> QuantityArray[Force]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Impulse],
        other: QuantityArray[Velocity] | Velocity,
    ) -> QuantityArray[Mass]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Inductance],
        other: QuantityArray[Inductance] | Inductance,
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Inductance], other: QuantityArray[Length] | Length
    ) -> QuantityArray[Permeability]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Inductance],
        other: QuantityArray[Permeability] | Permeability,
    ) -> QuantityArray[Length]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Inductance],
        other: QuantityArray[Proportion] | Proportion,
    ) -> QuantityArray[Inductance]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Inductance],
        other: QuantityArray[Resistance] | Resistance,
    ) -> QuantityArray[Time]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Inductance], other: QuantityArray[Time] | Time
    ) -> QuantityArray[Resistance]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Jerk],
        other: QuantityArray[Acceleration] | Acceleration,
    ) -> QuantityArray[Frequency]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Jerk],
        other: QuantityArray[AngularJerk] | AngularJerk,
    ) -> QuantityArray[Length]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Jerk],
        other: QuantityArray[ElectricFieldStrength] | ElectricFieldStrength,
    ) -> QuantityArray[SpecificCurrent]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Jerk], other: QuantityArray[Force] | Force
    ) -> QuantityArray[SpecificActivity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Jerk], other: QuantityArray[Frequency] | Frequency
    ) -> QuantityArray[Acceleration]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Jerk],
        other: QuantityArray[FrequencySquared] | FrequencySquared,
    ) -> QuantityArray[Velocity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Jerk], other: QuantityArray[Jerk] | Jerk
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Jerk],
        other: QuantityArray[Proportion] | Proportion,
    ) -> QuantityArray[Jerk]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Jerk], other: QuantityArray[Snap] | Snap
    ) -> QuantityArray[Time]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Jerk],
        other: QuantityArray[SpecificActivity] | SpecificActivity,
    ) -> QuantityArray[Force]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Jerk],
        other: QuantityArray[SpecificCurrent] | SpecificCurrent,
    ) -> QuantityArray[ElectricFieldStrength]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Jerk], other: QuantityArray[Time] | Time
    ) -> QuantityArray[Snap]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Jerk], other: QuantityArray[Velocity] | Velocity
    ) -> QuantityArray[FrequencySquared]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[KinematicViscosity],
        other: QuantityArray[Area] | Area,
    ) -> QuantityArray[Frequency]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[KinematicViscosity],
        other: QuantityArray[Frequency] | Frequency,
    ) -> QuantityArray[Area]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[KinematicViscosity],
        other: QuantityArray[KinematicViscosity] | KinematicViscosity,
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[KinematicViscosity],
        other: QuantityArray[Length] | Length,
    ) -> QuantityArray[Velocity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[KinematicViscosity],
        other: QuantityArray[MagneticFlux] | MagneticFlux,
    ) -> QuantityArray[SpecificCharge]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[KinematicViscosity],
        other: QuantityArray[Proportion] | Proportion,
    ) -> QuantityArray[KinematicViscosity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[KinematicViscosity],
        other: QuantityArray[SpecificCharge] | SpecificCharge,
    ) -> QuantityArray[MagneticFlux]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[KinematicViscosity],
        other: QuantityArray[SpecificEnergy]
        | QuantityArray[VelocitySquared]
        | SpecificEnergy
        | VelocitySquared,
    ) -> QuantityArray[Time]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[KinematicViscosity],
        other: QuantityArray[SpecificPower] | SpecificPower,
    ) -> QuantityArray[TimeSquared]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[KinematicViscosity],
        other: QuantityArray[TimeSquared] | TimeSquared,
    ) -> QuantityArray[SpecificPower]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[KinematicViscosity],
        other: QuantityArray[Velocity] | Velocity,
    ) -> QuantityArray[Length]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Length],
        other: QuantityArray[Acceleration] | Acceleration,
    ) -> QuantityArray[TimeSquared]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Length],
        other: QuantityArray[AngularDisplacement]
        | QuantityArray[Proportion]
        | AngularDisplacement
        | Proportion,
    ) -> QuantityArray[Length]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Length],
        other: QuantityArray[Conductance] | Conductance,
    ) -> QuantityArray[ElectricalResistivity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Length],
        other: QuantityArray[ElectricalResistivity] | ElectricalResistivity,
    ) -> QuantityArray[Conductance]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Length],
        other: QuantityArray[FuelEconomy]
        | QuantityArray[ReciprocalArea]
        | FuelEconomy
        | ReciprocalArea,
    ) -> QuantityArray[Volume]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Length], other: QuantityArray[Jerk] | Jerk
    ) -> QuantityArray[TimeCubed]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Length], other: QuantityArray[Length] | Length
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Length],
        other: QuantityArray[LengthTemperature] | LengthTemperature,
    ) -> QuantityArray[ReciprocalTemperature]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Length],
        other: QuantityArray[ReciprocalTemperature] | ReciprocalTemperature,
    ) -> QuantityArray[LengthTemperature]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Length], other: QuantityArray[Snap] | Snap
    ) -> QuantityArray[TimeFourthPower]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Length], other: QuantityArray[Time] | Time
    ) -> QuantityArray[Velocity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Length],
        other: QuantityArray[TimeCubed] | TimeCubed,
    ) -> QuantityArray[Jerk]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Length],
        other: QuantityArray[TimeFourthPower] | TimeFourthPower,
    ) -> QuantityArray[Snap]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Length],
        other: QuantityArray[TimeSquared] | TimeSquared,
    ) -> QuantityArray[Acceleration]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Length], other: QuantityArray[Velocity] | Velocity
    ) -> QuantityArray[Time]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Length], other: QuantityArray[Volume] | Volume
    ) -> QuantityArray[ReciprocalArea]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[LengthTemperature],
        other: QuantityArray[Area] | Area,
    ) -> QuantityArray[TemperatureGradient]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[LengthTemperature],
        other: QuantityArray[Length] | Length,
    ) -> QuantityArray[TemperatureDelta]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[LengthTemperature],
        other: QuantityArray[LengthTemperature] | LengthTemperature,
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[LengthTemperature],
        other: QuantityArray[Proportion] | Proportion,
    ) -> QuantityArray[LengthTemperature]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[LengthTemperature],
        other: QuantityArray[TemperatureDelta] | TemperatureDelta,
    ) -> QuantityArray[Length]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[LengthTemperature],
        other: QuantityArray[TemperatureGradient] | TemperatureGradient,
    ) -> QuantityArray[Area]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[LinearChargeDensity],
        other: QuantityArray[Area] | Area,
    ) -> QuantityArray[VolumeChargeDensity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[LinearChargeDensity],
        other: QuantityArray[Capacitance] | Capacitance,
    ) -> QuantityArray[ElectricFieldStrength]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[LinearChargeDensity],
        other: QuantityArray[ElectricFieldStrength] | ElectricFieldStrength,
    ) -> QuantityArray[Capacitance]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[LinearChargeDensity],
        other: QuantityArray[ElectricalConductivity] | ElectricalConductivity,
    ) -> QuantityArray[MagneticFlux]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[LinearChargeDensity],
        other: QuantityArray[Length] | Length,
    ) -> QuantityArray[SurfaceChargeDensity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[LinearChargeDensity],
        other: QuantityArray[LinearChargeDensity] | LinearChargeDensity,
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[LinearChargeDensity],
        other: QuantityArray[MagneticFieldStrength] | MagneticFieldStrength,
    ) -> QuantityArray[Time]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[LinearChargeDensity],
        other: QuantityArray[MagneticFlux] | MagneticFlux,
    ) -> QuantityArray[ElectricalConductivity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[LinearChargeDensity],
        other: QuantityArray[Permittivity] | Permittivity,
    ) -> QuantityArray[Voltage]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[LinearChargeDensity],
        other: QuantityArray[Proportion] | Proportion,
    ) -> QuantityArray[LinearChargeDensity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[LinearChargeDensity],
        other: QuantityArray[SurfaceChargeDensity] | SurfaceChargeDensity,
    ) -> QuantityArray[Length]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[LinearChargeDensity],
        other: QuantityArray[Time] | Time,
    ) -> QuantityArray[MagneticFieldStrength]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[LinearChargeDensity],
        other: QuantityArray[Voltage] | Voltage,
    ) -> QuantityArray[Permittivity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[LinearChargeDensity],
        other: QuantityArray[VolumeChargeDensity] | VolumeChargeDensity,
    ) -> QuantityArray[Area]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Luminance],
        other: QuantityArray[Luminance] | Luminance,
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Luminance],
        other: QuantityArray[LuminousIntensity] | LuminousIntensity,
    ) -> QuantityArray[ReciprocalArea]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Luminance],
        other: QuantityArray[Proportion] | Proportion,
    ) -> QuantityArray[Luminance]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Luminance],
        other: QuantityArray[ReciprocalArea] | ReciprocalArea,
    ) -> QuantityArray[LuminousIntensity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[LuminousEfficacy],
        other: QuantityArray[LuminousEfficacy] | LuminousEfficacy,
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[LuminousEfficacy],
        other: QuantityArray[Proportion] | Proportion,
    ) -> QuantityArray[LuminousEfficacy]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[LuminousEnergy], other: QuantityArray[Area] | Area
    ) -> QuantityArray[LuminousExposure]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[LuminousEnergy],
        other: QuantityArray[Energy] | Energy,
    ) -> QuantityArray[LuminousEfficacy]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[LuminousEnergy],
        other: QuantityArray[LuminousEfficacy] | LuminousEfficacy,
    ) -> QuantityArray[Energy]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[LuminousEnergy],
        other: QuantityArray[LuminousEnergy] | LuminousEnergy,
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[LuminousEnergy],
        other: QuantityArray[LuminousExposure] | LuminousExposure,
    ) -> QuantityArray[Area]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[LuminousEnergy],
        other: QuantityArray[LuminousFlux] | LuminousFlux,
    ) -> QuantityArray[Time]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[LuminousEnergy],
        other: QuantityArray[Proportion] | Proportion,
    ) -> QuantityArray[LuminousEnergy]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[LuminousEnergy], other: QuantityArray[Time] | Time
    ) -> QuantityArray[LuminousFlux]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[LuminousExposure],
        other: QuantityArray[Illuminance] | Illuminance,
    ) -> QuantityArray[Time]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[LuminousExposure],
        other: QuantityArray[LuminousEfficacy] | LuminousEfficacy,
    ) -> QuantityArray[SurfaceTension]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[LuminousExposure],
        other: QuantityArray[LuminousEnergy] | LuminousEnergy,
    ) -> QuantityArray[ReciprocalArea]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[LuminousExposure],
        other: QuantityArray[LuminousExposure] | LuminousExposure,
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[LuminousExposure],
        other: QuantityArray[Proportion] | Proportion,
    ) -> QuantityArray[LuminousExposure]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[LuminousExposure],
        other: QuantityArray[ReciprocalArea] | ReciprocalArea,
    ) -> QuantityArray[LuminousEnergy]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[LuminousExposure],
        other: QuantityArray[SurfaceTension] | SurfaceTension,
    ) -> QuantityArray[LuminousEfficacy]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[LuminousExposure],
        other: QuantityArray[Time] | Time,
    ) -> QuantityArray[Illuminance]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[LuminousFlux], other: QuantityArray[Area] | Area
    ) -> QuantityArray[Illuminance]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[LuminousFlux],
        other: QuantityArray[Frequency] | Frequency,
    ) -> QuantityArray[LuminousEnergy]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[LuminousFlux],
        other: QuantityArray[Illuminance] | Illuminance,
    ) -> QuantityArray[Area]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[LuminousFlux],
        other: QuantityArray[KinematicViscosity] | KinematicViscosity,
    ) -> QuantityArray[LuminousExposure]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[LuminousFlux],
        other: QuantityArray[LuminousEfficacy] | LuminousEfficacy,
    ) -> QuantityArray[Power]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[LuminousFlux],
        other: QuantityArray[LuminousEnergy] | LuminousEnergy,
    ) -> QuantityArray[Frequency]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[LuminousFlux],
        other: QuantityArray[LuminousExposure] | LuminousExposure,
    ) -> QuantityArray[KinematicViscosity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[LuminousFlux],
        other: QuantityArray[LuminousFlux] | LuminousFlux,
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[LuminousFlux],
        other: QuantityArray[LuminousIntensity] | LuminousIntensity,
    ) -> QuantityArray[SolidAngle]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[LuminousFlux], other: QuantityArray[Power] | Power
    ) -> QuantityArray[LuminousEfficacy]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[LuminousFlux],
        other: QuantityArray[Proportion] | Proportion,
    ) -> QuantityArray[LuminousFlux]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[LuminousFlux],
        other: QuantityArray[SolidAngle] | SolidAngle,
    ) -> QuantityArray[LuminousIntensity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[LuminousIntensity],
        other: QuantityArray[Area] | Area,
    ) -> QuantityArray[Luminance]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[LuminousIntensity],
        other: QuantityArray[Luminance] | Luminance,
    ) -> QuantityArray[Area]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[LuminousIntensity],
        other: QuantityArray[LuminousIntensity] | LuminousIntensity,
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[LuminousIntensity],
        other: QuantityArray[Proportion] | Proportion,
    ) -> QuantityArray[LuminousIntensity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MagneticFieldStrength],
        other: QuantityArray[Conductance] | Conductance,
    ) -> QuantityArray[ElectricFieldStrength]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MagneticFieldStrength],
        other: QuantityArray[CurrentDensity] | CurrentDensity,
    ) -> QuantityArray[Length]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MagneticFieldStrength],
        other: QuantityArray[DynamicViscosity] | DynamicViscosity,
    ) -> QuantityArray[SpecificCharge]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MagneticFieldStrength],
        other: QuantityArray[ElectricFieldStrength] | ElectricFieldStrength,
    ) -> QuantityArray[Conductance]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MagneticFieldStrength],
        other: QuantityArray[ElectricalConductivity] | ElectricalConductivity,
    ) -> QuantityArray[Voltage]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MagneticFieldStrength],
        other: QuantityArray[Frequency] | Frequency,
    ) -> QuantityArray[LinearChargeDensity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MagneticFieldStrength],
        other: QuantityArray[KinematicViscosity] | KinematicViscosity,
    ) -> QuantityArray[VolumeChargeDensity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MagneticFieldStrength],
        other: QuantityArray[Length] | Length,
    ) -> QuantityArray[CurrentDensity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MagneticFieldStrength],
        other: QuantityArray[LinearChargeDensity] | LinearChargeDensity,
    ) -> QuantityArray[Frequency]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MagneticFieldStrength],
        other: QuantityArray[MagneticFieldStrength] | MagneticFieldStrength,
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MagneticFieldStrength],
        other: QuantityArray[Proportion] | Proportion,
    ) -> QuantityArray[MagneticFieldStrength]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MagneticFieldStrength],
        other: QuantityArray[SpecificCharge] | SpecificCharge,
    ) -> QuantityArray[DynamicViscosity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MagneticFieldStrength],
        other: QuantityArray[SurfaceChargeDensity] | SurfaceChargeDensity,
    ) -> QuantityArray[Velocity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MagneticFieldStrength],
        other: QuantityArray[Velocity] | Velocity,
    ) -> QuantityArray[SurfaceChargeDensity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MagneticFieldStrength],
        other: QuantityArray[Voltage] | Voltage,
    ) -> QuantityArray[ElectricalConductivity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MagneticFieldStrength],
        other: QuantityArray[VolumeChargeDensity] | VolumeChargeDensity,
    ) -> QuantityArray[KinematicViscosity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MagneticFlux], other: QuantityArray[Area] | Area
    ) -> QuantityArray[MagneticFluxDensity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MagneticFlux],
        other: QuantityArray[Charge] | Charge,
    ) -> QuantityArray[Resistance]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MagneticFlux],
        other: QuantityArray[Current] | Current,
    ) -> QuantityArray[Inductance]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MagneticFlux],
        other: QuantityArray[ElectricalResistivity] | ElectricalResistivity,
    ) -> QuantityArray[LinearChargeDensity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MagneticFlux],
        other: QuantityArray[Inductance] | Inductance,
    ) -> QuantityArray[Current]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MagneticFlux],
        other: QuantityArray[LinearChargeDensity] | LinearChargeDensity,
    ) -> QuantityArray[ElectricalResistivity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MagneticFlux],
        other: QuantityArray[MagneticFlux] | MagneticFlux,
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MagneticFlux],
        other: QuantityArray[MagneticFluxDensity] | MagneticFluxDensity,
    ) -> QuantityArray[Area]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MagneticFlux],
        other: QuantityArray[Proportion] | Proportion,
    ) -> QuantityArray[MagneticFlux]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MagneticFlux],
        other: QuantityArray[Resistance] | Resistance,
    ) -> QuantityArray[Charge]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MagneticFlux], other: QuantityArray[Time] | Time
    ) -> QuantityArray[Voltage]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MagneticFlux],
        other: QuantityArray[Voltage] | Voltage,
    ) -> QuantityArray[Time]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MagneticFluxDensity],
        other: QuantityArray[CurrentDensity] | CurrentDensity,
    ) -> QuantityArray[Inductance]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MagneticFluxDensity],
        other: QuantityArray[ElectricalResistivity] | ElectricalResistivity,
    ) -> QuantityArray[VolumeChargeDensity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MagneticFluxDensity],
        other: QuantityArray[Inductance] | Inductance,
    ) -> QuantityArray[CurrentDensity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MagneticFluxDensity],
        other: QuantityArray[LinearChargeDensity] | LinearChargeDensity,
    ) -> QuantityArray[ResistancePerLength]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MagneticFluxDensity],
        other: QuantityArray[MagneticFieldStrength] | MagneticFieldStrength,
    ) -> QuantityArray[Permeability]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MagneticFluxDensity],
        other: QuantityArray[MagneticFlux] | MagneticFlux,
    ) -> QuantityArray[ReciprocalArea]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MagneticFluxDensity],
        other: QuantityArray[MagneticFluxDensity] | MagneticFluxDensity,
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MagneticFluxDensity],
        other: QuantityArray[Permeability] | Permeability,
    ) -> QuantityArray[MagneticFieldStrength]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MagneticFluxDensity],
        other: QuantityArray[Proportion] | Proportion,
    ) -> QuantityArray[MagneticFluxDensity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MagneticFluxDensity],
        other: QuantityArray[ReciprocalArea] | ReciprocalArea,
    ) -> QuantityArray[MagneticFlux]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MagneticFluxDensity],
        other: QuantityArray[Resistance] | Resistance,
    ) -> QuantityArray[SurfaceChargeDensity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MagneticFluxDensity],
        other: QuantityArray[ResistancePerLength] | ResistancePerLength,
    ) -> QuantityArray[LinearChargeDensity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MagneticFluxDensity],
        other: QuantityArray[SurfaceChargeDensity] | SurfaceChargeDensity,
    ) -> QuantityArray[Resistance]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MagneticFluxDensity],
        other: QuantityArray[VolumeChargeDensity] | VolumeChargeDensity,
    ) -> QuantityArray[ElectricalResistivity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Magnetization],
        other: QuantityArray[Magnetization] | Magnetization,
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Magnetization],
        other: QuantityArray[Proportion] | Proportion,
    ) -> QuantityArray[Magnetization]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Mass],
        other: QuantityArray[AmountOfSubstance] | AmountOfSubstance,
    ) -> QuantityArray[MolarMass]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Mass], other: QuantityArray[Density] | Density
    ) -> QuantityArray[Volume]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Mass], other: QuantityArray[HeatFlux] | HeatFlux
    ) -> QuantityArray[TimeCubed]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Mass], other: QuantityArray[Mass] | Mass
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Mass],
        other: QuantityArray[MassFlowRate] | MassFlowRate,
    ) -> QuantityArray[Time]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Mass], other: QuantityArray[MolarMass] | MolarMass
    ) -> QuantityArray[AmountOfSubstance]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Mass],
        other: QuantityArray[Proportion] | Proportion,
    ) -> QuantityArray[Mass]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Mass],
        other: QuantityArray[SurfaceTension] | SurfaceTension,
    ) -> QuantityArray[TimeSquared]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Mass], other: QuantityArray[Time] | Time
    ) -> QuantityArray[MassFlowRate]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Mass], other: QuantityArray[TimeCubed] | TimeCubed
    ) -> QuantityArray[HeatFlux]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Mass],
        other: QuantityArray[TimeSquared] | TimeSquared,
    ) -> QuantityArray[SurfaceTension]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Mass], other: QuantityArray[Volume] | Volume
    ) -> QuantityArray[Density]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MassFlowRate],
        other: QuantityArray[Charge] | Charge,
    ) -> QuantityArray[MagneticFluxDensity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MassFlowRate],
        other: QuantityArray[Density] | Density,
    ) -> QuantityArray[VolumetricFlowRate]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MassFlowRate],
        other: QuantityArray[DynamicViscosity] | DynamicViscosity,
    ) -> QuantityArray[Length]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MassFlowRate],
        other: QuantityArray[Frequency] | Frequency,
    ) -> QuantityArray[Mass]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MassFlowRate],
        other: QuantityArray[HeatFlux] | HeatFlux,
    ) -> QuantityArray[TimeSquared]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MassFlowRate],
        other: QuantityArray[Length] | Length,
    ) -> QuantityArray[DynamicViscosity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MassFlowRate],
        other: QuantityArray[MagneticFlux] | MagneticFlux,
    ) -> QuantityArray[SurfaceChargeDensity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MassFlowRate],
        other: QuantityArray[MagneticFluxDensity] | MagneticFluxDensity,
    ) -> QuantityArray[Charge]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MassFlowRate], other: QuantityArray[Mass] | Mass
    ) -> QuantityArray[Frequency]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MassFlowRate],
        other: QuantityArray[MassFlowRate] | MassFlowRate,
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MassFlowRate],
        other: QuantityArray[MolarFlowRate] | MolarFlowRate,
    ) -> QuantityArray[MolarMass]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MassFlowRate],
        other: QuantityArray[MolarMass] | MolarMass,
    ) -> QuantityArray[MolarFlowRate]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MassFlowRate],
        other: QuantityArray[Proportion] | Proportion,
    ) -> QuantityArray[MassFlowRate]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MassFlowRate],
        other: QuantityArray[SurfaceChargeDensity] | SurfaceChargeDensity,
    ) -> QuantityArray[MagneticFlux]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MassFlowRate],
        other: QuantityArray[SurfaceTension] | SurfaceTension,
    ) -> QuantityArray[Time]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MassFlowRate], other: QuantityArray[Time] | Time
    ) -> QuantityArray[SurfaceTension]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MassFlowRate],
        other: QuantityArray[TimeSquared] | TimeSquared,
    ) -> QuantityArray[HeatFlux]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MassFlowRate],
        other: QuantityArray[VolumetricFlowRate] | VolumetricFlowRate,
    ) -> QuantityArray[Density]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Molality],
        other: QuantityArray[Molality] | Molality,
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Molality],
        other: QuantityArray[Proportion] | Proportion,
    ) -> QuantityArray[Molality]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MolarCharge],
        other: QuantityArray[Charge] | Charge,
    ) -> QuantityArray[EntitiesPerAmount]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MolarCharge],
        other: QuantityArray[EntitiesPerAmount] | EntitiesPerAmount,
    ) -> QuantityArray[Charge]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MolarCharge],
        other: QuantityArray[MolarCharge] | MolarCharge,
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MolarCharge],
        other: QuantityArray[MolarMass] | MolarMass,
    ) -> QuantityArray[SpecificCharge]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MolarCharge],
        other: QuantityArray[MolarVolume] | MolarVolume,
    ) -> QuantityArray[VolumeChargeDensity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MolarCharge],
        other: QuantityArray[Proportion] | Proportion,
    ) -> QuantityArray[MolarCharge]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MolarCharge],
        other: QuantityArray[SpecificCharge] | SpecificCharge,
    ) -> QuantityArray[MolarMass]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MolarCharge],
        other: QuantityArray[VolumeChargeDensity] | VolumeChargeDensity,
    ) -> QuantityArray[MolarVolume]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MolarConcentration],
        other: QuantityArray[Density] | Density,
    ) -> QuantityArray[Molality]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MolarConcentration],
        other: QuantityArray[Molality] | Molality,
    ) -> QuantityArray[Density]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MolarConcentration],
        other: QuantityArray[MolarConcentration] | MolarConcentration,
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MolarConcentration],
        other: QuantityArray[Proportion] | Proportion,
    ) -> QuantityArray[MolarConcentration]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MolarEnergy],
        other: QuantityArray[Energy] | Energy,
    ) -> QuantityArray[EntitiesPerAmount]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MolarEnergy],
        other: QuantityArray[EnergyDensity]
        | QuantityArray[Pressure]
        | EnergyDensity
        | Pressure,
    ) -> QuantityArray[MolarVolume]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MolarEnergy],
        other: QuantityArray[EntitiesPerAmount] | EntitiesPerAmount,
    ) -> QuantityArray[Energy]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MolarEnergy],
        other: QuantityArray[MolarCharge] | MolarCharge,
    ) -> QuantityArray[Voltage]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MolarEnergy],
        other: QuantityArray[MolarEnergy] | MolarEnergy,
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MolarEnergy],
        other: QuantityArray[MolarHeatCapacity] | MolarHeatCapacity,
    ) -> QuantityArray[TemperatureDelta]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MolarEnergy],
        other: QuantityArray[Proportion] | Proportion,
    ) -> QuantityArray[MolarEnergy]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MolarEnergy],
        other: QuantityArray[SpecificEnergy]
        | QuantityArray[VelocitySquared]
        | SpecificEnergy
        | VelocitySquared,
    ) -> QuantityArray[MolarMass]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MolarEnergy],
        other: QuantityArray[TemperatureDelta] | TemperatureDelta,
    ) -> QuantityArray[MolarHeatCapacity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MolarEnergy],
        other: QuantityArray[Voltage] | Voltage,
    ) -> QuantityArray[MolarCharge]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MolarEntropy],
        other: QuantityArray[EntitiesPerAmount] | EntitiesPerAmount,
    ) -> QuantityArray[Entropy]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MolarEntropy],
        other: QuantityArray[Entropy] | Entropy,
    ) -> QuantityArray[EntitiesPerAmount]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MolarEntropy],
        other: QuantityArray[MolarEntropy] | MolarEntropy,
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MolarEntropy],
        other: QuantityArray[Proportion] | Proportion,
    ) -> QuantityArray[MolarEntropy]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MolarFlowRate],
        other: QuantityArray[AmountOfSubstance] | AmountOfSubstance,
    ) -> QuantityArray[Frequency]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MolarFlowRate],
        other: QuantityArray[Frequency] | Frequency,
    ) -> QuantityArray[AmountOfSubstance]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MolarFlowRate],
        other: QuantityArray[MassFlowRate] | MassFlowRate,
    ) -> QuantityArray[Molality]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MolarFlowRate],
        other: QuantityArray[Molality] | Molality,
    ) -> QuantityArray[MassFlowRate]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MolarFlowRate],
        other: QuantityArray[MolarConcentration] | MolarConcentration,
    ) -> QuantityArray[VolumetricFlowRate]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MolarFlowRate],
        other: QuantityArray[MolarFlowRate] | MolarFlowRate,
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MolarFlowRate],
        other: QuantityArray[Proportion] | Proportion,
    ) -> QuantityArray[MolarFlowRate]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MolarFlowRate],
        other: QuantityArray[VolumetricFlowRate] | VolumetricFlowRate,
    ) -> QuantityArray[MolarConcentration]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MolarHeatCapacity],
        other: QuantityArray[EntitiesPerAmount] | EntitiesPerAmount,
    ) -> QuantityArray[HeatCapacity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MolarHeatCapacity],
        other: QuantityArray[HeatCapacity] | HeatCapacity,
    ) -> QuantityArray[EntitiesPerAmount]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MolarHeatCapacity],
        other: QuantityArray[MolarEnergy] | MolarEnergy,
    ) -> QuantityArray[ReciprocalTemperature]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MolarHeatCapacity],
        other: QuantityArray[MolarHeatCapacity] | MolarHeatCapacity,
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MolarHeatCapacity],
        other: QuantityArray[MolarMass] | MolarMass,
    ) -> QuantityArray[SpecificHeatCapacity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MolarHeatCapacity],
        other: QuantityArray[Proportion] | Proportion,
    ) -> QuantityArray[MolarHeatCapacity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MolarHeatCapacity],
        other: QuantityArray[ReciprocalTemperature] | ReciprocalTemperature,
    ) -> QuantityArray[MolarEnergy]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MolarHeatCapacity],
        other: QuantityArray[SpecificHeatCapacity] | SpecificHeatCapacity,
    ) -> QuantityArray[MolarMass]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MolarMass],
        other: QuantityArray[Density] | Density,
    ) -> QuantityArray[MolarVolume]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MolarMass],
        other: QuantityArray[EntitiesPerAmount] | EntitiesPerAmount,
    ) -> QuantityArray[Mass]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MolarMass], other: QuantityArray[Mass] | Mass
    ) -> QuantityArray[EntitiesPerAmount]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MolarMass],
        other: QuantityArray[MolarMass] | MolarMass,
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MolarMass],
        other: QuantityArray[MolarVolume] | MolarVolume,
    ) -> QuantityArray[Density]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MolarMass],
        other: QuantityArray[Proportion] | Proportion,
    ) -> QuantityArray[MolarMass]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MolarVolume],
        other: QuantityArray[EntitiesPerAmount] | EntitiesPerAmount,
    ) -> QuantityArray[Volume]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MolarVolume],
        other: QuantityArray[MolarVolume] | MolarVolume,
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MolarVolume],
        other: QuantityArray[Proportion] | Proportion,
    ) -> QuantityArray[MolarVolume]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MolarVolume],
        other: QuantityArray[Volume] | Volume,
    ) -> QuantityArray[EntitiesPerAmount]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MomentOfInertia],
        other: QuantityArray[Area] | Area,
    ) -> QuantityArray[Mass]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MomentOfInertia],
        other: QuantityArray[FirstMomentOfMass] | FirstMomentOfMass,
    ) -> QuantityArray[Length]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MomentOfInertia],
        other: QuantityArray[Length] | Length,
    ) -> QuantityArray[FirstMomentOfMass]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MomentOfInertia],
        other: QuantityArray[Mass] | Mass,
    ) -> QuantityArray[Area]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MomentOfInertia],
        other: QuantityArray[MomentOfInertia] | MomentOfInertia,
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[MomentOfInertia],
        other: QuantityArray[Proportion] | Proportion,
    ) -> QuantityArray[MomentOfInertia]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Momentum],
        other: QuantityArray[AngularVelocity]
        | QuantityArray[Frequency]
        | AngularVelocity
        | Frequency,
    ) -> QuantityArray[FirstMomentOfMass]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Momentum], other: QuantityArray[Area] | Area
    ) -> QuantityArray[DynamicViscosity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Momentum],
        other: QuantityArray[DynamicViscosity] | DynamicViscosity,
    ) -> QuantityArray[Area]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Momentum],
        other: QuantityArray[FirstMomentOfMass] | FirstMomentOfMass,
    ) -> QuantityArray[Frequency]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Momentum], other: QuantityArray[Force] | Force
    ) -> QuantityArray[Time]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Momentum],
        other: QuantityArray[Impulse] | QuantityArray[Momentum] | Impulse | Momentum,
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Momentum], other: QuantityArray[Length] | Length
    ) -> QuantityArray[MassFlowRate]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Momentum],
        other: QuantityArray[LinearChargeDensity] | LinearChargeDensity,
    ) -> QuantityArray[MagneticFlux]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Momentum],
        other: QuantityArray[MagneticFlux] | MagneticFlux,
    ) -> QuantityArray[LinearChargeDensity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Momentum], other: QuantityArray[Mass] | Mass
    ) -> QuantityArray[Velocity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Momentum],
        other: QuantityArray[MassFlowRate] | MassFlowRate,
    ) -> QuantityArray[Length]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Momentum],
        other: QuantityArray[Proportion] | Proportion,
    ) -> QuantityArray[Momentum]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Momentum], other: QuantityArray[Time] | Time
    ) -> QuantityArray[Force]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Momentum],
        other: QuantityArray[Velocity] | Velocity,
    ) -> QuantityArray[Mass]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Permeability],
        other: QuantityArray[Permeability] | Permeability,
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Permeability],
        other: QuantityArray[Proportion] | Proportion,
    ) -> QuantityArray[Permeability]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Permeability],
        other: QuantityArray[ResistancePerLength] | ResistancePerLength,
    ) -> QuantityArray[Time]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Permeability], other: QuantityArray[Time] | Time
    ) -> QuantityArray[ResistancePerLength]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Permittivity],
        other: QuantityArray[ElectricalConductivity] | ElectricalConductivity,
    ) -> QuantityArray[Time]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Permittivity],
        other: QuantityArray[Permittivity] | Permittivity,
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Permittivity],
        other: QuantityArray[Proportion] | Proportion,
    ) -> QuantityArray[Permittivity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Permittivity], other: QuantityArray[Time] | Time
    ) -> QuantityArray[ElectricalConductivity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Power],
        other: QuantityArray[AngularAcceleration] | AngularAcceleration,
    ) -> QuantityArray[AngularMomentum]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Power],
        other: QuantityArray[AngularMomentum] | AngularMomentum,
    ) -> QuantityArray[AngularAcceleration]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Power],
        other: QuantityArray[AngularVelocity] | AngularVelocity,
    ) -> QuantityArray[Torque]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Power], other: QuantityArray[Area] | Area
    ) -> QuantityArray[HeatFlux]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Power],
        other: QuantityArray[Conductance] | Conductance,
    ) -> QuantityArray[VoltageSquared]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Power], other: QuantityArray[Current] | Current
    ) -> QuantityArray[Voltage]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Power],
        other: QuantityArray[CurrentSquared] | CurrentSquared,
    ) -> QuantityArray[Resistance]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Power], other: QuantityArray[Energy] | Energy
    ) -> QuantityArray[Frequency]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Power],
        other: QuantityArray[EnergyDensity]
        | QuantityArray[Pressure]
        | EnergyDensity
        | Pressure,
    ) -> QuantityArray[VolumetricFlowRate]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Power],
        other: QuantityArray[FirstMomentOfMass] | FirstMomentOfMass,
    ) -> QuantityArray[Jerk]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Power], other: QuantityArray[Force] | Force
    ) -> QuantityArray[Velocity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Power],
        other: QuantityArray[Frequency] | Frequency,
    ) -> QuantityArray[Energy]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Power],
        other: QuantityArray[HeatCapacity] | HeatCapacity,
    ) -> QuantityArray[HeatingRate]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Power], other: QuantityArray[HeatFlux] | HeatFlux
    ) -> QuantityArray[Area]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Power],
        other: QuantityArray[HeatingRate] | HeatingRate,
    ) -> QuantityArray[HeatCapacity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Power],
        other: QuantityArray[Impulse] | QuantityArray[Momentum] | Impulse | Momentum,
    ) -> QuantityArray[Acceleration]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Power], other: QuantityArray[Jerk] | Jerk
    ) -> QuantityArray[FirstMomentOfMass]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Power],
        other: QuantityArray[KinematicViscosity] | KinematicViscosity,
    ) -> QuantityArray[SurfaceTension]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Power],
        other: QuantityArray[LengthTemperature] | LengthTemperature,
    ) -> QuantityArray[ThermalConductivity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Power], other: QuantityArray[Mass] | Mass
    ) -> QuantityArray[SpecificPower]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Power],
        other: QuantityArray[MolarEnergy] | MolarEnergy,
    ) -> QuantityArray[MolarFlowRate]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Power],
        other: QuantityArray[MolarFlowRate] | MolarFlowRate,
    ) -> QuantityArray[MolarEnergy]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Power], other: QuantityArray[Power] | Power
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Power],
        other: QuantityArray[Proportion] | Proportion,
    ) -> QuantityArray[Power]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Power],
        other: QuantityArray[Resistance] | Resistance,
    ) -> QuantityArray[CurrentSquared]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Power],
        other: QuantityArray[SpecificEnergy]
        | QuantityArray[VelocitySquared]
        | SpecificEnergy
        | VelocitySquared,
    ) -> QuantityArray[MassFlowRate]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Power],
        other: QuantityArray[SpecificPower] | SpecificPower,
    ) -> QuantityArray[Mass]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Power],
        other: QuantityArray[SurfaceTension] | SurfaceTension,
    ) -> QuantityArray[KinematicViscosity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Power],
        other: QuantityArray[TemperatureDelta] | TemperatureDelta,
    ) -> QuantityArray[ThermalConductance]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Power],
        other: QuantityArray[ThermalConductance] | ThermalConductance,
    ) -> QuantityArray[TemperatureDelta]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Power],
        other: QuantityArray[ThermalConductivity] | ThermalConductivity,
    ) -> QuantityArray[LengthTemperature]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Power], other: QuantityArray[Torque] | Torque
    ) -> QuantityArray[AngularVelocity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Power], other: QuantityArray[Velocity] | Velocity
    ) -> QuantityArray[Force]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Power], other: QuantityArray[Voltage] | Voltage
    ) -> QuantityArray[Current]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Power],
        other: QuantityArray[VoltageSquared] | VoltageSquared,
    ) -> QuantityArray[Conductance]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Pressure], other: QuantityArray[Density] | Density
    ) -> QuantityArray[SpecificEnergy]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Pressure],
        other: QuantityArray[DynamicViscosity] | DynamicViscosity,
    ) -> QuantityArray[Frequency]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Pressure],
        other: QuantityArray[ElectricFieldStrength] | ElectricFieldStrength,
    ) -> QuantityArray[SurfaceChargeDensity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Pressure],
        other: QuantityArray[ElectricFieldStrengthSquared]
        | ElectricFieldStrengthSquared,
    ) -> QuantityArray[Permittivity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Pressure],
        other: QuantityArray[EnergyDensity]
        | QuantityArray[Pressure]
        | EnergyDensity
        | Pressure,
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Pressure], other: QuantityArray[Force] | Force
    ) -> QuantityArray[ReciprocalArea]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Pressure],
        other: QuantityArray[Frequency] | Frequency,
    ) -> QuantityArray[DynamicViscosity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Pressure],
        other: QuantityArray[Impulse] | QuantityArray[Momentum] | Impulse | Momentum,
    ) -> QuantityArray[SurfaceActivity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Pressure],
        other: QuantityArray[MagneticFieldStrength] | MagneticFieldStrength,
    ) -> QuantityArray[MagneticFluxDensity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Pressure],
        other: QuantityArray[MagneticFluxDensity] | MagneticFluxDensity,
    ) -> QuantityArray[MagneticFieldStrength]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Pressure],
        other: QuantityArray[MolarConcentration] | MolarConcentration,
    ) -> QuantityArray[MolarEnergy]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Pressure],
        other: QuantityArray[MolarEnergy] | MolarEnergy,
    ) -> QuantityArray[MolarConcentration]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Pressure],
        other: QuantityArray[Permittivity] | Permittivity,
    ) -> QuantityArray[ElectricFieldStrengthSquared]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Pressure],
        other: QuantityArray[Proportion] | Proportion,
    ) -> QuantityArray[Pressure]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Pressure],
        other: QuantityArray[ReciprocalArea] | ReciprocalArea,
    ) -> QuantityArray[Force]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Pressure],
        other: QuantityArray[SpecificEnergy]
        | QuantityArray[VelocitySquared]
        | SpecificEnergy
        | VelocitySquared,
    ) -> QuantityArray[Density]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Pressure],
        other: QuantityArray[SurfaceChargeDensity] | SurfaceChargeDensity,
    ) -> QuantityArray[ElectricFieldStrength]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Pressure], other: QuantityArray[Voltage] | Voltage
    ) -> QuantityArray[VolumeChargeDensity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Pressure],
        other: QuantityArray[VolumeChargeDensity] | VolumeChargeDensity,
    ) -> QuantityArray[Voltage]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Proportion],
        other: QuantityArray[AmountOfSubstance] | AmountOfSubstance,
    ) -> QuantityArray[EntitiesPerAmount]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Proportion], other: QuantityArray[Area] | Area
    ) -> QuantityArray[ReciprocalArea]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Proportion],
        other: QuantityArray[Conductance] | Conductance,
    ) -> QuantityArray[Resistance]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Proportion],
        other: QuantityArray[ElectricalConductivity] | ElectricalConductivity,
    ) -> QuantityArray[ElectricalResistivity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Proportion],
        other: QuantityArray[ElectricalResistivity] | ElectricalResistivity,
    ) -> QuantityArray[ElectricalConductivity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Proportion],
        other: QuantityArray[EntitiesPerAmount] | EntitiesPerAmount,
    ) -> QuantityArray[AmountOfSubstance]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Proportion],
        other: QuantityArray[Frequency] | Frequency,
    ) -> QuantityArray[Time]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Proportion],
        other: QuantityArray[FrequencySquared] | FrequencySquared,
    ) -> QuantityArray[TimeSquared]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Proportion],
        other: QuantityArray[FuelConsumption] | FuelConsumption,
    ) -> QuantityArray[FuelEconomy]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Proportion],
        other: QuantityArray[FuelEconomy] | FuelEconomy,
    ) -> QuantityArray[FuelConsumption]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Proportion],
        other: QuantityArray[Molality] | Molality,
    ) -> QuantityArray[MolarMass]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Proportion],
        other: QuantityArray[MolarConcentration] | MolarConcentration,
    ) -> QuantityArray[MolarVolume]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Proportion],
        other: QuantityArray[MolarMass] | MolarMass,
    ) -> QuantityArray[Molality]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Proportion],
        other: QuantityArray[MolarVolume] | MolarVolume,
    ) -> QuantityArray[MolarConcentration]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Proportion],
        other: QuantityArray[Proportion] | Proportion,
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Proportion],
        other: QuantityArray[ReciprocalArea] | ReciprocalArea,
    ) -> QuantityArray[Area]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Proportion],
        other: QuantityArray[ReciprocalTemperature] | ReciprocalTemperature,
    ) -> QuantityArray[TemperatureDelta]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Proportion],
        other: QuantityArray[Resistance] | Resistance,
    ) -> QuantityArray[Conductance]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Proportion],
        other: QuantityArray[SampleRate] | SampleRate,
    ) -> QuantityArray[SamplingPeriod]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Proportion],
        other: QuantityArray[SamplingPeriod] | SamplingPeriod,
    ) -> QuantityArray[SampleRate]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Proportion],
        other: QuantityArray[TemperatureDelta] | TemperatureDelta,
    ) -> QuantityArray[ReciprocalTemperature]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Proportion],
        other: QuantityArray[ThermalConductance] | ThermalConductance,
    ) -> QuantityArray[ThermalResistance]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Proportion],
        other: QuantityArray[ThermalResistance] | ThermalResistance,
    ) -> QuantityArray[ThermalConductance]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Proportion], other: QuantityArray[Time] | Time
    ) -> QuantityArray[Frequency]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Proportion],
        other: QuantityArray[TimeSquared] | TimeSquared,
    ) -> QuantityArray[FrequencySquared]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Reactance],
        other: QuantityArray[Proportion] | Proportion,
    ) -> QuantityArray[Reactance]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Reactance],
        other: QuantityArray[Reactance] | Reactance,
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[ReactivePower],
        other: QuantityArray[Proportion] | Proportion,
    ) -> QuantityArray[ReactivePower]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[ReactivePower],
        other: QuantityArray[ReactivePower] | ReactivePower,
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[ReciprocalArea],
        other: QuantityArray[ElectricalConductivity] | ElectricalConductivity,
    ) -> QuantityArray[ResistancePerLength]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[ReciprocalArea],
        other: QuantityArray[Proportion] | Proportion,
    ) -> QuantityArray[ReciprocalArea]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[ReciprocalArea],
        other: QuantityArray[ReciprocalArea] | ReciprocalArea,
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[ReciprocalArea],
        other: QuantityArray[ResistancePerLength] | ResistancePerLength,
    ) -> QuantityArray[ElectricalConductivity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[ReciprocalArea],
        other: QuantityArray[SurfaceActivity] | SurfaceActivity,
    ) -> QuantityArray[Time]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[ReciprocalArea], other: QuantityArray[Time] | Time
    ) -> QuantityArray[SurfaceActivity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[ReciprocalTemperature],
        other: QuantityArray[Proportion] | Proportion,
    ) -> QuantityArray[ReciprocalTemperature]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[ReciprocalTemperature],
        other: QuantityArray[ReciprocalTemperature] | ReciprocalTemperature,
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Resistance],
        other: QuantityArray[Frequency] | Frequency,
    ) -> QuantityArray[Inductance]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Resistance],
        other: QuantityArray[Inductance] | Inductance,
    ) -> QuantityArray[Frequency]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Resistance], other: QuantityArray[Length] | Length
    ) -> QuantityArray[ResistancePerLength]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Resistance],
        other: QuantityArray[Permeability] | Permeability,
    ) -> QuantityArray[Velocity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Resistance],
        other: QuantityArray[Proportion] | Proportion,
    ) -> QuantityArray[Resistance]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Resistance],
        other: QuantityArray[Resistance] | Resistance,
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Resistance],
        other: QuantityArray[ResistancePerLength] | ResistancePerLength,
    ) -> QuantityArray[Length]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Resistance],
        other: QuantityArray[Velocity] | Velocity,
    ) -> QuantityArray[Permeability]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[ResistancePerLength],
        other: QuantityArray[ElectricalResistivity] | ElectricalResistivity,
    ) -> QuantityArray[ReciprocalArea]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[ResistancePerLength],
        other: QuantityArray[Frequency] | Frequency,
    ) -> QuantityArray[Permeability]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[ResistancePerLength],
        other: QuantityArray[Permeability] | Permeability,
    ) -> QuantityArray[Frequency]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[ResistancePerLength],
        other: QuantityArray[Proportion] | Proportion,
    ) -> QuantityArray[ResistancePerLength]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[ResistancePerLength],
        other: QuantityArray[ReciprocalArea] | ReciprocalArea,
    ) -> QuantityArray[ElectricalResistivity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[ResistancePerLength],
        other: QuantityArray[ResistancePerLength] | ResistancePerLength,
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[SampleRate],
        other: QuantityArray[Proportion] | Proportion,
    ) -> QuantityArray[SampleRate]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[SampleRate],
        other: QuantityArray[SampleRate] | SampleRate,
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[SamplingPeriod],
        other: QuantityArray[Proportion] | Proportion,
    ) -> QuantityArray[SamplingPeriod]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[SamplingPeriod],
        other: QuantityArray[SamplingPeriod] | SamplingPeriod,
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Snap],
        other: QuantityArray[Acceleration] | Acceleration,
    ) -> QuantityArray[FrequencySquared]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Snap], other: QuantityArray[Frequency] | Frequency
    ) -> QuantityArray[Jerk]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Snap],
        other: QuantityArray[FrequencySquared] | FrequencySquared,
    ) -> QuantityArray[Acceleration]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Snap], other: QuantityArray[Jerk] | Jerk
    ) -> QuantityArray[Frequency]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Snap],
        other: QuantityArray[Proportion] | Proportion,
    ) -> QuantityArray[Snap]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Snap], other: QuantityArray[Snap] | Snap
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[SolidAngle],
        other: QuantityArray[Proportion] | Proportion,
    ) -> QuantityArray[SolidAngle]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[SolidAngle],
        other: QuantityArray[SolidAngle] | SolidAngle,
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[SpecificActivity],
        other: QuantityArray[Proportion] | Proportion,
    ) -> QuantityArray[SpecificActivity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[SpecificActivity],
        other: QuantityArray[SpecificActivity] | SpecificActivity,
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[SpecificCharge],
        other: QuantityArray[Molality] | Molality,
    ) -> QuantityArray[MolarCharge]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[SpecificCharge],
        other: QuantityArray[MolarCharge] | MolarCharge,
    ) -> QuantityArray[Molality]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[SpecificCharge],
        other: QuantityArray[Proportion] | Proportion,
    ) -> QuantityArray[SpecificCharge]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[SpecificCharge],
        other: QuantityArray[SpecificCharge] | SpecificCharge,
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[SpecificCharge],
        other: QuantityArray[SpecificCurrent] | SpecificCurrent,
    ) -> QuantityArray[Time]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[SpecificCharge], other: QuantityArray[Time] | Time
    ) -> QuantityArray[SpecificCurrent]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[SpecificCurrent],
        other: QuantityArray[Charge] | Charge,
    ) -> QuantityArray[SpecificActivity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[SpecificCurrent],
        other: QuantityArray[Frequency] | Frequency,
    ) -> QuantityArray[SpecificCharge]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[SpecificCurrent],
        other: QuantityArray[Proportion] | Proportion,
    ) -> QuantityArray[SpecificCurrent]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[SpecificCurrent],
        other: QuantityArray[SpecificActivity] | SpecificActivity,
    ) -> QuantityArray[Charge]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[SpecificCurrent],
        other: QuantityArray[SpecificCharge] | SpecificCharge,
    ) -> QuantityArray[Frequency]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[SpecificCurrent],
        other: QuantityArray[SpecificCurrent] | SpecificCurrent,
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[SpecificEnergy],
        other: QuantityArray[Acceleration] | Acceleration,
    ) -> QuantityArray[Length]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[SpecificEnergy], other: QuantityArray[Area] | Area
    ) -> QuantityArray[FrequencySquared]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[SpecificEnergy],
        other: QuantityArray[Frequency] | Frequency,
    ) -> QuantityArray[KinematicViscosity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[SpecificEnergy],
        other: QuantityArray[FrequencySquared] | FrequencySquared,
    ) -> QuantityArray[Area]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[SpecificEnergy],
        other: QuantityArray[KinematicViscosity] | KinematicViscosity,
    ) -> QuantityArray[Frequency]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[SpecificEnergy],
        other: QuantityArray[Length] | Length,
    ) -> QuantityArray[Acceleration]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[SpecificEnergy],
        other: QuantityArray[MagneticFlux] | MagneticFlux,
    ) -> QuantityArray[SpecificCurrent]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[SpecificEnergy],
        other: QuantityArray[Molality] | Molality,
    ) -> QuantityArray[MolarEnergy]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[SpecificEnergy],
        other: QuantityArray[MolarEnergy] | MolarEnergy,
    ) -> QuantityArray[Molality]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[SpecificEnergy],
        other: QuantityArray[Proportion] | Proportion,
    ) -> QuantityArray[SpecificEnergy]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[SpecificEnergy],
        other: QuantityArray[SpecificCharge] | SpecificCharge,
    ) -> QuantityArray[Voltage]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[SpecificEnergy],
        other: QuantityArray[SpecificCurrent] | SpecificCurrent,
    ) -> QuantityArray[MagneticFlux]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[SpecificEnergy],
        other: QuantityArray[SpecificEnergy]
        | QuantityArray[VelocitySquared]
        | SpecificEnergy
        | VelocitySquared,
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[SpecificEnergy],
        other: QuantityArray[SpecificHeatCapacity] | SpecificHeatCapacity,
    ) -> QuantityArray[TemperatureDelta]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[SpecificEnergy],
        other: QuantityArray[SpecificPower] | SpecificPower,
    ) -> QuantityArray[Time]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[SpecificEnergy],
        other: QuantityArray[TemperatureDelta] | TemperatureDelta,
    ) -> QuantityArray[SpecificHeatCapacity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[SpecificEnergy], other: QuantityArray[Time] | Time
    ) -> QuantityArray[SpecificPower]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[SpecificEnergy],
        other: QuantityArray[Velocity] | Velocity,
    ) -> QuantityArray[Velocity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[SpecificEnergy],
        other: QuantityArray[Voltage] | Voltage,
    ) -> QuantityArray[SpecificCharge]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[SpecificEntropy],
        other: QuantityArray[Proportion] | Proportion,
    ) -> QuantityArray[SpecificEntropy]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[SpecificEntropy],
        other: QuantityArray[SpecificEntropy] | SpecificEntropy,
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[SpecificHeatCapacity],
        other: QuantityArray[Molality] | Molality,
    ) -> QuantityArray[MolarHeatCapacity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[SpecificHeatCapacity],
        other: QuantityArray[MolarHeatCapacity] | MolarHeatCapacity,
    ) -> QuantityArray[Molality]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[SpecificHeatCapacity],
        other: QuantityArray[Proportion] | Proportion,
    ) -> QuantityArray[SpecificHeatCapacity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[SpecificHeatCapacity],
        other: QuantityArray[SpecificEnergy]
        | QuantityArray[VelocitySquared]
        | SpecificEnergy
        | VelocitySquared,
    ) -> QuantityArray[ReciprocalTemperature]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[SpecificHeatCapacity],
        other: QuantityArray[SpecificHeatCapacity] | SpecificHeatCapacity,
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[SpecificPower],
        other: QuantityArray[Acceleration] | Acceleration,
    ) -> QuantityArray[Velocity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[SpecificPower],
        other: QuantityArray[Energy] | Energy,
    ) -> QuantityArray[SpecificActivity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[SpecificPower],
        other: QuantityArray[FrequencySquared] | FrequencySquared,
    ) -> QuantityArray[KinematicViscosity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[SpecificPower],
        other: QuantityArray[HeatingRate] | HeatingRate,
    ) -> QuantityArray[SpecificHeatCapacity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[SpecificPower], other: QuantityArray[Jerk] | Jerk
    ) -> QuantityArray[Length]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[SpecificPower],
        other: QuantityArray[KinematicViscosity] | KinematicViscosity,
    ) -> QuantityArray[FrequencySquared]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[SpecificPower],
        other: QuantityArray[Length] | Length,
    ) -> QuantityArray[Jerk]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[SpecificPower],
        other: QuantityArray[Proportion] | Proportion,
    ) -> QuantityArray[SpecificPower]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[SpecificPower],
        other: QuantityArray[SpecificActivity] | SpecificActivity,
    ) -> QuantityArray[Energy]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[SpecificPower],
        other: QuantityArray[SpecificCurrent] | SpecificCurrent,
    ) -> QuantityArray[Voltage]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[SpecificPower],
        other: QuantityArray[SpecificEnergy]
        | QuantityArray[VelocitySquared]
        | SpecificEnergy
        | VelocitySquared,
    ) -> QuantityArray[Frequency]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[SpecificPower],
        other: QuantityArray[SpecificHeatCapacity] | SpecificHeatCapacity,
    ) -> QuantityArray[HeatingRate]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[SpecificPower],
        other: QuantityArray[SpecificPower] | SpecificPower,
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[SpecificPower],
        other: QuantityArray[Velocity] | Velocity,
    ) -> QuantityArray[Acceleration]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[SpecificPower],
        other: QuantityArray[Voltage] | Voltage,
    ) -> QuantityArray[SpecificCurrent]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Stress],
        other: QuantityArray[DynamicViscosity] | DynamicViscosity,
    ) -> QuantityArray[Frequency]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Stress],
        other: QuantityArray[Frequency] | Frequency,
    ) -> QuantityArray[DynamicViscosity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Stress],
        other: QuantityArray[Proportion] | Proportion,
    ) -> QuantityArray[Stress]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Stress], other: QuantityArray[Stress] | Stress
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[SurfaceActivity],
        other: QuantityArray[ActivityConcentration] | ActivityConcentration,
    ) -> QuantityArray[Length]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[SurfaceActivity],
        other: QuantityArray[Frequency] | Frequency,
    ) -> QuantityArray[ReciprocalArea]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[SurfaceActivity],
        other: QuantityArray[Length] | Length,
    ) -> QuantityArray[ActivityConcentration]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[SurfaceActivity],
        other: QuantityArray[Proportion] | Proportion,
    ) -> QuantityArray[SurfaceActivity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[SurfaceActivity],
        other: QuantityArray[ReciprocalArea] | ReciprocalArea,
    ) -> QuantityArray[Frequency]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[SurfaceActivity],
        other: QuantityArray[SurfaceActivity] | SurfaceActivity,
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[SurfaceChargeDensity],
        other: QuantityArray[Charge] | Charge,
    ) -> QuantityArray[ReciprocalArea]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[SurfaceChargeDensity],
        other: QuantityArray[Conductance] | Conductance,
    ) -> QuantityArray[MagneticFluxDensity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[SurfaceChargeDensity],
        other: QuantityArray[CurrentDensity] | CurrentDensity,
    ) -> QuantityArray[Time]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[SurfaceChargeDensity],
        other: QuantityArray[ElectricFieldStrength] | ElectricFieldStrength,
    ) -> QuantityArray[Permittivity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[SurfaceChargeDensity],
        other: QuantityArray[Length] | Length,
    ) -> QuantityArray[VolumeChargeDensity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[SurfaceChargeDensity],
        other: QuantityArray[MagneticFluxDensity] | MagneticFluxDensity,
    ) -> QuantityArray[Conductance]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[SurfaceChargeDensity],
        other: QuantityArray[Permittivity] | Permittivity,
    ) -> QuantityArray[ElectricFieldStrength]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[SurfaceChargeDensity],
        other: QuantityArray[Proportion] | Proportion,
    ) -> QuantityArray[SurfaceChargeDensity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[SurfaceChargeDensity],
        other: QuantityArray[ReciprocalArea] | ReciprocalArea,
    ) -> QuantityArray[Charge]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[SurfaceChargeDensity],
        other: QuantityArray[SurfaceChargeDensity] | SurfaceChargeDensity,
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[SurfaceChargeDensity],
        other: QuantityArray[Time] | Time,
    ) -> QuantityArray[CurrentDensity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[SurfaceChargeDensity],
        other: QuantityArray[VolumeChargeDensity] | VolumeChargeDensity,
    ) -> QuantityArray[Length]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[SurfaceTension],
        other: QuantityArray[Capacitance] | Capacitance,
    ) -> QuantityArray[ElectricFieldStrengthSquared]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[SurfaceTension],
        other: QuantityArray[Current] | Current,
    ) -> QuantityArray[MagneticFluxDensity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[SurfaceTension],
        other: QuantityArray[CurrentDensity] | CurrentDensity,
    ) -> QuantityArray[MagneticFlux]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[SurfaceTension],
        other: QuantityArray[DynamicViscosity] | DynamicViscosity,
    ) -> QuantityArray[Velocity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[SurfaceTension],
        other: QuantityArray[ElectricFieldStrength] | ElectricFieldStrength,
    ) -> QuantityArray[LinearChargeDensity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[SurfaceTension],
        other: QuantityArray[ElectricFieldStrengthSquared]
        | ElectricFieldStrengthSquared,
    ) -> QuantityArray[Capacitance]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[SurfaceTension],
        other: QuantityArray[Energy] | Energy,
    ) -> QuantityArray[ReciprocalArea]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[SurfaceTension],
        other: QuantityArray[EnergyDensity]
        | QuantityArray[Pressure]
        | EnergyDensity
        | Pressure,
    ) -> QuantityArray[Length]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[SurfaceTension],
        other: QuantityArray[Frequency] | Frequency,
    ) -> QuantityArray[MassFlowRate]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[SurfaceTension],
        other: QuantityArray[FrequencySquared] | FrequencySquared,
    ) -> QuantityArray[Mass]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[SurfaceTension],
        other: QuantityArray[HeatFlux] | HeatFlux,
    ) -> QuantityArray[Time]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[SurfaceTension],
        other: QuantityArray[Length] | Length,
    ) -> QuantityArray[Pressure]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[SurfaceTension],
        other: QuantityArray[LinearChargeDensity] | LinearChargeDensity,
    ) -> QuantityArray[ElectricFieldStrength]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[SurfaceTension],
        other: QuantityArray[MagneticFlux] | MagneticFlux,
    ) -> QuantityArray[CurrentDensity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[SurfaceTension],
        other: QuantityArray[MagneticFluxDensity] | MagneticFluxDensity,
    ) -> QuantityArray[Current]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[SurfaceTension], other: QuantityArray[Mass] | Mass
    ) -> QuantityArray[FrequencySquared]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[SurfaceTension],
        other: QuantityArray[MassFlowRate] | MassFlowRate,
    ) -> QuantityArray[Frequency]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[SurfaceTension],
        other: QuantityArray[Proportion] | Proportion,
    ) -> QuantityArray[SurfaceTension]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[SurfaceTension],
        other: QuantityArray[ReciprocalArea] | ReciprocalArea,
    ) -> QuantityArray[Energy]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[SurfaceTension],
        other: QuantityArray[SurfaceChargeDensity] | SurfaceChargeDensity,
    ) -> QuantityArray[Voltage]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[SurfaceTension],
        other: QuantityArray[SurfaceTension] | SurfaceTension,
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[SurfaceTension], other: QuantityArray[Time] | Time
    ) -> QuantityArray[HeatFlux]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[SurfaceTension],
        other: QuantityArray[Velocity] | Velocity,
    ) -> QuantityArray[DynamicViscosity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[SurfaceTension],
        other: QuantityArray[Voltage] | Voltage,
    ) -> QuantityArray[SurfaceChargeDensity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[TemperatureDelta],
        other: QuantityArray[HeatingRate] | HeatingRate,
    ) -> QuantityArray[Time]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[TemperatureDelta],
        other: QuantityArray[Length] | Length,
    ) -> QuantityArray[TemperatureGradient]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[TemperatureDelta],
        other: QuantityArray[Power] | Power,
    ) -> QuantityArray[ThermalResistance]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[TemperatureDelta],
        other: QuantityArray[Proportion] | Proportion,
    ) -> QuantityArray[TemperatureDelta]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[TemperatureDelta],
        other: QuantityArray[TemperatureDelta] | TemperatureDelta,
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[TemperatureDelta],
        other: QuantityArray[TemperatureGradient] | TemperatureGradient,
    ) -> QuantityArray[Length]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[TemperatureDelta],
        other: QuantityArray[ThermalResistance] | ThermalResistance,
    ) -> QuantityArray[Power]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[TemperatureDelta],
        other: QuantityArray[Time] | Time,
    ) -> QuantityArray[HeatingRate]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[TemperatureGradient],
        other: QuantityArray[LengthTemperature] | LengthTemperature,
    ) -> QuantityArray[ReciprocalArea]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[TemperatureGradient],
        other: QuantityArray[Proportion] | Proportion,
    ) -> QuantityArray[TemperatureGradient]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[TemperatureGradient],
        other: QuantityArray[ReciprocalArea] | ReciprocalArea,
    ) -> QuantityArray[LengthTemperature]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[TemperatureGradient],
        other: QuantityArray[TemperatureGradient] | TemperatureGradient,
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[ThermalConductance],
        other: QuantityArray[Frequency] | Frequency,
    ) -> QuantityArray[HeatCapacity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[ThermalConductance],
        other: QuantityArray[HeatCapacity] | HeatCapacity,
    ) -> QuantityArray[Frequency]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[ThermalConductance],
        other: QuantityArray[Length] | Length,
    ) -> QuantityArray[ThermalConductivity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[ThermalConductance],
        other: QuantityArray[MassFlowRate] | MassFlowRate,
    ) -> QuantityArray[SpecificHeatCapacity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[ThermalConductance],
        other: QuantityArray[MolarFlowRate] | MolarFlowRate,
    ) -> QuantityArray[MolarHeatCapacity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[ThermalConductance],
        other: QuantityArray[MolarHeatCapacity] | MolarHeatCapacity,
    ) -> QuantityArray[MolarFlowRate]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[ThermalConductance],
        other: QuantityArray[Power] | Power,
    ) -> QuantityArray[ReciprocalTemperature]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[ThermalConductance],
        other: QuantityArray[Proportion] | Proportion,
    ) -> QuantityArray[ThermalConductance]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[ThermalConductance],
        other: QuantityArray[ReciprocalTemperature] | ReciprocalTemperature,
    ) -> QuantityArray[Power]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[ThermalConductance],
        other: QuantityArray[SpecificHeatCapacity] | SpecificHeatCapacity,
    ) -> QuantityArray[MassFlowRate]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[ThermalConductance],
        other: QuantityArray[ThermalConductance] | ThermalConductance,
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[ThermalConductance],
        other: QuantityArray[ThermalConductivity] | ThermalConductivity,
    ) -> QuantityArray[Length]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[ThermalConductivity],
        other: QuantityArray[DynamicViscosity] | DynamicViscosity,
    ) -> QuantityArray[SpecificHeatCapacity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[ThermalConductivity],
        other: QuantityArray[Proportion] | Proportion,
    ) -> QuantityArray[ThermalConductivity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[ThermalConductivity],
        other: QuantityArray[SpecificHeatCapacity] | SpecificHeatCapacity,
    ) -> QuantityArray[DynamicViscosity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[ThermalConductivity],
        other: QuantityArray[ThermalConductivity] | ThermalConductivity,
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[ThermalResistance],
        other: QuantityArray[Proportion] | Proportion,
    ) -> QuantityArray[ThermalResistance]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[ThermalResistance],
        other: QuantityArray[ThermalResistance] | ThermalResistance,
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Time],
        other: QuantityArray[Capacitance] | Capacitance,
    ) -> QuantityArray[Resistance]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Time],
        other: QuantityArray[Conductance] | Conductance,
    ) -> QuantityArray[Inductance]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Time],
        other: QuantityArray[ElectricalResistivity] | ElectricalResistivity,
    ) -> QuantityArray[Permittivity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Time], other: QuantityArray[Frequency] | Frequency
    ) -> QuantityArray[TimeSquared]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Time],
        other: QuantityArray[FrequencySquared] | FrequencySquared,
    ) -> QuantityArray[TimeCubed]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Time],
        other: QuantityArray[HeatCapacity] | HeatCapacity,
    ) -> QuantityArray[ThermalResistance]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Time],
        other: QuantityArray[Inductance] | Inductance,
    ) -> QuantityArray[Conductance]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Time],
        other: QuantityArray[Permittivity] | Permittivity,
    ) -> QuantityArray[ElectricalResistivity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Time],
        other: QuantityArray[Proportion] | Proportion,
    ) -> QuantityArray[Time]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Time],
        other: QuantityArray[Resistance] | Resistance,
    ) -> QuantityArray[Capacitance]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Time],
        other: QuantityArray[ThermalResistance] | ThermalResistance,
    ) -> QuantityArray[HeatCapacity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Time], other: QuantityArray[Time] | Time
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Time], other: QuantityArray[TimeCubed] | TimeCubed
    ) -> QuantityArray[FrequencySquared]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Time],
        other: QuantityArray[TimeSquared] | TimeSquared,
    ) -> QuantityArray[Frequency]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[TimeCubed],
        other: QuantityArray[Frequency] | Frequency,
    ) -> QuantityArray[TimeFourthPower]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[TimeCubed],
        other: QuantityArray[Proportion] | Proportion,
    ) -> QuantityArray[TimeCubed]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[TimeCubed], other: QuantityArray[Time] | Time
    ) -> QuantityArray[TimeSquared]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[TimeCubed],
        other: QuantityArray[TimeCubed] | TimeCubed,
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[TimeCubed],
        other: QuantityArray[TimeFourthPower] | TimeFourthPower,
    ) -> QuantityArray[Frequency]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[TimeCubed],
        other: QuantityArray[TimeSquared] | TimeSquared,
    ) -> QuantityArray[Time]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[TimeFourthPower],
        other: QuantityArray[Proportion] | Proportion,
    ) -> QuantityArray[TimeFourthPower]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[TimeFourthPower],
        other: QuantityArray[Time] | Time,
    ) -> QuantityArray[TimeCubed]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[TimeFourthPower],
        other: QuantityArray[TimeCubed] | TimeCubed,
    ) -> QuantityArray[Time]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[TimeFourthPower],
        other: QuantityArray[TimeFourthPower] | TimeFourthPower,
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[TimeFourthPower],
        other: QuantityArray[TimeSquared] | TimeSquared,
    ) -> QuantityArray[TimeSquared]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[TimeSquared],
        other: QuantityArray[Capacitance] | Capacitance,
    ) -> QuantityArray[Inductance]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[TimeSquared],
        other: QuantityArray[Frequency] | Frequency,
    ) -> QuantityArray[TimeCubed]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[TimeSquared],
        other: QuantityArray[FrequencySquared] | FrequencySquared,
    ) -> QuantityArray[TimeFourthPower]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[TimeSquared],
        other: QuantityArray[Inductance] | Inductance,
    ) -> QuantityArray[Capacitance]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[TimeSquared],
        other: QuantityArray[Proportion] | Proportion,
    ) -> QuantityArray[TimeSquared]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[TimeSquared], other: QuantityArray[Time] | Time
    ) -> QuantityArray[Time]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[TimeSquared],
        other: QuantityArray[TimeCubed] | TimeCubed,
    ) -> QuantityArray[Frequency]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[TimeSquared],
        other: QuantityArray[TimeFourthPower] | TimeFourthPower,
    ) -> QuantityArray[FrequencySquared]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[TimeSquared],
        other: QuantityArray[TimeSquared] | TimeSquared,
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Torque],
        other: QuantityArray[AngularAcceleration] | AngularAcceleration,
    ) -> QuantityArray[MomentOfInertia]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Torque],
        other: QuantityArray[AngularMomentum] | AngularMomentum,
    ) -> QuantityArray[Frequency]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Torque], other: QuantityArray[Force] | Force
    ) -> QuantityArray[Length]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Torque],
        other: QuantityArray[Frequency] | Frequency,
    ) -> QuantityArray[AngularMomentum]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Torque], other: QuantityArray[Length] | Length
    ) -> QuantityArray[Force]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Torque],
        other: QuantityArray[MomentOfInertia] | MomentOfInertia,
    ) -> QuantityArray[AngularAcceleration]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Torque],
        other: QuantityArray[Proportion] | Proportion,
    ) -> QuantityArray[Torque]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Torque], other: QuantityArray[Torque] | Torque
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Velocity],
        other: QuantityArray[Acceleration] | Acceleration,
    ) -> QuantityArray[Time]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Velocity],
        other: QuantityArray[AngularVelocity]
        | QuantityArray[Frequency]
        | AngularVelocity
        | Frequency,
    ) -> QuantityArray[Length]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Velocity],
        other: QuantityArray[FirstMomentOfMass] | FirstMomentOfMass,
    ) -> QuantityArray[SpecificActivity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Velocity], other: QuantityArray[Jerk] | Jerk
    ) -> QuantityArray[TimeSquared]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Velocity], other: QuantityArray[Length] | Length
    ) -> QuantityArray[Frequency]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Velocity],
        other: QuantityArray[Proportion] | Proportion,
    ) -> QuantityArray[Velocity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Velocity],
        other: QuantityArray[ReciprocalArea] | ReciprocalArea,
    ) -> QuantityArray[VolumetricFlowRate]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Velocity], other: QuantityArray[Snap] | Snap
    ) -> QuantityArray[TimeCubed]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Velocity],
        other: QuantityArray[SpecificActivity] | SpecificActivity,
    ) -> QuantityArray[FirstMomentOfMass]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Velocity],
        other: QuantityArray[SurfaceActivity] | SurfaceActivity,
    ) -> QuantityArray[Volume]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Velocity], other: QuantityArray[Time] | Time
    ) -> QuantityArray[Acceleration]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Velocity],
        other: QuantityArray[TimeCubed] | TimeCubed,
    ) -> QuantityArray[Snap]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Velocity],
        other: QuantityArray[TimeSquared] | TimeSquared,
    ) -> QuantityArray[Jerk]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Velocity],
        other: QuantityArray[Velocity] | Velocity,
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Velocity], other: QuantityArray[Volume] | Volume
    ) -> QuantityArray[SurfaceActivity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Velocity],
        other: QuantityArray[VolumetricFlowRate] | VolumetricFlowRate,
    ) -> QuantityArray[ReciprocalArea]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[VelocitySquared],
        other: QuantityArray[Acceleration] | Acceleration,
    ) -> QuantityArray[Length]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[VelocitySquared],
        other: QuantityArray[Area] | Area,
    ) -> QuantityArray[FrequencySquared]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[VelocitySquared],
        other: QuantityArray[Frequency] | Frequency,
    ) -> QuantityArray[KinematicViscosity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[VelocitySquared],
        other: QuantityArray[FrequencySquared] | FrequencySquared,
    ) -> QuantityArray[Area]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[VelocitySquared],
        other: QuantityArray[KinematicViscosity] | KinematicViscosity,
    ) -> QuantityArray[Frequency]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[VelocitySquared],
        other: QuantityArray[Length] | Length,
    ) -> QuantityArray[Acceleration]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[VelocitySquared],
        other: QuantityArray[MagneticFlux] | MagneticFlux,
    ) -> QuantityArray[SpecificCurrent]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[VelocitySquared],
        other: QuantityArray[Molality] | Molality,
    ) -> QuantityArray[MolarEnergy]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[VelocitySquared],
        other: QuantityArray[MolarEnergy] | MolarEnergy,
    ) -> QuantityArray[Molality]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[VelocitySquared],
        other: QuantityArray[Proportion] | Proportion,
    ) -> QuantityArray[VelocitySquared]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[VelocitySquared],
        other: QuantityArray[SpecificCharge] | SpecificCharge,
    ) -> QuantityArray[Voltage]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[VelocitySquared],
        other: QuantityArray[SpecificCurrent] | SpecificCurrent,
    ) -> QuantityArray[MagneticFlux]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[VelocitySquared],
        other: QuantityArray[SpecificEnergy]
        | QuantityArray[VelocitySquared]
        | SpecificEnergy
        | VelocitySquared,
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[VelocitySquared],
        other: QuantityArray[SpecificHeatCapacity] | SpecificHeatCapacity,
    ) -> QuantityArray[TemperatureDelta]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[VelocitySquared],
        other: QuantityArray[SpecificPower] | SpecificPower,
    ) -> QuantityArray[Time]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[VelocitySquared],
        other: QuantityArray[TemperatureDelta] | TemperatureDelta,
    ) -> QuantityArray[SpecificHeatCapacity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[VelocitySquared],
        other: QuantityArray[Time] | Time,
    ) -> QuantityArray[SpecificPower]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[VelocitySquared],
        other: QuantityArray[Velocity] | Velocity,
    ) -> QuantityArray[Velocity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[VelocitySquared],
        other: QuantityArray[Voltage] | Voltage,
    ) -> QuantityArray[SpecificCharge]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Voltage], other: QuantityArray[Current] | Current
    ) -> QuantityArray[Resistance]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Voltage],
        other: QuantityArray[ElectricFieldStrength] | ElectricFieldStrength,
    ) -> QuantityArray[Length]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Voltage],
        other: QuantityArray[ElectricalResistivity] | ElectricalResistivity,
    ) -> QuantityArray[MagneticFieldStrength]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Voltage],
        other: QuantityArray[Frequency] | Frequency,
    ) -> QuantityArray[MagneticFlux]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Voltage],
        other: QuantityArray[KinematicViscosity] | KinematicViscosity,
    ) -> QuantityArray[MagneticFluxDensity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Voltage], other: QuantityArray[Length] | Length
    ) -> QuantityArray[ElectricFieldStrength]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Voltage],
        other: QuantityArray[MagneticFieldStrength] | MagneticFieldStrength,
    ) -> QuantityArray[ElectricalResistivity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Voltage],
        other: QuantityArray[MagneticFlux] | MagneticFlux,
    ) -> QuantityArray[Frequency]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Voltage],
        other: QuantityArray[MagneticFluxDensity] | MagneticFluxDensity,
    ) -> QuantityArray[KinematicViscosity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Voltage],
        other: QuantityArray[Proportion] | Proportion,
    ) -> QuantityArray[Voltage]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Voltage],
        other: QuantityArray[Resistance] | Resistance,
    ) -> QuantityArray[Current]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Voltage], other: QuantityArray[Voltage] | Voltage
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[VoltageSquared], other: QuantityArray[Area] | Area
    ) -> QuantityArray[ElectricFieldStrengthSquared]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[VoltageSquared],
        other: QuantityArray[ElectricFieldStrengthSquared]
        | ElectricFieldStrengthSquared,
    ) -> QuantityArray[Area]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[VoltageSquared],
        other: QuantityArray[Power] | Power,
    ) -> QuantityArray[Resistance]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[VoltageSquared],
        other: QuantityArray[Proportion] | Proportion,
    ) -> QuantityArray[VoltageSquared]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[VoltageSquared],
        other: QuantityArray[Resistance] | Resistance,
    ) -> QuantityArray[Power]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[VoltageSquared],
        other: QuantityArray[Voltage] | Voltage,
    ) -> QuantityArray[Voltage]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[VoltageSquared],
        other: QuantityArray[VoltageSquared] | VoltageSquared,
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Volume],
        other: QuantityArray[AmountOfSubstance] | AmountOfSubstance,
    ) -> QuantityArray[MolarVolume]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Volume],
        other: QuantityArray[Area]
        | QuantityArray[FuelConsumption]
        | Area
        | FuelConsumption,
    ) -> QuantityArray[Length]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Volume], other: QuantityArray[Length] | Length
    ) -> QuantityArray[Area]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Volume],
        other: QuantityArray[MolarVolume] | MolarVolume,
    ) -> QuantityArray[AmountOfSubstance]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Volume],
        other: QuantityArray[Proportion] | Proportion,
    ) -> QuantityArray[Volume]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Volume], other: QuantityArray[Time] | Time
    ) -> QuantityArray[VolumetricFlowRate]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Volume], other: QuantityArray[Volume] | Volume
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[Volume],
        other: QuantityArray[VolumetricFlowRate] | VolumetricFlowRate,
    ) -> QuantityArray[Time]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[VolumeChargeDensity],
        other: QuantityArray[Density] | Density,
    ) -> QuantityArray[SpecificCharge]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[VolumeChargeDensity],
        other: QuantityArray[ElectricalConductivity] | ElectricalConductivity,
    ) -> QuantityArray[MagneticFluxDensity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[VolumeChargeDensity],
        other: QuantityArray[LinearChargeDensity] | LinearChargeDensity,
    ) -> QuantityArray[ReciprocalArea]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[VolumeChargeDensity],
        other: QuantityArray[MagneticFluxDensity] | MagneticFluxDensity,
    ) -> QuantityArray[ElectricalConductivity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[VolumeChargeDensity],
        other: QuantityArray[MolarCharge] | MolarCharge,
    ) -> QuantityArray[MolarConcentration]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[VolumeChargeDensity],
        other: QuantityArray[MolarConcentration] | MolarConcentration,
    ) -> QuantityArray[MolarCharge]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[VolumeChargeDensity],
        other: QuantityArray[Proportion] | Proportion,
    ) -> QuantityArray[VolumeChargeDensity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[VolumeChargeDensity],
        other: QuantityArray[ReciprocalArea] | ReciprocalArea,
    ) -> QuantityArray[LinearChargeDensity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[VolumeChargeDensity],
        other: QuantityArray[SpecificCharge] | SpecificCharge,
    ) -> QuantityArray[Density]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[VolumeChargeDensity],
        other: QuantityArray[VolumeChargeDensity] | VolumeChargeDensity,
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[VolumetricFlowRate],
        other: QuantityArray[Area] | Area,
    ) -> QuantityArray[Velocity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[VolumetricFlowRate],
        other: QuantityArray[Frequency] | Frequency,
    ) -> QuantityArray[Volume]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[VolumetricFlowRate],
        other: QuantityArray[KinematicViscosity] | KinematicViscosity,
    ) -> QuantityArray[Length]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[VolumetricFlowRate],
        other: QuantityArray[Length] | Length,
    ) -> QuantityArray[KinematicViscosity]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[VolumetricFlowRate],
        other: QuantityArray[MolarFlowRate] | MolarFlowRate,
    ) -> QuantityArray[MolarVolume]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[VolumetricFlowRate],
        other: QuantityArray[MolarVolume] | MolarVolume,
    ) -> QuantityArray[MolarFlowRate]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[VolumetricFlowRate],
        other: QuantityArray[Proportion] | Proportion,
    ) -> QuantityArray[VolumetricFlowRate]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[VolumetricFlowRate],
        other: QuantityArray[Velocity] | Velocity,
    ) -> QuantityArray[Area]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[VolumetricFlowRate],
        other: QuantityArray[Volume] | Volume,
    ) -> QuantityArray[Frequency]: ...
    @overload
    def __truediv__(
        self: _QuantityArrayOperators[VolumetricFlowRate],
        other: QuantityArray[VolumetricFlowRate] | VolumetricFlowRate,
    ) -> QuantityArray[Proportion]: ...
    @overload
    def __truediv__(self, other: Numeric | Proportion) -> Self: ...
    def __truediv__(self, other: Any) -> Any:
        return self._operate("__truediv__", other)
