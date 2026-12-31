"""Not a pytest file directly-- run through the checkers, like `should_fail.py`.

The static contract of `kuchka.wire.to_dict` and `kuchka.wire.from_dict`: a measurement
is written as a mapping of JSON values, and a mapping, and only a mapping, is read as
the quantity type that is asked for.
"""

from kuchka import Celsius
from kuchka import Current
from kuchka import DecibelMilliwatt
from kuchka import Length
from kuchka import Metre
from kuchka import Vector2
from kuchka import Vector3
from kuchka import Volt
from kuchka import Voltage
from kuchka import parse
from kuchka import wire
from kuchka.units import DECIBEL_WATT
from kuchka.units.thermal import KELVIN

mapping: dict[str, str | int | float] = wire.to_dict(Volt(1))  # OK
converted = wire.to_dict(Volt(1), unit="mV", form=wire.ValueForm.Float)  # OK
in_kelvin = wire.to_dict(Celsius(20), unit=KELVIN)  # OK
in_dbw: dict[str, str | int | float] = wire.to_dict(
    DecibelMilliwatt(5), unit=DECIBEL_WATT
)
_bool_form = wire.to_dict(Volt(1), form=True)  # type: ignore[call-overload]  # ty: ignore[no-matching-overload]
_not_a_unit = wire.to_dict(Volt(1), unit=5)  # type: ignore[call-overload]  # ty: ignore[no-matching-overload]
_not_a_measurement = wire.to_dict(Voltage)  # type: ignore[call-overload]  # ty: ignore[no-matching-overload]

# The quantity type that is asked for is the one that is read.
read: Voltage = wire.from_dict({"value": "5", "unit": "V"}, Voltage)  # OK
wrong_type: Current = wire.from_dict(mapping, Voltage)  # type: ignore[assignment]  # ty: ignore[invalid-assignment]
_from_text = wire.from_dict("5 V", Voltage)  # type: ignore[call-overload]  # ty: ignore[no-matching-overload]
_not_a_quantity_type = wire.from_dict(mapping, Volt)  # type: ignore[type-var]  # ty: ignore[no-matching-overload]

# A vector is written as text or as a mapping of a list, and read as its type.
stage = Vector3(Metre(1), Metre(2), Metre(0))
written: str = wire.dump(stage)  # OK
vector_mapping: dict[str, str | list[str | int | float]] = wire.to_dict(stage)  # OK
from_text: Vector3[Length] = wire.load("[1, 2, 0] m", Vector3[Length])  # OK
from_vector_mapping: Vector3[Length] = wire.from_dict(
    vector_mapping, Vector3[Length]
)  # OK
parsed: Vector2[Length] = parse("[1, 2] m", Vector2[Length])  # OK
