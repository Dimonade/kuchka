"""Tests for stage.py.

This directory is documentation, not part of the installed `kuchka` package, so `stage`
is imported by adding this directory to `sys.path`, not through a package import.

Run with `pytest docs/examples/stage_move` from the repository root, or `pytest` from
inside this directory.
"""

from __future__ import annotations

import sys
from dataclasses import replace
from fractions import Fraction
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))

import pytest
from stage import Move
from stage import MoveError
from stage import arrives
from stage import load_spec
from stage import plan

from kuchka import IncompatibleDimensionError
from kuchka import Joule
from kuchka import Length
from kuchka import Metre
from kuchka import MetrePerSecond
from kuchka import Millimetre
from kuchka import Second
from kuchka import Vector3
from kuchka import Velocity
from kuchka import wire

SPEC = Path(__file__).parent / "stage_spec.toml"
STAGE, MOVE = load_spec(SPEC)


def _position(text: str) -> Vector3[Length]:
    return wire.load(text, Vector3[Length])


# The spec.


def test_the_spec_is_read_as_vectors() -> None:
    assert STAGE.travel_max == Vector3(Millimetre(300), Millimetre(200), Millimetre(50))
    assert STAGE.max_speed.y == MetrePerSecond(Fraction(1, 5))
    assert MOVE.start == Vector3(Millimetre(10), Millimetre(10), Millimetre(5))
    assert MOVE.feed == MetrePerSecond(Fraction(1, 10))


@pytest.mark.parametrize(
    ("line", "message"),
    [
        ('travel_max = "[300, 200] mm"', "`travel_max`: .*3 components, and 2"),
        (
            'travel_max = "[300 mm, 200 mm, 50 mm]"',
            "`travel_max`: .*writes its unit once",
        ),
        ('travel_max = "[300, 200, 50] s"', "`travel_max`: .*not a unit of Length"),
        ('travel_max = "300 mm"', "`travel_max`: .*numbers in brackets"),
    ],
)
def test_a_spec_that_is_written_wrongly_says_which_line(
    line: str, message: str, tmp_path: Path
) -> None:
    text = SPEC.read_text(encoding="utf-8").replace(
        'travel_max = "[300, 200, 50] mm"', line
    )
    path = tmp_path / "bad.toml"
    path.write_text(text, encoding="utf-8")
    with pytest.raises(MoveError, match=message):
        load_spec(path)


def test_a_spec_without_a_key_says_which(tmp_path: Path) -> None:
    text = SPEC.read_text(encoding="utf-8").replace('feed = "0.1 m/s"\n', "")
    path = tmp_path / "no_feed.toml"
    path.write_text(text, encoding="utf-8")
    with pytest.raises(MoveError, match="no `feed`"):
        load_spec(path)


# The plan.


def test_the_plan_of_the_move_of_the_spec_is_exact() -> None:
    planned = plan(STAGE, MOVE)
    assert planned.displacement == Vector3(
        Millimetre(240), Millimetre(180), Millimetre(0)
    )
    assert planned.path_length == Millimetre(300)
    assert planned.duration == Second(3)
    assert planned.velocity == Vector3(
        MetrePerSecond(Fraction(2, 25)),
        MetrePerSecond(Fraction(3, 50)),
        MetrePerSecond(0),
    )
    assert isinstance(planned.velocity.x, Velocity)
    assert planned.work == Joule(Fraction(-3, 10))
    assert arrives(planned, MOVE)


def test_a_path_that_is_not_a_whole_number_is_the_one_approximation() -> None:
    move = replace(MOVE, target=_position("[90, 110, 5] mm"))
    planned = plan(STAGE, move)
    squared = planned.displacement.norm_squared()
    product = planned.path_length * planned.path_length
    assert squared == Millimetre(80) * Millimetre(80) + Millimetre(100) * Millimetre(
        100
    )
    assert product != squared
    assert abs(product - squared) < Millimetre(1) * Millimetre(1) / 10**20
    assert arrives(planned, move)


def test_a_move_of_no_length_takes_no_time_and_does_no_work() -> None:
    move = replace(MOVE, target=MOVE.start)
    planned = plan(STAGE, move)
    assert planned.path_length == Metre(0)
    assert planned.duration == Second(0)
    assert planned.velocity == Vector3.zero(Velocity)
    assert planned.work == Joule(0)


def test_a_slower_feed_takes_longer_and_moves_each_axis_slower() -> None:
    slow = replace(MOVE, feed=MetrePerSecond(Fraction(1, 20)))
    planned = plan(STAGE, slow)
    assert planned.duration == Second(6)
    assert planned.velocity.x == MetrePerSecond(Fraction(1, 25))


# What it refuses.


def test_a_target_off_the_travel_names_the_axis() -> None:
    move = replace(MOVE, target=_position("[250, 190, 55] mm"))
    with pytest.raises(MoveError, match="the target z is 55 mm, outside the travel"):
        plan(STAGE, move)


def test_a_start_off_the_travel_is_refused_as_well() -> None:
    move = replace(MOVE, start=_position("[-1, 10, 5] mm"))
    with pytest.raises(MoveError, match="the start x is -1 mm"):
        plan(STAGE, move)


def test_a_feed_an_axis_cannot_follow_names_the_axis() -> None:
    move = replace(MOVE, feed=MetrePerSecond(Fraction(1, 2)))
    with pytest.raises(
        MoveError, match=r"axis x would move at 0\.4 m/s, above its 0\.2 m/s"
    ):
        plan(STAGE, move)


def test_a_feed_that_is_not_a_speed_is_refused() -> None:
    with pytest.raises(MoveError, match="above zero"):
        plan(STAGE, replace(MOVE, feed=MetrePerSecond(0)))


def test_a_position_and_a_velocity_cannot_be_added() -> None:
    planned = plan(STAGE, MOVE)
    with pytest.raises(IncompatibleDimensionError):
        MOVE.start + planned.velocity  # type: ignore[operator]


def test_the_move_holds_what_the_spec_gave() -> None:
    assert isinstance(MOVE, Move)
    assert MOVE.drag.dot(MOVE.target - MOVE.start) == Joule(Fraction(-3, 10))
