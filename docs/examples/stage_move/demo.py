"""Run this file directly: `python demo.py` from this directory.

Plans a straight move of a three-axis stage from a spec, then shows what the stage
refuses: a target off the travel, a feed an axis cannot follow, a spec written with a
wrong unit or a wrong number of components, and a position added to a velocity.
"""

from __future__ import annotations

from dataclasses import replace
from pathlib import Path
from typing import TYPE_CHECKING

from stage import MoveError
from stage import arrives
from stage import load_spec
from stage import plan

from kuchka import IncompatibleDimensionError
from kuchka import Length
from kuchka import ParseError
from kuchka import Vector3
from kuchka import parse
from kuchka import wire

if TYPE_CHECKING:
    from collections.abc import Callable

HERE = Path(__file__).parent


def _refused(what: str, action: Callable[[], object]) -> None:
    """Print the message of the error that `action` raises, which it must."""
    try:
        action()
    except (MoveError, ParseError, IncompatibleDimensionError) as error:
        print(f"  {what}:\n    {str(error).splitlines()[0]}")
    else:
        msg = f"{what} was not refused."
        raise AssertionError(msg)


def main() -> None:
    """Plan the move of the spec, then try what the stage must refuse."""
    stage, move = load_spec(HERE / "stage_spec.toml")
    planned = plan(stage, move)

    print(f"From {move.start} to {move.target}:\n")
    print(f"  displacement  {planned.displacement}")
    print(f"  path          {planned.path_length}")
    print(f"  duration      {planned.duration} at {move.feed}")
    print(f"  axis speeds   {planned.velocity}")
    print(f"  work          {planned.work} against a drag of {move.drag}")
    print(f"  arrives       {arrives(planned, move)}")

    print("\nA target whose path is not a whole number of millimetres:\n")
    skew = replace(move, target=wire.load("[90, 110, 5] mm", Vector3[Length]))
    planned = plan(stage, skew)
    squared = planned.displacement.norm_squared()
    product = planned.path_length * planned.path_length
    print(f"  path               {planned.path_length}")
    print(f"  squared, exact     {squared}")
    print(f"  path times path    {product}")
    difference = abs(product - squared)
    print(f"  equal              {product == squared}, they differ by {difference}")
    print(f"  still arrives      {arrives(planned, skew)}")

    print("\nWhat the stage refuses:\n")
    _refused(
        "a target off the travel",
        lambda: plan(
            stage, replace(move, target=wire.load("[250, 190, 55] mm", Vector3[Length]))
        ),
    )
    _refused(
        "a feed an axis cannot follow",
        lambda: plan(stage, replace(move, feed=parse("0.5 m/s", type(move.feed)))),
    )
    _refused(
        "a position that is written with a speed",
        lambda: wire.load("[250, 190, 5] mm/s", Vector3[Length]),
    )
    _refused(
        "a position with two axes", lambda: wire.load("[250, 190] mm", Vector3[Length])
    )
    _refused(
        "a unit on each axis",
        lambda: wire.load("[250 mm, 190 mm, 5 mm]", Vector3[Length]),
    )
    _refused("a position added to a velocity", lambda: move.start + planned.velocity)  # type: ignore[operator]  # ty: ignore[unsupported-operator]


if __name__ == "__main__":
    main()
