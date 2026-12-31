"""What a type checker is told about an array or a trace is what it does.

The products, quotients, and powers are declared by generated overloads.
Each is run, its result has the declared type and holds what the scalars give element
by element, and each checker infers that type for it.
"""

from __future__ import annotations

import operator
import re
import typing
from dataclasses import dataclass
from fractions import Fraction
from typing import TYPE_CHECKING
from typing import Any

import pytest

from kuchka import SamplePerSecond
from kuchka import quantities
from tests.support.libraries import require_or_skip as require_library
from tests.support.static_checkers import CHECKERS
from tests.support.static_checkers import plain
from tests.support.static_checkers import require_or_skip
from tests.support.static_checkers import reveal

require_library("numpy")

import numpy as np

from kuchka.numpy import QuantityArray
from kuchka.numpy import Trace
from kuchka.numpy._array_operators import _QuantityArrayOperators
from kuchka.numpy._trace_operators import _TraceOperators

if TYPE_CHECKING:
    from pathlib import Path

METHODS = ("__mul__", "__truediv__", "__rmul__", "__rtruediv__", "__pow__")
SAMPLES = (-2.5, 0.0, 3.0, 1e-9, 1e9)
"""Negative, zero, tiny, and large. A divisor takes `DIVISORS`."""
DIVISORS = (-2.5, 0.5, 3.0, 1e-9, 1e9)
TOLERANCE = 1e-12
MIXINS = {"QuantityArray": _QuantityArrayOperators, "Trace": _TraceOperators}
SELF = re.compile(r"_(?:QuantityArray|Trace)Operators\[(\w+)\]")
ARRAY = re.compile(r"QuantityArray\[(\w+)\]")
LITERAL = re.compile(r"Literal\[(\d)\]")
NUMBER = "Numeric | Proportion"
DIMENSIONLESS = "NDArray[np.float64]"


@dataclass(frozen=True)
class Declared:
    """One generated overload, read back from a mixin."""

    container: str
    method: str
    kind: str | None
    operand: str
    result: str

    @property
    def own(self) -> str:
        """The type of the array the overload is run on."""
        return self.kind or "Length"

    @property
    def expected(self) -> str:
        """What the overload declares and a checker infers."""
        return f"{self.container}[{self.own}]" if self.result == "Self" else self.result

    def __str__(self) -> str:
        return (
            f"{self.container}[{self.kind}].{self.method}({self.operand}) "
            f"-> {self.result}"
        )


def _declared() -> list[Declared]:
    found = []
    for container, mixin in MIXINS.items():
        for method in METHODS:
            for overload in typing.get_overloads(getattr(mixin, method, None)):
                notes = overload.__annotations__
                of_self = SELF.fullmatch(notes.get("self", ""))
                operand = next(
                    v for k, v in notes.items() if k not in {"self", "return"}
                )
                kind = of_self[1] if of_self else None
                # Check every concrete member of a grouped signature independently.
                operands = [operand] if operand == NUMBER else operand.split(" | ")
                found.extend(
                    Declared(container, method, kind, member, notes["return"])
                    for member in operands
                )
    return found


DECLARED = _declared()


def _unit(kind: type) -> Any:  # noqa: ANN401
    """Return a unit of `kind` other than the canonical one, where there is one."""
    others = sorted(
        (u for u in kind._applicable_units if u != kind.canonical_unit),  # noqa: SLF001
        key=lambda u: (abs(float(u.scale) - 1000), u.symbol),
    )
    return others[0] if others else kind.canonical_unit


def _side(name: str, samples: tuple[float, ...]) -> tuple[object, list[object]]:
    """Return an array of the type `name`, and its samples as scalars."""
    kind = getattr(quantities, name)
    array = QuantityArray.from_canonical(kind, list(samples)).to(_unit(kind))
    return array, [kind.of(x, kind.canonical_unit) for x in samples]


def _run(case: Declared) -> tuple[object, list[object]]:
    """Return what the array operator gives, and what the scalars give."""
    divides = case.method in {"__truediv__", "__rtruediv__"}
    reflected = case.method in {"__rmul__", "__rtruediv__"}
    apply = operator.truediv if divides else operator.mul
    mine = DIVISORS if case.method == "__rtruediv__" else SAMPLES
    theirs = DIVISORS if case.method == "__truediv__" else SAMPLES[::-1]
    array, scalars = _side(case.own, mine)
    if case.container == "Trace":
        array = Trace.at_rate(array, SamplePerSecond(1))
    if exponent := LITERAL.fullmatch(case.operand):
        power = int(exponent[1])
        return array**power, [s**power for s in scalars]
    other: object
    others: list[object]
    if array_operand := ARRAY.fullmatch(case.operand):
        other, others = _side(array_operand[1], theirs)
    elif case.operand in {NUMBER, "Numeric"}:
        other, others = 4, [4] * len(mine)
    else:
        kind = getattr(quantities, case.operand)
        other = kind.of(4, kind.canonical_unit)
        others = [other] * len(mine)
    left, right = (other, array) if reflected else (array, other)
    lefts, rights = (others, scalars) if reflected else (scalars, others)
    return apply(left, right), [apply(a, b) for a, b in zip(lefts, rights, strict=True)]


def _canonical(value: object) -> float:
    if isinstance(value, Fraction):
        return float(value)
    return float(value.value_in(type(value).canonical_unit))


@pytest.mark.parametrize("method", METHODS)
def test_every_declared_overload_gives_what_the_scalars_give(method):
    wrong = []
    cases = [case for case in DECLARED if case.method == method]
    assert cases
    for case in cases:
        result, expected = _run(case)
        if isinstance(result, Trace):
            result = result.samples
            name = f"Trace[{result.kind.__name__}]"
            numbers, types = result.canonical, {result.kind}
        elif isinstance(result, QuantityArray):
            name, numbers = f"QuantityArray[{result.kind.__name__}]", result.canonical
            types = {result.kind}
        else:
            name, numbers = DIMENSIONLESS, result
            types = {Fraction}
        values = np.array([_canonical(v) for v in expected])
        if (
            name != case.expected
            or {type(v) for v in expected} != types
            or not np.allclose(numbers, values, rtol=TOLERANCE, atol=0)
            or numbers.flags.writeable
        ):
            wrong.append(f"{case}: {name} {numbers} against {values}")
    assert not wrong, "\n".join(wrong[:20])


def _module(path: Path) -> dict[int, Declared]:
    """Write a file that asks for the type of each overload, and map its lines."""
    names = sorted(
        {c.own for c in DECLARED}
        | {m[1] for c in DECLARED if (m := ARRAY.fullmatch(c.operand))}
        | {c.operand for c in DECLARED if c.operand.isidentifier()} - {"Numeric"}
    )
    lines = [
        "from typing_extensions import reveal_type",
        "from kuchka.numpy import QuantityArray",
        "from kuchka.numpy import Trace",
        *(f"from kuchka.quantities import {name}" for name in names),
        "",
        "def probe(",
        *(
            f"    a{name}: QuantityArray[{name}], t{name}: Trace[{name}], "
            f"q{name}: {name},"
            for name in names
        ),
        ") -> None:",
    ]
    cases = {}
    for case in DECLARED:
        mine = f"{'t' if case.container == 'Trace' else 'a'}{case.own}"
        if literal := LITERAL.fullmatch(case.operand):
            expression = f"{mine} ** {literal[1]}"
        else:
            if operand := ARRAY.fullmatch(case.operand):
                other = f"a{operand[1]}"
            elif case.operand in {NUMBER, "Numeric"}:
                other = "4"
            else:
                other = f"q{case.operand}"
            sign = "/" if "truediv" in case.method else "*"
            reflected = case.method in {"__rmul__", "__rtruediv__"}
            left, right = (other, mine) if reflected else (mine, other)
            expression = f"{left} {sign} {right}"
        lines.append(f"    reveal_type({expression})")
        cases[len(lines)] = case
    path.write_text("\n".join(lines) + "\n")
    return cases


@pytest.mark.parametrize("checker", CHECKERS)
def test_each_checker_infers_what_each_overload_gives(checker, tmp_path):
    require_or_skip(checker)
    path = tmp_path / "arrays_inferred.py"
    cases = _module(path)
    found = reveal(checker, path, plain)
    wrong = []
    for line, case in cases.items():
        inferred = found.get(line) or "refused"
        agrees = (
            inferred.startswith("ndarray")
            if case.expected == DIMENSIONLESS
            else inferred == case.expected
        )
        if not agrees:
            wrong.append(f"{case}: {inferred}")
    assert not wrong, f"{len(wrong)} of {len(cases)}\n" + "\n".join(wrong[:20])
