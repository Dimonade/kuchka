"""Reciprocal temperature constructors: inverse kelvin and equivalent scales.

`ReciprocalTemperature` has dimension T⁻¹ and canonical unit reciprocal kelvin (`K⁻¹`),
commonly read aloud as "per kelvin".
It is used for coefficients defined per temperature interval, including thermal
expansion coefficients, and the same unit occurs in reciprocal-absolute-temperature
coordinates used by Arrhenius models.

A Celsius degree is exactly one kelvin.
A Fahrenheit or Rankine degree is exactly 5/9 kelvin, so its reciprocal unit is
exactly 9/5 K⁻¹.

Examples
--------
A low-expansion alloy developed for stable telescope structures has a coefficient
of thermal expansion of -30 ppm/°C.
A rise of one degree therefore produces a negative thermal strain:

>>> from fractions import Fraction
>>> from kuchka import DeltaCelsius
>>> from kuchka import PerCelsius
>>> expansion = PerCelsius(Fraction(-30, 1_000_000))
>>> expansion * DeltaCelsius(1)
Fraction(-3, 100000)

An Arrhenius data set for silicon-carbide oxidation at 1250 K uses 1/T = 0.0008 K⁻¹
as its independent variable.
The reciprocal-temperature coordinate can be read directly from the data:

>>> from kuchka import PerKelvin
>>> from kuchka import ReciprocalTemperature
>>> from kuchka import parse
>>> parse("0.0008 K^-1", ReciprocalTemperature) == PerKelvin(Fraction(1, 1250))
True

Notes
-----
For a thermal expansion coefficient α, the relative length change is
`ΔL / L = α * ΔT`.
A negative coefficient describes contraction as temperature increases.

The reciprocal-temperature dimension also appears in Arrhenius models.
There, `1/T` uses an absolute thermodynamic temperature measured from absolute zero.
For example, Arrhenius models are used to describe semiconductor oxidation rates and
thermal tissue damage during radiofrequency ablation.

`Temperature` is an affine quantity, so it is deliberately not invertible by the
quantity operators.
`1 / TemperatureDelta` is supported; an inverse absolute-temperature coordinate
supplied as data can still be represented using `ReciprocalTemperature`.

`RECIPROCAL_TEMPERATURE_UNITS` maps the symbols and names of the four scale units
for parsing and boundary code.

References
----------
NASA, A New Alloy is Enabling Ultra-Stable Structures Needed for Exoplanet Discovery:
https://science.nasa.gov/science-research/science-enabling-technology/technology-highlights/a-new-alloy-is-enabling-ultra-stable-structures-needed-for-exoplanet-discovery/

V. Šimonka, Thermal Oxidation and Dopant Activation of Silicon Carbide, section 2.4.1:
https://www.iue.tuwien.ac.at/phd/simonka/Growth-Rates.html

Validation of Software for Patient-Specific Real-Time Simulation of Hepatic
Radiofrequency Ablation:
https://pmc.ncbi.nlm.nih.gov/articles/PMC9276838/

"""  # noqa: RUF002 -- Coefficients are using alpha, not code.

from __future__ import annotations

from fractions import Fraction
from typing import TYPE_CHECKING

from kuchka.dimensions import RECIPROCAL_TEMPERATURE
from kuchka.internal import symbols
from kuchka.internal.unit_table import unit_table
from kuchka.quantities import ReciprocalTemperature
from kuchka.quantities import UnitDef

if TYPE_CHECKING:
    from collections.abc import Callable
    from collections.abc import Mapping

    from kuchka.numeric import Numeric

_INVERSE = symbols.get_superscript(-1)
_DEGREE = symbols.DEGREE


def _inverse_words(scale: str) -> tuple[str, ...]:
    """Return spoken and conceptual names for an inverse temperature unit."""
    return (
        f"per {scale}",
        f"inverse {scale}",
        f"reciprocal {scale}",
        f"one over {scale}",
        f"{scale} to the minus one",
        f"{scale} to the power minus one",
    )


PER_KELVIN = UnitDef(
    "per_kelvin",
    f"K{_INVERSE}",
    1,
    RECIPROCAL_TEMPERATURE,
    aliases=("/K", "1/K", "K-1", "K^-1", "K**-1"),
    words=_inverse_words("kelvin"),
)
PER_CELSIUS = UnitDef(
    "per_celsius",
    f"{_DEGREE}C{_INVERSE}",
    1,
    RECIPROCAL_TEMPERATURE,
    aliases=(
        "/°C",
        "1/°C",
        "/degC",
        "1/degC",
        "°C-1",
        "°C^-1",
        "°C**-1",
        "degC-1",
        "degC^-1",
        "degC**-1",
    ),
    words=_inverse_words("degree celsius"),
)
PER_FAHRENHEIT = UnitDef(
    "per_fahrenheit",
    f"{_DEGREE}F{_INVERSE}",
    Fraction(9, 5),
    RECIPROCAL_TEMPERATURE,
    aliases=(
        "/°F",
        "1/°F",
        "/degF",
        "1/degF",
        "°F-1",
        "°F^-1",
        "°F**-1",
        "degF-1",
        "degF^-1",
        "degF**-1",
    ),
    words=_inverse_words("degree fahrenheit"),
)
PER_RANKINE = UnitDef(
    "per_rankine",
    f"{_DEGREE}R{_INVERSE}",
    Fraction(9, 5),
    RECIPROCAL_TEMPERATURE,
    aliases=(
        "/°R",
        "1/°R",
        "/degR",
        "1/degR",
        "°R-1",
        "°R^-1",
        "°R**-1",
        "degR-1",
        "degR^-1",
        "degR**-1",
    ),
    words=_inverse_words("degree rankine"),
)

ReciprocalTemperature.canonical_unit = PER_KELVIN


def PerKelvin(value: Numeric) -> ReciprocalTemperature:
    """Construct an inverse temperature from reciprocal kelvins (K⁻¹).

    Parameters
    ----------
    value : Numeric
        Magnitude in reciprocal kelvins.

    Returns
    -------
    ReciprocalTemperature
        Reciprocal temperature represented in reciprocal kelvins.

    Examples
    --------
    An aluminium structure with a representative expansion coefficient of
    23 ppm/K develops this thermal strain over a 100 K change:

    >>> from fractions import Fraction
    >>> from kuchka import DeltaKelvin
    >>> alpha = PerKelvin(Fraction(23, 1_000_000))
    >>> alpha * DeltaKelvin(100)
    Fraction(23, 10000)

    An Arrhenius fit for silicon-carbide oxidation at 1250 K uses the reciprocal
    temperature as its horizontal coordinate:

    >>> from fractions import Fraction
    >>> from kuchka import ReciprocalTemperature
    >>> from kuchka import parse
    >>> parse("0.0008 K^-1", ReciprocalTemperature) == PerKelvin(Fraction(1, 1250))
    True

    """
    return ReciprocalTemperature.of(value, PER_KELVIN)


def PerCelsius(value: Numeric) -> ReciprocalTemperature:
    """Construct an inverse temperature from reciprocal degrees Celsius (°C⁻¹).

    Parameters
    ----------
    value : Numeric
        Magnitude in reciprocal degrees Celsius.

    Returns
    -------
    ReciprocalTemperature
        Reciprocal temperature represented in reciprocal degrees Celsius.

    Examples
    --------
    A telescope support alloy with a negative expansion coefficient of -30 ppm/°C
    contracts when its temperature rises by one degree:

    >>> from fractions import Fraction
    >>> from kuchka import DeltaCelsius
    >>> alloy = PerCelsius(Fraction(-30, 1_000_000))
    >>> alloy * DeltaCelsius(1)
    Fraction(-3, 100000)

    An alloy with -30 ppm/°C paired with aluminium at +23 ppm/°C has a differential
    thermal strain of 530 ppm over a 10 °C excursion:

    >>> aluminum = PerCelsius(Fraction(23, 1_000_000))
    >>> differential = aluminum - alloy
    >>> differential * DeltaCelsius(10)
    Fraction(53, 100000)

    """
    return ReciprocalTemperature.of(value, PER_CELSIUS)


def PerFahrenheit(value: Numeric) -> ReciprocalTemperature:
    """Construct an inverse temperature from reciprocal degrees Fahrenheit (°F⁻¹).

    Parameters
    ----------
    value : Numeric
        Magnitude in reciprocal degrees Fahrenheit.

    Returns
    -------
    ReciprocalTemperature
        Reciprocal temperature represented in reciprocal degrees Fahrenheit.

    Examples
    --------
    Carbon steel with an expansion coefficient of 5.8 ppm/°F develops this
    relative expansion over a 100 °F temperature rise:

    >>> from fractions import Fraction
    >>> from kuchka import DeltaFahrenheit
    >>> alpha = PerFahrenheit(Fraction(58, 10_000_000))
    >>> alpha * DeltaFahrenheit(100)
    Fraction(29, 50000)

    A Fahrenheit degree is 5/9 K, so its reciprocal unit is 9/5 per kelvin:

    >>> from fractions import Fraction
    >>> from kuchka import PerKelvin
    >>> PerFahrenheit(1) == PerKelvin(Fraction(9, 5))
    True

    """
    return ReciprocalTemperature.of(value, PER_FAHRENHEIT)


def PerRankine(value: Numeric) -> ReciprocalTemperature:
    """Construct an inverse temperature from reciprocal degrees Rankine (°R⁻¹).

    Parameters
    ----------
    value : Numeric
        Magnitude in reciprocal degrees Rankine.

    Returns
    -------
    ReciprocalTemperature
        Reciprocal temperature represented in reciprocal degrees Rankine.

    Examples
    --------
    An ideal gas at 540 °R has an isobaric volume-expansion coefficient of 1/540 °R⁻¹.
    A 10 °R temperature rise produces this relative volume change:

    >>> from fractions import Fraction
    >>> from kuchka import DeltaRankine
    >>> expansion = PerRankine(Fraction(1, 540))
    >>> expansion * DeltaRankine(10)
    Fraction(1, 54)

    Rankine and Fahrenheit degrees have the same interval size, so their reciprocal
    units are equivalent:

    >>> from kuchka import PerFahrenheit
    >>> PerRankine(1) == PerFahrenheit(1)
    True

    """
    return ReciprocalTemperature.of(value, PER_RANKINE)


RECIPROCAL_TEMPERATURE_UNITS: Mapping[
    str, Callable[[Numeric], ReciprocalTemperature]
] = unit_table(
    "RECIPROCAL_TEMPERATURE_UNITS",
    {
        PER_KELVIN: PerKelvin,
        PER_CELSIUS: PerCelsius,
        PER_FAHRENHEIT: PerFahrenheit,
        PER_RANKINE: PerRankine,
    },
)

__all__ = [
    "PER_CELSIUS",
    "PER_FAHRENHEIT",
    "PER_KELVIN",
    "PER_RANKINE",
    "RECIPROCAL_TEMPERATURE_UNITS",
    "PerCelsius",
    "PerFahrenheit",
    "PerKelvin",
    "PerRankine",
]
