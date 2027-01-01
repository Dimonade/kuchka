"""`Uncertain` fields of an `attrs` class."""

from __future__ import annotations

import pytest

from kuchka import Millivolt
from kuchka import ParseError
from kuchka import Volt
from kuchka import Voltage
from kuchka.uncertainty import Uncertain
from kuchka.uncertainty import plus_minus
from kuchka.uncertainty.attrs import parse_field

attrs = pytest.importorskip("attrs")

from kuchka.attrs import Bounds
from kuchka.attrs import parse_field as parse_exact

READING = plus_minus(Volt(5), Millivolt(10))


@attrs.define(frozen=True)
class Calibration:
    """A measured offset."""

    offset: Uncertain[Voltage] = attrs.field(converter=parse_field(Voltage))


@pytest.mark.parametrize(
    "given",
    [
        READING,
        "5 V ± 10 mV",
        "5 V +/- 10 mV",
        {"value": "5", "unit": "V", "uncertainty": {"value": "10", "unit": "mV"}},
    ],
    ids=repr,
)
def test_each_form_of_a_reading_is_converted(given: object) -> None:
    assert Calibration(given).offset == READING  # type: ignore[arg-type]  # ty: ignore[invalid-argument-type]


@pytest.mark.parametrize("bad", [Volt(5), "5 V", 5, "5 V ± -1 V"], ids=repr)
def test_what_is_no_reading_is_refused(bad: object) -> None:
    with pytest.raises(ParseError):
        Calibration(bad)  # type: ignore[arg-type]  # ty: ignore[invalid-argument-type]


def test_the_converter_says_what_it_reads() -> None:
    assert parse_field(Voltage).__name__ == "parse_field(Uncertain[Voltage])"


def test_a_type_with_no_units_is_refused_when_the_converter_is_made() -> None:
    with pytest.raises(TypeError):
        parse_field(int)  # type: ignore[type-var]  # ty: ignore[invalid-argument-type]


def test_the_exact_converter_names_the_uncertain_one() -> None:
    with pytest.raises(TypeError, match=r"kuchka\.uncertainty\.attrs"):
        parse_exact(Uncertain[Voltage])


def test_bounds_on_a_reading_fail_with_the_attribute_named() -> None:
    @attrs.define
    class Limited:
        value: Uncertain[Voltage] = attrs.field(
            converter=parse_field(Voltage),
            validator=Bounds(gt=Volt(0)),
        )

    with pytest.raises(TypeError, match="value"):
        Limited("5 V ± 1 V")
