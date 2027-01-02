"""FuelConsumption and FuelEconomy constructors: L/100 km, km/L, and mpg.

`FuelConsumption` is fuel per distance, and `FuelEconomy` distance per fuel:

>>> from kuchka import KilometrePerLitre
>>> from kuchka import LitrePerHundredKilometres
>>> LitrePerHundredKilometres(8).to_fuel_economy()
12.5 km/L
>>> 1 / KilometrePerLitre(20)
5 L/100 km

A volume over a length is an `Area` until it is read as a consumption:

>>> from kuchka import Kilometre
>>> from kuchka import Litre
>>> (Litre(33) / Kilometre(600)).to_fuel_consumption()
5.5 L/100 km

Examples
--------
A log of one fill-up gives the economy, the consumption, and the range on a full tank:

>>> from kuchka.units import KILOMETRE
>>> economy = (Kilometre(630) / Litre(42)).to_fuel_economy()
>>> economy
15 km/L
>>> (economy * Litre(55)).to(KILOMETRE)
825 km

Notes
-----
`mpg` alone is refused, because the US and the imperial gallon differ by a fifth; write
`mpg (US)` or `mpg (imp)`.
A consumption of zero has no economy and raises `DivisionByZeroError`.
`FUEL_CONSUMPTION_UNITS` and `FUEL_ECONOMY_UNITS` map symbols to constructors.

"""

from __future__ import annotations

from decimal import Decimal
from fractions import Fraction
from typing import TYPE_CHECKING

from kuchka.dimensions import AREA
from kuchka.dimensions import RECIPROCAL_AREA
from kuchka.internal.unit_table import unit_table
from kuchka.quantities import FuelConsumption
from kuchka.quantities import FuelEconomy
from kuchka.quantities import UnitDef
from kuchka.units.geometry.volume import IMPERIAL_GALLON
from kuchka.units.geometry.volume import LITRE
from kuchka.units.geometry.volume import US_GALLON
from kuchka.units.length import KILOMETRE
from kuchka.units.length import METRE
from kuchka.units.length import MILE

if TYPE_CHECKING:
    from collections.abc import Callable
    from collections.abc import Mapping

    from kuchka.numeric import Numeric

CUBIC_METRE_PER_METRE = UnitDef(
    "cubic_metre_per_metre",
    "m³/m",
    Decimal(1),
    AREA,
)
LITRE_PER_HUNDRED_KILOMETRES = UnitDef(
    "litre_per_hundred_kilometres",
    "L/100 km",
    LITRE.scale / (100 * KILOMETRE.scale),
    AREA,
    aliases=("L/100km", "l/100 km", "l/100km"),
    words=("litres per 100 kilometres", "liters per 100 kilometers"),
)
LITRE_PER_KILOMETRE = UnitDef(
    "litre_per_kilometre",
    "L/km",
    LITRE.scale / KILOMETRE.scale,
    AREA,
    aliases=("l/km",),
    words=("litres per kilometre", "liters per kilometer"),
)
US_GALLON_PER_HUNDRED_MILES = UnitDef(
    "us_gallon_per_hundred_miles",
    "US gal/100 mi",
    US_GALLON.scale / (100 * MILE.scale),
    AREA,
    aliases=("gal/100 mi (US)",),
    words=("US gallons per 100 miles",),
)

FuelConsumption.canonical_unit = CUBIC_METRE_PER_METRE
FuelConsumption._result_unit = LITRE_PER_HUNDRED_KILOMETRES  # noqa: SLF001 -- and the unit its arithmetic results display in

METRE_PER_CUBIC_METRE = UnitDef(
    "metre_per_cubic_metre",
    "m/m³",
    Decimal(1),
    RECIPROCAL_AREA,
)
METRE_PER_LITRE = UnitDef(
    "metre_per_litre",
    "m/L",
    METRE.scale / LITRE.scale,
    RECIPROCAL_AREA,
    aliases=("m/l",),
    words=("metres per litre", "meters per liter"),
)
KILOMETRE_PER_LITRE = UnitDef(
    "kilometre_per_litre",
    "km/L",
    KILOMETRE.scale / LITRE.scale,
    RECIPROCAL_AREA,
    aliases=("km/l",),
    words=("kilometres per litre", "kilometers per liter"),
)
MILE_PER_US_GALLON = UnitDef(
    "mile_per_us_gallon",
    "mpg (US)",
    Fraction(MILE.scale) / Fraction(US_GALLON.scale),
    RECIPROCAL_AREA,
    aliases=("mi/US gal",),
    words=("miles per US gallon",),
)
MILE_PER_IMPERIAL_GALLON = UnitDef(
    "mile_per_imperial_gallon",
    "mpg (imp)",
    Fraction(MILE.scale) / Fraction(IMPERIAL_GALLON.scale),
    RECIPROCAL_AREA,
    aliases=("mi/imp gal",),
    words=("miles per imperial gallon",),
)

FuelEconomy.canonical_unit = METRE_PER_CUBIC_METRE
FuelEconomy._result_unit = KILOMETRE_PER_LITRE  # noqa: SLF001 -- and the unit its arithmetic results display in


def CubicMetrePerMetre(value: Numeric) -> FuelConsumption:
    """Construct a FuelConsumption from cubic metres per metre.

    Parameters
    ----------
    value : Numeric
        Magnitude in cubic metres per metre.

    Returns
    -------
    FuelConsumption
        FuelConsumption represented in cubic metres per metre.

    Examples
    --------
    The coherent unit, as a simulation that works in SI carries it: 80 nm² of fuel per
    metre travelled is a familiar car:

    >>> from kuchka.units import LITRE_PER_HUNDRED_KILOMETRES
    >>> CubicMetrePerMetre(8e-8).to(LITRE_PER_HUNDRED_KILOMETRES)
    8 L/100 km

    Over a 100 km leg, a simulated flow of 5 mm² of fuel per metre of track adds up to:

    >>> from kuchka import Kilometre
    >>> CubicMetrePerMetre(5e-6) * Kilometre(100)
    0.5 m³

    """
    return FuelConsumption.of(value, CUBIC_METRE_PER_METRE)


def LitrePerHundredKilometres(value: Numeric) -> FuelConsumption:
    """Construct a FuelConsumption from litres per 100 kilometres.

    Parameters
    ----------
    value : Numeric
        Magnitude in litres per 100 kilometres.

    Returns
    -------
    FuelConsumption
        FuelConsumption represented in litres per 100 kilometres.

    Examples
    --------
    A hatchback rated at 6.5 L/100 km burns on a 320 km trip:

    >>> from kuchka import Kilometre
    >>> from kuchka.units import LITRE
    >>> (LitrePerHundredKilometres(6.5) * Kilometre(320)).to(LITRE)
    20.8 L

    A 50 L tank at that rate reaches:

    >>> from kuchka import Litre
    >>> from kuchka.units import KILOMETRE
    >>> (Litre(52) / LitrePerHundredKilometres(6.5)).to(KILOMETRE)
    800 km

    """
    return FuelConsumption.of(value, LITRE_PER_HUNDRED_KILOMETRES)


def LitrePerKilometre(value: Numeric) -> FuelConsumption:
    """Construct a FuelConsumption from litres per kilometre.

    Parameters
    ----------
    value : Numeric
        Magnitude in litres per kilometre.

    Returns
    -------
    FuelConsumption
        FuelConsumption represented in litres per kilometre.

    Examples
    --------
    An airliner burning 3.5 L every kilometre uses on a 2000 km sector:

    >>> from kuchka import Kilometre
    >>> from kuchka.units import LITRE
    >>> (LitrePerKilometre(3.5) * Kilometre(2000)).to(LITRE)
    7000 L

    A fleet record of 90 L over 250 km is compared with the rating of the truck:

    >>> from kuchka import Kilometre
    >>> from kuchka import Litre
    >>> (Litre(90) / Kilometre(250)).to_fuel_consumption() < LitrePerKilometre(0.4)
    True

    """
    return FuelConsumption.of(value, LITRE_PER_KILOMETRE)


def USGallonPerHundredMiles(value: Numeric) -> FuelConsumption:
    """Construct a FuelConsumption from US gallons per 100 miles.

    Parameters
    ----------
    value : Numeric
        Magnitude in US gallons per 100 miles.

    Returns
    -------
    FuelConsumption
        FuelConsumption represented in US gallons per 100 miles.

    Examples
    --------
    The figure on a United States fuel economy label, for a pickup driven 250 miles:

    >>> from kuchka import Mile
    >>> from kuchka.units import US_GALLON
    >>> (USGallonPerHundredMiles(4) * Mile(250)).to(US_GALLON)
    10 US gal

    The label figure is the reciprocal of the miles per gallon a driver quotes:

    >>> from kuchka.units import MILE_PER_US_GALLON
    >>> USGallonPerHundredMiles(4).to_fuel_economy().to(MILE_PER_US_GALLON)
    25 mpg (US)

    """
    return FuelConsumption.of(value, US_GALLON_PER_HUNDRED_MILES)


def MetrePerCubicMetre(value: Numeric) -> FuelEconomy:
    """Construct a FuelEconomy from metres per cubic metre.

    Parameters
    ----------
    value : Numeric
        Magnitude in metres per cubic metre.

    Returns
    -------
    FuelEconomy
        FuelEconomy represented in metres per cubic metre.

    Examples
    --------
    The coherent unit: 15 million metres for each cubic metre of fuel is

    >>> from kuchka.units import KILOMETRE_PER_LITRE
    >>> MetrePerCubicMetre(15_000_000).to(KILOMETRE_PER_LITRE)
    15 km/L

    Adding no fuel gets nowhere, at any economy:

    >>> from kuchka import CubicMetre
    >>> MetrePerCubicMetre(15_000_000) * CubicMetre(0)
    0 m

    """
    return FuelEconomy.of(value, METRE_PER_CUBIC_METRE)


def MetrePerLitre(value: Numeric) -> FuelEconomy:
    """Construct a FuelEconomy from metres per litre.

    Parameters
    ----------
    value : Numeric
        Magnitude in metres per litre.

    Returns
    -------
    FuelEconomy
        FuelEconomy represented in metres per litre.

    Examples
    --------
    A mining haul truck that covers 260 m on a litre moves, on 500 L:

    >>> from kuchka import Litre
    >>> from kuchka.units import KILOMETRE
    >>> (MetrePerLitre(260) * Litre(500)).to(KILOMETRE)
    130 km

    The distance a survey drone covers on its fuel, divided by what it burnt, is an
    economy to compare with its 900 m per litre:

    >>> from kuchka import Kilometre
    >>> from kuchka import Litre
    >>> (Kilometre(27) / Litre(30)).to_fuel_economy() == MetrePerLitre(900)
    True

    """
    return FuelEconomy.of(value, METRE_PER_LITRE)


def KilometrePerLitre(value: Numeric) -> FuelEconomy:
    """Construct a FuelEconomy from kilometres per litre.

    Parameters
    ----------
    value : Numeric
        Magnitude in kilometres per litre.

    Returns
    -------
    FuelEconomy
        FuelEconomy represented in kilometres per litre.

    Examples
    --------
    A motorcycle that does 40 km/L has on a 12 L tank a range of:

    >>> from kuchka import Litre
    >>> from kuchka.units import KILOMETRE
    >>> (KilometrePerLitre(40) * Litre(12)).to(KILOMETRE)
    480 km

    The same figure as European papers write it:

    >>> KilometrePerLitre(40).to_fuel_consumption()
    2.5 L/100 km

    """
    return FuelEconomy.of(value, KILOMETRE_PER_LITRE)


def MilePerUSGallon(value: Numeric) -> FuelEconomy:
    """Construct a FuelEconomy from miles per US gallon.

    Parameters
    ----------
    value : Numeric
        Magnitude in miles per US gallon.

    Returns
    -------
    FuelEconomy
        FuelEconomy represented in miles per US gallon.

    Examples
    --------
    A sedan rated at 32 mpg covers on a 14 gallon tank:

    >>> from kuchka import UsGallon
    >>> from kuchka.units import MILE
    >>> (MilePerUSGallon(32) * UsGallon(14)).to(MILE)
    448 mi

    A trip of 240 miles at 30 mpg burns:

    >>> from kuchka import Mile
    >>> from kuchka.units import US_GALLON
    >>> (Mile(240) / MilePerUSGallon(30)).to(US_GALLON)
    8 US gal

    """
    return FuelEconomy.of(value, MILE_PER_US_GALLON)


def MilePerImperialGallon(value: Numeric) -> FuelEconomy:
    """Construct a FuelEconomy from miles per imperial gallon.

    Parameters
    ----------
    value : Numeric
        Magnitude in miles per imperial gallon.

    Returns
    -------
    FuelEconomy
        FuelEconomy represented in miles per imperial gallon.

    Examples
    --------
    A British brochure quotes 50 mpg, more fuel per mile than the same number in
    the United States:

    >>> MilePerImperialGallon(50) < MilePerUSGallon(50)
    True
    >>> MilePerImperialGallon(50).to_fuel_consumption().value_in(
    ...     LITRE_PER_HUNDRED_KILOMETRES
    ... ) < 6
    True

    A hire car does 45 mpg, and 315 miles of touring take:

    >>> from kuchka import Mile
    >>> from kuchka.units import IMPERIAL_GALLON
    >>> (Mile(315) / MilePerImperialGallon(45)).to(IMPERIAL_GALLON)
    7 imp gal

    """
    return FuelEconomy.of(value, MILE_PER_IMPERIAL_GALLON)


FUEL_CONSUMPTION_UNITS: Mapping[str, Callable[[Numeric], FuelConsumption]] = unit_table(
    "FUEL_CONSUMPTION_UNITS",
    {
        CUBIC_METRE_PER_METRE: CubicMetrePerMetre,
        LITRE_PER_HUNDRED_KILOMETRES: LitrePerHundredKilometres,
        LITRE_PER_KILOMETRE: LitrePerKilometre,
        US_GALLON_PER_HUNDRED_MILES: USGallonPerHundredMiles,
    },
)

FUEL_ECONOMY_UNITS: Mapping[str, Callable[[Numeric], FuelEconomy]] = unit_table(
    "FUEL_ECONOMY_UNITS",
    {
        METRE_PER_CUBIC_METRE: MetrePerCubicMetre,
        METRE_PER_LITRE: MetrePerLitre,
        KILOMETRE_PER_LITRE: KilometrePerLitre,
        MILE_PER_US_GALLON: MilePerUSGallon,
        MILE_PER_IMPERIAL_GALLON: MilePerImperialGallon,
    },
)

FUEL_ECONOMY_LADDERS: tuple[tuple[UnitDef, ...], ...] = (
    (METRE_PER_LITRE, KILOMETRE_PER_LITRE),
)
"""The units `auto_scale` moves a fuel economy along, smallest first."""

CUBIC_METER_PER_METER = CUBIC_METRE_PER_METRE
KILOMETER_PER_LITER = KILOMETRE_PER_LITRE
LITER_PER_HUNDRED_KILOMETERS = LITRE_PER_HUNDRED_KILOMETRES
LITER_PER_KILOMETER = LITRE_PER_KILOMETRE
METER_PER_CUBIC_METER = METRE_PER_CUBIC_METRE
METER_PER_LITER = METRE_PER_LITRE
CubicMeterPerMeter = CubicMetrePerMetre
KilometerPerLiter = KilometrePerLitre
LiterPerHundredKilometers = LitrePerHundredKilometres
LiterPerKilometer = LitrePerKilometre
MeterPerCubicMeter = MetrePerCubicMetre
MeterPerLiter = MetrePerLitre

__all__ = [
    "CUBIC_METER_PER_METER",
    "CUBIC_METRE_PER_METRE",
    "FUEL_CONSUMPTION_UNITS",
    "FUEL_ECONOMY_LADDERS",
    "FUEL_ECONOMY_UNITS",
    "KILOMETER_PER_LITER",
    "KILOMETRE_PER_LITRE",
    "LITER_PER_HUNDRED_KILOMETERS",
    "LITER_PER_KILOMETER",
    "LITRE_PER_HUNDRED_KILOMETRES",
    "LITRE_PER_KILOMETRE",
    "METER_PER_CUBIC_METER",
    "METER_PER_LITER",
    "METRE_PER_CUBIC_METRE",
    "METRE_PER_LITRE",
    "MILE_PER_IMPERIAL_GALLON",
    "MILE_PER_US_GALLON",
    "US_GALLON_PER_HUNDRED_MILES",
    "CubicMeterPerMeter",
    "CubicMetrePerMetre",
    "KilometerPerLiter",
    "KilometrePerLitre",
    "LiterPerHundredKilometers",
    "LiterPerKilometer",
    "LitrePerHundredKilometres",
    "LitrePerKilometre",
    "MeterPerCubicMeter",
    "MeterPerLiter",
    "MetrePerCubicMetre",
    "MetrePerLitre",
    "MilePerImperialGallon",
    "MilePerUSGallon",
    "USGallonPerHundredMiles",
]
