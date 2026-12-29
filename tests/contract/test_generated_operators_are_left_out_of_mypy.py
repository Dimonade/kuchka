"""Each generated module of container operators is listed for mypy, and only those.

mypy compares the overloads of a method pairwise, so checking a module of thousands of
them takes minutes, and the project's own run leaves the module's errors out
(`ignore_errors`, which still lets the hand-written container be checked against its
types).
ty and pyright, which are fast on it, check the module.
A container added to `CONTAINERS` without its entry would put minutes into every run,
and an entry left behind would hide a module nobody generates.
"""

from __future__ import annotations

import tomllib
from pathlib import Path

from tests.support.generator import GENERATOR

PYPROJECT = Path(__file__).resolve().parents[2] / "pyproject.toml"


def _left_out() -> set[str]:
    config = tomllib.loads(PYPROJECT.read_text(encoding="utf-8"))
    listed: set[str] = set()
    for override in config["tool"]["mypy"]["overrides"]:
        if not override.get("ignore_errors"):
            continue
        modules = override["module"]
        listed |= {modules} if isinstance(modules, str) else set(modules)
    return listed


def test_the_generated_modules_are_the_ones_mypy_leaves_out() -> None:
    generated = {container.operators for container in GENERATOR.CONTAINERS}
    generated.add(GENERATOR.UNCERTAINTY_OPERATORS)
    assert _left_out() == generated
