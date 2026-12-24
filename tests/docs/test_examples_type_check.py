"""Every held checker accepts the documented examples.

The modules a reader copies from `docs/examples` are the use of the API that the
documentation shows, so each checker is run on them as a reader would run it: strictly,
and apart from the configuration of this project. The tests beside the modules misuse
the library on purpose and are left to the run of the tests.
"""

from __future__ import annotations

import json
import re
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

from tests.support.static_checkers import CHECKERS
from tests.support.static_checkers import TY_CONFIG
from tests.support.static_checkers import pyrefly_command
from tests.support.static_checkers import require_or_skip

_EXAMPLES = Path(__file__).parents[2] / "docs" / "examples"
EXAMPLES = sorted(path.name for path in _EXAMPLES.iterdir() if path.is_dir())

_UNSUPPORTED_CONVERTER = ("config_migration", "settings_attrs.py")


def _known_gaps(checker: str) -> set[tuple[str, str]]:
    """Return the modules that `checker` wrongly refuses, as (example, file).

    Each has a row in docs/concepts/tooling_guarantees.md. A module that is listed
    and then accepted fails the test, so that the entry and its row are removed.
    """
    return {_UNSUPPORTED_CONVERTER} if checker == "mypy" else set()


def _command(checker: str, files: list[str], workspace: Path) -> list[str]:
    if checker == "mypy":
        return [sys.executable, "-m", "mypy", "--strict", *files]
    if checker == "ty":
        return [
            "ty",
            "check",
            "--config-file",
            str(TY_CONFIG),
            "--python",
            sys.prefix,
            "--extra-search-path",
            ".",
            *files,
        ]
    if checker == "pyright":
        config = {"typeCheckingMode": "strict", "enableTypeIgnoreComments": True}
        (workspace / "pyrightconfig.json").write_text(json.dumps(config))
        return ["pyright", "--pythonpath", sys.executable, *files]
    return pyrefly_command("--search-path", ".", *files)


@pytest.mark.parametrize("example", EXAMPLES)
@pytest.mark.parametrize("checker", CHECKERS)
def test_the_checker_accepts_the_example(
    checker: str, example: str, tmp_path: Path
) -> None:
    require_or_skip(checker)
    workspace = tmp_path / example
    shutil.copytree(_EXAMPLES / example, workspace)
    files = sorted(
        path.name
        for path in workspace.glob("*.py")
        if not path.name.startswith("test_")
    )
    result = subprocess.run(
        _command(checker, files, workspace),
        capture_output=True,
        text=True,
        check=False,
        cwd=workspace,
    )
    known = {name for where, name in _known_gaps(checker) if where == example}
    if not known:
        assert result.returncode == 0, result.stdout
        return
    refused = set(re.findall(r"^(\S+?\.py):\d+: error:", result.stdout, re.MULTILINE))
    assert refused == known, result.stdout
