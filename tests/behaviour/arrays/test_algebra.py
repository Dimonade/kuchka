"""Sums, products, and powers of a `QuantityArray`, and what they refuse."""

from __future__ import annotations

import operator
import tracemalloc
from typing import Any

import pytest

from kuchka import Ampere
from kuchka import Current
from kuchka import Energy
from kuchka import Metre
from kuchka import Millivolt
from kuchka import Percent
from kuchka import Time
from kuchka import Velocity
from kuchka import Volt
from kuchka import Voltage
from kuchka.errors import AmbiguousKindError
from kuchka.errors import DivisionByZeroError
from kuchka.errors import IncompatibleDimensionError
from kuchka.errors import InvalidMeasurementError
from kuchka.units import AMPERE
from kuchka.units import JOULE
from kuchka.units import METRE_PER_SECOND
from kuchka.units import MILLIAMPERE
from kuchka.units import MILLIVOLT
from kuchka.units import VOLT
from tests.support.libraries import require_or_skip

require_or_skip("numpy")

import numpy as np

from kuchka.numpy import QuantityArray

SUMS = [operator.add, operator.sub]


def millivolts(*samples: float) -> QuantityArray[Voltage]:
    return QuantityArray.of(Voltage, list(samples), MILLIVOLT)


@pytest.mark.parametrize("operation", SUMS)
def test_a_sum_is_shown_in_the_unit_of_the_left_operand(operation):
    array = millivolts(10, 20)
    volts = QuantityArray.of(Voltage, [1, 2], VOLT)
    for left, right in ((array, volts), (volts, array), (array, Volt(1))):
        result = operation(left, right)
        assert result.unit == left.unit
        assert not result.canonical.flags.writeable
    mirrored = operation(Volt(1), array)
    assert mirrored.unit == VOLT
    assert mirrored[0] == operation(Volt(1), Millivolt(10))


def test_negation_and_absolute_value_keep_the_type_and_unit():
    array = millivolts(-3, 4)
    assert (-array).canonical.tolist() == [0.003, -0.004]
    assert abs(array).canonical.tolist() == [0.003, 0.004]
    assert abs(array).unit == MILLIVOLT


@pytest.mark.parametrize("operation", SUMS)
@pytest.mark.parametrize("other", [Ampere(1), QuantityArray.of(Current, [1], AMPERE)])
def test_only_the_same_quantity_is_added(operation, other):
    for left, right in ((millivolts(1), other), (other, millivolts(1))):
        with pytest.raises(IncompatibleDimensionError):
            operation(left, right)


@pytest.mark.parametrize(
    "operation", [*SUMS, operator.mul, operator.truediv], ids=lambda f: f.__name__
)
def test_arrays_of_two_lengths_do_not_broadcast(operation):
    with pytest.raises(ValueError, match="samples"):
        operation(millivolts(1, 2), millivolts(1))


@pytest.mark.parametrize("number", [np.float64(2), np.float32(2), np.int64(2)])
def test_a_numpy_number_scales_from_both_sides(number):
    for result in (millivolts(3) * number, number * millivolts(3)):
        assert result.canonical.tolist() == [0.006]


def test_a_proportion_scales():
    for result in (millivolts(4) * Percent(50), Percent(50) * millivolts(4)):
        assert result[0] == Millivolt(2)


def test_a_dimensionless_quotient_uses_both_units():
    milliamps = QuantityArray.of(Current, [500], MILLIAMPERE)
    amps = QuantityArray.of(Current, [2], AMPERE)
    assert (milliamps / amps).canonical.tolist() == [0.25]


def test_a_contested_pair_raises_as_the_scalars_do():
    energy = QuantityArray.of(Energy, [1], JOULE)
    speed = QuantityArray.of(Velocity, [1], METRE_PER_SECOND)
    with pytest.raises(AmbiguousKindError, match="Momentum, Impulse"):
        energy / speed


@pytest.mark.parametrize("exponent", [0, 1, 5, 2.0, -1, True])
def test_the_exponents_are_two_to_four(exponent):
    with pytest.raises(TypeError, match="2, 3, or 4"):
        millivolts(1) ** exponent


@pytest.mark.parametrize(
    "divide",
    [
        lambda a: a / a,
        lambda a: Volt(2) / a,
        lambda a: a / Volt(0),
        lambda a: a / 0,
    ],
    ids=["array", "under-a-quantity", "zero-quantity", "zero"],
)
def test_a_division_by_zero_raises(divide):
    with pytest.raises(DivisionByZeroError):
        divide(millivolts(1, 0))


def test_a_division_by_zero_names_the_sample():
    with pytest.raises(DivisionByZeroError, match="cannot divide 7 mV by 0 mV"):
        millivolts(1, 7) / millivolts(1, 0)


@pytest.mark.parametrize("bad", [np.nan, np.inf])
def test_a_kept_sample_does_not_hide_a_division_by_zero(bad):
    kept = QuantityArray.of(Voltage, [bad], VOLT, allow_nonfinite=True)
    with pytest.raises(DivisionByZeroError):
        kept / millivolts(0)


def test_a_kept_nan_propagates_and_an_undefined_result_raises():
    kept = QuantityArray.of(Voltage, [np.nan, np.inf], VOLT, allow_nonfinite=True)
    assert np.isnan((kept * 2).canonical[0])
    with pytest.raises(InvalidMeasurementError, match="subtract"):
        kept - kept


@pytest.mark.parametrize(
    "overflow",
    [
        lambda a: a * 10,
        lambda a: a + a,
        lambda a: a * a,
        lambda a: a**2,
        lambda a: a * 10**400,
    ],
    ids=["number", "sum", "product", "power", "beyond-float"],
)
def test_a_result_beyond_the_floats_raises(overflow):
    array = QuantityArray.of(Voltage, [1.5e308], VOLT)
    with pytest.raises(InvalidMeasurementError):
        overflow(array)


def test_a_coherent_product_is_one_multiplication_into_one_buffer(monkeypatch):
    volts = QuantityArray.from_canonical(Voltage, np.ones(1_000_000))
    amps = QuantityArray.from_canonical(Current, np.ones(1_000_000))
    calls = []
    multiply = np.multiply

    def counted(*args: Any, **kwargs: Any) -> Any:  # noqa: ANN401
        calls.append(args)
        return multiply(*args, **kwargs)

    monkeypatch.setattr(np, "multiply", counted)
    tracemalloc.start()
    try:
        power = volts * amps
        _, peak = tracemalloc.get_traced_memory()
    finally:
        tracemalloc.stop()
    assert len(calls) == 1
    assert power.nbytes <= peak < 1.5 * power.nbytes


def test_a_quantity_beside_an_array_gives_arrays():
    lengths = QuantityArray.from_canonical(type(Metre(1)), [6.0])
    assert (lengths / Time.of(2, Time.canonical_unit))[0] == Velocity.of(
        3, METRE_PER_SECOND
    )


@pytest.mark.parametrize("operation", SUMS)
@pytest.mark.parametrize("number", [0, 2.5, np.float64(1), np.int16(1)])
def test_a_plain_number_in_a_sum_raises_as_with_a_quantity(operation, number):
    for left, right in ((millivolts(1), number), (number, millivolts(1))):
        with pytest.raises(InvalidMeasurementError, match="plain number"):
            operation(left, right)


@pytest.mark.parametrize("operation", [operator.floordiv, operator.mod, divmod])
def test_there_is_no_floor_of_floats(operation):
    array = millivolts(3)
    for left, right in ((array, Millivolt(1)), (Millivolt(1), array), (array, array)):
        with pytest.raises(TypeError, match="step boundary"):
            operation(left, right)


def test_an_array_has_no_unary_plus_as_a_quantity_has_none():
    with pytest.raises(TypeError):
        +millivolts(1)
