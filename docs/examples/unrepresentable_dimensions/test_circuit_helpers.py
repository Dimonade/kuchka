"""Tests for circuit_helpers.py.

This directory is documentation, not part of the installed `kuchka` package, so
`circuit_helpers` is imported by adding this directory to `sys.path`, not through a
package import.

Run with `pytest docs/examples/unrepresentable_dimensions` from the repository root,
or `pytest` from inside this directory.
"""

from __future__ import annotations

import sys
from decimal import Decimal
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))

import pytest
from circuit_helpers import melts_fuse
from circuit_helpers import parallel
from circuit_helpers import series

from kuchka import Ampere
from kuchka import Kiloampere
from kuchka import Milliampere
from kuchka import Millisecond
from kuchka import Ohm
from kuchka import Resistance
from kuchka import Second


def test_parallel_of_two_equal_resistors_halves_the_value() -> None:
    assert parallel(Ohm(100), Ohm(100)) == Ohm(50)


def test_parallel_of_two_unequal_resistors() -> None:
    assert parallel(Ohm(60), Ohm(30)) == Ohm(20)


def test_parallel_of_three_resistors() -> None:
    assert parallel(Ohm(10), Ohm(20), Ohm(20)) == Ohm(5)


def test_parallel_of_a_single_resistor_is_itself() -> None:
    assert parallel(Ohm(42)) == Ohm(42)


def test_parallel_result_is_a_resistance() -> None:
    assert isinstance(parallel(Ohm(60), Ohm(30)), Resistance)


def test_parallel_with_no_resistors_raises_zero_division_error() -> None:
    with pytest.raises(ZeroDivisionError):
        parallel()


def test_parallel_with_a_short_circuit_raises_zero_division_error() -> None:
    with pytest.raises(ZeroDivisionError):
        parallel(Ohm(0), Ohm(100))


def test_series_of_resistors_is_ordinary_addition() -> None:
    assert series(Ohm(60), Ohm(30)) == Ohm(90)


def test_series_of_a_single_resistor_is_itself() -> None:
    assert series(Ohm(42)) == Ohm(42)


def test_series_with_no_resistors_is_zero() -> None:
    assert series() == Ohm(0)


def test_parallel_scale_is_exact_not_approximate() -> None:
    """Two equal resistors of any magnitude halve exactly, not to 28 rounded digits."""
    assert parallel(Ohm(Decimal("3.3")), Ohm(Decimal("3.3"))) == Ohm(Decimal("1.65"))


def test_a_fault_at_the_melting_energy_melts_the_fuse() -> None:
    assert melts_fuse(Ampere(100), Second(1), Decimal(10_000))


def test_a_fault_below_the_melting_energy_spares_the_fuse() -> None:
    assert not melts_fuse(Ampere(100), Millisecond(999), Decimal(10_000))


def test_the_prefix_of_the_inputs_does_not_matter() -> None:
    fuse = Decimal(10_000)
    assert melts_fuse(Kiloampere(2), Millisecond(5), fuse)
    assert melts_fuse(Milliampere(2_000_000), Second(Decimal("0.005")), fuse)


def test_the_energy_is_the_square_of_the_current() -> None:
    fuse = Decimal(10_000)
    assert not melts_fuse(Ampere(50), Second(2), fuse)  # 5000 A2s
    assert melts_fuse(Ampere(100), Second(1), fuse)  # 4x the energy for 2x the current
