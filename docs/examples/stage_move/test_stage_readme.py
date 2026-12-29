"""The code excerpts in the README are code of the modules, so they cannot drift."""

from __future__ import annotations

import re
from pathlib import Path

HERE = Path(__file__).parent
MINIMUM_BLOCKS = 5
README = (HERE / "README.md").read_text(encoding="utf-8")


def _normal(text: str) -> str:
    """Drop whitespace and trailing commas, which a formatter is free to change."""
    return re.sub(r",(?=[)\]}])", "", re.sub(r"\s+", "", text))


SOURCES = [
    _normal(path.read_text(encoding="utf-8"))
    for path in HERE.glob("*.py")
    if not path.name.startswith("test_")
]
BLOCKS = re.findall(r"^```python\n(.*?)^```", README, re.DOTALL | re.MULTILINE)
SPEC = _normal((HERE / "stage_spec.toml").read_text(encoding="utf-8"))
SPEC_BLOCKS = re.findall(r"^```toml\n(.*?)^```", README, re.DOTALL | re.MULTILINE)


def test_the_readme_shows_excerpts_of_the_modules() -> None:
    assert len(BLOCKS) >= MINIMUM_BLOCKS


def test_every_python_excerpt_is_code_of_a_module() -> None:
    missing = [
        block
        for block in BLOCKS
        if not any(_normal(block) in source for source in SOURCES)
    ]
    assert not missing, missing


def test_every_toml_excerpt_is_text_of_the_spec() -> None:
    assert SPEC_BLOCKS
    assert all(_normal(block) in SPEC for block in SPEC_BLOCKS)


def test_the_output_in_the_readme_is_what_the_demo_prints() -> None:
    import subprocess  # noqa: PLC0415 -- only this test runs the demo
    import sys  # noqa: PLC0415

    printed = subprocess.run(  # noqa: S603
        [sys.executable, str(HERE / "demo.py")],
        capture_output=True,
        text=True,
        check=True,
        cwd=HERE,
    ).stdout
    refused = printed.split("What the stage refuses:", 1)[1].strip()
    assert refused in README
