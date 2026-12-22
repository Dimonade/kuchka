"""A vector round-trips through its wire form, exactly, in the unit it was shown in.

Written by `wire.dump` and read by `wire.load` and by `parse`, written as a mapping and
read by `from_dict`, and read by the converter of an `attrs` field, a vector of every
published unit of every linear quantity type is the vector that was written, in the
same unit.
"""

from __future__ import annotations

from typing import Any

import pytest

from kuchka import Vector3
from kuchka import parse
from kuchka import wire
from kuchka.attrs import parse_field
from tests.support.vector_units import LINEAR_UNITS
from tests.support.vector_units import ids
from tests.support.vector_units import vectors_in


def _target(vector: Any) -> Any:  # noqa: ANN401 -- a vector type with its quantity type
    return type(vector)[type(vector.x)]


@pytest.mark.parametrize(("name", "symbol"), LINEAR_UNITS, ids=ids(LINEAR_UNITS))
def test_a_vector_round_trips_through_the_text(name: str, symbol: str) -> None:
    for original in vectors_in(name, symbol):
        text = wire.dump(original)
        for restored in (
            wire.load(text, _target(original)),
            parse(text, _target(original)),
            parse_field(_target(original))(text),
        ):
            assert restored == original
            assert restored.unit is original.unit
            assert type(restored) is type(original)


@pytest.mark.parametrize(("name", "symbol"), LINEAR_UNITS, ids=ids(LINEAR_UNITS))
def test_a_vector_round_trips_through_a_mapping(name: str, symbol: str) -> None:
    for original in vectors_in(name, symbol):
        data = wire.to_dict(original)
        restored = wire.from_dict(data, _target(original))
        assert restored == original
        assert restored.unit is original.unit
        assert wire.load(data, _target(original)) == original


@pytest.mark.parametrize(("name", "symbol"), LINEAR_UNITS, ids=ids(LINEAR_UNITS))
def test_the_text_of_a_vector_is_its_components_with_one_unit(
    name: str, symbol: str
) -> None:
    for original in vectors_in(name, symbol):
        text = wire.dump(original)
        numbers, _, unit = text[1:].partition("]")
        assert text.startswith("[")
        assert len(numbers.split(", ")) == len(original.components)
        assert unit.strip() == original.unit.symbol


def test_a_vector_passes_through_load_unchanged() -> None:
    (original, *_) = [v for v in vectors_in(*LINEAR_UNITS[0]) if isinstance(v, Vector3)]
    assert wire.load(original, _target(original)) is original
