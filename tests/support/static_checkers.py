"""Static type checkers behind one interface: what each says about each line.

A checker is asked about a file of `reveal_type(...)` lines and answers, per line,
either the name of the revealed type or that it refused the expression.
The names are reduced to their last dotted segment and joined with `|` in order, so
mypy's `kuchka.quantities.electromagnetics.voltage.Voltage` and pyright's `Voltage`
compare equal.
"""

from __future__ import annotations

import importlib.metadata
import importlib.util
import json
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path
from typing import TYPE_CHECKING

import pytest

if TYPE_CHECKING:
    from collections.abc import Callable

CHECKERS = ("ty", "mypy", "pyright", "pyrefly")
"""The type checkers every static claim of the library is held against."""

TY_CONFIG = Path(__file__).with_name("ty.toml")
"""An empty configuration: the rules of the project are for its own source, and a
file of a test is asked what the checker reports by default."""

PYREFLY_CONFIG = Path(__file__).with_name("pyrefly.toml")
"""The strict preset that pyrefly is held on, apart from the project's configuration."""


def pyrefly_command(*arguments: str) -> list[str]:
    """Return the `pyrefly check` call of a test, on this environment's packages."""
    return [
        "pyrefly",
        "check",
        "--config",
        str(PYREFLY_CONFIG),
        "--python-interpreter-path",
        sys.executable,
        "--output-format",
        "min-text",
        *arguments,
    ]


def _pyrefly_diagnostics(path: Path) -> list[tuple[str, int, str]]:
    """Return the severity, first line, and message of each diagnostic on `path`."""
    result = subprocess.run(
        pyrefly_command(str(path)), capture_output=True, text=True, check=False
    )
    pattern = re.compile(r"\s*(ERROR|WARN|INFO) .*?:(\d+):\d+(?:-[\d:]+)?: (.*)")
    return [
        (m.group(1), int(m.group(2)), m.group(3))
        for m in map(pattern.match, result.stdout.splitlines())
        if m
    ]


def _reveal_with_pyrefly(
    path: Path, reduce: Callable[[str], str]
) -> dict[int, str | None]:
    verdicts: dict[int, str | None] = {}
    for severity, number, message in _pyrefly_diagnostics(path):
        if severity == "ERROR":
            verdicts[number] = None
        elif number not in verdicts and message.startswith("revealed type: "):
            revealed = message.removeprefix("revealed type: ")
            verdicts[number] = reduce(revealed.removesuffix(" [reveal-type]"))
    return verdicts


def available(checker: str) -> bool:
    """Return whether `checker` can run: mypy as a module, the others as programs."""
    if checker == "mypy":
        return importlib.util.find_spec("mypy") is not None
    return shutil.which(checker) is not None


def required(checker: str) -> bool:
    """Return whether this environment promises `checker`, so its absence is a failure.

    A tox environment names the checkers it installs in `KUCHKA_CHECKERS`.
    """
    return checker in os.environ.get("KUCHKA_CHECKERS", "").split(",")


def require_or_skip(checker: str) -> None:
    """Skip the test for a missing `checker`, or fail it where one was promised."""
    if available(checker):
        return
    if required(checker):
        pytest.fail(f"{checker} is promised by this environment and is not installed")
    pytest.skip(f"{checker} is not installed")


def _names(revealed: str) -> str:
    parts = re.split(r"\||,", revealed.replace("Union[", "").replace("]", ""))
    return "|".join(sorted({part.strip().split(".")[-1] for part in parts}))


def plain(revealed: str) -> str:
    """Return `revealed` as written, without the module path of any name in it.

    `box.Box[kuchka.quantities.mechanics.power.Power]` reads `Box[Power]`, which both
    checkers agree on and which keeps the type arguments of a generic type.
    """
    return re.sub(r"\b(?:\w+\.)+", "", revealed)


def reveal(
    checker: str, path: Path, reduce: Callable[[str], str] = _names
) -> dict[int, str | None]:
    """Return per line the revealed type reduced by `reduce`, `None` where refused."""
    if checker == "mypy":
        return _reveal_with_mypy(path, reduce)
    if checker == "ty":
        return _reveal_with_ty(path, reduce)
    if checker == "pyrefly":
        return _reveal_with_pyrefly(path, reduce)
    return _reveal_with_pyright(path, reduce)


REFUSALS = ("[operator]", "[call-overload]", "[type-var]")
"""The mypy error codes of an operator or a call that has no overload, and of a type
that is not one of the types a variable is constrained to."""


def _reveal_with_mypy(
    path: Path, reduce: Callable[[str], str]
) -> dict[int, str | None]:
    result = subprocess.run(
        [sys.executable, "-m", "mypy", "--strict", "--no-error-summary", str(path)],
        capture_output=True,
        text=True,
        check=False,
    )
    verdicts: dict[int, str | None] = {}
    for line in result.stdout.splitlines():
        match = re.match(r".*?:(\d+): (error|note): (.*)", line)
        if match is None:
            continue
        number, kind, message = int(match.group(1)), match.group(2), match.group(3)
        if kind == "error" and any(code in message for code in REFUSALS):
            verdicts[number] = None
        elif number not in verdicts and "Revealed type is" in message:
            verdicts[number] = reduce(message.split('"')[1])
    return verdicts


def _reveal_with_pyright(
    path: Path, reduce: Callable[[str], str]
) -> dict[int, str | None]:
    result = subprocess.run(
        ["pyright", "--outputjson", "--pythonpath", sys.executable, str(path)],
        capture_output=True,
        text=True,
        check=False,
    )
    verdicts: dict[int, str | None] = {}
    for diagnostic in json.loads(result.stdout)["generalDiagnostics"]:
        number = diagnostic["range"]["start"]["line"] + 1
        if diagnostic["severity"] == "error":
            verdicts[number] = None
        elif number not in verdicts and diagnostic["message"].startswith("Type of"):
            verdicts[number] = reduce(diagnostic["message"].rsplit('"', 2)[-2])
    return verdicts


def _reveal_with_ty(path: Path, reduce: Callable[[str], str]) -> dict[int, str | None]:
    result = subprocess.run(
        [
            "ty",
            "check",
            "--python",
            sys.prefix,
            "--config-file",
            str(TY_CONFIG),
            "--extra-search-path",
            str(path.parent),
            "--output-format",
            "concise",
            str(path),
        ],
        capture_output=True,
        text=True,
        check=False,
    )
    refused: set[int] = set()
    revealed: dict[int, str] = {}
    for line in result.stdout.splitlines():
        match = re.match(r".*?:(\d+):\d+: (error|warning|info)\[[\w-]+\] (.*)", line)
        if match is None:
            continue
        number, kind, message = int(match.group(1)), match.group(2), match.group(3)
        if kind == "error":
            refused.add(number)
        elif message.startswith("Revealed type:"):
            revealed.setdefault(number, reduce(message.split("`")[1]))
    verdicts: dict[int, str | None] = dict(revealed)
    verdicts.update(dict.fromkeys(refused))
    return verdicts


def version(checker: str) -> tuple[int, ...]:
    """Return the release of `checker` that is installed, such as `(2, 4, 1)`."""
    if checker == "mypy":
        text = importlib.metadata.version("mypy")
    else:
        text = subprocess.run(
            [checker, "--version"], capture_output=True, text=True, check=True
        ).stdout
    found = re.search(r"\d+(?:\.\d+)+", text)
    assert found is not None, f"{checker} gave no version: {text!r}"
    return tuple(int(part) for part in found.group().split(".")[:3])


def weaker_than(checker: str, release: tuple[int, ...]) -> bool:
    """Return whether `checker` is older than `release`, where it may be weaker.

    A checker below the release that handles a feature may accept what the runtime
    refuses, and never refuses what the runtime accepts: a test of a refusal skips the
    expectation for such a checker, and a test of an acceptance keeps it.
    """
    return version(checker) < release


def error_lines(checker: str, path: Path) -> set[int]:
    """Return the lines of the file at `path` on which `checker` reports an error."""
    if checker == "pyrefly":
        found = _pyrefly_diagnostics(path)
        return {number for severity, number, _ in found if severity == "ERROR"}
    if checker == "mypy":
        command = [sys.executable, "-m", "mypy", "--strict", str(path)]
    elif checker == "pyright":
        command = ["pyright", "--outputjson", "--pythonpath", sys.executable, str(path)]
    else:
        command = [
            "ty",
            "check",
            "--python",
            sys.prefix,
            "--config-file",
            str(TY_CONFIG),
            "--output-format",
            "concise",
            str(path),
        ]
    out = subprocess.run(command, capture_output=True, text=True, check=False).stdout
    if checker == "pyright":
        return {
            d["range"]["start"]["line"] + 1
            for d in json.loads(out)["generalDiagnostics"]
            if d["severity"] == "error"
        }
    pattern = (
        r".*?:(\d+):(?:\d+:)? (?:error)[\[:]"
        if checker == "ty"
        else r".*?:(\d+): error:"
    )
    return {
        int(m.group(1)) for m in map(re.compile(pattern).match, out.splitlines()) if m
    }
