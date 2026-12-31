"""What every checker infers for the arrays with an uncertainty."""

from __future__ import annotations

from typing import assert_type

from kuchka import Ampere
from kuchka import Millivolt
from kuchka import Ohm
from kuchka import Volt
from kuchka.numpy import QuantityArray
from kuchka.numpy.uncertain_array import UncertainArray
from kuchka.quantities import Current
from kuchka.quantities import Power
from kuchka.quantities import Proportion
from kuchka.quantities import Resistance
from kuchka.quantities import Voltage
from kuchka.quantities import VoltageSquared
from kuchka.uncertainty import Uncertain
from kuchka.uncertainty import plus_minus
from kuchka.units import AMPERE
from kuchka.units import MILLIVOLT

samples = QuantityArray.of(Voltage, [1.0], MILLIVOLT)
currents = QuantityArray.of(Current, [1.0], AMPERE)
voltage = UncertainArray(samples, Millivolt(10))
current = UncertainArray(currents, Ampere(1))
gain = plus_minus(Ampere(1), Ampere(1))
lifted = UncertainArray.from_exact(samples)

assert_type(lifted, UncertainArray[Voltage])
assert_type(lifted * gain, UncertainArray[Power])
assert_type(gain * lifted, UncertainArray[Power])
assert_type(voltage, UncertainArray[Voltage])
assert_type(voltage * current, UncertainArray[Power])
assert_type(current * voltage, UncertainArray[Power])
assert_type(voltage / currents, UncertainArray[Resistance])
assert_type(samples / current, UncertainArray[Resistance])
assert_type(voltage / Ohm(10), UncertainArray[Current])
assert_type(Ampere(1) * voltage, UncertainArray[Power])
assert_type(voltage * gain, UncertainArray[Power])
assert_type(gain * voltage, UncertainArray[Power])
assert_type(voltage * 2, UncertainArray[Voltage])
assert_type(voltage**2, UncertainArray[VoltageSquared])
assert_type(voltage / voltage, UncertainArray[Proportion])
assert_type(voltage + samples, UncertainArray[Voltage])
assert_type(samples - voltage, UncertainArray[Voltage])
assert_type(Volt(1) - voltage, UncertainArray[Voltage])
assert_type(voltage[0], Uncertain[Voltage])
assert_type(voltage[1:], UncertainArray[Voltage])
assert_type(voltage.mean(correlated=True), Uncertain[Voltage])
assert_type(voltage.upper_bound(k=2), QuantityArray[Voltage])

_add_current = voltage + current  # type: ignore[operator]  # ty: ignore[unsupported-operator]
_add_number = voltage + 1  # type: ignore[operator]  # ty: ignore[unsupported-operator]
_order = voltage < Volt(1)  # type: ignore[operator]  # ty: ignore[unsupported-operator]
_mean = voltage.mean()  # type: ignore[call-arg]  # ty: ignore[missing-argument]
_raw_times_gain = samples * gain  # type: ignore[operator]  # ty: ignore[unsupported-operator]
_gain_times_raw = gain * samples  # type: ignore[operator]  # ty: ignore[unsupported-operator]
UncertainArray.from_exact(Volt(1))  # type: ignore[arg-type]  # ty: ignore[invalid-argument-type]


def array_power_contract(
    exact: QuantityArray[Voltage], reading: UncertainArray[Voltage], exponent: int
) -> None:
    """Both arrays need a supported literal, with no arbitrary-int fallback."""
    assert_type(exact**2, QuantityArray[VoltageSquared])
    assert_type(reading**2, UncertainArray[VoltageSquared])
    exact**3  # type: ignore[operator]  # ty: ignore[unsupported-operator]
    reading**3  # type: ignore[operator]  # ty: ignore[unsupported-operator]
    exact**exponent  # type: ignore[operator]  # ty: ignore[unsupported-operator]
    reading**exponent  # type: ignore[operator]  # ty: ignore[unsupported-operator]
