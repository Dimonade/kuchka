"""Propagation follows the arithmetic of every quantity type, without exceptions."""

from __future__ import annotations

import operator
from fractions import Fraction
from typing import TYPE_CHECKING
from typing import Any
from typing import get_overloads

import pytest

from kuchka import InvalidMeasurementError
from kuchka import MeasurementError
from kuchka.quantities import ScalarQuantity
from kuchka.uncertainty import Uncertain
from tests.support.kinds import QUANTITY_TYPES
from tests.support.kinds import TYPE_IDS
from tests.support.kinds import sample_of
from tests.support.stored import stored

if TYPE_CHECKING:
    from collections.abc import Callable


def _uncertainty_of(cls: type, magnitude: int | Fraction) -> ScalarQuantity[Any]:
    kind = cls._uncertainty_type()  # type: ignore[attr-defined]
    return kind._make(Fraction(magnitude), kind.canonical_unit)  # type: ignore[no-any-return]


def _reading(
    cls: type, nominal: int | Fraction, uncertainty: int | Fraction
) -> Uncertain[Any]:
    value = sample_of(cls)
    nominal_value = type(value)._make(Fraction(nominal), value.unit)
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


def _canonical_reading(
    cls: type, nominal: int | Fraction, uncertainty: int | Fraction
) -> Uncertain[Any]:
    nominal_value = cls._make(Fraction(nominal), cls.canonical_unit)  # type: ignore[attr-defined]
    return Uncertain(nominal_value, _uncertainty_of(cls, uncertainty))


@pytest.mark.parametrize("left_cls", QUANTITY_TYPES, ids=TYPE_IDS)
def test_multiplication_follows_the_quantity_for_every_pair_of_types(
    left_cls: type,
) -> None:
    left = _canonical_reading(left_cls, 4, 3)
    for right_cls in QUANTITY_TYPES:
        right = _canonical_reading(right_cls, 1, 1)
        try:
            expected = left.nominal * right.nominal
        except Exception as expected_error:  # noqa: BLE001 -- compares public outcome
            for call in (
                lambda r=right: left * r,
                lambda r=right: left * r.nominal,
                lambda r=right: left.nominal * r,
            ):
                with pytest.raises(type(expected_error)):
                    call()
            continue

        if not isinstance(expected, ScalarQuantity):
            for call in (
                lambda r=right: left * r,
                lambda r=right: left * r.nominal,
                lambda r=right: left.nominal * r,
            ):
                with pytest.raises(InvalidMeasurementError):
                    call()
            continue

        both = left * right
        left_exact = left.nominal * right
        right_exact = left * right.nominal
        assert both.nominal == expected
        assert left_exact.nominal == expected
        assert right_exact.nominal == expected
        assert stored(both.uncertainty) == Fraction(5, 4) * abs(stored(expected))
        assert stored(left_exact.uncertainty) == abs(stored(expected))
        assert stored(right_exact.uncertainty) == Fraction(3, 4) * abs(stored(expected))


@pytest.mark.parametrize("left_cls", QUANTITY_TYPES, ids=TYPE_IDS)
def test_division_follows_the_quantity_for_every_pair_of_types(
    left_cls: type,
) -> None:
    left = _canonical_reading(left_cls, 12, 3)
    for right_cls in QUANTITY_TYPES:
        right = _canonical_reading(right_cls, 2, Fraction(2, 3))
        try:
            expected = left.nominal / right.nominal
        except Exception as expected_error:  # noqa: BLE001 -- compares public outcome
            for call in (
                lambda r=right: left / r,
                lambda r=right: left / r.nominal,
                lambda r=right: left.nominal / r,
            ):
                with pytest.raises(type(expected_error)):
                    call()
            continue

        assert isinstance(expected, ScalarQuantity)
        both = left / right
        left_exact = left.nominal / right
        right_exact = left / right.nominal
        assert both.nominal == expected
        assert left_exact.nominal == expected
        assert right_exact.nominal == expected
        assert stored(both.uncertainty) == Fraction(5, 12) * abs(stored(expected))
        assert stored(left_exact.uncertainty) == Fraction(1, 3) * abs(stored(expected))
        assert stored(right_exact.uncertainty) == Fraction(1, 4) * abs(stored(expected))


@pytest.mark.parametrize("cls", QUANTITY_TYPES, ids=TYPE_IDS)
def test_reciprocal_division_follows_the_quantity_for_every_type(cls: type) -> None:
    reading = _canonical_reading(cls, 2, Fraction(1, 5))

    _assert_same_outcome(
        lambda: 6 / reading.nominal,
        lambda: 6 / reading,
    )
    try:
        result = 6 / reading
    except (TypeError, MeasurementError):
        return
    assert stored(result.uncertainty) == Fraction(1, 10) * abs(stored(result.nominal))


@pytest.mark.parametrize("cls", QUANTITY_TYPES, ids=TYPE_IDS)
@pytest.mark.parametrize("exponent", [-2, -1, 0, 1, 2, 3, 4])
def test_integer_powers_follow_the_quantity_for_every_type(
    cls: type, exponent: int
) -> None:
    reading = _canonical_reading(cls, 2, Fraction(1, 5))

    _assert_same_outcome(
        lambda: reading.nominal**exponent,
        lambda: reading**exponent,
    )
    try:
        result = reading**exponent
    except (TypeError, MeasurementError):
        return
    expected_ratio = abs(exponent) * Fraction(1, 10)
    assert stored(result.uncertainty) == expected_ratio * abs(stored(result.nominal))

    zero_reading = _canonical_reading(cls, 0, Fraction(1, 5))
    _assert_same_outcome(
        lambda: zero_reading.nominal**exponent,
        lambda: zero_reading**exponent,
    )
    zero_slope_exponent = 2
    if exponent >= zero_slope_exponent:
        assert stored((zero_reading**exponent).uncertainty) == 0
