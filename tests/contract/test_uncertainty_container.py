"""Every quantity type, of every shape, is held by `Uncertain` by one rule.

The types are discovered from the library, so a new quantity is covered here without
being listed: it either is its own uncertainty type, or names its difference type.
"""

from __future__ import annotations

import pickle
from fractions import Fraction
from typing import get_overloads

import pytest

from kuchka import InvalidMeasurementError
from kuchka.uncertainty import Uncertain
from kuchka.uncertainty import plus_minus
from kuchka.uncertainty._descriptors import _UncertaintyOf
from kuchka.uncertainty._types import _S
from tests.support.kinds import QUANTITY_TYPES
from tests.support.kinds import TYPE_IDS
from tests.support.kinds import sample_of

POINT_TYPES = tuple(cls for cls in QUANTITY_TYPES if cls._uncertainty_type() is not cls)
"""The types whose uncertainty is a difference: the points on a scale."""


def _uncertainty_of(cls: type, magnitude: int) -> object:
    kind = cls._uncertainty_type()  # type: ignore[attr-defined]
    return kind._make(Fraction(magnitude), kind.canonical_unit)


@pytest.mark.parametrize("cls", QUANTITY_TYPES, ids=TYPE_IDS)
def test_a_value_of_the_type_is_held_with_its_uncertainty(cls: type) -> None:
    nominal = sample_of(cls)
    uncertainty = _uncertainty_of(cls, 1)

    reading = Uncertain(nominal, uncertainty)

    assert reading.nominal is nominal
    assert reading.uncertainty is uncertainty
    assert plus_minus(nominal, uncertainty) == reading


@pytest.mark.parametrize("cls", QUANTITY_TYPES, ids=TYPE_IDS)
def test_the_uncertainty_type_is_a_quantity_type_of_the_library(cls: type) -> None:
    assert cls._uncertainty_type() in QUANTITY_TYPES  # type: ignore[attr-defined]


@pytest.mark.parametrize("cls", QUANTITY_TYPES, ids=TYPE_IDS)
def test_the_uncertainty_type_of_an_uncertainty_type_is_itself(cls: type) -> None:
    kind = cls._uncertainty_type()  # type: ignore[attr-defined]

    assert kind._uncertainty_type() is kind  # noqa: SLF001


@pytest.mark.parametrize("cls", QUANTITY_TYPES, ids=TYPE_IDS)
def test_a_value_of_the_type_is_equal_hashable_and_picklable(cls: type) -> None:
    reading = Uncertain(sample_of(cls), _uncertainty_of(cls, 1))
    same = Uncertain(sample_of(cls), _uncertainty_of(cls, 1))

    assert reading == same
    assert hash(reading) == hash(same)
    restored = pickle.loads(pickle.dumps(reading))
    assert restored == reading
    assert type(restored.nominal) is cls


@pytest.mark.parametrize("cls", QUANTITY_TYPES, ids=TYPE_IDS)
def test_the_bounds_of_a_value_are_values_of_its_type(cls: type) -> None:
    reading = Uncertain(sample_of(cls), _uncertainty_of(cls, 1))

    assert type(reading.lower_bound()) is cls
    assert type(reading.upper_bound(k=2)) is cls


@pytest.mark.parametrize("cls", QUANTITY_TYPES, ids=TYPE_IDS)
def test_a_zero_uncertainty_is_accepted_and_a_negative_one_refused(cls: type) -> None:
    nominal = sample_of(cls)

    assert Uncertain(nominal, _uncertainty_of(cls, 0)).nominal is nominal
    with pytest.raises(InvalidMeasurementError, match="must not be negative"):
        Uncertain(nominal, _uncertainty_of(cls, -1))


@pytest.mark.parametrize("cls", QUANTITY_TYPES, ids=TYPE_IDS)
def test_an_uncertainty_of_the_wrong_type_is_refused(cls: type) -> None:
    kind = cls._uncertainty_type()  # type: ignore[attr-defined]
    wrong = next(other for other in QUANTITY_TYPES if other is not kind)

    with pytest.raises(InvalidMeasurementError, match=f"is a {kind.__name__}"):
        Uncertain(sample_of(cls), sample_of(wrong))


@pytest.mark.parametrize("cls", POINT_TYPES, ids=lambda cls: cls.__name__)
def test_a_point_is_no_uncertainty_for_itself(cls: type) -> None:
    with pytest.raises(InvalidMeasurementError, match="is a "):
        Uncertain(sample_of(cls), sample_of(cls))


def _annotated_types(function: object, parameter: str) -> set[str]:
    return {
        str(overload.__annotations__[parameter])
        for overload in get_overloads(function)  # type: ignore[arg-type]
    }


def _point_overloads_of(function: object, parameter: str) -> set[str]:
    """Names of the types an overload of `function` is written out for."""
    return _annotated_types(function, parameter) - {"_S"}


def test_every_point_type_has_its_own_overload_on_the_constructor_and_plus_minus() -> (
    None
):
    expected = {cls.__name__ for cls in POINT_TYPES}

    # `_NoValue` is the overload that no call matches
    assert _point_overloads_of(Uncertain.__new__, "nominal") - {"_NoValue"} == expected
    # the overloads for a vector are of containers, not of points
    containers = {
        "Vector2[_LinearT]",
        "Vector3[_LinearT]",
    }
    assert _point_overloads_of(plus_minus, "nominal") - containers == expected


def test_every_point_type_has_its_own_overload_on_the_uncertainty_descriptor() -> None:
    expected = {f"Uncertain[{cls.__name__}]" for cls in POINT_TYPES}

    assert (
        _point_overloads_of(_UncertaintyOf.__get__, "obj")
        - {
            "None",
            "Uncertain[_S]",
            "Uncertain[LinearQuantity]",
        }
        == expected
    )


def test_the_type_variable_is_constrained_to_every_type_that_is_not_a_point() -> None:
    constrained = {
        constraint if isinstance(constraint, str) else constraint.__forward_arg__
        for constraint in _S.__constraints__
    }

    assert constrained == {
        cls.__name__ for cls in QUANTITY_TYPES if cls not in POINT_TYPES
    }
