"""The wire form of a vector: numbers in brackets and one unit, as in `[1, 2, 0] m`.

A vector is written as the exact numbers of its components in the unit it is shown in,
in brackets, and that unit once after them.
Every component is a quantity of one type in one unit, so the unit is written once,
and a component with a unit of its own, as in `[1 m, 2 mm, 0 m]`, is refused.
This module finds the vector in a target such as `Vector3[Length]` and splits the text,
and `parse` and `kuchka.wire` read each component as they read a measurement, so a
component has the numbers, the unit spellings, and the limits of one.
"""

from __future__ import annotations

from typing import TYPE_CHECKING
from typing import Any
from typing import get_args
from typing import get_origin

from kuchka.errors import ParseError
from kuchka.internal.reading import example_unit
from kuchka.internal.reading import unit_table_of
from kuchka.internal.spelling import normalize
from kuchka.quantities.base import LinearQuantity
from kuchka.vectors import Vector2
from kuchka.vectors import Vector3

if TYPE_CHECKING:
    from kuchka.vectors._base import _Vector

ARITY: dict[type[Any], int] = {Vector2: 2, Vector3: 3}
"""The number of components of each vector type."""


def vector_parts(
    target: object,
) -> tuple[type[_Vector[Any]], type[LinearQuantity]] | None:
    """Return the vector type and the quantity type of `target`, or `None`.

    `target` is a vector with its quantity type given, such as `Vector3[Length]`.
    Raises `TypeError` for a vector type with no quantity type, which says nothing about
    what to read, and for a quantity type that a vector cannot hold.
    """
    origin: Any = get_origin(target)
    if origin in ARITY:
        arguments = get_args(target)
        component = arguments[0] if arguments else None
        if not (isinstance(component, type) and issubclass(component, LinearQuantity)):
            msg = (
                f"{target!r} is no vector type: a {origin.__name__} holds a linear "
                "quantity type, such as `Length`."
            )
            raise TypeError(msg)
        unit_table_of(component)
        return origin, component
    if target in ARITY:
        name = getattr(target, "__name__", repr(target))
        msg = (
            f"name the quantity type of the {name} to read: {name}[Length], "
            f"for instance."
        )
        raise TypeError(msg)
    return None


def name_of(vector: type[_Vector[Any]], component: type[LinearQuantity]) -> str:
    """Return the name of the vector type, such as `Vector3[Length]`."""
    return f"{vector.__name__}[{component.__name__}]"


def example_of(vector: type[_Vector[Any]], component: type[LinearQuantity]) -> str:
    """Return a text of the vector type for a message, such as `[1, 2, 0] m`."""
    numbers = ", ".join(("1", "2", "0")[: ARITY[vector]])
    unit = example_unit(unit_table_of(component))
    return f"[{numbers}] {unit}"


def split_text(
    value: str, vector: type[_Vector[Any]], component: type[LinearQuantity]
) -> tuple[list[str], str]:
    """Split the text of a vector into the texts of its numbers and its unit text.

    The unit text is empty for a vector written with no unit.
    Raises `ParseError` for text that is not in brackets, that has another number of
    components than the vector has, or that has an empty component.
    """
    name = name_of(vector, component)
    text = normalize(value).strip()
    close = text.find("]")
    if not text.startswith("[") or close < 0:
        msg = (
            f"a {name} is written as numbers in brackets and a unit, such as "
            f"{example_of(vector, component)!r}, and not {value!r}."
        )
        raise ParseError(msg)
    inner, unit_text = text[1:close], text[close + 1 :].strip()
    arity = ARITY[vector]
    written = inner.count(",") + 1
    if written != arity:
        msg = (
            f"a {name} has {arity} components, and {written} are written in {value!r}."
        )
        raise ParseError(msg)
    numbers = [part.strip() for part in inner.split(",")]
    if not all(numbers):
        msg = f"a component of a {name} is empty in {value!r}."
        raise ParseError(msg)
    return numbers, unit_text
