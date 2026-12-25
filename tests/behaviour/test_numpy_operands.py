"""What NumPy does with a quantity or a vector as an operand."""

from __future__ import annotations

import operator

import pytest

from kuchka import Metre
from kuchka import Vector3
from kuchka import Volt
from kuchka.errors import IncompatibleDimensionError
from kuchka.internal.numpy_boundary import ElementwiseContainer
from tests.support.libraries import require_or_skip

require_or_skip("numpy")

import numpy as np

VECTOR = Vector3(Metre(1), Metre(2), Metre(3))
OPERANDS = [Volt(2), VECTOR]


@pytest.mark.parametrize("operand", OPERANDS, ids=["quantity", "vector"])
@pytest.mark.parametrize("dtype", [np.float64, np.float32, np.int16])
@pytest.mark.parametrize("operation", [operator.mul, operator.truediv])
def test_an_array_of_numbers_is_refused_on_both_sides(operand, dtype, operation):
    samples = np.array([1, 2], dtype=dtype)
    for left, right in ((samples, operand), (operand, samples)):
        with pytest.raises(TypeError):
            operation(left, right)


def test_the_refusal_says_why_and_covers_in_place_and_functions():
    samples = np.array([1.0, 2.0])
    with pytest.raises(TypeError, match="one Python object per element"):
        samples *= Volt(2)
    with pytest.raises(TypeError, match="one Python object per element"):
        np.multiply.outer(samples, Volt(2))
    with pytest.raises(TypeError, match="one Python object per element"):
        np.multiply([1.0, 2.0], Volt(2))


@pytest.mark.parametrize("number", [np.float64(3), np.float32(3), np.int64(3)])
def test_a_numpy_number_scales_as_before(number):
    assert number * Volt(2) == Volt(6)


def test_an_array_of_quantities_keeps_its_arithmetic_and_masks():
    readings = np.array([Volt(1), Volt(2)])
    assert list(readings * 2) == [Volt(2), Volt(4)]
    assert list(readings + Volt(1)) == [Volt(2), Volt(3)]
    assert (readings == Volt(1)).tolist() == [True, False]
    assert (readings < Volt(2)).tolist() == [True, False]


def test_a_numpy_function_of_one_quantity_calls_its_method():
    assert np.sqrt(Volt(2) * Volt(2)) == Volt(2)


@pytest.mark.parametrize(
    "operation", [operator.lt, operator.le, operator.gt, operator.ge]
)
def test_an_ordering_gives_the_same_mask_from_both_sides(operation):
    readings = np.array([Volt(1), Volt(2), Volt(3)])
    mirrored = {
        operator.lt: operator.gt,
        operator.le: operator.ge,
        operator.gt: operator.lt,
        operator.ge: operator.le,
    }[operation]
    expected = mirrored(readings, Volt(2)).tolist()
    assert operation(Volt(2), readings).tolist() == expected


@pytest.mark.parametrize("other", [np.array([1.0]), np.float64(1)])
def test_an_ordering_with_plain_numbers_is_refused_from_both_sides(other):
    with pytest.raises(IncompatibleDimensionError):
        operator.lt(Volt(2), other)
    with pytest.raises(IncompatibleDimensionError):
        operator.gt(other, Volt(2))


class _Samples(ElementwiseContainer):
    def __lt__(self, other: object) -> str:
        return "below"

    def __le__(self, other: object) -> str:
        return "at most"

    def __gt__(self, other: object) -> str:
        return "above"

    def __ge__(self, other: object) -> str:
        return "at least"


@pytest.mark.parametrize(
    ("operation", "reflected"),
    [
        (operator.lt, "above"),
        (operator.le, "at least"),
        (operator.gt, "below"),
        (operator.ge, "at most"),
    ],
)
def test_an_ordering_is_left_to_an_elementwise_container(operation, reflected):
    assert operation(Volt(1), _Samples()) == reflected
