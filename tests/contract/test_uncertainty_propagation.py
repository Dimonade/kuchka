"""Propagation follows the arithmetic of every quantity type, without exceptions."""

from __future__ import annotations

import operator
from fractions import Fraction
from typing import TYPE_CHECKING
from typing import Any
from typing import get_overloads

import pytest

from kuchka import MeasurementError
from kuchka.uncertainty import Uncertain
from tests.support.kinds import QUANTITY_TYPES
from tests.support.kinds import TYPE_IDS
from tests.support.kinds import sample_of

if TYPE_CHECKING:
    from collections.abc import Callable

    from kuchka.quantities.base.storage import _ScalarStorage


def _uncertainty_of(cls: type, magnitude: int | Fraction) -> _ScalarStorage[Any]:
    kind = cls._uncertainty_type()
    return kind(Fraction(magnitude), kind._canonical_unit)  # type: ignore[no-any-return]  # noqa: SLF001


def _reading(cls: type, nominal: int, uncertainty: int) -> Uncertain[Any]:
    value = sample_of(cls)
    nominal_value = type(value)(Fraction(nominal), value.unit)
    return Uncertain(nominal_value, _uncertainty_of(cls, uncertainty))


def _assert_same_outcome(
    quantity_operation: Callable[[], Any],
    uncertain_operation: Callable[[], Any],
) -> None:
    try:
        expected = quantity_operation()
    except Exception as expected_error:  # noqa: BLE001 -- compares the public outcome
        with pytest.raises(type(expected_error)):
            uncertain_operation()
        return
    result = uncertain_operation()
    assert result.nominal == expected


@pytest.mark.parametrize("cls", QUANTITY_TYPES, ids=TYPE_IDS)
def test_addition_follows_the_quantity_for_every_type(cls: type) -> None:
    first = _reading(cls, 12, 3)
    second = _reading(cls, 5, 4)

    _assert_same_outcome(
        lambda: first.nominal + second.nominal,
        lambda: first + second,
    )
    try:
        result = first + second
    except (TypeError, MeasurementError):
        return
    assert result.uncertainty == _uncertainty_of(type(result.nominal), 5)


@pytest.mark.parametrize("cls", QUANTITY_TYPES, ids=TYPE_IDS)
def test_subtraction_follows_the_quantity_for_every_type(cls: type) -> None:
    first = _reading(cls, 12, 3)
    second = _reading(cls, 5, 4)

    result = first - second

    assert result.nominal == first.nominal - second.nominal
    assert result.uncertainty == _uncertainty_of(type(result.nominal), 5)


@pytest.mark.parametrize("cls", QUANTITY_TYPES, ids=TYPE_IDS)
def test_exact_additive_operands_contribute_zero_uncertainty(cls: type) -> None:
    reading = _reading(cls, 12, 3)
    exact = sample_of(cls)

    _assert_same_outcome(
        lambda: reading.nominal + exact,
        lambda: reading + exact,
    )
    _assert_same_outcome(
        lambda: exact + reading.nominal,
        lambda: exact + reading,
    )
    _assert_same_outcome(
        lambda: reading.nominal - exact,
        lambda: reading - exact,
    )
    _assert_same_outcome(
        lambda: exact - reading.nominal,
        lambda: exact - reading,
    )


@pytest.mark.parametrize("cls", QUANTITY_TYPES, ids=TYPE_IDS)
def test_unary_operations_follow_the_quantity_for_every_type(cls: type) -> None:
    reading = _reading(cls, 12, 3)

    _assert_same_outcome(lambda: -reading.nominal, lambda: -reading)
    with pytest.raises(TypeError):
        abs(reading)


@pytest.mark.parametrize("cls", QUANTITY_TYPES, ids=TYPE_IDS)
@pytest.mark.parametrize(
    ("quantity_operation", "uncertain_operation", "uncertainty"),
    [
        (
            lambda value: operator.mul(value, -2),
            lambda value: operator.mul(value, -2),
            Fraction(6),
        ),
        (
            lambda value: operator.mul(-2, value),
            lambda value: operator.mul(-2, value),
            Fraction(6),
        ),
        (
            lambda value: operator.truediv(value, -2),
            lambda value: operator.truediv(value, -2),
            Fraction(3, 2),
        ),
    ],
    ids=["multiply", "reflected-multiply", "divide"],
)
def test_scaling_follows_the_quantity_for_every_type(
    cls: type,
    quantity_operation: Callable[[Any], Any],
    uncertain_operation: Callable[[Any], Any],
    uncertainty: Fraction,
) -> None:
    reading = _reading(cls, 12, 3)

    _assert_same_outcome(
        lambda: quantity_operation(reading.nominal),
        lambda: uncertain_operation(reading),
    )
    try:
        result = uncertain_operation(reading)
    except TypeError:
        return
    assert result.uncertainty == _uncertainty_of(cls, uncertainty)


POINT_TYPES = tuple(cls for cls in QUANTITY_TYPES if cls._uncertainty_type() is not cls)


@pytest.mark.parametrize("cls", POINT_TYPES, ids=lambda cls: cls.__name__)
def test_every_point_shifts_by_its_uncertain_difference(cls: type) -> None:
    point = _reading(cls, 12, 3)
    delta_type = cls._uncertainty_type()
    delta = _reading(delta_type, 5, 4)

    for result in (point + delta, delta + point, point - delta):
        assert type(result.nominal) is cls
        assert type(result.uncertainty) is delta_type
        assert result.uncertainty == _uncertainty_of(cls, 5)

    for result in (
        point + delta.nominal,
        delta.nominal + point,
        point.nominal + delta,
        delta + point.nominal,
        point - delta.nominal,
        point.nominal - delta,
    ):
        assert type(result.nominal) is cls
        assert type(result.uncertainty) is delta_type


@pytest.mark.parametrize(
    "method",
    [Uncertain.__add__, Uncertain.__radd__, Uncertain.__sub__, Uncertain.__rsub__],
)
def test_every_point_type_is_written_in_every_additive_overload_set(
    method: object,
) -> None:
    expected = {f"Uncertain[{cls.__name__}]" for cls in POINT_TYPES}
    declared = {
        str(overload.__annotations__["self"])
        for overload in get_overloads(method)  # type: ignore[arg-type]
    }

    assert expected <= declared
