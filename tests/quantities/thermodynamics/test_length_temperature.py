"""LengthTemperature: an intermediate shared by equivalent formula groupings."""

from __future__ import annotations

from fractions import Fraction

from kuchka import LengthTemperature
from kuchka import ThermalConductivity
from kuchka import parse
from kuchka.units import length
from kuchka.units import thermal
from kuchka.units.geometry import area
from kuchka.units.mechanics import power
from kuchka.units.thermodynamics import length_temperature as lt
from kuchka.units.thermodynamics import temperature_gradient as tg
from kuchka.units.thermodynamics import thermal_conductivity as tc


def test_length_times_temperature_delta_is_length_temperature() -> None:
    product = length.Centimetre(1) * thermal.DeltaKelvin(3)
    assert type(product) is LengthTemperature
    assert product == lt.MetreKelvin(Fraction(3, 100))
    assert thermal.DeltaKelvin(3) * length.Centimetre(1) == product


def test_area_times_temperature_gradient_is_length_temperature() -> None:
    product = area.SquareMetre(2) * tg.KelvinPerMetre(3)
    assert type(product) is LengthTemperature
    assert product == lt.MetreKelvin(6)
    assert tg.KelvinPerMetre(3) * area.SquareMetre(2) == product


def test_power_over_thermal_conductivity_is_length_temperature() -> None:
    product = power.Watt(6) / tc.WattPerMetreKelvin(2)
    assert type(product) is LengthTemperature
    assert product == lt.MetreKelvin(3)


def test_thermal_conductivity_can_be_built_from_power_over_length_temperature() -> None:
    denominator = length.Centimetre(1) * thermal.DeltaKelvin(3)
    conductivity = power.Watt(5) / denominator
    assert type(conductivity) is ThermalConductivity
    assert conductivity == tc.WattPerMetreKelvin(Fraction(500, 3))


def test_length_temperature_divides_back_into_its_factors() -> None:
    product = length.Metre(2) * thermal.DeltaKelvin(3)
    assert product / length.Metre(2) == thermal.DeltaKelvin(3)
    assert product / thermal.DeltaKelvin(3) == length.Metre(2)
    assert product / area.SquareMetre(2) == tg.KelvinPerMetre(3)


def test_length_temperature_units_have_exact_scales() -> None:
    assert lt.CentimetreKelvin(100) == lt.MetreKelvin(1)
    assert lt.MillimetreKelvin(1000) == lt.MetreKelvin(1)


def test_length_temperature_units_parse() -> None:
    assert parse("3 cm·K", LengthTemperature) == lt.CentimetreKelvin(3)
