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
        ("2 katun", mayan.Katun(2)),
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
    assert all(count == 0 or count * seconds > 0 for count in counts)


def test_long_count_refuses_a_plain_number() -> None:
    with pytest.raises(IncompatibleDimensionError):
        mayan.long_count(360)  # type: ignore[arg-type]


@pytest.mark.parametrize(
    ("span", "expected"),
    [
        (
            Second(0),
            (
                mayan.Baktun(0),
                mayan.Katun(0),
                mayan.Tun(0),
                mayan.Winal(0),
                mayan.Kin(0),
            ),
        ),
        (
            mayan.Kin(20),
            (
                mayan.Baktun(0),
                mayan.Katun(0),
                mayan.Tun(0),
                mayan.Winal(1),
                mayan.Kin(0),
            ),
        ),
        (
            mayan.Winal(18),
            (
                mayan.Baktun(0),
                mayan.Katun(0),
                mayan.Tun(1),
                mayan.Winal(0),
                mayan.Kin(0),
            ),
        ),
        (
            mayan.Tun(20),
            (
                mayan.Baktun(0),
                mayan.Katun(1),
                mayan.Tun(0),
                mayan.Winal(0),
                mayan.Kin(0),
            ),
        ),
        (
            mayan.Katun(20),
            (
                mayan.Baktun(1),
                mayan.Katun(0),
                mayan.Tun(0),
                mayan.Winal(0),
                mayan.Kin(0),
            ),
        ),
        (
            mayan.Baktun(41),
            (
                mayan.Baktun(41),
                mayan.Katun(0),
                mayan.Tun(0),
                mayan.Winal(0),
                mayan.Kin(0),
            ),
        ),
    ],
)
def test_long_count_exact_carries(
    span: Time,
    expected: tuple[Time, Time, Time, Time, Time],
) -> None:
    assert mayan.long_count(span) == expected

@pytest.mark.parametrize(
    "boundary",
    [
        mayan.Kin(20),
        mayan.Winal(18),
        mayan.Tun(20),
        mayan.Katun(20),
    ],
)
def test_long_count_preserves_remainders_around_boundaries(
    boundary: Time,
) -> None:
    just_before = mayan.long_count(boundary - Second(1))
    just_after = mayan.long_count(boundary + Second(1))

    assert just_before[-1] == mayan.Kin(
        Fraction(1_727_999, 86_400)
    )
    assert just_after[-1] == mayan.Kin(
        Fraction(1, 86_400)
    )

@pytest.mark.parametrize(
    "span",
    [
        Second(Fraction(1, 2)),
        mayan.Kin(20),
        mayan.Winal(18),
        mayan.Tun(20),
        mayan.Katun(20),
        mayan.Baktun(41),
    ],
)
def test_long_count_negative_is_componentwise_inverse(
    span: Time,
) -> None:
    positive = mayan.long_count(span)
    negative = mayan.long_count(-span)

    assert negative == tuple(-part for part in positive)


def test_archaic_units_require_explicit_permission() -> None:
    with pytest.raises(UnknownUnitError):
        parse("2 k'in", Time)