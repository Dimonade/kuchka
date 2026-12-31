"""What every checker infers for `kuchka.wire` with an `Uncertain`."""

from __future__ import annotations

from typing import assert_type

from kuchka import Temperature
from kuchka import Volt
from kuchka import Voltage
from kuchka import wire
from kuchka.uncertainty import Uncertain
from kuchka.uncertainty import plus_minus

reading = plus_minus(Volt(5), Volt(1))

assert_type(wire.dump(reading), str)
assert_type(wire.load("5 V ± 1 V", Uncertain[Voltage]), Uncertain[Voltage])
assert_type(wire.load("20 °C ± 1 ΔK", Uncertain[Temperature]), Uncertain[Temperature])
data = wire.to_dict(reading)
assert_type(data, dict[str, str | int | float | dict[str, str | int | float]])
assert_type(wire.from_dict(data, Uncertain[Voltage]), Uncertain[Voltage])
assert_type(wire.load("5 V", Voltage), Voltage)
assert_type(wire.to_dict(Volt(1)), dict[str, str | int | float])

_wrong_type: Uncertain[Temperature] = wire.load("5 V ± 1 V", Uncertain[Voltage])  # type: ignore[arg-type]  # ty: ignore[invalid-assignment]
_not_a_reading: Voltage = wire.load("5 V ± 1 V", Uncertain[Voltage])  # type: ignore[assignment]  # ty: ignore[invalid-assignment]
