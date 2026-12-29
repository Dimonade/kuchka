"""A Pydantic field of a vector round-trips every unit of every linear type, exactly."""

from __future__ import annotations

from typing import Annotated
from typing import Any

import pytest

from tests.support.libraries import require_or_skip
from tests.support.vector_units import LINEAR_UNITS
from tests.support.vector_units import ids
from tests.support.vector_units import vectors_in

require_or_skip("pydantic")

from pydantic import TypeAdapter

from kuchka.pydantic import Quantity

_ADAPTERS: dict[Any, TypeAdapter[Any]] = {}


def _adapter(target: Any) -> TypeAdapter[Any]:  # noqa: ANN401 -- a vector type
    if target not in _ADAPTERS:
        _ADAPTERS[target] = TypeAdapter(Annotated[target, Quantity])
    return _ADAPTERS[target]


@pytest.mark.parametrize(("name", "symbol"), LINEAR_UNITS, ids=ids(LINEAR_UNITS))
def test_every_unit_round_trips_through_json(name: str, symbol: str) -> None:
    for original in vectors_in(name, symbol):
        adapter = _adapter(type(original)[type(original.x)])
        restored = adapter.validate_json(adapter.dump_json(original))
        assert restored == original
        assert restored.unit is original.unit
        assert adapter.dump_python(original) is original
