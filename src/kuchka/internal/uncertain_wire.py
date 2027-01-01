"""Read the nominal and spread in the wire form of an `Uncertain`."""

from __future__ import annotations

import re
from collections.abc import Mapping
from typing import TYPE_CHECKING
from typing import Any
from typing import cast

from kuchka import wire
from kuchka.errors import InvalidMeasurementError
from kuchka.errors import ParseError
from kuchka.errors import UnknownUnitError
from kuchka.internal.reading import example_unit
from kuchka.internal.reading import unit_table_of
from kuchka.uncertainty._scalar import Uncertain
from kuchka.uncertainty._scalar import _construct

if TYPE_CHECKING:
    from kuchka.internal.reading import ArchaicPolicy
    from kuchka.internal.reading import UnitPresencePolicy
    from kuchka.quantities.base import ScalarQuantity
    from kuchka.uncertainty._types import _Q

_SEPARATOR = re.compile(r"±|\+/-")
_KEYS = ("value", "unit", "uncertainty")


def load(
    value: object,
    kind: type[_Q],
    policy: ArchaicPolicy,
    presence: UnitPresencePolicy,
) -> Uncertain[_Q]:
    """Read `value` as a reading of `kind`, or raise a `ParseError`."""
    unit_table_of(kind)  # Reject a target with no units before inspecting the payload.
    name = f"Uncertain[{kind.__name__}]"
    if isinstance(value, Uncertain):
        if type(value.nominal) is not kind:
            msg = f"{value!r} is no {name}: the field holds a {name}."
            raise ParseError(msg)
        return cast("Uncertain[_Q]", value)
    first: object
    second: object
    if isinstance(value, str):
        first, second = _split(value, kind, name)
    elif isinstance(value, Mapping):
        first, second = _fields(value, name)
    else:
        msg = (
            f"cannot read an {name} from {type(value).__name__} ({value!r}); "
            f"expected {_expectation(kind)}."
        )
        raise ParseError(msg)
    nominal = _part(first, kind, f"the value of {value!r}", policy, presence)
    uncertainty = _part(
        second, _spread_type(kind), f"the uncertainty of {value!r}", policy, presence
    )
    try:
        return cast("Uncertain[_Q]", _construct(nominal, uncertainty))
    except InvalidMeasurementError as exc:
        msg = f"cannot read an {name} from {value!r}: {exc}"
        raise ParseError(msg) from exc


def _expectation(kind: type[ScalarQuantity[Any]]) -> str:
    value = example_unit(unit_table_of(kind))
    spread = example_unit(unit_table_of(_spread_type(kind)))
    return f'text such as "5 {value} ± 1 {spread}"'


def _split(text: str, kind: type[ScalarQuantity[Any]], name: str) -> tuple[str, str]:
    """Split `text` at its one `±` or `+/-`."""
    separator = _SEPARATOR.search(text)
    if separator is not None:
        first = text[: separator.start()].strip()
        second = text[separator.end() :].strip()
        if first and second and _SEPARATOR.search(second) is None:
            return first, second
    msg = (
        f"an {name} is a value and an uncertainty, each with its unit, as "
        f"{_expectation(kind)}."
    )
    raise ParseError(msg)


def _fields(
    data: Mapping[object, object], name: str
) -> tuple[dict[str, object], object]:
    """Return the value, as a mapping of its own, and the uncertainty of `data`."""
    extra = [key for key in data if key not in _KEYS]
    absent = [key for key in ("value", "uncertainty") if data.get(key) is None]
    if extra or absent:
        wrong = [f"{key!r} missing" for key in absent]
        wrong += [f"{key!r} unknown" for key in extra]
        msg = (
            f"an {name} is written with the keys {', '.join(_KEYS)}: "
            f"{', '.join(wrong)} in {data!r}."
        )
        raise ParseError(msg)
    spread = data["uncertainty"]
    if not isinstance(spread, Mapping):
        msg = f"the uncertainty of {data!r} must be a mapping of 'value' and 'unit'."
        raise ParseError(msg)
    return {key: data[key] for key in ("value", "unit") if key in data}, spread


def _part(
    part: object,
    kind: type[_Q],
    role: str,
    policy: ArchaicPolicy,
    presence: UnitPresencePolicy,
) -> _Q:
    """Read one part as `kind`, naming the part in the refusal."""
    try:
        return wire.load(part, kind, allow_archaic=policy, require_unit=presence)
    except UnknownUnitError as exc:
        msg = f"{role}: {exc}"
        raise UnknownUnitError(msg, unit=exc.unit, quantity=exc.quantity) from exc
    except ParseError as exc:
        msg = f"{role}: {exc}"
        raise ParseError(msg) from exc


def _spread_type(kind: type[ScalarQuantity[Any]]) -> type[ScalarQuantity[Any]]:
    """Return the type of the uncertainty of a `kind`."""
    return kind._uncertainty_type()  # noqa: SLF001 -- what a quantity type says of itself
