"""The release of a checker is read the same way for each of them."""

from __future__ import annotations

import pytest

from tests.support.static_checkers import CHECKERS
from tests.support.static_checkers import require_or_skip
from tests.support.static_checkers import version
from tests.support.static_checkers import weaker_than

OLDEST_MYPY = (1, 11)


@pytest.mark.parametrize("checker", CHECKERS)
def test_a_release_is_a_tuple_of_numbers(checker: str) -> None:
    require_or_skip(checker)
    release = version(checker)
    assert len(release) >= len(OLDEST_MYPY)
    assert all(isinstance(part, int) for part in release)


def test_a_checker_is_not_weaker_than_the_oldest_release_it_is_held_to() -> None:
    require_or_skip("mypy")
    assert not weaker_than("mypy", OLDEST_MYPY)
    assert weaker_than("mypy", (99,))
