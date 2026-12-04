"""The centivolt is a hundredth of a volt, for a wire protocol that counts in it."""

from __future__ import annotations

from fractions import Fraction

import pytest

from kuchka import Voltage
from kuchka import parse
from kuchka.units import CENTIVOLT
from kuchka.units.electromagnetics import voltage


def test_a_centivolt_is_ten_millivolts_and_a_hundredth_of_a_volt() -> None:
    assert voltage.Centivolt(1) == voltage.Millivolt(10)
    assert voltage.Centivolt(100) == voltage.Volt(1)
    assert voltage.Centivolt(1234) == voltage.Volt(Fraction(1234, 100))


def test_a_voltage_is_counted_in_centivolts_exactly() -> None:
    assert voltage.Volt(12.5).value_in(CENTIVOLT) == Fraction(1250)
    assert voltage.Millivolt(5).value_in(CENTIVOLT) == Fraction(1, 2)


def test_a_centivolt_displays_with_its_symbol() -> None:
    assert repr(voltage.Centivolt(1234)) == "1234 cV"
    assert repr(voltage.Volt(12.34).to(CENTIVOLT)) == "1234 cV"


@pytest.mark.parametrize(
    "text", ["1234 cV", "1234cV", "1234 centivolt", "1234 centivolts"]
)
def test_a_centivolt_reads_from_its_spellings(text: str) -> None:
    assert parse(text, Voltage) == voltage.Centivolt(1234)


def test_the_centivolt_is_on_no_auto_scale_ladder() -> None:
    on_a_ladder = {unit for ladder in voltage.VOLTAGE_LADDERS for unit in ladder}
    assert CENTIVOLT not in on_a_ladder
    assert repr(voltage.Volt(0.05).auto_scale()) == "50 mV"
    assert repr(voltage.Millivolt(50).auto_scale()) == "50 mV"


def test_a_voltage_in_centivolts_stays_in_them_when_scaled() -> None:
    assert repr(voltage.Centivolt(5).auto_scale()) == "5 cV"


def test_the_unit_table_holds_the_centivolt() -> None:
    assert voltage.VOLTAGE_UNITS["cV"] is voltage.Centivolt
