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

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "src"))

from tests.support import containers
from tests.support.generator import GENERATOR
from tests.support.static_checkers import CHECKERS
from tests.support.static_checkers import TY_CONFIG

GENERATOR.MAX_OVERLOADS_PER_SET = sys.maxsize
"""The measurement goes past the limit the tool keeps, which is what it is for."""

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


USER_FILES = {
    "quantities": """\
from kuchka import Ampere, Ohm, Volt

v, i, r = Volt(5), Ampere(1), Ohm(5)
a, b, c, d, e = v * i, v / r, v / i, Volt(1) / i, v + v
""",
    "uncertain": """\
from kuchka import Ampere, Ohm, Volt
from kuchka.uncertainty import plus_minus

v = plus_minus(Volt(5), Volt(1))
i = plus_minus(Ampere(1), Ampere(1))
r = plus_minus(Ohm(5), Ohm(1))
a, b, c, d, e = v * i, v / r, v / i, Volt(1) / i, v + v
""",
}
"""The same program on quantities and on `Uncertain`: the difference is the module."""


def measure_user_files(repeats: int) -> None:
    """Print the cold and warm time of each checker on the two user files."""
    commands = {
        "ty": ["ty", "check"],
        "mypy": [sys.executable, "-m", "mypy", "--strict"],
        "pyright": ["pyright", "--pythonpath", sys.executable],
        "pyrefly": ["pyrefly", "check"],
    }
    print("| Checker | Run | quantities (s) | uncertain (s) |")
    print("| --- | --- | ---: | ---: |")
    with tempfile.TemporaryDirectory(dir=ROOT) as temporary:
        directory = Path(temporary)
        for name, text in USER_FILES.items():
            (directory / f"{name}.py").write_text(text, encoding="utf-8")
        for checker, command in commands.items():
            if checker != "mypy" and shutil.which(checker) is None:
                continue
            cold = ["--no-incremental"] if checker == "mypy" else []
            warm = [("warm", [])] if checker == "mypy" else []
            for label, flags in [("cold", cold), *warm]:
                times = []
                for name in USER_FILES:
                    call = [*command, *flags, str(directory / f"{name}.py")]
                    best = float("inf")
                    # the first warm run fills the cache, and best-of drops it
                    for _ in range(repeats + (label == "warm")):
                        start = time.perf_counter()
                        subprocess.run(call, capture_output=True, check=False)  # noqa: S603
                        best = min(best, time.perf_counter() - start)
                    times.append(best)
                print(f"| {checker} | {label} | {times[0]:.2f} | {times[1]:.2f} |")


def main() -> None:
    """Print the environment and the table."""
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--kinds", type=int, nargs="+", default=list(DEFAULT_KINDS))
    parser.add_argument("--repeats", type=int, default=DEFAULT_REPEATS)
    parser.add_argument(
        "--user-file",
        action="store_true",
        help="time a user file on quantities and on `Uncertain` instead",
    )
    arguments = parser.parse_args()
    if arguments.user_file:
        measure_user_files(arguments.repeats)
        return
    checkers = [
        checker
        for checker in CHECKERS
        if checker == "mypy" or shutil.which(checker) is not None
    ]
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
