"""`//`, `%` and `divmod` between two quantities of one type count whole steps exactly.

`a // b` is how many whole `b` fit in `a`, an exact `int`, and `a % b` is what is left,
of the type of `a` and in its unit, with the sign of `b` as Python has it, so that
`a == (a // b) * b + a % b`.
A float quotient says `2.9999999` for what is three steps, and the exact one does not.
"""

from __future__ import annotations

import operator
from fractions import Fraction

import pytest
from hypothesis import given
from hypothesis import strategies as st

from kuchka import Celsius
from kuchka import Centimetre
from kuchka import Degree
from kuchka import DivisionByZeroError
from kuchka import IncompatibleDimensionError
from kuchka import Metre
from kuchka import Millisecond
from kuchka import Millivolt
from kuchka import SamplingPeriod
from kuchka import Second
from kuchka import Volt
from kuchka.quantities import LinearQuantity
from kuchka.units import SECOND
from tests.support.kinds import QUANTITY_TYPES
from tests.support.kinds import TYPE_IDS
from tests.support.kinds import sample_of

LINEAR_TYPES = [cls for cls in QUANTITY_TYPES if issubclass(cls, LinearQuantity)]
LINEAR_IDS = [cls.__name__ for cls in LINEAR_TYPES]
NONZERO = st.fractions(min_value=-1000, max_value=1000).filter(bool)
ANY = st.fractions(min_value=-1000, max_value=1000)
OPERATIONS = (operator.floordiv, operator.mod, divmod)
THREE_STEPS = 3
SIX_STEPS = 6
EIGHT_TILES = 8
MINUS_SEVEN = -7
MINUS_FOUR = -4


def _zero(cls: type[LinearQuantity]) -> LinearQuantity:
    return cls.of(0, cls.canonical_unit)


@pytest.mark.parametrize("cls", LINEAR_TYPES, ids=LINEAR_IDS)
def test_a_quantity_holds_itself_once_and_leaves_nothing(cls: type) -> None:
    value = sample_of(cls)
    assert value // value == 1
    assert value % value == _zero(cls)
    assert divmod(value, value) == (1, _zero(cls))


@pytest.mark.parametrize("cls", LINEAR_TYPES, ids=LINEAR_IDS)
def test_the_remainder_is_of_the_type_of_the_dividend(cls: type) -> None:
    value = sample_of(cls)
    assert type(value % value) is cls
    assert type(divmod(value, value)[1]) is cls
    assert type(value // value) is int


@given(a=ANY, b=NONZERO)
def test_the_count_and_the_remainder_make_up_the_dividend(
    a: Fraction, b: Fraction
) -> None:
    left, right = Second(a), Millisecond(b)
    count, rest = divmod(left, right)
    assert left == count * right + rest
    assert count == left // right
    assert rest == left % right


@given(a=ANY, b=NONZERO)
def test_the_remainder_has_the_sign_of_the_divisor_and_is_less_than_it(
    a: Fraction, b: Fraction
) -> None:
    right = Metre(b)
    rest = Metre(a) % right
    zero = Metre(0)
    assert rest == zero or (rest > zero) == (right > zero)
    assert abs(rest.value_in(Metre(1).unit)) < abs(b)


@given(a=ANY, b=NONZERO)
def test_it_agrees_with_python_on_the_numbers(a: Fraction, b: Fraction) -> None:
    left, right = Volt(a), Volt(b)
    assert left // right == a // b
    assert (left % right).value_in(Volt(1).unit) == a % b


def test_it_is_exact_where_a_float_quotient_is_not() -> None:
    assert Second(0.3) // Millisecond(100) == THREE_STEPS
    assert THREE_STEPS != 0.3 // 0.1  # the float quotient of the same numbers is out
    assert Second(0.3) % Millisecond(100) == Second(0)
    assert Second(Fraction(1, 3)) // Second(Fraction(1, 7)) == 2  # noqa: PLR2004
    assert Second(Fraction(1, 3)) % Second(Fraction(1, 7)) == Second(Fraction(1, 21))


def test_a_whole_number_of_steps_leaves_exactly_zero() -> None:
    assert Millisecond(1500) % Millisecond(250) == Millisecond(0)
    assert Second(1.5) % Millisecond(250) == Second(0)
    assert Volt(12.5) % Millivolt(10) == Volt(0)


def test_the_remainder_shows_in_the_unit_of_the_dividend() -> None:
    assert (Second(1.6) % Millisecond(250)).unit is SECOND
    assert str(Second(1.6) % Millisecond(250)) == "0.1 s"
    assert str(Millisecond(1600) % Second(0.25)) == "100 ms"
    assert str(divmod(Volt(12.505), Millivolt(10))[1]) == "0.005 V"


def test_it_floors_as_python_does() -> None:
    assert Second(-1.6) // Millisecond(250) == MINUS_SEVEN
    assert Second(1.6) // Millisecond(-250) == MINUS_SEVEN
    assert Second(7) // Second(-2) == MINUS_FOUR
    assert Second(7) % Second(-2) == Second(-1)
    assert Second(-7) % Second(2) == Second(1)


def test_the_examples_a_setpoint_and_a_wall() -> None:
    assert divmod(Volt(12.505), Millivolt(10)) == (1250, Volt(0.005))
    assert Metre(2.5) // Centimetre(30) == EIGHT_TILES
    assert Metre(2.5) % Centimetre(30) == Metre(0.1)


@pytest.mark.parametrize("operation", OPERATIONS)
def test_a_zero_divisor_raises_the_division_error(operation: object) -> None:
    with pytest.raises(DivisionByZeroError):
        operation(Second(1), Millisecond(0))  # type: ignore[operator]
    with pytest.raises(ZeroDivisionError):
        operation(Second(1), Second(0))  # type: ignore[operator]


@pytest.mark.parametrize("operation", OPERATIONS)
def test_a_quantity_of_another_type_is_refused(operation: object) -> None:
    with pytest.raises(IncompatibleDimensionError):
        operation(Second(1), Volt(1))  # type: ignore[operator]
    with pytest.raises(IncompatibleDimensionError):
        operation(Second(1), SamplingPeriod.of(1, SECOND))  # type: ignore[operator]


@pytest.mark.parametrize("operation", OPERATIONS)
@pytest.mark.parametrize("number", [2, 0.5, Fraction(1, 2)])
def test_a_plain_number_is_not_a_divisor_or_a_dividend(
    operation: object, number: object
) -> None:
    with pytest.raises(TypeError):
        operation(Second(1), number)  # type: ignore[operator]
    with pytest.raises(TypeError):
        operation(number, Second(1))  # type: ignore[operator]


@pytest.mark.parametrize("operation", OPERATIONS)
def test_a_position_on_a_scale_or_a_circle_has_no_whole_steps(
    operation: object,
) -> None:
    with pytest.raises(TypeError):
        operation(Celsius(10), Celsius(5))  # type: ignore[operator]
    with pytest.raises(TypeError):
        operation(Degree(10), Degree(5))  # type: ignore[operator]


@pytest.mark.parametrize("cls", QUANTITY_TYPES, ids=TYPE_IDS)
def test_only_the_linear_types_have_the_operators(cls: type) -> None:
    assert hasattr(cls, "__floordiv__") == issubclass(cls, LinearQuantity)
    assert hasattr(cls, "__mod__") == issubclass(cls, LinearQuantity)
    assert hasattr(cls, "__divmod__") == issubclass(cls, LinearQuantity)
