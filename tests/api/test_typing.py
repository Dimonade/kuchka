"""Confirmation that the static-typing is working.

``tests/typing_fixtures/should_fail.py`` contains a mix of lines that must type-check
cleanly and lines that must be rejected by mypy,
each marked with ``# type: ignore[...]``.
Under ``--strict``, an unused ``type: ignore`` is itself an error --
so a clean mypy run against that fixture is only possible if every marked line actually
produced the expected static error *and* nothing else went wrong.
That is what the mypy test checks.
Pyright is held to the same rule, in strict mode with
``reportUnnecessaryTypeIgnoreComment``, since it honours ``# type: ignore`` comments of
any code.
Pyrefly is held on its strict preset with `unused-type-ignore`, which does the same.
Selected uncertainty fixtures also hold ty to its rule-specific ignore comments.
"""

from __future__ import annotations

import json
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

from tests.support import libraries
from tests.support.static_checkers import TY_CONFIG
from tests.support.static_checkers import pyrefly_command
from tests.support.static_checkers import require_or_skip

_FIXTURES = Path(__file__).parent / "typing_fixtures"
FIXTURES: dict[str, tuple[Path, str | None, tuple[str, ...]]] = {
    "should_fail": (_FIXTURES / "should_fail.py", None, ("mypy", "pyright", "pyrefly")),
    "attrs_converter": (
        _FIXTURES / "attrs_converter.py",
        None,
        ("mypy", "pyright", "pyrefly"),
    ),
    "attrs_named_converter": (
        _FIXTURES / "attrs_named_converter.py",
        "attrs",
        ("mypy", "pyright", "pyrefly"),
    ),
    "attrs_field_parser": (
        _FIXTURES / "attrs_field_parser.py",
        "attrs",
        ("mypy", "pyright", "pyrefly", "ty"),
    ),
    "attrs_fields": (
        _FIXTURES / "attrs_fields.py",
        "attrs",
        ("mypy", "pyright", "pyrefly"),
    ),
    "pydantic_fields": (
        _FIXTURES / "pydantic_fields.py",
        "pydantic",
        ("mypy", "pyright", "pyrefly"),
    ),
    "pydantic_constructors": (
        _FIXTURES / "pydantic_constructors.py",
        "pydantic",
        ("mypy", "pyright", "pyrefly"),
    ),
    "wire_mapping": (
        _FIXTURES / "wire_mapping.py",
        None,
        ("mypy", "pyright", "pyrefly"),
    ),
    "arrays": (_FIXTURES / "arrays.py", "numpy", ("mypy", "pyright", "pyrefly")),
    "vectors": (_FIXTURES / "vectors.py", None, ("mypy", "pyright", "pyrefly")),
    "msgspec_fields": (
        _FIXTURES / "msgspec_fields.py",
        "msgspec",
        ("mypy", "pyright", "pyrefly"),
    ),
}
"""Each fixture, the library it needs installed, and the checkers it is held to."""


def _fixture(name: str) -> Path:
    """Return the path of fixture `name`, skipping or failing for a missing library."""
    path, library, _ = FIXTURES[name]
    if library is not None:
        libraries.require_or_skip(library)
    return path


KNOWN_GAPS: dict[tuple[str, str], str] = {
    ("pyrefly", "pydantic_constructors"): (
        "pyrefly types the `__init__` of a pydantic model loosely, so an argument of "
        "another type than the field's is accepted. When this test starts to pass, "
        "remove the entry and the row in docs/concepts/tooling_guarantees.md."
    ),
    ("mypy", "attrs_fields"): (
        "mypy's attrs plugin reads only named functions, types, and lambdas as "
        "converters, so `converter=parse_field(Voltage)` is reported as unsupported "
        "and the `__init__` parameter is `Any`; `FieldParser[Voltage]` is the "
        "spelling mypy reads. When this test starts to pass, mypy reads such "
        "converters: "
        "remove the entry and update docs/concepts/wire_form.md."
    ),
}
"""The fixtures a checker does not hold yet, by (checker, fixture), and why."""


def _for(checker: str) -> list[object]:
    """Return the fixtures that `checker` is held to, a known gap marked `xfail`."""
    params: list[object] = []
    for name, (_, _, checkers) in FIXTURES.items():
        if checker not in checkers:
            continue
        reason = KNOWN_GAPS.get((checker, name))
        marks = [pytest.mark.xfail(strict=True, reason=reason)] if reason else []
        params.append(pytest.param(name, marks=marks))
    return params


for _uncertainty_fixture in (
    "uncertainty_container",
    "uncertainty_propagation",
    "uncertainty_vectors",
    "uncertainty_arrays",
    "uncertainty_wire",
):
    _checkers = FIXTURES["should_fail"][2]
    if _uncertainty_fixture in {"uncertainty_vectors", "uncertainty_arrays"}:
        _checkers += ("ty",)
    FIXTURES[_uncertainty_fixture] = (
        _FIXTURES / f"{_uncertainty_fixture}.py",
        "numpy" if _uncertainty_fixture == "uncertainty_arrays" else None,
        _checkers,
    )


@pytest.mark.parametrize("name", _for("mypy"))
def test_mypy_agrees_with_runtime_on_the_fixture(name: str) -> None:
    require_or_skip("mypy")
    fixture = _fixture(name)
    result = subprocess.run(
        [sys.executable, "-m", "mypy", "--strict", str(fixture)],
        capture_output=True,
        text=True,
        check=False,
    )
    assert result.returncode == 0, (
        "mypy did not cleanly accept/reject exactly the lines the fixture "
        f"expects it to.\n\nstdout:\n{result.stdout}\nstderr:\n{result.stderr}"
    )


@pytest.mark.parametrize("name", _for("pyright"))
def test_pyright_agrees_with_runtime_on_the_fixture(name: str, tmp_path: Path) -> None:
    require_or_skip("pyright")
    fixture = _fixture(name)
    shutil.copy(fixture, tmp_path / fixture.name)
    (tmp_path / "pyrightconfig.json").write_text(
        json.dumps(
            {
                "typeCheckingMode": "strict",
                "reportUnnecessaryTypeIgnoreComment": True,
                "enableTypeIgnoreComments": True,
            }
        )
    )
    result = subprocess.run(
        ["pyright", "--pythonpath", sys.executable, fixture.name],
        capture_output=True,
        text=True,
        check=False,
        cwd=tmp_path,
    )
    assert result.returncode == 0, (
        "pyright did not cleanly accept/reject exactly the lines the fixture "
        f"expects it to.\n\nstdout:\n{result.stdout}\nstderr:\n{result.stderr}"
    )


@pytest.mark.parametrize("name", _for("pyrefly"))
def test_pyrefly_agrees_with_runtime_on_the_fixture(name: str) -> None:
    require_or_skip("pyrefly")
    fixture = _fixture(name)
    result = subprocess.run(
        pyrefly_command("--error", "unused-type-ignore", str(fixture)),
        capture_output=True,
        text=True,
        check=False,
    )
    assert result.returncode == 0, (
        "pyrefly did not cleanly accept/reject exactly the lines the fixture "
        f"expects it to.\n\nstdout:\n{result.stdout}\nstderr:\n{result.stderr}"
    )


@pytest.mark.parametrize("name", _for("ty"))
def test_ty_agrees_with_runtime_on_the_fixture(name: str) -> None:
    require_or_skip("ty")
    fixture = _fixture(name)
    result = subprocess.run(
        [
            "ty",
            "check",
            "--config-file",
            str(TY_CONFIG),
            "--python",
            sys.prefix,
            "--error-on-warning",
            str(fixture),
        ],
        capture_output=True,
        text=True,
        check=False,
    )
    assert result.returncode == 0, (
        "ty did not cleanly accept/reject exactly the lines the fixture "
        f"expects it to.\n\nstdout:\n{result.stdout}\nstderr:\n{result.stderr}"
    )
