"""Uncertainty stays out of the library until a program imports it, and stays light."""

from __future__ import annotations

import subprocess
import sys

import pytest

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

NOT_LOADED_BY_EXACT_ARRAYS = """
import sys

import kuchka.numpy
from kuchka.numpy import QuantityArray, Trace

assert not hasattr(kuchka.numpy, "UncertainArray")
assert "kuchka.uncertainty" not in sys.modules
assert "kuchka.numpy._uncertain_array_operators" not in sys.modules

from kuchka.numpy.uncertain_array import UncertainArray

assert "kuchka.uncertainty" in sys.modules
assert "kuchka.numpy._uncertain_array_operators" in sys.modules
"""


NOT_LOADED_BY_WIRE = """
import sys

from kuchka import Voltage, Volt, wire

wire.load("5 V", Voltage)
wire.to_dict(Volt(5))
assert "kuchka.uncertainty" not in sys.modules, "uncertainty imported by wire"
assert "kuchka.internal.uncertain_wire" not in sys.modules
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


def test_exact_arrays_do_not_load_uncertainty() -> None:
    pytest.importorskip("numpy")
    _run(NOT_LOADED_BY_EXACT_ARRAYS)


def test_plain_quantities_cross_the_wire_without_uncertainty() -> None:
    _run(NOT_LOADED_BY_WIRE)
