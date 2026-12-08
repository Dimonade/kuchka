"""A dimensionless operand keeps the kind of the other operand."""

from __future__ import annotations

from fractions import Fraction

import pytest

from kuchka import BaudRate
from kuchka import Proportion
from kuchka import SampleRate
from kuchka import SamplingPeriod
from kuchka import Voltage
from kuchka.units import proportion
from kuchka.units.electromagnetics import voltage
from tests.support.stored import stored

SAMPLE_RATE = SampleRate._make(Fraction(8), SampleRate.canonical_unit)


SAMPLING_PERIOD = SamplingPeriod._make(Fraction(1, 8), SamplingPeriod.canonical_unit)


BAUD_RATE = BaudRate._make(Fraction(9600), BaudRate.canonical_unit)


@pytest.mark.parametrize(
    ("quantity", "kind"),
    [
        (SAMPLE_RATE, SampleRate),
        (SAMPLING_PERIOD, SamplingPeriod),
        (BAUD_RATE, BaudRate),
        (voltage.Volt(3), Voltage),
    ],
    ids=lambda value: (
        type(value).__name__ if not isinstance(value, type) else value.__name__
    ),
)
@pytest.mark.parametrize(
    "scale", [proportion.Ratio(2), proportion.Percent(50)], ids=["ratio", "percent"]
)
def test_a_proportion_keeps_the_kind_of_the_other_operand(
    quantity: object, kind: type, scale: Proportion
) -> None:
    for result in (quantity * scale, scale * quantity, quantity / scale):  # type: ignore[operator]
        assert type(result) is kind


def test_a_scaled_role_keeps_its_own_unit_and_value() -> None:
    assert stored(SAMPLE_RATE * proportion.Percent(50)) == Fraction(4)
    assert str(SAMPLE_RATE * proportion.Percent(50)) == "4 Sa/s"
    assert str(BAUD_RATE * proportion.Percent(50)) == "4800 Bd"
    assert stored(SAMPLING_PERIOD / proportion.Percent(50)) == Fraction(1, 4)
