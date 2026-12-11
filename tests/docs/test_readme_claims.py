"""The counts the README states are true, and cannot drift when a type is added.

The README says "over N quantities in F quantity families and more than M units".
A count that is stated is a floor, so that adding a quantity needs no edit of the
README, and a count that fell below the claim would fail here.
"""

from __future__ import annotations

import inspect
import re
from pathlib import Path

import kuchka.units
from kuchka.quantities import AffineQuantity
from kuchka.quantities import LinearQuantity
from kuchka.quantities import ModularQuantity
from kuchka.quantities import PureLogarithmicQuantity
from kuchka.quantities import ReferencedLogarithmicQuantity
from tests.support.kinds import QUANTITY_TYPES

README = Path(__file__).parents[2] / "README.md"
CLAIM = re.compile(
    r"over (?P<quantities>\d+) quantities in (?P<families>\d+) quantity families"
    r" and more than (?P<units>\d+) units"
)
SHAPES = (
    LinearQuantity,
    AffineQuantity,
    ModularQuantity,
    PureLogarithmicQuantity,
    ReferencedLogarithmicQuantity,
)


def _claims() -> list[re.Match[str]]:
    return list(CLAIM.finditer(README.read_text(encoding="utf-8")))


def _unit_constructors() -> int:
    return len(
        [
            name
            for name, value in vars(kuchka.units).items()
            if name[:1].isupper() and not name.isupper() and inspect.isfunction(value)
        ]
    )


def test_the_readme_states_the_counts_in_both_places() -> None:
    assert len(_claims()) == 2  # noqa: PLR2004 -- the opener and the comparison table


def test_the_quantities_claimed_are_there() -> None:
    for claim in _claims():
        assert int(claim["quantities"]) < len(QUANTITY_TYPES)


def test_the_families_claimed_are_exactly_the_shapes() -> None:
    present = {
        shape for cls in QUANTITY_TYPES for shape in SHAPES if issubclass(cls, shape)
    }
    for claim in _claims():
        assert int(claim["families"]) == len(present) == len(SHAPES)


def test_the_units_claimed_are_there() -> None:
    for claim in _claims():
        assert int(claim["units"]) < _unit_constructors()
