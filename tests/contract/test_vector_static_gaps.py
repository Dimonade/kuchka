"""Where a type checker does not yet refuse what a vector refuses when it is built.

The components of a vector are quantities of one type, and `Vector3(Metre(1),
Second(1), Metre(0))` is an error when it runs.
The type variable of a vector is bound to the linear quantities, so the three
checkers join the two types in the arguments (to a union, or to `LinearQuantity`) and
accept it.
Each is an expected failure that fails once the checker refuses the line, which is when
the constructor is typed by the quantity types themselves.
"""

from __future__ import annotations

from typing import TYPE_CHECKING

import pytest

from tests.support.static_checkers import CHECKERS
from tests.support.static_checkers import require_or_skip
from tests.support.static_checkers import reveal

if TYPE_CHECKING:
    from pathlib import Path


@pytest.mark.xfail(
    strict=True,
    reason=(
        "the checkers join the types of the components of a vector, so a vector of "
        "two kinds of quantity is accepted when it is written and refused when it runs"
    ),
)
@pytest.mark.parametrize("checker", CHECKERS)
def test_a_vector_of_two_kinds_of_quantity_is_refused_when_it_is_written(
    checker: str, tmp_path: Path
) -> None:
    require_or_skip(checker)
    path = tmp_path / "mixed.py"
    path.write_text(
        "from kuchka import Metre, Second, Vector3\n"
        "reveal_type(Vector3(Metre(1), Second(1), Metre(0)))\n",
        encoding="utf-8",
    )
    assert reveal(checker, path) == {2: None}
