"""Hooks that let `msgspec` read and write quantities.

    import msgspec

    from kuchka import Voltage
    from kuchka.msgspec import kuchka_dec_hook
    from kuchka.msgspec import kuchka_enc_hook


    class Payload(msgspec.Struct):
        v: Voltage


    raw = b'{"v": "4.2 V"}'
    payload = msgspec.json.decode(raw, type=Payload, dec_hook=kuchka_dec_hook)
    msgspec.json.encode(payload, enc_hook=kuchka_enc_hook)

`msgspec` calls a decoding hook for a field whose type it does not know, and an
encoding hook for a value it cannot write; these are those hooks, `kuchka.wire.load` and
`kuchka.wire.dump` for the quantity types.
`kuchka_dec_hook(type, obj)` reads what the payload holds for a field of a quantity
type: text such as `"4.2 V"` or `"1/3 V"`, a mapping of a `"value"` and a `"unit"`, and
for a `Proportion` a number.
`kuchka_enc_hook(obj)` writes a quantity as its text, which the decoding hook reads
back exactly.
Every refusal of the decoding hook is a `ParseError`, a `ValueError`, which `msgspec`
reports as its `ValidationError` with the path of the field.

Both hooks raise `NotImplementedError` for what is not theirs, which is the protocol
`msgspec` defines, so they compose with the hooks of an application:

    def dec_hook(type, obj):
        try:
            return kuchka_dec_hook(type, obj)
        except NotImplementedError:
            return my_dec_hook(type, obj)

`kuchka_schema_hook(type)` describes a quantity type to `msgspec.json.schema`, which
refuses a type it does not know without one: a string whose description names the
quantity, and for a `Proportion` also a number.
`make_dec_hook(allow_archaic=True)` returns a decoding hook that reads archaic units,
as `parse` does with the same argument.

With an uncertainty
-------------------
A field `Uncertain[Voltage]` holds an `Uncertain[Voltage]`: the decoding hook reads
text such as `"5 V ± 10 mV"`, or a mapping with its `uncertainty`, as
`kuchka.uncertainty.wire.load` does, and the encoding hook writes the text.
A quantity with no uncertainty is refused.
A generic struct reads `Uncertain[Q]` as the bound of `Q` where that is a quantity type.
`msgspec` hands the schema hook the class alone, so the schema of such a field is a
string that does not name the quantity type.

The module imports `msgspec`, an extra of the package (`kuchka[msgspec]`); the quantity
classes carry no `msgspec` code, and `import kuchka` loads none.

Static types
------------
The attribute is the exact quantity type under `mypy` and `pyright`, and
`msgspec.json.decode(..., type=Payload)` is a `Payload`.

Examples
--------
>>> import msgspec
>>> from kuchka import Volt
>>> from kuchka import Voltage
>>> Payload = msgspec.defstruct("Payload", [("v", Voltage)])
>>> payload = msgspec.json.decode(
...     b'{"v": "4.2 V"}', type=Payload, dec_hook=kuchka_dec_hook
... )
>>> payload.v == Volt(4.2)
True
>>> msgspec.json.encode(payload, enc_hook=kuchka_enc_hook)
b'{"v":"4.2 V"}'

A value that is no voltage is a validation error with the path of the field:

>>> try:
...     msgspec.json.decode(b'{"v": 3.3}', type=Payload, dec_hook=kuchka_dec_hook)
... except msgspec.ValidationError as error:
...     print(error)  # doctest: +ELLIPSIS
3.3 has no unit, ... - at `$.v`

"""

from __future__ import annotations

from sys import modules
from typing import TYPE_CHECKING
from typing import Any
from typing import TypeGuard
from typing import TypeVar
from typing import cast
from typing import get_args
from typing import get_origin

try:
    import msgspec  # noqa: F401 -- the module is for installs with msgspec
except (
    ImportError
) as exc:  # pragma: no cover -- the module is for installs with msgspec
    msg = "kuchka.msgspec needs msgspec: `pip install kuchka[msgspec]`."
    raise ImportError(msg) from exc

from kuchka.errors import ParseError
from kuchka.internal.reading import ArchaicPolicy
from kuchka.internal.reading import UnitPresencePolicy
from kuchka.internal.reading import archaic_policy_of
from kuchka.internal.reading import unit_presence_policy_of
from kuchka.internal.reading import unit_table_of
from kuchka.internal.vector_wire import vector_parts
from kuchka.internal.wire_schema import json_schema
from kuchka.internal.wire_schema import uncertain_argument
from kuchka.internal.wire_schema import uncertain_json_schema
from kuchka.quantities.base.storage import ScalarQuantity
from kuchka.vectors import Vector2
from kuchka.vectors import Vector3
from kuchka.wire import dump
from kuchka.wire import load

if TYPE_CHECKING:
    from collections.abc import Callable


def _is_quantity_type(target: object) -> TypeGuard[type[Any]]:
    """Return whether `target` is a quantity type or a vector of one, which these serve.

    A vector is `Vector3[Length]`, with its quantity type given.
    """
    if isinstance(target, type) and issubclass(target, ScalarQuantity):
        return True
    return vector_parts(target) is not None


def _is_reading(value: object) -> bool:
    """Return whether `value` is an `Uncertain`, importing nothing to say so."""
    module: Any = modules.get("kuchka.uncertainty")
    return module is not None and isinstance(value, module.Uncertain)


def _load_uncertain(
    argument: object,
    obj: object,
    policy: ArchaicPolicy,
    presence: UnitPresencePolicy,
) -> Any:  # noqa: ANN401 -- an `Uncertain`
    """Read `obj` for a field of `Uncertain[argument]`.

    A type parameter not yet given is read as its bound where that is a quantity type
    with units. Otherwise the field holds a reading that is already built.
    """
    from kuchka.uncertainty import wire as uncertain_wire  # noqa: PLC0415 -- opt-in

    quantity: Any = argument
    if isinstance(argument, TypeVar):
        quantity = argument.__bound__
        try:
            unit_table_of(quantity)
        except TypeError:
            kind = quantity if isinstance(quantity, type) else ScalarQuantity
            if _is_reading(obj) and isinstance(getattr(obj, "nominal", None), kind):
                return obj
            msg = (
                f"{obj!r} is not an Uncertain of {kind.__name__}: text is read once "
                f"the type {argument.__name__} is given, as in Struct[Voltage]."
            )
            raise ParseError(msg) from None
    return uncertain_wire.load(
        obj, cast("Any", quantity), allow_archaic=policy, require_unit=presence
    )


def make_dec_hook(
    *,
    allow_archaic: ArchaicPolicy | bool = ArchaicPolicy.Deny,
    require_unit: UnitPresencePolicy | bool = UnitPresencePolicy.Mandatory,
) -> Callable[[type, Any], Any]:
    """Return a decoding hook for `msgspec` that reads archaic units as asked.

    Parameters
    ----------
    allow_archaic : ArchaicPolicy or bool, optional
        Whether the hook reads archaic units, as `parse` does.
    require_unit : UnitPresencePolicy or bool, optional
        Whether a number with no unit is refused, as `parse` does.

    Returns
    -------
    Callable
        A `dec_hook` that reads a quantity type as `kuchka.wire.load` does and raises
        `NotImplementedError` for every other type.

    Raises
    ------
    TypeError
        `allow_archaic` or `require_unit` is neither its policy nor a `bool`.

    """
    policy = archaic_policy_of(allow_archaic)
    presence = unit_presence_policy_of(require_unit)

    def dec_hook(target: type, obj: Any) -> Any:  # noqa: ANN401 -- msgspec's hook type
        argument = uncertain_argument(target)
        if argument is not None:
            return _load_uncertain(argument, obj, policy, presence)
        if not _is_quantity_type(target):
            raise NotImplementedError
        return load(obj, target, allow_archaic=policy, require_unit=presence)

    return dec_hook


kuchka_dec_hook = make_dec_hook()
"""The `dec_hook` for `msgspec` decoding: it reads the quantity types, and raises
`NotImplementedError` for every other type."""


def kuchka_enc_hook(obj: object) -> Any:  # noqa: ANN401 -- msgspec's hook type
    """Write a quantity as its text, for the `enc_hook` of `msgspec` encoding.

    Parameters
    ----------
    obj : object
        A value `msgspec` cannot write itself.

    Returns
    -------
    str
        `kuchka.wire.dump(obj)` for a quantity, or one with its uncertainty.

    Raises
    ------
    NotImplementedError
        `obj` is no quantity, which lets the hooks of an application take it.

    """
    if isinstance(obj, (ScalarQuantity, Vector2, Vector3)) or _is_reading(obj):
        return dump(cast("Any", obj))
    raise NotImplementedError


def kuchka_schema_hook(target: type) -> dict[str, Any]:
    """Describe a quantity type for `msgspec.json.schema`.

    Parameters
    ----------
    target : type
        A type `msgspec` does not know.

    Returns
    -------
    dict
        The JSON Schema of the quantity type: a string that names it, and for a
        `Proportion` also a number.
        A vector is a string written as numbers in brackets and a unit; `msgspec`
        passes the schema hook the vector class, so the string does not name the
        quantity type.

    Raises
    ------
    NotImplementedError
        `target` is no quantity type.

    """
    if target in {Vector2, Vector3}:
        # msgspec hands the schema hook the class and not `Vector3[Length]`, so the
        # quantity type is not known here.
        name = target.__name__
        example = "[1, 2] m" if target is Vector2 else "[1, 2, 0] m"
        return {
            "type": "string",
            "description": (
                f"A {name}, written as numbers in brackets and a unit, "
                f'such as "{example}".'
            ),
            "examples": [example],
        }
    module: Any = modules.get("kuchka.uncertainty")
    if module is not None and target is module.Uncertain:
        return {
            "type": "string",
            "description": (
                "A value with its standard uncertainty, each a number and a unit, "
                'such as "5 V ± 10 mV".'
            ),
            "examples": ["5 V ± 10 mV"],
        }
    if module is not None and get_origin(target) is module.Uncertain:
        return uncertain_json_schema(get_args(target)[0])
    if not _is_quantity_type(target):
        raise NotImplementedError
    return json_schema(target)


__all__ = ["kuchka_dec_hook", "kuchka_enc_hook", "kuchka_schema_hook", "make_dec_hook"]
