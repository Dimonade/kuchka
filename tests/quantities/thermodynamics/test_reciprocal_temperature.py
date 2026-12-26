"""ReciprocalTemperature: the inverse of a temperature difference."""

from __future__ import annotations

from fractions import Fraction

from kuchka import ReciprocalTemperature
from kuchka import parse
from kuchka.units import thermal
from kuchka.units.thermodynamics import reciprocal_temperature as rt


def test_the_reciprocal_of_a_temperature_delta_is_reciprocal_temperature() -> None:
    reciprocal = 1 / thermal.DeltaKelvin(5)
    assert type(reciprocal) is ReciprocalTemperature
    assert reciprocal == rt.PerKelvin(Fraction(1, 5))
    assert 1 / reciprocal == thermal.DeltaKelvin(5)
    assert reciprocal * thermal.DeltaKelvin(5) == 1


def test_reciprocal_temperature_can_be_built_from_a_thermal_expansion_formula() -> None:
    from kuchka.units import length

    coefficient = length.Metre(1) / (
        length.Metre(1) * thermal.DeltaKelvin(4)
    )
    assert type(coefficient) is ReciprocalTemperature
    assert coefficient == rt.PerKelvin(Fraction(1, 4))


def test_reciprocal_temperature_units_have_exact_scales() -> None:
    assert rt.PerCelsius(1) == rt.PerKelvin(1)
    assert rt.PerFahrenheit(1) == rt.PerKelvin(Fraction(9, 5))
    assert rt.PerRankine(1) == rt.PerKelvin(Fraction(9, 5))


def test_reciprocal_temperature_units_parse() -> None:
    assert parse("2 K^-1", ReciprocalTemperature) == rt.PerKelvin(2)
    assert parse("3 °F⁻¹", ReciprocalTemperature) == rt.PerFahrenheit(3)
