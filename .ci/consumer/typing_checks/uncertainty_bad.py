"""Unsafe uncertainty expressions must be rejected against the built wheel."""

from kuchka import Current
from kuchka import Frequency
from kuchka import Time
from kuchka import Volt
from kuchka import Voltage
from kuchka.numpy import QuantityArray
from kuchka.numpy.uncertain_array import UncertainArray
from kuchka.uncertainty import Uncertain


def keep_voltage(value: UncertainArray[Voltage]) -> None:
    """Require a voltage capture, not a power capture."""


def exact(samples: QuantityArray[Voltage], sample: Voltage) -> None:
    """Require exact inputs so discarding uncertainty must be explicit."""


def check(
    v: UncertainArray[Voltage],
    i: UncertainArray[Current],
    frequency: UncertainArray[Frequency],
    duration: Uncertain[Time],
    mixed: Current | str,
) -> None:
    """Reject invalid dimensions, unsupported unions, and dropping uncertainty."""
    v * mixed  # type: ignore[operator]  # ty: ignore[unsupported-operator]
    frequency * duration  # type: ignore[operator]  # ty: ignore[unsupported-operator]
    keep_voltage(v * i)  # type: ignore[arg-type]  # ty: ignore[invalid-argument-type]
    exact(v, Volt(1))  # type: ignore[arg-type]  # ty: ignore[invalid-argument-type]
    exact(v.nominal, v[0])  # type: ignore[arg-type]  # ty: ignore[invalid-argument-type]
