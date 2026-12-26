"""What the reductions and comparisons of a `QuantityArray` return."""

from __future__ import annotations

import operator
import sys

import pytest

from kuchka import Ampere
from kuchka import Current
from kuchka import Millivolt
from kuchka import Volt
from kuchka import Voltage
from kuchka.errors import IncompatibleDimensionError
from kuchka.errors import InvalidMeasurementError
from kuchka.units import AMPERE
from kuchka.units import MILLIVOLT
from kuchka.units import VOLT
from tests.support.libraries import require_or_skip

require_or_skip("numpy")

import numpy as np

from kuchka.numpy import QuantityArray

SAMPLES = np.random.default_rng(478).normal(3.3, 0.05, 1001)
REDUCTIONS = {
    "min": np.min,
    "max": np.max,
    "sum": np.sum,
    "mean": np.mean,
    "std": np.std,
    "rms": lambda data: np.sqrt(np.mean(np.square(data))),
    "peak_to_peak": np.ptp,
}
ORDERINGS = [operator.lt, operator.le, operator.gt, operator.ge]
COMPARISONS = [*ORDERINGS, operator.eq, operator.ne]
MIRRORED = {
    operator.lt: operator.gt,
    operator.le: operator.ge,
    operator.gt: operator.lt,
    operator.ge: operator.le,
    operator.eq: operator.eq,
    operator.ne: operator.ne,
}


def volts(*samples: float) -> QuantityArray[Voltage]:
    return QuantityArray.of(Voltage, list(samples), VOLT)


@pytest.mark.parametrize("name", REDUCTIONS)
def test_a_reduction_is_the_quantity_of_what_numpy_returns(name):
    samples = SAMPLES * 1000
    array = QuantityArray.of(Voltage, samples, MILLIVOLT)
    result = getattr(array, name)()
    assert result == Voltage.of(float(REDUCTIONS[name](samples)), MILLIVOLT)
    assert result.unit == MILLIVOLT


def test_the_positions_of_the_extremes():
    array = volts(2, 1, 3, 1, 3)
    assert (array.argmin(), array.argmax()) == (1, 2)


@pytest.mark.parametrize("name", [*REDUCTIONS, "argmin", "argmax"])
def test_an_empty_array_has_no_reduction(name):
    with pytest.raises(InvalidMeasurementError, match="empty"):
        getattr(volts(), name)()


@pytest.mark.parametrize("name", [*REDUCTIONS, "argmin", "argmax"])
def test_a_nan_is_never_reduced_away(name):
    array = QuantityArray.of(Voltage, [1, np.nan], VOLT, allow_nonfinite=True)
    with pytest.raises(InvalidMeasurementError, match="sample 1 "):
        getattr(array, name)()


def test_a_sum_beyond_the_floats_is_refused():
    with pytest.raises(InvalidMeasurementError):
        volts(1e308, 1e308).sum()


@pytest.mark.parametrize("operation", COMPARISONS)
def test_a_comparison_is_a_mask_from_both_sides(operation):
    array = QuantityArray.of(Voltage, [1, 2, 3], MILLIVOLT)
    expected = operation(np.array([1, 2, 3]), 2).tolist()
    assert operation(array, Millivolt(2)).tolist() == expected
    assert MIRRORED[operation](Millivolt(2), array).tolist() == expected
    other = QuantityArray.of(Voltage, [2, 2, 2], MILLIVOLT)
    assert operation(array, other).tolist() == expected


@pytest.mark.parametrize("operation", COMPARISONS)
@pytest.mark.parametrize(
    "other",
    [
        Ampere(1),
        QuantityArray.of(Current, [1], AMPERE),
        1,
        np.float64(1),
        np.array([1.0]),
    ],
    ids=["quantity", "array", "int", "numpy-number", "numpy-array"],
)
def test_a_comparison_with_anything_else_raises_from_both_sides(operation, other):
    with pytest.raises(IncompatibleDimensionError):
        operation(volts(1), other)
    with pytest.raises(IncompatibleDimensionError):
        operation(other, volts(1))


@pytest.mark.parametrize("operation", COMPARISONS)
def test_arrays_of_two_lengths_do_not_broadcast(operation):
    with pytest.raises(ValueError, match="samples"):
        operation(volts(1, 2), volts(1))


def test_equality_with_what_is_no_measurement_is_false():
    assert (volts(1) == None) is False  # noqa: E711
    assert (volts(1) != "1 V") is True


def test_closeness_is_inclusive_and_refuses_what_a_scalar_refuses():
    array = volts(1, 1.5, 2)
    assert array.is_close(Volt(1), tolerance=Volt(0.5)).tolist() == [True, True, False]
    with pytest.raises(InvalidMeasurementError):
        array.is_close(Volt(1), tolerance=Ampere(1))
    with pytest.raises(InvalidMeasurementError):
        array.is_close(Volt(1), tolerance=Volt(-1))


KIBIBYTE = 1024
"""Far less than one object for each sample."""


def test_reductions_make_no_object_for_each_sample():
    array = QuantityArray.from_canonical(Voltage, np.ones(1_000_000), copy=False)
    before = sys.getallocatedblocks()
    results = [getattr(array, name)() for name in REDUCTIONS]
    mask = array > Volt(0)
    assert sys.getallocatedblocks() - before < KIBIBYTE
    assert len(results) == len(REDUCTIONS)
    assert mask.dtype == bool
