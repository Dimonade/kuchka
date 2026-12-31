"""`Uncertain` beside NumPy, ordering, and code that reads numbers."""

from __future__ import annotations

import operator
from fractions import Fraction
from typing import Any

import pytest

from kuchka import Celsius
from kuchka import DeltaCelsius
from kuchka import IncompatibleDimensionError
from kuchka import InvalidConversionError
from kuchka import Millivolt
from kuchka import Volt
from kuchka.uncertainty import plus_minus
from kuchka.units import AMPERE
from kuchka.units import FAHRENHEIT
from kuchka.units import MILLIVOLT

READING = plus_minus(Volt(5), Millivolt(10))
ORDERINGS = (operator.lt, operator.le, operator.gt, operator.ge)


@pytest.mark.parametrize("compare", ORDERINGS)
@pytest.mark.parametrize("other", [Volt(6), READING, 6], ids=["quantity", "u", "int"])
def test_an_ordering_names_the_bounds_from_either_side(
    compare: Any,  # noqa: ANN401
    other: object,
) -> None:
    for left, right in ((READING, other), (other, READING)):
        with pytest.raises(TypeError, match="upper_bound"):
            compare(left, right)


@pytest.mark.parametrize(
    "operation", [operator.add, operator.sub, operator.mul, operator.truediv]
)
def test_arithmetic_with_an_array_of_numbers_is_refused(
    operation: Any,  # noqa: ANN401
) -> None:
    np = pytest.importorskip("numpy")
    samples = np.array([1.0, 2.0])
    for left, right in ((READING, samples), (samples, READING)):
        with pytest.raises(TypeError, match="array"):
            operation(left, right)


def test_a_numpy_number_scales_like_a_number() -> None:
    np = pytest.importorskip("numpy")
    doubled = plus_minus(Volt(10), Millivolt(20))
    assert np.float64(2) * READING == doubled
    assert READING * np.int64(2) == doubled


def test_value_and_uncertainty_are_read_in_one_unit() -> None:
    assert READING.value_in(MILLIVOLT) == (Fraction(5000), Fraction(10))
    assert READING.float_in(MILLIVOLT) == (5000.0, 10.0)


def test_the_uncertainty_of_a_point_is_scaled_and_not_offset() -> None:
    reading = plus_minus(Celsius(20), DeltaCelsius(1))
    assert reading.float_in(FAHRENHEIT) == (68.0, 1.8)


def test_a_unit_of_another_type_is_refused() -> None:
    with pytest.raises(InvalidConversionError):
        READING.float_in(AMPERE)


def test_is_close_asks_both_parts() -> None:
    near = plus_minus(Volt(5.001), Millivolt(10))
    wider = plus_minus(Volt(5), Millivolt(13))
    assert READING.is_close(near, tolerance=Millivolt(2))
    assert not READING.is_close(wider, tolerance=Millivolt(2))


def test_is_close_refuses_an_exact_quantity_and_another_type() -> None:
    with pytest.raises(TypeError, match="nominal"):
        READING.is_close(Volt(5), tolerance=Millivolt(2))  # type: ignore[arg-type]  # ty: ignore[invalid-argument-type]
    temperature = plus_minus(Celsius(20), DeltaCelsius(1))
    with pytest.raises(IncompatibleDimensionError):
        READING.is_close(temperature, tolerance=Millivolt(2))  # type: ignore[arg-type]  # ty: ignore[invalid-argument-type]
