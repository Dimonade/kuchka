"""The overloads written on a generic container are what its operators return.

A container such as a vector or an array is generic over one quantity type, so the
result of `Array[Voltage] * Array[Current]` is declared by an overload with the quantity
type in the type of `self`, and `tools/generate_overloads.py` writes those overloads
from the registry.
The container here is a small box, written into a temporary module with its
hand-written implementation, so that the declarations can be held against both sides:
what each operator returns at run time, and what mypy, pyright, and pyrefly infer.
"""

from __future__ import annotations

import operator
import re
import subprocess
import sys
import typing
from dataclasses import dataclass
from fractions import Fraction
from typing import TYPE_CHECKING

import pytest

from kuchka import quantities
from kuchka.quantities.base import LinearQuantity
from kuchka.quantities.base.linear import _LinearT
from tests.support import containers
from tests.support.families import FAMILIES
from tests.support.generator import GENERATOR
from tests.support.static_checkers import CHECKERS
from tests.support.static_checkers import TY_CONFIG
from tests.support.static_checkers import plain
from tests.support.static_checkers import pyrefly_command
from tests.support.static_checkers import require_or_skip
from tests.support.static_checkers import reveal

if TYPE_CHECKING:
    from collections.abc import Iterator
    from pathlib import Path
    from types import ModuleType

CANONICAL = {family.quantity.__name__: family.canonical for family in FAMILIES}
METHODS = (
    "__mul__",
    "__truediv__",
    "__rmul__",
    "__rtruediv__",
    "__pow__",
    "dot",
    "cross",
)
OPERATORS = {
    "__mul__": operator.mul,
    "__truediv__": operator.truediv,
    "__rmul__": operator.mul,
    "__rtruediv__": operator.truediv,
    "__pow__": operator.pow,
}
SELF_OF_A_NUMBER = "Voltage"
"""The kind of the box a number form is run on: those overloads name no kind."""
generator = GENERATOR
BOX = re.compile(r"Box\[(\w+)\]")
MIXIN = re.compile(r"_BoxOperators\[(\w+)\]")
LEAST_DECLARED = 100
"""A box declared for a handful of types still has this many overloads."""


@dataclass(frozen=True)
class Written:
    """The temporary module the generator wrote the overloads of `Box` into."""

    path: Path
    operators: Path
    module: ModuleType


@dataclass(frozen=True)
class Declared:
    """One generated overload of `Box`, read back from the module."""

    method: str
    kind: str | None
    operand: str
    result: str

    def __str__(self) -> str:
        first = f"Box[{self.kind}]" if self.kind else "Self"
        return f"{self.method}({first}, {self.operand}) -> {self.result}"

    @property
    def own(self) -> str:
        """The kind of the box the overload is run and revealed on."""
        return self.kind or SELF_OF_A_NUMBER

    @property
    def expected(self) -> str:
        """What a checker infers for it."""
        return f"Box[{self.own}]" if self.result == "Self" else self.result


@pytest.fixture(scope="module")
def written(tmp_path_factory: pytest.TempPathFactory) -> Iterator[Written]:
    directory = tmp_path_factory.mktemp("box")
    operators, path, module = containers.build(directory)
    with pytest.MonkeyPatch.context() as patch:
        # The checkers find the module of the box through the interpreter's path.
        patch.setenv("PYTHONPATH", str(directory))
        yield Written(path, operators, module)


def _declared(module: ModuleType) -> list[Declared]:
    mixin = module.Box.__mro__[1]
    found = []
    for method in METHODS:
        for function in typing.get_overloads(vars(mixin)[method]):
            notes = function.__annotations__
            parameter = next(n for n in notes if n not in {"self", "return"})
            kind = MIXIN.fullmatch(notes.get("self", ""))
            found.append(
                Declared(
                    method,
                    kind.group(1) if kind else None,
                    notes[parameter],
                    notes["return"],
                )
            )
    return found


def _sample(name: str) -> LinearQuantity:
    return CANONICAL[name](12)


def _operand(module: ModuleType, text: str) -> object:
    box = BOX.fullmatch(text)
    if box:
        return module.Box(_sample(box.group(1)))
    if text == "Numeric":
        return 2
    literal = re.fullmatch(r"Literal\[(\d+)\]", text)
    if literal:
        return int(literal.group(1))
    return _sample(text)


def _run(module: ModuleType, declared: Declared) -> object:
    own = module.Box(_sample(declared.own))
    operand = _operand(module, declared.operand)
    if declared.method in {"dot", "cross"}:
        return getattr(own, declared.method)(operand)
    if declared.method in {"__rmul__", "__rtruediv__"}:
        return OPERATORS[declared.method](operand, own)
    return OPERATORS[declared.method](own, operand)


def _is_what_is_declared(
    module: ModuleType, declared: Declared, result: object
) -> bool:
    text = declared.expected
    box = BOX.fullmatch(text)
    if box:
        return isinstance(result, module.Box) and type(result.value) is getattr(
            quantities, box.group(1)
        )
    if text == "Fraction":
        return type(result) is Fraction
    return type(result) is getattr(quantities, text)


def test_a_second_run_changes_nothing(written: Written) -> None:
    assert generator.generate([containers.spec()], root=written.path.parent) == {}


def test_every_declared_overload_is_what_the_operator_returns(
    written: Written,
) -> None:
    declared = _declared(written.module)
    assert len(declared) > LEAST_DECLARED
    wrong = []
    for overload in declared:
        result = _run(written.module, overload)
        if not _is_what_is_declared(written.module, overload, result):
            wrong.append(f"{overload}: the runtime returned {type(result).__name__}")
    assert not wrong, "\n".join(wrong[:20])


def _expression(declared: Declared) -> str:
    return {
        "__mul__": "own * other",
        "__truediv__": "own / other",
        "__rmul__": "other * own",
        "__rtruediv__": "other / own",
        "__pow__": "own ** other",
        "dot": "own.dot(other)",
        "cross": "own.cross(other)",
    }[declared.method]


def _annotation(text: str) -> str:
    box = BOX.fullmatch(text)
    if box:
        return f"box_fixture.Box[kuchka.{box.group(1)}]"
    if text == "Numeric":
        return "int"
    if text.startswith("Literal["):
        return f"typing.{text}"
    return f"kuchka.{text}"


@pytest.mark.parametrize("checker", CHECKERS)
def test_the_checkers_infer_every_declared_result(
    checker: str, written: Written
) -> None:
    require_or_skip(checker)
    lines = ["import typing", "import kuchka", "import box_fixture"]
    index: dict[int, Declared] = {}
    for number, overload in enumerate(_declared(written.module)):
        lines.append(
            f"def f_{number}(own: box_fixture.Box[kuchka.{overload.own}],"
            f" other: {_annotation(overload.operand)}) -> None:"
        )
        lines.append(f"    reveal_type({_expression(overload)})")
        index[len(lines)] = overload
    path = written.path.with_name("use.py")
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")
    revealed = reveal(checker, path, plain)
    wrong = [
        f"{overload}: {checker} {revealed.get(number)}"
        for number, overload in index.items()
        if revealed.get(number) != overload.expected
    ]
    assert not wrong, "\n".join(wrong[:20])


@pytest.mark.parametrize("checker", CHECKERS)
def test_the_checkers_refuse_what_is_not_declared(
    checker: str, written: Written
) -> None:
    require_or_skip(checker)
    refused = {
        "a box of a kind that is not declared": "own * mass",
        "a quantity that is not a declared operand": "own * kuchka.Kilogram(1)",
        "a string": 'own * "x"',
        "an exponent with no overload": "own ** 5",
    }
    if checker != "ty":  # ty reads `Self` of the operand as the argument's type.
        refused["boxes of two kinds, added"] = "own + current"
    lines = [
        "import kuchka",
        "import box_fixture",
        (
            "def f(own: box_fixture.Box[kuchka.Voltage],"
            " mass: box_fixture.Box[kuchka.Mass],"
            " current: box_fixture.Box[kuchka.Current]) -> None:"
        ),
    ]
    index = {}
    for what, expression in refused.items():
        lines.append(f"    reveal_type({expression})")
        index[len(lines)] = what
    path = written.path.with_name("refuse.py")
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")
    revealed = reveal(checker, path, plain)
    accepted = [what for number, what in index.items() if revealed.get(number)]
    assert not accepted, f"{checker} accepted {accepted}"


@pytest.mark.parametrize("checker", CHECKERS)
def test_a_quantity_on_the_left_reaches_the_container(
    checker: str, written: Written
) -> None:
    require_or_skip(checker)
    lines = [
        "import kuchka",
        "import box_fixture",
        "def f(q: kuchka.Voltage, b: box_fixture.Box[kuchka.Current]) -> None:",
        "    reveal_type(q * b)",
        "    reveal_type(2 * b)",
    ]
    path = written.path.with_name("reflected.py")
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")
    assert reveal(checker, path, plain) == {4: "Box[Power]", 5: "Box[Current]"}


def test_each_line_of_misuse_is_an_error_mypy_reports(written: Written) -> None:
    require_or_skip("mypy")
    lines = [
        "import kuchka",
        "import box_fixture",
        (
            "def f(v: box_fixture.Box[kuchka.Voltage],"
            " i: box_fixture.Box[kuchka.Current]) -> None:"
        ),
        "    v + i  # type: ignore[operator]",
        "    wrong: box_fixture.Box[kuchka.Voltage] = (",
        "        v * i  # type: ignore[assignment]",
        "    )",
        "    v * kuchka.Kilogram(1)  # type: ignore[operator]",
        "    if v > i:  # type: ignore[operator]",
        "        pass",
    ]
    path = written.path.with_name("misuse.py")
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")
    result = subprocess.run(
        [sys.executable, "-m", "mypy", "--strict", str(path)],
        capture_output=True,
        text=True,
        check=False,
    )
    assert result.returncode == 0, result.stdout


@pytest.mark.parametrize("checker", CHECKERS)
def test_the_generated_module_and_the_box_are_clean_under_the_checkers(
    checker: str, written: Written
) -> None:
    require_or_skip(checker)
    paths = [str(written.operators), str(written.path)]
    commands = {
        "ty": [
            "ty",
            "check",
            "--python",
            sys.prefix,
            "--config-file",
            str(TY_CONFIG),
            "--error-on-warning",
            *paths,
        ],
        "mypy": [sys.executable, "-m", "mypy", "--strict", *paths],
        "pyright": ["pyright", "--pythonpath", sys.executable, *paths],
        "pyrefly": pyrefly_command(*paths),
    }
    result = subprocess.run(
        commands[checker], capture_output=True, text=True, check=False
    )
    # The module is checked outside the project's config, where mypy reports its own
    # limit on a long set of overloads, which says nothing about the code.
    errors = [line for line in result.stdout.splitlines() if ": error:" in line]
    limited = bool(errors) and all("[performance-limit]" in line for line in errors)
    assert result.returncode == 0 or (checker == "mypy" and limited), result.stdout


def test_the_container_bound_is_the_linear_quantity() -> None:
    assert _LinearT.__bound__ is LinearQuantity


# The generator, on its own.


def _spec(**changes: object) -> object:
    base = {
        "module": "x",
        "name": "Box",
        "operators": "x_operators",
        "kinds": ("Voltage", "Current", "Time"),
    }
    return generator.Container(**{**base, **changes})


def _declarations(spec: object) -> dict[str, list[str]]:
    return generator.container_declarations(spec, generator.quantity_types())


def test_declarations_name_the_kind_in_the_type_of_self() -> None:
    text = "\n".join(_declarations(_spec(with_containers=True))["__mul__"])
    assert (
        "def __mul__(self: _BoxOperators[Voltage], other: Box[Current])"
        " -> Box[Power]: ..." in text
    )


def test_overloads_are_ordered_containers_then_quantities_then_the_number() -> None:
    spec = _spec(with_containers=True, with_quantities=True)
    text = "\n".join(_declarations(spec)["__mul__"])
    assert text.index("other: Box[") < text.index("other: Current")
    assert text.index("other: Current") < text.index("other: Numeric")


def test_a_plain_number_scales_and_returns_the_same_container() -> None:
    declared = _declarations(_spec())
    for method in ("__mul__", "__truediv__", "__rmul__"):
        assert declared[method] == [
            "    @overload",
            f"    def {method}(self, other: Numeric) -> Self: ...",
        ]
    assert (
        "def __rtruediv__(self: _BoxOperators[Time], other: Numeric)"
        " -> Box[Frequency]: ..." in "\n".join(declared["__rtruediv__"])
    )


def test_a_dimensionless_result_is_declared_only_when_the_container_names_it() -> None:
    kinds = ("Frequency", "Time")
    without = _declarations(_spec(kinds=kinds, with_containers=True))["__mul__"]
    named = _declarations(
        _spec(kinds=kinds, with_containers=True, dimensionless="Count")
    )["__mul__"]
    pair = "self: _BoxOperators[Frequency], other: Box[Time]"
    assert pair not in "\n".join(without)
    assert f"def __mul__({pair}) -> Count: ..." in "\n".join(named)


def test_a_listed_pair_is_declared_as_written() -> None:
    table = generator.Table("cross", (("Voltage", "Current", "Power"),))
    lines = _declarations(_spec(tables=(table,)))["cross"]
    assert lines[1] == (
        "    def cross(self: _BoxOperators[Voltage], other: Box[Current])"
        " -> Box[Power]: ..."
    )


def test_a_dot_is_the_quantity_the_two_kinds_multiply_into() -> None:
    lines = _declarations(_spec(dot=True))["dot"]
    assert (
        "    def dot(self: _BoxOperators[Voltage], other: Box[Current]) -> Power: ..."
        in lines
    )


def test_a_container_over_the_ceiling_is_refused_with_the_way_out(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    monkeypatch.setattr(generator, "MAX_OVERLOADS", 100)
    spec = _spec(kinds=None, operands=None, with_containers=True)
    with pytest.raises(SystemExit, match="narrow `kinds` or `operands`"):
        _declarations(spec)


def test_the_mixin_module_holds_the_overloads_and_one_delegation_each() -> None:
    text = generator.render_operators(
        _spec(with_quantities=True), generator.linear_types()
    )
    assert "class _BoxOperators(Generic[_LinearT]):" in text
    assert "from x import Box" in text
    assert 'return self._operate("__mul__", other)' in text
    assert 'return self._operate("__pow__", exponent)' not in text  # powers are off


def test_an_unknown_type_name_is_refused() -> None:
    with pytest.raises(SystemExit, match="Voltge"):
        _declarations(_spec(kinds=("Voltge",)))


def test_a_set_of_overloads_at_the_limit_of_mypy_carries_the_ignore_of_it() -> None:
    below = ["    @overload", "    def f(self) -> int: ..."] * (
        generator.MYPY_OVERLOAD_LIMIT - 1
    )
    at = [*below, "    @overload", "    def f(self) -> str: ..."]
    assert generator.mark_limit(below) == below
    marked = generator.mark_limit(at)
    assert (
        marked[0] == "    @overload  # type: ignore[performance-limit, unused-ignore]"
    )
    assert marked[1:] == at[1:]


def test_a_container_over_the_limit_carries_no_ignore() -> None:
    declared = generator.container_declarations(
        generator.Container(
            module="x",
            name="Box",
            operators="x_operators",
            with_quantities=True,
            operands=("Time", "Mass", "Proportion", "Length", "Current"),
        ),
        generator.linear_types(),
    )
    big = [
        m
        for m, lines in declared.items()
        if len(lines) // 2 >= generator.MYPY_OVERLOAD_LIMIT
    ]
    assert big
    for method in big:
        assert generator.LIMIT_IGNORE not in "".join(declared[method])


def test_a_container_without_reciprocals_declares_no_division_by_it() -> None:
    declared = _declarations(_spec(with_quantities=True, reciprocals=False))
    assert "__rtruediv__" not in declared
    assert "__rmul__" in declared


def test_a_container_with_reciprocals_declares_the_division_by_a_quantity() -> None:
    text = "\n".join(_declarations(_spec(with_quantities=True))["__rtruediv__"])
    assert "other: Current" in text
    assert "other: Numeric" in text


def test_a_container_names_the_kinds_a_plain_number_scales() -> None:
    declared = _declarations(
        _spec(kinds=("Angle", "Temperature", "Voltage"), scaled=("Angle", "Voltage"))
    )
    text = "\n".join(declared["__mul__"])
    assert (
        "def __mul__(self: _BoxOperators[Angle], other: Numeric) -> Box[Angle]: ..."
        in text
    )
    assert "Temperature" not in text
    assert "-> Self" not in text


def test_a_name_may_be_a_type_of_any_shape() -> None:
    table = generator.Table(
        "__sub__", (("Temperature", "Temperature", "TemperatureDelta"),)
    )
    lines = _declarations(_spec(tables=(table,)))["__sub__"]
    assert (
        "    def __sub__(self: _BoxOperators[Temperature], other: Box[Temperature])"
        " -> Box[TemperatureDelta]: ..." in lines
    )


def test_a_method_with_no_operand_takes_none_and_is_delegated_with_none() -> None:
    spec = _spec(squares=True)
    lines = _declarations(spec)["norm_squared"]
    assert (
        "    def norm_squared(self: _BoxOperators[Voltage]) -> VoltageSquared: ..."
        in lines
    )
    text = generator.render_operators(spec, generator.quantity_types())
    assert 'return self._operate("norm_squared", None)' in text


def test_the_operand_of_a_plain_number_may_name_a_proportion_too() -> None:
    lines = _declarations(_spec(scale_operand="Numeric | Proportion"))["__mul__"]
    assert lines[1] == "    def __mul__(self, other: Numeric | Proportion) -> Self: ..."


def test_a_constructor_variable_is_written_with_its_constraints(
    tmp_path: Path,
) -> None:
    spec = _spec(constructor="_ComponentT", constructor_kinds=("Length", "Time"))
    (text,) = generator.generate([spec], root=tmp_path).values()
    assert '_ComponentT = TypeVar("_ComponentT", Length, Time)' in text
    assert "from kuchka.quantities.length import Length" in text


def test_a_constructor_variable_is_constrained_to_every_linear_type_by_default() -> (
    None
):
    spec = _spec(constructor="_ComponentT")
    text = generator.render_operators(spec, generator.quantity_types())
    constraints = text.split("_ComponentT = TypeVar(", 1)[1].split(")", 1)[0]
    names = {name.strip() for name in constraints.split(",")[1:]}
    assert "Temperature" not in names
    assert "Voltage" in names
