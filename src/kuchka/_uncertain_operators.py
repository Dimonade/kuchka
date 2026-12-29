"""The operators of `Uncertain`, with the type of what each returns.

Written by `tools/generate_overloads.py` from the registry: edit the generator, not
this module.
`Uncertain` derives from `_UncertainOperators` and implements `_operate`, which each
operator calls.
"""
# ruff: noqa: ANN401

from __future__ import annotations

from typing import TYPE_CHECKING
from typing import Any
from typing import Generic
from typing import Literal
from typing import Protocol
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
    from kuchka.quantities.thermodynamics.thermal_conductivity import (
        ThermalConductivity,
    )
    from kuchka.uncertainty import Uncertain

    class _UncertainLinear(Protocol):
        """Covariant view of an `Uncertain` holding a `LinearQuantity`."""

        @property
        def nominal(self) -> LinearQuantity: ...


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
        self: _UncertainOperators[ThermalConductivity],
        other: Uncertain[ThermalConductivity] | ThermalConductivity,
    ) -> Uncertain[ThermalConductivity]: ...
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
        self: _UncertainOperators[ThermalConductivity], other: ThermalConductivity
    ) -> Uncertain[ThermalConductivity]: ...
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
        self: _UncertainOperators[ThermalConductivity],
        other: Uncertain[ThermalConductivity] | ThermalConductivity,
    ) -> Uncertain[ThermalConductivity]: ...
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
        self: _UncertainOperators[ThermalConductivity], other: ThermalConductivity
    ) -> Uncertain[ThermalConductivity]: ...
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
        self: _UncertainOperators[ThermalConductivity],
    ) -> Uncertain[ThermalConductivity]: ...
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
        self: _UncertainOperators[ThermalConductivity], other: Numeric
    ) -> Uncertain[ThermalConductivity]: ...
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
        self: _UncertainOperators[LinearQuantity], other: Numeric
    ) -> Uncertain[LinearQuantity]: ...
    @overload
    def __mul__(
        self: _UncertainLinear, other: _UncertainLinear | LinearQuantity
    ) -> Uncertain[LinearQuantity]: ...
    def __mul__(self, other: Any) -> Any:
        return self._operate("__mul__", other)

    @overload
    def __rmul__(
        self: _UncertainOperators[AbsorbedDose], other: Numeric
    ) -> Uncertain[AbsorbedDose]: ...
    @overload
    def __rmul__(
        self: _UncertainOperators[AbsorbedDoseRate], other: Numeric
    ) -> Uncertain[AbsorbedDoseRate]: ...
    @overload
    def __rmul__(
        self: _UncertainOperators[Acceleration], other: Numeric
    ) -> Uncertain[Acceleration]: ...
    @overload
    def __rmul__(
        self: _UncertainOperators[Activity], other: Numeric
    ) -> Uncertain[Activity]: ...
    @overload
    def __rmul__(
        self: _UncertainOperators[ActivityConcentration], other: Numeric
    ) -> Uncertain[ActivityConcentration]: ...
    @overload
    def __rmul__(
        self: _UncertainOperators[AmountOfSubstance], other: Numeric
    ) -> Uncertain[AmountOfSubstance]: ...
    @overload
    def __rmul__(
        self: _UncertainOperators[Angle], other: Numeric
    ) -> Uncertain[Angle]: ...
    @overload
    def __rmul__(
        self: _UncertainOperators[AngularAcceleration], other: Numeric
    ) -> Uncertain[AngularAcceleration]: ...
    @overload
    def __rmul__(
        self: _UncertainOperators[AngularDisplacement], other: Numeric
    ) -> Uncertain[AngularDisplacement]: ...
    @overload
    def __rmul__(
        self: _UncertainOperators[AngularJerk], other: Numeric
    ) -> Uncertain[AngularJerk]: ...
    @overload
    def __rmul__(
        self: _UncertainOperators[AngularMomentum], other: Numeric
    ) -> Uncertain[AngularMomentum]: ...
    @overload
    def __rmul__(
        self: _UncertainOperators[AngularVelocity], other: Numeric
    ) -> Uncertain[AngularVelocity]: ...
    @overload
    def __rmul__(
        self: _UncertainOperators[AngularVelocitySquared], other: Numeric
    ) -> Uncertain[AngularVelocitySquared]: ...
    @overload
    def __rmul__(
        self: _UncertainOperators[ApparentPower], other: Numeric
    ) -> Uncertain[ApparentPower]: ...
    @overload
    def __rmul__(
        self: _UncertainOperators[Area], other: Numeric
    ) -> Uncertain[Area]: ...
    @overload
    def __rmul__(
        self: _UncertainOperators[BaudRate], other: Numeric
    ) -> Uncertain[BaudRate]: ...
    @overload
    def __rmul__(
        self: _UncertainOperators[Capacitance], other: Numeric
    ) -> Uncertain[Capacitance]: ...
    @overload
    def __rmul__(
        self: _UncertainOperators[CatalyticActivity], other: Numeric
    ) -> Uncertain[CatalyticActivity]: ...
    @overload
    def __rmul__(
        self: _UncertainOperators[Charge], other: Numeric
    ) -> Uncertain[Charge]: ...
    @overload
    def __rmul__(
        self: _UncertainOperators[Conductance], other: Numeric
    ) -> Uncertain[Conductance]: ...
    @overload
    def __rmul__(
        self: _UncertainOperators[Current], other: Numeric
    ) -> Uncertain[Current]: ...
    @overload
    def __rmul__(
        self: _UncertainOperators[CurrentDensity], other: Numeric
    ) -> Uncertain[CurrentDensity]: ...
    @overload
    def __rmul__(
        self: _UncertainOperators[CurrentSquared], other: Numeric
    ) -> Uncertain[CurrentSquared]: ...
    @overload
    def __rmul__(
        self: _UncertainOperators[Data], other: Numeric
    ) -> Uncertain[Data]: ...
    @overload
    def __rmul__(
        self: _UncertainOperators[DataRate], other: Numeric
    ) -> Uncertain[DataRate]: ...
    @overload
    def __rmul__(
        self: _UncertainOperators[Density], other: Numeric
    ) -> Uncertain[Density]: ...
    @overload
    def __rmul__(
        self: _UncertainOperators[DynamicViscosity], other: Numeric
    ) -> Uncertain[DynamicViscosity]: ...
    @overload
    def __rmul__(
        self: _UncertainOperators[ElectricFieldStrength], other: Numeric
    ) -> Uncertain[ElectricFieldStrength]: ...
    @overload
    def __rmul__(
        self: _UncertainOperators[ElectricFieldStrengthSquared], other: Numeric
    ) -> Uncertain[ElectricFieldStrengthSquared]: ...
    @overload
    def __rmul__(
        self: _UncertainOperators[ElectricFluxDensity], other: Numeric
    ) -> Uncertain[ElectricFluxDensity]: ...
    @overload
    def __rmul__(
        self: _UncertainOperators[ElectricalConductivity], other: Numeric
    ) -> Uncertain[ElectricalConductivity]: ...
    @overload
    def __rmul__(
        self: _UncertainOperators[ElectricalResistivity], other: Numeric
    ) -> Uncertain[ElectricalResistivity]: ...
    @overload
    def __rmul__(
        self: _UncertainOperators[Energy], other: Numeric
    ) -> Uncertain[Energy]: ...
    @overload
    def __rmul__(
        self: _UncertainOperators[EnergyDensity], other: Numeric
    ) -> Uncertain[EnergyDensity]: ...
    @overload
    def __rmul__(
        self: _UncertainOperators[EntitiesPerAmount], other: Numeric
    ) -> Uncertain[EntitiesPerAmount]: ...
    @overload
    def __rmul__(
        self: _UncertainOperators[Entropy], other: Numeric
    ) -> Uncertain[Entropy]: ...
    @overload
    def __rmul__(
        self: _UncertainOperators[EquivalentDose], other: Numeric
    ) -> Uncertain[EquivalentDose]: ...
    @overload
    def __rmul__(
        self: _UncertainOperators[EquivalentDoseRate], other: Numeric
    ) -> Uncertain[EquivalentDoseRate]: ...
    @overload
    def __rmul__(
        self: _UncertainOperators[Exposure], other: Numeric
    ) -> Uncertain[Exposure]: ...
    @overload
    def __rmul__(
        self: _UncertainOperators[ExposureRate], other: Numeric
    ) -> Uncertain[ExposureRate]: ...
    @overload
    def __rmul__(
        self: _UncertainOperators[FirstMomentOfMass], other: Numeric
    ) -> Uncertain[FirstMomentOfMass]: ...
    @overload
    def __rmul__(
        self: _UncertainOperators[Fluence], other: Numeric
    ) -> Uncertain[Fluence]: ...
    @overload
    def __rmul__(
        self: _UncertainOperators[Force], other: Numeric
    ) -> Uncertain[Force]: ...
    @overload
    def __rmul__(
        self: _UncertainOperators[Frequency], other: Numeric
    ) -> Uncertain[Frequency]: ...
    @overload
    def __rmul__(
        self: _UncertainOperators[HeatCapacity], other: Numeric
    ) -> Uncertain[HeatCapacity]: ...
    @overload
    def __rmul__(
        self: _UncertainOperators[HeatFlux], other: Numeric
    ) -> Uncertain[HeatFlux]: ...
    @overload
    def __rmul__(
        self: _UncertainOperators[HeatingRate], other: Numeric
    ) -> Uncertain[HeatingRate]: ...
    @overload
    def __rmul__(
        self: _UncertainOperators[Illuminance], other: Numeric
    ) -> Uncertain[Illuminance]: ...
    @overload
    def __rmul__(
        self: _UncertainOperators[Impedance], other: Numeric
    ) -> Uncertain[Impedance]: ...
    @overload
    def __rmul__(
        self: _UncertainOperators[Impulse], other: Numeric
    ) -> Uncertain[Impulse]: ...
    @overload
    def __rmul__(
        self: _UncertainOperators[Inductance], other: Numeric
    ) -> Uncertain[Inductance]: ...
    @overload
    def __rmul__(
        self: _UncertainOperators[Jerk], other: Numeric
    ) -> Uncertain[Jerk]: ...
    @overload
    def __rmul__(
        self: _UncertainOperators[KinematicViscosity], other: Numeric
    ) -> Uncertain[KinematicViscosity]: ...
    @overload
    def __rmul__(
        self: _UncertainOperators[Length], other: Numeric
    ) -> Uncertain[Length]: ...
    @overload
    def __rmul__(
        self: _UncertainOperators[LengthTemperature], other: Numeric
    ) -> Uncertain[LengthTemperature]: ...
    @overload
    def __rmul__(
        self: _UncertainOperators[LinearChargeDensity], other: Numeric
    ) -> Uncertain[LinearChargeDensity]: ...
    @overload
    def __rmul__(
        self: _UncertainOperators[LogarithmicRatio], other: Numeric
    ) -> Uncertain[LogarithmicRatio]: ...
    @overload
    def __rmul__(
        self: _UncertainOperators[Luminance], other: Numeric
    ) -> Uncertain[Luminance]: ...
    @overload
    def __rmul__(
        self: _UncertainOperators[LuminousEfficacy], other: Numeric
    ) -> Uncertain[LuminousEfficacy]: ...
    @overload
    def __rmul__(
        self: _UncertainOperators[LuminousEnergy], other: Numeric
    ) -> Uncertain[LuminousEnergy]: ...
    @overload
    def __rmul__(
        self: _UncertainOperators[LuminousExposure], other: Numeric
    ) -> Uncertain[LuminousExposure]: ...
    @overload
    def __rmul__(
        self: _UncertainOperators[LuminousFlux], other: Numeric
    ) -> Uncertain[LuminousFlux]: ...
    @overload
    def __rmul__(
        self: _UncertainOperators[LuminousIntensity], other: Numeric
    ) -> Uncertain[LuminousIntensity]: ...
    @overload
    def __rmul__(
        self: _UncertainOperators[MagneticFieldStrength], other: Numeric
    ) -> Uncertain[MagneticFieldStrength]: ...
    @overload
    def __rmul__(
        self: _UncertainOperators[MagneticFlux], other: Numeric
    ) -> Uncertain[MagneticFlux]: ...
    @overload
    def __rmul__(
        self: _UncertainOperators[MagneticFluxDensity], other: Numeric
    ) -> Uncertain[MagneticFluxDensity]: ...
    @overload
    def __rmul__(
        self: _UncertainOperators[Magnetization], other: Numeric
    ) -> Uncertain[Magnetization]: ...
    @overload
    def __rmul__(
        self: _UncertainOperators[Mass], other: Numeric
    ) -> Uncertain[Mass]: ...
    @overload
    def __rmul__(
        self: _UncertainOperators[MassFlowRate], other: Numeric
    ) -> Uncertain[MassFlowRate]: ...
    @overload
    def __rmul__(
        self: _UncertainOperators[Molality], other: Numeric
    ) -> Uncertain[Molality]: ...
    @overload
    def __rmul__(
        self: _UncertainOperators[MolarCharge], other: Numeric
    ) -> Uncertain[MolarCharge]: ...
    @overload
    def __rmul__(
        self: _UncertainOperators[MolarConcentration], other: Numeric
    ) -> Uncertain[MolarConcentration]: ...
    @overload
    def __rmul__(
        self: _UncertainOperators[MolarEnergy], other: Numeric
    ) -> Uncertain[MolarEnergy]: ...
    @overload
    def __rmul__(
        self: _UncertainOperators[MolarEntropy], other: Numeric
    ) -> Uncertain[MolarEntropy]: ...
    @overload
    def __rmul__(
        self: _UncertainOperators[MolarFlowRate], other: Numeric
    ) -> Uncertain[MolarFlowRate]: ...
    @overload
    def __rmul__(
        self: _UncertainOperators[MolarHeatCapacity], other: Numeric
    ) -> Uncertain[MolarHeatCapacity]: ...
    @overload
    def __rmul__(
        self: _UncertainOperators[MolarMass], other: Numeric
    ) -> Uncertain[MolarMass]: ...
    @overload
    def __rmul__(
        self: _UncertainOperators[MolarVolume], other: Numeric
    ) -> Uncertain[MolarVolume]: ...
    @overload
    def __rmul__(
        self: _UncertainOperators[MomentOfInertia], other: Numeric
    ) -> Uncertain[MomentOfInertia]: ...
    @overload
    def __rmul__(
        self: _UncertainOperators[Momentum], other: Numeric
    ) -> Uncertain[Momentum]: ...
    @overload
    def __rmul__(
        self: _UncertainOperators[Permeability], other: Numeric
    ) -> Uncertain[Permeability]: ...
    @overload
    def __rmul__(
        self: _UncertainOperators[Permittivity], other: Numeric
    ) -> Uncertain[Permittivity]: ...
    @overload
    def __rmul__(
        self: _UncertainOperators[Power], other: Numeric
    ) -> Uncertain[Power]: ...
    @overload
    def __rmul__(
        self: _UncertainOperators[Pressure], other: Numeric
    ) -> Uncertain[Pressure]: ...
    @overload
    def __rmul__(
        self: _UncertainOperators[Proportion], other: Numeric
    ) -> Uncertain[Proportion]: ...
    @overload
    def __rmul__(
        self: _UncertainOperators[Reactance], other: Numeric
    ) -> Uncertain[Reactance]: ...
    @overload
    def __rmul__(
        self: _UncertainOperators[ReactivePower], other: Numeric
    ) -> Uncertain[ReactivePower]: ...
    @overload
    def __rmul__(
        self: _UncertainOperators[ReciprocalTemperature], other: Numeric
    ) -> Uncertain[ReciprocalTemperature]: ...
    @overload
    def __rmul__(
        self: _UncertainOperators[Resistance], other: Numeric
    ) -> Uncertain[Resistance]: ...
    @overload
    def __rmul__(
        self: _UncertainOperators[ResistancePerLength], other: Numeric
    ) -> Uncertain[ResistancePerLength]: ...
    @overload
    def __rmul__(
        self: _UncertainOperators[SampleRate], other: Numeric
    ) -> Uncertain[SampleRate]: ...
    @overload
    def __rmul__(
        self: _UncertainOperators[SamplingPeriod], other: Numeric
    ) -> Uncertain[SamplingPeriod]: ...
    @overload
    def __rmul__(
        self: _UncertainOperators[Snap], other: Numeric
    ) -> Uncertain[Snap]: ...
    @overload
    def __rmul__(
        self: _UncertainOperators[SolidAngle], other: Numeric
    ) -> Uncertain[SolidAngle]: ...
    @overload
    def __rmul__(
        self: _UncertainOperators[SpecificActivity], other: Numeric
    ) -> Uncertain[SpecificActivity]: ...
    @overload
    def __rmul__(
        self: _UncertainOperators[SpecificCharge], other: Numeric
    ) -> Uncertain[SpecificCharge]: ...
    @overload
    def __rmul__(
        self: _UncertainOperators[SpecificCurrent], other: Numeric
    ) -> Uncertain[SpecificCurrent]: ...
    @overload
    def __rmul__(
        self: _UncertainOperators[SpecificEnergy], other: Numeric
    ) -> Uncertain[SpecificEnergy]: ...
    @overload
    def __rmul__(
        self: _UncertainOperators[SpecificEntropy], other: Numeric
    ) -> Uncertain[SpecificEntropy]: ...
    @overload
    def __rmul__(
        self: _UncertainOperators[SpecificHeatCapacity], other: Numeric
    ) -> Uncertain[SpecificHeatCapacity]: ...
    @overload
    def __rmul__(
        self: _UncertainOperators[SpecificPower], other: Numeric
    ) -> Uncertain[SpecificPower]: ...
    @overload
    def __rmul__(
        self: _UncertainOperators[Stress], other: Numeric
    ) -> Uncertain[Stress]: ...
    @overload
    def __rmul__(
        self: _UncertainOperators[SurfaceActivity], other: Numeric
    ) -> Uncertain[SurfaceActivity]: ...
    @overload
    def __rmul__(
        self: _UncertainOperators[SurfaceChargeDensity], other: Numeric
    ) -> Uncertain[SurfaceChargeDensity]: ...
    @overload
    def __rmul__(
        self: _UncertainOperators[SurfaceTension], other: Numeric
    ) -> Uncertain[SurfaceTension]: ...
    @overload
    def __rmul__(
        self: _UncertainOperators[TemperatureDelta], other: Numeric
    ) -> Uncertain[TemperatureDelta]: ...
    @overload
    def __rmul__(
        self: _UncertainOperators[TemperatureGradient], other: Numeric
    ) -> Uncertain[TemperatureGradient]: ...
    @overload
    def __rmul__(
        self: _UncertainOperators[ThermalConductivity], other: Numeric
    ) -> Uncertain[ThermalConductivity]: ...
    @overload
    def __rmul__(
        self: _UncertainOperators[Time], other: Numeric
    ) -> Uncertain[Time]: ...
    @overload
    def __rmul__(
        self: _UncertainOperators[TimeCubed], other: Numeric
    ) -> Uncertain[TimeCubed]: ...
    @overload
    def __rmul__(
        self: _UncertainOperators[TimeFourthPower], other: Numeric
    ) -> Uncertain[TimeFourthPower]: ...
    @overload
    def __rmul__(
        self: _UncertainOperators[TimeSquared], other: Numeric
    ) -> Uncertain[TimeSquared]: ...
    @overload
    def __rmul__(
        self: _UncertainOperators[Torque], other: Numeric
    ) -> Uncertain[Torque]: ...
    @overload
    def __rmul__(
        self: _UncertainOperators[Velocity], other: Numeric
    ) -> Uncertain[Velocity]: ...
    @overload
    def __rmul__(
        self: _UncertainOperators[VelocitySquared], other: Numeric
    ) -> Uncertain[VelocitySquared]: ...
    @overload
    def __rmul__(
        self: _UncertainOperators[Voltage], other: Numeric
    ) -> Uncertain[Voltage]: ...
    @overload
    def __rmul__(
        self: _UncertainOperators[VoltageSquared], other: Numeric
    ) -> Uncertain[VoltageSquared]: ...
    @overload
    def __rmul__(
        self: _UncertainOperators[Volume], other: Numeric
    ) -> Uncertain[Volume]: ...
    @overload
    def __rmul__(
        self: _UncertainOperators[VolumeChargeDensity], other: Numeric
    ) -> Uncertain[VolumeChargeDensity]: ...
    @overload
    def __rmul__(
        self: _UncertainOperators[VolumetricFlowRate], other: Numeric
    ) -> Uncertain[VolumetricFlowRate]: ...
    @overload
    def __rmul__(
        self: _UncertainOperators[LinearQuantity], other: Numeric
    ) -> Uncertain[LinearQuantity]: ...
    @overload
    def __rmul__(
        self: _UncertainLinear, other: LinearQuantity
    ) -> Uncertain[LinearQuantity]: ...
    def __rmul__(self, other: Any) -> Any:
        return self._operate("__rmul__", other)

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
        self: _UncertainOperators[ThermalConductivity], other: Numeric
    ) -> Uncertain[ThermalConductivity]: ...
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
        self: _UncertainOperators[LogarithmicRatio],
        other: Uncertain[LogarithmicRatio] | LogarithmicRatio,
    ) -> Uncertain[Proportion]: ...
    @overload
    def __truediv__(
        self: _UncertainOperators[LinearQuantity], other: Numeric
    ) -> Uncertain[LinearQuantity]: ...
    @overload
    def __truediv__(
        self: _UncertainLinear, other: _UncertainLinear | LinearQuantity
    ) -> Uncertain[LinearQuantity]: ...
    def __truediv__(self, other: Any) -> Any:
        return self._operate("__truediv__", other)

    @overload
    def __rtruediv__(
        self: _UncertainOperators[AmountOfSubstance], other: Numeric
    ) -> Uncertain[EntitiesPerAmount]: ...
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
        self: _UncertainOperators[Time], other: Numeric
    ) -> Uncertain[Frequency]: ...
    @overload
    def __rtruediv__(
        self: _UncertainOperators[LogarithmicRatio], other: LogarithmicRatio
    ) -> Uncertain[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _UncertainLinear, other: LinearQuantity
    ) -> Uncertain[LinearQuantity]: ...
    def __rtruediv__(self, other: Any) -> Any:
        return self._operate("__rtruediv__", other)

    @overload
    def __pow__(
        self: _UncertainOperators[AbsorbedDose], exponent: Literal[1]
    ) -> Uncertain[AbsorbedDose]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[AbsorbedDoseRate], exponent: Literal[1]
    ) -> Uncertain[AbsorbedDoseRate]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[Acceleration], exponent: Literal[1]
    ) -> Uncertain[Acceleration]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[Activity], exponent: Literal[1]
    ) -> Uncertain[Activity]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[ActivityConcentration], exponent: Literal[1]
    ) -> Uncertain[ActivityConcentration]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[AmountOfSubstance], exponent: Literal[1]
    ) -> Uncertain[AmountOfSubstance]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[AmountOfSubstance], exponent: Literal[-1]
    ) -> Uncertain[EntitiesPerAmount]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[AngularAcceleration], exponent: Literal[1]
    ) -> Uncertain[AngularAcceleration]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[AngularDisplacement], exponent: Literal[1]
    ) -> Uncertain[AngularDisplacement]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[AngularJerk], exponent: Literal[1]
    ) -> Uncertain[AngularJerk]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[AngularMomentum], exponent: Literal[1]
    ) -> Uncertain[AngularMomentum]: ...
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
        self: _UncertainOperators[AngularVelocitySquared], exponent: Literal[1]
    ) -> Uncertain[AngularVelocitySquared]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[ApparentPower], exponent: Literal[1]
    ) -> Uncertain[ApparentPower]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[Area], exponent: Literal[1]
    ) -> Uncertain[Area]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[BaudRate], exponent: Literal[1]
    ) -> Uncertain[BaudRate]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[Capacitance], exponent: Literal[1]
    ) -> Uncertain[Capacitance]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[CatalyticActivity], exponent: Literal[1]
    ) -> Uncertain[CatalyticActivity]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[Charge], exponent: Literal[1]
    ) -> Uncertain[Charge]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[Conductance], exponent: Literal[1]
    ) -> Uncertain[Conductance]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[Conductance], exponent: Literal[-1]
    ) -> Uncertain[Resistance]: ...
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
        self: _UncertainOperators[CurrentDensity], exponent: Literal[1]
    ) -> Uncertain[CurrentDensity]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[CurrentSquared], exponent: Literal[1]
    ) -> Uncertain[CurrentSquared]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[Data], exponent: Literal[1]
    ) -> Uncertain[Data]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[DataRate], exponent: Literal[1]
    ) -> Uncertain[DataRate]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[Density], exponent: Literal[1]
    ) -> Uncertain[Density]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[DynamicViscosity], exponent: Literal[1]
    ) -> Uncertain[DynamicViscosity]: ...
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
        self: _UncertainOperators[ElectricFieldStrengthSquared], exponent: Literal[1]
    ) -> Uncertain[ElectricFieldStrengthSquared]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[ElectricFluxDensity], exponent: Literal[1]
    ) -> Uncertain[ElectricFluxDensity]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[ElectricalConductivity], exponent: Literal[1]
    ) -> Uncertain[ElectricalConductivity]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[ElectricalConductivity], exponent: Literal[-1]
    ) -> Uncertain[ElectricalResistivity]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[ElectricalResistivity], exponent: Literal[1]
    ) -> Uncertain[ElectricalResistivity]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[ElectricalResistivity], exponent: Literal[-1]
    ) -> Uncertain[ElectricalConductivity]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[Energy], exponent: Literal[1]
    ) -> Uncertain[Energy]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[EnergyDensity], exponent: Literal[1]
    ) -> Uncertain[EnergyDensity]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[EntitiesPerAmount], exponent: Literal[1]
    ) -> Uncertain[EntitiesPerAmount]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[EntitiesPerAmount], exponent: Literal[-1]
    ) -> Uncertain[AmountOfSubstance]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[Entropy], exponent: Literal[1]
    ) -> Uncertain[Entropy]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[EquivalentDose], exponent: Literal[1]
    ) -> Uncertain[EquivalentDose]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[EquivalentDoseRate], exponent: Literal[1]
    ) -> Uncertain[EquivalentDoseRate]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[Exposure], exponent: Literal[1]
    ) -> Uncertain[Exposure]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[ExposureRate], exponent: Literal[1]
    ) -> Uncertain[ExposureRate]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[FirstMomentOfMass], exponent: Literal[1]
    ) -> Uncertain[FirstMomentOfMass]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[Fluence], exponent: Literal[1]
    ) -> Uncertain[Fluence]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[Force], exponent: Literal[1]
    ) -> Uncertain[Force]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[Frequency], exponent: Literal[1]
    ) -> Uncertain[Frequency]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[Frequency], exponent: Literal[-1]
    ) -> Uncertain[Time]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[HeatCapacity], exponent: Literal[1]
    ) -> Uncertain[HeatCapacity]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[HeatFlux], exponent: Literal[1]
    ) -> Uncertain[HeatFlux]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[HeatingRate], exponent: Literal[1]
    ) -> Uncertain[HeatingRate]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[Illuminance], exponent: Literal[1]
    ) -> Uncertain[Illuminance]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[Impedance], exponent: Literal[1]
    ) -> Uncertain[Impedance]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[Impulse], exponent: Literal[1]
    ) -> Uncertain[Impulse]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[Inductance], exponent: Literal[1]
    ) -> Uncertain[Inductance]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[Jerk], exponent: Literal[1]
    ) -> Uncertain[Jerk]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[KinematicViscosity], exponent: Literal[1]
    ) -> Uncertain[KinematicViscosity]: ...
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
        self: _UncertainOperators[LengthTemperature], exponent: Literal[1]
    ) -> Uncertain[LengthTemperature]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[LinearChargeDensity], exponent: Literal[1]
    ) -> Uncertain[LinearChargeDensity]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[Luminance], exponent: Literal[1]
    ) -> Uncertain[Luminance]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[LuminousEfficacy], exponent: Literal[1]
    ) -> Uncertain[LuminousEfficacy]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[LuminousEnergy], exponent: Literal[1]
    ) -> Uncertain[LuminousEnergy]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[LuminousExposure], exponent: Literal[1]
    ) -> Uncertain[LuminousExposure]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[LuminousFlux], exponent: Literal[1]
    ) -> Uncertain[LuminousFlux]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[LuminousIntensity], exponent: Literal[1]
    ) -> Uncertain[LuminousIntensity]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[MagneticFieldStrength], exponent: Literal[1]
    ) -> Uncertain[MagneticFieldStrength]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[MagneticFlux], exponent: Literal[1]
    ) -> Uncertain[MagneticFlux]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[MagneticFluxDensity], exponent: Literal[1]
    ) -> Uncertain[MagneticFluxDensity]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[Magnetization], exponent: Literal[1]
    ) -> Uncertain[Magnetization]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[Mass], exponent: Literal[1]
    ) -> Uncertain[Mass]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[MassFlowRate], exponent: Literal[1]
    ) -> Uncertain[MassFlowRate]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[Molality], exponent: Literal[1]
    ) -> Uncertain[Molality]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[Molality], exponent: Literal[-1]
    ) -> Uncertain[MolarMass]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[MolarCharge], exponent: Literal[1]
    ) -> Uncertain[MolarCharge]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[MolarConcentration], exponent: Literal[1]
    ) -> Uncertain[MolarConcentration]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[MolarConcentration], exponent: Literal[-1]
    ) -> Uncertain[MolarVolume]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[MolarEnergy], exponent: Literal[1]
    ) -> Uncertain[MolarEnergy]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[MolarEntropy], exponent: Literal[1]
    ) -> Uncertain[MolarEntropy]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[MolarFlowRate], exponent: Literal[1]
    ) -> Uncertain[MolarFlowRate]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[MolarHeatCapacity], exponent: Literal[1]
    ) -> Uncertain[MolarHeatCapacity]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[MolarMass], exponent: Literal[1]
    ) -> Uncertain[MolarMass]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[MolarMass], exponent: Literal[-1]
    ) -> Uncertain[Molality]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[MolarVolume], exponent: Literal[1]
    ) -> Uncertain[MolarVolume]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[MolarVolume], exponent: Literal[-1]
    ) -> Uncertain[MolarConcentration]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[MomentOfInertia], exponent: Literal[1]
    ) -> Uncertain[MomentOfInertia]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[Momentum], exponent: Literal[1]
    ) -> Uncertain[Momentum]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[Permeability], exponent: Literal[1]
    ) -> Uncertain[Permeability]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[Permittivity], exponent: Literal[1]
    ) -> Uncertain[Permittivity]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[Power], exponent: Literal[1]
    ) -> Uncertain[Power]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[Pressure], exponent: Literal[1]
    ) -> Uncertain[Pressure]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[Proportion], exponent: int
    ) -> Uncertain[Proportion]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[Reactance], exponent: Literal[1]
    ) -> Uncertain[Reactance]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[ReactivePower], exponent: Literal[1]
    ) -> Uncertain[ReactivePower]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[ReciprocalTemperature], exponent: Literal[1]
    ) -> Uncertain[ReciprocalTemperature]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[ReciprocalTemperature], exponent: Literal[-1]
    ) -> Uncertain[TemperatureDelta]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[Resistance], exponent: Literal[1]
    ) -> Uncertain[Resistance]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[Resistance], exponent: Literal[-1]
    ) -> Uncertain[Conductance]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[ResistancePerLength], exponent: Literal[1]
    ) -> Uncertain[ResistancePerLength]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[SampleRate], exponent: Literal[1]
    ) -> Uncertain[SampleRate]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[SampleRate], exponent: Literal[-1]
    ) -> Uncertain[SamplingPeriod]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[SamplingPeriod], exponent: Literal[1]
    ) -> Uncertain[SamplingPeriod]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[SamplingPeriod], exponent: Literal[-1]
    ) -> Uncertain[SampleRate]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[Snap], exponent: Literal[1]
    ) -> Uncertain[Snap]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[SolidAngle], exponent: Literal[1]
    ) -> Uncertain[SolidAngle]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[SpecificActivity], exponent: Literal[1]
    ) -> Uncertain[SpecificActivity]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[SpecificCharge], exponent: Literal[1]
    ) -> Uncertain[SpecificCharge]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[SpecificCurrent], exponent: Literal[1]
    ) -> Uncertain[SpecificCurrent]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[SpecificEnergy], exponent: Literal[1]
    ) -> Uncertain[SpecificEnergy]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[SpecificEntropy], exponent: Literal[1]
    ) -> Uncertain[SpecificEntropy]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[SpecificHeatCapacity], exponent: Literal[1]
    ) -> Uncertain[SpecificHeatCapacity]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[SpecificPower], exponent: Literal[1]
    ) -> Uncertain[SpecificPower]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[Stress], exponent: Literal[1]
    ) -> Uncertain[Stress]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[SurfaceActivity], exponent: Literal[1]
    ) -> Uncertain[SurfaceActivity]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[SurfaceChargeDensity], exponent: Literal[1]
    ) -> Uncertain[SurfaceChargeDensity]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[SurfaceTension], exponent: Literal[1]
    ) -> Uncertain[SurfaceTension]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[TemperatureDelta], exponent: Literal[1]
    ) -> Uncertain[TemperatureDelta]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[TemperatureDelta], exponent: Literal[-1]
    ) -> Uncertain[ReciprocalTemperature]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[TemperatureGradient], exponent: Literal[1]
    ) -> Uncertain[TemperatureGradient]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[ThermalConductivity], exponent: Literal[1]
    ) -> Uncertain[ThermalConductivity]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[Time], exponent: Literal[1]
    ) -> Uncertain[Time]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[Time], exponent: Literal[-1]
    ) -> Uncertain[Frequency]: ...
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
        self: _UncertainOperators[TimeCubed], exponent: Literal[1]
    ) -> Uncertain[TimeCubed]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[TimeFourthPower], exponent: Literal[1]
    ) -> Uncertain[TimeFourthPower]: ...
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
        self: _UncertainOperators[Torque], exponent: Literal[1]
    ) -> Uncertain[Torque]: ...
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
        self: _UncertainOperators[VelocitySquared], exponent: Literal[1]
    ) -> Uncertain[VelocitySquared]: ...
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
        self: _UncertainOperators[VoltageSquared], exponent: Literal[1]
    ) -> Uncertain[VoltageSquared]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[Volume], exponent: Literal[1]
    ) -> Uncertain[Volume]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[VolumeChargeDensity], exponent: Literal[1]
    ) -> Uncertain[VolumeChargeDensity]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[VolumetricFlowRate], exponent: Literal[1]
    ) -> Uncertain[VolumetricFlowRate]: ...
    @overload
    def __pow__(
        self: _UncertainLinear, exponent: Literal[0]
    ) -> Uncertain[Proportion]: ...
    @overload
    def __pow__(
        self: _UncertainOperators[LinearQuantity], exponent: Literal[1]
    ) -> Uncertain[LinearQuantity]: ...
    def __pow__(self, exponent: Any) -> Any:
        return self._operate("__pow__", exponent)
