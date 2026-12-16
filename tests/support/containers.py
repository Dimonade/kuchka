"""A small generic container, to hold the container overload generator to account.

`Box[Q]` holds one linear quantity and forwards every operator to it, so what a box
operation returns at run time is what the same operation on the quantities returns.
The generator writes the operators of the box into a module of their own, which the box
derives from, and a test compares what the type checkers infer for each of them with
what the operators do.
"""

from __future__ import annotations

import importlib
import sys
from typing import TYPE_CHECKING

from tests.support.generator import GENERATOR

if TYPE_CHECKING:
    from pathlib import Path
    from types import ModuleType

MODULE = "box_fixture"
OPERATORS_MODULE = "box_operators"

KINDS = (
    "Current",
    "Energy",
    "Force",
    "Frequency",
    "Length",
    "Power",
    "Proportion",
    "Resistance",
    "Time",
    "Velocity",
    "Voltage",
)
OPERANDS = ("Current", "Length", "Proportion", "Time", "Voltage")

SOURCE = """\
from __future__ import annotations

import operator
from typing import TYPE_CHECKING
from typing import Any
from typing import Self

from box_operators import _BoxOperators

from kuchka.quantities.base import LinearQuantity
from kuchka.quantities.base.linear import _LinearT

if TYPE_CHECKING:
    from collections.abc import Callable

OPERATORS: dict[str, Callable[[Any, Any], Any]] = {
    "__mul__": operator.mul,
    "__truediv__": operator.truediv,
    "__rmul__": operator.mul,
    "__rtruediv__": operator.truediv,
    "__pow__": operator.pow,
}


def _lift(result: object) -> Box[Any]:
    if isinstance(result, LinearQuantity):
        return Box(result)
    raise TypeError("a dimensionless result has no box")


class Box(_BoxOperators[_LinearT]):
    __slots__ = ("value",)

    def __init__(self, value: _LinearT) -> None:
        self.value = value

    def __add__(self, other: Self) -> Self:
        return type(self)(self.value + other.value)

    def _operate(self, method: str, other: object) -> Any:
        operand: Any = other.value if isinstance(other, Box) else other
        if method == "dot":
            return operator.mul(self.value, operand)
        if method == "cross":
            return _lift(operator.mul(self.value, operand))
        if method in {"__rmul__", "__rtruediv__"}:
            return _lift(OPERATORS[method](operand, self.value))
        return _lift(OPERATORS[method](self.value, operand))
"""


def spec() -> object:
    """Return the specification of `Box`, declared for a handful of types."""
    return GENERATOR.Container(
        module=MODULE,
        name="Box",
        operators=OPERATORS_MODULE,
        kinds=KINDS,
        operands=OPERANDS,
        with_containers=True,
        with_quantities=True,
        with_numbers=True,
        powers=True,
        dot=True,
        tables=(
            GENERATOR.Table(
                "cross",
                (("Force", "Velocity", "Power"), ("Voltage", "Current", "Power")),
            ),
        ),
    )


def build(
    directory: Path, declared: object | None = None
) -> tuple[Path, Path, ModuleType]:
    """Write the mixin and the box into `directory`, and import the box.

    `declared` is the specification to write, `spec()` unless a caller names another.
    Return the path of each module and the module of the box.
    """
    changed = GENERATOR.generate([declared or spec()], root=directory)
    (operators,) = changed
    operators.write_text(changed[operators], encoding="utf-8")
    path = directory / f"{MODULE}.py"
    path.write_text(SOURCE, encoding="utf-8")
    if str(directory) not in sys.path:
        sys.path.insert(0, str(directory))
    for name in (MODULE, OPERATORS_MODULE):
        sys.modules.pop(name, None)
    return operators, path, importlib.import_module(MODULE)
