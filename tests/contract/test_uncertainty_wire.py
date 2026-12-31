"""Every quantity type with an uncertainty crosses the wire and reads back."""

from __future__ import annotations

from fractions import Fraction
from typing import Any

import pytest
from hypothesis import given
from hypothesis import strategies as st

from kuchka import wire
from kuchka.uncertainty import Uncertain
from kuchka.uncertainty import wire as uncertain_wire
from tests.support.kinds import QUANTITY_TYPES

_EXACT = st.fractions(min_value=0, max_value=1000, max_denominator=1000)


def _reading(cls: Any, value: Fraction, spread: Fraction) -> Uncertain[Any]:  # noqa: ANN401
    nominal = cls._make(value, cls.canonical_unit)
    kind = cls._uncertainty_type()
    build: Any = Uncertain
    return build(nominal, kind._make(spread, kind.canonical_unit))  # type: ignore[no-any-return]


def _assert_same(read: Any, written: Uncertain[Any]) -> None:  # noqa: ANN401
    assert read == written
    assert read.nominal.unit == written.nominal.unit
    assert read.uncertainty.unit == written.uncertainty.unit


def _round_trips(reading: Uncertain[Any]) -> None:
    kind = type(reading.nominal)
    text = wire.dump(reading)
    _assert_same(uncertain_wire.load(text, kind), reading)
    _assert_same(uncertain_wire.load(text.replace("±", "+/-"), kind), reading)
    for form in wire.ValueForm:
        try:
            data = wire.to_dict(reading, form=form)
        except ValueError:
            continue
        read = uncertain_wire.from_dict(data, kind)
        if form is wire.ValueForm.Exact:
            _assert_same(read, reading)
        else:
            assert type(read.nominal) is type(reading.nominal)


@pytest.mark.parametrize("cls", QUANTITY_TYPES, ids=lambda cls: cls.__name__)
def test_a_reading_of_each_type_reads_back(cls: Any) -> None:  # noqa: ANN401
    _round_trips(_reading(cls, Fraction(7, 3), Fraction(1, 8)))


@given(cls=st.sampled_from(QUANTITY_TYPES), value=_EXACT, spread=_EXACT)
def test_any_exact_reading_reads_back(
    cls: Any,  # noqa: ANN401
    value: Fraction,
    spread: Fraction,
) -> None:
    _round_trips(_reading(cls, value, spread))
