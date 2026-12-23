"""Not a pytest file directly-- run through the checkers, like `should_fail.py`.

The constructor of a model takes the annotated type. `mypy` and `pyright` hold that,
and `pyrefly` does not yet.
"""

from __future__ import annotations

from typing import Annotated
from typing import Generic
from typing import TypeVar

from pydantic import BaseModel

from kuchka import Ampere
from kuchka import Volt
from kuchka import Voltage
from kuchka.pydantic import Quantity


class Limit(BaseModel):
    """A supply limit."""

    max_voltage: Annotated[Voltage, Quantity]


from_instance = Limit(max_voltage=Volt(3.3))  # OK
_string_constructor = Limit(max_voltage="2800 mV")  # type: ignore[arg-type]  # ty: ignore[invalid-argument-type]
_wrong_instance = Limit(max_voltage=Ampere(1))  # type: ignore[arg-type]  # ty: ignore[invalid-argument-type]


_QuantityT = TypeVar("_QuantityT")


class Range(BaseModel, Generic[_QuantityT]):
    """A range of any quantity type, given when the model is parametrized."""

    minimum: Annotated[_QuantityT, Quantity]
    maximum: Annotated[_QuantityT, Quantity]


_range_of_another_type = Range[Voltage](minimum=Ampere(1), maximum=Volt(5))  # type: ignore[arg-type]
