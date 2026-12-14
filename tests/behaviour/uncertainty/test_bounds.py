"""The bounds of an `Uncertain`: the value less and plus `k` standard uncertainties."""

from __future__ import annotations

from decimal import Decimal
from fractions import Fraction

import pytest
from hypothesis import given
from hypothesis import strategies as st

from kuchka import Ampere
from kuchka import Celsius
from kuchka import Decibel
from kuchka import Degree
from kuchka import DeltaCelsius
from kuchka import InvalidMeasurementError
from kuchka import Milliampere
from kuchka import Millivolt
from kuchka import Volt
from kuchka.uncertainty import plus_minus
from kuchka.units import thermal
from kuchka.units.temporal import time
from tests.support.stored import stored

NEGATIVE_FACTORS = (-1, -0.5, Decimal(-2), Fraction(-1, 3))


def test_the_bounds_default_to_one_standard_uncertainty() -> None:
    reading = plus_minus(Volt(5.00), Millivolt(10))

    assert reading.lower_bound() == Volt(4.99)
    assert reading.upper_bound() == Volt(5.01)


def test_the_coverage_factor_scales_the_distance() -> None:
    reading = plus_minus(Volt(5.00), Millivolt(10))

    assert reading.lower_bound(2) == Volt(4.98)
    assert reading.upper_bound(k=2) == Volt(5.02)
    assert reading.upper_bound(k=3) == Volt(5.03)


def test_a_coverage_factor_of_zero_is_the_value_itself() -> None:
    reading = plus_minus(Volt(5.00), Millivolt(10))

    assert reading.lower_bound(0) == reading.nominal
    assert reading.upper_bound(0) == reading.nominal


@pytest.mark.parametrize(
    "factor",
    [2.5, Decimal("2.5"), Fraction(5, 2)],
    ids=["float", "decimal", "fraction"],
)
def test_a_coverage_factor_is_read_by_the_digits_it_shows(factor: object) -> None:
    reading = plus_minus(Volt(5), Millivolt(10))

    assert reading.upper_bound(factor) == Volt(5.025)  # type: ignore[arg-type]


def test_the_bounds_are_exact() -> None:
    reading = plus_minus(Volt(1) / 3, Millivolt(1) / 7)

    assert reading.upper_bound() - reading.lower_bound() == Millivolt(2) / 7
    assert stored(reading.upper_bound()) == Fraction(1, 3) + Fraction(1, 7000)


def test_the_bounds_are_quantities_of_the_value_in_its_display_unit() -> None:
    reading = plus_minus(Millivolt(5000), Volt(0.01))

    assert reading.lower_bound().unit == Millivolt(1).unit
    assert reading.upper_bound().unit == Millivolt(1).unit


def test_the_bounds_of_the_ticket_current() -> None:
    reading = plus_minus(Ampere(0.5), Milliampere(2))

    assert reading.lower_bound() == Milliampere(498)
    assert reading.upper_bound() == Milliampere(502)


def test_the_bounds_of_a_point_are_points() -> None:
    reading = plus_minus(Celsius(20), DeltaCelsius(0.5))

    assert reading.lower_bound() == Celsius(19.5)
    assert reading.upper_bound() == Celsius(20.5)
    assert reading.lower_bound(2) == thermal.Kelvin(292.15)


def test_the_bounds_of_an_instant_are_instants() -> None:
    reading = plus_minus(time.Second(5).to_instant(), time.Millisecond(2))

    assert reading.upper_bound() == time.Millisecond(5002).to_instant()


def test_the_bounds_of_an_angle_wrap_around() -> None:
    reading = plus_minus(Degree(355), Degree(10))

    assert reading.upper_bound() == Degree(5)
    assert reading.lower_bound() == Degree(345)


def test_the_bounds_of_a_level_are_levels() -> None:
    reading = plus_minus(Decibel(3), Decibel(0.5))

    assert reading.lower_bound() == Decibel(2.5)
    assert reading.upper_bound(2) == Decibel(4)


@pytest.mark.parametrize("factor", NEGATIVE_FACTORS, ids=repr)
def test_a_negative_coverage_factor_is_refused(factor: object) -> None:
    reading = plus_minus(Volt(5), Volt(1))

    with pytest.raises(InvalidMeasurementError, match="must not be negative"):
        reading.lower_bound(factor)  # type: ignore[arg-type]
    with pytest.raises(InvalidMeasurementError, match="must not be negative"):
        reading.upper_bound(factor)  # type: ignore[arg-type]


@pytest.mark.parametrize(
    "factor", ["2", None, Volt(2), True, float("nan"), float("inf")], ids=repr
)
def test_a_coverage_factor_that_is_no_finite_number_is_refused(factor: object) -> None:
    reading = plus_minus(Volt(5), Volt(1))

    with pytest.raises(InvalidMeasurementError):
        reading.lower_bound(factor)  # type: ignore[arg-type]
    with pytest.raises(InvalidMeasurementError):
        reading.upper_bound(factor)  # type: ignore[arg-type]


@given(
    nominal=st.fractions(min_value=-1000, max_value=1000),
    spread=st.fractions(min_value=0, max_value=1000),
    factor=st.fractions(min_value=0, max_value=10),
)
def test_the_bounds_are_symmetric_about_the_value(
    nominal: Fraction, spread: Fraction, factor: Fraction
) -> None:
    value = Volt(nominal)
    reading = plus_minus(value, Volt(spread))

    low, high = reading.lower_bound(factor), reading.upper_bound(factor)
    assert value - low == high - value
    assert stored(high - low) == 2 * spread * factor
    assert low.unit == value.unit
