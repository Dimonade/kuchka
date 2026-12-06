"""An `Angle` has no order and says what to use, and `unwrapped` accumulates a phase.

A position on a circle cannot be compared, so the refusal names `AngularDisplacement`,
which can, and `unwrapped` carries an accumulated displacement forward by a new
position, the short way round in either direction.
"""

from __future__ import annotations

import operator
from fractions import Fraction

import pytest
from hypothesis import given
from hypothesis import strategies as st

from kuchka import Degree
from kuchka import DegreeDisplacement
from kuchka import Gradian
from kuchka import IncompatibleDimensionError
from kuchka import Radian
from kuchka import RadianDisplacement
from kuchka import Turn
from kuchka import Volt
from kuchka.bounds import Bounds
from kuchka.units import DEGREE
from kuchka.units import GRADIAN

HALF_TURN = Fraction(180)
OPERATORS = (operator.lt, operator.le, operator.gt, operator.ge)


@pytest.mark.parametrize("compare", OPERATORS)
def test_an_angle_has_no_order_and_names_the_linear_quantity(compare: object) -> None:
    with pytest.raises(TypeError, match="has no order") as caught:
        compare(Degree(350), Degree(10))  # type: ignore[operator]  # ty: ignore[call-non-callable]
    assert "`AngularDisplacement`" in str(caught.value)
    assert "difference()" in str(caught.value)


@pytest.mark.parametrize("compare", OPERATORS)
def test_comparing_an_angle_with_a_displacement_says_the_same(compare: object) -> None:
    with pytest.raises(TypeError, match="`AngularDisplacement`"):
        compare(Degree(10), DegreeDisplacement(20))  # type: ignore[operator]  # ty: ignore[call-non-callable]


def test_sorting_and_extremes_of_angles_are_refused_with_the_hint() -> None:
    with pytest.raises(TypeError, match="`AngularDisplacement`"):
        sorted([Degree(30), Degree(10)])
    with pytest.raises(TypeError, match="`AngularDisplacement`"):
        max(Degree(30), Degree(10))


def test_equality_and_hash_are_not_refused() -> None:
    assert Degree(370) == Degree(10)
    assert len({Degree(370), Degree(10)}) == 1


def test_a_displacement_is_ordered() -> None:
    assert DegreeDisplacement(720) > DegreeDisplacement(360)
    ordered = sorted([DegreeDisplacement(30), DegreeDisplacement(-90)])
    assert ordered == [DegreeDisplacement(-90), DegreeDisplacement(30)]


def test_bounds_of_an_angle_name_the_linear_quantity() -> None:
    with pytest.raises(TypeError, match="`AngularDisplacement`") as caught:
        Bounds(ge=Degree(0), le=Degree(10))  # type: ignore[type-var]  # ty: ignore[invalid-argument-type]
    assert "Angle has no ordering, so it has no bounds." in str(caught.value)


def test_bounds_of_a_displacement_hold_a_signed_joint_range() -> None:
    joint = Bounds(ge=DegreeDisplacement(-135), le=DegreeDisplacement(135))
    joint.check(DegreeDisplacement(-100))
    with pytest.raises(ValueError, match="above"):
        joint.check(DegreeDisplacement(200))


def test_unwrapped_goes_back_as_well_as_on() -> None:
    previous = DegreeDisplacement(370)  # the reading was 10 degrees
    assert Degree(350).unwrapped(previous) == DegreeDisplacement(350)
    assert Degree(30).unwrapped(previous) == DegreeDisplacement(390)


def test_a_falling_phase_is_not_lifted_a_turn() -> None:
    lifted = Degree(-20).to_angular_displacement()
    assert lifted == DegreeDisplacement(340)
    previous = DegreeDisplacement(370)
    step = Degree(350).difference(previous.to_angle())
    assert previous + step.to_angular_displacement() == DegreeDisplacement(710)
    assert Degree(350).unwrapped(previous) == DegreeDisplacement(350)


def test_the_first_reading_starts_nearest_zero() -> None:
    start = RadianDisplacement(0)
    assert Degree(340).unwrapped(start) == DegreeDisplacement(-20)
    assert Degree(20).unwrapped(start) == DegreeDisplacement(20)


def test_a_reading_is_carried_across_many_turns() -> None:
    previous = DegreeDisplacement(1070)  # 1070 = 2 turns and 350 degrees
    assert Degree(10).unwrapped(previous) == DegreeDisplacement(1090)
    assert Degree(10).unwrapped(DegreeDisplacement(-1070)) == DegreeDisplacement(-1070)
    assert Degree(30).unwrapped(DegreeDisplacement(-1070)) == DegreeDisplacement(-1050)


def test_exactly_half_a_turn_counts_as_forward() -> None:
    assert Degree(190).unwrapped(DegreeDisplacement(10)) == DegreeDisplacement(190)
    assert Degree(10).unwrapped(DegreeDisplacement(190)) == DegreeDisplacement(370)
    assert Degree(0).unwrapped(DegreeDisplacement(180)) == DegreeDisplacement(360)
    assert Degree(180).unwrapped(DegreeDisplacement(0)) == DegreeDisplacement(180)
    assert Degree(180).unwrapped(DegreeDisplacement(360)) == DegreeDisplacement(540)


def test_the_result_displays_in_the_unit_of_the_reading() -> None:
    result = Gradian(100).unwrapped(RadianDisplacement(0))
    assert result.unit is GRADIAN
    assert Degree(90).unwrapped(RadianDisplacement(0)).unit is DEGREE
    assert Turn(Fraction(1, 4)).unwrapped(RadianDisplacement(0)) == DegreeDisplacement(
        90
    )


def test_a_radian_reading_is_exact_against_a_displacement() -> None:
    reading = Radian(Fraction(1, 2))
    assert reading.unwrapped(RadianDisplacement(0)) == RadianDisplacement(
        Fraction(1, 2)
    )


def test_a_long_record_does_not_drift() -> None:
    truth = RadianDisplacement(0)
    estimate = RadianDisplacement(0)
    step = DegreeDisplacement(Fraction(7, 3))  # an odd step, 10000 times
    for _ in range(10_000):
        truth += step
        estimate = Degree(truth.value_in(DEGREE)).unwrapped(estimate)
    assert estimate == truth


@given(
    start=st.fractions(min_value=-2000, max_value=2000),
    steps=st.lists(
        st.fractions(min_value=-HALF_TURN + 1, max_value=HALF_TURN), max_size=40
    ),
)
def test_unwrapping_recovers_a_path_whose_steps_are_under_half_a_turn(
    start: Fraction, steps: list[Fraction]
) -> None:
    truth = DegreeDisplacement(start)
    estimate = Degree(start).unwrapped(DegreeDisplacement(start))
    assert estimate == truth
    for step in steps:
        truth += DegreeDisplacement(step)
        reading = Degree(truth.value_in(DEGREE))
        carried = reading.unwrapped(estimate)
        assert carried == truth
        assert abs(carried.value_in(DEGREE) - estimate.value_in(DEGREE)) <= HALF_TURN
        assert carried.to_angle() == reading
        estimate = carried


@given(
    reading=st.fractions(min_value=-1000, max_value=1000),
    previous=st.fractions(min_value=-1000, max_value=1000),
)
def test_the_result_is_the_reading_within_half_a_turn_of_the_previous(
    reading: Fraction, previous: Fraction
) -> None:
    carried = Degree(reading).unwrapped(DegreeDisplacement(previous))
    assert carried.to_angle() == Degree(reading)
    distance = carried.value_in(DEGREE) - previous
    assert -HALF_TURN < distance <= HALF_TURN


def test_a_plain_angle_is_no_accumulated_angle_and_the_error_says_what_is() -> None:
    with pytest.raises(IncompatibleDimensionError, match="RadianDisplacement\\(0\\)"):
        Degree(10).unwrapped(Degree(20))  # type: ignore[arg-type]  # ty: ignore[invalid-argument-type]


def test_a_quantity_of_another_type_is_refused() -> None:
    with pytest.raises(IncompatibleDimensionError, match="AngularDisplacement"):
        Degree(10).unwrapped(Volt(1))  # type: ignore[arg-type]  # ty: ignore[invalid-argument-type]


@pytest.mark.parametrize("previous", [0, 1.5, "10 deg", None])
def test_what_is_no_quantity_is_refused(previous: object) -> None:
    with pytest.raises(TypeError, match="AngularDisplacement"):
        Degree(10).unwrapped(previous)  # type: ignore[arg-type]  # ty: ignore[invalid-argument-type]
