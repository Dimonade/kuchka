"""Not a pytest file directly-- run through the checkers, like `should_fail.py`.

The static contract of `kuchka.pydantic.Quantity` in a model: the attribute is the exact
quantity type under both checkers, the validating entry points take data, and the
constructor takes the annotated type, so a string there is reported by both.
"""

from typing import Annotated
from typing import Generic
from typing import TypeVar

from pydantic import BaseModel

from kuchka import Current
from kuchka import Length
from kuchka import Vector2
from kuchka import Vector3
from kuchka import Volt
from kuchka import Voltage
from kuchka.pydantic import Bounds
from kuchka.pydantic import Quantity
from kuchka.uncertainty import Uncertain


class PowerSupplyConfig(BaseModel):
    """A supply limit and a length of cable that may be archaic."""

    max_voltage: Annotated[Voltage, Quantity, Bounds(gt=Volt(0), le=Volt(60))]
    cable: Annotated[Length, Quantity(allow_archaic=True)]


# Data enters through the validating entry points.
config = PowerSupplyConfig.model_validate(
    {"max_voltage": "2800 mV", "cable": "2 m"}
)  # OK
from_json = PowerSupplyConfig.model_validate_json('{"max_voltage": "1 V"}')  # OK

# The attribute is the exact type.
max_voltage: Voltage = config.max_voltage  # OK
cable: Length = config.cable  # OK
wrong_attribute: Current = config.max_voltage  # type: ignore[assignment]  # ty: ignore[invalid-assignment]

# The constructor takes the annotated type.
from_instances = PowerSupplyConfig(max_voltage=Volt(3.3), cable=config.cable)  # OK


_QuantityT = TypeVar("_QuantityT")


class Range(BaseModel, Generic[_QuantityT]):
    """A range of any quantity type, given when the model is parametrized."""

    minimum: Annotated[_QuantityT, Quantity]
    maximum: Annotated[_QuantityT, Quantity]


# A parametrized model holds the exact type it was given.
voltage_range = Range[Voltage].model_validate(
    {"minimum": "1 V", "maximum": "5 V"}
)  # OK
range_minimum: Voltage = voltage_range.minimum  # OK
wrong_range_minimum: Current = voltage_range.minimum  # type: ignore[assignment]  # ty: ignore[invalid-assignment]


class Stage(BaseModel):
    """A position of a stage, which is a vector."""

    position: Annotated[Vector3[Length], Quantity]


stage = Stage.model_validate({"position": "[1, 2, 0] m"})  # OK
position: Vector3[Length] = stage.position  # OK
wrong_position: Vector2[Length] = stage.position  # type: ignore[assignment]  # ty: ignore[invalid-assignment]


class Calibration(BaseModel):
    """A measured offset with its uncertainty."""

    offset: Annotated[Uncertain[Voltage], Quantity]


calibration = Calibration.model_validate({"offset": "5 V ± 10 mV"})  # OK
offset: Uncertain[Voltage] = calibration.offset  # OK
wrong_offset: Uncertain[Current] = calibration.offset  # type: ignore[assignment]  # ty: ignore[invalid-assignment]
exact_offset: Voltage = calibration.offset  # type: ignore[assignment]  # ty: ignore[invalid-assignment]
