"""Metre and litre units answer to the American spelling, in code and in text."""

from __future__ import annotations

import importlib
import pkgutil

import pytest

import kuchka.units
from kuchka.internal.unit_table import UnitTable


def _american(name: str) -> str:
    for si, american in (("metre", "meter"), ("litre", "liter")):
        for case in (str.lower, str.upper, str.title):
            name = name.replace(case(si), case(american))
    return name


PUBLISHED = kuchka.units.__all__
SI_NAMES = [
    name
    for name in PUBLISHED
    if _american(name) != name and not name.endswith("_WORDS")
]

TABLES: dict[str, UnitTable[object]] = {
    name: table
    for info in pkgutil.walk_packages(kuchka.units.__path__, "kuchka.units.")
    for name, table in vars(importlib.import_module(info.name)).items()
    if isinstance(table, UnitTable)
}


@pytest.mark.parametrize("name", SI_NAMES)
def test_every_published_name_has_an_american_twin(name: str) -> None:
    assert getattr(kuchka.units, _american(name)) is getattr(kuchka.units, name)


@pytest.mark.parametrize("table", TABLES.values(), ids=TABLES.keys())
def test_every_unit_name_is_read_in_american_spelling(
    table: UnitTable[object],
) -> None:
    for unit in table.units:
        spoken = unit.name.replace("_", " ")
        assert table.resolve(_american(spoken))[0] is unit


@pytest.mark.parametrize(
    ("spelling", "symbol"),
    [
        ("coulomb per meter", "C/m"),
        ("coulombs per square meter", "C/m²"),
        ("Coulombs Per Cubic Metres", None),
        ("farads per meter", "F/m"),
        ("henry per meter", "H/m"),
    ],
)
def test_the_plural_may_stand_before_per(spelling: str, symbol: str | None) -> None:
    found = [t.resolve(spelling)[0].symbol for t in TABLES.values() if spelling in t]
    assert set(found) == ({symbol} if symbol else set())
