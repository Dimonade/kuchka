"""Accepted uncertainty expressions against the built wheel."""

from typing import assert_type

from kuchka import Ampere
from kuchka import Current
from kuchka import Power
from kuchka import Resistance
from kuchka import Volt
from kuchka import Voltage
from kuchka.numpy import QuantityArray
from kuchka.numpy.uncertain_array import UncertainArray
from kuchka.uncertainty import Uncertain
from kuchka.uncertainty import plus_minus


def check(
    voltage: QuantityArray[Voltage],
    current: QuantityArray[Current],
    noisy: UncertainArray[Voltage],
    amps: UncertainArray[Current],
    factor: Current
    | QuantityArray[Current]
    | Uncertain[Current]
    | UncertainArray[Current],
) -> None:
    """Keep the inferred kind through exact, uncertain and reflected operands."""
    assert_type(plus_minus(Volt(2), Volt(1)) * Ampere(2), Uncertain[Power])
    assert_type(voltage * current, QuantityArray[Power])
    assert_type(noisy * factor, UncertainArray[Power])
    assert_type(voltage / amps, UncertainArray[Resistance])
