"""`float_in` and `int_in` read a value out as a plain number, and say when they cannot.

`value_in` is exact and returns a `Fraction`.
The two helpers are for code that takes plain numbers: `float_in` rounds once, to the
nearest `float`, and refuses a value a `float` cannot hold; `int_in` returns the exact
count of a unit or refuses a value that is not whole in it.
"""

from __future__ import annotations

from fractions import Fraction

import pytest
from hypothesis import given
from hypothesis import strategies as st

from kuchka import Celsius
from kuchka import Degree
from kuchka import Metre
from kuchka import Millisecond
from kuchka import Minute
from kuchka import Volt
from kuchka.errors import InvalidConversionError
from kuchka.errors import InvalidMeasurementError
from kuchka.units import CELSIUS
from kuchka.units import CENTIVOLT
from kuchka.units import MILLISECOND
from kuchka.units import SECOND
from kuchka.units import TURN
from kuchka.units import VOLT
from tests.support.kinds import QUANTITY_TYPES
from tests.support.kinds import TYPE_IDS
from tests.support.kinds import sample_of

SAMPLE = 5
BEYOND_A_FLOAT = 10**400


@pytest.mark.parametrize("cls", QUANTITY_TYPES, ids=TYPE_IDS)
def test_every_type_reads_out_in_its_canonical_unit(cls: type) -> None:
    sample = sample_of(cls)
    unit = sample.unit
    assert sample.float_in(unit) == float(SAMPLE)
    assert sample.int_in(unit) == SAMPLE


def test_float_in_is_a_float_even_for_a_whole_value() -> None:
    result = Volt(2).float_in(VOLT)
    assert result == 2.0  # noqa: PLR2004 -- the value itself
    assert type(result) is float


def test_float_in_rounds_an_inexact_value_to_the_nearest_float() -> None:
    third = Minute(1).float_in(SECOND) / 3
    assert Millisecond(1000).float_in(SECOND) == 1.0
    assert Millisecond(1).float_in(SECOND) == 0.001  # noqa: PLR2004
    assert third == float(Fraction(60, 1)) / 3
    assert Degree(120).float_in(TURN) == float(Fraction(1, 3))


@given(st.fractions(min_value=-(10**6), max_value=10**6))
def test_float_in_is_the_correctly_rounded_value(value: Fraction) -> None:
    assert Volt(value).float_in(VOLT) == float(value)


def test_zero_is_zero() -> None:
    assert Volt(0).float_in(VOLT) == 0.0
    assert Celsius(0).float_in(CELSIUS) == 0.0


def test_float_in_works_on_an_affine_unit() -> None:
    assert Celsius(36.6).float_in(CELSIUS) == 36.6  # noqa: PLR2004


def test_a_value_beyond_the_range_of_a_float_raises() -> None:
    with pytest.raises(InvalidMeasurementError, match="beyond the range of a float"):
        Volt(BEYOND_A_FLOAT).float_in(VOLT)


def test_a_value_a_float_would_hold_as_zero_raises() -> None:
    tiny = Metre(Fraction(1, BEYOND_A_FLOAT))
    with pytest.raises(InvalidMeasurementError, match="so small that a float"):
        tiny.float_in(tiny.unit)


def test_a_unit_of_another_type_is_refused() -> None:
    with pytest.raises(InvalidConversionError):
        Volt(1).float_in(SECOND)
    with pytest.raises(InvalidConversionError):
        Volt(1).int_in(SECOND)


def test_int_in_returns_the_exact_count() -> None:
    assert Volt(12.5).int_in(CENTIVOLT) == 1250  # noqa: PLR2004
    assert Volt(-0.25).int_in(CENTIVOLT) == -25  # noqa: PLR2004
    assert Volt(0).int_in(CENTIVOLT) == 0
    assert Minute(2).int_in(SECOND) == 120  # noqa: PLR2004
    assert Millisecond(1500).int_in(MILLISECOND) == 1500  # noqa: PLR2004
    assert type(Volt(2).int_in(VOLT)) is int


def test_int_in_is_exact_beyond_what_a_float_holds() -> None:
    exact = 2**70 + 1
    assert Volt(exact).int_in(VOLT) == exact


def test_int_in_works_on_an_affine_unit() -> None:
    assert Celsius(25).int_in(CELSIUS) == 25  # noqa: PLR2004


def test_int_in_refuses_a_value_that_is_not_whole_in_the_unit() -> None:
    with pytest.raises(InvalidMeasurementError) as caught:
        Volt(12.505).int_in(CENTIVOLT)
    assert str(caught.value) == (
        "12.505 V is 2501/2 cV, which is not a whole number of cV."
    )
    with pytest.raises(InvalidMeasurementError, match="not a whole number"):
        Millisecond(1).int_in(SECOND)


def test_the_unit_of_the_value_does_not_decide() -> None:
    assert Millisecond(1000).int_in(SECOND) == 1
