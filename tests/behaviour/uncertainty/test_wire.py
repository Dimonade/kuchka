"""The wire form of an `Uncertain`."""

from __future__ import annotations

from types import MappingProxyType
from typing import Any

import pytest

from kuchka import Celsius
from kuchka import Decibel
from kuchka import DecibelMilliwatt
from kuchka import DeltaCelsius
from kuchka import InvalidConversionError
from kuchka import MeasurementError
from kuchka import Millivolt
from kuchka import ParseError
from kuchka import PowerLevel
from kuchka import Proportion
from kuchka import Ratio
from kuchka import Temperature
from kuchka import UnknownUnitError
from kuchka import Volt
from kuchka import Voltage
from kuchka import wire
from kuchka.uncertainty import Uncertain
from kuchka.uncertainty import plus_minus
from kuchka.uncertainty import wire as uncertain_wire
from kuchka.units import DECIBEL_VOLT
from kuchka.units import DECIBEL_WATT

READING = plus_minus(Volt(5), Millivolt(10))


def test_each_part_is_written_in_its_own_unit() -> None:
    assert wire.dump(READING) == "5 V ± 10 mV"
    point = plus_minus(Celsius(20), DeltaCelsius(0.5))
    assert wire.dump(point) == "20 °C ± 0.5 Δ°C"
    assert wire.to_dict(READING) == {
        "value": "5",
        "unit": "V",
        "uncertainty": {"value": "10", "unit": "mV"},
    }


@pytest.mark.parametrize(
    "bad",
    [
        "5 V",
        "5 ± 0.01 V",
        "5 V ± 10",
        "5 V ± ",
        "± 1 V",
        "5 V ± 1 V ± 1 V",
        "5 V +/- 1 V ± 1 V",
        "5 V\0 1 V",
        "5 V ± -1 V",
        "5 V +- 1 V",
        "5 V ± 1 A",
        5,
        Volt(5),
        {"value": "5", "unit": "V"},
        {"value": "5", "unit": "V", "uncertainty": "1 V", "k": 2},
    ],
    ids=repr,
)
def test_what_is_no_reading_is_refused(bad: object) -> None:
    with pytest.raises(MeasurementError):
        uncertain_wire.load(bad, Voltage)


@pytest.mark.parametrize("spread", ["1 V", Volt(1), 1, ["1", "V"]])
def test_mapping_requires_the_uncertainty_to_be_a_mapping(spread: object) -> None:
    data = {"value": "5", "unit": "V", "uncertainty": spread}
    for read in (uncertain_wire.load, uncertain_wire.from_dict):
        with pytest.raises(ParseError, match="must be a mapping"):
            read(data, Voltage)


def test_mapping_accepts_read_only_mappings() -> None:
    data = MappingProxyType(
        {
            "value": "5",
            "unit": "V",
            "uncertainty": MappingProxyType({"value": "10", "unit": "mV"}),
        }
    )
    assert uncertain_wire.from_dict(data, Voltage) == READING


def test_unit_presence_policy_applies_to_both_parts() -> None:
    data = {"value": "0.5", "uncertainty": {"value": "0.1"}}
    with pytest.raises(ParseError, match="the value of"):
        uncertain_wire.load(data, Proportion)
    with pytest.raises(ParseError, match="the uncertainty of"):
        uncertain_wire.load({**data, "unit": "1"}, Proportion)
    assert uncertain_wire.load(data, Proportion, require_unit=False) == plus_minus(
        Ratio(0.5), Ratio(0.1)
    )


def test_the_refusal_names_the_part() -> None:
    with pytest.raises(UnknownUnitError, match="the uncertainty of"):
        uncertain_wire.load("20 °C ± 1 °C", Temperature)
    with pytest.raises(ParseError, match="the value of"):
        uncertain_wire.load("5 ± 1 V", Voltage)


def test_a_reading_of_another_type_is_refused() -> None:
    with pytest.raises(ParseError):
        uncertain_wire.load(READING, Temperature)
    with pytest.raises(ParseError):
        wire.load(READING, Voltage)
    assert uncertain_wire.load(READING, Voltage) is READING


@pytest.mark.parametrize("target", [Uncertain, Uncertain[Voltage], Volt])
def test_the_nominal_quantity_type_has_to_be_named(target) -> None:
    with pytest.raises(TypeError, match="not a quantity type"):
        uncertain_wire.load("5 V ± 1 V", target)


def test_exact_wire_does_not_read_an_uncertain_target() -> None:
    target: Any = Uncertain[Voltage]
    with pytest.raises(TypeError, match="not a quantity type"):
        wire.load("5 V ± 1 V", target)


def test_another_unit_converts_as_to_does() -> None:
    assert wire.to_dict(READING, unit="V")["uncertainty"] == {
        "value": "0.01",
        "unit": "V",
    }
    assert wire.to_dict(READING, unit="mV") == {
        "value": "5000",
        "unit": "mV",
        "uncertainty": {"value": "10", "unit": "mV"},
    }
    point = plus_minus(Celsius(20), DeltaCelsius(1))
    assert wire.to_dict(point, unit="K") == {
        "value": "293.15",
        "unit": "K",
        "uncertainty": {"value": "1", "unit": "Δ°C"},
    }
    with pytest.raises(UnknownUnitError):
        wire.to_dict(READING, unit="A")


@pytest.mark.parametrize("unit", [DECIBEL_WATT, "dBW"])
def test_referenced_level_conversion_keeps_the_spread_in_decibels(unit) -> None:
    level = plus_minus(DecibelMilliwatt(5), Decibel(1))
    data = wire.to_dict(level, unit=unit)
    assert data == {
        "value": "-25",
        "unit": "dBW",
        "uncertainty": {"value": "1", "unit": "dB"},
    }
    assert uncertain_wire.from_dict(data, PowerLevel) == level
    with pytest.raises(InvalidConversionError):
        wire.to_dict(level, unit=DECIBEL_VOLT)
