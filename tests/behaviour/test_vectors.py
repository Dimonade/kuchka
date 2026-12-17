"""A vector holds the components of a position, a force, or a field as quantities.

The components are quantities of one linear type, shown in the unit of the first, and
every operation on them is the operation of the quantities, so the exact ones stay
exact and the one approximation, the root of a norm, is where it has to be.
"""

from __future__ import annotations

import pickle
from decimal import Decimal
from decimal import localcontext
from fractions import Fraction

import pytest

from kuchka import Ampere
from kuchka import Celsius
from kuchka import DivisionByZeroError
from kuchka import IncompatibleDimensionError
from kuchka import InvalidMeasurementError
from kuchka import Length
from kuchka import Metre
from kuchka import Millimetre
from kuchka import Newton
from kuchka import Percent
from kuchka import Second
from kuchka import Time
from kuchka import Vector2
from kuchka import Vector3
from kuchka import Volt
from kuchka.quantities.base import LinearQuantity
from kuchka.units import METRE
from kuchka.units import MILLIMETRE
from tests.support.kinds import QUANTITY_TYPES
from tests.support.kinds import sample_of

LINEAR = [cls for cls in QUANTITY_TYPES if issubclass(cls, LinearQuantity)]
NOT_LINEAR = [cls for cls in QUANTITY_TYPES if not issubclass(cls, LinearQuantity)]


FIVE = 5


def _stage() -> Vector3[Length]:
    return Vector3(Metre(3), Metre(4), Metre(0))


# What a vector holds.


@pytest.mark.parametrize("kind", LINEAR, ids=lambda kind: kind.__name__)
def test_a_vector_holds_every_linear_quantity_type(kind: type[LinearQuantity]) -> None:
    sample = sample_of(kind)
    assert Vector3(sample, sample, sample).components == (sample, sample, sample)
    assert Vector2(sample, sample).components == (sample, sample)


@pytest.mark.parametrize("kind", NOT_LINEAR, ids=lambda kind: kind.__name__)
def test_a_vector_refuses_every_type_that_is_not_linear(kind: type) -> None:
    sample = sample_of(kind)
    with pytest.raises(TypeError, match=rf"{kind.__name__} is "):
        Vector3(sample, sample, sample)  # type: ignore[type-var]  # ty: ignore[invalid-argument-type]
    with pytest.raises(TypeError, match=rf"{kind.__name__} is "):
        Vector2(sample, sample)  # type: ignore[type-var]  # ty: ignore[invalid-argument-type]


def test_the_refusal_of_a_shape_says_which_shape_it_is() -> None:
    with pytest.raises(TypeError, match="affine quantity, a point on a scale"):
        Vector2(Celsius(1), Celsius(2))  # type: ignore[type-var]  # ty: ignore[invalid-argument-type]


def test_components_of_different_types_are_refused_and_name_both() -> None:
    with pytest.raises(IncompatibleDimensionError, match=r"`Length` and `Time`"):
        Vector3(Metre(1), Second(1), Metre(0))  # type: ignore[type-var]  # ty: ignore[invalid-argument-type]


def test_a_component_that_is_no_quantity_is_refused_with_the_way_to_write_it() -> None:
    with pytest.raises(TypeError, match="write `Metre"):
        Vector3(1, 2, 3)  # type: ignore[type-var]  # ty: ignore[invalid-argument-type]


# Components, units, equality.


def test_the_components_are_unpacked_and_are_not_indexed() -> None:
    x, y, z = _stage()
    assert (x, y, z) == (Metre(3), Metre(4), Metre(0))
    assert _stage().components == (Metre(3), Metre(4), Metre(0))
    with pytest.raises(TypeError, match="not subscriptable"):
        _stage()[0]  # type: ignore[index]  # ty: ignore[not-subscriptable]


def test_the_components_are_shown_in_the_unit_of_the_first() -> None:
    mixed = Vector3(Metre(1), Millimetre(2000), Metre(0))
    assert mixed.unit == METRE
    assert repr(mixed) == "Vector3(1 m, 2 m, 0 m)"
    millimetres = Vector3(Millimetre(1000), Metre(2), Metre(0))
    assert millimetres.unit == MILLIMETRE
    assert repr(millimetres) == "Vector3(1000 mm, 2000 mm, 0 mm)"


def test_vectors_are_equal_by_what_they_measure_and_not_how_they_are_shown() -> None:
    in_metres = Vector3(Metre(1), Metre(2), Metre(0))
    in_millimetres = Vector3(Millimetre(1000), Millimetre(2000), Millimetre(0))
    assert in_metres == in_millimetres
    assert hash(in_metres) == hash(in_millimetres)
    assert in_metres != Vector3(Metre(1), Metre(2), Metre(1))


def test_vectors_of_other_arity_or_type_are_not_equal() -> None:
    assert Vector2(Metre(1), Metre(2)) != Vector3(Metre(1), Metre(2), Metre(0))
    assert Vector2(Metre(1), Metre(2)) != Vector2(Second(1), Second(2))
    assert Vector2(Metre(1), Metre(2)) != (Metre(1), Metre(2))


def test_a_vector_has_no_truth_value_and_no_order() -> None:
    with pytest.raises(TypeError, match="ambiguous"):
        bool(_stage())
    with pytest.raises(TypeError, match="not supported"):
        _ = _stage() < _stage()  # type: ignore[operator]  # ty: ignore[unsupported-operator]


def test_of_builds_a_vector_from_numbers_in_a_unit_held_as_a_value() -> None:
    assert Vector3.of(Length, (1, 2, 0), METRE) == Vector3(Metre(1), Metre(2), Metre(0))
    assert Vector2.of(Length, (1, 2), MILLIMETRE) == Vector2(
        Millimetre(1), Millimetre(2)
    )
    assert repr(Vector2.of(Length, (1, 2), MILLIMETRE)) == "Vector2(1 mm, 2 mm)"


def test_of_refuses_the_wrong_number_of_components() -> None:
    with pytest.raises(TypeError, match="3 components, and 2 were given"):
        Vector3.of(Length, (1, 2), METRE)  # type: ignore[arg-type]  # ty: ignore[invalid-argument-type]


def test_zero_is_the_vector_of_zeros_of_its_type() -> None:
    assert Vector3.zero(Length) == Vector3(Metre(0), Metre(0), Metre(0))
    assert Vector2.zero(Time) == Vector2(Second(0), Second(0))


def test_a_vector_is_shown_like_a_quantity_with_one_format_for_each_component() -> None:
    assert f"{_stage():.2f}" == "Vector3(3.00 m, 4.00 m, 0.00 m)"
    assert str(_stage()) == repr(_stage()) == "Vector3(3 m, 4 m, 0 m)"


# Sums, differences, scaling.


def test_vectors_add_and_subtract_component_by_component() -> None:
    other = Vector3(Metre(1), Millimetre(500), Metre(2))
    assert _stage() + other == Vector3(Metre(4), Metre(Fraction(9, 2)), Metre(2))
    assert _stage() - other == Vector3(Metre(2), Metre(Fraction(7, 2)), Metre(-2))
    assert (_stage() + other).unit == METRE


def test_the_negative_of_a_vector_points_the_other_way() -> None:
    assert -_stage() == Vector3(Metre(-3), Metre(-4), Metre(0))
    negated = -_stage()
    assert -negated == _stage()


def test_adding_vectors_of_two_types_is_refused_and_names_both() -> None:
    force = Vector3(Newton(1), Newton(2), Newton(3))
    with pytest.raises(IncompatibleDimensionError, match=r"`Length` and `Force`"):
        _stage() + force  # type: ignore[operator]  # ty: ignore[unsupported-operator]


def test_adding_vectors_of_two_arities_is_refused() -> None:
    with pytest.raises(TypeError, match="Vector3 and a Vector2"):
        _stage() + Vector2(Metre(1), Metre(2))  # type: ignore[operator]  # ty: ignore[unsupported-operator]


@pytest.mark.parametrize("operand", [2, Fraction(1, 2), Decimal("0.5"), 0.25])
def test_a_vector_scales_by_a_number_and_stays_exact(operand: float) -> None:
    scaled = _stage() * operand
    assert scaled == Vector3(Metre(3) * operand, Metre(4) * operand, Metre(0))
    assert operand * _stage() == scaled


def test_a_vector_scales_by_a_proportion() -> None:
    assert _stage() * Percent(50) == Vector3(Metre(Fraction(3, 2)), Metre(2), Metre(0))
    assert Percent(50) * _stage() == _stage() * Percent(50)
    assert _stage() / Percent(50) == _stage() * 2


def test_a_vector_divides_by_a_number() -> None:
    assert _stage() / 2 == Vector3(Metre(Fraction(3, 2)), Metre(2), Metre(0))
    assert (_stage() / 3) * 3 == _stage()


def test_dividing_a_vector_by_zero_is_refused() -> None:
    with pytest.raises(DivisionByZeroError):
        _stage() / 0


def test_a_vector_is_not_scaled_by_a_quantity_yet() -> None:
    with pytest.raises(TypeError, match="unsupported operand"):
        _stage() * Second(2)  # type: ignore[operator]  # ty: ignore[unsupported-operator]


def test_scaling_by_nonsense_is_refused() -> None:
    with pytest.raises(InvalidMeasurementError):
        _stage() * float("nan")
    with pytest.raises(TypeError):
        _stage() * "2"  # type: ignore[operator]  # ty: ignore[unsupported-operator]


# The norm.


def test_the_norm_of_a_perfect_square_is_exact() -> None:
    assert _stage().norm() == Metre(5)
    assert Vector2(Metre(3), Metre(4)).norm() == Metre(5)
    assert Vector3(Newton(2), Newton(3), Newton(6)).norm() == Newton(7)


def test_the_norm_of_anything_else_is_the_root_at_the_context_precision() -> None:
    norm = Vector3(Metre(1), Metre(2), Metre(0)).norm()
    assert norm.value_in(METRE) == Fraction(Decimal(5).sqrt())
    with localcontext() as context:
        context.prec = 50
        finer = Vector3(Metre(1), Metre(2), Metre(0)).norm()
    assert finer.value_in(METRE) == Fraction(Decimal(5).sqrt(context))
    assert finer != norm


def test_the_norm_is_shown_in_the_unit_of_the_vector() -> None:
    millimetres = Vector3(Millimetre(3000), Millimetre(4000), Millimetre(0))
    assert millimetres.norm() == Metre(5)
    assert repr(millimetres.norm()) == "5000 mm"


def test_the_norm_does_not_depend_on_the_unit_the_vector_is_shown_in() -> None:
    in_metres = Vector3(Metre(1), Metre(2), Metre(0))
    in_millimetres = Vector3(Millimetre(1000), Millimetre(2000), Millimetre(0))
    assert in_metres.norm() == in_millimetres.norm()


def test_the_norm_of_the_zero_vector_is_zero() -> None:
    assert Vector3.zero(Length).norm() == Metre(0)


def test_the_norm_squared_is_the_dot_product_only_within_the_precision() -> None:
    vector = Vector3(Metre(1), Metre(2), Metre(0))
    squared = vector.norm().value_in(METRE) ** 2
    assert squared != FIVE
    assert abs(squared - FIVE) < Fraction(1, 10**25)


# Closeness.


def test_closeness_is_inclusive_and_exact() -> None:
    origin = Vector3.zero(Length)
    assert origin.is_close(_stage(), tolerance=Metre(5))
    assert not origin.is_close(_stage(), tolerance=Metre(Fraction(499, 100)))
    assert origin.is_close(_stage(), tolerance=Millimetre(5000))
    assert not origin.is_close(_stage(), tolerance=Millimetre(4999))


def test_closeness_is_symmetric_and_a_vector_is_close_to_itself() -> None:
    other = Vector3(Metre(1), Metre(2), Metre(0))
    assert other.is_close(_stage(), tolerance=Metre(3)) == _stage().is_close(
        other, tolerance=Metre(3)
    )
    assert _stage().is_close(_stage(), tolerance=Metre(0))


def test_closeness_takes_the_tolerance_as_a_quantity_of_the_components() -> None:
    with pytest.raises(InvalidMeasurementError, match="must be a Length"):
        _stage().is_close(_stage(), tolerance=Second(1))  # type: ignore[arg-type]  # ty: ignore[invalid-argument-type]
    with pytest.raises(InvalidMeasurementError, match="must be a Length"):
        _stage().is_close(_stage(), tolerance=1)  # type: ignore[arg-type]  # ty: ignore[invalid-argument-type]
    with pytest.raises(InvalidMeasurementError):
        _stage().is_close(_stage(), tolerance=Metre(-1))


def test_closeness_has_no_default_tolerance() -> None:
    with pytest.raises(TypeError, match="tolerance"):
        _stage().is_close(_stage())  # type: ignore[call-arg]  # ty: ignore[missing-argument]


def test_closeness_refuses_what_is_not_a_vector_of_the_same_type() -> None:
    with pytest.raises(TypeError, match="cannot compare"):
        _stage().is_close(Metre(1), tolerance=Metre(1))  # type: ignore[arg-type]  # ty: ignore[invalid-argument-type]
    with pytest.raises(TypeError, match="Vector3 and a Vector2"):
        _stage().is_close(Vector2(Metre(3), Metre(4)), tolerance=Metre(1))  # type: ignore[arg-type]  # ty: ignore[invalid-argument-type]
    with pytest.raises(IncompatibleDimensionError):
        _stage().is_close(Vector3(Newton(3), Newton(4), Newton(0)), tolerance=Metre(1))  # type: ignore[arg-type]  # ty: ignore[invalid-argument-type]


# What a vector survives.


def test_a_vector_survives_a_pickle() -> None:
    restored = pickle.loads(pickle.dumps(_stage()))
    assert restored == _stage()
    assert restored.unit == METRE


def test_volts_and_amperes_keep_their_own_vectors() -> None:
    assert Vector2(Volt(1), Volt(2)) != Vector2(Ampere(1), Ampere(2))
