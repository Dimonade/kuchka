"""The square root of a voltage squared is the voltage it is the square of."""

from __future__ import annotations

from decimal import Decimal
from decimal import localcontext
from fractions import Fraction

import pytest
from hypothesis import given
from hypothesis import strategies as st

from kuchka import InvalidMeasurementError
from kuchka import Ratio
from kuchka import Voltage
from kuchka.units.electromagnetics import voltage
from kuchka.units.electromagnetics import voltage_squared


def test_the_root_of_a_perfect_square_is_exact() -> None:
    assert (voltage.Volt(3) ** 2).sqrt() == voltage.Volt(3)
    assert voltage_squared.SquareMillivolt(4).sqrt() == voltage.Millivolt(2)
    assert (voltage.Volt(3) ** 2).sqrt() == voltage.Volt(3)


def test_the_root_of_a_perfect_square_of_fractions_is_exact() -> None:
    assert (voltage.Volt(Fraction(2, 3)) ** 2).sqrt() == voltage.Volt(Fraction(2, 3))
    quarter = voltage_squared.SquareMillivolt(Fraction(1, 4))
    assert quarter.sqrt() == voltage.Microvolt(500)


def test_the_root_of_zero_is_zero() -> None:
    assert voltage_squared.SquareVolt(0).sqrt() == voltage.Volt(0)


def test_the_root_is_a_voltage_in_volts() -> None:
    root = (voltage.Volt(3) ** 2).sqrt()
    assert isinstance(root, Voltage)
    assert repr(root) == "3 V"


def test_an_irrational_root_squares_back_to_working_precision() -> None:
    root = voltage_squared.SquareVolt(2).sqrt()
    back = root * root
    assert back.is_close(
        voltage_squared.SquareVolt(2),
        tolerance=voltage_squared.SquareVolt(Decimal("1e-26")),
    )
    assert root != voltage.Volt(Fraction(7071, 5000))


def test_an_irrational_root_follows_the_active_precision() -> None:
    with localcontext() as context:
        context.prec = 60
        root = voltage_squared.SquareVolt(2).sqrt()
        back = root * root
    assert back.is_close(
        voltage_squared.SquareVolt(2),
        tolerance=voltage_squared.SquareVolt(Decimal("1e-58")),
    )


def test_a_negative_square_has_no_root() -> None:
    with pytest.raises(InvalidMeasurementError, match="real square root"):
        voltage_squared.SquareVolt(-1).sqrt()


def test_a_mean_square_gives_the_effective_voltage_of_a_sine() -> None:
    peak = voltage.Volt(1)
    effective = (peak * peak * Ratio(Fraction(1, 2))).sqrt()
    assert effective.is_close(
        voltage.Millivolt(707.1068), tolerance=voltage.Microvolt(1)
    )


@given(st.fractions(min_value=0, max_value=10**6, max_denominator=10**6))
def test_the_root_undoes_the_square(value: Fraction) -> None:
    volts = voltage.Volt(value)
    assert (volts**2).sqrt() == volts


def test_a_square_beyond_the_range_of_float_has_a_root() -> None:
    assert (voltage.Volt(10**400) ** 2).sqrt() == voltage.Volt(10**400)


def test_the_error_of_a_negative_square_writes_it() -> None:
    with pytest.raises(InvalidMeasurementError, match=r"-7 V²"):
        (voltage.Volt(3) ** 2 - voltage.Volt(4) ** 2).sqrt()
