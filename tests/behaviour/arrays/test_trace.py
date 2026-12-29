"""The exact grid of a `Trace`, and what a trace does and refuses."""

from __future__ import annotations

import copy
import operator
import pickle
import sys
from fractions import Fraction

import pytest
from hypothesis import given
from hypothesis import strategies as st

from kuchka import Ampere
from kuchka import Current
from kuchka import Frequency
from kuchka import Hertz
from kuchka import Microsecond
from kuchka import Millisecond
from kuchka import Millivolt
from kuchka import Ohm
from kuchka import Percent
from kuchka import SampleRate
from kuchka import Second
from kuchka import Volt
from kuchka import Voltage
from kuchka.errors import GridMismatchError
from kuchka.errors import IncompatibleDimensionError
from kuchka.errors import InvalidMeasurementError
from kuchka.units import HERTZ
from kuchka.units import MILLIVOLT
from kuchka.units import VOLT
from tests.support.libraries import require_or_skip

require_or_skip("numpy")

import numpy as np

from kuchka.numpy import QuantityArray
from kuchka.numpy import Trace

# 3 Sa/s: its period is no binary float, so a float grid drifts.
THIRD = SampleRate.of(3, HERTZ)


def samples(count: int = 10) -> QuantityArray[Voltage]:
    return QuantityArray.of(Voltage, list(range(count)), MILLIVOLT)


def trace(count: int = 10, start: int = -2) -> Trace[Voltage]:
    return Trace.at_rate(samples(count), THIRD, start=Second(start))


@given(
    rate=st.integers(1, 10**9),
    start=st.fractions(-1000, 1000),
    index=st.integers(0, 999_999),
)
def test_the_time_of_a_sample_leads_back_to_it(rate, start, index):
    record = Trace.at_rate(
        QuantityArray.from_canonical(Voltage, np.zeros(1_000_000), copy=False),
        SampleRate.of(rate, HERTZ),
        start=Second(start),
    )
    assert record.index_at(record.time_at(index)) == index
    for rounding in ("floor", "ceil", "nearest"):
        assert record.index_at(record.time_at(index), rounding=rounding) == index


def test_the_grid_is_exact():
    record = trace()
    assert record.time_at(1) == Second(Fraction(-5, 3))
    assert record.time_at(-1) == Second(1)
    assert record.duration == Second(Fraction(10, 3))
    assert record.sample_rate == THIRD
    assert record.sampling_period.value_in(
        type(record.sampling_period).canonical_unit
    ) == Fraction(1, 3)


def test_the_start_is_zero_in_the_unit_of_the_period():
    record = Trace.at_interval(samples(), Millisecond(2).to_sampling_period())
    assert record.start == Second(0)
    assert record.start.unit == record.sampling_period.unit


@pytest.mark.parametrize(
    ("rounding", "index"), [("floor", 1), ("ceil", 2), ("nearest", 2)]
)
def test_a_time_between_two_samples_is_rounded_as_said(rounding, index):
    record = trace(start=0)
    halfway = Second(Fraction(1, 2))
    assert record.index_at(halfway, rounding=rounding) == index
    with pytest.raises(InvalidMeasurementError, match="no sample is at"):
        record.index_at(halfway)


@pytest.mark.parametrize(
    ("time", "rounding"),
    [(Second(-3), "exact"), (Second(2), "exact"), (Second(1), "ceil")],
)
def test_a_time_outside_the_record_raises(time, rounding):
    record = trace(count=3, start=0)
    with pytest.raises(IndexError, match="outside the record"):
        record.index_at(time, rounding=rounding)
    with pytest.raises(IndexError):
        record.time_at(3)


@pytest.mark.parametrize("key", [slice(2, 7), slice(None, None, 3), slice(-4, None)])
def test_a_part_of_a_record_keeps_the_time_of_each_sample(key):
    record = trace()
    part = record[key]
    kept = range(len(record))[key]
    assert len(part) == len(kept)
    for mine, theirs in enumerate(kept):
        assert part.time_at(mine) == record.time_at(theirs)
        assert part[mine] == record[theirs]
    assert np.shares_memory(part.float_in(MILLIVOLT), record.float_in(MILLIVOLT))


def test_a_window_is_half_open_and_lies_inside_the_record():
    record = trace(count=9, start=0)
    window = record.between(Second(1), Second(2))
    assert [window.time_at(i) for i in range(len(window))] == [
        record.time_at(i) for i in (3, 4, 5)
    ]
    assert len(record.between(Second(0), record.duration)) == len(record)
    for begin, end in ((Second(-1), Second(1)), (Second(0), Second(4))):
        with pytest.raises(IndexError, match="outside the record"):
            record.between(begin, end)
    with pytest.raises(ValueError, match="before it begins"):
        record.between(Second(2), Second(1))


def test_the_times_are_the_exact_ones_rounded_once():
    record = Trace.at_rate(samples(1000), THIRD, start=Microsecond(-7))
    times = record.times()
    assert times.unit == record.start.unit
    for index in range(0, 1000, 37):
        assert times[index] == times.kind.of(
            float(record.time_at(index).value_in(times.unit)), times.unit
        )


@pytest.mark.parametrize("operation", [operator.add, operator.sub])
def test_traces_on_one_grid_add_and_take_an_offset(operation):
    record = trace()
    for left, right in ((record, record), (record, Volt(1)), (Volt(1), record)):
        result = operation(left, right)
        assert result.time_at(3) == record.time_at(3)
        a = left[3] if isinstance(left, Trace) else left
        b = right[3] if isinstance(right, Trace) else right
        assert result.samples.is_close(result.samples, tolerance=Volt(0)).all()
        assert result[3].is_close(operation(a, b), tolerance=Millivolt(1e-9))


@pytest.mark.parametrize(
    "other",
    [
        trace(count=9),
        trace(start=-1),
        Trace.at_rate(samples(), SampleRate.of(4, HERTZ), start=Second(-2)),
    ],
    ids=["length", "start", "rate"],
)
@pytest.mark.parametrize("operation", [operator.add, operator.sub])
def test_two_grids_do_not_mix(operation, other):
    with pytest.raises(GridMismatchError):
        operation(trace(), other)


def test_the_same_grid_written_in_two_ways_is_one_grid():
    interval = Millisecond(1).to_sampling_period()
    by_interval = Trace.at_interval(samples(), interval)
    by_rate = Trace.at_rate(samples(), SampleRate.of(1000, HERTZ))
    assert len(by_interval + by_rate) == len(by_rate)


@pytest.mark.parametrize(
    "scale",
    [
        lambda t: t * 2,
        lambda t: 2 * t,
        lambda t: t * Percent(200),
        lambda t: t / 0.5,
        lambda t: np.float64(2) * t,
    ],
)
def test_a_trace_scales(scale):
    record = trace()
    assert scale(record)[3] == Millivolt(6)


@pytest.mark.parametrize(
    "use",
    [
        lambda t: t == t,  # noqa: PLR0124 -- two traces is what is asked
        lambda t: t != t,  # noqa: PLR0124
        lambda t: t == Volt(1),
        lambda t: Volt(1) == t,
        lambda t: t.samples == t,
        lambda t: t > Volt(1),
        lambda t: Volt(1) > t,
        lambda t: t.samples > t,
        bool,
        hash,
        list,
        reversed,
        np.asarray,
        np.max,
        lambda t: t * t,
        lambda t: t / t,
        lambda t: t * t.samples,
        lambda t: t + t.samples,
        lambda t: t.samples + t,
        lambda t: np.ones(10) * t,
        lambda t: t[np.ones(10, dtype=bool)],
        lambda t: t[[1, 2]],
    ],
)
def test_what_a_trace_refuses(use):
    with pytest.raises(TypeError):
        use(trace())


def test_what_is_no_measurement_is_unequal():
    assert (trace() == None) is False  # noqa: E711
    assert (trace() != "trace") is True


def test_another_quantity_is_not_added():
    with pytest.raises(IncompatibleDimensionError):
        trace() + Ampere(1)


def test_a_trace_does_not_run_backwards():
    with pytest.raises(ValueError, match="backwards"):
        trace()[::-1]


@pytest.mark.parametrize("rate", [SampleRate.of(0, HERTZ), SampleRate.of(-1, HERTZ)])
def test_a_rate_is_above_zero(rate):
    with pytest.raises(InvalidMeasurementError):
        Trace.at_rate(samples(), rate)


@pytest.mark.parametrize(
    "build",
    [
        lambda: Trace.at_rate(samples(), Hertz(1)),
        lambda: Trace.at_rate(samples(), Frequency.of(1, HERTZ)),
        lambda: Trace.at_interval(samples(), Second(1)),
        lambda: Trace.at_rate([1.0], THIRD),
        lambda: Trace.at_rate(samples(), THIRD, start=0),
        Trace,
    ],
    ids=["hertz", "frequency", "time", "list", "number-start", "call"],
)
def test_each_part_of_a_trace_has_its_own_type(build):
    with pytest.raises(TypeError):
        build()


def test_other_samples_go_on_the_same_grid():
    record = trace()
    amps = QuantityArray.of(Current, [1] * 10, Ampere(1).unit)
    power = record.with_samples(record.samples * amps)
    assert power.time_at(3) == record.time_at(3)
    assert power.kind.__name__ == "Power"
    with pytest.raises(GridMismatchError, match="10 samples"):
        record.with_samples(amps[:3])


def test_the_samples_convert_and_the_grid_stays():
    record = trace().to(VOLT)
    assert record.unit == VOLT
    assert record.kind is Voltage
    assert record.time_at(0) == Second(-2)


@pytest.mark.parametrize(
    "duplicate", [copy.copy, copy.deepcopy, lambda t: pickle.loads(pickle.dumps(t))]
)
def test_a_copy_keeps_the_grid(duplicate):
    record = duplicate(trace())
    assert record.time_at(1) == Second(Fraction(-5, 3))
    assert record.samples.float_in(MILLIVOLT).tolist() == list(range(10))


def test_a_trace_is_immutable_and_small():
    record = trace(count=100_000)
    with pytest.raises(AttributeError):
        record._start = Second(0)  # noqa: SLF001
    before = sys.getallocatedblocks()
    part = record[10:]
    assert sys.getallocatedblocks() - before < 100  # noqa: PLR2004
    assert sys.getsizeof(part) < 1024  # noqa: PLR2004


def test_one_quantity_on_the_other_side_keeps_the_grid():
    record = trace()
    for result in (record * Ampere(2), Ampere(2) * record):
        assert result.kind.__name__ == "Power"
        assert result.time_at(3) == record.time_at(3)
        assert result[3] == record[3] * Ampere(2)
    assert (record / Ohm(2))[4] == record[4] / Ohm(2)
    assert (Volt(1) / record[1:])[0] == Volt(1) / record[1]
    assert (record**2)[3] == record[3] ** 2


def test_a_result_of_plain_numbers_is_not_a_trace():
    cycles = Trace.at_rate(QuantityArray.of(Frequency, [1, 2], HERTZ), THIRD)
    with pytest.raises(TypeError, match="plain number"):
        cycles * Second(1)
