"""A Pydantic model generic over the quantity type reads text once it has a type.

`Annotated[Q, Quantity]` with `Q` a type parameter has no quantity type to read when the
class is defined; the type arrives with `Model[Voltage]`, and the class itself, with no
parameter, holds quantities that are already built and refuses text and numbers.
"""

from __future__ import annotations

import sys
import types
from typing import Annotated
from typing import Generic
from typing import TypeVar

import pytest

from kuchka import Ampere
from kuchka import Current
from kuchka import Volt
from kuchka import Voltage
from kuchka.quantities import LinearQuantity
from tests.support.libraries import require_or_skip

require_or_skip("pydantic")

from pydantic import BaseModel
from pydantic import ValidationError

from kuchka.pydantic import Bounds
from kuchka.pydantic import Quantity

Q = TypeVar("Q")
LinearT = TypeVar("LinearT", bound=LinearQuantity)
VoltageT = TypeVar("VoltageT", bound=Voltage)


class Range(BaseModel, Generic[Q]):
    """A closed range of any quantity type."""

    minimum: Annotated[Q, Quantity]
    maximum: Annotated[Q, Quantity]


class BoundedRange(BaseModel, Generic[Q]):
    """A value limited to the supply range, whichever type the model is given."""

    value: Annotated[Q, Quantity, Bounds(ge=Volt(0), le=Volt(10))]


class BoundedBefore(BaseModel, Generic[Q]):
    """The same, with the bounds written before `Quantity`."""

    value: Annotated[Q, Bounds(ge=Volt(0), le=Volt(10)), Quantity]


class LinearRange(BaseModel, Generic[LinearT]):
    """A range whose parameter is bound to the linear quantities."""

    minimum: Annotated[LinearT, Quantity]


class VoltageRange(BaseModel, Generic[VoltageT]):
    """A range whose parameter is bound to a quantity type with units."""

    minimum: Annotated[VoltageT, Quantity]


def test_a_parametrized_model_reads_text_as_the_given_type() -> None:
    parsed = Range[Voltage](minimum="1 V", maximum="5 mV")
    assert parsed.minimum == Volt(1)
    assert isinstance(parsed.maximum, Voltage)


def test_each_parametrization_reads_its_own_type() -> None:
    assert Range[Current](minimum="1 A", maximum="2 A").maximum == Ampere(2)
    with pytest.raises(ValidationError, match="not a unit of Voltage"):
        Range[Voltage](minimum="1 A", maximum="2 V")
    with pytest.raises(ValidationError, match="not a unit of Current"):
        Range[Current](minimum="1 V", maximum="2 A")


def test_a_parametrized_model_refuses_a_bare_number() -> None:
    with pytest.raises(ValidationError, match="has no unit"):
        Range[Voltage](minimum=1, maximum="5 V")


def test_a_parametrized_model_round_trips_through_json() -> None:
    model = Range[Voltage](minimum="1 V", maximum="5 V")
    text = model.model_dump_json()
    assert text == '{"minimum":"1 V","maximum":"5 V"}'
    assert Range[Voltage].model_validate_json(text) == model


def test_a_parametrized_model_has_the_json_schema_of_its_type() -> None:
    properties = Range[Voltage].model_json_schema()["properties"]
    assert properties["minimum"]["type"] == "string"
    assert "Voltage" in properties["minimum"]["description"]


def test_the_unparametrized_model_holds_quantities_that_are_built() -> None:
    model = Range(minimum=Volt(1), maximum=Volt(2))
    assert model.maximum == Volt(2)


@pytest.mark.parametrize("value", ["1 V", 1, None])
def test_the_unparametrized_model_refuses_what_is_not_a_quantity(value: object) -> None:
    with pytest.raises(
        ValidationError, match="is given when the model is parametrized"
    ):
        Range(minimum=value, maximum=Volt(2))


def test_the_unparametrized_model_has_the_general_json_schema() -> None:
    properties = Range.model_json_schema()["properties"]
    assert properties["minimum"] == {
        "description": "A number and a unit.",
        "title": "Minimum",
        "type": "string",
    }


@pytest.mark.parametrize("model", [BoundedRange, BoundedBefore])
def test_bounds_check_a_parametrized_model(model: type[BaseModel]) -> None:
    assert model[Voltage](value="3 V").value == Volt(3)  # type: ignore[index]
    with pytest.raises(ValidationError, match="above 10 V"):
        model[Voltage](value="30 V")  # type: ignore[index]


@pytest.mark.parametrize("model", [BoundedRange, BoundedBefore])
def test_bounds_check_the_unparametrized_model(model: type[BaseModel]) -> None:
    assert model(value=Volt(3)).value == Volt(3)  # type: ignore[attr-defined]
    with pytest.raises(ValidationError, match="above 10 V"):
        model(value=Volt(30))


def test_the_bounds_are_in_the_description_of_a_parametrized_model() -> None:
    schema = BoundedRange[Voltage].model_json_schema()["properties"]["value"]
    assert schema["description"].endswith("It is at least 0 V and at most 10 V.")


def test_bounds_of_another_type_are_refused_when_the_model_is_parametrized() -> None:
    with pytest.raises(TypeError, match="bounds of Voltage on a field of Current"):
        BoundedRange[Current]


def test_a_parameter_bound_to_a_quantity_type_with_units_reads_text() -> None:
    assert VoltageRange(minimum="2 mV").minimum == Volt(0.002)
    assert VoltageRange[Voltage](minimum="2 V").minimum == Volt(2)


def test_a_parameter_bound_to_a_family_holds_built_quantities() -> None:
    assert LinearRange(minimum=Volt(1)).minimum == Volt(1)
    assert LinearRange[Current](minimum="2 A").minimum == Ampere(2)
    with pytest.raises(ValidationError, match="is given when the model"):
        LinearRange(minimum="2 A")


@pytest.mark.skipif(sys.version_info < (3, 12), reason="type parameter syntax")
def test_the_type_parameter_syntax_works(monkeypatch: pytest.MonkeyPatch) -> None:
    module = types.ModuleType("kuchka_generic_span")
    module.__dict__.update(BaseModel=BaseModel, Annotated=Annotated, Quantity=Quantity)
    monkeypatch.setitem(sys.modules, module.__name__, module)
    exec(  # noqa: S102 -- the syntax does not parse before Python 3.12
        "class Span[Q](BaseModel):\n    minimum: Annotated[Q, Quantity]\n",
        module.__dict__,
    )
    span = module.__dict__["Span"]
    assert span[Voltage](minimum="1 V").minimum == Volt(1)
