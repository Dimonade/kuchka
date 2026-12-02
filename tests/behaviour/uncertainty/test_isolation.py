"""Uncertainty stays out of the library until a program imports it, and stays light."""

from __future__ import annotations

import subprocess
import sys

NOT_LOADED_BY_KUCHKA = """
import sys
import kuchka
import kuchka.units

assert "kuchka.uncertainty" not in sys.modules, "uncertainty imported by kuchka"
assert not hasattr(kuchka, "Uncertain") and not hasattr(kuchka, "plus_minus")

import kuchka.uncertainty

assert "kuchka.uncertainty" in sys.modules
"""

NO_THIRD_PARTY_DEPENDENCY = """
import sys
import kuchka.uncertainty

heavy = ("pydantic", "msgspec", "attrs", "numpy", "uncertainties")
loaded = [name for name in heavy if name in sys.modules]
assert not loaded, f"uncertainty imported {loaded}"
"""


def _run(program: str) -> None:
    result = subprocess.run(
        [sys.executable, "-c", program], capture_output=True, text=True, check=False
    )
    assert result.returncode == 0, result.stderr


def test_the_module_is_imported_only_when_a_program_asks_for_it() -> None:
    _run(NOT_LOADED_BY_KUCHKA)


def test_the_module_needs_no_third_party_library() -> None:
    _run(NO_THIRD_PARTY_DEPENDENCY)
