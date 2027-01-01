"""Type-checker cost of the operators generated for a container.

The generated module holds thousands of overloads, and mypy compares the overloads of a
method pairwise, so checking it grows with the square of their number, where ty and
pyright do not slow down much.
The project's own mypy run therefore leaves the module out (`ignore_errors`), which
still lets the hand-written container be checked against its types.

For each size the script writes the box container of the tests with that many quantity
types declared, runs each checker on the generated module and the box from a cold
cache, and prints the number of overloads and the median and range of the runs.
The `mypy, module left out` column is mypy with that configuration.
The first row declares one kind with a product, quotient, and reciprocal, so it is
a small but valid reference. Large rows can take minutes on mypy.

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
from statistics import median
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
DEFAULT_REPEATS = 3


def declare(kinds: int, directory: Path) -> tuple[Path, int]:
    """Write the box declared for `kinds` types; return its mixin and the overloads."""
    types = GENERATOR.quantity_types()
    linear = tuple(cls.__name__ for cls in GENERATOR.linear_types())
    if not 1 <= kinds <= len(linear):
        msg = f"--kinds must be between 1 and {len(linear)}, got {kinds}"
        raise RuntimeError(msg)
    names = ("Time", *(name for name in linear if name != "Time"))[:kinds]
    spec = GENERATOR.Container(
        module=containers.MODULE,
        name="Box",
        operators=containers.OPERATORS_MODULE,
        kinds=names,
        operands=names,
        with_containers=True,
        with_quantities=True,
    )
    homes = {cls.__name__: cls.__module__ for cls in types}
    text = GENERATOR.fix_imports(GENERATOR.render_operators(spec, types), homes)
    overloads = sum(line.strip().startswith("@overload") for line in text.splitlines())
    operators = directory / f"{containers.OPERATORS_MODULE}.py"
    operators.write_text(text, encoding="utf-8")
    (directory / f"{containers.MODULE}.py").write_text(
        containers.SOURCE, encoding="utf-8"
    )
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
    mypy = [sys.executable, "-m", "mypy", "--no-incremental", "--cache-dir", os.devnull]
    commands = {
        "ty": [
            "ty",
            "check",
            "--python",
            sys.executable,
            "--config-file",
            str(TY_CONFIG),
        ],
        "mypy": [*mypy, "--strict"],
        "pyright": ["pyright", "--pythonpath", sys.executable],
        "pyrefly": pyrefly_command(),
    }
    command = commands[checker]
    if left_out:
        command = [*mypy, "--config-file", str(config)]
    environment = {
        **consumer_environment(),
        "PYTHONPATH": os.pathsep.join((str(directory), str(ROOT / "src"))),
    }
    start = time.perf_counter()
    result = subprocess.run(  # noqa: S603
        [*command, str(path), str(directory / f"{containers.MODULE}.py")],
        capture_output=True,
        env=environment,
        cwd=directory,
        text=True,
        check=False,
    )
    elapsed = time.perf_counter() - start
    if result.returncode:
        msg = (
            f"{checker} failed on the synthetic container:\n"
            f"{result.stdout}{result.stderr}"
        )
        raise RuntimeError(msg)
    return elapsed


def release(package: str) -> str:
    """Return the installed version of `package`, or `none`."""
    try:
        return version(package)
    except PackageNotFoundError:
        return "none"


USER_IMPORTS = {
    "core": "from kuchka import Volt\n",
    "array": "from kuchka.numpy import QuantityArray\n",
    "trace": "from kuchka.numpy import Trace\n",
    "uncertain": "from kuchka.uncertainty import Uncertain, plus_minus\n",
    "uncertain array": "from kuchka.numpy.uncertain_array import UncertainArray\n",
}

ARRAYS = """\
from kuchka import Ampere, Current, Voltage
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
assert_type(Ampere(2) * v, Power)
""",
    "array": ARRAYS
    + """\
assert_type(voltage * current, QuantityArray[Power])
assert_type(voltage / current, QuantityArray[Resistance])
assert_type(voltage * Ampere(2), QuantityArray[Power])
assert_type(Ampere(2) * voltage, QuantityArray[Power])
""",
    "trace": "from kuchka import SamplePerSecond\n"
    "from kuchka.numpy import QuantityArray\n"
    + ARRAYS
    + """\
trace = Trace.at_rate(voltage, SamplePerSecond(1))
assert_type(trace * Ampere(2), Trace[Power])
assert_type(trace / Ampere(2), Trace[Resistance])
assert_type(Ampere(2) * trace, Trace[Power])
""",
    "uncertain": """\
from kuchka import Ampere, Current, Ohm, Volt

v = plus_minus(Volt(5), Volt(1))
i = plus_minus(Ampere(2), Ampere(1))
assert_type(v * i, Uncertain[Power])
assert_type(v / i, Uncertain[Resistance])
assert_type(v / Ohm(2), Uncertain[Current])
assert_type(Ampere(2) * v, Uncertain[Power])
""",
    "uncertain array": "from kuchka import Volt\n"
    "from kuchka.numpy import QuantityArray\n"
    + ARRAYS
    + """\

v = UncertainArray(voltage, Volt(1))
i = UncertainArray(current, Ampere(1))
assert_type(v * i, UncertainArray[Power])
assert_type(voltage / i, UncertainArray[Resistance])
assert_type(v * current, UncertainArray[Power])
assert_type(Ampere(2) * v, UncertainArray[Power])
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
    directory.mkdir(parents=True, exist_ok=True)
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
    elapsed = time.perf_counter() - start
    if result.returncode:
        name = path.relative_to(path.parents[2])
        msg = (
            f"{' '.join(command)} failed on {name} ({result.returncode}):\n"
            f"{result.stdout}{result.stderr}"
        )
        raise RuntimeError(msg)
    return elapsed


def describe_wheel(python: Path, env: dict[str, str]) -> str:
    """Report the installed artifact and return its NumPy version."""
    meta = subprocess.run(  # noqa: S603
        [
            str(python),
            "-I",
            "-c",
            (
                "from importlib.metadata import version; import kuchka; "
                "print(kuchka.__file__); "
                "print(version('kuchka')); print(version('numpy'))"
            ),
        ],
        env=env,
        capture_output=True,
        text=True,
        check=True,
    )
    path, kuchka, numpy = meta.stdout.splitlines()
    print(f"kuchka {kuchka}, numpy {numpy}: {path}", flush=True)
    return numpy


def describe(samples: Sequence[float]) -> str:
    """Show the median and the observed range, not just the fastest run."""
    if len(samples) == 1:
        return f"{samples[0]:.2f}"
    return f"{median(samples):.2f} [{min(samples):.2f}-{max(samples):.2f}]"


def consumer_samples(
    probes: dict[str, tuple[list[str], Path]],
    env: dict[str, str],
    repeats: int,
    *,
    warm: bool,
    reverse_first: bool,
) -> list[str]:
    """Prime caches if needed, then interleave wheels and summarize the samples."""
    if warm:
        for call, path in probes.values():
            time_consumer(call, path, env)
    times: dict[str, list[float]] = {name: [] for name in probes}
    for repeat in range(repeats):
        order = reversed(probes) if (repeat + reverse_first) % 2 else iter(probes)
        for name in order:
            call, path = probes[name]
            times[name].append(time_consumer(call, path, env))
    values = [describe(samples) for samples in times.values()]
    if "baseline" in times:
        change = median(times["candidate"]) / median(times["baseline"]) - 1
        values.append(f"{change:+.1%}")
    return values


def consumer_rows(
    checker: str,
    commands: dict[str, dict[str, list[str]]],
    cases: dict[str, dict[str, list[Path]]],
    env: dict[str, str],
    repeats: int,
) -> None:
    """Report each workload as soon as its samples have been collected."""
    runs: dict[str, list[str]] = {"cold": []}
    if checker == "mypy":
        runs["cold"] = ["--no-incremental", "--cache-dir", os.devnull]
        runs["warm"] = ["--cache-dir", ".mypy_cache"]
    for mode in cases["candidate"]:
        for label, flags in runs.items():
            calls = {
                name: [*command[checker], *flags] for name, command in commands.items()
            }
            for index, feature in enumerate(USER_IMPORTS):
                probes = {
                    name: (calls[name], case[mode][index])
                    for name, case in cases.items()
                }
                values = consumer_samples(
                    probes,
                    env,
                    repeats,
                    warm=label == "warm",
                    reverse_first=index % 2 != 0,
                )
                row = " | ".join([checker, mode, label, feature, *values])
                print(f"| {row} |", flush=True)


def measure_user_files(
    repeats: int, checkers: Sequence[str], wheel: Path | None, baseline: Path | None
) -> None:
    """Time one wheel or compare two wheels in alternating order per workload."""
    env = consumer_environment()
    with tempfile.TemporaryDirectory(prefix="kuchka-typecheck-") as temporary:
        directory = Path(temporary)
        wheels = {"candidate": wheel}
        if baseline is not None:
            wheels = {"baseline": baseline, **wheels}
        commands = {}
        cases = {}
        numpy_versions = set()
        for label, artifact in wheels.items():
            space = directory / label
            print(f"{label}:", flush=True)
            python = install_consumer(space, artifact, env)
            numpy_versions.add(describe_wheel(python, env))
            commands[label] = consumer_commands(python)
            cases[label] = consumer_files(space)
        if len(numpy_versions) != 1:
            msg = "baseline and candidate resolved different NumPy versions"
            raise RuntimeError(msg)
        print(f"Python {platform.python_version()}, {platform.platform()}", flush=True)
        for checker in checkers:
            command = commands["candidate"][checker]
            tool = command[:3] if checker == "mypy" else command[:1]
            result = subprocess.run(  # noqa: S603
                [*tool, "--version"],
                cwd=directory,
                env=env,
                capture_output=True,
                text=True,
                check=True,
            )
            print(result.stdout.strip(), flush=True)
        print(
            f"method: median [min-max], {repeats} successful runs per wheel", flush=True
        )
        columns = (
            "| Baseline (s) | Candidate (s) | Change |"
            if baseline
            else "| Candidate (s) |"
        )
        align = "| ---: | ---: | ---: |" if baseline else "| ---: |"
        print(f"| Checker | Workload | Cache | Feature {columns}")
        print(f"| --- | --- | --- | --- {align}", flush=True)
        for checker in checkers:
            consumer_rows(checker, commands, cases, env, repeats)


def measure_synthetic(
    kinds: Sequence[int], repeats: int, checkers: Sequence[str]
) -> None:
    """Measure checker cost at different sizes of the synthetic operator table."""
    print("environment:")
    print(f"  python:   {platform.python_version()}")
    print(f"  platform: {platform.platform()}")
    for checker in checkers:
        print(f"  {checker}: {release(checker)}")
    print(f"  method:   median [min-max] of {repeats} cold runs")
    columns = [(name, False) for name in checkers]
    if "mypy" in checkers:
        columns.insert(checkers.index("mypy") + 1, ("mypy", True))
    heads = [
        f"{name} (s)" if not out else "mypy, module left out (s)"
        for name, out in columns
    ]
    print("| Types declared | Overloads |" + "".join(f" {head} |" for head in heads))
    print("| ---: | ---: |" + " ---: |" * len(columns), flush=True)
    with tempfile.TemporaryDirectory() as temporary:
        directory = Path(temporary)
        for count in kinds:
            path, overloads = declare(count, directory)
            times = [
                describe(
                    [run(name, path, directory, left_out=out) for _ in range(repeats)]
                )
                for name, out in columns
            ]
            print(f"| {count} | {overloads} | " + " | ".join(times) + " |", flush=True)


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
        "--baseline-wheel", type=Path, help="compare this wheel with the candidate"
    )
    parser.add_argument(
        "--checkers",
        nargs="+",
        choices=CHECKERS,
        help="default: all available checkers",
    )
    arguments = parser.parse_args()
    if arguments.repeats < 1:
        parser.error("--repeats must be at least one")
    if (arguments.wheel or arguments.baseline_wheel) and not arguments.user_file:
        parser.error("--wheel and --baseline-wheel require --user-file")
    wheel = arguments.wheel.resolve() if arguments.wheel is not None else None
    baseline = arguments.baseline_wheel
    if baseline is not None:
        baseline = baseline.resolve()
    for artifact in (wheel, baseline):
        if artifact is not None and not artifact.is_file():
            parser.error(f"wheel not found: {artifact}")
    checkers = arguments.checkers or [
        checker for checker in CHECKERS if available(checker)
    ]
    if not checkers:
        parser.error("no type checkers available")
    if missing := [checker for checker in checkers if not available(checker)]:
        parser.error(f"requested checkers not installed: {', '.join(missing)}")
    try:
        if arguments.user_file:
            measure_user_files(arguments.repeats, checkers, wheel, baseline)
        else:
            measure_synthetic(arguments.kinds, arguments.repeats, checkers)
    except (OSError, RuntimeError, subprocess.CalledProcessError) as error:
        sys.exit(str(error))


if __name__ == "__main__":
    main()
