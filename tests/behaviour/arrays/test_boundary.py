"""How samples enter a `QuantityArray`, how they leave it, and what it refuses."""

from __future__ import annotations

import copy
import pickle
import sys
from fractions import Fraction

import pytest

from kuchka import Angle
from kuchka import Length
from kuchka import Millivolt
from kuchka import Temperature
from kuchka import Volt
from kuchka import Voltage
from kuchka.errors import InvalidConversionError
from kuchka.errors import InvalidMeasurementError
from kuchka.quantities.base import LinearQuantity
from kuchka.units import AMPERE
from kuchka.units import INCH
from kuchka.units import KILOVOLT
from kuchka.units import MICROVOLT
from kuchka.units import MILLIVOLT
from kuchka.units import VOLT
from tests.support.libraries import require_or_skip

require_or_skip("numpy")

import numpy as np

from kuchka.numpy import QuantityArray


def volts(*samples: float) -> QuantityArray[Voltage]:
    return QuantityArray.of(Voltage, list(samples), VOLT)


def test_the_array_owns_a_copy_that_cannot_be_unlocked():
    samples = np.array([1.0, 2.0])
    array = QuantityArray.from_canonical(Voltage, samples)
    samples[0] = 9
    assert array[0] == Volt(1)
    for view in (array.canonical, array.float_in(MILLIVOLT), array[:1].canonical):
        with pytest.raises(ValueError, match="read-only"):
            view[0] = 9
    with pytest.raises(ValueError, match="WRITEABLE"):
        array.canonical.flags.writeable = True


def test_a_borrowed_buffer_is_shared_and_read_only_through_the_array():
    samples = np.array([1.0, 2.0, 3.0, 4.0])
    array = QuantityArray.from_canonical(Voltage, samples[::2], copy=False)
    assert np.shares_memory(array.canonical, samples)
    assert np.shares_memory(array.float_in(VOLT), samples)
    samples[0] = 9
    assert array[0] == Volt(9)
    assert samples.flags.writeable
    with pytest.raises(ValueError, match="read-only"):
        array.canonical[0] = 1


@pytest.mark.parametrize(
    "buffer", [[1.0], np.array([1.0], dtype=np.float32), np.array([1], dtype=">f8")]
)
def test_only_a_float64_array_is_borrowed(buffer):
    with pytest.raises(TypeError, match="borrows"):
        QuantityArray.from_canonical(Voltage, buffer, copy=False)


@pytest.mark.parametrize("bad", [np.nan, np.inf, -np.inf])
def test_a_sample_that_is_not_finite_is_refused_at_its_index(bad):
    with pytest.raises(InvalidMeasurementError, match="sample 2 "):
        volts(1, 2, bad, bad)
    kept = QuantityArray.of(Voltage, [1, bad], VOLT, allow_nonfinite=True)
    assert kept.canonical.size == len([1, bad])
    with pytest.raises(InvalidMeasurementError):
        kept[1]


@pytest.mark.parametrize(
    "buffer",
    [
        [1j],
        [True],
        ["1"],
        [Volt(1)],
        [Fraction(1, 3)],
        np.array([1], dtype="timedelta64[ns]"),
        np.ma.array([1.0, 2.0], mask=[False, True]),
    ],
    ids=["complex", "bool", "text", "quantity", "fraction", "timedelta", "masked"],
)
def test_what_is_no_plain_real_number_is_refused(buffer):
    with pytest.raises(TypeError):
        QuantityArray.of(Voltage, buffer, VOLT)


@pytest.mark.parametrize("buffer", [1.0, [[1.0, 2.0]]])
def test_an_array_has_one_dimension(buffer):
    with pytest.raises(ValueError, match="one dimension"):
        QuantityArray.of(Voltage, buffer, VOLT)


@pytest.mark.parametrize("kind", [Temperature, Angle, LinearQuantity, float])
def test_only_a_linear_quantity_type_makes_an_array(kind):
    with pytest.raises(TypeError, match="linear quantity type"):
        QuantityArray.from_canonical(kind, [1.0])


def test_a_unit_of_another_quantity_is_refused():
    with pytest.raises(InvalidMeasurementError):
        QuantityArray.of(Voltage, [1], AMPERE)
    with pytest.raises(InvalidConversionError):
        volts(1).float_in(AMPERE)
    with pytest.raises(InvalidConversionError):
        volts(1).to(AMPERE)


def test_a_sample_is_a_quantity_in_the_unit_of_the_array():
    array = QuantityArray.of(Voltage, [0.1 + 0.2, 5], MILLIVOLT)
    assert array[1] == Millivolt(5)
    assert array[np.int64(-1)].unit == MILLIVOLT
    assert volts(0.1 + 0.2)[0] == Volt(0.1 + 0.2)


def test_a_slice_is_a_view_and_a_mask_is_a_copy():
    array = volts(1, 2, 3, 4)
    part = array[1:3]
    assert np.shares_memory(part.canonical, array.canonical)
    picked = array[np.array([True, False, False, True])]
    assert picked.canonical.tolist() == [1, 4]
    assert not np.shares_memory(picked.canonical, array.canonical)


@pytest.mark.parametrize("key", [True, 1.0, "a", [0], np.array([0])])
def test_other_keys_are_refused(key):
    with pytest.raises(TypeError, match="indexed by"):
        volts(1, 2)[key]


@pytest.mark.parametrize(
    "use",
    [
        bool,
        iter,
        list,
        reversed,
        hash,
        np.asarray,
        np.mean,
        np.median,
        np.sqrt,
        lambda a: np.concatenate([a, a]),
        lambda a: Volt(1) in a,
        lambda a: np.ones(1) * a,
        lambda a: a * np.ones(1),
        QuantityArray,
    ],
)
def test_the_array_is_no_sequence_and_no_numpy_array(use):
    with pytest.raises(TypeError):
        use(volts(1))


def test_the_array_is_immutable():
    with pytest.raises(AttributeError):
        volts(1)._unit = MILLIVOLT  # noqa: SLF001


@pytest.mark.parametrize(
    "duplicate", [copy.copy, copy.deepcopy, lambda a: pickle.loads(pickle.dumps(a))]
)
def test_a_copy_and_a_pickle_stay_read_only(duplicate):
    array = QuantityArray.of(Voltage, [1, np.nan], MILLIVOLT, allow_nonfinite=True)
    restored = duplicate(array)
    assert restored.unit == MILLIVOLT
    np.testing.assert_array_equal(restored.canonical, array.canonical)
    assert not restored.canonical.flags.writeable


def test_a_long_array_shows_its_ends():
    array = QuantityArray.of(Voltage, np.arange(10), MILLIVOLT)
    assert repr(array) == ("QuantityArray(Voltage, [0, 1, 2, ..., 7, 8, 9] mV, len=10)")
    assert repr(array[:0]) == "QuantityArray(Voltage, [] mV)"


KIBIBYTE = 1024
"""More than the wrapper takes, and far less than one object for each sample."""


def test_a_million_samples_make_no_object_each():
    samples = np.ones(1_000_000)
    before = sys.getallocatedblocks()
    array = QuantityArray.from_canonical(Voltage, samples, copy=False)
    millivolts = array.float_in(MILLIVOLT)
    assert sys.getallocatedblocks() - before < KIBIBYTE
    assert millivolts.dtype == np.float64
    assert sys.getsizeof(array) < KIBIBYTE


@pytest.mark.parametrize("dtype", [np.float64, np.float32, np.int16, np.uint64])
def test_real_numbers_are_stored_as_float64_in_their_unit(dtype):
    array = QuantityArray.of(Voltage, np.array([1500, 250], dtype=dtype), MILLIVOLT)
    assert array.float_in(MILLIVOLT).tolist() == [1500, 250]
    assert array.canonical.tolist() == [1.5, 0.25]
    assert array.unit == MILLIVOLT
    assert array.kind is Voltage
    assert array.nbytes == 2 * np.float64().itemsize


def test_a_buffer_in_any_unit_is_borrowed():
    samples = np.array([1500.0])
    array = QuantityArray.of(Voltage, samples, MILLIVOLT, copy=False)
    assert np.shares_memory(array.float_in(MILLIVOLT), samples)


@pytest.mark.parametrize("scale", [1, -1])
def test_a_conversion_out_of_the_floats_is_refused(scale):
    large = QuantityArray.of(Voltage, [scale * 1e308], KILOVOLT)
    tiny = QuantityArray.of(Voltage, [scale * 5e-324], VOLT)
    for array, unit in ((large, VOLT), (tiny, KILOVOLT)):
        with pytest.raises(InvalidMeasurementError, match="range of a float"):
            array.to(unit)


def test_a_bool_among_numbers_is_refused():
    with pytest.raises(TypeError, match="bool"):
        QuantityArray.of(Voltage, [True, 2.0], VOLT)


@pytest.mark.parametrize("unit", [MILLIVOLT, MICROVOLT, KILOVOLT])
def test_a_sample_equals_the_quantity_it_was_given_as(unit):
    values = [i / 10 for i in range(1, 2001)]
    array = QuantityArray.of(Voltage, values, unit)
    for value in values[::7]:
        same = Voltage.of(value, unit)
        for written in (same, same.to(VOLT)):
            hits = array == written
            assert hits.sum() == 1
            assert array[hits][0] == written
            assert (array <= written).sum() == (array < written).sum() + 1
            tight = array.is_close(written, tolerance=Volt(0))
            assert tight.tolist() == hits.tolist()


def test_a_length_in_inches_equals_the_scalar_in_inches():
    values = [i / 10 for i in range(1, 500)]
    array = QuantityArray.of(Length, values, INCH)
    assert all((array == Length.of(v, INCH)).sum() == 1 for v in values[::9])


def test_two_arrays_compare_the_same_from_both_sides():
    volts = QuantityArray.of(Voltage, [i / 1000 for i in range(1, 500)], VOLT)
    milli = QuantityArray.of(Voltage, list(range(1, 500)), MILLIVOLT)
    assert (volts == milli).tolist() == (milli == volts).tolist()
    assert (volts < milli).tolist() == (milli > volts).tolist()


def test_a_tolerance_limit_is_inside():
    array = QuantityArray.of(Voltage, [1.05, 0.95, 1.0500001], VOLT)
    near = array.is_close(Volt(1), tolerance=Millivolt(50))
    assert near.tolist() == [True, True, False]


@pytest.mark.parametrize(
    "judge",
    [
        lambda a: a == Volt(1),
        lambda a: a != Volt(1),
        lambda a: a > Volt(1),
        lambda a: Volt(1) > a,
        lambda a: a == a,  # noqa: PLR0124 -- two arrays is what is asked
        lambda a: a.is_close(Volt(1), tolerance=Volt(1)),
        lambda a: a.is_close(a, tolerance=Volt(1)),
        lambda a: a.min(),
        lambda a: a.max(),
        lambda a: a.argmax(),
    ],
)
@pytest.mark.parametrize("bad", [np.nan, np.inf, -np.inf])
def test_nothing_judges_a_sample_that_is_not_finite(judge, bad):
    log = QuantityArray.of(Voltage, [1, bad], VOLT, allow_nonfinite=True)
    with pytest.raises(InvalidMeasurementError, match="sample 1 "):
        judge(log)
    assert judge(log[log.isfinite()]) is not None


def test_a_format_spec_applies_to_each_sample():
    array = QuantityArray.of(Voltage, [1.25, np.nan], VOLT, allow_nonfinite=True)
    assert f"{array:.1f}" == "QuantityArray(Voltage, [1.3, nan] V)"
    assert str(array) == "QuantityArray(Voltage, [1.25, nan] V)"
