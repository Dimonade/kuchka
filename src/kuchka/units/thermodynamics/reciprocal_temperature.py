"""Reciprocal temperature unit constructors.

The units measure the inverse of a temperature difference, not the inverse of an
absolute temperature reading.
A degree Celsius has the same size as a kelvin; a Fahrenheit or Rankine degree is
exactly 5/9 K, so its reciprocal unit has a scale of 9/5 K⁻¹.
"""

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

PER_KELVIN = UnitDef(
    "per_kelvin",
    f"K{_INVERSE}",
    1,
    RECIPROCAL_TEMPERATURE,
    aliases=("1/K", "K-1", "K^-1", "K**-1"),
    words=("per kelvin", "inverse kelvin"),
)
PER_CELSIUS = UnitDef(
    "per_celsius",
    f"{_DEGREE}C{_INVERSE}",
    1,
    RECIPROCAL_TEMPERATURE,
    aliases=("1/°C", "1/degC", "°C-1", "°C^-1", "degC-1", "degC^-1"),
    words=("per degree celsius", "per degrees celsius", "inverse celsius"),
)
PER_FAHRENHEIT = UnitDef(
    "per_fahrenheit",
    f"{_DEGREE}F{_INVERSE}",
    Fraction(9, 5),
    RECIPROCAL_TEMPERATURE,
    aliases=("1/°F", "1/degF", "°F-1", "°F^-1", "degF-1", "degF^-1"),
    words=("per degree fahrenheit", "per degrees fahrenheit", "inverse fahrenheit"),
)
PER_RANKINE = UnitDef(
    "per_rankine",
    f"{_DEGREE}R{_INVERSE}",
    Fraction(9, 5),
    RECIPROCAL_TEMPERATURE,
    aliases=("1/°R", "1/degR", "°R-1", "°R^-1", "degR-1", "degR^-1"),
    words=("per degree rankine", "per degrees rankine", "inverse rankine"),
)

ReciprocalTemperature.canonical_unit = PER_KELVIN


def PerKelvin(value: Numeric) -> ReciprocalTemperature:
    """Construct an inverse temperature from reciprocal kelvins (K⁻¹)."""
    return ReciprocalTemperature.of(value, PER_KELVIN)


def PerCelsius(value: Numeric) -> ReciprocalTemperature:
    """Construct an inverse temperature from reciprocal degrees Celsius (°C⁻¹)."""
    return ReciprocalTemperature.of(value, PER_CELSIUS)


def PerFahrenheit(value: Numeric) -> ReciprocalTemperature:
    """Construct an inverse temperature from reciprocal degrees Fahrenheit (°F⁻¹)."""
    return ReciprocalTemperature.of(value, PER_FAHRENHEIT)


def PerRankine(value: Numeric) -> ReciprocalTemperature:
    """Construct an inverse temperature from reciprocal degrees Rankine (°R⁻¹)."""
    return ReciprocalTemperature.of(value, PER_RANKINE)


RECIPROCAL_TEMPERATURE_UNITS: Mapping[str, Callable[[Numeric], ReciprocalTemperature]] = (
    unit_table(
        "RECIPROCAL_TEMPERATURE_UNITS",
        {
            PER_KELVIN: PerKelvin,
            PER_CELSIUS: PerCelsius,
            PER_FAHRENHEIT: PerFahrenheit,
            PER_RANKINE: PerRankine,
        },
    )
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
