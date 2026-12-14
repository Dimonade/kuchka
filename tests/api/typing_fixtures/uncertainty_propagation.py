"""Not a pytest file directly-- run through mypy and pyright.

The static contract of first-order uncertainty propagation.
"""

from typing import assert_type

from kuchka import Ampere
from kuchka import Angle
from kuchka import Area
from kuchka import Celsius
from kuchka import Current
from kuchka import Decibel
from kuchka import DecibelWatt
from kuchka import DeltaCelsius
from kuchka import Frequency
from kuchka import LogarithmicRatio
from kuchka import Metre
from kuchka import PowerLevel
from kuchka import Proportion
from kuchka import Ratio
from kuchka import Second
from kuchka import Temperature
from kuchka import TemperatureDelta
from kuchka import Volt
from kuchka import Voltage
from kuchka import VoltageSquared
from kuchka import Volume
from kuchka.quantities import LinearQuantity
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

current = plus_minus(Ampere(1), Ampere(1))
length = plus_minus(Metre(3), Metre(1))
period = plus_minus(Second(2), Second(1))
proportion = plus_minus(Ratio(2), Ratio(1))
product = voltage * current
assert_type(product, Uncertain[LinearQuantity])
assert_type(voltage * Ampere(2), Uncertain[LinearQuantity])
assert_type(Volt(2) * current, Uncertain[LinearQuantity])
assert_type(voltage / current, Uncertain[LinearQuantity])
assert_type(voltage / Ampere(2), Uncertain[LinearQuantity])
assert_type(Volt(2) / current, Uncertain[LinearQuantity])
assert_type(product * period, Uncertain[LinearQuantity])
assert_type(product.nominal, LinearQuantity)
assert_type(product.uncertainty, LinearQuantity)
assert_type(1 / period, Uncertain[Frequency])
assert_type(voltage**0, Uncertain[Proportion])
assert_type(voltage**1, Uncertain[Voltage])
assert_type(voltage**2, Uncertain[VoltageSquared])
assert_type(length**2, Uncertain[Area])
assert_type(length**3, Uncertain[Volume])
assert_type(period**-1, Uncertain[Frequency])
assert_type(proportion**5, Uncertain[Proportion])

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
assert_type(ratio / ratio, Uncertain[Proportion])
assert_type(ratio / Decibel(2), Uncertain[Proportion])
assert_type(Decibel(6) / ratio, Uncertain[Proportion])

angle = plus_minus(Degree(20), Degree(1))
assert_type(-angle, Uncertain[Angle])
assert_type(angle * 2, Uncertain[Angle])

_different_types = voltage + current  # type: ignore[operator]  # ty: ignore[unsupported-operator]
_point_plus_point = temperature + temperature  # type: ignore[operator]  # ty: ignore[unsupported-operator]
_delta_minus_point = difference - temperature  # type: ignore[operator]  # ty: ignore[unsupported-operator]
_scale_point = temperature * 2  # type: ignore[operator]  # ty: ignore[unsupported-operator]
_absolute_voltage: object = abs(voltage)  # type: ignore[arg-type]  # ty: ignore[invalid-argument-type]
_absolute_angle: object = abs(angle)  # type: ignore[arg-type]  # ty: ignore[invalid-argument-type]
_scale_level = level * 2  # type: ignore[operator]  # ty: ignore[unsupported-operator]
_negate_point = -temperature  # type: ignore[misc]  # ty: ignore[unsupported-operator]
_multiply_angles = angle * angle  # type: ignore[operator]  # ty: ignore[unsupported-operator]
_multiply_angle_linear = angle * voltage  # type: ignore[operator]  # ty: ignore[unsupported-operator]
_multiply_linear_angle = voltage * angle  # type: ignore[operator]  # ty: ignore[unsupported-operator]
_multiply_ratios = ratio * ratio  # type: ignore[operator]  # ty: ignore[unsupported-operator]
_divide_angles = angle / angle  # type: ignore[operator]  # ty: ignore[unsupported-operator]
_divide_points = temperature / temperature  # type: ignore[operator, misc]  # ty: ignore[unsupported-operator]
_divide_ratio_linear = ratio / voltage  # type: ignore[operator]  # ty: ignore[unsupported-operator]
_reciprocal_voltage = 1 / voltage  # type: ignore[operator]  # ty: ignore[unsupported-operator]
_reciprocal_angle = 1 / angle  # type: ignore[operator]  # ty: ignore[unsupported-operator]
_power_angle = angle**2  # type: ignore[operator]  # ty: ignore[unsupported-operator]
_power_point = temperature**2  # type: ignore[operator]  # ty: ignore[unsupported-operator]
_power_ratio = ratio**2  # type: ignore[operator]  # ty: ignore[unsupported-operator]
_power_float = voltage**1.5  # type: ignore[operator]  # ty: ignore[unsupported-operator]
_power_unrepresentable = voltage**3  # type: ignore[operator]  # ty: ignore[unsupported-operator]

# The imported type is used to ensure no checker widens the mismatched addition.
wrong: Uncertain[Current] = voltage  # type: ignore[assignment]  # ty: ignore[invalid-assignment]
