# The wire form: a measurement as data

A configuration file, a JSON payload, a database column, and a command line carry a measurement as plain data, and the typed value comes back when the data enters the program.
`kuchka.wire` is the pair of functions for that crossing: `dump` writes a measurement as one string, and `load` reads what a boundary delivered into the quantity type a field holds.

## The form

The written form is the exact number, a space, and the unit's display symbol:

```python
from fractions import Fraction

from kuchka import Celsius
from kuchka import Millivolt
from kuchka import Voltage
from kuchka import Volt
from kuchka import wire

wire.dump(Millivolt(2800))  # '2800 mV'
wire.dump(Volt(4.2))  # '4.2 V'
wire.dump(Celsius(-40))  # '-40 °C'
wire.dump(Volt(Fraction(1, 3)))  # '1/3 V'
wire.load("1/3 V", Voltage) == Volt(Fraction(1, 3))  # True
```

The number is the magnitude in the unit the measurement displays in, so a value comes back in the unit it was written in, and every shape and every published unit works: temperatures, angles, levels, and the rest.
A magnitude that is a terminating decimal is written as a decimal, and any other is written as a fraction, so no digit is rounded away.
`str(Volt(Fraction(1, 3)))` rounds to 28 digits for reading, which is why display is not the wire form.

A string is the form because every format a boundary uses can carry one: TOML, YAML, JSON, environment variables, command lines, CSV cells.
The text is also what `parse` reads, so `parse(wire.dump(value), type(value))` is the value that was written.

## Reading

`load(value, quantity)` takes what the boundary delivered for a field of one quantity type:

| What arrives                                  | What `load` does                       |
| --------------------------------------------- | -------------------------------------- |
| an instance of `quantity`                     | returns it unchanged                   |
| text, `"2800 mV"`                             | reads it as `parse` does               |
| a mapping, `{"value": "7/3", "unit": "mV"}`   | reads the number and the unit spelling |
| a number, for a `Proportion` that is optional | reads it as a ratio                    |

```python
from kuchka import Proportion

wire.load({"value": "2800", "unit": "millivolts"}, Voltage)  # 2800 mV
wire.load("25 %", Proportion)  # 25 %
wire.load("0.25 ratio", Proportion)  # 0.25 1
wire.load(0.25, Proportion, require_unit=False)  # 0.25 1
```

The mapping is read and never written, so a file written by hand in that shape loads, and the one written form stays a single string.
Its value is a number or the text of one, and a `float` is read by the digits it shows, the way the unit constructors read it, so `0.1` is one tenth.
The unit is read through the table of the type, so every spelling in [Unit spellings](unit_spellings.md) works.

Everything else is refused, and a number with no unit is refused for every quantity that needs one:

```python
from kuchka import Ampere

wire.load(2.8, Voltage)  # rejected: `ParseError`.
wire.load(40, Proportion)  # rejected: `ParseError`.
wire.load("150 mA", Voltage)  # rejected: `UnknownUnitError`.
wire.load(Ampere(1), Voltage)  # rejected: `ParseError`.
wire.load(True, Proportion)  # rejected: `ParseError`.
```

A bare `2.8` does not say whether it is volts, and a binary float from a file has already lost digits before the program sees it.
A proportion is no exception, though its table names the ratio as its bare unit: `40` could be forty percent or a ratio of forty, which is `4000 %`, and a silent hundredfold error in a configuration is worse than a refusal.
The refusal says what to write, `"40 %"` or `"40 ratio"`, and `require_unit` decides it for `parse`, `load`, and each bridge.
`UnitPresencePolicy.Mandatory` is the default and `True` stands for it; `UnitPresencePolicy.Optional`, or `False`, reads a number with no unit in the bare unit of a quantity that has one, the ratio of a `Proportion`, and still refuses it for every other quantity.
Use it for a text that is known to be a ratio, and note that `25` is then a ratio of twenty-five and a percent is written `"25 %"`.

## As a mapping

A JSON document or a database row often wants the number and the unit as two fields, and `to_dict` writes the same exact data that way, with `from_dict` as its reader:

```python
from kuchka import Millivolt
from kuchka import Voltage

wire.to_dict(Millivolt(2800))  # {'value': '2800', 'unit': 'mV'}
wire.to_dict(Volt(1) / 3)  # {'value': '1/3', 'unit': 'V'}
wire.from_dict({"value": "1/3", "unit": "V"}, Voltage) == Volt(1) / 3  # True
wire.from_dict({"value": "5", "unit": "mA"}, Voltage)  # rejected: `UnknownUnitError`.
wire.from_dict({"value": True, "unit": "V"}, Voltage)  # rejected: `ParseError`.
wire.from_dict("5 V", Voltage)  # rejected: `ParseError`.
```

The value is the text that `dump` writes, a decimal when the magnitude terminates and a fraction when it does not, so no digit is rounded away and the unit is the one the measurement displays in.
A ratio keeps its symbol, `1`, in the text of `dump` too (`0.25 1`), so what `dump` writes is read back by default, and `from_dict` needs both keys always.
The text of `dump` remains the canonical form, and `load` reads both.

`unit` writes the measurement in another unit of its quantity, given as a unit constant such as `VOLT` or as a spelling the table of the quantity reads, and the conversion is exact; anything else, a unit of another quantity included, is refused:

```python
wire.to_dict(Millivolt(2800), unit="V")  # {'value': '2.8', 'unit': 'V'}
wire.to_dict(Celsius(20), unit="K")  # {'value': '293.15', 'unit': 'K'}
wire.to_dict(Volt(1), unit="mA")  # rejected: `UnknownUnitError`.
wire.to_dict(Volt(1), unit=5)  # rejected: `InvalidConversionError`.
```

A consumer that accepts only JSON numbers gets `form=wire.ValueForm.Float`, which writes `value` as an `int` when the magnitude is whole and as a `float` otherwise; the default is `ValueForm.Exact`, and nothing else is a form, a `bool` included:

```python
wire.to_dict(Volt(4.2), form=wire.ValueForm.Float)  # {'value': 4.2, 'unit': 'V'}
wire.to_dict(
    Millivolt(2800), form=wire.ValueForm.Float
)  # {'value': 2800, 'unit': 'mV'}
wire.to_dict(Volt(1), form=True)  # rejected: `TypeError`.
```

A float is exact only where it reads back to the same decimal: `4.2` does, and a third of a volt does not, so the default is the one that round-trips.
A magnitude beyond the range of a `float`, or so small that a `float` would write it as zero, is refused with an `InvalidMeasurementError` and never written as a wrong number.

## With a standard uncertainty

`wire.dump` writes the nominal value and its uncertainty with their own units, separated by `±`. The reader also accepts `+/-`.
`wire.to_dict` writes the nominal `value` and `unit` and adds an `uncertainty` mapping with its own `value` and `unit`. When reading a mapping, `uncertainty` must be a mapping too.
To read either form, use the opt-in `kuchka.uncertainty.wire` readers and pass the nominal quantity type:

```python
from kuchka.uncertainty import plus_minus
from kuchka.uncertainty import wire as uncertain_wire

reading = plus_minus(Volt(5), Millivolt(10))
wire.dump(reading)  # '5 V ± 10 mV'
uncertain_wire.load("5 V +/- 10 mV", Voltage) == reading  # True
uncertain_wire.from_dict(wire.to_dict(reading), Voltage) == reading  # True
```

Both readers return `Uncertain[Voltage]` for a `Voltage` target.
With a point on a scale, write the uncertainty in a difference unit, as in `"20 °C ± 0.5 ΔC"`.
An uncertainty read back is independent: the wire form does not carry correlations.

## Errors

Every refusal of data is a `ParseError`, and a `ParseError` is a `ValueError`: text that is no measurement of the type, an unknown unit, a number with no unit, a measurement of another quantity type, and a value the quantity cannot hold, such as `-300 °C`.
A framework that reports the `ValueError` of a validator as a validation error needs nothing else, and one `except ParseError` around the loading of a file catches every bad value in it.
A `TypeError` marks a mistake in the program, such as a quantity that is no quantity type with units.

## In an attrs class

`kuchka.attrs.parse_field(Voltage)` is `load` for one quantity type, as the converter of an `attrs` field:

```python
from collections.abc import Mapping

import attrs

from kuchka import Voltage
from kuchka.attrs import parse_field


@attrs.define(frozen=True)
class SensorSpec:
    threshold: Voltage = attrs.field(converter=parse_field(Voltage))


SensorSpec("2800 mV").threshold  # 2800 mV
SensorSpec(3.3)  # rejected: `ParseError`.
```

The attribute is a `Voltage` whatever arrived, and a value that is no voltage fails when the instance is made, with a `ValueError` that says why.
What the converter raises begins with the name of the field, such as `threshold: 'mA' is not a unit of Voltage`.
`attrs` is imported when a converter is made, and needs no extra.

`kuchka.attrs.FieldParser[Voltage]` is the same converter, and the spelling that `mypy`, `pyright`, `ty`, and `pyrefly` all read, so `SensorSpec(3.3)` is a static error:

```python
from kuchka.attrs import FieldParser


@attrs.define(frozen=True)
class Supply:
    limit: Voltage = attrs.field(converter=FieldParser[Voltage])


Supply("2800 mV").limit  # 2800 mV
```

`pyright` also reads `parse_field(Voltage)` in full.
`mypy` reports it as unsupported, because its `attrs` plugin takes no call as a converter.
kuchka spells around this with `FieldParser` instead of shipping a `mypy` plugin, which would have to follow the internals of `mypy` from release to release.
A field that needs `require_unit` or `allow_archaic` takes `parse_field`, and under `mypy` a named function:

```python
from kuchka import wire


def to_voltage(value: Voltage | str | Mapping[str, object]) -> Voltage:
    return wire.load(value, Voltage)


@attrs.define(frozen=True)
class Probe:
    limit: Voltage = attrs.field(converter=to_voltage)


Probe("1 V").limit  # 1 V
```

## In a Pydantic model

`kuchka.pydantic.Quantity` is `load` and `dump` as a Pydantic v2 field; it needs the extra, `pip install kuchka[pydantic]`:

```python
from typing import Annotated

from pydantic import BaseModel

from kuchka.pydantic import Quantity


class PowerSupplyConfig(BaseModel):
    max_voltage: Annotated[Voltage, Quantity]


config = PowerSupplyConfig.model_validate({"max_voltage": "2800 mV"})
config.max_voltage  # 2800 mV
config.model_dump_json()  # '{"max_voltage":"2800 mV"}'
PowerSupplyConfig.model_validate_json(config.model_dump_json()) == config  # True
PowerSupplyConfig.model_validate({"max_voltage": 3.3})  # rejected: `ValueError`.
```

The refusals of `load` are `ValueError`s, so Pydantic reports them as its `ValidationError`, which is a `ValueError` too, and the message says what to write.
`model_dump()` keeps the `Voltage`, and `model_dump(mode="json")` writes the text, which validation reads back exactly, in the unit it was written in.
The JSON Schema of the field is a string whose description names the quantity (a `Proportion` also allows a number where `Quantity(require_unit=False)` does).
A field may be optional, in a list, or in a dict, and `Quantity(allow_archaic=True)` reads archaic units.

Both type checkers type the attribute as `Voltage`.
The constructor of a model takes the annotated type, so `PowerSupplyConfig(max_voltage="2800 mV")` is reported by `mypy` and `pyright` and works at runtime; data from a file or a payload enters through `model_validate` and `model_validate_json`, which take any data.

## In a msgspec struct

`kuchka.msgspec` has the hooks that `msgspec` calls for a type it does not know; it needs the extra, `pip install kuchka[msgspec]`:

```python
import msgspec

from kuchka.msgspec import kuchka_dec_hook
from kuchka.msgspec import kuchka_enc_hook


class Payload(msgspec.Struct):
    v: Voltage


payload = msgspec.json.decode(b'{"v": "4.2 V"}', type=Payload, dec_hook=kuchka_dec_hook)
payload.v  # 4.2 V
msgspec.json.encode(payload, enc_hook=kuchka_enc_hook)  # b'{"v":"4.2 V"}'
msgspec.json.decode(
    b'{"v": 3.3}', type=Payload, dec_hook=kuchka_dec_hook
)  # rejected: `ValueError`.
```

The decoding hook is `load` and the encoding hook is `dump`.
A refusal is a `ParseError`, a `ValueError`, so `msgspec` reports it as its `ValidationError` with the path of the field, such as `` at `$.v` ``.
Both hooks raise `NotImplementedError` for what is not a quantity, the protocol `msgspec` defines, so an application chains them with its own hooks.
`msgspec.json.schema` refuses a type it does not know, and `kuchka_schema_hook` describes the quantity types to it: `msgspec.json.schema(Payload, schema_hook=kuchka_schema_hook)`.
`make_dec_hook(allow_archaic=True)` makes a decoding hook that reads archaic units.
The same text works in every `msgspec` format and in `msgspec.convert` and `msgspec.to_builtins`.

A field may also limit its range, with `Bounds` from the same bridge; see [Bounds](bounds.md).

## Vectors

A `Vector2` or `Vector3` is written as the exact numbers of its components in brackets and the unit once, after them, because the components are quantities of one type shown in one unit:

```python
from kuchka import Length
from kuchka import Metre
from kuchka import Vector3
from kuchka import wire

stage = Vector3(Metre(1), Metre(2), Metre(0))
wire.dump(stage)  # '[1, 2, 0] m'
wire.load("[1, 2, 0] m", Vector3[Length]) == stage  # True
wire.to_dict(stage)  # {'value': ['1', '2', '0'], 'unit': 'm'}
```

A field names the quantity type of its vector, `Vector3[Length]`, as it names the type of a measurement, and `parse`, `load`, and `from_dict` read it the same way.
Each component is read as a measurement is, with the same numbers, unit spellings, archaic policy, and limits, so `[1/3, 0.5, 2e-3] V` is exact.
The mapping form is a list of the `value`s and the one `unit`.

What is not a vector of the type is a `ParseError`: text that is not in brackets, a number of components that the vector does not have, an empty component, and a component with a unit of its own, as in `[1 m, 2 mm, 0 m]`.
A vector type with no quantity type, such as a bare `Vector3`, says nothing about what to read, and is a `TypeError`.
In a Pydantic model the field is `Annotated[Vector3[Length], Quantity]`, in a msgspec struct it is `Vector3[Length]` with the same hooks, and in an attrs class it is `parse_field(Vector3[Length])`.
The JSON Schema is a string that is written as numbers in brackets and a unit, and msgspec hands its schema hook the class and not the quantity type, so there the string does not name it.

## Archaic units

An archaic unit is written like any other.
`load` reads it back only when asked, with the same `allow_archaic` argument that `parse` takes, so a file that holds one needs the same opt-in on the way in.

## Limits

The numbers that `parse` reads are held to the numeric limits of the library, a fraction included, so a payload cannot make the program build a number of a million digits.
A magnitude whose decimal form would pass the limits is written as a fraction, and a round trip is exact for every magnitude the limits admit.
