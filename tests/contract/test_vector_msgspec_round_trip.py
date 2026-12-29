"""A msgspec field of a vector round-trips every unit of every linear type, exactly."""

from __future__ import annotations

import pytest

from tests.support.libraries import require_or_skip
from tests.support.vector_units import LINEAR_UNITS
from tests.support.vector_units import ids
from tests.support.vector_units import vectors_in

require_or_skip("msgspec")

import msgspec.json

from kuchka.msgspec import kuchka_dec_hook
from kuchka.msgspec import kuchka_enc_hook


@pytest.mark.parametrize(("name", "symbol"), LINEAR_UNITS, ids=ids(LINEAR_UNITS))
def test_every_unit_round_trips_through_json(name: str, symbol: str) -> None:
    for original in vectors_in(name, symbol):
        raw = msgspec.json.encode(original, enc_hook=kuchka_enc_hook)
        restored = msgspec.json.decode(
            raw,
            type=type(original)[type(original.x)],
            dec_hook=kuchka_dec_hook,
        )
        assert restored == original
        assert restored.unit is original.unit
