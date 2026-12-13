"""A power level and the power it describes agree, whatever the level."""

from __future__ import annotations

from decimal import Decimal
from typing import TYPE_CHECKING

from hypothesis import given
from hypothesis import strategies as st

from kuchka import PowerLevel
from kuchka.units import logarithmic
from kuchka.units.mechanics import power_level

if TYPE_CHECKING:
    from fractions import Fraction

LEVELS = st.fractions(min_value=-200, max_value=200, max_denominator=1000)
PRECISION = logarithmic.Decibel(Decimal("1e-20"))


@given(LEVELS)
def test_a_level_survives_the_trip_through_power(level: Fraction) -> None:
    start = power_level.DecibelMilliwatt(level)
    assert PowerLevel.from_power(start.to_power()).is_close(start, tolerance=PRECISION)


@given(LEVELS, LEVELS)
def test_a_gain_on_a_level_is_a_ratio_of_powers(
    level: Fraction, gain: Fraction
) -> None:
    start = power_level.DecibelWatt(level)
    shifted = start + logarithmic.Decibel(gain)
    assert shifted - start == logarithmic.Decibel(gain)


@given(LEVELS)
def test_the_units_agree_exactly(level: Fraction) -> None:
    assert power_level.DecibelWatt(level - 30) == power_level.DecibelMilliwatt(level)
