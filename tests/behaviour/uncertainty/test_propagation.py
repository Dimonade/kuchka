"""First-order propagation through additive, unary, and scalar operations."""

from __future__ import annotations

from decimal import localcontext
from fractions import Fraction

import pytest

from kuchka import Celsius
from kuchka import Decibel
from kuchka import DecibelWatt
from kuchka import Degree
from kuchka import DeltaCelsius
from kuchka import MeasurementError
from kuchka import Volt
from kuchka.internal.roots import square_root
from kuchka.uncertainty import plus_minus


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
    assert result.uncertainty.magnitude > 1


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

    assert first.magnitude == same.magnitude
    assert first.magnitude == square_root_at(Fraction(2), precision=8)
    assert finer.magnitude == square_root_at(Fraction(2), precision=16)
    assert first.magnitude != finer.magnitude


def square_root_at(value: Fraction, *, precision: int) -> Fraction:
    """Return `sqrt(value)` at `precision`, through the library's shared rule."""
    with localcontext() as context:
        context.prec = precision
        return square_root(value, what=str(value))


def test_operations_are_refused_where_the_quantity_refuses_them() -> None:
    temperature = plus_minus(Celsius(20), DeltaCelsius(1))
    angle = plus_minus(Degree(20), Degree(1))
    voltage = plus_minus(Volt(20), Volt(1))

    with pytest.raises(MeasurementError, match="Cannot add two `Temperature`"):
        temperature + temperature  # type: ignore[operator]
    with pytest.raises(TypeError):
        abs(angle)  # type: ignore[arg-type]
    with pytest.raises(TypeError):
        abs(voltage)  # type: ignore[arg-type]
    with pytest.raises(TypeError):
        temperature * 2  # type: ignore[operator]
