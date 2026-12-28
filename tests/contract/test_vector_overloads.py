"""What a type checker is told about a vector is what the vector does.

The operators of `Vector2` and `Vector3` are declared by generated overloads, one for
each pair the registry has a result for among the types of `kuchka.vectors._kinds`.
Each is run, and its result has the type that is declared, and each checker infers
the same type for it.
Every other pair of those types is refused when it runs, because it is refused by a
checker.
"""

from __future__ import annotations

import operator
import re
import typing
from dataclasses import dataclass
from fractions import Fraction
from typing import TYPE_CHECKING

import pytest

from kuchka import MeasurementError
from kuchka import Vector2
from kuchka import Vector3
from kuchka import quantities
from kuchka.vectors._kinds import CROSS_RULES
from kuchka.vectors._kinds import KINDS
from tests.support.families import FAMILIES
from tests.support.static_checkers import CHECKERS
from tests.support.static_checkers import plain
from tests.support.static_checkers import require_or_skip
from tests.support.static_checkers import reveal

if TYPE_CHECKING:
    from pathlib import Path

CANONICAL = {family.quantity.__name__: family.canonical for family in FAMILIES}
VECTORS = {"Vector2": Vector2, "Vector3": Vector3}
METHODS = (
    "__mul__",
    "__truediv__",
    "__rmul__",
    "dot",
    "norm_squared",
    "cross",
    "cross_z",
)
OPERATORS = {
    "__mul__": operator.mul,
    "__truediv__": operator.truediv,
    "__rmul__": lambda vector, other: other * vector,
}
SELF = re.compile(r"_Vector[23]Operators\[(\w+)\]")
VECTOR = re.compile(r"Vector[23]\[(\w+)\]")
NUMBER = "Numeric | Proportion"


@dataclass(frozen=True)
class Declared:
    """One generated overload of a vector, read back from its mixin."""

    vector: str
    method: str
    kind: str | None
    operand: str | None
    result: str

    def __str__(self) -> str:
        return (
            f"{self.vector}[{self.kind}].{self.method}({self.operand}) -> {self.result}"
        )

    @property
    def own(self) -> str:
        """The type of the vector the overload is run on."""
        return self.kind or "Length"

    @property
    def expected(self) -> str:
        """What the overload declares and a checker infers."""
        if self.result == "Self":
            return f"{self.vector}[{self.own}]"
        return self.result


def _declared() -> list[Declared]:
    found = []
    for name, vector in VECTORS.items():
        mixin = next(c for c in vector.__mro__ if c.__name__.endswith("Operators"))
        for method in METHODS:
            if method not in vars(mixin):
                continue
            for function in typing.get_overloads(vars(mixin)[method]):
                notes = function.__annotations__
                parameter = next(
                    (n for n in notes if n not in {"self", "return"}), None
                )
                kind = SELF.fullmatch(notes.get("self", ""))
                found.append(
                    Declared(
                        name,
                        method,
                        kind.group(1) if kind else None,
                        notes[parameter] if parameter else None,
                        notes["return"],
                    )
                )
    return found


DECLARED = _declared()


def _sample(name: str) -> object:
    return CANONICAL[name](12)


def _vector(name: str, kind: str) -> object:
    return VECTORS[name](*([_sample(kind)] * (2 if name == "Vector2" else 3)))  # type: ignore[call-arg]


def _operand(declared: Declared) -> object:
    operand = declared.operand
    if operand is None:
        return None
    box = VECTOR.fullmatch(operand)
    if box:
        return _vector(declared.vector, box.group(1))
    if operand == NUMBER:
        return 2
    return _sample(operand)


def _run(declared: Declared) -> object:
    own = _vector(declared.vector, declared.own)
    operand = _operand(declared)
    if declared.method in {"dot", "cross", "cross_z"}:
        return getattr(own, declared.method)(operand)
    if declared.method == "norm_squared":
        return own.norm_squared()  # type: ignore[attr-defined]
    return OPERATORS[declared.method](own, operand)


def test_the_overloads_are_read_back() -> None:
    assert len(DECLARED) > 300  # noqa: PLR2004 -- two vectors, a few hundred each


@pytest.mark.parametrize("declared", DECLARED, ids=str)
def test_each_overload_returns_what_it_declares(declared: Declared) -> None:
    result = _run(declared)
    box = VECTOR.fullmatch(declared.expected)
    if box:
        assert isinstance(result, VECTORS[declared.vector])
        assert type(result.components[0]) is getattr(quantities, box.group(1))  # type: ignore[attr-defined]
    elif declared.expected == "Fraction":
        assert type(result) is Fraction
    else:
        assert type(result) is getattr(quantities, declared.expected)


OPERANDS = sorted(
    {d.operand for d in DECLARED if d.operand and hasattr(quantities, d.operand)}
)
"""Every quantity type that some vector is scaled or divided by."""


def _pairs() -> list[tuple[str, str, str]]:
    return [
        (vector, kind, scale)
        for vector in VECTORS
        for kind in KINDS
        for scale in OPERANDS
    ]


def _runs(apply: object, vector: object, operand: object) -> bool:
    """Return whether the operator accepts the operands."""
    try:
        apply(vector, operand)  # type: ignore[operator]
    except (TypeError, MeasurementError):
        return False
    return True


def test_a_pair_that_is_not_declared_is_refused_when_it_runs() -> None:
    declared = {
        (d.vector, d.method, d.kind, d.operand)
        for d in DECLARED
        if d.operand in OPERANDS
    }
    accepted = [
        f"{vector}[{kind}] {method} {scale}"
        for vector, kind, scale in _pairs()
        for method, apply in (
            ("__mul__", operator.mul),
            ("__truediv__", operator.truediv),
        )
        if _runs(apply, _vector(vector, kind), _sample(scale))
        and (vector, method, kind, scale) not in declared
    ]
    assert not accepted


def test_the_cross_rules_are_declared_and_nothing_else_is() -> None:
    declared = {
        (
            d.kind,
            VECTOR.fullmatch(d.operand).group(1),
            VECTOR.fullmatch(d.expected).group(1)
            if VECTOR.fullmatch(d.expected)
            else d.expected,
        )  # type: ignore[union-attr]
        for d in DECLARED
        if d.method in {"cross", "cross_z"} and d.vector == "Vector3"
    }
    assert declared == set(CROSS_RULES)


def _expression(declared: Declared) -> str:
    return {
        "__mul__": "own * other",
        "__truediv__": "own / other",
        "__rmul__": "other * own",
        "dot": "own.dot(other)",
        "norm_squared": "own.norm_squared()",
        "cross": "own.cross(other)",
        "cross_z": "own.cross_z(other)",
    }[declared.method]


def _annotation(declared: Declared) -> str:
    operand = declared.operand or ""
    box = VECTOR.fullmatch(operand)
    if box:
        return f"kuchka.{declared.vector}[kuchka.{box.group(1)}]"
    if operand == NUMBER:
        return "int"
    return f"kuchka.{operand}"


@pytest.mark.parametrize("checker", CHECKERS)
def test_the_checkers_infer_what_each_overload_declares(
    checker: str, tmp_path: Path
) -> None:
    require_or_skip(checker)
    lines = ["import kuchka"]
    index: dict[int, Declared] = {}
    for number, declared in enumerate(DECLARED):
        parameters = f"own: kuchka.{declared.vector}[kuchka.{declared.own}]"
        if declared.operand is not None:
            parameters += f", other: {_annotation(declared)}"
        lines.append(f"def f_{number}({parameters}) -> None:")
        lines.append(f"    reveal_type({_expression(declared)})")
        index[len(lines)] = declared
    path = tmp_path / "vectors.py"
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")
    revealed = reveal(checker, path, plain)
    wrong = [
        f"{declared}: {checker} {revealed.get(number)}"
        for number, declared in index.items()
        if revealed.get(number) != declared.expected
    ]
    assert not wrong, "\n".join(wrong[:20])
