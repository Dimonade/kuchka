"""Heat capacity constructors: joules, kilojoules, calories, and Btu per degree.

    from kuchka import JoulePerKelvin
    from kuchka import KilojoulePerKelvin

    kettle = KilojoulePerKelvin(1.2)
    block = JoulePerKelvin(385)

`HeatCapacity` is the energy that changes a body's temperature by one degree,
`Energy / TemperatureDelta`.
Its canonical unit is the joule per kelvin (`J/K`), which is also the unit of `Entropy`.
The calorie and kilocalorie per kelvin are the thermochemical ones, as a calorimeter is
rated in.
The unqualified British thermal unit per Fahrenheit uses the International Table
definition; the thermochemical form is named explicitly.
A degree Celsius in the denominator is a difference, so `J/°C` is the same unit.

Examples
--------
A kettle with a heat capacity of 1.2 kJ/K, in joules per kelvin:

>>> KilojoulePerKelvin(1.2).to(JOULE_PER_KELVIN)
1200 J/K

The heat to warm it by 80 K is a heat capacity times a temperature difference:

>>> from kuchka import DeltaKelvin
>>> from kuchka.units import KILOJOULE
>>> (KilojoulePerKelvin(1.2) * DeltaKelvin(80)).to(KILOJOULE)
96 kJ

`HEAT_CAPACITY_UNITS` maps symbols such as ``"J/K"``, ``"kJ/K"``, and ``"J/degC"`` to
their constructors for boundary code that reads unit labels from external data.

"""

from __future__ import annotations

from typing import TYPE_CHECKING

from kuchka.dimensions import HEAT_CAPACITY
from kuchka.internal.unit_table import unit_table
from kuchka.quantities import HeatCapacity
from kuchka.quantities import UnitDef
from kuchka.units.mechanics.energy import BRITISH_THERMAL_UNIT
from kuchka.units.mechanics.energy import JOULE
from kuchka.units.mechanics.energy import KILOCALORIE
from kuchka.units.mechanics.energy import KILOJOULE
from kuchka.units.mechanics.energy import THERMOCHEMICAL_BRITISH_THERMAL_UNIT
from kuchka.units.mechanics.energy import THERMOCHEMICAL_CALORIE
from kuchka.units.thermal import DELTA_FAHRENHEIT

if TYPE_CHECKING:
    from kuchka.internal.unit_table import UnitTable
    from kuchka.numeric import Numeric

JOULE_PER_KELVIN = UnitDef(
    "joule_per_kelvin",
    "J/K",
    JOULE.scale,
    HEAT_CAPACITY,
    aliases=("J/°C", "J/degC", "J/C"),
)
KILOJOULE_PER_KELVIN = UnitDef(
    "kilojoule_per_kelvin",
    "kJ/K",
    KILOJOULE.scale,
    HEAT_CAPACITY,
    aliases=("kJ/°C", "kJ/degC", "kJ/C"),
)

HeatCapacity.canonical_unit = JOULE_PER_KELVIN

THERMOCHEMICAL_CALORIE_PER_KELVIN = UnitDef(
    "thermochemical_calorie_per_kelvin",
    "cal/K",
    THERMOCHEMICAL_CALORIE.scale,
    HEAT_CAPACITY,
    aliases=("cal/\u00b0C", "cal/degC", "cal/C"),
    words=("calorie per kelvin",),
)
KILOCALORIE_PER_KELVIN = UnitDef(
    "kilocalorie_per_kelvin",
    "kcal/K",
    KILOCALORIE.scale,
    HEAT_CAPACITY,
    aliases=("kcal/\u00b0C", "kcal/degC", "kcal/C"),
)


def JoulePerKelvin(value: Numeric) -> HeatCapacity:
    """Construct a HeatCapacity from a magnitude in joules per kelvin.

    Parameters
    ----------
    value : Numeric
        Magnitude in joules per kelvin.

    Returns
    -------
    HeatCapacity
        HeatCapacity represented in joules per kelvin.

    """
    return HeatCapacity.of(value, JOULE_PER_KELVIN)


def KilojoulePerKelvin(value: Numeric) -> HeatCapacity:
    """Construct a HeatCapacity from a magnitude in kilojoules per kelvin.

    Parameters
    ----------
    value : Numeric
        Magnitude in kilojoules per kelvin.

    Returns
    -------
    HeatCapacity
        HeatCapacity represented in kilojoules per kelvin.

    """
    return HeatCapacity.of(value, KILOJOULE_PER_KELVIN)


def ThermochemicalCaloriePerKelvin(value: Numeric) -> HeatCapacity:
    """Construct a HeatCapacity from a magnitude in thermochemical calories per kelvin.

    Parameters
    ----------
    value : Numeric
        Magnitude in thermochemical calories per kelvin.

    Returns
    -------
    HeatCapacity
        HeatCapacity represented in thermochemical calories per kelvin.

    """
    return HeatCapacity.of(value, THERMOCHEMICAL_CALORIE_PER_KELVIN)


def KilocaloriePerKelvin(value: Numeric) -> HeatCapacity:
    """Construct a HeatCapacity from a magnitude in kilocalories per kelvin.

    Parameters
    ----------
    value : Numeric
        Magnitude in kilocalories per kelvin.

    Returns
    -------
    HeatCapacity
        HeatCapacity represented in kilocalories per kelvin.

    """
    return HeatCapacity.of(value, KILOCALORIE_PER_KELVIN)


BRITISH_THERMAL_UNIT_PER_FAHRENHEIT = UnitDef(
    "british_thermal_unit_per_fahrenheit",
    "btu/°F",
    BRITISH_THERMAL_UNIT.scale / DELTA_FAHRENHEIT.scale,
    HEAT_CAPACITY,
    aliases=("btu/degF",),
)
THERMOCHEMICAL_BRITISH_THERMAL_UNIT_PER_FAHRENHEIT = UnitDef(
    "thermochemical_british_thermal_unit_per_fahrenheit",
    "btu th/°F",
    THERMOCHEMICAL_BRITISH_THERMAL_UNIT.scale / DELTA_FAHRENHEIT.scale,
    HEAT_CAPACITY,
    aliases=("btu th/degF", "btu thermochemical/°F"),
)


def BritishThermalUnitPerFahrenheit(value: Numeric) -> HeatCapacity:
    """Construct a HeatCapacity in International Table British thermal units per °F.

    Parameters
    ----------
    value : Numeric
        Magnitude in International Table British thermal units per Fahrenheit degree.

    Returns
    -------
    HeatCapacity
        Heat capacity represented in International Table British thermal units per °F.

    """
    return HeatCapacity.of(value, BRITISH_THERMAL_UNIT_PER_FAHRENHEIT)


def ThermochemicalBritishThermalUnitPerFahrenheit(value: Numeric) -> HeatCapacity:
    """Construct a HeatCapacity in thermochemical British thermal units per °F.

    Parameters
    ----------
    value : Numeric
        Magnitude in thermochemical British thermal units per Fahrenheit degree.

    Returns
    -------
    HeatCapacity
        Heat capacity represented in thermochemical British thermal units per °F.

    """
    return HeatCapacity.of(
        value,
        THERMOCHEMICAL_BRITISH_THERMAL_UNIT_PER_FAHRENHEIT,
    )


HEAT_CAPACITY_UNITS: UnitTable[HeatCapacity] = unit_table(
    "HEAT_CAPACITY_UNITS",
    {
        JOULE_PER_KELVIN: JoulePerKelvin,
        KILOJOULE_PER_KELVIN: KilojoulePerKelvin,
        THERMOCHEMICAL_CALORIE_PER_KELVIN: ThermochemicalCaloriePerKelvin,
        KILOCALORIE_PER_KELVIN: KilocaloriePerKelvin,
        BRITISH_THERMAL_UNIT_PER_FAHRENHEIT: BritishThermalUnitPerFahrenheit,
        THERMOCHEMICAL_BRITISH_THERMAL_UNIT_PER_FAHRENHEIT: (
            ThermochemicalBritishThermalUnitPerFahrenheit
        ),
    },
)

HEAT_CAPACITY_LADDERS: tuple[tuple[UnitDef, ...], ...] = (
    (
        JOULE_PER_KELVIN,
        KILOJOULE_PER_KELVIN,
    ),
    (
        THERMOCHEMICAL_CALORIE_PER_KELVIN,
        KILOCALORIE_PER_KELVIN,
    ),
)
"""The runs of units `auto_scale` moves a heat capacity along.

There is one run for each family of prefixed units, smallest first.
"""

__all__ = [
    "BRITISH_THERMAL_UNIT_PER_FAHRENHEIT",
    "HEAT_CAPACITY_LADDERS",
    "HEAT_CAPACITY_UNITS",
    "JOULE_PER_KELVIN",
    "KILOCALORIE_PER_KELVIN",
    "KILOJOULE_PER_KELVIN",
    "THERMOCHEMICAL_BRITISH_THERMAL_UNIT_PER_FAHRENHEIT",
    "THERMOCHEMICAL_CALORIE_PER_KELVIN",
    "BritishThermalUnitPerFahrenheit",
    "JoulePerKelvin",
    "KilocaloriePerKelvin",
    "KilojoulePerKelvin",
    "ThermochemicalBritishThermalUnitPerFahrenheit",
    "ThermochemicalCaloriePerKelvin",
]
