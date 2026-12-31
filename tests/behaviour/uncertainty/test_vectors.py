"""`UncertainVector2` and `UncertainVector3`."""

from __future__ import annotations

import operator
import pickle
from fractions import Fraction
from typing import Any

import pytest

from kuchka import InvalidMeasurementError
from kuchka import MeasurementError
from kuchka import Metre
from kuchka import Millimetre
from kuchka import Newton
from kuchka import Ratio
from kuchka import Second
from kuchka import Vector2
from kuchka import Vector3
from kuchka import quantities
from kuchka.uncertainty import Uncertain
from kuchka.uncertainty import UncertainVector2
from kuchka.uncertainty import UncertainVector3
from kuchka.uncertainty import plus_minus
from kuchka.vectors._kinds import CROSS_RULES
from kuchka.vectors._kinds import KINDS

ARM = Vector3(Metre(3), Metre(4), Metre(0))
PUSH = Vector3(Newton(0), Newton(10), Newton(0))


def _exact(name: str, *values: int) -> Any:  # noqa: ANN401 -- a vector of any kind
    cls = getattr(quantities, name)
    parts = [cls.of(value, cls.canonical_unit) for value in values]
    return (Vector3 if len(parts) == 3 else Vector2)(*parts)  # noqa: PLR2004


def _uncertain(exact: Any) -> Any:  # noqa: ANN401
    return plus_minus(exact, exact.x * 0 + type(exact.x).of(1, exact.unit))


@pytest.mark.parametrize(("left", "right", "result"), CROSS_RULES)
def test_a_cross_product_has_the_type_the_exact_one_has(
    left: str, right: str, result: str
) -> None:
    a = _exact(left, 1, 2, 3)
    b = _exact(right, 4, 5, 6)
    for other in (b, _uncertain(b)):
        crossed = _uncertain(a).cross(other)
        assert crossed.nominal == a.cross(b)
        assert type(crossed.x.nominal).__name__ == result


@pytest.mark.parametrize("kind", KINDS)
def test_dot_and_norm_squared_have_the_exact_types(kind: str) -> None:
    exact = _exact(kind, 3, 4)
    reading = _uncertain(exact)
    assert reading.norm().nominal == exact.norm()
    try:
        squared = exact.norm_squared()
    except MeasurementError as refused:
        with pytest.raises(type(refused)):
            reading.norm_squared()
        return
    assert reading.norm_squared().nominal == squared


def test_the_uncertainty_of_a_cross_product() -> None:
    arm = plus_minus(ARM, Metre(0.01))
    push = plus_minus(PUSH, Newton(0.5))
    # z = x * Fy - y * Fx, each of the four factors on its own
    expected = (10 * Fraction(1, 100)) ** 2 + (3 * Fraction(1, 2)) ** 2
    expected += (4 * Fraction(1, 2)) ** 2
    z = arm.cross(push).z
    assert float(z.uncertainty.value_in(z.uncertainty.unit)) == pytest.approx(
        float(expected) ** 0.5
    )


def test_norm_takes_the_uncertainty_along_the_vector() -> None:
    reading = plus_minus(ARM, Millimetre(10))
    assert reading.norm() == Uncertain(Metre(5), Millimetre(10))


def test_a_zero_vector_has_no_uncertainty_of_its_norm() -> None:
    zero = plus_minus(Vector2(Metre(0), Metre(0)), Metre(1))
    with pytest.raises(InvalidMeasurementError, match="zero vector"):
        zero.norm()


def test_the_components_are_the_arithmetic_of_uncertain() -> None:
    reading = plus_minus(ARM, Millimetre(10))
    assert (reading / Second(2)).x == reading.x / Second(2)
    assert (reading + reading).y == reading.y + reading.y
    assert (ARM - reading).z == ARM.z - reading.z
    assert 2 * reading == reading * 2


def test_arity_and_kind_are_kept() -> None:
    reading = plus_minus(ARM, Millimetre(10))
    assert isinstance(reading, UncertainVector3)
    with pytest.raises(TypeError, match="axes"):
        reading + plus_minus(Vector2(Metre(1), Metre(1)), Metre(1))  # type: ignore[operator]  # ty: ignore[unsupported-operator]


@pytest.mark.parametrize(
    ("exact", "spread"),
    [
        (Vector2(Metre(3), Metre(4)), Vector2(Metre(1), Metre(1))),
        (ARM, Vector3(Metre(1), Metre(1), Metre(1))),
    ],
)
def test_projected_vectors_keep_their_arity_and_do_not_mix_with_uncertain_scalars(
    exact, spread
) -> None:
    reading = plus_minus(exact, Metre(1))
    assert reading.nominal == exact
    assert reading.uncertainty == spread
    gain = plus_minus(Ratio(1), Ratio(0.1))
    for left, right in ((gain, reading.nominal), (reading.nominal, gain)):
        with pytest.raises(TypeError, match="unsupported operand"):
            operator.mul(left, right)


def test_an_ordering_is_refused() -> None:
    reading = plus_minus(ARM, Millimetre(10))
    with pytest.raises(TypeError, match="no order"):
        assert reading < reading  # type: ignore[operator]  # ty: ignore[unsupported-operator]  # noqa: PLR0124


def test_a_vector_pickles() -> None:
    reading = plus_minus(Vector2(Metre(1), Metre(2)), Millimetre(10))
    assert isinstance(reading, UncertainVector2)
    assert pickle.loads(pickle.dumps(reading)) == reading
