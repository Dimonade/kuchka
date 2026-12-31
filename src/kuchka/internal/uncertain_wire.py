"""The wire form of an `Uncertain`: the value and the uncertainty, each with its unit.

`kuchka.wire` imports this module when it is handed an `Uncertain`, or asked for one.
"""

from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING
from typing import Any
from typing import get_args
from typing import get_origin

from kuchka import wire
from kuchka.errors import InvalidMeasurementError
from kuchka.errors import ParseError
from kuchka.errors import UnknownUnitError
from kuchka.internal.reading import example_unit
from kuchka.internal.reading import unit_table_of
from kuchka.uncertainty import Uncertain

if TYPE_CHECKING:
    from kuchka.internal.reading import ArchaicPolicy
    from kuchka.internal.reading import UnitPresencePolicy

_SEPARATORS = ("±", "+/-")
_KEYS = ("value", "unit", "uncertainty")


def dump(reading: Uncertain[Any]) -> str:
    """Write `reading` as its two parts, each the text `dump` writes of a quantity."""
    return f"{wire.dump(reading.nominal)} ± {wire.dump(reading.uncertainty)}"


def to_dict(reading: Uncertain[Any], unit: Any, form: wire.ValueForm) -> dict[str, Any]:  # noqa: ANN401
    """Write the value's `value` and `unit`, and the uncertainty as its own mapping.

    With a `unit`, the reading is converted as `Uncertain.to` does it: both parts of a
    linear quantity, and the value alone of a point on a scale.
    """
    if unit is not None:
        converting: Any = reading
        # `to_dict` of the value resolves a spelling, and refuses another type's unit
        symbol = wire.to_dict(reading.nominal, unit=unit)["unit"]
        table = unit_table_of(type(reading.nominal))
        _, constructor = table.resolve(str(symbol))
        reading = converting.to(constructor(0).unit)
    written: dict[str, Any] = dict(wire.to_dict(reading.nominal, form=form))
    written["uncertainty"] = wire.to_dict(reading.uncertainty, form=form)
    return written


def load(
    value: object,
    target: Any,  # noqa: ANN401 -- `Uncertain[Q]`, which the overloads of `wire` type
    policy: ArchaicPolicy,
    presence: UnitPresencePolicy,
) -> Any:  # noqa: ANN401
    """Read `value` as the `Uncertain[Q]` named by `target`, or raise a `ParseError`."""
    kind = _quantity_of(target)
    name = f"Uncertain[{kind.__name__}]"
    if isinstance(value, Uncertain):
        if type(value.nominal) is not kind:
            msg = f"{value!r} is no {name}: the field holds a {name}."
            raise ParseError(msg)
        return value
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
    reading: dict[str, Any] = {"allow_archaic": policy, "require_unit": presence}
    nominal = _part(first, kind, f"the value of {value!r}", reading)
    uncertainty = _part(
        second, _spread_type(kind), f"the uncertainty of {value!r}", reading
    )
    try:
        return Uncertain(nominal, uncertainty)
    except InvalidMeasurementError as exc:
        msg = f"cannot read an {name} from {value!r}: {exc}"
        raise ParseError(msg) from exc


def _quantity_of(target: Any) -> Any:  # noqa: ANN401
    """Return the `Q` of `Uncertain[Q]`: the program's mistake if there is none."""
    arguments = get_args(target) if get_origin(target) is Uncertain else ()
    if len(arguments) == 1:
        kind = arguments[0]
        # raises the `TypeError` of a type with no units
        unit_table_of(kind)
        return kind
    msg = f"name the quantity type, as in Uncertain[Voltage], not {target!r}."
    raise TypeError(msg)


def _expectation(kind: Any) -> str:  # noqa: ANN401
    value = example_unit(unit_table_of(kind))
    spread = example_unit(unit_table_of(_spread_type(kind)))
    return f'text such as "5 {value} ± 1 {spread}"'


def _split(text: str, kind: Any, name: str) -> tuple[str, str]:  # noqa: ANN401
    """Split `text` at its one `±` or `+/-`."""
    for separator in _SEPARATORS:
        text = text.replace(separator, "\0")
    parts = [part.strip() for part in text.split("\0")]
    if len(parts) != 2 or not all(parts):  # noqa: PLR2004 -- a value and its spread
        msg = (
            f"an {name} is a value and an uncertainty, each with its unit, as "
            f"{_expectation(kind)}."
        )
        raise ParseError(msg)
    return parts[0], parts[1]


def _fields(data: Mapping[Any, Any], name: str) -> tuple[object, object]:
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
    return {key: data[key] for key in ("value", "unit") if key in data}, data[
        "uncertainty"
    ]


def _part(part: object, kind: Any, role: str, reading: dict[str, Any]) -> Any:  # noqa: ANN401
    """Read one part as `kind`, naming the part in the refusal."""
    try:
        return wire.load(part, kind, **reading)
    except UnknownUnitError as exc:
        msg = f"{role}: {exc}"
        raise UnknownUnitError(msg, unit=exc.unit, quantity=exc.quantity) from exc
    except ParseError as exc:
        msg = f"{role}: {exc}"
        raise ParseError(msg) from exc


def _spread_type(kind: Any) -> Any:  # noqa: ANN401
    """Return the type of the uncertainty of a `kind`."""
    return kind._uncertainty_type()  # noqa: SLF001 -- what a quantity type says of itself
