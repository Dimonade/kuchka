"""The same cases on several interpreters, or against a release, as a Markdown table.

Runs `construction.py --json` in an environment of its own outside the repository, so
that the project environment is left as it is, and prints the microseconds per sample
of every case side by side, best of the repeats, lower is faster.

    uv run python benchmarks/matrix.py 3.11 3.12 3.13
    uv run python benchmarks/matrix.py 3.11 --against 0.2.0

The first puts the interpreters side by side, with the change from the first to each of
the others.
The second sets a released `kuchka`, installed from the index into an environment of
its own, against this tree, on one interpreter, with the change from the release to the
tree.
Both print where the `kuchka` that was measured was imported from, since a release that
was shadowed by the working tree measures the tree twice, and the run is refused then.
The interpreters are `uv` interpreters, installed on the first run.
"""

from __future__ import annotations

import argparse
import json
import os
import subprocess
import sys
import tempfile
from pathlib import Path
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from collections.abc import Sequence

HERE = Path(__file__).parent
ROOT = HERE.parent
DEFAULT_VERSIONS = ("3.11", "3.12", "3.13")
SCRIPT = HERE / "construction.py"


def _run(
    command: Sequence[str],
    *,
    cwd: Path,
    drop: Sequence[str] = (),
    add: dict[str, str] | None = None,
) -> dict[str, object]:
    """Return the JSON `construction.py` printed when `command` runs it."""
    environment = {key: value for key, value in os.environ.items() if key not in drop}
    environment.update(add or {})
    completed = subprocess.run(  # noqa: S603 -- a fixed command line and a version
        command,
        check=True,
        capture_output=True,
        text=True,
        cwd=cwd,
        env=environment,
    )
    return json.loads(completed.stdout.splitlines()[-1])  # type: ignore[no-any-return]


def measure_tree(version: str) -> dict[str, object]:
    """Return the results of this tree under Python `version`.

    The environment is kept in the temporary directory, so that the one of the project
    is left as it is.
    """
    project = Path(tempfile.gettempdir()) / f"kuchka-benchmark-{version}"
    return _run(
        [
            "uv",
            "run",
            "--python",
            version,
            "--no-dev",
            "--extra",
            "pydantic",
            "python",
            str(SCRIPT),
            "--json",
        ],
        cwd=ROOT,
        drop=("PYTHONPATH",),
        add={"UV_PROJECT_ENVIRONMENT": str(project)},
    )


def measure_release(version: str, release: str) -> dict[str, object]:
    """Return the results of the release `release` of `kuchka` under Python `version`.

    It runs from a directory outside the repository, without `PYTHONPATH` and without
    the project, so that nothing but the index can provide `kuchka`.
    """
    with tempfile.TemporaryDirectory() as directory:
        data = _run(
            [
                "uv",
                "run",
                "--python",
                version,
                "--no-project",
                "--isolated",
                "--with",
                f"kuchka=={release}",
                "--with",
                "pydantic",
                "python",
                str(SCRIPT),
                "--json",
            ],
            cwd=Path(directory),
            drop=("PYTHONPATH", "UV_PROJECT_ENVIRONMENT"),
        )
    imported = Path(str(data["environment"]["kuchka"]))  # type: ignore[index]
    if ROOT in imported.parents:
        msg = (
            f"the release {release} was shadowed by the working tree: kuchka was "
            f"imported from {imported}. Look for a PYTHONPATH, an `.envrc`, or an "
            "editable install that puts the repository first."
        )
        raise SystemExit(msg)
    return data


def _rows(data: dict[str, object]) -> dict[str, float]:
    """Return the microseconds per sample of each case, by label."""
    return {
        row["label"]: row["us_per_sample"]
        for row in data["results"]  # type: ignore[attr-defined]
    }


def render(
    headers: Sequence[str],
    columns: Sequence[dict[str, float]],
    *,
    change_from: int = 0,
    change_names: Sequence[str] = (),
) -> str:
    """Return the table: a column of microseconds per sample for each of `columns`.

    After them come the changes of every column but `change_from` from that one, in
    percent, where a negative change is faster.
    """
    others = [i for i in range(len(columns)) if i != change_from]
    names = list(change_names) or [
        f"{headers[i]} vs {headers[change_from]}" for i in others
    ]
    lines = [
        "| Case | "
        + " | ".join(f"{header} (us/sample)" for header in headers)
        + " | "
        + " | ".join(names)
        + " |",
        "| --- | "
        + " | ".join("---:" for _ in headers)
        + " | "
        + " | ".join("---:" for _ in others)
        + " |",
    ]
    for label in max(columns, key=len):
        cells = []
        for column in columns:
            value = column.get(label)
            cells.append("-" if value is None else f"{value:.3f}")
        base = columns[change_from].get(label)
        changes = []
        for i in others:
            value = columns[i].get(label)
            changes.append(
                "-"
                if value is None or base is None
                else f"{(value / base - 1) * 100:+.0f}%"
            )
        lines.append(
            f"| {label} | " + " | ".join(cells) + " | " + " | ".join(changes) + " |"
        )
    return "\n".join(lines)


def main() -> None:
    """Measure what was asked for and print the Markdown table."""
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument(
        "versions", nargs="*", help="Python versions, as `uv` names them"
    )
    parser.add_argument(
        "--against",
        metavar="RELEASE",
        help="set this release of kuchka against this tree, on the first version",
    )
    arguments = parser.parse_args()
    if arguments.against:
        version = (arguments.versions or [DEFAULT_VERSIONS[0]])[0]
        release = measure_release(version, arguments.against)
        tree = measure_tree(version)
        for name, data in ((arguments.against, release), ("this tree", tree)):
            environment = data["environment"]
            print(
                f"- {name}: Python {environment['python']}, kuchka from "  # type: ignore[index]
                f"{environment['kuchka']}, {environment['loop']}"  # type: ignore[index]
            )
        print()
        print(
            render(
                [arguments.against, "this tree"],
                [_rows(release), _rows(tree)],
                change_names=["change"],
            )
        )
        return
    versions = tuple(arguments.versions) or DEFAULT_VERSIONS
    measured = {version: measure_tree(version) for version in versions}
    for version, data in measured.items():
        environment = data["environment"]
        print(f"- Python {version}: {environment['python']}, {environment['loop']}")  # type: ignore[index]
    print()
    print(render(list(versions), [_rows(measured[version]) for version in versions]))


if __name__ == "__main__":
    sys.exit(main())
