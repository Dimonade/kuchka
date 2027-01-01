"""The JSON Schema of a quantity in its wire form, shared by the integrations.

A quantity is written as text such as `"5 V"`, and a `Proportion` may also be a number
when a number with no unit is allowed, so the schema is a string whose description names
the quantity and shows how it is written; the text is what `kuchka.wire` reads and
writes.
"""

from __future__ import annotations

from sys import modules
from typing import Any
from typing import get_args
from typing import get_origin

from kuchka.internal.reading import UnitPresencePolicy
from kuchka.internal.reading import example_unit
from kuchka.internal.reading import unit_table_of
from kuchka.internal.vector_wire import example_of
from kuchka.internal.vector_wire import name_of
from kuchka.internal.vector_wire import vector_parts
from kuchka.quantities import Proportion


def uncertain_argument(source: object) -> object | None:
    """Return the `Q` of a field annotated `Uncertain[Q]`, and `None` for another field.

    `Q` may still be a type parameter. Nothing is one before `kuchka.uncertainty` is
    imported, so this imports nothing.

    Raises
    ------
    TypeError
        The field is `Uncertain` with no quantity type.

    """
    module: Any = modules.get("kuchka.uncertainty")
    if module is None:
        return None
    if source is module.Uncertain:
        msg = "name the quantity type of the field, as in Uncertain[Voltage]."
        raise TypeError(msg)
    if get_origin(source) is module.Uncertain:
        parameter: object = get_args(source)[0]
        return parameter
    return None


def uncertain_json_schema(quantity: type[Any]) -> dict[str, Any]:
    """Return the JSON Schema of a field of `Uncertain[quantity]`: its text."""
    spread = quantity._uncertainty_type()  # noqa: SLF001 -- the type of a difference
    value = example_unit(unit_table_of(quantity))
    example = f"5 {value} ± 1 {example_unit(unit_table_of(spread))}"
    return {
        "type": "string",
        "description": (
            f"A {quantity.__name__} with its standard uncertainty, each a number and "
            f'a unit, such as "{example}".'
        ),
        "examples": [example],
    }


def json_schema(
    quantity: type[Any],
    presence: UnitPresencePolicy = UnitPresencePolicy.Mandatory,
) -> dict[str, Any]:
    """Return the JSON Schema of a field of the quantity type `quantity`.

    A vector with its quantity type given, such as `Vector3[Length]`, is written as
    numbers in brackets and one unit.
    """
    parts = vector_parts(quantity)
    if parts is not None:
        example = example_of(*parts)
        return {
            "type": "string",
            "description": (
                f"A {name_of(*parts)}, written as numbers in brackets and a unit, "
                f'such as "{example}".'
            ),
            "examples": [example],
        }
    name = quantity.__name__
    if issubclass(quantity, Proportion) and presence is UnitPresencePolicy.Optional:
        return {
            "anyOf": [{"type": "string"}, {"type": "number"}],
            "description": (
                f'A {name}, written as a number, such as "0.25", '
                'or as a number and a unit, such as "25 %".'
            ),
        }
    table = unit_table_of(quantity)
    example = "25 %" if issubclass(quantity, Proportion) else f"5 {example_unit(table)}"
    return {
        "type": "string",
        "description": (
            f'A {name}, written as a number and a unit, such as "{example}".'
        ),
        "examples": [example],
    }


__all__ = ["json_schema", "uncertain_argument", "uncertain_json_schema"]
