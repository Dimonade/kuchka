"""A vector is written as numbers in brackets and one unit, and read back exactly.

`[1, 2, 0] m` is a `Vector3[Length]`: each component is the number a measurement is
written with, exact as a decimal or a fraction, and the unit is written once, after the
brackets, because the components are quantities of one type shown in one unit.
`parse` reads that text, `wire.load` reads it and the mapping of a list of values and a
unit, and every refusal is a `ParseError`, as it is for a measurement.
"""

from __future__ import annotations

from fractions import Fraction

import pytest

from kuchka import Length
from kuchka import Metre
from kuchka import MetrePerSecond
from kuchka import Millimetre
from kuchka import ParseError
from kuchka import Percent
from kuchka import Proportion
from kuchka import Ratio
from kuchka import UnknownUnitError
from kuchka import Vector2
from kuchka import Vector3
from kuchka import Velocity
from kuchka import Volt
from kuchka import Voltage
from kuchka import parse
from kuchka import wire
from kuchka.units import MILLIMETRE
from kuchka.units.archaic.russian import length as russian_length

STAGE = Vector3(Metre(1), Metre(2), Metre(0))

# Writing.


def test_a_vector_is_written_as_its_numbers_in_brackets_and_one_unit() -> None:
    assert wire.dump(STAGE) == "[1, 2, 0] m"
    assert wire.dump(Vector2(Millimetre(1.5), Millimetre(2))) == "[1.5, 2] mm"
    assert wire.dump(
        Vector3(MetrePerSecond(1), MetrePerSecond(-3), MetrePerSecond(0))
    ) == ("[1, -3, 0] m/s")


def test_a_vector_is_written_in_the_unit_it_is_shown_in() -> None:
    shown = Vector3(Millimetre(1000), Metre(2), Metre(0))
    assert shown.unit == MILLIMETRE
    assert wire.dump(shown) == "[1000, 2000, 0] mm"


def test_a_number_that_does_not_terminate_is_written_as_a_fraction() -> None:
    third = Vector3(Volt(1) / 3, Volt(2) / 3, Volt(0))
    assert wire.dump(third) == "[1/3, 2/3, 0] V"
    assert wire.load(wire.dump(third), Vector3[Voltage]) == third


def test_a_vector_of_ratios_is_written_with_the_unit_of_a_ratio() -> None:
    ratios = Vector2(Ratio(0.25), Ratio(0.5))
    assert wire.dump(ratios) == "[0.25, 0.5] 1"
    assert wire.load("[0.25, 0.5] 1", Vector2[Proportion]) == ratios
    assert wire.load("[25, 50] %", Vector2[Proportion]) == Vector2(
        Percent(25), Percent(50)
    )


def test_a_vector_is_written_as_a_mapping_of_a_list_and_a_unit() -> None:
    assert wire.to_dict(STAGE) == {"value": ["1", "2", "0"], "unit": "m"}
    assert wire.to_dict(STAGE, unit="mm") == {
        "value": ["1000", "2000", "0"],
        "unit": "mm",
    }
    assert wire.to_dict(
        Vector2(Millimetre(1.5), Millimetre(2)), form=wire.ValueForm.Float
    ) == {
        "value": [1.5, 2],
        "unit": "mm",
    }


# Reading.


def test_text_is_read_by_parse_and_by_load() -> None:
    assert parse("[1, 2, 0] m", Vector3[Length]) == STAGE
    assert wire.load("[1, 2, 0] m", Vector3[Length]) == STAGE
    assert wire.load("[1,2,0]m", Vector3[Length]) == STAGE
    assert wire.load("[ 1 , 2 , 0 ]  metres", Vector3[Length]) == STAGE


def test_a_vector_is_read_in_the_unit_that_was_written() -> None:
    read = parse("[1, 2] mm", Vector2[Length])
    assert read.unit == MILLIMETRE
    assert repr(read) == "Vector2(1 mm, 2 mm)"


def test_the_numbers_are_read_exactly() -> None:
    read = parse("[0.1, 1/3, -2e-3] V", Vector3[Voltage])
    assert read == Vector3(
        Volt(Fraction(1, 10)), Volt(Fraction(1, 3)), Volt(Fraction(-1, 500))
    )


def test_a_mapping_is_read_with_the_unit_spelling_of_the_type() -> None:
    data = {"value": ["1", 2, "0"], "unit": "millimetres"}
    assert wire.load(data, Vector3[Length]) == Vector3(
        Millimetre(1), Millimetre(2), Millimetre(0)
    )
    assert wire.from_dict(data, Vector3[Length]).unit == MILLIMETRE


def test_a_vector_of_the_type_passes_through_and_one_of_another_is_refused() -> None:
    assert wire.load(STAGE, Vector3[Length]) is STAGE
    with pytest.raises(ParseError, match="is no Vector3\\[Length\\]"):
        wire.load(
            Vector3(MetrePerSecond(1), MetrePerSecond(2), MetrePerSecond(0)),
            Vector3[Length],
        )
    with pytest.raises(ParseError, match="is no Vector3\\[Length\\]"):
        wire.load(Vector2(Metre(1), Metre(2)), Vector3[Length])
    with pytest.raises(ParseError, match="is no Vector3\\[Length\\]"):
        wire.load(Metre(1), Vector3[Length])


def test_archaic_units_are_read_when_they_are_allowed() -> None:
    assert wire.load("[1, 2] arshin", Vector2[Length], allow_archaic=True) == Vector2(
        russian_length.Arshin(1), russian_length.Arshin(2)
    )
    with pytest.raises(UnknownUnitError):
        wire.load("[1, 2] arshin", Vector2[Length])


# Refusals.


@pytest.mark.parametrize(
    ("text", "message"),
    [
        ("[1, 2] m", "3 components, and 2 are written"),
        ("[1, 2, 0, 5] m", "3 components, and 4 are written"),
        ("[1, , 0] m", "is empty"),
        ("[] m", "3 components, and 1 are written"),
        ("1, 2, 0 m", "numbers in brackets and a unit"),
        ("[1, 2, 0 m", "numbers in brackets and a unit"),
        ("", "numbers in brackets and a unit"),
        ("[1 m, 2 m, 0 m]", "writes its unit once"),
        ("[1, 2 mm, 0] m", "writes its unit once"),
        ("[1, 2, 0]", "no unit"),
        ("[1,5, 2, 0] m", "4 are written"),
        ("[a, b, c] m", "cannot read a number"),
    ],
)
def test_text_that_is_no_vector_of_the_type_is_refused(text: str, message: str) -> None:
    with pytest.raises(ParseError, match=message):
        wire.load(text, Vector3[Length])
    with pytest.raises(ParseError, match=message):
        parse(text, Vector3[Length])


def test_a_unit_of_another_type_is_refused() -> None:
    with pytest.raises(UnknownUnitError, match="not a unit of Length"):
        parse("[1, 2, 0] s", Vector3[Length])


def test_a_number_outside_the_numeric_limits_is_refused_in_any_component() -> None:
    with pytest.raises(ParseError):
        parse("[1, 2, 1e999999] m", Vector3[Length])
    with pytest.raises(ParseError):
        parse("[1/0, 2, 3] m", Vector3[Length])


def test_a_hostile_text_is_refused_without_reading_its_components() -> None:
    text = "[" + ", ".join(["1"] * 100_000) + "] m"
    with pytest.raises(ParseError, match="3 components, and 100000 are written"):
        parse(text, Vector3[Length])


@pytest.mark.parametrize(
    "data",
    [
        {"value": ["1", "2"], "unit": "m"},
        {"value": "1, 2, 0", "unit": "m"},
        {"value": ["1", "2", "0"]},
        {"value": ["1", "2", "0"], "unit": "m", "extra": 1},
        {"value": ["1", "2", True], "unit": "m"},
        {"value": ["1 m", "2", "0"], "unit": "m"},
        {"value": ["1", "2", "0"], "unit": "s"},
        {"value": 5, "unit": "m"},
    ],
)
def test_a_mapping_that_is_no_vector_of_the_type_is_refused(
    data: dict[str, object],
) -> None:
    with pytest.raises(ParseError):
        wire.load(data, Vector3[Length])


def test_a_vector_type_without_its_quantity_is_a_mistake_and_a_number_no_vector() -> (
    None
):
    with pytest.raises(ParseError, match="cannot read a Vector3\\[Length\\] from int"):
        wire.load(5, Vector3[Length])
    with pytest.raises(TypeError, match=r"name the quantity type of the Vector3"):
        wire.load("[1, 2, 0] m", Vector3)
    with pytest.raises(TypeError, match="no vector type"):
        wire.load("[1, 2, 0] m", Vector3[int])  # type: ignore[type-var]  # ty: ignore[invalid-type-arguments]


def test_parse_reads_text_and_nothing_else_for_a_vector() -> None:
    with pytest.raises(TypeError, match="parse reads text"):
        parse(STAGE, Vector3[Length])  # type: ignore[arg-type]  # ty: ignore[invalid-argument-type]


def test_a_velocity_vector_reads_its_composite_unit() -> None:
    assert parse("[1, 0, 0] m/s", Vector3[Velocity]) == Vector3(
        MetrePerSecond(1), MetrePerSecond(0), MetrePerSecond(0)
    )
