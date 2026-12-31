"""What every checker infers when an uncertain reading crosses the wire."""

from __future__ import annotations

from typing import assert_type

from kuchka import Decibel
from kuchka import DecibelMilliwatt
from kuchka import PowerLevel
from kuchka import Temperature
from kuchka import Volt
from kuchka import Voltage
from kuchka import wire
from kuchka.uncertainty import Uncertain
from kuchka.uncertainty import plus_minus
from kuchka.uncertainty import wire as uncertain_wire
from kuchka.units import DECIBEL_WATT

reading = plus_minus(Volt(5), Volt(1))

assert_type(wire.dump(reading), str)
assert_type(uncertain_wire.load("5 V ± 1 V", Voltage), Uncertain[Voltage])
assert_type(uncertain_wire.load("20 °C ± 1 ΔK", Temperature), Uncertain[Temperature])
data = wire.to_dict(reading)
assert_type(data, dict[str, str | int | float | dict[str, str | int | float]])
assert_type(uncertain_wire.from_dict(data, Voltage), Uncertain[Voltage])
assert_type(uncertain_wire.load(reading, Voltage).nominal, Voltage)
assert_type(wire.load("5 V", Voltage), Voltage)
assert_type(wire.to_dict(Volt(1)), dict[str, str | int | float])
level = plus_minus(DecibelMilliwatt(5), Decibel(1))
level_data = wire.to_dict(level, unit=DECIBEL_WATT)
assert_type(level_data, dict[str, str | int | float | dict[str, str | int | float]])
assert_type(uncertain_wire.from_dict(level_data, PowerLevel), Uncertain[PowerLevel])

_annotated: Uncertain[Voltage] = uncertain_wire.load("5 V ± 1 V", Voltage)
_wrong_type: Uncertain[Temperature] = uncertain_wire.load("5 V ± 1 V", Voltage)  # type: ignore[arg-type]  # ty: ignore[invalid-assignment]
_wrong_mapping_type: Uncertain[Temperature] = uncertain_wire.from_dict(data, Voltage)  # type: ignore[arg-type]  # ty: ignore[invalid-assignment]
_not_a_reading: Voltage = uncertain_wire.load("5 V ± 1 V", Voltage)  # type: ignore[assignment]  # ty: ignore[invalid-assignment]
