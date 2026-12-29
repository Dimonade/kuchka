"""The table of cross products in the vectors page is the table the code declares.

A pair the page lists and the code does not declare, or the other way round, would tell
a reader something that is not true, so the two are compared.
"""

from __future__ import annotations

import re
from pathlib import Path

from kuchka.vectors._kinds import CROSS_RULES

PAGE = Path(__file__).resolve().parents[2] / "docs" / "concepts" / "vectors.md"
ROW = re.compile(r"^\| `(\w+)`\s*\| `(\w+)`\s*\| `(\w+)`\s*\|$", re.MULTILINE)


def test_the_page_lists_the_pairs_that_have_a_cross_product() -> None:
    text = PAGE.read_text(encoding="utf-8")
    table = text.split("| Left", 1)[1].split("\n\n", 1)[0]
    assert set(ROW.findall(table)) == set(CROSS_RULES)
