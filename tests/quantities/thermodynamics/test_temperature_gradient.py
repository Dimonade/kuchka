"""TemperatureGradient: its units and Fourier's law with thermal conductivity.

The generic contracts (arithmetic, conversion, formatting, spellings) run for every
unit of the table; this module covers what is specific to a temperature gradient.
"""

from __future__ import annotations

from decimal import Decimal
from fractions import Fraction

import pytest

from kuchka import HeatFlux
from kuchka import TemperatureDelta
from kuchka import TemperatureGradient
from kuchka import ThermalConductivity
from kuchka import parse
from kuchka.internal import symbols
from kuchka.units import length
from kuchka.units import thermal
from kuchka.units.thermodynamics import heat_flux
from kuchka.units.thermodynamics import temperature_gradient as tg
from kuchka.units.thermodynamics import thermal_conductivity as tc


def test_a_conductivity_times_a_gradient_is_a_heat_flux() -> None:
    flux = tc.WattPerMetreKelvin(2) * tg.KelvinPerMetre(30)
    assert type(flux) is HeatFlux
    assert flux == heat_flux.WattPerSquareMetre(60)
    assert tg.KelvinPerMetre(30) * tc.WattPerMetreKelvin(2) == flux


def test_a_heat_flux_over_a_conductivity_is_a_gradient() -> None:
    gradient = heat_flux.WattPerSquareMetre(60) / tc.WattPerMetreKelvin(2)
    assert type(gradient) is TemperatureGradient
    assert gradient == tg.KelvinPerMetre(30)


def test_a_heat_flux_over_a_gradient_is_a_conductivity() -> None:
    conductivity = heat_flux.WattPerSquareMetre(60) / tg.KelvinPerMetre(30)
    assert type(conductivity) is ThermalConductivity
    assert conductivity == tc.WattPerMetreKelvin(2)


def test_a_temperature_difference_over_a_length_is_a_gradient() -> None:
    gradient = thermal.DeltaKelvin(60) / length.Metre(2)
    assert type(gradient) is TemperatureGradient
    assert gradient == tg.KelvinPerMetre(30)


def test_a_gradient_times_a_length_is_a_temperature_difference() -> None:
    drop = tg.CelsiusPerKilometre(30) * length.Kilometre(3)
    assert type(drop) is TemperatureDelta
    assert drop == thermal.DeltaCelsius(90)


def test_a_falling_temperature_is_a_negative_gradient() -> None:
    gradient = (thermal.Celsius(20) - thermal.Celsius(80)) / length.Metre(3)
    assert gradient == tg.CelsiusPerMetre(-20)


def test_a_gradient_in_celsius_equals_the_same_gradient_in_kelvin() -> None:
    assert tg.CelsiusPerKilometre(30) == tg.KelvinPerKilometre(30)
    assert tg.CelsiusPerMetre(5) == tg.KelvinPerMetre(5)
    assert tg.CelsiusPerCentimetre(5) == tg.KelvinPerCentimetre(5)
    assert tg.CelsiusPerMillimetre(5) == tg.KelvinPerMillimetre(5)


@pytest.mark.parametrize(
    ("unit", "kelvin_per_metre"),
    [
        (tg.KelvinPerMillimetre, 1000),
        (tg.KelvinPerCentimetre, 100),
        (tg.KelvinPerKilometre, Fraction(1, 1000)),
        (tg.FahrenheitPerFoot, Fraction(5, 9) / Fraction(3048, 10000)),
        (tg.FahrenheitPerInch, Fraction(5, 9) / Fraction(254, 10000)),
        (tg.FahrenheitPerHundredFeet, Fraction(5, 9) / Fraction(304800, 10000)),
        (tg.FahrenheitPerThousandFeet, Fraction(5, 9) / Fraction(3048, 10)),
    ],
    ids=["K/mm", "K/cm", "K/km", "F/ft", "F/in", "F/100ft", "F/1000ft"],
)
def test_the_gradient_units_have_exact_scales(unit, kelvin_per_metre) -> None:
    assert unit(1) == tg.KelvinPerMetre(kelvin_per_metre)


def test_a_degree_fahrenheit_per_length_steps_with_the_length() -> None:
    assert tg.FahrenheitPerInch(1) == tg.FahrenheitPerFoot(12)
    assert tg.FahrenheitPerThousandFeet(100) == tg.FahrenheitPerHundredFeet(10)


def test_a_reading_is_not_a_difference_so_it_does_not_divide_by_a_length() -> None:
    with pytest.raises(TypeError):
        thermal.Celsius(20) / length.Metre(1)  # type: ignore[operator]


def test_the_table_lists_the_units_by_symbol() -> None:
    c, f = f"{symbols.DEGREE}C", f"{symbols.DEGREE}F"
    assert set(tg.TEMPERATURE_GRADIENT_UNITS) == {
        f"{scale}/{denominator}"
        for scale in ("K", c)
        for denominator in ("mm", "cm", "m", "km")
    } | {f"{f}/in", f"{f}/ft", f"{f}/100ft", f"{f}/1000ft"}


def test_text_resolves_through_the_table() -> None:
    assert parse("30 °C/km", TemperatureGradient) == tg.CelsiusPerKilometre(30)
    assert parse("30 degC/km", TemperatureGradient) == tg.KelvinPerKilometre(30)
    assert parse("1.5 °F/100 ft", TemperatureGradient) == (
        tg.FahrenheitPerHundredFeet(Decimal("1.5"))
    )
    assert parse("3.5 degrees F per 1000 feet", TemperatureGradient) == (
        tg.FahrenheitPerThousandFeet(Decimal("3.5"))
    )
