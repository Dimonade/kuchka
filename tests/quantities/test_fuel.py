"""Fuel consumption and fuel economy."""

from __future__ import annotations

from fractions import Fraction

import pytest

from kuchka import Area
from kuchka import FuelConsumption
from kuchka import FuelEconomy
from kuchka import Length
from kuchka import ReciprocalArea
from kuchka import SquareMetre
from kuchka import Volume
from kuchka import parse
from kuchka.errors import DivisionByZeroError
from kuchka.errors import IncompatibleDimensionError
from kuchka.errors import UnknownUnitError
from kuchka.units import length
from kuchka.units.geometry import fuel
from kuchka.units.geometry import volume


def test_a_volume_over_a_distance_reads_as_a_consumption() -> None:
    area = volume.Litre(33) / length.Kilometre(600)
    assert type(area) is Area
    assert area.to_fuel_consumption() == fuel.LitrePerHundredKilometres(5.5)
    assert area.to_fuel_consumption().to_area() == area


def test_a_distance_over_a_volume_reads_as_an_economy() -> None:
    ratio = length.Kilometre(630) / volume.Litre(42)
    assert type(ratio) is ReciprocalArea
    assert ratio.to_fuel_economy() == fuel.KilometrePerLitre(15)
    assert ratio.to_fuel_economy().to_reciprocal_area() == ratio


def test_a_consumption_and_an_economy_are_reciprocals() -> None:
    consumption = fuel.LitrePerHundredKilometres(8)
    economy = fuel.KilometrePerLitre(12.5)
    assert consumption.to_fuel_economy() == economy
    assert economy.to_fuel_consumption() == consumption
    assert 1 / consumption == economy
    assert 1 / economy == consumption
    assert consumption * economy == 1


def test_trip_arithmetic_in_either_order() -> None:
    consumption = fuel.LitrePerHundredKilometres(6.5)
    economy = fuel.KilometrePerLitre(20)
    distance = length.Kilometre(320)
    burnt = volume.Litre(20.8)
    assert consumption * distance == burnt
    assert distance * consumption == burnt
    assert burnt / consumption == distance
    assert economy * volume.Litre(16) == distance
    assert volume.Litre(16) * economy == distance
    assert distance / economy == volume.Litre(16)
    assert isinstance(consumption * distance, Volume)
    assert isinstance(economy * burnt, Length)


def test_miles_per_gallon_is_exact() -> None:
    litre_per_metre = Fraction("3.785411784") / Fraction("1609.344") / 32
    us = fuel.MilePerUSGallon(32).to_fuel_consumption()
    assert us.value_in(fuel.LITRE_PER_KILOMETRE) == litre_per_metre * 1000
    assert fuel.MilePerImperialGallon(32) < fuel.MilePerUSGallon(32)


def test_a_consumption_is_not_an_area() -> None:
    with pytest.raises(IncompatibleDimensionError):
        _ = fuel.LitrePerHundredKilometres(8) + SquareMetre(1)  # type: ignore[operator]  # ty: ignore[unsupported-operator]


@pytest.mark.parametrize("quantity_type", [FuelConsumption, FuelEconomy])
def test_a_bare_mpg_is_refused(quantity_type: type[FuelEconomy]) -> None:
    with pytest.raises(UnknownUnitError):
        parse("36 mpg", quantity_type)


def test_a_zero_has_no_reciprocal() -> None:
    with pytest.raises(DivisionByZeroError):
        fuel.LitrePerHundredKilometres(0).to_fuel_economy()
    with pytest.raises(DivisionByZeroError):
        _ = 1 / fuel.KilometrePerLitre(0)
