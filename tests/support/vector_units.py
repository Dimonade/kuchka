"""Vectors of every published unit of every linear quantity type, for round trips."""

from __future__ import annotations

from fractions import Fraction
from typing import Any

from kuchka import Vector2
from kuchka import Vector3
from kuchka.quantities.base import LinearQuantity
from tests.support.kinds import UNIT_TABLES

MAGNITUDES = (Fraction(0), Fraction(5), Fraction(7, 3), Fraction(-21, 5))
"""The components: a zero, a whole number, a fraction, and a negative decimal."""

LINEAR_UNITS = [
    (name, unit.symbol)
    for name, table in UNIT_TABLES.items()
    for unit in table.units
    if isinstance(table[unit.symbol](1), LinearQuantity)
]
"""The `(table, symbol)` of every unit of every linear quantity type."""

VECTORS = (Vector2, Vector3)


def vectors_in(name: str, symbol: str) -> list[Any]:
    """Return a `Vector2` and a `Vector3` of the unit `symbol` of the table `name`."""
    table = UNIT_TABLES[name]
    made = []
    for vector, arity in ((Vector2, 2), (Vector3, 3)):
        for start in range(len(MAGNITUDES) - arity + 1):
            parts = [table[symbol](m) for m in MAGNITUDES[start : start + arity]]
            made.append(vector(*parts))
    return made


def ids(units: list[tuple[str, str]]) -> list[str]:
    """Return a test id for each unit."""
    return [f"{name}-{symbol}" for name, symbol in units]
