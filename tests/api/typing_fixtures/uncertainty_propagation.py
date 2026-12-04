"""Not a pytest file directly-- run through mypy and pyright.

The static contract of first-order additive and scalar uncertainty propagation.
"""

from typing import assert_type

from kuchka import Ampere
from kuchka import Angle
from kuchka import Celsius
from kuchka import Current
from kuchka import Decibel
from kuchka import DecibelWatt
from kuchka import DeltaCelsius
from kuchka import LogarithmicRatio
from kuchka import PowerLevel
from kuchka import Temperature
from kuchka import TemperatureDelta
from kuchka import Volt
from kuchka import Voltage
from kuchka.uncertainty import Uncertain
from kuchka.uncertainty import plus_minus
from kuchka.units import Degree

voltage = plus_minus(Volt(10), Volt(3))
other_voltage = plus_minus(Volt(2), Volt(4))
assert_type(voltage + other_voltage, Uncertain[Voltage])
assert_type(voltage - other_voltage, Uncertain[Voltage])
assert_type(voltage + Volt(2), Uncertain[Voltage])
assert_type(Volt(2) + voltage, Uncertain[Voltage])
assert_type(voltage - Volt(2), Uncertain[Voltage])
assert_type(Volt(2) - voltage, Uncertain[Voltage])
assert_type(-voltage, Uncertain[Voltage])
assert_type(voltage * 2, Uncertain[Voltage])
assert_type(2 * voltage, Uncertain[Voltage])
assert_type(voltage / 2, Uncertain[Voltage])

temperature = plus_minus(Celsius(20), DeltaCelsius(1))
difference = plus_minus(DeltaCelsius(2), DeltaCelsius(1))
assert_type(temperature + difference, Uncertain[Temperature])
assert_type(difference + temperature, Uncertain[Temperature])
assert_type(temperature - difference, Uncertain[Temperature])
assert_type(temperature - temperature, Uncertain[TemperatureDelta])
assert_type(Celsius(30) - temperature, Uncertain[TemperatureDelta])
assert_type(Celsius(30) + difference, Uncertain[Temperature])
assert_type(Celsius(30) - difference, Uncertain[Temperature])

level = plus_minus(DecibelWatt(10), Decibel(1))
ratio = plus_minus(Decibel(3), Decibel(1))
assert_type(level, Uncertain[PowerLevel])
assert_type(level.uncertainty, LogarithmicRatio)
assert_type(level + ratio, Uncertain[PowerLevel])
assert_type(ratio + level, Uncertain[PowerLevel])
assert_type(level - ratio, Uncertain[PowerLevel])
assert_type(level - level, Uncertain[LogarithmicRatio])

angle = plus_minus(Degree(20), Degree(1))
assert_type(-angle, Uncertain[Angle])
assert_type(angle * 2, Uncertain[Angle])

current = plus_minus(Ampere(1), Ampere(1))
_different_types = voltage + current  # type: ignore[operator]  # ty: ignore[unsupported-operator]
_point_plus_point = temperature + temperature  # type: ignore[operator]  # ty: ignore[unsupported-operator]
_delta_minus_point = difference - temperature  # type: ignore[operator]  # ty: ignore[unsupported-operator]
_scale_point = temperature * 2  # type: ignore[operator]  # ty: ignore[unsupported-operator]
_absolute_voltage: object = abs(voltage)  # type: ignore[arg-type]  # ty: ignore[invalid-argument-type]
_absolute_angle: object = abs(angle)  # type: ignore[arg-type]  # ty: ignore[invalid-argument-type]
_scale_level = level * 2  # type: ignore[operator]  # ty: ignore[unsupported-operator]
_negate_point = -temperature  # type: ignore[misc]  # ty: ignore[unsupported-operator]

# The imported type is used to ensure no checker widens the mismatched addition.
wrong: Uncertain[Current] = voltage  # type: ignore[assignment]  # ty: ignore[invalid-assignment]
