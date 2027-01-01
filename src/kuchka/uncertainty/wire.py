"""Read the wire form of an uncertain scalar measurement.

Name the nominal quantity type (such as `Voltage`) to get an `Uncertain` of that
type. Use `kuchka.wire.dump` and `kuchka.wire.to_dict` to write the same form.

>>> from kuchka import Voltage
>>> from kuchka.uncertainty import wire
>>> wire.load("5 V +/- 10 mV", Voltage)
5.000 ± 0.010 V
"""

from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING

from kuchka.errors import ParseError
from kuchka.internal import uncertain_wire
from kuchka.internal.reading import ArchaicPolicy
from kuchka.internal.reading import UnitPresencePolicy
from kuchka.internal.reading import archaic_policy_of
from kuchka.internal.reading import unit_presence_policy_of

if TYPE_CHECKING:
    from kuchka.uncertainty._scalar import Uncertain
    from kuchka.uncertainty._types import _Q


def load(
    value: object,
    quantity: type[_Q],
    *,
    allow_archaic: ArchaicPolicy | bool = ArchaicPolicy.Deny,
    require_unit: UnitPresencePolicy | bool = UnitPresencePolicy.Mandatory,
) -> Uncertain[_Q]:
    """Read an uncertain measurement with `quantity` as its nominal type.

    An existing reading of that type is returned unchanged. Text such as
    `"5 V ± 10 mV"` (or with `+/-`) and the mapping written by
    `kuchka.wire.to_dict` are read as independent measurements.
    `allow_archaic` and `require_unit` apply to both parts as in `kuchka.wire.load`.

    A bad reading raises `ParseError`; a target which is not a scalar quantity
    type with units raises `TypeError`.
    """
    return uncertain_wire.load(
        value,
        quantity,
        archaic_policy_of(allow_archaic),
        unit_presence_policy_of(require_unit),
    )


def from_dict(
    data: Mapping[str, object],
    quantity: type[_Q],
    *,
    allow_archaic: ArchaicPolicy | bool = ArchaicPolicy.Deny,
) -> Uncertain[_Q]:
    """Read the nominal `value` and `unit` and their nested `uncertainty` mapping."""
    if not isinstance(data, Mapping):
        msg = f"an Uncertain is read from a mapping, not {data!r}."
        raise ParseError(msg)
    return load(data, quantity, allow_archaic=allow_archaic)


__all__ = ["from_dict", "load"]
