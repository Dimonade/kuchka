"""The units of a vector, and what NumPy and plain numbers may do with one."""

from __future__ import annotations

import operator

import pytest

from kuchka import Ampere
from kuchka import Length
from kuchka import Metre
from kuchka import Millimetre
from kuchka import Power
from kuchka import Vector2
from kuchka import Vector3
from kuchka import Volt
from kuchka.errors import InvalidConversionError
from kuchka.errors import InvalidMeasurementError
from kuchka.units import METRE
from kuchka.units import MILLIMETRE
from kuchka.units import SECOND
from tests.support.libraries import require_or_skip

VECTOR = Vector2(Metre(1), Metre(2))


def test_a_vector_converts_like_its_components():
    shown = VECTOR.to(MILLIMETRE)
    assert shown == VECTOR
    assert shown.unit == MILLIMETRE
    assert shown.x == Millimetre(1000)
    assert VECTOR.float_in(MILLIMETRE) == (1000.0, 2000.0)
    assert VECTOR.format_parts(".1f") == (("1.0", "2.0"), "m")


def test_a_unit_of_another_quantity_is_refused():
    with pytest.raises(InvalidConversionError):
        VECTOR.to(SECOND)
    with pytest.raises(InvalidConversionError):
        VECTOR.float_in(SECOND)


@pytest.mark.parametrize("operation", [operator.add, operator.sub])
def test_a_plain_number_in_a_sum_raises_as_with_a_quantity(operation):
    for left, right in ((VECTOR, 2), (2, VECTOR)):
        with pytest.raises(InvalidMeasurementError):
            operation(left, right)


@pytest.mark.parametrize(
    "operation", [operator.lt, operator.le, operator.gt, operator.ge]
)
@pytest.mark.parametrize("other", [VECTOR, Metre(1), 0])
def test_a_vector_has_no_order_from_either_side(operation, other):
    for left, right in ((VECTOR, other), (other, VECTOR)):
        with pytest.raises(TypeError, match="no order"):
            operation(left, right)


def test_a_vector_scales_by_any_quantity_its_components_scale_by():
    volts = Vector3(Volt(1), Volt(2), Volt(3))
    for product in (volts * Ampere(2), Ampere(2) * volts):
        assert product == Vector3(
            *(Power.of(x, Power.canonical_unit) for x in (2, 4, 6))
        )


@pytest.mark.parametrize(
    "function", ["max", "min", "sum", "mean", "median", "asarray", "sort"]
)
def test_numpy_functions_refuse_a_vector(function):
    require_or_skip("numpy")
    import numpy as np

    with pytest.raises(TypeError):
        getattr(np, function)(VECTOR)


def test_an_integer_array_builds_a_vector():
    require_or_skip("numpy")
    import numpy as np

    built = Vector2.of(Length, np.array([1, 2], dtype=np.int16), METRE)
    assert built == VECTOR
