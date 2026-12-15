"""A small generic container, to hold the container overload generator to account.

`Box[Q]` holds one linear quantity and forwards every operator to it, so what a box
operation returns at run time is what the same operation on the quantities returns.
Its source is written to a temporary module, the generator writes the overloads of its
operators into it, and a test compares what the type checkers infer for each of them
with what the operators do.
"""

from __future__ import annotations

import importlib.util
import sys
from typing import TYPE_CHECKING

from tests.support.generator import GENERATOR

if TYPE_CHECKING:
    from pathlib import Path
    from types import ModuleType

MODULE = "box_fixture"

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
from typing import Generic
from typing import Literal
from typing import Self
from typing import overload

from kuchka.quantities.base import LinearQuantity
from kuchka.quantities.base.linear import _LinearT

if TYPE_CHECKING:
    from fractions import Fraction

    from kuchka.numeric import Numeric


def _lift(result: object) -> Box[Any]:
    if isinstance(result, LinearQuantity):
        return Box(result)
    raise TypeError("a dimensionless result has no box")


class Box(Generic[_LinearT]):
    __slots__ = ("value",)

    def __init__(self, value: _LinearT) -> None:
        self.value = value

    def __add__(self, other: Self) -> Self:
        return type(self)(self.value + other.value)

    def __mul__(self, other: Any) -> Any:
        return _lift(self.value * (other.value if isinstance(other, Box) else other))

    def __truediv__(self, other: Any) -> Any:
        return _lift(self.value / (other.value if isinstance(other, Box) else other))

    def __rmul__(self, other: Any) -> Any:
        return _lift(other * self.value)

    def __rtruediv__(self, other: Any) -> Any:
        return _lift(other / self.value)

    def __pow__(self, exponent: Any) -> Any:
        return _lift(self.value**exponent)

    def dot(self, other: Any) -> Any:
        return operator.mul(self.value, other.value)

    def cross(self, other: Any) -> Any:
        return _lift(self.value * other.value)
"""


def spec() -> object:
    """Return the specification of `Box`, declared for a handful of types."""
    return GENERATOR.Container(
        module=MODULE,
        name="Box",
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


def write(directory: Path, text: str = SOURCE) -> Path:
    """Write the module of `Box` into `directory`, which then imports it."""
    path = directory / f"{MODULE}.py"
    path.write_text(text, encoding="utf-8")
    if str(directory) not in sys.path:
        sys.path.insert(0, str(directory))
    sys.modules.pop(MODULE, None)
    return path


def load(path: Path) -> ModuleType:
    """Import the module at `path` under the name of the fixture."""
    found = importlib.util.spec_from_file_location(MODULE, path)
    assert found is not None
    assert found.loader is not None
    module = importlib.util.module_from_spec(found)
    sys.modules[MODULE] = module
    found.loader.exec_module(module)
    return module
