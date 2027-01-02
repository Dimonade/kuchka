"""The type variables of `kuchka.uncertainty`."""

from __future__ import annotations

# the type variables are used by the other modules of the package
# ruff: noqa: PYI018
from typing import TYPE_CHECKING
from typing import TypeVar

if TYPE_CHECKING:
    from typing import Any

    from kuchka.quantities.amount import AmountOfSubstance
    from kuchka.quantities.angular import Angle
    from kuchka.quantities.angular import AngularDisplacement
    from kuchka.quantities.base import AffineQuantity
    from kuchka.quantities.base import LinearQuantity
    from kuchka.quantities.base import ModularQuantity
    from kuchka.quantities.base import PureLogarithmicQuantity
    from kuchka.quantities.base import ReferencedLogarithmicQuantity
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


_Q = TypeVar("_Q", bound="ScalarQuantity[Any]")
"""The quantity type of the value an `Uncertain` holds."""

_A = TypeVar("_A", bound="LinearQuantity | PureLogarithmicQuantity")
"""A quantity type that has an absolute value: the linear and pure logarithmic ones."""

_U = TypeVar("_U", bound="LinearQuantity | ModularQuantity")
"""A quantity type displayed in a `UnitDef`: linear and modular quantities."""

_Af = TypeVar("_Af", bound="AffineQuantity[Any]")
"""A quantity type displayed in an `AffineUnitDef`."""

_Pl = TypeVar("_Pl", bound="PureLogarithmicQuantity")
"""A quantity type displayed in a `LogarithmicUnitDef`."""

_Rl = TypeVar("_Rl", bound="ReferencedLogarithmicQuantity")
"""A quantity type displayed in a `ReferencedLogarithmicUnitDef`."""

# BEGIN GENERATED uncertainty types
_S = TypeVar(
    "_S",
    "AbsorbedDose",
    "AbsorbedDoseRate",
    "Acceleration",
    "Activity",
    "ActivityConcentration",
    "AmountOfSubstance",
    "Angle",
    "AngularAcceleration",
    "AngularDisplacement",
    "AngularJerk",
    "AngularMomentum",
    "AngularVelocity",
    "AngularVelocitySquared",
    "ApparentPower",
    "Area",
    "BaudRate",
    "Capacitance",
    "CatalyticActivity",
    "Charge",
    "Conductance",
    "Current",
    "CurrentDensity",
    "CurrentSquared",
    "Data",
    "DataRate",
    "Density",
    "DynamicViscosity",
    "ElectricFieldStrength",
    "ElectricFieldStrengthSquared",
    "ElectricFluxDensity",
    "ElectricalConductivity",
    "ElectricalResistivity",
    "Energy",
    "EnergyDensity",
    "EntitiesPerAmount",
    "Entropy",
    "EquivalentDose",
    "EquivalentDoseRate",
    "Exposure",
    "ExposureRate",
    "FirstMomentOfMass",
    "Fluence",
    "Force",
    "Frequency",
    "FrequencyDrift",
    "FrequencySquared",
    "FuelConsumption",
    "FuelEconomy",
    "HeatCapacity",
    "HeatFlux",
    "HeatingRate",
    "Illuminance",
    "Impedance",
    "Impulse",
    "Inductance",
    "Jerk",
    "KinematicViscosity",
    "Length",
    "LengthTemperature",
    "LinearChargeDensity",
    "LogarithmicRatio",
    "Luminance",
    "LuminousEfficacy",
    "LuminousEnergy",
    "LuminousExposure",
    "LuminousFlux",
    "LuminousIntensity",
    "MagneticFieldStrength",
    "MagneticFlux",
    "MagneticFluxDensity",
    "Magnetization",
    "Mass",
    "MassFlowRate",
    "Molality",
    "MolarCharge",
    "MolarConcentration",
    "MolarEnergy",
    "MolarEntropy",
    "MolarFlowRate",
    "MolarHeatCapacity",
    "MolarMass",
    "MolarVolume",
    "MomentOfInertia",
    "Momentum",
    "Permeability",
    "Permittivity",
    "Power",
    "Pressure",
    "Proportion",
    "Reactance",
    "ReactivePower",
    "ReciprocalArea",
    "ReciprocalTemperature",
    "Resistance",
    "ResistancePerLength",
    "SampleRate",
    "SamplingPeriod",
    "Snap",
    "SolidAngle",
    "SpecificActivity",
    "SpecificCharge",
    "SpecificCurrent",
    "SpecificEnergy",
    "SpecificEntropy",
    "SpecificHeatCapacity",
    "SpecificPower",
    "Stress",
    "SurfaceActivity",
    "SurfaceChargeDensity",
    "SurfaceTension",
    "TemperatureDelta",
    "TemperatureGradient",
    "ThermalConductance",
    "ThermalConductivity",
    "ThermalResistance",
    "Time",
    "TimeCubed",
    "TimeFourthPower",
    "TimeSquared",
    "Torque",
    "Velocity",
    "VelocitySquared",
    "Voltage",
    "VoltageSquared",
    "Volume",
    "VolumeChargeDensity",
    "VolumetricFlowRate",
)
"""A quantity type that is its own uncertainty type: all but the points."""
# END GENERATED
