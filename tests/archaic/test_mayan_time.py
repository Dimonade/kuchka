"""Mayan Long Count units and the split into places."""

from __future__ import annotations

from typing import TYPE_CHECKING

import pytest
from hypothesis import given
from hypothesis import strategies as st

from kuchka import IncompatibleDimensionError
from kuchka import Second
from kuchka import Time
from kuchka import parse
from kuchka.units import DAY
from kuchka.units.archaic.mayan import time as mayan

if TYPE_CHECKING:
    from fractions import Fraction


@pytest.mark.parametrize(
    ("constructor", "days"),
    [
        (mayan.Kin, 1),
        (mayan.Winal, 20),
        (mayan.Tun, 360),
        (mayan.Katun, 7_200),
        (mayan.Baktun, 144_000),
    ],
)
def test_each_unit_is_a_whole_number_of_days(constructor, days: int) -> None:
    assert constructor(1).value_in(DAY) == days


@pytest.mark.parametrize(
    ("text", "expected"),
    [
        ("2 k'in", mayan.Kin(2)),
        ("2 Uinals", mayan.Winal(2)),
        ("2 katun", mayan.Tun(40)),
        ("2 K'atuns", mayan.Katun(2)),
        ("13 bak’tun", mayan.Baktun(13)),  # noqa: RUF001
        ("13 Bak'tun", mayan.Baktun(13)),
        ("13 b'ak'tuns", mayan.Baktun(13)),
    ],
)
def test_spellings_are_parsed(text: str, expected: Time) -> None:
    assert parse(text, Time, allow_archaic=True) == expected


@given(st.fractions(min_value=-(10**12), max_value=10**12))
def test_long_count_places_add_up_and_stay_in_range(seconds: Fraction) -> None:
    span = Second(seconds)
    parts = mayan.long_count(span)
    units = (mayan.BAKTUN, mayan.KATUN, mayan.TUN, mayan.WINAL, mayan.KIN)
    counts = [part.value_in(unit) for part, unit in zip(parts, units, strict=True)]

    assert sum(parts, start=Second(0)) == span
    assert all(count == int(count) for count in counts[:-1])
    assert all(
        abs(c) < limit for c, limit in zip(counts[1:], (20, 20, 18, 20), strict=True)
    )
    assert all(count * seconds >= 0 for count in counts)


def test_long_count_refuses_a_plain_number() -> None:
    with pytest.raises(IncompatibleDimensionError):
        mayan.long_count(360)  # type: ignore[arg-type]
