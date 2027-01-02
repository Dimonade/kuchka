"""Quantity fields for `attrs` classes.

    import attrs

    from kuchka import Voltage
    from kuchka.attrs import parse_field


    @attrs.define(frozen=True)
    class SensorSpec:
        threshold: Voltage = attrs.field(converter=parse_field(Voltage))

`parse_field(Voltage)` is a converter for `attrs.field`: it reads what a caller or a
loader hands the class into a `Voltage`, so the attribute is a `Voltage` whatever
arrived, and a value that is no voltage fails when the instance is made.
It reads what `kuchka.wire.load` reads: a `Voltage`, text such as `"2800 mV"` or
`"1/3 V"`, and a mapping of a `"value"` and a `"unit"`; a number with no unit is
refused, and `parse_field(Proportion, require_unit=False)` reads it as a ratio.

For a field with an uncertainty, `Uncertain[Voltage]`, the converter is
`kuchka.uncertainty.attrs.parse_field(Voltage)`.

`attrs` is imported when a converter is made, and needs no extra to install.
What the converter raises for a field begins with the name of the field.
`Bounds(gt=Volt(0), le=Volt(60))` is the validator that limits the range of the field.

Static types
------------
`FieldParser[Voltage]` is the same converter, spelled so that `mypy`, `pyright`, `ty`,
and `pyrefly` all read it: the `__init__` takes a `Voltage`, a `str`, or a mapping, so
a bare number is an error before the program runs.

`parse_field(Voltage)` is read in full by `pyright`.
The `attrs` plugin of `mypy` takes no call as a converter, so `mypy` reports it as
unsupported and types the `__init__` parameter as `Any`.
A field that needs `allow_archaic` or `require_unit` is typed under `mypy` by a named
function that calls `kuchka.wire.load`.

Examples
--------
>>> import attrs
>>> from kuchka import Proportion
>>> from kuchka import Volt
>>> from kuchka import Voltage
>>> from kuchka.attrs import parse_field
>>> @attrs.define(frozen=True)
... class SensorSpec:
...     threshold: Voltage = attrs.field(converter=parse_field(Voltage))
...     duty: Proportion = attrs.field(converter=parse_field(Proportion))
>>> SensorSpec("2800 mV", "25 %")
SensorSpec(threshold=2800 mV, duty=25 %)
>>> SensorSpec(Volt(3.3), "25 %").threshold
3.3 V

A value that is no voltage raises `ParseError`, a `ValueError`, when the instance is
made:

>>> SensorSpec("150 mA", 0.25)  # doctest: +ELLIPSIS
Traceback (most recent call last):
...
kuchka.errors.UnknownUnitError: threshold: 'mA' is not a unit of Voltage (see ...).

"""

from __future__ import annotations

from typing import TYPE_CHECKING
from typing import Any
from typing import Generic
from typing import Literal
from typing import TypeVar
from typing import overload

from kuchka.bounds import Bounds as _Bounds
from kuchka.errors import BoundsError
from kuchka.internal.attrs_converter import field_converter
from kuchka.internal.reading import ArchaicPolicy
from kuchka.internal.reading import UnitPresencePolicy
from kuchka.internal.reading import archaic_policy_of
from kuchka.internal.reading import unit_presence_policy_of
from kuchka.internal.reading import unit_table_of
from kuchka.internal.vector_wire import name_of
from kuchka.internal.vector_wire import vector_parts
from kuchka.internal.wire_schema import uncertain_argument
from kuchka.quantities.base.ordering import _OrderedScalarMixin
from kuchka.wire import load

if TYPE_CHECKING:
    from collections.abc import Callable
    from collections.abc import Mapping
    from decimal import Decimal
    from fractions import Fraction

    from attrs import Attribute

    from kuchka.quantities import Proportion
    from kuchka.quantities.base.storage import ScalarQuantity
    from kuchka.vectors import Vector2
    from kuchka.vectors import Vector3

_QuantityT = TypeVar("_QuantityT", bound="ScalarQuantity[Any]")
_OrderedT = TypeVar("_OrderedT", bound=_OrderedScalarMixin)
_VectorT = TypeVar("_VectorT", bound="Vector2[Any] | Vector3[Any]")


@overload
def parse_field(
    quantity: type[_VectorT],
    *,
    allow_archaic: ArchaicPolicy | bool = ...,
    require_unit: UnitPresencePolicy | bool = ...,
) -> Callable[[_VectorT | str | Mapping[str, object]], _VectorT]: ...


@overload
def parse_field(
    quantity: Callable[..., _VectorT],
    *,
    allow_archaic: ArchaicPolicy | bool = ...,
    require_unit: UnitPresencePolicy | bool = ...,
) -> Callable[[_VectorT | str | Mapping[str, object]], _VectorT]: ...


@overload
def parse_field(
    quantity: type[Proportion],
    *,
    allow_archaic: ArchaicPolicy | bool = ...,
    require_unit: Literal[False, UnitPresencePolicy.Optional],
) -> Callable[
    [Proportion | str | Mapping[str, object] | float | Decimal | Fraction], Proportion
]: ...


@overload
def parse_field(
    quantity: type[_QuantityT],
    *,
    allow_archaic: ArchaicPolicy | bool = ...,
    require_unit: UnitPresencePolicy | bool = ...,
) -> Callable[[_QuantityT | str | Mapping[str, object]], _QuantityT]: ...


def parse_field(
    quantity: Any,
    *,
    allow_archaic: ArchaicPolicy | bool = ArchaicPolicy.Deny,
    require_unit: UnitPresencePolicy | bool = UnitPresencePolicy.Mandatory,
) -> Callable[[Any], Any]:
    """Return a converter that reads a value as a measurement of type `quantity`.

    Parameters
    ----------
    quantity : type
        The quantity type of the field, such as `Voltage`.
    allow_archaic : ArchaicPolicy or bool, optional
        Whether the converter reads archaic units, as `parse` does.
    require_unit : UnitPresencePolicy or bool, optional
        Whether a number with no unit is refused, as `parse` does; `False` lets a
        `Proportion` field read a number as a ratio.

    Returns
    -------
    Callable
        A function for `attrs.field(converter=...)`.
        It returns an instance of `quantity` unchanged, reads text and a mapping of a
        `"value"` and a `"unit"`, and for a `Proportion` with `require_unit=False` reads
        a number, all as `kuchka.wire.load` does.
        Anything else raises `ParseError`, which is a `ValueError`.

    Raises
    ------
    TypeError
        `quantity` is no quantity type with units, or `allow_archaic` is neither an
        `ArchaicPolicy` nor a `bool`, raised when the converter is made, which is
        when the class is defined.

    Examples
    --------
    >>> from kuchka import Voltage
    >>> convert = parse_field(Voltage)
    >>> convert("2800 mV")
    2800 mV

    """
    policy = archaic_policy_of(allow_archaic)
    presence = unit_presence_policy_of(require_unit)
    if uncertain_argument(quantity) is not None:
        msg = (
            "for a field with an uncertainty, name the quantity type in "
            "`kuchka.uncertainty.attrs.parse_field`, as in parse_field(Voltage)."
        )
        raise TypeError(msg)
    parts = vector_parts(quantity)
    unit_table_of(quantity if parts is None else parts[1])

    def convert(value: object) -> Any:  # noqa: ANN401 -- an instance of `quantity`
        return load(value, quantity, allow_archaic=policy, require_unit=presence)

    name = quantity.__name__ if parts is None else name_of(*parts)
    convert.__name__ = convert.__qualname__ = f"parse_field({name})"
    return field_converter(convert)


_FieldT = TypeVar("_FieldT", bound="ScalarQuantity[Any] | Vector2[Any] | Vector3[Any]")

if TYPE_CHECKING:

    class FieldParser(Generic[_FieldT]):
        """`parse_field` written as `FieldParser[Voltage]`, which every checker reads.

        The static shape of a class whose construction returns the measurement, which
        is what the `attrs` plugin of `mypy` takes a converter's types from.
        """

        def __new__(  # type: ignore[misc]
            cls, value: _FieldT | str | Mapping[str, object]
        ) -> _FieldT:
            """Give the type of the measurement that the converter returns."""
            raise NotImplementedError

else:

    class FieldParser:
        """`parse_field` written as `FieldParser[Voltage]`, which every checker reads.

            limit: Voltage = attrs.field(converter=FieldParser[Voltage])

        `FieldParser[Voltage]` is `parse_field(Voltage)`.
        A field that needs `allow_archaic` or `require_unit` is written with
        `parse_field`.

        Examples
        --------
        >>> from kuchka import Voltage
        >>> from kuchka.attrs import FieldParser
        >>> FieldParser[Voltage]("2800 mV")
        2800 mV

        """

        def __class_getitem__(cls, quantity: Any) -> Any:  # noqa: ANN401
            return parse_field(quantity)


class Bounds(_Bounds[_OrderedT]):
    """The range an `attrs` quantity field accepts, as the validator of the field.

        threshold: Voltage = attrs.field(
            converter=parse_field(Voltage), validator=Bounds(gt=Volt(0), le=Volt(60))
        )

    `kuchka.bounds.Bounds` as an `attrs` validator, which attrs runs after the
    converter: a value outside the range raises `BoundsError`, a `ValueError`, that
    names the attribute and writes the value and the bound.
    A converter and bounds of different quantity types are reported, with the
    attribute, when the instance is made.
    """

    def __call__(
        self,
        instance: object,  # noqa: ARG002 -- the protocol of an attrs validator
        attribute: Attribute[Any],
        value: _OrderedT,
    ) -> None:
        """Raise `BoundsError` unless `value` is within the bounds."""
        try:
            self.check(value)
        except BoundsError as exc:
            msg = f"{attribute.name}: {exc}"
            raise BoundsError(msg) from exc
        except TypeError as exc:
            msg = f"{attribute.name}: {exc}"
            raise TypeError(msg) from exc


__all__ = ["Bounds", "FieldParser", "parse_field"]
