"""`Uncertain` fields of a Pydantic model."""

from __future__ import annotations

from typing import Annotated
from typing import Generic
from typing import TypeVar

import pytest

from kuchka import Celsius
from kuchka import DeltaCelsius
from kuchka import Millivolt
from kuchka import Temperature
from kuchka import Volt
from kuchka import Voltage
from kuchka.uncertainty import Uncertain
from kuchka.uncertainty import plus_minus

pydantic = pytest.importorskip("pydantic")

from kuchka.pydantic import Bounds
from kuchka.pydantic import Quantity

READING = plus_minus(Volt(5), Millivolt(10))
_Q = TypeVar("_Q", bound=Voltage)
_AnyQ = TypeVar("_AnyQ")


class Calibration(pydantic.BaseModel):
    """A measured offset."""

    offset: Annotated[Uncertain[Voltage], Quantity]


class Bound(pydantic.BaseModel, Generic[_Q]):
    """A reading of a bound type."""

    value: Annotated[Uncertain[_Q], Quantity]


class Open(pydantic.BaseModel, Generic[_AnyQ]):
    """A reading of a type given later."""

    value: Annotated[Uncertain[_AnyQ], Quantity]  # type: ignore[type-var]  # ty: ignore[invalid-type-arguments]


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
def test_each_form_of_a_reading_is_validated(given: object) -> None:
    assert Calibration.model_validate({"offset": given}).offset == READING


@pytest.mark.parametrize(
    "bad",
    [
        Volt(5),
        "5 V",
        5,
        "5 V ± -1 V",
        "5 A ± 1 A",
        plus_minus(Celsius(1), DeltaCelsius(1)),
    ],
    ids=repr,
)
def test_what_is_no_reading_of_the_type_is_a_validation_error(bad: object) -> None:
    with pytest.raises(pydantic.ValidationError):
        Calibration.model_validate({"offset": bad})


def test_a_model_dumps_the_object_and_its_text_reads_back() -> None:
    model = Calibration(offset=READING)
    assert model.model_dump()["offset"] is READING
    assert model.model_dump(mode="json") == {"offset": "5 V ± 10 mV"}
    assert Calibration.model_validate_json(model.model_dump_json()) == model
    assert model.model_copy(deep=True) == model


def test_the_json_schema_shows_the_text() -> None:
    field = Calibration.model_json_schema()["properties"]["offset"]
    assert field["type"] == "string"
    assert "5 V ± 1 V" in field["examples"]


def test_the_schema_of_a_point_shows_a_difference() -> None:
    class Bath(pydantic.BaseModel):
        setpoint: Annotated[Uncertain[Temperature], Quantity]

    example = Bath.model_json_schema()["properties"]["setpoint"]["examples"][0]
    assert Bath.model_validate({"setpoint": example})


def test_a_generic_model_reads_text_once_the_type_is_given() -> None:
    assert Open[Voltage].model_validate({"value": "5 V ± 10 mV"}).value == READING
    assert Bound.model_validate({"value": "5 V ± 10 mV"}).value == READING


def test_an_open_model_holds_only_a_built_reading() -> None:
    assert Open(value=READING).value is READING
    for bad in ("5 V ± 10 mV", Volt(5)):
        with pytest.raises(pydantic.ValidationError):
            Open.model_validate({"value": bad})


@pytest.mark.parametrize("first", [True, False], ids=["before", "after"])
def test_bounds_are_refused_when_the_class_is_defined(first: bool) -> None:  # noqa: FBT001
    bounds = Bounds(gt=Volt(0))
    markers = (bounds, Quantity) if first else (Quantity, bounds)
    with pytest.raises(TypeError, match="upper_bound"):

        class Limited(pydantic.BaseModel):
            value: Annotated[Uncertain[Voltage], markers[0], markers[1]]


def test_uncertain_with_no_type_is_refused() -> None:
    with pytest.raises(TypeError, match=r"Uncertain\[Voltage\]"):

        class Untyped(pydantic.BaseModel):
            value: Annotated[Uncertain, Quantity]  # type: ignore[type-arg]
