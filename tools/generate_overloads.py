"""Generate the `@overload` declarations of `*` and `/` on every linear quantity type.

A type checker cannot infer "Voltage times Current is Power" from dimension algebra, so
each linear quantity type declares the result of `*` and `/` for every operand type as
an overload.
The runtime already knows each of those results: it is the registry (the dimension of
every kind, which kinds are principal or contested, and the declared rules).
This tool reads the results back by running the operators on one value of each pair of
types, so the declarations are never typed by hand and cannot disagree with the
runtime.

Each declaration list sits between `# BEGIN GENERATED <method>` and `# END GENERATED`
in its class, and the `TYPE_CHECKING` imports of the quantity types a module names are
recomputed from the names the module uses.
Everything else in a module, including the implementation each list is followed by, is
hand-written.

The same tool writes the operators of the generic containers of linear quantities (a
vector, an array) declared in `CONTAINERS`, each into a module of its own that holds a
mixin class, with the quantity type in the type of `self`:

    def __mul__(self: _ArrayOperators[Voltage], other: Array[Current])
    -> Array[Power]: ...

The container derives from the mixin and writes one method, `_operate`, which every
operator calls, so the hand-written code stays small and under `mypy --strict`.
mypy compares the overloads of a method pairwise and the time grows with their
square, so the project's own mypy run leaves the generated module out and ty and
pyright, which are fast on it, check it (see `docs/concepts/tooling_guarantees.md`).
`Uncertain` takes its operators from such a module too, `kuchka._uncertain_operators`.

    uv run python tools/generate_overloads.py          # rewrite the modules
    uv run python tools/generate_overloads.py --check  # exit 1 if one is out of date
"""

from __future__ import annotations

import argparse
import ast
import inspect
import operator
import subprocess
import sys
from dataclasses import dataclass
from fractions import Fraction
from pathlib import Path
from typing import TYPE_CHECKING
from typing import Any

if TYPE_CHECKING:
    from collections.abc import Callable
    from collections.abc import Sequence

    from kuchka.quantities.base import ScalarQuantity

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "src"
sys.path.insert(0, str(ROOT / "src"))

from kuchka import quantities
from kuchka.errors import MeasurementError
from kuchka.quantities.base import LinearQuantity
from kuchka.quantities.base.storage import ScalarQuantity
from kuchka.vectors import _kinds as _vector_kinds

BEGIN = "# BEGIN GENERATED"
END = "# END GENERATED"
INDENT = "    "
FALLBACK = "other: LinearQuantity | Numeric) -> LinearQuantity | Fraction"
OPERATIONS: dict[str, Callable[[LinearQuantity, LinearQuantity], object]] = {
    "__mul__": operator.mul,
    "__truediv__": operator.truediv,
}
RECIPROCAL = "__rtruediv__"
RECIPROCAL_OF = "__truediv__"
"""The operator whose left operand is a quantity or a number, and whose right is a
container: a division by a container, which is the reciprocal of its elements."""
POWER = "__pow__"
UNARY = frozenset({"norm_squared"})
"""The methods of a container that take no operand."""
POWERS = (2, 3, 4)
"""The exponents a power is declared for, the square, the cube, and the fourth power."""
PARAMETERS = {POWER: "exponent"}
"""The parameter name of a method whose operand is not `other`."""
FALLBACKS = {POWER: "exponent: int) -> LinearQuantity | Fraction"}
"""The fallback signature of a method whose operand is not a quantity or a number."""


def linear_types() -> list[type[LinearQuantity]]:
    """Return every concrete linear quantity type `kuchka.quantities` publishes."""
    found = []
    for name in quantities.__all__:
        cls = getattr(quantities, name)
        if (
            isinstance(cls, type)
            and issubclass(cls, LinearQuantity)
            and cls is not LinearQuantity
            and "dimension" in vars(cls)
        ):
            found.append(cls)
    return sorted(found, key=lambda cls: cls.__name__)


def quantity_types() -> list[type[ScalarQuantity]]:
    """Return every concrete quantity type that `kuchka.quantities` publishes."""
    found = []
    for name in quantities.__all__:
        cls = getattr(quantities, name)
        if (
            isinstance(cls, type)
            and issubclass(cls, ScalarQuantity)
            and "dimension" in vars(cls)
        ):
            found.append(cls)
    return sorted(found, key=lambda cls: cls.__name__)


def sample(cls: type[LinearQuantity], magnitude: int) -> LinearQuantity:
    """Return `magnitude` of the canonical unit of `cls`."""
    return cls._make(Fraction(magnitude), cls.canonical_unit)


def combined(
    operation: Callable[[LinearQuantity, LinearQuantity], object],
    left: type[LinearQuantity],
    right: type[LinearQuantity],
) -> str | None:
    """Return the type `left <operation> right` is, or `None` if the runtime refuses."""
    twelve, three = (
        sample(left, 12),
        sample(right, 3),
    )  # outside the try: they must build
    try:
        result = operation(twelve, three)
    except (MeasurementError, TypeError):
        return None
    return type(result).__name__


def reciprocal_of(cls: type[LinearQuantity]) -> str | None:
    """Return the type a plain number divided by `cls` is, or `None` if it refuses."""
    three = sample(cls, 3)  # outside the try: it must build
    try:
        result = Fraction(12) / three
    except (MeasurementError, TypeError):
        return None
    return type(result).__name__


def power_of(cls: type[LinearQuantity], exponent: int) -> str | None:
    """Return the type `cls ** exponent` is, or `None` if the runtime refuses."""
    try:
        result = sample(cls, 3) ** exponent
    except (MeasurementError, TypeError):
        return None
    return type(result).__name__


def declarations(types: list[type[LinearQuantity]]) -> dict[str, dict[str, list[str]]]:
    """Return, per type name and method, the lines of its overloads in canonical order.

    A quantity operand comes before the plain number, which comes before the fallback,
    and quantity operands are sorted by name.
    No operand type is a subclass of another, so the order never changes what a type
    checker infers.
    A power is declared for each exponent of `POWERS` that has a result, and a type
    with none inherits the general power of `LinearQuantity`.
    """
    for first in types:
        for second in types:
            if first is not second and issubclass(first, second):
                msg = f"{first.__name__} is a subclass of {second.__name__}"
                raise SystemExit(f"overload order would matter: {msg}")
    out: dict[str, dict[str, list[str]]] = {}
    for left in types:
        methods: dict[str, list[str]] = {}
        for method, operation in OPERATIONS.items():
            pairs = []
            for right in types:
                name = combined(operation, left, right)
                if name is not None:
                    pairs.append((right.__name__, name))
            pairs.append(("Numeric", left.__name__))
            methods[method] = _overloads(method, pairs)
        reciprocal = reciprocal_of(left)
        if reciprocal is not None:
            methods[RECIPROCAL] = _overloads(RECIPROCAL, [("Numeric", reciprocal)])
        powers = [
            (f"Literal[{exponent}]", name)
            for exponent in POWERS
            if (name := power_of(left, exponent)) is not None
        ]
        if powers:
            methods[POWER] = _overloads(POWER, powers)
        out[left.__name__] = methods
    return out


MYPY_OVERLOAD_LIMIT = 50
"""The number of overloads from which mypy 2.5 reports `performance-limit`.

mypy compares the overloads of a method pairwise when it checks the module that defines
them, and from 2.5 it reports an error for a method with this many, and compares fewer
of them.
The report is a message about the checker and not about the code, so the first overload
of such a method in a quantity class carries an ignore for it, which also names
`unused-ignore` so that the releases before 2.5 do not report the comment.
mypy reports no errors for the operator modules of the containers, so their
declarations carry no ignore.
"""
LIMIT_IGNORE = "  # type: ignore[performance-limit, unused-ignore]"


def mark_limit(lines: list[str]) -> list[str]:
    """Return `lines`, with the ignore of the checker's limit on the first overload."""
    count = sum(1 for line in lines if line.strip() == "@overload")
    if count < MYPY_OVERLOAD_LIMIT:
        return lines
    return [lines[0] + LIMIT_IGNORE, *lines[1:]]


def _overloads(method: str, pairs: list[tuple[str, str]]) -> list[str]:
    parameter = PARAMETERS.get(method, "other")
    lines = []
    for operand, result in pairs:
        lines += [
            f"{INDENT}@overload",
            f"{INDENT}def {method}(self, {parameter}: {operand}) -> {result}: ...",
        ]
    fallback = FALLBACKS.get(method, FALLBACK)
    lines += [f"{INDENT}@overload", f"{INDENT}def {method}(self, {fallback}: ..."]
    return mark_limit(lines)


MAX_OVERLOADS = 16000
"""The most overloads the mixin of one container may declare.

The cost to a user is about a millisecond per overload on pyright and less on ty and
mypy, so this is a ceiling on what one feature adds to a type-checker run of code that
imports it, and the budget of the feature is what holds it lower.
The count grows with the registry, which is still growing, so the ceiling is a guard
against a container that multiplies its forms, set well above what any declares.
"""

REFLECTED = {"__mul__": "__rmul__", "__truediv__": "__rtruediv__"}
"""The method Python calls on the right operand for each operator."""

NUMBER_PRIORITY = 2
"""Number scaling and reciprocals come after the exact operand shapes."""


@dataclass(frozen=True)
class Table:
    """A method of a container whose pairs are written down, not read from the registry.

    A cross product is one: `Length` crossed with `Force` is a `Torque`, which the
    product of the two is not.
    """

    method: str
    entries: tuple[tuple[str, str, str], ...]
    """The `(left, right, result)` type names, each a quantity type."""
    wrapped: bool = True
    """Whether the result is a container of the result type, or the type itself."""


@dataclass(frozen=True)
class Container:
    """A generic container of linear quantities and the operators written for it.

    The container is `module.name`, a class generic over one quantity type, and it
    derives from the mixin the tool writes into the module `operators`.
    The container writes `_operate(method, other)`, which the mixin calls from every
    operator, so the signatures are generated and the behaviour is hand-written.
    Where a form below reads pairs from the registry, the result of each pair is what
    the operator returns at run time, so the declaration cannot disagree with it.
    """

    module: str
    name: str
    operators: str
    """The module the mixin is written into, such as `kuchka.numpy._array_operators`."""
    variable: str = "_LinearT"
    """The type variable the container is generic over, which is bound to the quantity
    types it holds."""
    variable_module: str = "kuchka.quantities.base.linear"
    """The module that defines `variable`."""
    kinds: tuple[str, ...] | None = None
    """The quantity types the container is declared for, or every linear type if
    `None`. A name may be any quantity type, of any shape."""
    operands: tuple[str, ...] | None = None
    """The quantity types of a plain quantity operand, or every linear type if
    `None`."""
    with_containers: bool = False
    """`container * container` and `container / container`, element by element."""
    with_quantities: bool = False
    """A container and a quantity, in either order, with `*` and `/`."""
    group_operands: bool = False
    """Combine exact operands with the same receiver and result in binary operators."""
    with_numbers: bool = True
    """A container and a plain number: `*` and `/`, and with `reciprocals` the
    `number / container` of a type that has a reciprocal."""
    scaled: tuple[str, ...] | None = None
    """The quantity types a plain number scales, each declared for its own type, or
    `None` for every type of the container, in one declaration that returns `Self`.
    A shape that is not scaled, such as a point on a scale, is left out of the list."""
    scale_operand: str = "Numeric"
    """What a plain number is written as in the declarations of scaling, such as
    `Numeric | Proportion` for a container that a `Proportion` also scales."""
    reciprocals: bool = True
    """Whether a division by the container is declared, `number / container` and
    `quantity / container`, which is the reciprocal of each element and has no meaning
    for a vector."""
    squares: bool = False
    """`norm_squared()`, the square of the norm for the types that have one."""
    constructor: str | None = None
    """The name of a type variable constrained to the quantity types the container can
    be made of, written into the module of the mixin for the container's `__init__`,
    so that a container of components of two types is a static error."""
    constructor_kinds: tuple[str, ...] | None = None
    """The quantity types of `constructor`, or every linear type if `None`."""
    powers: bool = False
    """`container ** 2`, `** 3` and `** 4`, for the types that have them."""
    dot: bool = False
    """`dot(container)`, the product of the two kinds, summed to a quantity."""
    tables: tuple[Table, ...] = ()
    """The methods whose pairs are listed."""
    dimensionless: str | None = None
    """What a container of a dimensionless result is written as, or `None` if the pair
    is not declared (and a type checker refuses it)."""
    operand_form: str = "{0}"
    """How a quantity operand named `{0}` is written, such as `Uncertain[{0}] | {0}`."""
    scalar_form: str = "{0}"
    """How a result that is one value of type `{0}` is written."""
    peer: str | None = None
    """A second container that `dot` and the listed methods take, such as the exact
    vector beside the vector with an uncertainty."""
    imports: tuple[str, ...] = ()
    """The import lines that the forms above need, such as one for `dimensionless`,
    written under `TYPE_CHECKING` in the module of the mixin."""


def _vector(name: str, cross: str, *, wrapped: bool) -> Container:
    """Return the specification of a vector of `name`, declared for its own kinds."""
    return Container(
        module="kuchka.vectors",
        name=name,
        operators=f"kuchka.vectors._{name.lower()}_operators",
        kinds=_vector_kinds.KINDS,
        with_quantities=True,
        scale_operand="Numeric | Proportion",
        reciprocals=False,
        squares=True,
        dot=True,
        tables=(Table(cross, _vector_kinds.CROSS_RULES, wrapped=wrapped),),
        constructor="_ComponentT",
    )


def _uncertain_vector(name: str, cross: str, *, wrapped: bool) -> Container:
    """Return the specification of `name` with an uncertainty on each component."""
    return Container(
        module="kuchka.uncertainty",
        name=f"Uncertain{name}",
        operators=f"kuchka.uncertainty._{name.lower()}_operators",
        kinds=_vector_kinds.KINDS,
        with_quantities=True,
        scale_operand="Numeric | Proportion",
        reciprocals=False,
        squares=True,
        dot=True,
        tables=(Table(cross, _vector_kinds.CROSS_RULES, wrapped=wrapped),),
        operand_form="Uncertain[{0}] | {0}",
        scalar_form="Uncertain[{0}]",
        peer=name,
        imports=(
            "from kuchka.uncertainty._scalar import Uncertain",
            f"from kuchka.vectors import {name}",
        ),
    )


CONTAINERS: tuple[Container, ...] = (
    Container(
        module="kuchka.numpy",
        name="QuantityArray",
        operators="kuchka.numpy._array_operators",
        with_containers=True,
        with_quantities=True,
        scale_operand="Numeric | Proportion",
        powers=True,
        dimensionless="NDArray[np.float64]",
        group_operands=True,
        imports=("import numpy as np", "from numpy.typing import NDArray"),
    ),
    Container(
        module="kuchka.numpy",
        name="Trace",
        operators="kuchka.numpy._trace_operators",
        with_containers=False,
        with_quantities=True,
        scale_operand="Numeric | Proportion",
        powers=True,
        # No `Trace` of plain numbers: a pair with such a result is not declared.
        dimensionless=None,
    ),
    Container(
        module="kuchka.numpy.uncertain_array",
        name="UncertainArray",
        operators="kuchka.numpy._uncertain_array_operators",
        with_containers=True,
        with_quantities=True,
        scale_operand="Numeric | Proportion",
        powers=True,
        operand_form="Uncertain[{0}] | {0}",
        group_operands=True,
        peer="QuantityArray",
        imports=(
            "from kuchka.numpy import QuantityArray",
            "from kuchka.uncertainty import Uncertain",
        ),
    ),
    _vector("Vector2", "cross_z", wrapped=False),
    _vector("Vector3", "cross", wrapped=True),
    _uncertain_vector("Vector2", "cross_z", wrapped=False),
    _uncertain_vector("Vector3", "cross", wrapped=True),
)
"""The containers this tool writes operators for, each added with the container."""


def mixin_name(spec: Container) -> str:
    """Return the name of the mixin class of `spec`."""
    return f"_{spec.name}Operators"


def _named(
    spec: Container,
    what: str,
    names: tuple[str, ...] | None,
    types: list[type[ScalarQuantity]],
) -> list[type[ScalarQuantity]]:
    """Return the types of `names`, or the linear types if `names` is `None`."""
    if names is None:
        return [cls for cls in types if issubclass(cls, LinearQuantity)]
    by_name = {cls.__name__: cls for cls in types}
    unknown = [name for name in names if name not in by_name]
    if unknown:
        msg = f"{spec.name}.{what} names {unknown}, which are no quantity types"
        raise SystemExit(msg)
    return [by_name[name] for name in sorted(set(names))]


class _Declarer:
    """The overloads of every method of one container, in canonical order."""

    def __init__(self, spec: Container, types: list[type[ScalarQuantity]]) -> None:
        self.spec = spec
        self.known = {cls.__name__ for cls in types}
        self.kinds = _named(spec, "kinds", spec.kinds, types)
        self.operands = _named(spec, "operands", spec.operands, types)
        self.types = types
        self.entries: dict[
            str, list[tuple[tuple[int, str, str], str | None, str | None, str]]
        ] = {}

    def add(
        self,
        method: str,
        key: tuple[int, str, str],
        signature: tuple[str | None, str | None],
        result: str | None,
    ) -> None:
        """Add `method(self: Container[kind], other: operand) -> result`.

        A method with no operand, such as `norm_squared`, passes `None` for it.

        The key sorts the overloads: container operands (0) come before quantity
        operands (1) and plain numbers (2), then by the names of the types.
        A pair with no result is not declared, so a type checker refuses it.
        """
        if result is None:
            return
        kind, operand = signature
        self.entries.setdefault(method, []).append((key, kind, operand, result))

    def signature(
        self, method: str, kind: str | None, operand: str | None, result: str
    ) -> list[str]:
        """Render a single overload."""
        mixin = mixin_name(self.spec)
        first = "self" if kind is None else f"self: {mixin}[{kind}]"
        parameter = PARAMETERS.get(method, "other")
        taking = "" if operand is None else f", {parameter}: {operand}"
        return [
            f"{INDENT}@overload",
            f"{INDENT}def {method}({first}{taking}) -> {result}: ...",
        ]

    def container_of(self, result: str | None) -> str | None:
        """Return the container of the type `result`, or what a dimensionless one is."""
        if result is None:
            return None
        if result == "Fraction":
            return self.spec.dimensionless
        if result not in self.known:
            msg = f"{self.spec.name}: {result} is no quantity type"
            raise SystemExit(msg)
        return f"{self.spec.name}[{result}]"

    def scalar_of(self, result: str | None) -> str | None:
        """Return how one value of the type `result` is written."""
        if result is None:
            return None
        return self.spec.scalar_form.format(result)

    def peer_of(self, kind: str) -> str:
        """Return the operand of a method that takes a container of `kind`."""
        own = f"{self.spec.name}[{kind}]"
        return own if self.spec.peer is None else f"{own} | {self.spec.peer}[{kind}]"

    def operators(self) -> None:
        """Declare `*` and `/` between containers and with quantities, both ways."""
        for method, operation in OPERATIONS.items():
            for left in self.kinds:
                if self.spec.with_containers:
                    for right in self.kinds:
                        self.add(
                            method,
                            (0, left.__name__, right.__name__),
                            (left.__name__, self.peer_of(right.__name__)),
                            self.container_of(combined(operation, left, right)),
                        )
                        if self.spec.peer is None:
                            continue
                        # `peer <operation> container`: the exact one on the left.
                        self.add(
                            REFLECTED[method],
                            (0, left.__name__, right.__name__),
                            (left.__name__, f"{self.spec.peer}[{right.__name__}]"),
                            self.container_of(combined(operation, right, left)),
                        )
                if not self.spec.with_quantities:
                    continue
                for other in self.operands:
                    self.add(
                        method,
                        (1, left.__name__, other.__name__),
                        (left.__name__, self.spec.operand_form.format(other.__name__)),
                        self.container_of(combined(operation, left, other)),
                    )
                    # `other <operation> container`: the quantity is the left operand.
                    if method == RECIPROCAL_OF and not self.spec.reciprocals:
                        continue
                    self.add(
                        REFLECTED[method],
                        (1, left.__name__, other.__name__),
                        (left.__name__, self.spec.operand_form.format(other.__name__)),
                        self.container_of(combined(operation, other, left)),
                    )

    def numbers(self) -> None:
        """Declare a container with a plain number: scaling and the reciprocal."""
        if self.spec.scaled is None:
            for method in (*OPERATIONS, "__rmul__"):
                self.add(
                    method,
                    (NUMBER_PRIORITY, "", ""),
                    (None, self.spec.scale_operand),
                    "Self",
                )
        else:
            for kind in _named(self.spec, "scaled", self.spec.scaled, self.types):
                for method in (*OPERATIONS, "__rmul__"):
                    self.add(
                        method,
                        (NUMBER_PRIORITY, kind.__name__, ""),
                        (kind.__name__, self.spec.scale_operand),
                        self.container_of(kind.__name__),
                    )
        if not self.spec.reciprocals:
            return
        for kind in self.kinds:
            self.add(
                RECIPROCAL,
                (NUMBER_PRIORITY, kind.__name__, ""),
                (kind.__name__, "Numeric"),
                self.container_of(reciprocal_of(kind)),
            )

    def squares(self) -> None:
        """Declare `norm_squared`: the square of the type, as a quantity."""
        for kind in self.kinds:
            self.add(
                "norm_squared",
                (0, kind.__name__, ""),
                (kind.__name__, None),
                self.scalar_of(power_of(kind, 2)),
            )

    def powers(self) -> None:
        """Declare the powers a type has a result for."""
        for kind in self.kinds:
            for exponent in POWERS:
                self.add(
                    POWER,
                    (0, kind.__name__, str(exponent)),
                    (kind.__name__, f"Literal[{exponent}]"),
                    self.container_of(power_of(kind, exponent)),
                )

    def dot(self) -> None:
        """Declare `dot`: the product of the two kinds, as a quantity."""
        for left in self.kinds:
            for right in self.kinds:
                self.add(
                    "dot",
                    (0, left.__name__, right.__name__),
                    (left.__name__, self.peer_of(right.__name__)),
                    self.scalar_of(combined(operator.mul, left, right)),
                )

    def table(self, table: Table) -> None:
        """Declare the listed pairs of a method."""
        for left, right, result in table.entries:
            _named(self.spec, table.method, (left, right), self.types)
            self.add(
                table.method,
                (0, left, right),
                (left, self.peer_of(right)),
                f"{self.spec.name}[{result}]"
                if table.wrapped
                else self.scalar_of(result),
            )

    def signatures(self, method: str) -> list[tuple[str | None, str | None, str]]:
        """Keep first occurrence order, merging only exact binary operand shapes."""
        groups: dict[tuple[str | None, str], int] = {}
        ordered: list[tuple[str | None, str | None, str]] = []
        is_binary = method in OPERATIONS or method in REFLECTED.values()
        for key, kind, operand, result in sorted(
            self.entries[method], key=lambda entry: entry[0]
        ):
            if (
                self.spec.group_operands
                and is_binary
                and key[0] < NUMBER_PRIORITY
                and operand is not None
            ):
                group = (kind, result)
                if (index := groups.get(group)) is not None:
                    prior = ordered[index][1]
                    ordered[index] = (kind, f"{prior} | {operand}", result)
                    continue
                groups[group] = len(ordered)
            ordered.append((kind, operand, result))
        return ordered

    def lines(self) -> dict[str, list[str]]:
        """Return the lines of every method, refusing a container over the ceiling."""
        total = sum(len(entries) for entries in self.entries.values())
        if total > MAX_OVERLOADS:
            msg = (
                f"{self.spec.name} would declare {total} overloads, more than the"
                f" {MAX_OVERLOADS} that one container may: narrow `kinds` or `operands`"
            )
            raise SystemExit(msg)
        return {
            method: [
                line
                for kind, operand, result in self.signatures(method)
                for line in self.signature(method, kind, operand, result)
            ]
            for method in self.entries
        }


def container_declarations(
    spec: Container, types: list[type[ScalarQuantity]]
) -> dict[str, list[str]]:
    """Return, per method, the lines of the overloads `spec` declares for it.

    The overloads of a method are in canonical order: the container operands, then the
    quantity operands, then the plain number, each sorted by the names of the types.
    No operand type is a subclass of another, so the order never changes what a type
    checker infers.
    """
    declarer = _Declarer(spec, types)
    declarer.operators()
    if spec.with_numbers:
        declarer.numbers()
    if spec.powers:
        declarer.powers()
    if spec.squares:
        declarer.squares()
    if spec.dot:
        declarer.dot()
    for table in spec.tables:
        declarer.table(table)
    return declarer.lines()


OPERATORS_MODULE = '''\
"""The operators of `{name}`, with the type of what each returns.

Written by `tools/generate_overloads.py` from the registry, which is what the
operators return at run time: edit the specification of the container, not this module.
`{name}` derives from `{mixin}`
and implements `_operate`, which each operator calls.
"""
# ruff: noqa: {ignored}

from __future__ import annotations

from typing import TYPE_CHECKING
from typing import Any
from typing import Generic
from typing import Literal
from typing import Self
from typing import TypeVar
from typing import overload

from {variable_module} import {variable}

if TYPE_CHECKING:
    from fractions import Fraction
{imports}
    from {module} import {name}
    from kuchka.numeric import Numeric
{constructor}

class {mixin}(Generic[{variable}]):
    """The operators of `{name}`, implemented by its `_operate`."""

    __slots__ = ()

    def _operate(self, method: str, other: object) -> Any:
        """Return what the operator `method` gives with `other`."""
        raise NotImplementedError

{body}
'''


def render_operators(spec: Container, types: list[type[ScalarQuantity]]) -> str:
    """Return the text of the module that holds the mixin of `spec`."""
    declared = container_declarations(spec, types)
    body: list[str] = []
    for method in sorted(declared):
        parameter = PARAMETERS.get(method, "other")
        unary = method in UNARY
        taking = "" if unary else f", {parameter}: Any"
        passed = "None" if unary else parameter
        body += declared[method]
        body += [
            f"{INDENT}def {method}(self{taking}) -> Any:",
            f'{INDENT}{INDENT}return self._operate("{method}", {passed})',
            "",
        ]
    constructor = ""
    if spec.constructor is not None:
        kinds = _named(spec, "constructor_kinds", spec.constructor_kinds, types)
        names = ", ".join(cls.__name__ for cls in kinds)
        constructor = (
            f'    {spec.constructor} = TypeVar("{spec.constructor}", {names})\n'
        )
    return OPERATORS_MODULE.format(
        name=spec.name,
        mixin=mixin_name(spec),
        module=spec.module,
        variable=spec.variable,
        variable_module=spec.variable_module,
        constructor=constructor,
        # PYI018 is for the type variable of a constructor, which only some have.
        ignored="ANN401" if spec.constructor is None else "ANN401, PYI018",
        imports="".join(f"    {line}\n" for line in spec.imports),
        body="\n".join(body),
    )


def _is_overload(node: ast.stmt, method: str) -> bool:
    return (
        isinstance(node, ast.FunctionDef)
        and node.name == method
        and any(
            isinstance(d, ast.Name) and d.id == "overload" for d in node.decorator_list
        )
    )


def _standard_implementation(method: str) -> list[str]:
    parameter = PARAMETERS.get(method, "other")
    return [
        f"{INDENT}@override",
        f"{INDENT}def {method}(self, {FALLBACKS.get(method, FALLBACK)}:",
        f"{INDENT * 2}return super().{method}({parameter})",
    ]


def _region(method: str, overloads: list[str]) -> list[str]:
    return [f"{INDENT}{BEGIN} {method}", *overloads, f"{INDENT}{END}"]


def place(
    lines: list[str],
    cls_name: str,
    method: str,
    overloads: list[str],
) -> list[str]:
    """Return `lines` with the overloads of `method` in `cls_name` written out."""
    tree = ast.parse("\n".join(lines))
    node = next(
        n for n in tree.body if isinstance(n, ast.ClassDef) and n.name == cls_name
    )
    region = _region(method, overloads)
    start_marker = f"{INDENT}{BEGIN} {method}"
    inside = range(node.lineno - 1, node.end_lineno)
    begin = next((i for i in inside if lines[i].rstrip() == start_marker), None)
    if begin is not None:
        end = next(i for i in range(begin, node.end_lineno) if lines[i].strip() == END)
        return [*lines[:begin], *region, *lines[end + 1 :]]
    positions = [i for i, n in enumerate(node.body) if _is_overload(n, method)]
    if positions:
        if positions != list(range(positions[0], positions[-1] + 1)):
            raise SystemExit(f"{cls_name}.{method}: the overloads are not contiguous")
        first = node.body[positions[0]]
        first_line = min([first.lineno, *(d.lineno for d in first.decorator_list)])
        last = node.body[positions[-1]]
        return [*lines[: first_line - 1], *region, *lines[last.end_lineno :]]
    addition = ["", *region, "", *_standard_implementation(method)]
    return [*lines[: node.end_lineno], *addition, *lines[node.end_lineno :]]


def _quantity_imports(tree: ast.Module) -> list[ast.ImportFrom]:
    """Return the `TYPE_CHECKING` imports of quantity types, which this tool owns."""
    found = []
    for node in tree.body:
        if isinstance(node, ast.If) and "TYPE_CHECKING" in ast.unparse(node.test):
            found += [
                n
                for n in node.body
                if isinstance(n, ast.ImportFrom)
                and n.module is not None
                and n.module.startswith("kuchka.quantities.")
                and not n.module.startswith("kuchka.quantities.base")
            ]
    return found


def _needed_type_imports(tree: ast.Module, homes: dict[str, str]) -> dict[str, str]:
    """Return the quantity types a module names without defining or importing them."""
    bound = {n.name for n in tree.body if isinstance(n, ast.ClassDef)}
    for node in tree.body:
        if isinstance(node, ast.ImportFrom):
            bound.update(alias.asname or alias.name for alias in node.names)
    used = {n.id for n in ast.walk(tree) if isinstance(n, ast.Name)}
    used |= {
        arg.value
        for call in ast.walk(tree)
        if isinstance(call, ast.Call)
        and isinstance(call.func, ast.Name)
        and call.func.id == "TypeVar"
        for arg in call.args[1:]
        if isinstance(arg, ast.Constant) and isinstance(arg.value, str)
    }
    return {name: homes[name] for name in sorted(used & homes.keys() - bound)}


def fix_imports(text: str, homes: dict[str, str]) -> str:
    """Return `text` with the quantity imports under `TYPE_CHECKING` recomputed."""
    tree = ast.parse(text)
    lines = text.splitlines()
    owned = _quantity_imports(tree)
    block = next(
        (
            n
            for n in tree.body
            if isinstance(n, ast.If) and "TYPE_CHECKING" in ast.unparse(n.test)
        ),
        None,
    )
    if block is None:
        msg = "a module with generated overloads needs an `if TYPE_CHECKING:` block"
        raise SystemExit(msg)
    wanted = _needed_type_imports(tree, homes)
    drop = {i for n in owned for i in range(n.lineno - 1, n.end_lineno or n.lineno)}
    anchor = block.body[0].lineno - 1
    new = [f"{INDENT}from {module} import {name}" for name, module in wanted.items()]
    out = []
    for index, line in enumerate(lines):
        if index == anchor:
            out += new
        if index not in drop:
            out.append(line)
        if line == FUTURE and _needs_literal(tree):
            out.append(LITERAL)
    return "\n".join(out) + "\n"


FUTURE = "from __future__ import annotations"
LITERAL = "from typing import Literal"


def _needs_literal(tree: ast.Module) -> bool:
    """Return whether a module names `Literal` without importing it."""
    used = any(isinstance(n, ast.Name) and n.id == "Literal" for n in ast.walk(tree))
    imported = any(
        isinstance(n, ast.ImportFrom)
        and n.module == "typing"
        and any(alias.name == "Literal" for alias in n.names)
        for n in tree.body
    )
    return used and not imported


def tidy(text: str, path: Path) -> str:
    """Return `text` with its imports sorted and pruned, formatted like the project."""
    for command in (
        ["check", "--fix-only", "--exit-zero", "--select", "I001,F401"],
        ["format"],
    ):
        text = subprocess.run(  # noqa: S603
            [
                sys.executable,
                "-m",
                "ruff",
                *command,
                "--stdin-filename",
                str(path),
                "-",
            ],
            input=text,
            capture_output=True,
            text=True,
            encoding="utf-8",
            check=True,
            cwd=ROOT,
        ).stdout
    return text


UNCERTAINTY = ROOT / "src" / "kuchka" / "uncertainty" / "_types.py"
UNCERTAINTY_REGION = f"{BEGIN} uncertainty types"
UNCERTAINTY_OPERATORS = "kuchka._uncertain_operators"
"""The generated module that holds the operators of `Uncertain`."""

UNCERTAINTY_MODULE = '''\
"""The operators of `Uncertain`, with the type of what each returns.

Written by `tools/generate_overloads.py` from the registry: edit the generator, not
this module.
`Uncertain` derives from `_UncertainOperators` and implements `_operate`, which each
operator calls.
"""
# ruff: noqa: ANN401
# A literal exponent has its own result beside the fallback for any `int`.
# pyright: reportOverlappingOverload=false

from __future__ import annotations

from typing import TYPE_CHECKING
from typing import Any
from typing import Generic
from typing import Literal
from typing import TypeVar
from typing import overload

if TYPE_CHECKING:
    from kuchka.numeric import Numeric
    from kuchka.quantities.base import LinearQuantity
    from kuchka.quantities.base import ScalarQuantity
    from kuchka.uncertainty import Uncertain

_Q = TypeVar("_Q", bound="ScalarQuantity[Any]")


class _UncertainOperators(Generic[_Q]):
    """The operators of `Uncertain`, implemented by its `_operate`."""

    __slots__ = ()

    def _operate(self, method: str, other: object) -> Any:
        """Return what the operator `method` gives with `other`."""
        raise NotImplementedError

{body}
'''
UNCERTAINTY_METHODS: dict[str, Callable[[object], object]] = {
    "__neg__": operator.neg,
}


def uncertainty_types() -> list[type[ScalarQuantity[Any]]]:
    """Return every concrete quantity type that is its own uncertainty type."""
    found = []
    for name in quantities.__all__:
        cls = getattr(quantities, name)
        if (
            isinstance(cls, type)
            and issubclass(cls, quantities.ScalarQuantity)
            and "dimension" in vars(cls)
            and cls._uncertainty_type() is cls
        ):
            found.append(cls)
    types = sorted(found, key=lambda cls: cls.__name__)
    for first in types:
        for second in types:
            if first is not second and issubclass(first, second):
                msg = f"{first.__name__} is a subclass of {second.__name__}"
                raise SystemExit(f"constraints would overlap: {msg}")
    return types


def uncertainty_region(types: list[type[ScalarQuantity[Any]]]) -> list[str]:
    """Return the lines of the type variable constrained to `types`."""
    own = ", ".join(f'"{cls.__name__}"' for cls in types)
    return [
        UNCERTAINTY_REGION,
        f'_S = TypeVar("_S", {own})',
        '"""A quantity type that is its own uncertainty type: all but the points."""',
        END,
    ]


def _raw_overload_line(
    method: str, receiver_type: str, parameter: str, result: str
) -> list[str]:
    suffix = f", {parameter}" if parameter else ""
    signature = f"def {method}(self: {receiver_type}{suffix}) -> Uncertain[{result}]:"
    return [f"{INDENT}@overload", f"{INDENT}{signature} ..."]


def _overload_line(
    method: str, receiver: str, parameter: str, result: str
) -> list[str]:
    receiver_type = f"_UncertainOperators[{receiver}]"
    return _raw_overload_line(method, receiver_type, parameter, result)


def uncertainty_operation_types(
    types: list[type[ScalarQuantity[Any]]],
    operation: Callable[[object], object],
) -> list[type[ScalarQuantity[Any]]]:
    """Return the types whose quantity accepts `operation`."""
    accepted = []
    for cls in types:
        value = cls._make(Fraction(5), cls.canonical_unit)
        try:
            result = operation(value)
        except (MeasurementError, TypeError):
            continue
        if type(result) is cls:
            accepted.append(cls)
    return accepted


def non_linear_self_quotients(
    types: list[type[ScalarQuantity[Any]]],
) -> list[tuple[str, str]]:
    """Return `(type_name, result_name)` for non-linear types supporting `q / q`."""
    pairs = []
    for cls in types:
        if issubclass(cls, LinearQuantity):
            continue
        value: Any = cls._make(Fraction(6), cls.canonical_unit)
        try:
            result = value / value
        except (MeasurementError, TypeError):
            continue
        if isinstance(result, quantities.ScalarQuantity):
            pairs.append((cls.__name__, type(result).__name__))
    return pairs


def _uncertainty_point_overloads(method: str) -> list[str]:
    """Return the overloads of `+` and `-` that involve a point on a scale."""
    points = [
        (cls.__name__, cls._uncertainty_type().__name__)
        for cls in quantity_types()
        if cls._uncertainty_type() is not cls
    ]
    reflected = method.startswith("__r")
    subtracting = method.endswith("sub__")
    triples: list[tuple[str, str, str]] = []
    for point, delta in points:
        if not subtracting:
            triples.append((point, delta, point))
        elif not reflected:
            triples += [(point, delta, point), (point, point, delta)]
        else:
            triples += [(delta, point, point), (point, point, delta)]
    if not subtracting:
        triples += [(delta, point, point) for point, delta in points]
    lines: list[str] = []
    for receiver, operand, result in triples:
        parameter = f"other: {operand}"
        if not reflected:
            parameter = f"other: Uncertain[{operand}] | {operand}"
        lines += _overload_line(method, receiver, parameter, result)
    return lines


def _uncertainty_additive_region(
    method: str,
    types: list[type[ScalarQuantity[Any]]],
    *,
    reflected: bool,
) -> list[str]:
    lines: list[str] = []
    for cls in (*types, LinearQuantity):
        name = cls.__name__
        operand = (
            f"other: {name}" if reflected else f"other: Uncertain[{name}] | {name}"
        )
        lines += _overload_line(method, name, operand, name)
    return lines + _uncertainty_point_overloads(method)


def _uncertainty_neg_region(types: list[type[ScalarQuantity[Any]]]) -> list[str]:
    lines: list[str] = []
    for cls in types:
        lines += _overload_line("__neg__", cls.__name__, "", cls.__name__)
    lines += _overload_line("__neg__", "LinearQuantity", "", "LinearQuantity")
    return lines


def uncertainty_pairs(
    types: list[type[ScalarQuantity[Any]]], operation: Callable[[Any, Any], object]
) -> dict[tuple[str, str], str]:
    """Return the result of `left <operation> right` for each pair that has one.

    A pair whose result is a plain number has none: there is no `Uncertain` of it.
    """
    found = {}
    for left in types:
        for right in types:
            x: Any = left._make(Fraction(12), left.canonical_unit)
            y: Any = right._make(Fraction(3), right.canonical_unit)
            try:
                result = operation(x, y)
            except (MeasurementError, TypeError):
                continue
            if isinstance(result, ScalarQuantity):
                found[left.__name__, right.__name__] = type(result).__name__
    return found


def _either(name: str) -> str:
    return f"other: Uncertain[{name}] | {name}"


def _uncertainty_products(
    method: str,
    pairs: dict[tuple[str, str], str],
    scalable: list[type[ScalarQuantity[Any]]],
) -> list[str]:
    """Return the overloads of `*` or `/` with the `Uncertain` on the left."""
    lines: list[str] = []
    for (left, right), result in pairs.items():
        lines += _overload_line(method, left, _either(right), result)
    for cls in scalable:
        name = cls.__name__
        lines += _overload_line(method, name, "other: Numeric", name)
    # code that is generic over the quantity type knows only that it is linear
    return lines + _overload_line(
        method,
        "LinearQuantity",
        "other: Uncertain[Any] | LinearQuantity | Numeric",
        "LinearQuantity",
    )


def _uncertainty_reflected_quotients(
    quotients: dict[tuple[str, str], str], linear: list[type[LinearQuantity]]
) -> list[str]:
    """Return the overloads of `left / Uncertain`, with `left` exact or a number."""
    lines: list[str] = []
    for (left, right), result in quotients.items():
        lines += _overload_line("__rtruediv__", right, f"other: {left}", result)
    for cls in linear:
        if (reciprocal := reciprocal_of(cls)) is not None:
            lines += _overload_line(
                "__rtruediv__", cls.__name__, "other: Numeric", reciprocal
            )
    return lines + _overload_line(
        "__rtruediv__",
        "LinearQuantity",
        "other: LinearQuantity | Numeric",
        "LinearQuantity",
    )


def _uncertainty_powers(linear: list[type[LinearQuantity]]) -> list[str]:
    """Return the overloads of `**`: the exact literals, then any `int`."""
    lines: list[str] = []
    for cls in linear:
        name = cls.__name__
        literals = {0: "Proportion", 1: name}
        if (reciprocal := reciprocal_of(cls)) is not None:
            literals[-1] = reciprocal
        for exponent in POWERS:
            if (powered := power_of(cls, exponent)) is not None:
                literals[exponent] = powered
        if power_of(cls, 5) == name:
            lines += _overload_line("__pow__", name, "exponent: int", name)
            continue
        for exponent, result in sorted(literals.items()):
            literal = f"exponent: Literal[{exponent}]"
            lines += _overload_line("__pow__", name, literal, result)
        lines += _overload_line("__pow__", name, "exponent: int", "LinearQuantity")
    return lines + _overload_line(
        "__pow__", "LinearQuantity", "exponent: int", "LinearQuantity"
    )


def uncertainty_regions(
    types: list[type[ScalarQuantity[Any]]],
    linear: list[type[LinearQuantity]],
) -> dict[str, list[str]]:
    """Return the overloads of every operator of `Uncertain`."""
    negated = uncertainty_operation_types(types, UNCERTAINTY_METHODS["__neg__"])
    products = uncertainty_pairs(types, operator.mul)
    quotients = uncertainty_pairs(types, operator.truediv)
    scalable = uncertainty_operation_types(types, lambda value: operator.mul(value, 2))
    return {
        "__add__": _uncertainty_additive_region("__add__", types, reflected=False),
        "__radd__": _uncertainty_additive_region("__radd__", types, reflected=True),
        "__sub__": _uncertainty_additive_region("__sub__", types, reflected=False),
        "__rsub__": _uncertainty_additive_region("__rsub__", types, reflected=True),
        "__neg__": _uncertainty_neg_region(negated),
        "__mul__": _uncertainty_products("__mul__", products, scalable),
        "__truediv__": _uncertainty_products("__truediv__", quotients, scalable),
        "__rtruediv__": _uncertainty_reflected_quotients(quotients, linear),
        "__pow__": _uncertainty_powers(linear),
    }


def render_uncertainty_operators(
    types: list[type[ScalarQuantity[Any]]], linear: list[type[LinearQuantity]]
) -> str:
    """Return the text of the module that holds the operators of `Uncertain`."""
    body: list[str] = []
    for method, overloads in uncertainty_regions(types, linear).items():
        parameter = PARAMETERS.get(method, "other")
        unary = method == "__neg__"
        taking = "" if unary else f", {parameter}: Any"
        passed = "None" if unary else parameter
        body += overloads
        body += [
            f"{INDENT}def {method}(self{taking}) -> Any:",
            f'{INDENT}{INDENT}return self._operate("{method}", {passed})',
            "",
        ]
        if method == "__mul__":
            body += [f"{INDENT}__rmul__ = __mul__", ""]
    return UNCERTAINTY_MODULE.format(body="\n".join(body))


def place_region(text: str, header: str, region: list[str]) -> str:
    """Return `text` with the lines from `header` to `END` replaced by `region`."""
    lines = text.splitlines()
    begin = lines.index(header)
    end = next(i for i in range(begin, len(lines)) if lines[i] == region[-1])
    return "\n".join([*lines[:begin], *region, *lines[end + 1 :]]) + "\n"


def generate(
    containers: Sequence[Container] | None = None, *, root: Path = SRC
) -> dict[Path, str]:
    """Return the new text of every module whose text the tool changes.

    The containers are `CONTAINERS` unless a caller names others, and the module of
    each mixin is under `root`.
    """
    containers = CONTAINERS if containers is None else containers
    types = linear_types()
    wanted = declarations(types)
    homes = {
        name: published.__module__
        for name in quantities.__all__
        if isinstance(published := getattr(quantities, name), type)
        and published.__module__.startswith("kuchka.quantities.")
        and not published.__module__.startswith("kuchka.quantities.base")
    }
    changed: dict[Path, str] = {}
    for cls in types:
        path = Path(inspect.getsourcefile(cls) or "")
        text = changed.get(path, path.read_text(encoding="utf-8"))
        lines = text.splitlines()
        for method, overloads in wanted[cls.__name__].items():
            lines = place(lines, cls.__name__, method, overloads)
        changed[path] = "\n".join(lines) + "\n"
    text = changed.get(UNCERTAINTY, UNCERTAINTY.read_text(encoding="utf-8"))
    uncertainty_kinds = uncertainty_types()
    text = place_region(text, UNCERTAINTY_REGION, uncertainty_region(uncertainty_kinds))
    changed[UNCERTAINTY] = text
    result = {}
    for path, text in changed.items():
        tidied = tidy(fix_imports(text, homes), path)
        if tidied != path.read_text(encoding="utf-8"):
            result[path] = tidied
    path = SRC / f"{UNCERTAINTY_OPERATORS.replace('.', '/')}.py"
    rendered = render_uncertainty_operators(uncertainty_kinds, types)
    tidied = tidy(fix_imports(rendered, homes), path)
    if not path.exists() or tidied != path.read_text(encoding="utf-8"):
        result[path] = tidied
    every = quantity_types()
    for container in containers:
        path = root / f"{container.operators.replace('.', '/')}.py"
        tidied = tidy(fix_imports(render_operators(container, every), homes), path)
        if not path.exists() or tidied != path.read_text(encoding="utf-8"):
            result[path] = tidied
    return result


def main() -> int:
    """Rewrite the modules, or with `--check` report the ones that are out of date."""
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--check", action="store_true", help="exit 1 if out of date")
    arguments = parser.parse_args()
    stale = generate()
    if arguments.check:
        for path in sorted(stale):
            sys.stderr.write(f"{path.relative_to(ROOT)} is out of date.\n")
        if stale:
            sys.stderr.write("Run `just generate-overloads`.\n")
        return 1 if stale else 0
    for path, text in stale.items():
        path.write_text(text, encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
