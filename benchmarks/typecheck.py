"""Type-checker cost of the overloads generated on a container.

mypy compares the overloads of one method pairwise, so the time to check the module
that defines them grows with the square of their number; pyright and ty do not.
`tools/generate_overloads.py` therefore refuses a method with more than
`MAX_OVERLOADS_PER_SET` overloads, and this script measures what that limit stands for.

For each size it writes the box container of the tests with that many quantity types
declared, runs each checker on the module from a cold cache, and prints the number of
overloads of the largest method and the time of the run, best of a few.
The first row declares a single type, so it is the cost of loading `kuchka` and
nothing else, which every other row contains.

    uv run python benchmarks/typecheck.py
    uv run python benchmarks/typecheck.py --kinds 5 10 20 40 --repeats 3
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

DEFAULT_KINDS = (1, 8, 16, 24, 32, 48)
DEFAULT_REPEATS = 3


def declare(kinds: int, directory: Path) -> tuple[Path, int]:
    """Write the box declared for `kinds` types; return its path and its largest set."""
    names = tuple(cls.__name__ for cls in GENERATOR.linear_types())[:kinds]
    spec = GENERATOR.Container(
        module=containers.MODULE,
        name="Box",
        kinds=names,
        operands=names,
        with_containers=True,
        with_quantities=True,
    )
    types = GENERATOR.linear_types()
    largest = max(
        (
            len(lines)
            for lines in GENERATOR.container_declarations(spec, types).values()
        ),
        default=0,
    )
    path = containers.write(directory)
    changed = GENERATOR.generate([spec])
    path.write_text(changed[path], encoding="utf-8")
    return path, largest // 2


def run(checker: str, path: Path, directory: Path) -> float:
    """Return the seconds one cold run of `checker` on `path` takes."""
    commands = {
        "ty": ["ty", "check", "--python", sys.prefix, "--config-file", str(TY_CONFIG)],
        "mypy": [sys.executable, "-m", "mypy", "--strict", "--no-incremental"],
        "pyright": ["pyright", "--pythonpath", sys.executable],
    }
    command = commands[checker]
    environment = {**os.environ, "PYTHONPATH": str(directory)}
    start = time.perf_counter()
    subprocess.run(  # noqa: S603
        [*command, str(path)],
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


def main() -> None:
    """Print the environment and the table."""
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--kinds", type=int, nargs="+", default=list(DEFAULT_KINDS))
    parser.add_argument("--repeats", type=int, default=DEFAULT_REPEATS)
    arguments = parser.parse_args()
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
    header = "| Types declared | Overloads in the largest method |"
    rows = [header + "".join(f" {name} (s) |" for name in checkers)]
    rows.append("| ---: | ---: |" + " ---: |" * len(checkers))
    with tempfile.TemporaryDirectory() as temporary:
        directory = Path(temporary)
        for kinds in arguments.kinds:
            path, largest = declare(kinds, directory)
            times = [
                min(run(checker, path, directory) for _ in range(arguments.repeats))
                for checker in checkers
            ]
            rows.append(
                f"| {kinds} | {largest} |" + "".join(f" {t:.2f} |" for t in times)
            )
    print("\n".join(rows))


if __name__ == "__main__":
    main()
