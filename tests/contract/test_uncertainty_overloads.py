"""Every declared `*`, `/` and `**` of `Uncertain` is what the operator returns."""

from __future__ import annotations

import ast
import operator
from fractions import Fraction
from pathlib import Path
from typing import TYPE_CHECKING
from typing import Any

import pytest

from kuchka import quantities
from kuchka import uncertainty
from kuchka.uncertainty import Uncertain

if TYPE_CHECKING:
    from collections.abc import Iterator

MODULE = Path(uncertainty.__file__).parents[1] / "_uncertain_operators.py"
OPERATORS = {"__mul__": operator.mul, "__truediv__": operator.truediv}


def _declared(method: str) -> Iterator[tuple[str, str, str]]:
    """Yield `(receiver, operand, result)` for the overloads with an exact result."""
    for node in ast.walk(ast.parse(MODULE.read_text(encoding="utf-8"))):
        if not (isinstance(node, ast.FunctionDef) and node.name == method):
            continue
        receiver_note, operand_note = (a.annotation for a in node.args.args)
        if receiver_note is None or node.returns is None:
            continue
        receiver = ast.unparse(receiver_note).split("[", 1)[1][:-1]
        operand = ast.unparse(operand_note).split(" | ")[-1]  # type: ignore[arg-type]
        result = ast.unparse(node.returns).split("[", 1)[1][:-1]
        if "LinearQuantity" not in (receiver, result) and operand != "Numeric":
            yield receiver, operand, result


def _value(name: str, magnitude: int) -> Any:  # noqa: ANN401 -- any quantity type
    cls = getattr(quantities, name)
    return cls._make(Fraction(magnitude), cls.canonical_unit)


def _uncertain(name: str, magnitude: int) -> Uncertain[Any]:
    value = _value(name, magnitude)
    return Uncertain(value, value._uncertainty_with_magnitude(Fraction(1)))  # noqa: SLF001


@pytest.mark.parametrize("method", OPERATORS)
def test_a_declared_product_or_quotient_is_what_the_runtime_returns(
    method: str,
) -> None:
    operation = OPERATORS[method]
    declared = list(_declared(method))
    assert len(declared) > 900  # noqa: PLR2004 -- the registry has about that many
    for receiver, operand, result in declared:
        left = _uncertain(receiver, 12)
        for right in (_uncertain(operand, 3), _value(operand, 3)):
            got = operation(left, right)
            assert type(got.nominal).__name__ == result, (receiver, operand)


def test_a_declared_reflected_quotient_is_what_the_runtime_returns() -> None:
    for receiver, operand, result in _declared("__rtruediv__"):
        got = _value(operand, 12) / _uncertain(receiver, 3)
        assert type(got.nominal).__name__ == result, (operand, receiver)


def test_a_declared_power_is_what_the_runtime_returns() -> None:
    for node in ast.walk(ast.parse(MODULE.read_text(encoding="utf-8"))):
        if not (isinstance(node, ast.FunctionDef) and node.name == "__pow__"):
            continue
        receiver_note, exponent_note = (a.annotation for a in node.args.args)
        if receiver_note is None or node.returns is None:
            continue
        text = ast.unparse(exponent_note)  # type: ignore[arg-type]
        if not text.startswith("Literal["):
            continue
        receiver = ast.unparse(receiver_note).split("[", 1)[1][:-1]
        result = ast.unparse(node.returns).split("[", 1)[1][:-1]
        got = _uncertain(receiver, 2) ** int(text[8:-1])
        assert type(got.nominal).__name__ == result, (receiver, text)
