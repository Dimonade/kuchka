"""Type-checker cost of the operators generated for a container.

The generated module holds thousands of overloads, and mypy compares the overloads of a
method pairwise, so checking it grows with the square of their number, where ty and
pyright do not slow down much.
The project's own mypy run therefore leaves the module out (`ignore_errors`), which
still lets the hand-written container be checked against its types.

For each size the script writes the box container of the tests with that many quantity
types declared, runs each checker on the generated module and the box from a cold
cache, and prints the number of overloads and the seconds of the run, best of a few.
The `mypy, module left out` column is mypy with that configuration.
The first row declares a single type, so it is the cost of loading `kuchka` and
nothing else, which every other row contains.
The last row has every linear type declared, and mypy takes minutes on it.

    uv run python benchmarks/typecheck.py
    uv run python benchmarks/typecheck.py --kinds 1 24 48 --repeats 1
    uv run python benchmarks/typecheck.py --user-file
    uv run python benchmarks/typecheck.py --user-file --checkers mypy pyright
"""

from __future__ import annotations

import argparse
import os
import platform
import shutil
import subprocess
import sys
import tempfile
import time
from importlib.metadata import PackageNotFoundError
from importlib.metadata import version
from pathlib import Path
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from collections.abc import Sequence

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "src"))

from tests.support import containers
from tests.support.generator import GENERATOR
from tests.support.static_checkers import CHECKERS
from tests.support.static_checkers import TY_CONFIG
from tests.support.static_checkers import available
from tests.support.static_checkers import pyrefly_command

DEFAULT_KINDS = (1, 24, 48, 80, 116)
DEFAULT_REPEATS = 2


def declare(kinds: int, directory: Path) -> tuple[Path, int]:
    """Write the box declared for `kinds` types; return its mixin and the overloads."""
    names = tuple(cls.__name__ for cls in GENERATOR.linear_types())[:kinds]
    spec = GENERATOR.Container(
        module=containers.MODULE,
        name="Box",
        operators=containers.OPERATORS_MODULE,
        kinds=names,
        operands=names,
        with_containers=True,
        with_quantities=True,
    )
    declared = GENERATOR.container_declarations(spec, GENERATOR.linear_types())
    overloads = sum(len(lines) for lines in declared.values()) // 2
    operators, _, _ = containers.build(directory, spec)
    return operators, overloads


LEFT_OUT = """[mypy]
strict = True

[mypy-box_operators]
ignore_errors = True
"""
"""The configuration that leaves the generated module out of a mypy run."""


def run(checker: str, path: Path, directory: Path, *, left_out: bool = False) -> float:
    """Return the seconds one cold run of `checker` on `path` takes."""
    config = directory / "left_out.ini"
    config.write_text(LEFT_OUT, encoding="utf-8")
    mypy = [sys.executable, "-m", "mypy", "--no-incremental"]
    commands = {
        "ty": ["ty", "check", "--python", sys.prefix, "--config-file", str(TY_CONFIG)],
        "mypy": [*mypy, "--strict"],
        "pyright": ["pyright", "--pythonpath", sys.executable],
        "pyrefly": pyrefly_command(),
    }
    command = commands[checker]
    if left_out:
        command = [*mypy, "--config-file", str(config)]
    environment = {**os.environ, "PYTHONPATH": str(directory)}
    start = time.perf_counter()
    subprocess.run(  # noqa: S603
        [*command, str(path), str(directory / f"{containers.MODULE}.py")],
        capture_output=True,
        env=environment,
        check=False,
    )
    return time.perf_counter() - start


def release(package: str) -> str:
    """Return the installed version of `package`, or `none`."""
    try:
        return version(package)
    except PackageNotFoundError:
        return "none"


USER_IMPORTS = {
    "core": "from kuchka import Volt\n",
    "array": "from kuchka.numpy import QuantityArray\n",
    "uncertain": "from kuchka.uncertainty import Uncertain, plus_minus\n",
    "uncertain array": "from kuchka.numpy.uncertain_array import UncertainArray\n",
}

ARRAYS = """\
from kuchka import Current, Voltage
from kuchka.units import AMPERE, VOLT

voltage = QuantityArray.of(Voltage, [5.0], VOLT)
current = QuantityArray.of(Current, [2.0], AMPERE)
"""

USER_ARITHMETIC = {
    "core": """\
from kuchka import Ampere

v, i = Volt(5), Ampere(2)
assert_type(v * i, Power)
assert_type(v / i, Resistance)
""",
    "array": ARRAYS
    + """\
assert_type(voltage * current, QuantityArray[Power])
assert_type(voltage / current, QuantityArray[Resistance])
""",
    "uncertain": """\
from kuchka import Ampere, Volt

v = plus_minus(Volt(5), Volt(1))
i = plus_minus(Ampere(2), Ampere(1))
assert_type(v * i, Uncertain[Power])
assert_type(v / i, Uncertain[Resistance])
""",
    "uncertain array": "from kuchka import Ampere, Volt\n"
    "from kuchka.numpy import QuantityArray\n"
    + ARRAYS
    + """\

v = UncertainArray(voltage, Volt(1))
i = UncertainArray(current, Ampere(1))
assert_type(v * i, UncertainArray[Power])
assert_type(voltage / i, UncertainArray[Resistance])
""",
}


def consumer_environment() -> dict[str, str]:
    """Keep local import overrides from shadowing the wheel under test."""
    excluded = {"PYTHONPATH", "MYPYPATH", "PYTHONHOME", "VIRTUAL_ENV"}
    return {
        name: value
        for name, value in os.environ.items()
        if name.upper() not in excluded
    }


def install_consumer(directory: Path, wheel: Path | None, env: dict[str, str]) -> Path:
    """Install a wheel and its NumPy extra into a fresh environment outside the repo."""
    uv = shutil.which("uv")
    if uv is None:
        msg = "uv is required to set up the benchmark's consumer environment"
        raise RuntimeError(msg)
    if wheel is None:
        dist = directory / "dist"
        subprocess.run(  # noqa: S603
            [uv, "build", "--wheel", "--out-dir", str(dist)],
            cwd=ROOT,
            env=env,
            check=True,
        )
        (wheel,) = dist.glob("*.whl")
    print(f"consumer wheel: {wheel}", flush=True)
    venv = directory / "venv"
    subprocess.run(  # noqa: S603
        [uv, "venv", "--python", sys.executable, str(venv)],
        cwd=directory,
        env=env,
        check=True,
    )
    python = venv / ("Scripts/python.exe" if os.name == "nt" else "bin/python")
    subprocess.run(  # noqa: S603
        [
            uv,
            "pip",
            "install",
            "--python",
            str(python),
            f"kuchka[numpy] @ {wheel.as_uri()}",
        ],
        cwd=directory,
        env=env,
        check=True,
    )
    return python


def consumer_files(directory: Path) -> dict[str, list[Path]]:
    """Write independent projects, so warming a mypy cache only warms one fixture."""
    cases: dict[str, list[Path]] = {"import only": [], "arithmetic": []}
    for mode, paths in cases.items():
        for feature, imports in USER_IMPORTS.items():
            path = directory / mode / feature / "consumer.py"
            path.parent.mkdir(parents=True)
            text = imports
            if mode == "arithmetic":
                text = (
                    "from typing import assert_type\n"
                    "from kuchka import Power, Resistance\n"
                    + imports
                    + USER_ARITHMETIC[feature]
                )
            path.write_text(text, encoding="utf-8")
            paths.append(path)
    return cases


def consumer_commands(python: Path) -> dict[str, list[str]]:
    """Run the caller's checkers against the consumer's Python environment."""
    return {
        "ty": ["ty", "check", "--python", str(python)],
        "mypy": [
            sys.executable,
            "-m",
            "mypy",
            "--strict",
            "--python-executable",
            str(python),
        ],
        "pyright": ["pyright", "--pythonpath", str(python)],
        "pyrefly": [
            "pyrefly",
            "check",
            "--preset",
            "strict",
            "--python-interpreter-path",
            str(python),
        ],
    }


def time_consumer(command: Sequence[str], path: Path, env: dict[str, str]) -> float:
    """Time one successful check; report diagnostics instead of timing a failure."""
    start = time.perf_counter()
    result = subprocess.run(  # noqa: S603
        [*command, path.name],
        cwd=path.parent,
        env=env,
        capture_output=True,
        text=True,
        check=False,
    )
    if result.returncode:
        name = path.relative_to(path.parents[2])
        msg = (
            f"{' '.join(command)} failed on {name} ({result.returncode}):\n"
            f"{result.stdout}{result.stderr}"
        )
        raise RuntimeError(msg)
    return time.perf_counter() - start


def measure_user_files(
    repeats: int, checkers: Sequence[str], wheel: Path | None
) -> None:
    """Measure import and arithmetic runs on an independently installed wheel."""
    env = consumer_environment()
    with tempfile.TemporaryDirectory(prefix="kuchka-typecheck-") as temporary:
        directory = Path(temporary)
        python = install_consumer(directory, wheel, env)
        commands = consumer_commands(python)
        cases = consumer_files(directory)
        print(f"Python {platform.python_version()}, {platform.platform()}", flush=True)
        for checker in checkers:
            tool = commands[checker][:3] if checker == "mypy" else commands[checker][:1]
            result = subprocess.run(  # noqa: S603
                [*tool, "--version"],
                cwd=directory,
                env=env,
                capture_output=True,
                text=True,
                check=True,
            )
            print(result.stdout.strip(), flush=True)
        print(f"method: best of {repeats} successful runs per case", flush=True)
        print(
            "| Checker | Workload | Cache | " + " (s) | ".join(USER_IMPORTS) + " (s) |"
        )
        print("| --- | --- | --- |" + " ---: |" * len(USER_IMPORTS), flush=True)
        for checker in checkers:
            command = commands[checker]
            cold = (
                ["--no-incremental", "--cache-dir", os.devnull]
                if checker == "mypy"
                else []
            )
            runs = [("cold", cold)]
            if checker == "mypy":
                runs.append(("warm", ["--cache-dir", ".mypy_cache"]))
            for mode, paths in cases.items():
                for label, flags in runs:
                    call = [*command, *flags]
                    times = []
                    for path in paths:
                        if label == "warm":
                            time_consumer(call, path, env)  # untimed cache priming
                        times.append(
                            min(time_consumer(call, path, env) for _ in range(repeats))
                        )
                    values = "".join(f" {elapsed:.2f} |" for elapsed in times)
                    print(f"| {checker} | {mode} | {label} |{values}", flush=True)


def main() -> None:
    """Print the environment and the table."""
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--kinds", type=int, nargs="+", default=list(DEFAULT_KINDS))
    parser.add_argument("--repeats", type=int, default=DEFAULT_REPEATS)
    parser.add_argument(
        "--user-file",
        action="store_true",
        help="time isolated consumer files against a wheel",
    )
    parser.add_argument("--wheel", type=Path, help="use this wheel with --user-file")
    parser.add_argument(
        "--checkers",
        nargs="+",
        choices=CHECKERS,
        help="default: all available checkers",
    )
    arguments = parser.parse_args()
    if arguments.repeats < 1:
        parser.error("--repeats must be at least one")
    if arguments.wheel is not None and not arguments.user_file:
        parser.error("--wheel requires --user-file")
    wheel = arguments.wheel.resolve() if arguments.wheel is not None else None
    if wheel is not None and not wheel.is_file():
        parser.error(f"wheel not found: {wheel}")
    checkers = arguments.checkers or [
        checker for checker in CHECKERS if available(checker)
    ]
    if not checkers:
        parser.error("no type checkers available")
    if missing := [checker for checker in checkers if not available(checker)]:
        parser.error(f"requested checkers not installed: {', '.join(missing)}")
    if arguments.user_file:
        try:
            measure_user_files(arguments.repeats, checkers, wheel)
        except (OSError, RuntimeError, subprocess.CalledProcessError) as error:
            sys.exit(str(error))
        return
    print("environment:")
    print(f"  python:   {platform.python_version()}")
    print(f"  platform: {platform.platform()}")
    print(f"  machine:  {platform.machine()}")
    print(f"  ty:       {release('ty')}")
    print(f"  mypy:     {release('mypy')}")
    print(f"  pyright:  {release('pyright')}")
    print(f"  method:   best of {arguments.repeats} cold runs")
    print()
    columns = [(name, False) for name in checkers]
    if "mypy" in checkers:
        columns.insert(checkers.index("mypy") + 1, ("mypy", True))
    heads = [
        f"{name} (s)" if not out else "mypy, module left out (s)"
        for name, out in columns
    ]
    rows = ["| Types declared | Overloads |" + "".join(f" {head} |" for head in heads)]
    rows.append("| ---: | ---: |" + " ---: |" * len(columns))
    with tempfile.TemporaryDirectory() as temporary:
        directory = Path(temporary)
        for kinds in arguments.kinds:
            path, overloads = declare(kinds, directory)
            times = [
                min(
                    run(name, path, directory, left_out=out)
                    for _ in range(arguments.repeats)
                )
                for name, out in columns
            ]
            rows.append(
                f"| {kinds} | {overloads} |" + "".join(f" {t:.2f} |" for t in times)
            )
    print("\n".join(rows))


if __name__ == "__main__":
    main()
