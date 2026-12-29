"""Specific heat capacity constructors: SI, calorie, and British thermal units.

    from kuchka import KilojoulePerKilogramKelvin

    water = KilojoulePerKilogramKelvin(4.184)

`SpecificHeatCapacity` is the energy per unit mass required to change a temperature
by one degree, `SpecificEnergy / TemperatureDelta`.
Its canonical unit is the joule per kilogram kelvin (`J/(kg·K)`).
The thermochemical calorie per gram kelvin is `4184 J/(kg·K)`, while the
International Table British thermal unit per pound Fahrenheit is `4186.8 J/(kg·K)`.
Water's familiar `1 cal/(g·K)` is the thermochemical value, equivalent to
`4.184 kJ/(kg·K)`.
A degree Celsius in the denominator represents a temperature difference, so `J/(kg·°C)`
is the same unit.

Examples
--------
Water, in the calorie unit:

>>> KilojoulePerKilogramKelvin(4.184).to(THERMOCHEMICAL_CALORIE_PER_GRAM_KELVIN)
1 cal/(g·K)

The heat to warm 2 kg of water by 30 K, grouped either way:

>>> from kuchka import DeltaKelvin
>>> from kuchka import Kilogram
>>> from kuchka.units import KILOJOULE
>>> water = KilojoulePerKilogramKelvin(4.184)
>>> (water * Kilogram(2) * DeltaKelvin(30)).to(KILOJOULE)
251.04 kJ
>>> (water * DeltaKelvin(30) * Kilogram(2)).to(KILOJOULE)
251.04 kJ

`SPECIFIC_HEAT_CAPACITY_UNITS` maps symbols such as ``"J/(kg K)"``, ``"kJ/kg/K"``, and
``"cal/(g K)"`` to their constructors for boundary code that reads unit labels from
external data.

"""

from __future__ import annotations

from typing import TYPE_CHECKING

from kuchka.dimensions import SPECIFIC_HEAT_CAPACITY
from kuchka.internal.unit_table import unit_table
from kuchka.quantities import SpecificHeatCapacity
from kuchka.quantities import UnitDef
from kuchka.units.mass import GRAM
from kuchka.units.mass import KILOGRAM
from kuchka.units.mass import POUND
from kuchka.units.mechanics.energy import BRITISH_THERMAL_UNIT
from kuchka.units.mechanics.energy import JOULE
from kuchka.units.mechanics.energy import KILOJOULE
from kuchka.units.mechanics.energy import THERMOCHEMICAL_BRITISH_THERMAL_UNIT
from kuchka.units.mechanics.energy import THERMOCHEMICAL_CALORIE
from kuchka.units.thermal import DELTA_FAHRENHEIT

if TYPE_CHECKING:
    from kuchka.internal.unit_table import UnitTable
    from kuchka.numeric import Numeric

JOULE_PER_KILOGRAM_KELVIN = UnitDef(
    "joule_per_kilogram_kelvin",
    "J/(kg·K)",
    JOULE.scale / KILOGRAM.scale,
    SPECIFIC_HEAT_CAPACITY,
    aliases=(
        "J/(kg K)",
        "J/(kg*K)",
        "J/kg/K",
        "J/(kg·°C)",
        "J/(kg °C)",
        "J/(kg*°C)",
        "J/kg/°C",
        "J/(kg degC)",
        "J/(kg·degC)",
    ),
)
KILOJOULE_PER_KILOGRAM_KELVIN = UnitDef(
    "kilojoule_per_kilogram_kelvin",
    "kJ/(kg·K)",
    KILOJOULE.scale / KILOGRAM.scale,
    SPECIFIC_HEAT_CAPACITY,
    aliases=(
        "kJ/(kg K)",
        "kJ/(kg*K)",
        "kJ/kg/K",
        "kJ/(kg·°C)",
        "kJ/(kg °C)",
        "kJ/(kg*°C)",
        "kJ/kg/°C",
        "kJ/(kg degC)",
        "kJ/(kg·degC)",
    ),
)
THERMOCHEMICAL_CALORIE_PER_GRAM_KELVIN = UnitDef(
    "thermochemical_calorie_per_gram_kelvin",
    "cal/(g·K)",
    THERMOCHEMICAL_CALORIE.scale / GRAM.scale,
    SPECIFIC_HEAT_CAPACITY,
    aliases=(
        "cal/(g K)",
        "cal/(g*K)",
        "cal/g/K",
        "cal/(g·°C)",
        "cal/(g °C)",
        "cal/(g*°C)",
        "cal/g/°C",
        "cal/(g degC)",
        "cal/(g·degC)",
    ),
    words=("calorie per gram kelvin",),
)

SpecificHeatCapacity.canonical_unit = JOULE_PER_KILOGRAM_KELVIN


def JoulePerKilogramKelvin(value: Numeric) -> SpecificHeatCapacity:
    """Construct a SpecificHeatCapacity from a magnitude in joules per kilogram kelvin.

    Parameters
    ----------
    value : Numeric
        Magnitude in joules per kilogram kelvin.

    Returns
    -------
    SpecificHeatCapacity
        SpecificHeatCapacity represented in joules per kilogram kelvin.

    """
    return SpecificHeatCapacity.of(value, JOULE_PER_KILOGRAM_KELVIN)


def KilojoulePerKilogramKelvin(value: Numeric) -> SpecificHeatCapacity:
    """Construct a SpecificHeatCapacity in kilojoules per kilogram kelvin.

    Parameters
    ----------
    value : Numeric
        Magnitude in kilojoules per kilogram kelvin.

    Returns
    -------
    SpecificHeatCapacity
        SpecificHeatCapacity represented in kilojoules per kilogram kelvin.

    """
    return SpecificHeatCapacity.of(value, KILOJOULE_PER_KILOGRAM_KELVIN)


def ThermochemicalCaloriePerGramKelvin(value: Numeric) -> SpecificHeatCapacity:
    """Construct a SpecificHeatCapacity in thermochemical calories per gram kelvin.

    Parameters
    ----------
    value : Numeric
        Magnitude in thermochemical calories per gram kelvin.

    Returns
    -------
    SpecificHeatCapacity
        SpecificHeatCapacity represented in thermochemical calories per gram kelvin.

    """
    return SpecificHeatCapacity.of(value, THERMOCHEMICAL_CALORIE_PER_GRAM_KELVIN)


BRITISH_THERMAL_UNIT_PER_POUND_FAHRENHEIT = UnitDef(
    "british_thermal_unit_per_pound_fahrenheit",
    "btu/(lb·°F)",
    BRITISH_THERMAL_UNIT.scale / POUND.scale / DELTA_FAHRENHEIT.scale,
    SPECIFIC_HEAT_CAPACITY,
    aliases=("btu/(lb °F)", "btu/(lb*°F)", "btu/lb/°F"),
)
THERMOCHEMICAL_BRITISH_THERMAL_UNIT_PER_POUND_FAHRENHEIT = UnitDef(
    "thermochemical_british_thermal_unit_per_pound_fahrenheit",
    "btu th/(lb·°F)",
    (THERMOCHEMICAL_BRITISH_THERMAL_UNIT.scale / POUND.scale / DELTA_FAHRENHEIT.scale),
    SPECIFIC_HEAT_CAPACITY,
    aliases=(
        "btu th/(lb °F)",
        "btu th/(lb*°F)",
        "btu th/lb/°F",
        "btu thermochemical/(lb·°F)",
    ),
)


def BritishThermalUnitPerPoundFahrenheit(value: Numeric) -> SpecificHeatCapacity:
    """Construct a SpecificHeatCapacity in International Table Btu per lb per °F.

    Parameters
    ----------
    value : Numeric
        Magnitude in International Table British thermal units per pound Fahrenheit.

    Returns
    -------
    SpecificHeatCapacity
        Specific heat capacity in International Table Btu per lb per °F.

    """
    return SpecificHeatCapacity.of(value, BRITISH_THERMAL_UNIT_PER_POUND_FAHRENHEIT)


def ThermochemicalBritishThermalUnitPerPoundFahrenheit(
    value: Numeric,
) -> SpecificHeatCapacity:
    """Construct a SpecificHeatCapacity in thermochemical Btu per lb per °F.

    Parameters
    ----------
    value : Numeric
        Magnitude in thermochemical British thermal units per pound Fahrenheit.

    Returns
    -------
    SpecificHeatCapacity
        Specific heat capacity in thermochemical Btu per lb per °F.

    """
    return SpecificHeatCapacity.of(
        value,
        THERMOCHEMICAL_BRITISH_THERMAL_UNIT_PER_POUND_FAHRENHEIT,
    )


SPECIFIC_HEAT_CAPACITY_UNITS: UnitTable[SpecificHeatCapacity] = unit_table(
    "SPECIFIC_HEAT_CAPACITY_UNITS",
    {
        JOULE_PER_KILOGRAM_KELVIN: JoulePerKilogramKelvin,
        KILOJOULE_PER_KILOGRAM_KELVIN: KilojoulePerKilogramKelvin,
        THERMOCHEMICAL_CALORIE_PER_GRAM_KELVIN: ThermochemicalCaloriePerGramKelvin,
        BRITISH_THERMAL_UNIT_PER_POUND_FAHRENHEIT: (
            BritishThermalUnitPerPoundFahrenheit
        ),
        THERMOCHEMICAL_BRITISH_THERMAL_UNIT_PER_POUND_FAHRENHEIT: (
            ThermochemicalBritishThermalUnitPerPoundFahrenheit
        ),
    },
)

SPECIFIC_HEAT_CAPACITY_LADDERS: tuple[tuple[UnitDef, ...], ...] = (
    (
        JOULE_PER_KILOGRAM_KELVIN,
        KILOJOULE_PER_KILOGRAM_KELVIN,
    ),
)
"""The units `auto_scale` moves a specific heat capacity along, smallest first."""

__all__ = [
    "BRITISH_THERMAL_UNIT_PER_POUND_FAHRENHEIT",
    "JOULE_PER_KILOGRAM_KELVIN",
    "KILOJOULE_PER_KILOGRAM_KELVIN",
    "SPECIFIC_HEAT_CAPACITY_LADDERS",
    "SPECIFIC_HEAT_CAPACITY_UNITS",
    "THERMOCHEMICAL_BRITISH_THERMAL_UNIT_PER_POUND_FAHRENHEIT",
    "THERMOCHEMICAL_CALORIE_PER_GRAM_KELVIN",
    "BritishThermalUnitPerPoundFahrenheit",
    "JoulePerKilogramKelvin",
    "KilojoulePerKilogramKelvin",
    "ThermochemicalBritishThermalUnitPerPoundFahrenheit",
    "ThermochemicalCaloriePerGramKelvin",
]
