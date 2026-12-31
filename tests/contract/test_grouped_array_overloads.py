"""Grouping overloads must not lose precise results or accept unsupported operands."""

from __future__ import annotations

import ast
from collections import Counter
from dataclasses import replace
from typing import TYPE_CHECKING

import pytest

from tests.support.generator import GENERATOR
from tests.support.libraries import require_or_skip as require_library
from tests.support.static_checkers import CHECKERS
from tests.support.static_checkers import plain
from tests.support.static_checkers import require_or_skip
from tests.support.static_checkers import reveal

if TYPE_CHECKING:
    from pathlib import Path


SOURCE = """\
from typing import reveal_type
from kuchka import Current, Frequency, Resistance, Time, Voltage
from kuchka.numpy import QuantityArray
from kuchka.numpy.uncertain_array import UncertainArray
from kuchka.uncertainty import Uncertain

MixedCurrent = (
    Current | QuantityArray[Current] | Uncertain[Current] | UncertainArray[Current]
)

def probe(
    voltage: QuantityArray[Voltage],
    reading: UncertainArray[Voltage],
    amps: UncertainArray[Current],
    exact: Current | QuantityArray[Current],
    mixed: MixedCurrent,
    different: QuantityArray[Resistance] | Current,
    wrong: Current | str,
    exact_or_uncertain: QuantityArray[Voltage] | UncertainArray[Voltage],
    kind_union: QuantityArray[Voltage] | QuantityArray[Resistance],
    broad: QuantityArray[Current | Resistance],
    frequency: UncertainArray[Frequency],
    time: Time | Uncertain[Time],
) -> None:
"""

CASES = (
    ("voltage * exact", "QuantityArray[Power]"),
    ("reading * mixed", "UncertainArray[Power]"),
    ("reading / mixed", "UncertainArray[Resistance]"),
    ("reading / different", "UncertainArray[Current] | UncertainArray[Resistance]"),
    ("exact_or_uncertain / amps", "UncertainArray[Resistance]"),
    ("kind_union * exact", "QuantityArray[Power] | QuantityArray[Voltage]"),
    ("reading * wrong", None),
    ("voltage * broad", None),
    ("frequency * time", None),
)


def _type(revealed: str) -> str:
    """Normalize module qualification and the order of a union's alternatives."""
    return " | ".join(sorted(_members(ast.parse(plain(revealed), mode="eval").body)))


@pytest.mark.parametrize("checker", CHECKERS)
def test_grouped_array_signatures_keep_inference_and_refusals(
    checker: str, tmp_path: Path
) -> None:
    require_library("numpy")
    require_or_skip(checker)
    path = tmp_path / "grouped_array_signatures.py"
    lines = SOURCE.splitlines()
    expected = {}
    for expression, result in CASES:
        lines.append(f"    reveal_type({expression})")
        expected[len(lines)] = _type(result) if result is not None else None
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")
    assert reveal(checker, path, _type) == expected


def _members(node: ast.expr) -> list[str]:
    if isinstance(node, ast.BinOp) and isinstance(node.op, ast.BitOr):
        return [*_members(node.left), *_members(node.right)]
    if (
        isinstance(node, ast.Subscript)
        and isinstance(node.value, ast.Name)
        and node.value.id == "Union"
        and isinstance(node.slice, ast.Tuple)
    ):
        return [member for item in node.slice.elts for member in _members(item)]
    return [ast.unparse(node)]


def _concrete_cases(lines: list[str]) -> Counter[tuple[str, str, str]]:
    cases: Counter[tuple[str, str, str]] = Counter()
    for node in ast.walk(ast.parse("\n".join(["class Operators:", *lines]))):
        if isinstance(node, ast.FunctionDef):
            own, other = (arg.annotation for arg in node.args.args)
            assert other is not None
            assert node.returns is not None
            recv = ast.unparse(own) if own is not None else "self"
            cases.update(
                (recv, member, ast.unparse(node.returns)) for member in _members(other)
            )
    return cases


@pytest.mark.parametrize("name", ["QuantityArray", "UncertainArray"])
def test_grouping_preserves_the_registry_signatures(name: str) -> None:
    kinds = ("Current", "Frequency", "Resistance", "Time", "Voltage")
    spec = next(spec for spec in GENERATOR.CONTAINERS if spec.name == name)
    spec = replace(spec, kinds=kinds, operands=kinds)
    types = GENERATOR.quantity_types()
    grouped = GENERATOR.container_declarations(spec, types)
    original = GENERATOR.container_declarations(
        replace(spec, group_operands=False), types
    )
    assert grouped.keys() == original.keys()
    assert len(grouped["__mul__"]) < len(original["__mul__"])
    for method in grouped:
        assert _concrete_cases(grouped[method]) == _concrete_cases(original[method])
