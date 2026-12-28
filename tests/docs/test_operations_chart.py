"""Every cell of the operations chart is run.

A row of `docs/concepts/operations.md` is a Python expression, and each cell starts
with what the expression gives for the shape of its column.
"""

from __future__ import annotations

import re
from pathlib import Path

import pytest

from tests.support.libraries import require_or_skip

require_or_skip("numpy")

import numpy as np

import kuchka
from kuchka.numpy import QuantityArray
from kuchka.numpy import Trace
from kuchka.units import AMPERE
from kuchka.units import MILLIVOLT
from kuchka.units import VOLT

CHART = Path(__file__).parents[2] / "docs" / "concepts" / "operations.md"
# A formatter pads the columns of a table, so no number of spaces is assumed.
ROW = re.compile(r"^\|\s*`([^`]+)`\s*\|(.+)\|\s*$")
SHAPES = ("scalar", "vector", "array", "trace")


def _namespace(shape: str) -> dict[str, object]:
    """Return `x`, `y`, a current `i`, and the constants of one column."""

    def on_a_grid(values: list[int]) -> Trace[kuchka.Voltage]:
        samples = QuantityArray.of(kuchka.Voltage, values, VOLT)
        return Trace.at_interval(samples, kuchka.Second(1).to_sampling_period())

    x, y, i = {
        "scalar": (kuchka.Volt(2), kuchka.Volt(1), kuchka.Ampere(2)),
        "vector": (
            kuchka.Vector3(kuchka.Volt(1), kuchka.Volt(2), kuchka.Volt(3)),
            kuchka.Vector3(kuchka.Volt(1), kuchka.Volt(1), kuchka.Volt(1)),
            kuchka.Vector3(kuchka.Ampere(1), kuchka.Ampere(1), kuchka.Ampere(1)),
        ),
        "array": (
            QuantityArray.of(kuchka.Voltage, [1, 2, 3], VOLT),
            QuantityArray.of(kuchka.Voltage, [1, 1, 1], VOLT),
            QuantityArray.of(kuchka.Current, [1, 1, 1], AMPERE),
        ),
        "trace": (
            on_a_grid([1, 2, 3]),
            on_a_grid([1, 1, 1]),
            QuantityArray.of(kuchka.Current, [1, 1, 1], AMPERE),
        ),
    }[shape]
    return {
        "x": x,
        "y": y,
        "i": i,
        "np": np,
        "Volt": kuchka.Volt,
        "Ampere": kuchka.Ampere,
        "Percent": kuchka.Percent,
        "Second": kuchka.Second,
        "VOLT": VOLT,
        "MILLIVOLT": MILLIVOLT,
    }


def describe(expression: str, shape: str) -> str:  # noqa: PLR0911 -- one per word
    """Return the word the chart uses for what `expression` gives."""
    try:
        result = eval(expression, _namespace(shape))  # noqa: S307 -- our own page
    except Exception as error:  # noqa: BLE001 -- the error is what is described
        return type(error).__name__
    if isinstance(result, Trace):
        return f"trace[{result.kind.__name__}]"
    if isinstance(result, QuantityArray):
        return f"array[{result.kind.__name__}]"
    if isinstance(result, kuchka.Vector3):
        return f"vector[{type(result.x).__name__}]"
    if isinstance(result, np.ndarray):
        if result.dtype == bool:
            return "mask"
        return "objects" if result.dtype == object else "numbers"
    if isinstance(result, np.bool_):
        return "bool"
    return type(result).__name__


def _cells() -> list[tuple[str, str, str]]:
    cells = []
    for line in CHART.read_text(encoding="utf-8").splitlines():
        if row := ROW.match(line):
            expression = row[1].replace("\\|", "|")
            for shape, cell in zip(SHAPES, row[2].split("|"), strict=True):
                said = re.match(r"\s*`([^`]+)`", cell)
                assert said, f"{expression}: {cell!r} starts with no result"
                cells.append((expression, shape, said[1]))
    return cells


CELLS = _cells()


def test_every_row_of_every_operation_table_is_read():
    rows, inside = 0, False
    for line in CHART.read_text(encoding="utf-8").splitlines():
        if not line.startswith("|"):
            inside = False
        elif re.match(r"\|\s*Operation\s*\|", line):
            inside = True
        elif inside and not set(line) <= set("|-: "):
            rows += 1
    assert rows
    assert len(CELLS) == rows * len(SHAPES)


@pytest.mark.parametrize(
    ("expression", "shape", "said"), CELLS, ids=[f"{s}: {e}" for e, s, _ in CELLS]
)
def test_a_cell_says_what_runs(expression, shape, said):
    assert describe(expression, shape) == said
