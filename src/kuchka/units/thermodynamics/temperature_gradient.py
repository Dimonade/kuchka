"""Temperature gradient constructors: kelvin, Celsius, and Fahrenheit per length.

`TemperatureGradient` is how fast a temperature changes with distance, and the kelvin
per metre (`K/m`) is its canonical unit.
The module provides kelvin and degrees Celsius per millimetre, centimetre, metre, and
kilometre, and degrees Fahrenheit per inch, foot, hundred feet, and thousand feet:

>>> from kuchka import CelsiusPerKilometre
>>> from kuchka import FahrenheitPerThousandFeet
>>> from kuchka import KelvinPerMetre
>>> insulation = KelvinPerMetre(200)
>>> geothermal = CelsiusPerKilometre(30)
>>> lapse_rate = FahrenheitPerThousandFeet(3.5)

The unit follows the length over which the temperature changes:

* per millimetre for melt pools and thin substrates, where gradients reach hundreds of
  kelvin;
* per centimetre for furnaces and crystal growth, at tens of kelvin;
* per metre for walls, insulation, and soil;
* per kilometre for the geothermal gradient of the crust and the lapse rate of the
  atmosphere, at a few kelvin to a few tens;
* per inch and per foot for building envelopes in Fahrenheit, and per hundred feet and
  per thousand feet for wells and flight levels.

Examples
--------
A layer of mineral wool of 0.1 m has 20 K between its faces.
A temperature difference over a length is a gradient, and Fourier's law makes the heat
flux the thermal conductivity times the gradient:

>>> from kuchka import DeltaKelvin
>>> from kuchka import Metre
>>> from kuchka import MilliwattPerMetreKelvin
>>> gradient = DeltaKelvin(20) / Metre(0.1)
>>> gradient
200 K/m
>>> MilliwattPerMetreKelvin(35) * gradient
7 W/m²

The law runs the other way as well.
Continental crust loses about 65 mW/m² through rock that conducts 2.5 W/(m·K), and the
temperature rises with depth by:

>>> from kuchka import MilliwattPerSquareMetre
>>> from kuchka import WattPerMetreKelvin
>>> from kuchka.units import KELVIN_PER_KILOMETRE
>>> (MilliwattPerSquareMetre(65) / WattPerMetreKelvin(2.5)).to(KELVIN_PER_KILOMETRE)
26 K/km

A gradient times a length is a temperature difference, and a temperature plus that
difference is a temperature again.
At 26 K/km, a borehole of 3 km that starts at 10 °C ends at:

>>> from kuchka import Celsius
>>> from kuchka import Kilometre
>>> Celsius(10) + KelvinPerKilometre(26) * Kilometre(3)
88 °C

Gradients in different units add, and the sum displays in the unit of the first:

>>> CelsiusPerKilometre(1) + KelvinPerMetre(1)
1001 °C/km

An absolute temperature has no gradient of its own, so it refuses to divide by a
length, and the gradient of a temperature profile is that of a temperature difference:

>>> Celsius(80) / Metre(1)  # doctest: +ELLIPSIS
Traceback (most recent call last):
...
TypeError: ...

Notes
-----
Heat flows from hot to cold, against the gradient, and a quantity keeps no direction.
The gradient and the heat flux are magnitudes, and Fourier's law reads
``q = k * |∇T|`` with the thermal conductivity ``k``.
A temperature that falls with distance has a negative gradient, and the direction of
the flux stays with the caller.

A gradient is the rate of a temperature change, so a degree Celsius per metre is
exactly a kelvin per metre, and a degree Fahrenheit per foot is exactly 5/9 of one per
0.3048 m.
Every scale is exact.
`TEMPERATURE_GRADIENT_UNITS` maps each symbol to its constructor, for boundary code
that reads a unit as a string from outside the application.
It accepts symbols such as ``"K/m"``, ``"°C/km"``, and ``"°F/100ft"``.

References
----------
BIPM, The International System of Units (SI Brochure), on the kelvin, the degree
Celsius, and temperature intervals:
https://www.bipm.org/en/publications/si-brochure

See Also
--------
~kuchka.quantities.TemperatureDelta
    A gradient times a length is a temperature difference.
~kuchka.quantities.ThermalConductivity
    A conductivity times a gradient is a heat flux.
~kuchka.quantities.HeatFlux
    A heat flux over a conductivity is a gradient.
~kuchka.quantities.HeatingRate
    The change of a temperature with time, where a gradient is its change with
    distance.

"""

from __future__ import annotations

from fractions import Fraction
from typing import TYPE_CHECKING

from kuchka.dimensions import TEMPERATURE_GRADIENT
from kuchka.internal import symbols
from kuchka.internal.unit_table import unit_table
from kuchka.quantities import TemperatureGradient
from kuchka.quantities import UnitDef
from kuchka.units.length import CENTIMETRE
from kuchka.units.length import FOOT
from kuchka.units.length import INCH
from kuchka.units.length import KILOMETRE
from kuchka.units.length import METRE
from kuchka.units.length import MILLIMETRE

if TYPE_CHECKING:
    from collections.abc import Callable
    from collections.abc import Mapping

    from kuchka.numeric import Numeric

_DEGREE_C = f"{symbols.DEGREE}C"
_DEGREE_F = f"{symbols.DEGREE}F"

_KELVIN_WORDS = ("kelvin", "kelvins")
_CELSIUS_WORDS = ("degrees c", "degrees celsius", "degree celsius", "celsius")
_FAHRENHEIT_WORDS = (
    "degrees f",
    "degrees fahrenheit",
    "degree fahrenheit",
    "fahrenheit",
)


def _spoken(
    numerators: tuple[str, ...], denominators: tuple[str, ...]
) -> tuple[str, ...]:
    """Return the spoken forms "<numerator> per <denominator>" of a unit."""
    return tuple(f"{n} per {d}" for n in numerators for d in denominators)


def _inverse(numerators: tuple[str, ...], length: str) -> tuple[str, ...]:
    """Return the written forms "<numerator>/<length>" and its negative powers."""
    return tuple(
        form
        for n in numerators
        for form in (f"{n}/{length}", f"{n} {length}-1", f"{n}·{length}-1")
    )


KELVIN_PER_MILLIMETRE = UnitDef(
    "kelvin_per_millimetre",
    "K/mm",
    1 / MILLIMETRE.scale,
    TEMPERATURE_GRADIENT,
    aliases=_inverse(("K",), "mm")[1:],
    words=_spoken(_KELVIN_WORDS, ("millimetre", "millimeter")),
)
KELVIN_PER_MILLIMETER = KELVIN_PER_MILLIMETRE
KELVIN_PER_CENTIMETRE = UnitDef(
    "kelvin_per_centimetre",
    "K/cm",
    1 / CENTIMETRE.scale,
    TEMPERATURE_GRADIENT,
    aliases=_inverse(("K",), "cm")[1:],
    words=_spoken(_KELVIN_WORDS, ("centimetre", "centimeter")),
)
KELVIN_PER_CENTIMETER = KELVIN_PER_CENTIMETRE
KELVIN_PER_METRE = UnitDef(
    "kelvin_per_metre",
    "K/m",
    1 / METRE.scale,
    TEMPERATURE_GRADIENT,
    aliases=_inverse(("K",), "m")[1:],
    words=_spoken(_KELVIN_WORDS, ("metre", "meter")),
)
KELVIN_PER_METER = KELVIN_PER_METRE
KELVIN_PER_KILOMETRE = UnitDef(
    "kelvin_per_kilometre",
    "K/km",
    1 / KILOMETRE.scale,
    TEMPERATURE_GRADIENT,
    aliases=_inverse(("K",), "km")[1:],
    words=_spoken(_KELVIN_WORDS, ("kilometre", "kilometer")),
)
KELVIN_PER_KILOMETER = KELVIN_PER_KILOMETRE
CELSIUS_PER_MILLIMETRE = UnitDef(
    "celsius_per_millimetre",
    f"{_DEGREE_C}/mm",
    1 / MILLIMETRE.scale,
    TEMPERATURE_GRADIENT,
    aliases=_inverse((_DEGREE_C, "C", "degC"), "mm")[1:],
    words=_spoken(_CELSIUS_WORDS, ("millimetre", "millimeter")),
)
CELSIUS_PER_MILLIMETER = CELSIUS_PER_MILLIMETRE
CELSIUS_PER_CENTIMETRE = UnitDef(
    "celsius_per_centimetre",
    f"{_DEGREE_C}/cm",
    1 / CENTIMETRE.scale,
    TEMPERATURE_GRADIENT,
    aliases=_inverse((_DEGREE_C, "C", "degC"), "cm")[1:],
    words=_spoken(_CELSIUS_WORDS, ("centimetre", "centimeter")),
)
CELSIUS_PER_CENTIMETER = CELSIUS_PER_CENTIMETRE
CELSIUS_PER_METRE = UnitDef(
    "celsius_per_metre",
    f"{_DEGREE_C}/m",
    1 / METRE.scale,
    TEMPERATURE_GRADIENT,
    aliases=_inverse((_DEGREE_C, "C", "degC"), "m")[1:],
    words=_spoken(_CELSIUS_WORDS, ("metre", "meter")),
)
CELSIUS_PER_METER = CELSIUS_PER_METRE
CELSIUS_PER_KILOMETRE = UnitDef(
    "celsius_per_kilometre",
    f"{_DEGREE_C}/km",
    1 / KILOMETRE.scale,
    TEMPERATURE_GRADIENT,
    aliases=_inverse((_DEGREE_C, "C", "degC"), "km")[1:],
    words=_spoken(_CELSIUS_WORDS, ("kilometre", "kilometer")),
)
CELSIUS_PER_KILOMETER = CELSIUS_PER_KILOMETRE
FAHRENHEIT_PER_INCH = UnitDef(
    "fahrenheit_per_inch",
    f"{_DEGREE_F}/in",
    Fraction(5, 9) / INCH.scale,
    TEMPERATURE_GRADIENT,
    aliases=_inverse((_DEGREE_F, "F", "degF"), "in")[1:],
    words=_spoken(_FAHRENHEIT_WORDS, ("inch", "inches")),
)
FAHRENHEIT_PER_FOOT = UnitDef(
    "fahrenheit_per_foot",
    f"{_DEGREE_F}/ft",
    Fraction(5, 9) / FOOT.scale,
    TEMPERATURE_GRADIENT,
    aliases=_inverse((_DEGREE_F, "F", "degF"), "ft")[1:],
    words=_spoken(_FAHRENHEIT_WORDS, ("foot", "feet")),
)
FAHRENHEIT_PER_HUNDRED_FEET = UnitDef(
    "fahrenheit_per_hundred_feet",
    f"{_DEGREE_F}/100ft",
    Fraction(5, 9) / (100 * FOOT.scale),
    TEMPERATURE_GRADIENT,
    aliases=(
        *_inverse((_DEGREE_F, "F", "degF"), "100ft")[1:],
        *_inverse((_DEGREE_F, "F", "degF"), "100 ft"),
    ),
    words=_spoken(_FAHRENHEIT_WORDS, ("100 feet", "100 ft", "hundred feet")),
)
FAHRENHEIT_PER_THOUSAND_FEET = UnitDef(
    "fahrenheit_per_thousand_feet",
    f"{_DEGREE_F}/1000ft",
    Fraction(5, 9) / (1000 * FOOT.scale),
    TEMPERATURE_GRADIENT,
    aliases=(
        *_inverse((_DEGREE_F, "F", "degF"), "1000ft")[1:],
        *_inverse((_DEGREE_F, "F", "degF"), "1000 ft"),
    ),
    words=_spoken(_FAHRENHEIT_WORDS, ("1000 feet", "1000 ft", "thousand feet")),
)

TemperatureGradient.canonical_unit = KELVIN_PER_METRE


def KelvinPerMillimetre(value: Numeric) -> TemperatureGradient:
    """Construct a TemperatureGradient from a magnitude in kelvin per millimetre.

    Parameters
    ----------
    value : Numeric
        Temperature gradient magnitude in kelvin per millimetre.

    Returns
    -------
    TemperatureGradient
        TemperatureGradient represented in kelvin per millimetre.

    Examples
    --------
    Beside the melt pool of a laser weld, the temperature falls by hundreds of kelvin in
    a millimetre:

    >>> melt_pool_edge = KelvinPerMillimetre(300)
    >>> melt_pool_edge
    300 K/mm

    Across a heat-affected zone of 0.2 mm, that is a difference of:

    >>> from kuchka import Millimetre
    >>> melt_pool_edge * Millimetre(0.2)
    60 ΔK

    """
    return TemperatureGradient.of(value, KELVIN_PER_MILLIMETRE)


KelvinPerMillimeter = KelvinPerMillimetre


def KelvinPerCentimetre(value: Numeric) -> TemperatureGradient:
    """Construct a TemperatureGradient from a magnitude in kelvin per centimetre.

    Parameters
    ----------
    value : Numeric
        Temperature gradient magnitude in kelvin per centimetre.

    Returns
    -------
    TemperatureGradient
        TemperatureGradient represented in kelvin per centimetre.

    Examples
    --------
    A silicon crystal pulled from a melt cools along its axis at about 30 K/cm near
    the interface, and a furnace is tuned to hold that gradient:

    >>> axial = KelvinPerCentimetre(30)
    >>> axial
    30 K/cm

    Over a hot zone of 5 cm, the crystal cools by:

    >>> from kuchka import Centimetre
    >>> axial * Centimetre(5)
    150 ΔK

    In kelvin per metre, that is a hundred times the number:

    >>> from kuchka.units import KELVIN_PER_METRE
    >>> axial.to(KELVIN_PER_METRE)
    3000 K/m

    """
    return TemperatureGradient.of(value, KELVIN_PER_CENTIMETRE)


KelvinPerCentimeter = KelvinPerCentimetre


def KelvinPerMetre(value: Numeric) -> TemperatureGradient:
    """Construct a TemperatureGradient from a magnitude in kelvin per metre.

    Parameters
    ----------
    value : Numeric
        Temperature gradient magnitude in kelvin per metre.

    Returns
    -------
    TemperatureGradient
        TemperatureGradient represented in kelvin per metre.

    Examples
    --------
    A layer of mineral wool of 0.1 m with 20 K between its faces has a gradient of
    200 K/m:

    >>> from kuchka import DeltaKelvin
    >>> from kuchka import Metre
    >>> wool = DeltaKelvin(20) / Metre(0.1)
    >>> wool == KelvinPerMetre(200)
    True

    The heat flux through it is the thermal conductivity times the gradient, which is
    Fourier's law in magnitudes:

    >>> from kuchka import WattPerMetreKelvin
    >>> WattPerMetreKelvin(2) * KelvinPerMetre(30)
    60 W/m²

    Halfway through the layer, the temperature has fallen by:

    >>> wool * Metre(0.05)
    10 ΔK

    """
    return TemperatureGradient.of(value, KELVIN_PER_METRE)


KelvinPerMeter = KelvinPerMetre


def KelvinPerKilometre(value: Numeric) -> TemperatureGradient:
    """Construct a TemperatureGradient from a magnitude in kelvin per kilometre.

    Parameters
    ----------
    value : Numeric
        Temperature gradient magnitude in kelvin per kilometre.

    Returns
    -------
    TemperatureGradient
        TemperatureGradient represented in kelvin per kilometre.

    Examples
    --------
    The standard atmosphere cools by 6.5 K for each kilometre of altitude up to 11 km,
    from 15 °C at sea level to -56.5 °C:

    >>> from kuchka import Celsius
    >>> from kuchka import Kilometre
    >>> lapse_rate = KelvinPerKilometre(6.5)
    >>> (Celsius(15) - Celsius(-56.5)) / Kilometre(11) == lapse_rate
    True

    At 3 km, the standard temperature is:

    >>> Celsius(15) - lapse_rate * Kilometre(3)
    -4.5 °C

    """
    return TemperatureGradient.of(value, KELVIN_PER_KILOMETRE)


KelvinPerKilometer = KelvinPerKilometre


def CelsiusPerMillimetre(value: Numeric) -> TemperatureGradient:
    """Construct a TemperatureGradient from a magnitude in degrees Celsius per mm.

    Parameters
    ----------
    value : Numeric
        Temperature gradient magnitude in degrees Celsius per millimetre.

    Returns
    -------
    TemperatureGradient
        TemperatureGradient represented in degrees Celsius per millimetre.

    Examples
    --------
    A ceramic substrate of 2 mm with 60 °C between its faces has a gradient of
    30 °C/mm:

    >>> from kuchka import DeltaCelsius
    >>> from kuchka import Millimetre
    >>> substrate = DeltaCelsius(60) / Millimetre(2)
    >>> substrate == CelsiusPerMillimetre(30)
    True

    Alumina conducts 30 W/(m·K), so the substrate passes a heat flux of 900 kW/m², or
    90 W/cm², from a power chip to its heat sink:

    >>> from kuchka import WattPerMetreKelvin
    >>> from kuchka.units import KILOWATT_PER_SQUARE_METRE
    >>> (WattPerMetreKelvin(30) * substrate).to(KILOWATT_PER_SQUARE_METRE)
    900 kW/m²

    """
    return TemperatureGradient.of(value, CELSIUS_PER_MILLIMETRE)


CelsiusPerMillimeter = CelsiusPerMillimetre


def CelsiusPerCentimetre(value: Numeric) -> TemperatureGradient:
    """Construct a TemperatureGradient from a magnitude in degrees Celsius per cm.

    Parameters
    ----------
    value : Numeric
        Temperature gradient magnitude in degrees Celsius per centimetre.

    Returns
    -------
    TemperatureGradient
        TemperatureGradient represented in degrees Celsius per centimetre.

    Examples
    --------
    A stainless-steel reference bar in a conductivity meter shows 2 °C/cm along its
    length:

    >>> bar = CelsiusPerCentimetre(2)
    >>> bar
    2 °C/cm

    The bar conducts 16 W/(m·K), so it carries a heat flux of:

    >>> from kuchka import WattPerMetreKelvin
    >>> WattPerMetreKelvin(16) * bar
    3200 W/m²

    In degrees Celsius per metre, the reading is a hundred times the number:

    >>> from kuchka.units import CELSIUS_PER_METRE
    >>> bar.to(CELSIUS_PER_METRE)
    200 °C/m

    """
    return TemperatureGradient.of(value, CELSIUS_PER_CENTIMETRE)


CelsiusPerCentimeter = CelsiusPerCentimetre


def CelsiusPerMetre(value: Numeric) -> TemperatureGradient:
    """Construct a TemperatureGradient from a magnitude in degrees Celsius per metre.

    Parameters
    ----------
    value : Numeric
        Temperature gradient magnitude in degrees Celsius per metre.

    Returns
    -------
    TemperatureGradient
        TemperatureGradient represented in degrees Celsius per metre.

    Examples
    --------
    A concrete wall of 0.3 m is at 20 °C inside and -10 °C outside, which is a
    gradient of 100 °C/m:

    >>> from kuchka import Celsius
    >>> from kuchka import Metre
    >>> wall = (Celsius(20) - Celsius(-10)) / Metre(0.3)
    >>> wall == CelsiusPerMetre(100)
    True

    Concrete conducts 1.7 W/(m·K), so a wall of 10 m² loses:

    >>> from kuchka import SquareMetre
    >>> from kuchka import WattPerMetreKelvin
    >>> (WattPerMetreKelvin(1.7) * wall) * SquareMetre(10)
    1700 W

    A degree Celsius per metre is exactly a kelvin per metre:

    >>> from kuchka import KelvinPerMetre
    >>> CelsiusPerMetre(1) == KelvinPerMetre(1)
    True

    """
    return TemperatureGradient.of(value, CELSIUS_PER_METRE)


CelsiusPerMeter = CelsiusPerMetre


def CelsiusPerKilometre(value: Numeric) -> TemperatureGradient:
    """Construct a TemperatureGradient from a magnitude in degrees Celsius per km.

    Parameters
    ----------
    value : Numeric
        Temperature gradient magnitude in degrees Celsius per kilometre.

    Returns
    -------
    TemperatureGradient
        TemperatureGradient represented in degrees Celsius per kilometre.

    Examples
    --------
    The crust warms by 25 to 30 °C for each kilometre of depth, and a geothermal well
    that starts at 10 °C reaches 100 °C at 3 km:

    >>> from kuchka import Celsius
    >>> from kuchka import Kilometre
    >>> geothermal = CelsiusPerKilometre(30)
    >>> Celsius(10) + geothermal * Kilometre(3)
    100 °C

    The heat that rises through granite of 2.5 W/(m·K) at that gradient is:

    >>> from kuchka import WattPerMetreKelvin
    >>> from kuchka.units import MILLIWATT_PER_SQUARE_METRE
    >>> (WattPerMetreKelvin(2.5) * geothermal).to(MILLIWATT_PER_SQUARE_METRE)
    75 mW/m²

    A degree Celsius per kilometre is exactly a kelvin per kilometre:

    >>> from kuchka import KelvinPerKilometre
    >>> geothermal == KelvinPerKilometre(30)
    True

    """
    return TemperatureGradient.of(value, CELSIUS_PER_KILOMETRE)


CelsiusPerKilometer = CelsiusPerKilometre


def FahrenheitPerInch(value: Numeric) -> TemperatureGradient:
    """Construct a TemperatureGradient from a magnitude in degrees Fahrenheit per inch.

    Parameters
    ----------
    value : Numeric
        Temperature gradient magnitude in degrees Fahrenheit per inch.

    Returns
    -------
    TemperatureGradient
        TemperatureGradient represented in degrees Fahrenheit per inch.

    Examples
    --------
    A foam board of 2 in with 40 °F between its faces has a gradient of 20 °F/in:

    >>> board = FahrenheitPerInch(20)
    >>> board
    20 °F/in

    The gradient of a difference of 40 °F over 2 in is that:

    >>> from kuchka import DeltaFahrenheit
    >>> from kuchka import Inch
    >>> DeltaFahrenheit(40) / Inch(2) == board
    True

    A degree Fahrenheit per inch is twelve per foot:

    >>> from kuchka import FahrenheitPerFoot
    >>> FahrenheitPerInch(1) == FahrenheitPerFoot(12)
    True

    """
    return TemperatureGradient.of(value, FAHRENHEIT_PER_INCH)


def FahrenheitPerFoot(value: Numeric) -> TemperatureGradient:
    """Construct a TemperatureGradient from a magnitude in degrees Fahrenheit per foot.

    Parameters
    ----------
    value : Numeric
        Temperature gradient magnitude in degrees Fahrenheit per foot.

    Returns
    -------
    TemperatureGradient
        TemperatureGradient represented in degrees Fahrenheit per foot.

    Examples
    --------
    A masonry wall of 1 ft with 45 °F between its faces has a gradient of 45 °F/ft:

    >>> from kuchka import DeltaFahrenheit
    >>> from kuchka import Foot
    >>> wall = DeltaFahrenheit(45) / Foot(1)
    >>> wall == FahrenheitPerFoot(45)
    True

    In kelvin per metre, that is about 82:

    >>> from kuchka.units import KELVIN_PER_METRE
    >>> f"{wall.to(KELVIN_PER_METRE):.1f}"
    '82.0 K/m'

    """
    return TemperatureGradient.of(value, FAHRENHEIT_PER_FOOT)


def FahrenheitPerHundredFeet(value: Numeric) -> TemperatureGradient:
    """Construct a TemperatureGradient from a magnitude in degrees F per 100 ft.

    Parameters
    ----------
    value : Numeric
        Temperature gradient magnitude in degrees Fahrenheit per hundred feet.

    Returns
    -------
    TemperatureGradient
        TemperatureGradient represented in degrees Fahrenheit per hundred feet.

    Examples
    --------
    The crust warms by about 1.5 °F for each 100 ft of depth, and a well that starts at
    60 °F reaches 210 °F at 10 000 ft:

    >>> from kuchka import Fahrenheit
    >>> from kuchka import Foot
    >>> geothermal = FahrenheitPerHundredFeet(1.5)
    >>> Fahrenheit(60) + geothermal * Foot(10_000)
    210 °F

    In kelvin per kilometre, that is about 27:

    >>> from kuchka.units import KELVIN_PER_KILOMETRE
    >>> f"{geothermal.to(KELVIN_PER_KILOMETRE):.1f}"
    '27.3 K/km'

    """
    return TemperatureGradient.of(value, FAHRENHEIT_PER_HUNDRED_FEET)


def FahrenheitPerThousandFeet(value: Numeric) -> TemperatureGradient:
    """Construct a TemperatureGradient from a magnitude in degrees F per 1000 ft.

    Parameters
    ----------
    value : Numeric
        Temperature gradient magnitude in degrees Fahrenheit per thousand feet.

    Returns
    -------
    TemperatureGradient
        TemperatureGradient represented in degrees Fahrenheit per thousand feet.

    Examples
    --------
    Pilots reckon that the air cools by about 3.5 °F for each 1000 ft of altitude, and
    a day of 59 °F at the surface has at a flight level of 10 000 ft:

    >>> from kuchka import Fahrenheit
    >>> from kuchka import Foot
    >>> lapse_rate = FahrenheitPerThousandFeet(3.5)
    >>> Fahrenheit(59) - lapse_rate * Foot(10_000)
    24 °F

    The standard atmosphere of 6.5 K/km is the same lapse rate, with two decimals:

    >>> from kuchka import KelvinPerKilometre
    >>> f"{KelvinPerKilometre(6.5).to(FAHRENHEIT_PER_THOUSAND_FEET):.2f}"
    '3.57 °F/1000ft'

    """
    return TemperatureGradient.of(value, FAHRENHEIT_PER_THOUSAND_FEET)


TEMPERATURE_GRADIENT_UNITS: Mapping[str, Callable[[Numeric], TemperatureGradient]] = (
    unit_table(
        "TEMPERATURE_GRADIENT_UNITS",
        {
            KELVIN_PER_MILLIMETRE: KelvinPerMillimetre,
            KELVIN_PER_CENTIMETRE: KelvinPerCentimetre,
            KELVIN_PER_METRE: KelvinPerMetre,
            KELVIN_PER_KILOMETRE: KelvinPerKilometre,
            CELSIUS_PER_MILLIMETRE: CelsiusPerMillimetre,
            CELSIUS_PER_CENTIMETRE: CelsiusPerCentimetre,
            CELSIUS_PER_METRE: CelsiusPerMetre,
            CELSIUS_PER_KILOMETRE: CelsiusPerKilometre,
            FAHRENHEIT_PER_INCH: FahrenheitPerInch,
            FAHRENHEIT_PER_FOOT: FahrenheitPerFoot,
            FAHRENHEIT_PER_HUNDRED_FEET: FahrenheitPerHundredFeet,
            FAHRENHEIT_PER_THOUSAND_FEET: FahrenheitPerThousandFeet,
        },
    )
)

__all__ = [
    "CELSIUS_PER_CENTIMETER",
    "CELSIUS_PER_CENTIMETRE",
    "CELSIUS_PER_KILOMETER",
    "CELSIUS_PER_KILOMETRE",
    "CELSIUS_PER_METER",
    "CELSIUS_PER_METRE",
    "CELSIUS_PER_MILLIMETER",
    "CELSIUS_PER_MILLIMETRE",
    "FAHRENHEIT_PER_FOOT",
    "FAHRENHEIT_PER_HUNDRED_FEET",
    "FAHRENHEIT_PER_INCH",
    "FAHRENHEIT_PER_THOUSAND_FEET",
    "KELVIN_PER_CENTIMETER",
    "KELVIN_PER_CENTIMETRE",
    "KELVIN_PER_KILOMETER",
    "KELVIN_PER_KILOMETRE",
    "KELVIN_PER_METER",
    "KELVIN_PER_METRE",
    "KELVIN_PER_MILLIMETER",
    "KELVIN_PER_MILLIMETRE",
    "TEMPERATURE_GRADIENT_UNITS",
    "CelsiusPerCentimeter",
    "CelsiusPerCentimetre",
    "CelsiusPerKilometer",
    "CelsiusPerKilometre",
    "CelsiusPerMeter",
    "CelsiusPerMetre",
    "CelsiusPerMillimeter",
    "CelsiusPerMillimetre",
    "FahrenheitPerFoot",
    "FahrenheitPerHundredFeet",
    "FahrenheitPerInch",
    "FahrenheitPerThousandFeet",
    "KelvinPerCentimeter",
    "KelvinPerCentimetre",
    "KelvinPerKilometer",
    "KelvinPerKilometre",
    "KelvinPerMeter",
    "KelvinPerMetre",
    "KelvinPerMillimeter",
    "KelvinPerMillimetre",
]
