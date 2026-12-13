"""A voltage level is a point on a logarithmic scale against a reference voltage."""

from __future__ import annotations

from decimal import Decimal
from decimal import localcontext
from fractions import Fraction

import pytest

from kuchka import Decibel
from kuchka import IncompatibleDimensionError
from kuchka import InvalidConversionError
from kuchka import InvalidMeasurementError
from kuchka import MeasurementError
from kuchka import PowerLevel
from kuchka import UnknownUnitError
from kuchka import VoltageLevel
from kuchka import parse
from kuchka.internal.constants import DBU_IN_DBV
from kuchka.units import logarithmic
from kuchka.units.electromagnetics import resistance
from kuchka.units.electromagnetics import voltage
from kuchka.units.electromagnetics import voltage_level as vl
from kuchka.units.mechanics import power
from kuchka.units.mechanics import power_level as pl

TOLERANCE = logarithmic.Decibel(Decimal("1e-20"))


def test_the_exact_units_differ_by_exact_offsets() -> None:
    assert vl.DecibelMillivolt(60) == vl.DecibelVolt(0)
    assert vl.DecibelMicrovolt(120) == vl.DecibelVolt(0)
    assert vl.DecibelMicrovolt(60) == vl.DecibelMillivolt(0)
    assert vl.DecibelVolt(0).value_in(vl.DECIBEL_MICROVOLT) == Fraction(120)


def test_a_level_displays_in_the_unit_it_was_made_in() -> None:
    assert repr(vl.DecibelVolt(-10)) == "-10 dBV"
    assert repr(vl.DecibelMillivolt(15)) == "15 dBmV"
    assert repr(vl.DecibelMicrovolt(66)) == "66 dBµV"
    assert repr(vl.DecibelUnloaded(4)) == "4 dBu"
    assert repr(vl.DecibelVolt(0).to(vl.DECIBEL_MICROVOLT)) == "120 dBµV"


def test_the_decibel_unloaded_offset_is_the_logarithm_of_0_6() -> None:
    with localcontext() as context:
        context.prec = 120
        expected = Decimal("0.6").log10() * 10
    assert abs(Fraction(expected) - DBU_IN_DBV) < Fraction(1, 10**100)
    assert vl.DECIBEL_UNLOADED.offset == DBU_IN_DBV


def test_the_decibel_unloaded_round_trips_exactly_between_units() -> None:
    level = vl.DecibelUnloaded(4)
    assert level.to(vl.DECIBEL_VOLT).to(vl.DECIBEL_UNLOADED) == level
    assert level.value_in(vl.DECIBEL_UNLOADED) == Fraction(4)


def test_a_voltage_level_is_not_a_power_level() -> None:
    with pytest.raises(InvalidConversionError):
        vl.DecibelVolt(0).to(pl.DECIBEL_WATT)
    with pytest.raises(InvalidConversionError):
        pl.DecibelWatt(0).to(vl.DECIBEL_VOLT)
    with pytest.raises(IncompatibleDimensionError):
        vl.DecibelVolt(0) + pl.DecibelWatt(0)  # type: ignore[operator]
    with pytest.raises(IncompatibleDimensionError):
        vl.DecibelVolt(0) - pl.DecibelWatt(0)  # type: ignore[operator]


def test_a_gain_shifts_a_level_and_a_difference_is_a_gain() -> None:
    assert vl.DecibelMicrovolt(40) + logarithmic.Decibel(20) == (
        vl.DecibelMicrovolt(60)
    )
    assert vl.DecibelMicrovolt(66) - vl.DecibelMicrovolt(58.5) == (
        logarithmic.Decibel(7.5)
    )


def test_two_voltage_levels_do_not_add() -> None:
    with pytest.raises(MeasurementError, match="two `VoltageLevel` values"):
        vl.DecibelVolt(0) + vl.DecibelVolt(0)  # type: ignore[operator]


def test_conversion_to_voltage_is_exact_for_whole_decades() -> None:
    assert vl.DecibelVolt(20).to_voltage() == voltage.Volt(10)
    assert vl.DecibelVolt(0).to_voltage() == voltage.Volt(1)
    assert vl.DecibelVolt(-20).to_voltage() == voltage.Millivolt(100)
    assert vl.DecibelMicrovolt(0).to_voltage() == voltage.Microvolt(1)
    assert repr(vl.DecibelVolt(20).to_voltage()) == "10 V"


def test_the_voltage_of_a_level_round_trips_to_working_precision() -> None:
    start = vl.DecibelUnloaded(Fraction(7, 3))
    back = VoltageLevel.from_voltage(start.to_voltage())
    assert back.is_close(start, tolerance=TOLERANCE)


def test_a_voltage_has_a_level_in_decibel_volts() -> None:
    level = VoltageLevel.from_voltage(voltage.Millivolt(1))
    assert level == vl.DecibelMillivolt(0)
    assert repr(level) == "-60 dBV"


@pytest.mark.parametrize("volts", [0, -1], ids=["zero", "negative"])
def test_a_voltage_of_zero_or_less_has_no_level(volts: int) -> None:
    with pytest.raises(InvalidMeasurementError, match="positive Voltage"):
        VoltageLevel.from_voltage(voltage.Volt(volts))


def test_only_a_voltage_has_a_level() -> None:
    with pytest.raises(TypeError, match="VoltageLevel is made from a Voltage"):
        VoltageLevel.from_voltage(power.Watt(1))  # type: ignore[arg-type]


def test_a_level_beyond_the_range_of_decimal_is_refused() -> None:
    with pytest.raises(InvalidMeasurementError, match="outside the range"):
        vl.DecibelVolt(10**30).to_voltage()


def test_zero_dbu_is_a_milliwatt_in_600_ohms() -> None:
    level = vl.DecibelUnloaded(0).to_power_level(into=resistance.Ohm(600))
    assert level.is_close(pl.DecibelMilliwatt(0), tolerance=TOLERANCE)


def test_a_volt_in_50_ohms_is_about_13_dbm() -> None:
    level = vl.DecibelVolt(0).to_power_level(into=resistance.Ohm(50))
    assert level.is_close(pl.DecibelMilliwatt(13.0103), tolerance=Decibel(0.0001))


def test_a_resistance_of_a_whole_decade_converts_exactly() -> None:
    assert vl.DecibelVolt(0).to_power_level(into=resistance.Ohm(100)) == (
        pl.DecibelWatt(-20)
    )
    assert vl.DecibelVolt(0).to_power_level(into=resistance.Ohm(1)) == (
        pl.DecibelWatt(0)
    )


def test_the_power_level_agrees_with_the_linear_quantities() -> None:
    level = vl.DecibelMillivolt(37)
    load = resistance.Ohm(75)
    by_level = level.to_power_level(into=load).to_power()
    volts = level.to_voltage()
    by_arithmetic = (volts * volts) / load
    assert by_level.is_close(by_arithmetic, tolerance=power.Picowatt(1))


def test_the_bridge_round_trips() -> None:
    level = vl.DecibelUnloaded(Fraction(11, 3))
    load = resistance.Ohm(600)
    back = VoltageLevel.from_power_level(level.to_power_level(into=load), into=load)
    assert back.is_close(level, tolerance=TOLERANCE)


def test_a_power_level_makes_a_voltage_level_through_a_resistance() -> None:
    level = VoltageLevel.from_power_level(
        pl.DecibelMilliwatt(0), into=resistance.Ohm(50)
    )
    assert level.is_close(vl.DecibelVolt(-13.0103), tolerance=Decibel(0.0001))


@pytest.mark.parametrize("ohms", [0, -50], ids=["zero", "negative"])
def test_a_load_has_to_be_positive(ohms: int) -> None:
    load = resistance.Ohm(ohms)
    with pytest.raises(InvalidMeasurementError, match="positive resistance"):
        vl.DecibelVolt(0).to_power_level(into=load)
    with pytest.raises(InvalidMeasurementError, match="positive resistance"):
        VoltageLevel.from_power_level(pl.DecibelWatt(0), into=load)


def test_the_load_is_a_resistance() -> None:
    with pytest.raises(TypeError, match="is a Resistance"):
        vl.DecibelVolt(0).to_power_level(into=50)  # type: ignore[arg-type]
    with pytest.raises(TypeError, match="is a Resistance"):
        VoltageLevel.from_power_level(pl.DecibelWatt(0), into=voltage.Volt(50))  # type: ignore[arg-type]


def test_the_bridge_takes_a_power_level() -> None:
    with pytest.raises(TypeError, match="made from a PowerLevel"):
        VoltageLevel.from_power_level(vl.DecibelVolt(0), into=resistance.Ohm(50))  # type: ignore[arg-type]
    with pytest.raises(TypeError, match="made from a PowerLevel"):
        VoltageLevel.from_power_level(power.Watt(1), into=resistance.Ohm(50))  # type: ignore[arg-type]
    assert isinstance(
        vl.DecibelVolt(0).to_power_level(into=resistance.Ohm(50)), PowerLevel
    )


@pytest.mark.parametrize(
    ("text", "expected"),
    [
        ("-10 dBV", vl.DecibelVolt(-10)),
        ("-10dBV", vl.DecibelVolt(-10)),
        ("0 dB(V)", vl.DecibelVolt(0)),
        ("15 dBmV", vl.DecibelMillivolt(15)),
        ("66 dBµV", vl.DecibelMicrovolt(66)),
        ("66 dBuV", vl.DecibelMicrovolt(66)),
        ("66 dB(uV)", vl.DecibelMicrovolt(66)),
        ("66 decibel microvolts", vl.DecibelMicrovolt(66)),
        ("4 dBu", vl.DecibelUnloaded(4)),
        ("4 decibel-unloaded", vl.DecibelUnloaded(4)),
    ],
)
def test_a_level_parses_from_its_spellings(text: str, expected: VoltageLevel) -> None:
    assert parse(text, VoltageLevel) == expected


@pytest.mark.parametrize("text", ["3 dBv", "3 dBM", "3 dBU", "3 dB", "3 dBm"])
def test_an_ambiguous_or_foreign_spelling_is_refused(text: str) -> None:
    with pytest.raises(UnknownUnitError):
        parse(text, VoltageLevel)


def test_the_unit_table_holds_the_four_units() -> None:
    assert set(vl.VOLTAGE_LEVEL_UNITS) == {"dBV", "dBmV", "dBµV", "dBu"}


def test_a_resistance_beyond_the_range_of_float_has_a_logarithm() -> None:
    load = resistance.Ohm(10**400)
    assert vl.DecibelVolt(0).to_power_level(into=load) == pl.DecibelWatt(-4000)
