"""A vector of components of two types is refused when it is written.

The components of a vector are quantities of one type, and `Vector3(Metre(1), Second(1),
Metre(0))` is an error when it runs.
The constructor is typed by a type variable that is constrained to the quantity types,
and a constraint is never joined, so each checker refuses the line.
"""

from __future__ import annotations

from typing import TYPE_CHECKING

import pytest

from tests.support.static_checkers import CHECKERS
from tests.support.static_checkers import error_lines
from tests.support.static_checkers import require_or_skip
from tests.support.static_checkers import reveal

if TYPE_CHECKING:
    from pathlib import Path

LINES = {
    "two types in three components": "Vector3(Metre(1), Second(1), Metre(0))",
    "two types in two components": "Vector2(Metre(1), Second(1))",
    "a temperature": "Vector3(Celsius(1), Celsius(2), Celsius(3))",
    "plain numbers": "Vector2(1, 2)",
}


@pytest.mark.parametrize("checker", CHECKERS)
def test_a_vector_that_cannot_be_made_is_refused_when_it_is_written(
    checker: str, tmp_path: Path
) -> None:
    require_or_skip(checker)
    lines = ["from kuchka import Celsius, Metre, Second, Vector2, Vector3"]
    lines += [f"reveal_type({line})" for line in LINES.values()]
    path = tmp_path / "refused.py"
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")
    verdicts = reveal(checker, path)
    accepted = [
        what for number, what in enumerate(LINES, start=2) if verdicts.get(number)
    ]
    assert not accepted, f"{checker} accepted {accepted}"


@pytest.mark.parametrize(
    "checker",
    [
        pytest.param(
            "mypy",
            marks=pytest.mark.xfail(
                strict=True,
                reason=(
                    "mypy before 2.2 types the alias `Vector3[Length]` as the call of "
                    "its constructor and refuses a valid annotation, so the readers "
                    "take any callable that returns a vector, and mypy then accepts "
                    "the vector of another type"
                ),
            ),
        ),
        "pyright",
        "ty",
        "pyrefly",
    ],
)
def test_a_vector_read_into_the_wrong_annotation_is_refused(
    checker: str, tmp_path: Path
) -> None:
    require_or_skip(checker)
    lines = [
        "from kuchka import Current, Length, Vector2, Vector3, wire",
        'wrong_type: Vector3[Current] = wire.load("[1, 2, 0] m", Vector3[Length])',
        'wrong_arity: Vector2[Length] = wire.load("[1, 2, 0] m", Vector3[Length])',
    ]
    path = tmp_path / "wrong.py"
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")
    assert error_lines(checker, path) >= {2, 3}
