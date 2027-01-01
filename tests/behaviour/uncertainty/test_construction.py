"""Building an `Uncertain`: what it keeps, and what it refuses."""

from __future__ import annotations

from decimal import Decimal
from fractions import Fraction

import pytest

from kuchka import Ampere
from kuchka import Celsius
from kuchka import Decibel
from kuchka import Degree
from kuchka import DeltaCelsius
from kuchka import InvalidMeasurementError
from kuchka import MeasurementError
from kuchka import Metre
from kuchka import Milliampere
from kuchka import Millivolt
from kuchka import Temperature
from kuchka import TemperatureDelta
from kuchka import Volt
from kuchka.uncertainty import Uncertain
from kuchka.uncertainty import plus_minus
from kuchka.units.temporal import time


def test_the_value_and_the_uncertainty_are_kept_as_given() -> None:
    nominal = Volt(5.00)
    uncertainty = Millivolt(10)

    reading = plus_minus(nominal, uncertainty)

    assert reading.nominal is nominal
    assert reading.uncertainty is uncertainty
    assert reading.uncertainty.unit == uncertainty.unit


def test_plus_minus_and_the_constructor_build_the_same_value() -> None:
    assert plus_minus(Ampere(0.5), Milliampere(2)) == Uncertain(
        Ampere(0.5), Milliampere(2)
    )


def test_the_text_of_a_value_follows_the_gum_in_the_unit_of_the_nominal() -> None:
    assert repr(plus_minus(Volt(5), Millivolt(10))) == "5.000 ± 0.010 V"
    assert str(plus_minus(Volt(5), Millivolt(10))) == "5.000 ± 0.010 V"
    assert f"{plus_minus(Ampere(0.5), Milliampere(2))}" == "0.5000 ± 0.0020 A"


def test_a_zero_uncertainty_is_an_exact_value() -> None:
    assert plus_minus(Volt(5), Volt(0)).uncertainty == Volt(0)


def test_a_point_on_a_scale_has_a_difference_as_its_uncertainty() -> None:
    reading = plus_minus(Celsius(20), DeltaCelsius(0.5))

    assert isinstance(reading.nominal, Temperature)
    assert isinstance(reading.uncertainty, TemperatureDelta)


def test_an_instant_has_a_duration_as_its_uncertainty() -> None:
    reading = plus_minus(time.Second(5).to_instant(), time.Millisecond(2))

    assert type(reading.uncertainty) is type(time.Millisecond(2))


def test_a_modular_and_a_logarithmic_value_have_their_own_type_as_uncertainty() -> None:
    assert plus_minus(Degree(90), Degree(1)).uncertainty == Degree(1)
    assert plus_minus(Decibel(3), Decibel(0.1)).uncertainty == Decibel(0.1)


@pytest.mark.parametrize(
    "uncertainty",
    [Volt(-1), Millivolt(-0.001)],
    ids=["whole", "small"],
)
def test_a_negative_uncertainty_is_refused(uncertainty: object) -> None:
    with pytest.raises(InvalidMeasurementError, match="must not be negative"):
        plus_minus(Volt(5), uncertainty)  # type: ignore[call-overload]  # ty: ignore[no-matching-overload]


def test_a_negative_uncertainty_of_a_difference_is_refused() -> None:
    with pytest.raises(InvalidMeasurementError, match="must not be negative"):
        plus_minus(Celsius(20), DeltaCelsius(-0.5))


@pytest.mark.parametrize(
    "uncertainty",
    [Ampere(1), Metre(1), Celsius(1)],
    ids=["current", "length", "temperature"],
)
def test_an_uncertainty_of_another_type_is_refused(uncertainty: object) -> None:
    with pytest.raises(InvalidMeasurementError, match="the uncertainty of a Voltage"):
        plus_minus(Volt(5), uncertainty)  # type: ignore[call-overload]  # ty: ignore[no-matching-overload]


def test_a_point_is_no_uncertainty_for_a_point() -> None:
    with pytest.raises(InvalidMeasurementError, match="is a TemperatureDelta"):
        plus_minus(Celsius(20), Celsius(1))  # type: ignore[call-overload]  # ty: ignore[no-matching-overload]


def test_a_quantity_is_no_uncertainty_for_a_point_of_its_own_family() -> None:
    with pytest.raises(InvalidMeasurementError, match="is a TemperatureDelta"):
        plus_minus(Celsius(20), Volt(1))  # type: ignore[call-overload]  # ty: ignore[no-matching-overload]


@pytest.mark.parametrize(
    "number", [1, 0.01, Decimal("0.01"), Fraction(1, 100), True], ids=repr
)
def test_a_plain_number_is_no_uncertainty(number: object) -> None:
    with pytest.raises(
        InvalidMeasurementError, match="no unit to say what it measures"
    ):
        plus_minus(Volt(5), number)  # type: ignore[call-overload]  # ty: ignore[no-matching-overload]


@pytest.mark.parametrize("nominal", [5, 4.2, Decimal(5), Fraction(5), True], ids=repr)
def test_a_plain_number_is_no_value(nominal: object) -> None:
    with pytest.raises(InvalidMeasurementError, match="wrap it in a unit constructor"):
        plus_minus(nominal, Volt(1))  # type: ignore[call-overload]  # ty: ignore[no-matching-overload]


@pytest.mark.parametrize("nominal", ["5 V", None, Volt, object()], ids=repr)
def test_something_that_is_no_quantity_is_no_value(nominal: object) -> None:
    with pytest.raises(InvalidMeasurementError, match="the value of an Uncertain"):
        plus_minus(nominal, Volt(1))  # type: ignore[call-overload]  # ty: ignore[no-matching-overload]


def test_a_value_with_an_uncertainty_is_no_value() -> None:
    reading = plus_minus(Volt(5), Volt(1))

    with pytest.raises(InvalidMeasurementError, match="has an uncertainty already"):
        plus_minus(reading, Volt(1))  # type: ignore[call-overload]  # ty: ignore[no-matching-overload]


def test_every_refusal_is_a_measurement_error() -> None:
    with pytest.raises(MeasurementError):
        plus_minus(Volt(5), Volt(-1))
