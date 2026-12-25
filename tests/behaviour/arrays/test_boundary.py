"""How samples enter a `QuantityArray`, how they leave it, and what it refuses."""

from __future__ import annotations

import copy
import pickle
import sys
from fractions import Fraction

import pytest

from kuchka import Ampere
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
from kuchka.units import MILLIVOLT
from kuchka.units import VOLT
from tests.support.libraries import require_or_skip

require_or_skip("numpy")

import numpy as np

from kuchka.numpy import QuantityArray


def volts(*samples: float) -> QuantityArray[Voltage]:
    return QuantityArray.of(Voltage, list(samples), VOLT)


@pytest.mark.parametrize("dtype", [np.float64, np.float32, np.int16, np.uint64])
def test_real_numbers_are_stored_as_float64_in_the_canonical_unit(dtype):
    array = QuantityArray.of(Voltage, np.array([1500, 250], dtype=dtype), MILLIVOLT)
    assert array.canonical.dtype == np.float64
    assert array.canonical.tolist() == [1.5, 0.25]
    assert array.unit == MILLIVOLT
    assert array.kind is Voltage
    assert array.nbytes == 2 * np.float64().itemsize


def test_a_prefix_is_converted_with_one_rounding():
    samples = np.linspace(-10, 10, 2001)
    exact = [float(Fraction(x) / 1000) for x in samples.tolist()]
    assert QuantityArray.of(Voltage, samples, MILLIVOLT).canonical.tolist() == exact


def test_a_scale_that_is_no_whole_number_is_within_a_bit():
    samples = np.linspace(1, 10, 500)
    exact = [float(Fraction(x) * INCH.scale) for x in samples.tolist()]
    stored = QuantityArray.of(Length, samples, INCH).canonical
    np.testing.assert_array_max_ulp(stored, np.array(exact), maxulp=1)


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


def test_a_conversion_cannot_borrow():
    with pytest.raises(ValueError, match="writes a new buffer"):
        QuantityArray.of(Voltage, np.array([1.0]), MILLIVOLT, copy=False)


@pytest.mark.parametrize("bad", [np.nan, np.inf, -np.inf])
def test_a_sample_that_is_not_finite_is_refused_at_its_index(bad):
    with pytest.raises(InvalidMeasurementError, match="sample 2 "):
        volts(1, 2, bad, bad)
    kept = QuantityArray.of(Voltage, [1, bad], VOLT, allow_nonfinite=True)
    assert kept.canonical.size == len([1, bad])
    with pytest.raises(InvalidMeasurementError):
        kept[1]


@pytest.mark.parametrize("allow_nonfinite", [False, True])
def test_a_conversion_that_overflows_is_refused(allow_nonfinite):
    with pytest.raises(InvalidMeasurementError, match="range of a float"):
        QuantityArray.of(Voltage, [1e308], KILOVOLT, allow_nonfinite=allow_nonfinite)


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
        lambda a: a + a,
        lambda a: a * 2,
        lambda a: np.ones(1) * a,
        lambda a: Ampere(1) * a,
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
