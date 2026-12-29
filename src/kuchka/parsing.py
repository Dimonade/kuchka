"""Reading a measurement from text.

    from kuchka import Voltage
    from kuchka import parse

    voltage = parse("5 mV", Voltage)

`parse(text, quantity)` reads a number and a unit from `text` and builds a `quantity`
through the table of that type's units, so `"5 mV"` is a `Voltage` of five millivolts.
The caller names the type, because the text of a unit does not say what it measures:
`"5 s"` is a `Time`, an `Instant`, or a `SamplingPeriod`, and each reads it through
its own table.

The text is a number and a unit, with or without a space between them, and a unit
that starts with a digit, such as the `1` of a `Proportion`, takes the space.
The number has an optional sign and is read exactly, in one of two forms:
digits with an optional decimal point and an optional exponent, so `"0.1 V"` is the
exact fraction one tenth of a volt, or two whole numbers around a slash, so `"1/3 V"`
is exactly one third of a volt.
A fraction is written without spaces and without an exponent, and its denominator is
not zero.
A number with no unit is read only where the quantity's table names a unit for it,
which is the ratio of a `Proportion`: `"0.25"` is a ratio of a quarter.
The unit is anything the quantity's own table accepts, so the symbols, the aliases,
and the spoken forms all read.
Text is normalized the way the tables normalize it, so a micro sign, a superscript,
a non-breaking space, and the minus sign U+2212 read as the characters they stand for.

Examples
--------
A voltage, and the same text for the three kinds a second can be:

>>> from kuchka import Instant
>>> from kuchka import SamplingPeriod
>>> from kuchka import Time
>>> from kuchka import Voltage
>>> parse("5 mV", Voltage)
5 mV
>>> parse("5 s", Time)
5 s
>>> type(parse("5 s", Instant)).__name__
'Instant'
>>> type(parse("5 s", SamplingPeriod)).__name__
'SamplingPeriod'

The number is exact, and the space is optional:

>>> from kuchka import Volt
>>> parse("0.1V", Voltage) == Volt(0.1)
True
>>> parse("-4.5e-3 V", Voltage) == Volt(-0.0045)
True

A fraction keeps what a decimal cannot hold:

>>> parse("1/3 V", Voltage) == Volt(1) / 3
True
>>> parse("1/4 V", Voltage)
0.25 V

A proportion needs its unit as well, and a ratio is written `"0.25 ratio"`:

>>> from kuchka import Proportion
>>> parse("25 %", Proportion)
25 %
>>> parse("0.25 ratio", Proportion)
0.25 1
>>> parse("0.25", Voltage)  # doctest: +ELLIPSIS
Traceback (most recent call last):
...
kuchka.errors.ParseError: '0.25' has a number and no unit.

Text that is no measurement of the type raises `ParseError`, and a unit the type does
not have raises `UnknownUnitError`:

>>> parse("5 A", Voltage)  # doctest: +ELLIPSIS
Traceback (most recent call last):
...
kuchka.errors.UnknownUnitError: 'A' is not a unit of Voltage (see VOLTAGE_UNITS).
>>> parse("five volts", Voltage)  # doctest: +ELLIPSIS
Traceback (most recent call last):
...
kuchka.errors.ParseError: ...

Similarly:

>>> parse("42 banana-bzzzt-volt", Voltage)  # doctest: +ELLIPSIS
Traceback (most recent call last):
...
kuchka.errors.UnknownUnitError: ...

Archaic units
-------------
Archaic units are read only when the caller allows them, and only the ones whose
module the application has imported:

>>> from kuchka import Length
>>> from kuchka.units.archaic.russian import length
>>> parse("2 arshin", Length, allow_archaic=True) == length.Arshin(2)
True
>>> parse("2 arshin", Length)  # doctest: +ELLIPSIS
Traceback (most recent call last):
...
kuchka.errors.UnknownUnitError: 'arshin' is not a unit of Length (see LENGTH_UNITS). ...


A text that a modern unit and an archaic unit, or two archaic units, both claim is
ambiguous, and `parse` raises `ParseError` naming the tables.
`ArchaicPolicy.Deny` reads modern units only, and `ArchaicPolicy.Allow` reads the
archaic ones as well; `False` and `True` stand for them.

A number with no unit is refused, since it does not say what it measures, and that holds
for a `Proportion` too: `"40"` could be forty percent or a ratio of forty.
`UnitPresencePolicy.Optional` reads it as a ratio, which suits a text that is known to
be one; `False` and `True` stand for `Optional` and `Mandatory`.

>>> from kuchka import Proportion
>>> parse("40", Proportion)  # doctest: +ELLIPSIS
Traceback (most recent call last):
...
kuchka.errors.ParseError: '40' has no unit, so it does not say what it measures; ...
>>> parse("40 %", Proportion)
40 %
>>> parse("0.25", Proportion, require_unit=UnitPresencePolicy.Optional)
0.25 1

"""

from __future__ import annotations

from typing import TYPE_CHECKING
from typing import Any
from typing import TypeVar
from typing import overload

from kuchka.errors import ParseError
from kuchka.internal.reading import ArchaicPolicy
from kuchka.internal.reading import UnitPresencePolicy
from kuchka.internal.reading import archaic_policy_of
from kuchka.internal.reading import split_number
from kuchka.internal.reading import unit_constructor
from kuchka.internal.reading import unit_presence_policy_of
from kuchka.internal.reading import unit_required_message
from kuchka.internal.reading import unit_table_of
from kuchka.internal.spelling import normalize
from kuchka.internal.vector_wire import name_of
from kuchka.internal.vector_wire import split_text
from kuchka.internal.vector_wire import vector_parts

if TYPE_CHECKING:
    from collections.abc import Callable

    from kuchka.quantities.base.storage import ScalarQuantity
    from kuchka.vectors import Vector2
    from kuchka.vectors import Vector3

_ScalarT = TypeVar("_ScalarT", bound="ScalarQuantity[Any]")
_VectorT = TypeVar("_VectorT", bound="Vector2[Any] | Vector3[Any]")


@overload
def parse(
    value: str,
    quantity: type[_VectorT],
    allow_archaic: ArchaicPolicy | bool = ...,  # noqa: FBT001 -- a policy, or its two bool shorthands
    *,
    require_unit: UnitPresencePolicy | bool = ...,
) -> _VectorT: ...


@overload
def parse(
    value: str,
    quantity: Callable[..., _VectorT],
    allow_archaic: ArchaicPolicy | bool = ...,  # noqa: FBT001 -- a policy, or its two bool shorthands
    *,
    require_unit: UnitPresencePolicy | bool = ...,
) -> _VectorT: ...


@overload
def parse(
    value: str,
    quantity: type[_ScalarT],
    allow_archaic: ArchaicPolicy | bool = ...,  # noqa: FBT001 -- a policy, or its two bool shorthands
    *,
    require_unit: UnitPresencePolicy | bool = ...,
) -> _ScalarT: ...


def parse(
    value: str,
    quantity: Any,
    allow_archaic: ArchaicPolicy | bool = ArchaicPolicy.Deny,  # noqa: FBT001 -- a policy, or its two bool shorthands
    *,
    require_unit: UnitPresencePolicy | bool = UnitPresencePolicy.Mandatory,
) -> Any:
    """Read `value`, a number and a unit, as a measurement of type `quantity`.

    Parameters
    ----------
    value : str
        The text, such as ``"5 mV"``, ``"-40 °C"``, ``"1.5e3 Hz"``, ``"1/3 V"``, or
        ``"0.25"`` for a `Proportion`.
    quantity : type
        The quantity type to build, such as `Voltage`.
        Its own table of unit spellings reads the unit.
    allow_archaic : ArchaicPolicy or bool, optional
        Whether to read archaic units as well, from the archaic modules the
        application has imported.
        `True` is `ArchaicPolicy.Allow` and `False` is `ArchaicPolicy.Deny`.
    require_unit : UnitPresencePolicy or bool, optional
        Whether a number with no unit is refused.
        `True`, the default, is `UnitPresencePolicy.Mandatory`; `False` is
        `UnitPresencePolicy.Optional`, which reads such a number in the bare unit of a
        quantity that has one, the ratio of a `Proportion`.

    Returns
    -------
    _QuantityT
        The measurement, built in the unit the text named.

    Raises
    ------
    ParseError
        The text has no number, or a number with no unit (unless `require_unit` is
        `Optional` and the quantity has a bare unit), writes its number in a form that
        is not read, writes a fraction with a zero denominator, writes a number
        outside the numeric limits of the library, or names a unit that two tables
        claim.
    UnknownUnitError
        The unit is no unit of `quantity`.
    TypeError
        `value` is not text, `quantity` is not a quantity type, or `allow_archaic` or
        `require_unit` is neither its policy nor a `bool`.

    Examples
    --------
    >>> from kuchka import Voltage
    >>> parse("5 mV", Voltage)
    5 mV

    """
    policy = archaic_policy_of(allow_archaic)
    presence = unit_presence_policy_of(require_unit)
    parts = vector_parts(quantity)
    if parts is not None:
        return _parse_vector(value, parts, policy, presence)
    unit_table_of(quantity)
    if not isinstance(value, str):
        msg = f"parse reads text, not {type(value).__name__}."
        raise TypeError(msg)
    text = normalize(value).strip()
    number, unit_text = split_number(text, value)
    constructor = _constructor(quantity, unit_text, (value, text), policy, presence)
    return constructor(number)


def _constructor(
    quantity: type[Any],
    unit_text: str,
    written: tuple[str, str],
    policy: ArchaicPolicy,
    presence: UnitPresencePolicy,
) -> Callable[[Any], Any]:
    """Return what builds a `quantity` from a number, in the unit that was written.

    `written` is the text as the caller wrote it and as it was normalized, for the
    messages.
    """
    table = unit_table_of(quantity)
    if unit_text:
        return unit_constructor(quantity, table, unit_text, policy)
    original, text = written
    bare = table.bare
    if bare is None:
        msg = f"{original!r} has a number and no unit."
        raise ParseError(msg)
    if presence is UnitPresencePolicy.Mandatory:
        raise ParseError(unit_required_message(text, quantity, table))
    return bare[1]


def _parse_vector(
    value: object,
    parts: tuple[type[Any], type[Any]],
    policy: ArchaicPolicy,
    presence: UnitPresencePolicy,
) -> Any:  # noqa: ANN401 -- an instance of the vector type, which the overloads type
    """Read the text of a vector: numbers in brackets and the unit of all of them."""
    vector, component = parts
    if not isinstance(value, str):
        msg = f"parse reads text, not {type(value).__name__}."
        raise TypeError(msg)
    numbers, unit_text = split_text(value, vector, component)
    magnitudes = []
    for text in numbers:
        number, inside = split_number(text, value)
        if inside:
            msg = (
                f"a {name_of(vector, component)} writes its unit once, after the "
                f"brackets, and {value!r} has {inside!r} inside them."
            )
            raise ParseError(msg)
        magnitudes.append(number)
    constructor = _constructor(
        component, unit_text, (value, normalize(value).strip()), policy, presence
    )
    components = [constructor(number) for number in magnitudes]
    return vector(*components)


__all__ = ["ArchaicPolicy", "UnitPresencePolicy", "parse"]
