"""An `Uncertain` is a value: equal by what it holds, hashable, immutable, picklable."""

from __future__ import annotations

import copy
import pickle

import pytest

from kuchka import Ampere
from kuchka import Celsius
from kuchka import DeltaCelsius
from kuchka import Millivolt
from kuchka import Volt
from kuchka import Voltage
from kuchka.uncertainty import Uncertain
from kuchka.uncertainty import plus_minus


def test_equal_values_with_equal_uncertainties_are_equal() -> None:
    assert plus_minus(Volt(5), Millivolt(10)) == plus_minus(Volt(5), Millivolt(10))


def test_equality_does_not_depend_on_the_unit_of_either_part() -> None:
    assert plus_minus(Volt(5), Millivolt(10)) == plus_minus(Millivolt(5000), Volt(0.01))


def test_a_different_value_or_uncertainty_is_not_equal() -> None:
    reading = plus_minus(Volt(5), Millivolt(10))

    assert reading != plus_minus(Volt(5.001), Millivolt(10))
    assert reading != plus_minus(Volt(5), Millivolt(11))


def test_equal_values_hash_alike_whatever_their_units() -> None:
    first = plus_minus(Volt(5), Millivolt(10))
    second = plus_minus(Millivolt(5000), Volt(0.01))

    assert hash(first) == hash(second)
    assert len({first, second}) == 1


def test_a_value_is_a_key() -> None:
    reading = plus_minus(Volt(5), Millivolt(10))

    assert {reading: "supply"}[plus_minus(Volt(5), Millivolt(10))] == "supply"


def test_a_value_is_never_equal_to_what_it_is_not() -> None:
    reading = plus_minus(Volt(5), Millivolt(10))

    assert reading != Volt(5)
    assert Volt(5) != reading
    assert reading != "5 V ± 10 mV"
    assert reading != (Volt(5), Millivolt(10))
    assert reading != plus_minus(Ampere(5), Ampere(0.01))


def test_a_value_with_no_uncertainty_is_not_the_exact_quantity() -> None:
    assert plus_minus(Volt(5), Volt(0)) != Volt(5)


def test_the_equality_of_points_is_by_value_too() -> None:
    assert plus_minus(Celsius(20), DeltaCelsius(1)) == plus_minus(
        Celsius(20), DeltaCelsius(1)
    )
    assert plus_minus(Celsius(20), DeltaCelsius(1)) != plus_minus(
        Celsius(21), DeltaCelsius(1)
    )


def test_the_truth_of_a_value_is_refused() -> None:
    with pytest.raises(TypeError, match="truth value"):
        bool(plus_minus(Volt(5), Volt(1)))


def test_a_value_cannot_be_changed() -> None:
    reading = plus_minus(Volt(5), Volt(1))

    with pytest.raises(AttributeError):
        reading.nominal = Volt(6)  # type: ignore[misc]  # ty: ignore[invalid-assignment]
    with pytest.raises(AttributeError):
        reading.uncertainty = Volt(2)  # type: ignore[misc]  # ty: ignore[invalid-assignment]
    with pytest.raises(AttributeError):
        reading.extra = 1  # type: ignore[attr-defined]  # ty: ignore[unresolved-attribute]
    with pytest.raises(AttributeError):
        del reading.nominal  # type: ignore[misc]  # ty: ignore[invalid-assignment]
    assert reading.nominal == Volt(5)


def test_a_value_has_no_instance_dictionary() -> None:
    assert not hasattr(plus_minus(Volt(5), Volt(1)), "__dict__")


def test_the_class_cannot_be_subclassed() -> None:
    with pytest.raises(TypeError, match="cannot subclass Uncertain"):

        class Reading(Uncertain[Voltage]):  # type: ignore[misc]  # ty: ignore[subclass-of-final-class]
            pass


@pytest.mark.parametrize("protocol", range(pickle.HIGHEST_PROTOCOL + 1))
def test_a_value_survives_pickling(protocol: int) -> None:
    reading = plus_minus(Celsius(20.5), DeltaCelsius(0.25))

    restored = pickle.loads(pickle.dumps(reading, protocol))

    assert restored == reading
    assert type(restored.uncertainty) is type(reading.uncertainty)
    assert repr(restored) == repr(reading)


def test_a_value_survives_copying() -> None:
    reading = plus_minus(Volt(5), Millivolt(10))

    assert copy.copy(reading) == reading
    assert copy.deepcopy(reading) == reading


def test_the_uncertainty_is_read_from_the_class_as_the_attribute_itself() -> None:
    assert Uncertain.uncertainty is Uncertain.uncertainty
    assert not isinstance(Uncertain.uncertainty, Voltage)


def test_the_attribute_refuses_a_value_even_when_set_directly() -> None:
    reading = plus_minus(Volt(5), Volt(1))

    with pytest.raises(AttributeError, match="immutable"):
        Uncertain.uncertainty.__set__(reading, Volt(2))  # type: ignore[arg-type]  # ty: ignore[invalid-argument-type]
