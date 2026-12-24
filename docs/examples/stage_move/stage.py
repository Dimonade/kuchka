"""A straight move of a three-axis stage, planned from vectors.

A stage has three axes, each with its own travel and its own speed limit, and a move is
a start, a target, and a feed, the speed along the path.
The length of the path, the time it takes, the speed of each axis, and the work against
a constant drag are the vector arithmetic of one displacement, and a limit is a check
of each axis against its own.

`kuchka` supplies the vectors, the quantities, and the arithmetic between them.
This file supplies what is particular to a stage: the limits, the order of the axes, and
what a move that cannot be made says.
"""

from __future__ import annotations

import tomllib
from dataclasses import dataclass
from typing import TYPE_CHECKING
from typing import Any
from typing import TypeVar

from kuchka import Energy
from kuchka import Force
from kuchka import Length
from kuchka import Metre
from kuchka import MetrePerSecond
from kuchka import Millimetre
from kuchka import ParseError
from kuchka import Time
from kuchka import Vector3
from kuchka import Velocity
from kuchka import wire

if TYPE_CHECKING:
    from collections.abc import Callable
    from pathlib import Path

AXES = ("x", "y", "z")
ARRIVED = Millimetre(0.001)
"""How far from the target counts as there: a thousandth of a millimetre."""

_VectorT = TypeVar("_VectorT", bound="Vector3[Any]")


class MoveError(ValueError):
    """A move that the stage cannot make, or a spec that cannot be read."""


@dataclass(frozen=True)
class Stage:
    """The travel of each axis and the speed each may move at."""

    travel_min: Vector3[Length]
    travel_max: Vector3[Length]
    max_speed: Vector3[Velocity]

    def check_position(self, position: Vector3[Length], what: str) -> None:
        """Raise `MoveError` for an axis of `position` outside its travel."""
        axes = zip(
            AXES,
            self.travel_min.components,
            self.travel_max.components,
            position.components,
            strict=True,
        )
        for axis, low, high, value in axes:
            if not low <= value <= high:
                msg = (
                    f"the {what} {axis} is {value}, outside the travel {low} to {high}."
                )
                raise MoveError(msg)

    def check_speed(self, velocity: Vector3[Velocity]) -> None:
        """Raise `MoveError` for an axis that would move faster than it may."""
        axes = zip(AXES, self.max_speed.components, velocity.components, strict=True)
        for axis, limit, speed in axes:
            if abs(speed) > limit:
                msg = f"axis {axis} would move at {abs(speed)}, above its {limit}."
                raise MoveError(msg)


@dataclass(frozen=True)
class Move:
    """Where the probe is, where it goes, how fast, and the drag against it."""

    start: Vector3[Length]
    target: Vector3[Length]
    feed: Velocity
    drag: Vector3[Force]


@dataclass(frozen=True)
class Plan:
    """What a move takes: the path, the time, the speed of each axis, the work."""

    displacement: Vector3[Length]
    path_length: Length
    duration: Time
    velocity: Vector3[Velocity]
    work: Energy


def plan(stage: Stage, move: Move) -> Plan:
    """Plan a straight move of `stage`, or raise `MoveError` for one it cannot make."""
    stage.check_position(move.start, "start")
    stage.check_position(move.target, "target")
    if move.feed <= MetrePerSecond(0):
        msg = f"the feed is {move.feed}, and a move needs a speed above zero."
        raise MoveError(msg)
    displacement = move.target - move.start
    path_length = displacement.norm()
    duration = path_length / move.feed
    stationary = path_length == Metre(0)
    velocity = Vector3.zero(Velocity) if stationary else displacement / duration
    stage.check_speed(velocity)
    return Plan(
        displacement, path_length, duration, velocity, move.drag.dot(displacement)
    )


def arrives(planned: Plan, move: Move) -> bool:
    """Return whether the planned velocity, held for the planned time, arrives."""
    reached = move.start + planned.velocity * planned.duration
    return reached.is_close(move.target, tolerance=ARRIVED)


def _read(table: dict[str, str], key: str, target: Callable[..., _VectorT]) -> _VectorT:
    """Read the `key` of `table` as a vector of the type `target`."""
    try:
        return wire.load(table[key], target)
    except KeyError:
        msg = f"the spec has no `{key}`."
        raise MoveError(msg) from None
    except ParseError as error:
        msg = f"`{key}`: {error}"
        raise MoveError(msg) from error


def load_spec(path: Path) -> tuple[Stage, Move]:
    """Read the stage and the move from a TOML file."""
    with path.open("rb") as handle:
        data = tomllib.load(handle)
    stage, move = data.get("stage", {}), data.get("move", {})
    try:
        feed = wire.load(move["feed"], Velocity)
    except KeyError:
        msg = "the spec has no `feed`."
        raise MoveError(msg) from None
    except ParseError as error:
        msg = f"`feed`: {error}"
        raise MoveError(msg) from error
    return (
        Stage(
            _read(stage, "travel_min", Vector3[Length]),
            _read(stage, "travel_max", Vector3[Length]),
            _read(stage, "max_speed", Vector3[Velocity]),
        ),
        Move(
            _read(move, "start", Vector3[Length]),
            _read(move, "target", Vector3[Length]),
            feed,
            _read(move, "drag", Vector3[Force]),
        ),
    )
