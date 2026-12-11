"""The same cases on several interpreters, as one Markdown table.

Runs `construction.py --json` once per Python version, each in an environment of its
own outside the repository, so that the project environment is left as it is, and
prints the microseconds per sample of every case side by side.
The versions are `uv` interpreters, installed on the first run.

    uv run python benchmarks/matrix.py 3.11 3.12 3.13
"""

from __future__ import annotations

import json
import os
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).parent
ROOT = HERE.parent
DEFAULT_VERSIONS = ("3.11", "3.12", "3.13")


def measure(version: str) -> dict[str, object]:
    """Return the JSON of `construction.py` run under Python `version`."""
    environment = Path(tempfile.gettempdir()) / f"kuchka-benchmark-{version}"
    completed = subprocess.run(  # noqa: S603 -- a fixed command line and a version
        [  # noqa: S607 -- `uv` is looked up on the path, as a user runs it
            "uv",
            "run",
            "--python",
            version,
            "--no-dev",
            "--extra",
            "pydantic",
            "python",
            str(HERE / "construction.py"),
            "--json",
        ],
        check=True,
        capture_output=True,
        text=True,
        cwd=ROOT,
        env={**os.environ, "UV_PROJECT_ENVIRONMENT": str(environment)},
    )
    return json.loads(completed.stdout.splitlines()[-1])  # type: ignore[no-any-return]


def main() -> None:
    """Measure every version and print the Markdown table."""
    versions = tuple(sys.argv[1:]) or DEFAULT_VERSIONS
    measured = {version: measure(version) for version in versions}
    for version, data in measured.items():
        environment = data["environment"]
        print(f"- Python {version}: {environment['python']}, {environment['loop']}")  # type: ignore[index]
    print()
    print("| Case | " + " | ".join(f"{version}" for version in versions) + " |")
    print("| --- | " + " | ".join("---:" for _ in versions) + " |")
    labels = [row["label"] for row in measured[versions[0]]["results"]]  # type: ignore[index, union-attr]
    for label in labels:
        cells = []
        for version in versions:
            rows = {row["label"]: row for row in measured[version]["results"]}  # type: ignore[index, union-attr]
            row = rows.get(label)
            cells.append("-" if row is None else f"{row['us_per_sample']:.3f}")
        print(f"| {label} | " + " | ".join(cells) + " |")


if __name__ == "__main__":
    main()
