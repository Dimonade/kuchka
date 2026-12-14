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

`kuchka.uncertainty` has one more region, the constraints of the type variable that
types an `Uncertain` of every quantity type that is not a point on a scale.
A constrained type variable is never joined by a checker, so a voltage with an
uncertainty that is a current is an error where a bound would read it as a
`LinearQuantity`.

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
from fractions import Fraction
from pathlib import Path
from typing import TYPE_CHECKING
from typing import Any

if TYPE_CHECKING:
    from collections.abc import Callable

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))

from kuchka import quantities
from kuchka.errors import MeasurementError
from kuchka.quantities.base import LinearQuantity
from kuchka.quantities.base import ScalarQuantity

BEGIN = "# BEGIN GENERATED"
END = "# END GENERATED"
INDENT = "    "
FALLBACK = "other: LinearQuantity | Numeric) -> LinearQuantity | Fraction"
OPERATIONS: dict[str, Callable[[LinearQuantity, LinearQuantity], object]] = {
    "__mul__": operator.mul,
    "__truediv__": operator.truediv,
}
UNCERTAINTY = ROOT / "src" / "kuchka" / "uncertainty.py"
UNCERTAINTY_REGION = f"{BEGIN} uncertainty types"
UNCERTAINTY_METHODS: dict[str, Callable[[object], object]] = {
    "__neg__": operator.neg,
    "__mul__": lambda value: operator.mul(value, 2),
    "__rmul__": lambda value: operator.mul(2, value),
    "__truediv__": lambda value: operator.truediv(value, 2),
}
RECIPROCAL = "__rtruediv__"
POWER = "__pow__"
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


def uncertainty_types() -> list[type[ScalarQuantity[Any]]]:
    """Return every concrete quantity type that is its own uncertainty type."""
    found = []
    for name in quantities.__all__:
        cls = getattr(quantities, name)
        if (
            isinstance(cls, type)
            and issubclass(cls, ScalarQuantity)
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
    return _raw_overload_line(method, f"Uncertain[{receiver}]", parameter, result)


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
        if isinstance(result, ScalarQuantity):
            pairs.append((cls.__name__, type(result).__name__))
    return pairs


def _uncertainty_additive_region(
    method: str,
    types: list[type[ScalarQuantity[Any]]],
    *,
    reflected: bool,
) -> list[str]:
    lines = [f"{INDENT}{BEGIN} uncertainty {method}"]
    for cls in (*types, LinearQuantity):
        name = cls.__name__
        operand = (
            f"other: {name}" if reflected else f"other: Uncertain[{name}] | {name}"
        )
        lines += _overload_line(method, name, operand, name)
    lines.append(f"{INDENT}{END}")
    return lines


def _uncertainty_neg_region(types: list[type[ScalarQuantity[Any]]]) -> list[str]:
    lines = [f"{INDENT}{BEGIN} uncertainty __neg__"]
    for cls in types:
        lines += _overload_line("__neg__", cls.__name__, "", cls.__name__)
    lines += _overload_line("__neg__", "LinearQuantity", "", "LinearQuantity")
    lines.append(f"{INDENT}{END}")
    return lines


def _uncertainty_mul_region(
    scalable: list[type[ScalarQuantity[Any]]],
) -> list[str]:
    operand = "other: _UncertainLinear | LinearQuantity"
    lines = [f"{INDENT}{BEGIN} uncertainty __mul__"]
    for cls in scalable:
        lines += _overload_line("__mul__", cls.__name__, "other: Numeric", cls.__name__)
    lines += _overload_line(
        "__mul__", "LinearQuantity", "other: Numeric", "LinearQuantity"
    )
    lines += _raw_overload_line(
        "__mul__", "_UncertainLinear", operand, "LinearQuantity"
    )
    lines.append(f"{INDENT}{END}")
    return lines


def _uncertainty_rmul_region(
    scalable: list[type[ScalarQuantity[Any]]],
) -> list[str]:
    lines = [f"{INDENT}{BEGIN} uncertainty __rmul__"]
    for cls in scalable:
        lines += _overload_line(
            "__rmul__", cls.__name__, "other: Numeric", cls.__name__
        )
    lines += _overload_line(
        "__rmul__", "LinearQuantity", "other: Numeric", "LinearQuantity"
    )
    lines += _raw_overload_line(
        "__rmul__", "_UncertainLinear", "other: LinearQuantity", "LinearQuantity"
    )
    lines.append(f"{INDENT}{END}")
    return lines


def _uncertainty_truediv_region(
    divisible: list[type[ScalarQuantity[Any]]],
    self_quotients: list[tuple[str, str]],
) -> list[str]:
    operand = "other: _UncertainLinear | LinearQuantity"
    lines = [f"{INDENT}{BEGIN} uncertainty __truediv__"]
    for cls in divisible:
        lines += _overload_line(
            "__truediv__", cls.__name__, "other: Numeric", cls.__name__
        )
    for name, result in self_quotients:
        lines += _overload_line(
            "__truediv__", name, f"other: Uncertain[{name}] | {name}", result
        )
    lines += _overload_line(
        "__truediv__", "LinearQuantity", "other: Numeric", "LinearQuantity"
    )
    lines += _raw_overload_line(
        "__truediv__", "_UncertainLinear", operand, "LinearQuantity"
    )
    lines.append(f"{INDENT}{END}")
    return lines


def _uncertainty_rtruediv_region(
    linear: list[type[LinearQuantity]],
    self_quotients: list[tuple[str, str]],
) -> list[str]:
    lines = [f"{INDENT}{BEGIN} uncertainty __rtruediv__"]
    for cls in linear:
        reciprocal = reciprocal_of(cls)
        if reciprocal is not None:
            lines += _overload_line(
                "__rtruediv__", cls.__name__, "other: Numeric", reciprocal
            )
    for name, result in self_quotients:
        lines += _overload_line("__rtruediv__", name, f"other: {name}", result)
    lines += _raw_overload_line(
        "__rtruediv__", "_UncertainLinear", "other: LinearQuantity", "LinearQuantity"
    )
    lines.append(f"{INDENT}{END}")
    return lines


def _uncertainty_pow_region(linear: list[type[LinearQuantity]]) -> list[str]:
    lines = [f"{INDENT}{BEGIN} uncertainty __pow__"]
    for cls in linear:
        name = cls.__name__
        if power_of(cls, 5) == name:
            lines += _overload_line("__pow__", name, "exponent: int", name)
            continue
        lines += _overload_line("__pow__", name, "exponent: Literal[1]", name)
        reciprocal = reciprocal_of(cls)
        if reciprocal is not None:
            lines += _overload_line(
                "__pow__", name, "exponent: Literal[-1]", reciprocal
            )
        for exponent in POWERS:
            powered = power_of(cls, exponent)
            if powered is not None:
                lines += _overload_line(
                    "__pow__", name, f"exponent: Literal[{exponent}]", powered
                )
    zero_fallback = power_of(linear[0], 0)
    if zero_fallback is not None:
        lines += _raw_overload_line(
            "__pow__", "_UncertainLinear", "exponent: Literal[0]", zero_fallback
        )
    lines += _overload_line(
        "__pow__", "LinearQuantity", "exponent: Literal[1]", "LinearQuantity"
    )
    lines.append(f"{INDENT}{END}")
    return lines


def uncertainty_regions(
    types: list[type[ScalarQuantity[Any]]],
    linear: list[type[LinearQuantity]],
) -> dict[str, list[str]]:
    """Return every generated method region of `kuchka.uncertainty`."""
    negated = uncertainty_operation_types(types, UNCERTAINTY_METHODS["__neg__"])
    multiplied = uncertainty_operation_types(types, UNCERTAINTY_METHODS["__mul__"])
    rmultiplied = uncertainty_operation_types(types, UNCERTAINTY_METHODS["__rmul__"])
    divided = uncertainty_operation_types(types, UNCERTAINTY_METHODS["__truediv__"])
    self_quotients = non_linear_self_quotients(types)
    return {
        "__add__": _uncertainty_additive_region("__add__", types, reflected=False),
        "__radd__": _uncertainty_additive_region("__radd__", types, reflected=True),
        "__sub__": _uncertainty_additive_region("__sub__", types, reflected=False),
        "__rsub__": _uncertainty_additive_region("__rsub__", types, reflected=True),
        "__neg__": _uncertainty_neg_region(negated),
        "__mul__": _uncertainty_mul_region(multiplied),
        "__rmul__": _uncertainty_rmul_region(rmultiplied),
        "__truediv__": _uncertainty_truediv_region(divided, self_quotients),
        "__rtruediv__": _uncertainty_rtruediv_region(linear, self_quotients),
        "__pow__": _uncertainty_pow_region(linear),
    }


def place_region(text: str, header: str, region: list[str]) -> str:
    """Return `text` with the lines from `header` to `END` replaced by `region`."""
    lines = text.splitlines()
    begin = lines.index(header)
    end = next(i for i in range(begin, len(lines)) if lines[i] == region[-1])
    return "\n".join([*lines[:begin], *region, *lines[end + 1 :]]) + "\n"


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
    return lines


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
    lines: list[str], cls_name: str, method: str, overloads: list[str]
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
        n
        for n in tree.body
        if isinstance(n, ast.If) and "TYPE_CHECKING" in ast.unparse(n.test)
    )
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


def generate() -> dict[Path, str]:
    """Return the new text of every module whose text the tool changes."""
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
    for method, region in uncertainty_regions(uncertainty_kinds, types).items():
        header = f"{INDENT}{BEGIN} uncertainty {method}"
        text = place_region(text, header, region)
    changed[UNCERTAINTY] = text
    result = {}
    for path, text in changed.items():
        tidied = tidy(fix_imports(text, homes), path)
        if tidied != path.read_text(encoding="utf-8"):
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
