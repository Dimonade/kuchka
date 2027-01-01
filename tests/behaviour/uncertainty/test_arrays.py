"""`UncertainArray`: the arithmetic of `Uncertain`, sample by sample."""

from __future__ import annotations

import math
import operator
import pickle
from typing import Any

import pytest

from kuchka import Ampere
from kuchka import InvalidMeasurementError
from kuchka import Millivolt
from kuchka import Percent
from kuchka import UnrepresentableDimensionError
from kuchka import Volt
from kuchka.quantities import Current
from kuchka.quantities import Voltage
from kuchka.uncertainty import plus_minus
from kuchka.units import AMPERE
from kuchka.units import MILLIVOLT
from kuchka.units import VOLT

np = pytest.importorskip("numpy")

from kuchka.numpy import QuantityArray
from kuchka.numpy.uncertain_array import UncertainArray

SAMPLES = QuantityArray.of(Voltage, [1000, -2000], MILLIVOLT)
CURRENTS = QuantityArray.of(Current, [1.5, 4], AMPERE)
READING = UncertainArray(SAMPLES, Millivolt(10))
CURRENT = UncertainArray(CURRENTS, Ampere(0.25))
BINARY = (operator.add, operator.sub, operator.mul, operator.truediv)


def _agrees(array: Any, scalars: list[Any]) -> None:  # noqa: ANN401
    values, spreads = array.float_in(array.unit)
    for index, scalar in enumerate(scalars):
        value, spread = scalar.float_in(array.unit)
        assert array.kind is type(scalar.nominal)
        assert math.isclose(values[index], value, rel_tol=1e-12, abs_tol=1e-15)
        assert math.isclose(spreads[index], spread, rel_tol=1e-12, abs_tol=1e-15)


OTHERS = [
    Volt(3),
    plus_minus(Volt(3), Millivolt(50)),
    plus_minus(Percent(50), Percent(1)),
    plus_minus(Ampere(2), Ampere(0.1)),
    CURRENT,
    3,
]


@pytest.mark.parametrize("operation", BINARY)
@pytest.mark.parametrize("other", OTHERS, ids=repr)
def test_each_sample_is_the_scalar_operation(
    operation: Any,  # noqa: ANN401
    other: Any,  # noqa: ANN401
) -> None:
    for left, right in ((READING, other), (other, READING)):
        samples = [
            operand[0] if operand is READING or operand is CURRENT else operand
            for operand in (left, right)
        ]
        try:
            operation(*samples)
        except Exception as refused:  # noqa: BLE001 -- the array refuses alike
            with pytest.raises(type(refused)):
                operation(left, right)
            continue
        scalars = [
            operation(
                *(
                    operand[i] if operand is READING or operand is CURRENT else operand
                    for operand in (left, right)
                )
            )
            for i in range(2)
        ]
        _agrees(operation(left, right), scalars)


def test_a_power_is_the_scalar_power() -> None:
    _agrees(READING**2, [READING[i] ** 2 for i in range(2)])


@pytest.mark.parametrize("array", [SAMPLES, READING])
def test_array_powers_need_a_registered_dimension(array) -> None:
    with pytest.raises(UnrepresentableDimensionError):
        operator.pow(array, 3)


@pytest.mark.parametrize("exponent", [0, 1, 5, True])
@pytest.mark.parametrize("array", [SAMPLES, READING])
def test_array_powers_refuse_exponents_outside_two_to_four(array, exponent) -> None:
    with pytest.raises(TypeError):
        operator.pow(array, exponent)


@pytest.mark.parametrize("samples", [SAMPLES, SAMPLES[:0]])
def test_from_exact_reuses_samples_and_adds_zero_uncertainty(samples) -> None:
    lifted = UncertainArray.from_exact(samples)
    assert lifted.nominal is samples
    assert lifted.uncertainty.kind is samples.kind
    assert lifted.unit == lifted.uncertainty.unit == samples.unit
    assert lifted.uncertainty.float_in(samples.unit).tolist() == [0] * len(samples)


@pytest.mark.parametrize("operation", BINARY)
def test_lifted_samples_match_uncertain_scalar_arithmetic_in_both_orders(
    operation,
) -> None:
    lifted = UncertainArray.from_exact(SAMPLES)
    calibration = plus_minus(Volt(3), Millivolt(50))
    for left, right in ((lifted, calibration), (calibration, lifted)):
        with pytest.raises(TypeError):
            operation(
                SAMPLES if left is lifted else left,
                SAMPLES if right is lifted else right,
            )
        expected = [
            operation(
                lifted[i] if left is lifted else left,
                lifted[i] if right is lifted else right,
            )
            for i in range(len(lifted))
        ]
        _agrees(operation(left, right), expected)


def test_a_shared_error_does_not_average_out() -> None:
    samples = QuantityArray.of(Voltage, [1000] * 4, MILLIVOLT)
    reading = UncertainArray(samples, Millivolt(8))
    assert reading.mean(correlated=False) == plus_minus(Volt(1), Millivolt(4))
    assert reading.mean(correlated=True) == plus_minus(Volt(1), Millivolt(8))
    assert reading.sum(correlated=False) == plus_minus(Volt(4), Millivolt(16))
    assert reading.sum(correlated=True) == plus_minus(Volt(4), Millivolt(32))


def test_a_bound_gives_a_mask() -> None:
    assert (READING.upper_bound(k=2) < Millivolt(1019)).tolist() == [False, True]


@pytest.mark.parametrize("compare", [operator.lt, operator.gt, operator.eq])
def test_a_comparison_names_the_bounds(compare: Any) -> None:  # noqa: ANN401
    for left, right in ((READING, Volt(1)), (Volt(1), READING)):
        with pytest.raises(TypeError, match=r"bound|nominal"):
            compare(left, right)


def test_plus_minus_names_the_array_class() -> None:
    with pytest.raises(InvalidMeasurementError, match="UncertainArray"):
        plus_minus(SAMPLES, Millivolt(1))  # type: ignore[call-overload]  # ty: ignore[no-matching-overload]


def test_a_negative_uncertainty_is_refused() -> None:
    with pytest.raises(InvalidMeasurementError):
        UncertainArray(SAMPLES, Millivolt(-1))


def test_an_array_pickles_and_converts() -> None:
    copy = pickle.loads(pickle.dumps(READING))
    assert copy.nominal.float_in(VOLT).tolist() == [1.0, -2.0]
    assert READING.to(VOLT).float_in(VOLT)[1].tolist() == [0.01, 0.01]
