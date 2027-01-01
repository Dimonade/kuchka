"""Contract tests for `Uncertain` display, `format_parts`, `.to()`, and scaling."""

from __future__ import annotations

import decimal
from decimal import Context
from decimal import localcontext
from fractions import Fraction

import pytest

from kuchka import InvalidConversionError
from kuchka import MeasurementError
from kuchka.uncertainty import Uncertain
from tests.support.kinds import QUANTITY_TYPES
from tests.support.kinds import TYPE_IDS
from tests.support.kinds import UNIT_TABLES
from tests.support.kinds import sample_of

SPECS = ("", "g", ".1g", ".3g", ".2f", ".0f", "+.2f", ",.2g", "18.2f")
UNITS = [
    (name, unit.symbol) for name, table in UNIT_TABLES.items() for unit in table.units
]


def _uncertainty_of(cls: type, magnitude: Fraction) -> object:
    kind = cls._uncertainty_type()  # type: ignore[attr-defined]
    return kind._make(magnitude, kind.canonical_unit)


@pytest.mark.parametrize(
    ("name", "symbol"), UNITS, ids=[f"{name}-{symbol}" for name, symbol in UNITS]
)
def test_format_parts_joined_is_format_and_to_preserves_value_for_every_unit(
    name: str, symbol: str
) -> None:
    table = UNIT_TABLES[name]
    nominal = table[symbol](Fraction(7, 2))
    cls = type(nominal)
    reading = Uncertain(nominal, _uncertainty_of(cls, Fraction(1, 8)))
    exact = Uncertain(nominal, _uncertainty_of(cls, Fraction(0)))

    assert reading.unit == nominal.unit
    assert " ".join(reading.format_parts()) == repr(reading) == str(reading)
    assert " ".join(exact.format_parts()) == repr(exact) == str(exact)

    for spec in SPECS:
        pair_text, unit_text = reading.format_parts(spec)
        assert unit_text == nominal.unit.symbol
        assert f"{pair_text} {unit_text}" == format(reading, spec)

    for target in getattr(cls, "_applicable_units", ()):
        converted = reading.to(target)  # type: ignore[arg-type]
        assert converted == reading
        assert converted.unit == target
        assert converted.to(target) is converted  # type: ignore[arg-type]


@pytest.mark.parametrize("cls", QUANTITY_TYPES, ids=TYPE_IDS)
def test_auto_scale_and_context_isolation_hold_for_every_quantity_type(
    cls: type,
) -> None:
    nominal = sample_of(cls)
    reading = Uncertain(nominal, _uncertainty_of(cls, Fraction(1, 20)))

    scaled = reading.auto_scale()
    assert scaled == reading
    assert scaled.auto_scale() is scaled

    expected = repr(reading)
    hostile = Context(prec=2, rounding=decimal.ROUND_DOWN, traps=[decimal.Inexact])
    with localcontext(hostile):
        assert repr(reading) == expected
        assert f"{reading}" == expected


@pytest.mark.parametrize("cls", QUANTITY_TYPES, ids=TYPE_IDS)
def test_to_and_format_parts_reject_nonsense_cleanly_for_every_quantity_type(
    cls: type,
) -> None:
    reading = Uncertain(sample_of(cls), _uncertainty_of(cls, Fraction(1)))

    for bogus in ("not_a_unit", None, 42, object()):
        with pytest.raises((InvalidConversionError, MeasurementError)):
            reading.to(bogus)  # type: ignore[arg-type]  # ty: ignore[invalid-argument-type]
        if not isinstance(bogus, str):
            with pytest.raises(TypeError, match="must be str"):
                reading.format_parts(bogus)  # type: ignore[arg-type]  # ty: ignore[invalid-argument-type]
