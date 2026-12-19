"""A vector times a quantity, its dot and cross products, and the square of its norm.

A vector of lengths over a time is a vector of velocities, a force dotted with a length
is an energy, and the cross product of a length and a force is a torque, which is not
what the two multiply into.
The types a vector has these for are the ones of `kuchka._vector_kinds`, and anything
else is refused, so what a type checker is told is what runs.
"""

from __future__ import annotations

from fractions import Fraction

import pytest

from kuchka import Area
from kuchka import Coulomb
from kuchka import Energy
from kuchka import IncompatibleDimensionError
from kuchka import Kilogram
from kuchka import Length
from kuchka import MeasurementError
from kuchka import Metre
from kuchka import MetrePerSecond
from kuchka import Newton
from kuchka import Power
from kuchka import RadianPerSecond
from kuchka import Second
from kuchka import Tesla
from kuchka import Torque
from kuchka import Vector2
from kuchka import Vector3
from kuchka import Velocity
from kuchka import Volt
from kuchka import VoltageSquared

# Times and over a quantity.


def test_a_vector_over_a_time_is_a_vector_of_velocities() -> None:
    moved = Vector3(Metre(3), Metre(4), Metre(0)) / Second(2)
    assert moved == Vector3(
        MetrePerSecond(Fraction(3, 2)), MetrePerSecond(2), MetrePerSecond(0)
    )
    assert isinstance(moved.x, Velocity)


def test_a_vector_of_velocities_times_a_time_is_a_vector_of_lengths() -> None:
    speed = Vector3(MetrePerSecond(1), MetrePerSecond(0), MetrePerSecond(2))
    assert speed * Second(3) == Vector3(Metre(3), Metre(0), Metre(6))
    assert Second(3) * speed == speed * Second(3)
    assert isinstance((speed * Second(3)).x, Length)


def test_the_result_is_shown_in_the_unit_the_operators_give() -> None:
    assert repr(Vector2(Metre(3), Metre(4)) / Second(2)) == "Vector2(1.5 m/s, 2 m/s)"


def test_a_vector_is_scaled_by_a_charge_and_a_mass() -> None:
    field = Vector2(Newton(2), Newton(4)) / Kilogram(2)
    assert field.x.value_in(field.x.unit) == 1
    assert isinstance(Vector2(Newton(1), Newton(1)) / Coulomb(1), Vector2)


def test_a_vector_is_not_divided_into_a_quantity() -> None:
    with pytest.raises(TypeError, match="unsupported operand"):
        Second(1) / Vector3(Metre(1), Metre(1), Metre(1))  # type: ignore[operator]  # ty: ignore[unsupported-operator]


def test_a_vector_is_not_divided_by_a_vector() -> None:
    stage = Vector3(Metre(1), Metre(1), Metre(1))
    with pytest.raises(TypeError, match="unsupported operand"):
        stage / stage  # type: ignore[operator]  # ty: ignore[unsupported-operator]


def test_a_pair_the_registry_has_no_type_for_is_refused_by_the_registry() -> None:
    with pytest.raises(MeasurementError, match="no registered engineering type"):
        Vector3(Metre(1), Metre(1), Metre(1)) * Second(1)  # type: ignore[operator]  # ty: ignore[unsupported-operator]


@pytest.mark.parametrize(
    ("vector", "operand"),
    [
        (Vector3(Kilogram(1), Kilogram(1), Kilogram(1)), Second(1)),
        (Vector3(Metre(1), Metre(1), Metre(1)), Metre(1)),
    ],
    ids=["a type of vector that has no products", "a type that is no scale"],
)
def test_a_pair_that_is_not_declared_is_refused_and_says_where_they_are_listed(
    vector: Vector3[Length], operand: object
) -> None:
    with pytest.raises(TypeError, match="_vector_kinds"):
        vector * operand  # type: ignore[operator]  # ty: ignore[unsupported-operator]


# The dot product.


def test_the_dot_product_is_the_quantity_the_two_types_multiply_into() -> None:
    force = Vector3(Newton(0), Newton(1), Newton(0))
    assert force.dot(Vector3(Metre(0), Metre(2), Metre(0))) == Newton(2) * Metre(1)
    assert isinstance(force.dot(Vector3(Metre(0), Metre(2), Metre(0))), Energy)
    speed = Vector3(MetrePerSecond(1), MetrePerSecond(3), MetrePerSecond(0))
    assert isinstance(force.dot(speed), Power)
    assert force.dot(speed) == Newton(3) * MetrePerSecond(1)


def test_the_dot_product_of_a_vector_with_itself_is_the_square_of_its_norm() -> None:
    stage = Vector3(Metre(3), Metre(4), Metre(0))
    assert stage.dot(stage) == stage.norm_squared() == Metre(5) * Metre(5)


def test_the_dot_product_refuses_what_it_is_not_given() -> None:
    stage = Vector3(Metre(3), Metre(4), Metre(0))
    with pytest.raises(TypeError, match="Vector3 and a Vector2"):
        stage.dot(Vector2(Metre(1), Metre(2)))  # type: ignore[call-overload]  # ty: ignore[no-matching-overload]
    with pytest.raises(TypeError, match="cannot take the dot product"):
        stage.dot(Metre(1))  # type: ignore[call-overload]  # ty: ignore[no-matching-overload]
    with pytest.raises(TypeError, match="_vector_kinds"):
        Vector3(Kilogram(1), Kilogram(1), Kilogram(1)).dot(stage)  # type: ignore[call-overload]  # ty: ignore[no-matching-overload]


# The cross product.


def test_the_cross_product_of_a_length_and_a_force_is_a_torque() -> None:
    lever = Vector3(Metre(1), Metre(0), Metre(0))
    force = Vector3(Newton(0), Newton(1), Newton(0))
    torque = lever.cross(force)
    assert torque.z == Torque.from_force(Newton(1), Metre(1))
    assert torque.x == Torque.from_force(Newton(0), Metre(1))
    assert isinstance(torque.z, Torque)


def test_the_cross_product_is_not_the_product_of_the_two_quantities() -> None:
    lever = Vector3(Metre(1), Metre(0), Metre(0))
    force = Vector3(Newton(0), Newton(1), Newton(0))
    assert not isinstance(lever.cross(force).z, Energy)
    assert isinstance(lever.dot(Vector3(Metre(1), Metre(0), Metre(0))), Area)


def test_the_cross_product_is_the_other_way_round_for_the_other_order() -> None:
    a = Vector3(Metre(1), Metre(2), Metre(3))
    b = Vector3(Metre(4), Metre(5), Metre(6))
    expected = (Metre(-3) * Metre(1), Metre(6) * Metre(1), Metre(-3) * Metre(1))
    assert a.cross(b) == Vector3(*expected)
    assert a.cross(b) == -b.cross(a)


def test_the_cross_product_of_a_vector_with_itself_is_zero() -> None:
    a = Vector3(Metre(1), Metre(2), Metre(3))
    assert a.cross(a) == Vector3.zero(Area)


def test_the_cross_product_of_a_velocity_and_a_flux_density_is_a_field() -> None:
    velocity = Vector3(MetrePerSecond(1), MetrePerSecond(0), MetrePerSecond(0))
    flux = Vector3(Tesla(0), Tesla(1), Tesla(0))
    assert repr(velocity.cross(flux)) == "Vector3(0 V/m, 0 V/m, 1 V/m)"


def test_the_cross_product_of_an_angular_velocity_and_a_length_is_a_velocity() -> None:
    turning = Vector3(RadianPerSecond(0), RadianPerSecond(0), RadianPerSecond(1))
    reach = Vector3(Metre(1), Metre(0), Metre(0))
    assert turning.cross(reach).y == RadianPerSecond(1) * Metre(1)


def test_a_pair_with_no_cross_rule_is_refused_and_names_the_table() -> None:
    force = Vector3(Newton(0), Newton(1), Newton(0))
    with pytest.raises(TypeError, match="CROSS_RULES"):
        force.cross(force)  # type: ignore[call-overload]  # ty: ignore[no-matching-overload]
    with pytest.raises(TypeError, match="CROSS_RULES"):
        force.cross(Vector3(Metre(1), Metre(0), Metre(0)))  # type: ignore[call-overload]  # ty: ignore[no-matching-overload]


def test_the_cross_product_in_a_plane_is_the_component_out_of_it() -> None:
    cross = Vector2(Metre(3), Metre(4)).cross_z(Vector2(Metre(1), Metre(2)))
    assert cross == Metre(2) * Metre(1)
    assert isinstance(cross, Area)
    assert Vector2(Metre(1), Metre(0)).cross_z(Vector2(Newton(0), Newton(1))) == (
        Torque.from_force(Newton(1), Metre(1))
    )


def test_the_cross_product_refuses_the_wrong_arity() -> None:
    with pytest.raises(TypeError, match="Vector3 and a Vector2"):
        Vector3(Metre(1), Metre(2), Metre(3)).cross(Vector2(Metre(1), Metre(2)))  # type: ignore[call-overload]  # ty: ignore[no-matching-overload]


# The square of the norm.


def test_the_square_of_the_norm_is_exact_and_a_quantity_of_the_squared_type() -> None:
    assert Vector3(Metre(3), Metre(4), Metre(0)).norm_squared() == Metre(5) * Metre(5)
    assert isinstance(Vector3(Metre(3), Metre(4), Metre(0)).norm_squared(), Area)
    squared = Vector2(Volt(3), Volt(4)).norm_squared()
    assert isinstance(squared, VoltageSquared)
    assert squared == Volt(5) * Volt(5)


def test_the_square_of_the_norm_agrees_with_the_norm_within_the_precision() -> None:
    stage = Vector3(Metre(1), Metre(2), Metre(0))
    assert stage.norm_squared() == Metre(5) * Metre(1)
    assert abs(stage.norm().value_in(stage.unit) ** 2 - 5) < Fraction(1, 10**25)


def test_a_type_without_a_square_has_no_square_of_the_norm() -> None:
    with pytest.raises(MeasurementError, match="no registered engineering type"):
        Vector3(Newton(1), Newton(1), Newton(1)).norm_squared()  # type: ignore[attr-defined]  # ty: ignore[unresolved-attribute]


def test_a_type_that_is_not_declared_has_no_square_of_the_norm() -> None:
    with pytest.raises(TypeError, match="_vector_kinds"):
        Vector3(Kilogram(1), Kilogram(1), Kilogram(1)).norm_squared()  # type: ignore[attr-defined]  # ty: ignore[unresolved-attribute]


def test_components_of_two_types_still_cannot_be_made() -> None:
    with pytest.raises(IncompatibleDimensionError):
        Vector2(Metre(1), Second(1))  # type: ignore[type-var]  # ty: ignore[invalid-argument-type]
