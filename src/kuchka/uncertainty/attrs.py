"""`attrs` fields that hold a measured value and its uncertainty.

    import attrs

    from kuchka import Voltage
    from kuchka.uncertainty import Uncertain
    from kuchka.uncertainty.attrs import parse_field


    @attrs.define(frozen=True)
    class Calibration:
        offset: Uncertain[Voltage] = attrs.field(converter=parse_field(Voltage))

`parse_field(Voltage)` is the converter of `kuchka.attrs.parse_field` for a field that
holds an `Uncertain[Voltage]`: name the quantity type, as for
`kuchka.uncertainty.wire.load`, which is what reads the value.
It takes a reading, text such as `"5 V ± 10 mV"`, or a mapping with its `uncertainty`,
and refuses a quantity with no uncertainty.

`kuchka.attrs.Bounds` is not for such a field, since a value with an uncertainty has no
order: a validator of the class states which bound it compares, such as
`value.upper_bound(k=2) < limit`.

The converter is a plain function, so this module imports nothing from `attrs`.
`pyright` types the `__init__` parameter from the converter. `mypy` does not, as with
`kuchka.attrs.parse_field`: its `attrs` plugin takes a named function, such as one that
returns `kuchka.uncertainty.wire.load(value, Voltage)`.

Examples
--------
>>> import attrs
>>> from kuchka import Voltage
>>> from kuchka.uncertainty import Uncertain
>>> from kuchka.uncertainty.attrs import parse_field
>>> @attrs.define(frozen=True)
... class Calibration:
...     offset: Uncertain[Voltage] = attrs.field(converter=parse_field(Voltage))
>>> Calibration("5 V +/- 10 mV").offset
5.000 ± 0.010 V

"""

from __future__ import annotations

from typing import TYPE_CHECKING

from kuchka.internal.reading import ArchaicPolicy
from kuchka.internal.reading import UnitPresencePolicy
from kuchka.internal.reading import archaic_policy_of
from kuchka.internal.reading import unit_presence_policy_of
from kuchka.internal.reading import unit_table_of
from kuchka.uncertainty import wire

if TYPE_CHECKING:
    from collections.abc import Callable
    from collections.abc import Mapping

    from kuchka.uncertainty._scalar import Uncertain
    from kuchka.uncertainty._types import _Q


def parse_field(
    quantity: type[_Q],
    *,
    allow_archaic: ArchaicPolicy | bool = ArchaicPolicy.Deny,
    require_unit: UnitPresencePolicy | bool = UnitPresencePolicy.Mandatory,
) -> Callable[[Uncertain[_Q] | str | Mapping[str, object]], Uncertain[_Q]]:
    """Return a converter that reads a value as an `Uncertain` of type `quantity`.

    Parameters
    ----------
    quantity : type
        The quantity type of the value and of the field, such as `Voltage`.
    allow_archaic : ArchaicPolicy or bool, optional
        Whether the converter reads archaic units, as `parse` does.
    require_unit : UnitPresencePolicy or bool, optional
        Whether a number with no unit is refused, as `parse` does, in both parts.

    Returns
    -------
    Callable
        A function for `attrs.field(converter=...)`, which reads what
        `kuchka.uncertainty.wire.load` reads and raises `ParseError`, a `ValueError`,
        for anything else.

    Raises
    ------
    TypeError
        `quantity` is no quantity type with units, or a policy is neither its type nor a
        `bool`, raised when the converter is made, which is when the class is defined.

    Examples
    --------
    >>> from kuchka import Voltage
    >>> parse_field(Voltage)("5 V ± 10 mV")
    5.000 ± 0.010 V

    """
    policy = archaic_policy_of(allow_archaic)
    presence = unit_presence_policy_of(require_unit)
    unit_table_of(quantity)

    def convert(value: object) -> Uncertain[_Q]:
        return wire.load(value, quantity, allow_archaic=policy, require_unit=presence)

    name = f"parse_field(Uncertain[{quantity.__name__}])"
    convert.__name__ = convert.__qualname__ = name
    return convert


__all__ = ["parse_field"]
