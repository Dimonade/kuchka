"""What every vector keeps: its state, its refusals, and the laws of its algebra.

A vector is a value like a quantity, so it is immutable, it copies and pickles into an
equal one, no public method fails with anything but the library's own errors, and the
operations that hold for the components hold for the vector.
"""

from __future__ import annotations

import copy
import pickle
from fractions import Fraction
from typing import TYPE_CHECKING

import pytest
from hypothesis import given
from hypothesis import strategies as st

from kuchka import MeasurementError
from kuchka import Vector2
from kuchka import Vector3
from kuchka.quantities.base import LinearQuantity
from tests.support.kinds import QUANTITY_TYPES
from tests.support.kinds import sample_of
from tests.support.strategies import FAMILY_STRATEGY
from tests.support.strategies import FINITE_DECIMALS
from tests.support.strategies import NONZERO_SCALARS
from tests.support.strategies import SCALARS

if TYPE_CHECKING:
    from tests.support.families import Family

LINEAR = [cls for cls in QUANTITY_TYPES if issubclass(cls, LinearQuantity)]
ARITIES = (Vector2, Vector3)


class Dinosaur:
    """Nothing a vector method should take."""


NONSENSE = {
    "a string": "five",
    "None": None,
    "a bool": True,
    "a list": [1],
    "a dinosaur": Dinosaur(),
    "nan": float("nan"),
    "infinity": float("inf"),
    "a complex": 1 + 2j,
    "a class": Dinosaur,
}
LEAKS = (
    AttributeError,
    KeyError,
    IndexError,
    ValueError,
    OverflowError,
    RecursionError,
    AssertionError,
)


def _vector(cls: type, kind: type[LinearQuantity]) -> Vector2[LinearQuantity]:
    sample = sample_of(kind)
    return cls(*([sample] * (2 if cls is Vector2 else 3)))  # type: ignore[no-any-return]


# State.


@pytest.mark.parametrize("cls", ARITIES)
@pytest.mark.parametrize("kind", LINEAR, ids=lambda kind: kind.__name__)
def test_a_vector_is_immutable(cls: type, kind: type[LinearQuantity]) -> None:
    vector = _vector(cls, kind)
    before = vector.components
    with pytest.raises(AttributeError):
        vector.x = sample_of(kind)  # type: ignore[misc]  # ty: ignore[invalid-assignment]
    with pytest.raises(AttributeError):
        del vector.x  # type: ignore[misc]  # ty: ignore[invalid-assignment]
    with pytest.raises(AttributeError):
        vector.extra = 1  # type: ignore[attr-defined]  # ty: ignore[unresolved-attribute]
    assert vector.components == before


@pytest.mark.parametrize("cls", ARITIES)
@pytest.mark.parametrize("kind", LINEAR, ids=lambda kind: kind.__name__)
def test_a_vector_copies_and_pickles_into_an_equal_one(
    cls: type, kind: type[LinearQuantity]
) -> None:
    vector = _vector(cls, kind)
    for restored in (
        copy.copy(vector),
        copy.deepcopy(vector),
        pickle.loads(pickle.dumps(vector)),
    ):
        assert restored == vector
        assert hash(restored) == hash(vector)
        assert restored.unit == vector.unit
        assert type(restored) is cls


# Refusals.


@pytest.mark.parametrize("what", list(NONSENSE))
@pytest.mark.parametrize("cls", ARITIES)
def test_no_operator_leaks_an_error_that_is_not_the_librarys(
    cls: type, what: str
) -> None:
    vector = _vector(cls, LINEAR[0])
    nonsense = NONSENSE[what]
    calls = {
        "+": lambda: vector + nonsense,
        "-": lambda: vector - nonsense,
        "*": lambda: vector * nonsense,
        "reflected *": lambda: nonsense * vector,
        "/": lambda: vector / nonsense,
        "is_close": lambda: vector.is_close(nonsense, tolerance=sample_of(LINEAR[0])),
        "tolerance": lambda: vector.is_close(vector, tolerance=nonsense),
        "==": lambda: vector == nonsense,
        "of": lambda: cls.of(nonsense, (1, 2, 3)[: 2 if cls is Vector2 else 3], None),
        "of values": lambda: cls.of(LINEAR[0], nonsense, vector.unit),
        "of unit": lambda: cls.of(
            LINEAR[0], (1, 2, 3)[: 2 if cls is Vector2 else 3], nonsense
        ),
        "zero": lambda: cls.zero(nonsense),
        "construction": lambda: cls(*([nonsense] * (2 if cls is Vector2 else 3))),
    }
    for call, run in calls.items():
        try:
            run()
        except LEAKS as error:
            pytest.fail(f"{call} with {what} leaked {type(error).__name__}: {error}")
        except (TypeError, MeasurementError):
            pass


# Laws.


def _from(family: Family, values: list[object], arity: int) -> Vector3[LinearQuantity]:
    parts = [family.canonical(value) for value in values[:arity]]
    return Vector3(*parts)  # type: ignore[arg-type, return-value]


COMPONENTS = st.lists(FINITE_DECIMALS, min_size=3, max_size=3)


@given(FAMILY_STRATEGY, COMPONENTS, COMPONENTS, COMPONENTS)
def test_addition_is_commutative_and_associative(
    family: Family, a: list[object], b: list[object], c: list[object]
) -> None:
    va, vb, vc = (_from(family, values, 3) for values in (a, b, c))
    assert va + vb == vb + va
    assert (va + vb) + vc == va + (vb + vc)


@given(FAMILY_STRATEGY, COMPONENTS, COMPONENTS)
def test_a_difference_is_the_sum_of_the_negative(
    family: Family, a: list[object], b: list[object]
) -> None:
    va, vb = (_from(family, values, 3) for values in (a, b))
    assert va - vb == va + (-vb)
    assert va - va == Vector3.zero(family.quantity)


@given(FAMILY_STRATEGY, COMPONENTS, NONZERO_SCALARS)
def test_scaling_by_a_number_and_back_is_exact(
    family: Family, a: list[object], factor: int
) -> None:
    vector = _from(family, a, 3)
    assert (vector * factor) / factor == vector
    assert vector * factor == factor * vector


@given(FAMILY_STRATEGY, COMPONENTS, SCALARS, SCALARS)
def test_scaling_distributes_over_the_sum_of_the_factors(
    family: Family, a: list[object], j: int, k: int
) -> None:
    vector = _from(family, a, 3)
    assert vector * (j + k) == vector * j + vector * k


@given(FAMILY_STRATEGY, COMPONENTS, COMPONENTS, st.integers(0, 1000))
def test_closeness_is_symmetric_and_a_vector_is_close_to_itself(
    family: Family, a: list[object], b: list[object], tolerance: int
) -> None:
    va, vb = (_from(family, values, 3) for values in (a, b))
    limit = family.canonical(Fraction(tolerance))
    assert va.is_close(vb, tolerance=limit) == vb.is_close(va, tolerance=limit)
    assert va.is_close(va, tolerance=family.canonical(0))


@given(FAMILY_STRATEGY, COMPONENTS, st.integers(1, 10**6))
def test_the_distance_to_a_vector_decides_closeness_at_its_own_squares(
    family: Family, a: list[object], tolerance: int
) -> None:
    vector = _from(family, a, 3)
    other = vector + Vector3(*(family.canonical(tolerance) for _ in range(3)))
    # The distance is `tolerance * sqrt(3)`, which is more than `tolerance`.
    assert not vector.is_close(other, tolerance=family.canonical(tolerance))
    assert vector.is_close(other, tolerance=family.canonical(2 * tolerance))
