"""First-order propagation through additive, multiplicative, power, and unary forms."""

from __future__ import annotations

from decimal import localcontext
from fractions import Fraction
from typing import Any

import pytest

from kuchka import Ampere
from kuchka import Baud
from kuchka import Celsius
from kuchka import Centimetre
from kuchka import CubicMetre
from kuchka import Decibel
from kuchka import DecibelWatt
from kuchka import Degree
from kuchka import DeltaCelsius
from kuchka import DivisionByZeroError
from kuchka import Hertz
from kuchka import InvalidMeasurementError
from kuchka import Kilometre
from kuchka import MeasurementError
from kuchka import Metre
from kuchka import Milliampere
from kuchka import Millisecond
from kuchka import Millivolt
from kuchka import Ohm
from kuchka import RadianPerSecond
from kuchka import Ratio
from kuchka import SampleRate
from kuchka import Second
from kuchka import SquareMetre
from kuchka import UnrepresentableDimensionError
from kuchka import Volt
from kuchka import Watt
from kuchka.internal.roots import square_root
from kuchka.uncertainty import plus_minus
from tests.support.stored import stored


def test_independent_uncertainties_add_in_quadrature_exactly() -> None:
    first = plus_minus(Volt(10), Volt(3))
    second = plus_minus(Volt(2), Volt(4))

    result = first + second

    assert result.nominal == Volt(12)
    assert result.uncertainty == Volt(5)


def test_independent_uncertainties_subtract_in_quadrature_too() -> None:
    result = plus_minus(Volt(10), Volt(3)) - plus_minus(Volt(2), Volt(4))

    assert result.nominal == Volt(8)
    assert result.uncertainty == Volt(5)


def test_an_exact_operand_contributes_zero_uncertainty() -> None:
    reading = plus_minus(Volt(10), Volt(3))

    assert (reading + Volt(2)).uncertainty is reading.uncertainty
    assert (Volt(2) + reading).uncertainty is reading.uncertainty
    assert (reading - Volt(2)).uncertainty is reading.uncertainty
    assert (Volt(20) - reading).uncertainty is reading.uncertainty


def test_negation_does_not_change_uncertainty() -> None:
    reading = plus_minus(Volt(-10), Volt(3))

    assert (-reading).nominal == Volt(10)
    assert (-reading).uncertainty is reading.uncertainty


def test_absolute_value_turns_nominal_non_negative_and_keeps_uncertainty() -> None:
    negative = plus_minus(Millivolt(-10), Millivolt(3))
    positive = plus_minus(Volt(10), Millivolt(3))
    at_zero = plus_minus(Volt(0), Millivolt(3))
    ratio = plus_minus(Decibel(-3), Decibel(1))

    assert abs(negative) == plus_minus(Millivolt(10), Millivolt(3))
    assert abs(negative).nominal.unit is negative.nominal.unit
    assert abs(negative).uncertainty is negative.uncertainty
    assert abs(positive) == positive
    assert abs(at_zero) == plus_minus(Volt(0), Millivolt(3))
    assert abs(ratio) == plus_minus(Decibel(3), Decibel(1))


@pytest.mark.parametrize(
    ("operation", "nominal", "uncertainty"),
    [
        (lambda value: value * 2, Volt(20), Volt(6)),
        (lambda value: 2 * value, Volt(20), Volt(6)),
        (lambda value: value * -2, Volt(-20), Volt(6)),
        (lambda value: value / 2, Volt(5), Volt(Fraction(3, 2))),
        (lambda value: value / -2, Volt(-5), Volt(Fraction(3, 2))),
    ],
    ids=["multiply", "reflected-multiply", "negative", "divide", "negative-divide"],
)
def test_scaling_uses_the_absolute_size_of_the_factor(
    operation: object, nominal: object, uncertainty: object
) -> None:
    result = operation(plus_minus(Volt(10), Volt(3)))  # type: ignore[operator]

    assert result.nominal == nominal
    assert result.uncertainty == uncertainty


def test_scaling_an_angular_uncertainty_does_not_wrap_the_uncertainty() -> None:
    result = plus_minus(Degree(20), Degree(300)) * 2

    assert result.nominal == Degree(40)
    assert result.uncertainty == Degree(600)
    assert stored(result.uncertainty) > 1


def test_a_point_shifts_by_an_uncertain_difference() -> None:
    point = plus_minus(Celsius(20), DeltaCelsius(3))
    difference = plus_minus(DeltaCelsius(2), DeltaCelsius(4))

    assert point + difference == plus_minus(Celsius(22), DeltaCelsius(5))
    assert difference + point == plus_minus(Celsius(22), DeltaCelsius(5))
    assert point - difference == plus_minus(Celsius(18), DeltaCelsius(5))


def test_subtracting_points_produces_an_uncertain_difference() -> None:
    first = plus_minus(Celsius(20), DeltaCelsius(3))
    second = plus_minus(Celsius(8), DeltaCelsius(4))

    assert first - second == plus_minus(DeltaCelsius(12), DeltaCelsius(5))
    assert Celsius(30) - first == plus_minus(DeltaCelsius(10), DeltaCelsius(3))


def test_a_reference_level_has_a_ratio_as_its_uncertainty() -> None:
    level = plus_minus(DecibelWatt(10), Decibel(1))
    gain = plus_minus(Decibel(3), Decibel(2))

    assert level + gain == plus_minus(DecibelWatt(13), square_root_decibel(5))
    assert gain + level == plus_minus(DecibelWatt(13), square_root_decibel(5))
    assert level - DecibelWatt(4) == plus_minus(Decibel(6), Decibel(1))


def square_root_decibel(value: int) -> object:
    """Return a decibel value whose exact magnitude is `sqrt(value)`."""
    return Decibel(square_root(Fraction(value), what=str(value)))


def test_irrational_quadrature_uses_the_active_decimal_precision() -> None:
    with localcontext() as context:
        context.prec = 8
        first = (
            plus_minus(Volt(1), Volt(1)) + plus_minus(Volt(1), Volt(1))
        ).uncertainty
    with localcontext() as context:
        context.prec = 8
        same = (plus_minus(Volt(1), Volt(1)) + plus_minus(Volt(1), Volt(1))).uncertainty
    with localcontext() as context:
        context.prec = 16
        finer = (
            plus_minus(Volt(1), Volt(1)) + plus_minus(Volt(1), Volt(1))
        ).uncertainty

    assert stored(first) == stored(same)
    assert stored(first) == square_root_at(Fraction(2), precision=8)
    assert stored(finer) == square_root_at(Fraction(2), precision=16)
    assert stored(first) != stored(finer)


def square_root_at(value: Fraction, *, precision: int) -> Fraction:
    """Return `sqrt(value)` at `precision`, through the library's shared rule."""
    with localcontext() as context:
        context.prec = precision
        return square_root(value, what=str(value))


def test_operations_are_refused_where_the_quantity_refuses_them() -> None:
    temperature = plus_minus(Celsius(20), DeltaCelsius(1))
    instant = plus_minus(Second(5).to_instant(), Millisecond(1))
    level = plus_minus(DecibelWatt(10), Decibel(1))
    angle = plus_minus(Degree(20), Degree(1))

    with pytest.raises(MeasurementError, match="Cannot add two `Temperature`"):
        temperature + temperature  # type: ignore[operator]
    without_abs_readings: tuple[Any, ...] = (angle, temperature, instant, level)
    for without_abs in without_abs_readings:
        with pytest.raises(TypeError):
            abs(without_abs)
    with pytest.raises(TypeError):
        temperature * 2  # type: ignore[operator]


def test_independent_products_combine_relative_uncertainties_in_quadrature() -> None:
    voltage = plus_minus(Volt(4), Millivolt(30))
    current = plus_minus(Ampere(1), Milliampere(10))

    assert voltage * current == plus_minus(Watt(4), Watt(Fraction(1, 20)))
    assert plus_minus(Volt(-4), Millivolt(30)) * plus_minus(
        Ampere(-1), Milliampere(10)
    ) == plus_minus(Watt(4), Watt(Fraction(1, 20)))


def test_multiplying_with_an_exact_quantity_keeps_exact_single_term_uncertainty() -> (
    None
):
    voltage = plus_minus(Volt(4), Millivolt(30))
    current = plus_minus(Ampere(1), Milliampere(10))

    assert voltage * Ampere(-2) == plus_minus(Watt(-8), Watt(Fraction(3, 50)))
    assert Volt(-4) * current == plus_minus(Watt(-4), Watt(Fraction(1, 25)))


def test_independent_quotients_combine_in_quadrature_exactly() -> None:
    voltage = plus_minus(Volt(12), Volt(3))
    current = plus_minus(Ampere(2), Ampere(Fraction(2, 3)))

    assert voltage / current == plus_minus(Ohm(6), Ohm(Fraction(5, 2)))
    assert voltage / Ampere(-2) == plus_minus(Ohm(-6), Ohm(Fraction(3, 2)))
    assert Volt(-12) / current == plus_minus(Ohm(-6), Ohm(2))


def test_dividing_pure_logarithmic_ratios_produces_an_uncertain_proportion() -> None:
    first = plus_minus(Decibel(12), Decibel(3))
    second = plus_minus(Decibel(2), Decibel(Fraction(2, 3)))

    assert first / second == plus_minus(Ratio(6), Ratio(Fraction(5, 2)))
    assert first / Decibel(2) == plus_minus(Ratio(6), Ratio(Fraction(3, 2)))
    assert Decibel(12) / second == plus_minus(Ratio(6), Ratio(2))


def test_dividing_a_plain_number_by_an_uncertain_quantity_propagates_reciprocal() -> (
    None
):
    period = plus_minus(Second(2), Millisecond(10))

    assert 1 / period == plus_minus(Hertz(Fraction(1, 2)), Hertz(Fraction(1, 400)))
    assert 0 / period == plus_minus(Hertz(0), Hertz(0))
    with pytest.raises(UnrepresentableDimensionError):
        _ = 1 / plus_minus(Volt(5), Volt(1))  # type: ignore[operator]


def test_bridged_products_apply_the_angle_bridge_to_the_uncertainty() -> None:
    omega = plus_minus(RadianPerSecond(4), RadianPerSecond(Fraction(3, 10)))
    radius = plus_minus(Metre(1), Centimetre(10))

    speed = omega * radius

    assert speed.nominal == RadianPerSecond(4) * Metre(1)
    assert stored(speed.uncertainty) == Fraction(5, 40) * stored(speed.nominal)


def test_x_squared_differs_from_x_times_x_by_the_independence_rule() -> None:
    side = plus_minus(Metre(3), Centimetre(1))

    squared = side**2
    independent_product = side * side

    assert squared == plus_minus(SquareMetre(9), SquareMetre(Fraction(3, 50)))
    assert independent_product.nominal == squared.nominal
    assert stored(independent_product.uncertainty) < stored(squared.uncertainty)


def test_integer_powers_cover_positive_zero_one_and_negative_exponents() -> None:
    side = plus_minus(Metre(3), Centimetre(1))
    distance = plus_minus(Kilometre(3), Metre(5))
    period = plus_minus(Second(2), Millisecond(10))
    gain = plus_minus(Ratio(2), Ratio(Fraction(1, 10)))

    assert side**3 == plus_minus(CubicMetre(27), CubicMetre(Fraction(27, 100)))
    assert distance**1 is distance
    assert plus_minus(Volt(0), Volt(1)) ** 1 == plus_minus(Volt(0), Volt(1))
    assert side**0 == plus_minus(Ratio(1), Ratio(0))
    assert plus_minus(Metre(0), Centimetre(5)) ** 0 == plus_minus(Ratio(1), Ratio(0))
    assert plus_minus(Metre(0), Centimetre(5)) ** 2 == plus_minus(
        SquareMetre(0), SquareMetre(0)
    )
    assert period**-1 == 1 / period
    assert gain**5 == plus_minus(Ratio(32), Ratio(8))


def test_products_that_cancel_to_plain_numbers_are_refused() -> None:
    frequency = plus_minus(Hertz(10), Hertz(1))
    duration = plus_minus(Second(2), Millisecond(100))
    sample_rate = plus_minus(
        SampleRate.of(1000, SampleRate.canonical_unit),
        SampleRate.of(1, SampleRate.canonical_unit),
    )
    baud_rate = plus_minus(Baud(9600), Baud(10))

    for call in (
        lambda: frequency * duration,
        lambda: frequency * Second(2),
        lambda: Hertz(10) * duration,
        lambda: sample_rate * duration,
        lambda: baud_rate * duration,
    ):
        with pytest.raises(InvalidMeasurementError, match="not a quantity"):
            call()


def test_division_and_negative_power_at_zero_raise_division_by_zero() -> None:
    voltage = plus_minus(Volt(10), Volt(1))
    zero_current = plus_minus(Ampere(0), Milliampere(1))
    zero_time = plus_minus(Second(0), Millisecond(1))

    for call in (
        lambda: voltage / zero_current,
        lambda: voltage / Ampere(0),
        lambda: Volt(10) / zero_current,
        lambda: voltage / 0,
        lambda: 1 / zero_time,
        lambda: zero_time**-1,
    ):
        with pytest.raises(DivisionByZeroError):
            call()


def test_an_unregistered_literal_power_is_refused_at_runtime() -> None:
    voltage = Volt(2)
    reading = plus_minus(voltage, Millivolt(1))
    with pytest.raises(UnrepresentableDimensionError):
        voltage**3
    with pytest.raises(UnrepresentableDimensionError):
        reading**3


def test_non_integer_and_boolean_powers_are_refused() -> None:
    voltage = plus_minus(Volt(5), Volt(1))

    for exponent in (1.5, True, False, "2"):
        with pytest.raises(TypeError):
            _ = voltage**exponent  # type: ignore[operator]


def test_irrational_product_quadrature_uses_the_active_decimal_precision() -> None:
    voltage = plus_minus(Volt(1), Volt(1))
    current = plus_minus(Ampere(1), Ampere(1))

    with localcontext() as context:
        context.prec = 8
        coarse = (voltage * current).uncertainty
    with localcontext() as context:
        context.prec = 16
        fine = (voltage * current).uncertainty

    assert stored(coarse) == square_root_at(Fraction(2), precision=8)
    assert stored(fine) == square_root_at(Fraction(2), precision=16)
    assert stored(coarse) != stored(fine)


def test_unrecognised_operands_receive_not_implemented_dispatch() -> None:
    class Marker:
        def __radd__(self, _other: object) -> str:
            return "radd"

        def __rsub__(self, _other: object) -> str:
            return "rsub"

        def __rmul__(self, _other: object) -> str:
            return "rmul"

        def __rtruediv__(self, _other: object) -> str:
            return "rtruediv"

    reading: object = plus_minus(Volt(5), Volt(1))
    marker: object = Marker()

    assert operator_result(lambda: reading + marker) == "radd"  # type: ignore[operator]
    assert operator_result(lambda: reading - marker) == "rsub"  # type: ignore[operator]
    assert operator_result(lambda: reading * marker) == "rmul"  # type: ignore[operator]
    assert operator_result(lambda: reading / marker) == "rtruediv"  # type: ignore[operator]
    for call in (
        lambda: marker + reading,  # type: ignore[operator]
        lambda: marker - reading,  # type: ignore[operator]
        lambda: marker * reading,  # type: ignore[operator]
        lambda: marker / reading,  # type: ignore[operator]
    ):
        with pytest.raises(TypeError):
            call()


def operator_result(call: object) -> object:
    return call()  # type: ignore[operator]
