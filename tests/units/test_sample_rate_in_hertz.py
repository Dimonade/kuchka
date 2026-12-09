"""A sample rate is written in samples per second and in hertz, and reads as one.

A datasheet says `48 kSa/s` and `48 kHz` of the same converter, and a configuration that
holds an acquisition rate takes either.
The hertz family is a unit of `SampleRate` as well as of `Frequency`, the sample per
second belongs to `SampleRate` alone, and the type that is asked for decides the result,
so no union of the two reaches the code downstream.
"""

from __future__ import annotations

from fractions import Fraction
from typing import Annotated

import pytest

from kuchka import Frequency
from kuchka import Hertz
from kuchka import InvalidConversionError
from kuchka import Ratio
from kuchka import SampleRate
from kuchka import SamplingPeriod
from kuchka import UnknownUnitError
from kuchka import parse
from kuchka import wire
from kuchka.units import FREQUENCY_UNITS
from kuchka.units import GIGAHERTZ
from kuchka.units import HERTZ
from kuchka.units import KILOHERTZ
from kuchka.units import KILOSAMPLES_PER_SECOND
from kuchka.units import MEGAHERTZ
from kuchka.units import MILLIHERTZ
from kuchka.units import MILLISECOND
from kuchka.units import SAMPLE_RATE_UNITS
from kuchka.units import SAMPLES_PER_SECOND

KILO_RATE = 48


def test_text_in_hertz_reads_as_a_sample_rate() -> None:
    rate = parse("48 kHz", SampleRate)
    assert isinstance(rate, SampleRate)
    assert rate.unit is KILOHERTZ
    assert rate == parse("48 kSa/s", SampleRate)
    assert str(rate) == "48 kHz"


@pytest.mark.parametrize("text", ["48 kHz", "48000 Hz", "0.048 MHz", "48 kSa/s"])
def test_every_spelling_of_one_rate_is_the_same_rate(text: str) -> None:
    assert parse(text, SampleRate) == SampleRate.of(48000, SAMPLES_PER_SECOND)


def test_every_unit_of_the_hertz_family_is_a_unit_of_a_sample_rate() -> None:
    for symbol, constructor in FREQUENCY_UNITS.items():
        unit = FREQUENCY_UNITS.resolve(symbol)[0]
        built = SAMPLE_RATE_UNITS[symbol](5)
        assert isinstance(built, SampleRate)
        assert built.unit is unit
        assert built == SampleRate.of(5, unit)
        assert constructor(5).unit is unit  # the frequency is as it was


def test_the_samples_per_second_stay_a_sample_rate_alone() -> None:
    assert "Sa/s" not in FREQUENCY_UNITS
    with pytest.raises(UnknownUnitError, match="not a unit of Frequency"):
        parse("20 kSa/s", Frequency)
    with pytest.raises(InvalidConversionError):
        Hertz(20000).to(KILOSAMPLES_PER_SECOND)


def test_a_sample_rate_is_displayed_in_hertz_and_back() -> None:
    rate = SampleRate.of(48000, SAMPLES_PER_SECOND)
    assert rate.to(KILOHERTZ).unit is KILOHERTZ
    assert rate.to(KILOHERTZ).value_in(KILOHERTZ) == KILO_RATE
    back = rate.to(KILOHERTZ).to(KILOSAMPLES_PER_SECOND)
    assert back.value_in(KILOSAMPLES_PER_SECOND) == KILO_RATE


def test_nothing_on_a_frequency_turns_into_a_sample_rate() -> None:
    assert not hasattr(Frequency, "to_sample_rate")
    assert Hertz(48000) != SampleRate.of(48000, HERTZ)


def test_a_sample_rate_in_hertz_does_the_arithmetic_of_a_sample_rate() -> None:
    rate = SampleRate.of(2, KILOHERTZ)
    period = 1 / rate
    assert isinstance(period, SamplingPeriod)
    assert period == SamplingPeriod.of(Fraction(1, 2), MILLISECOND)
    assert rate * period == 1
    assert rate / SampleRate.of(1, KILOHERTZ) == Ratio(2)
    assert rate.to_frequency() == Hertz(2000)


def test_a_sample_rate_in_hertz_scales_along_the_hertz_units() -> None:
    assert SampleRate.of(20000, HERTZ).auto_scale().unit is KILOHERTZ
    assert SampleRate.of(2_000_000, HERTZ).auto_scale().unit is MEGAHERTZ
    assert SampleRate.of(2_000_000_000, HERTZ).auto_scale().unit is GIGAHERTZ
    assert SampleRate.of(Fraction(1, 100), HERTZ).auto_scale().unit is MILLIHERTZ


def test_a_sample_rate_in_samples_scales_along_the_samples_per_second() -> None:
    assert SampleRate.of(20000, SAMPLES_PER_SECOND).auto_scale().unit is (
        KILOSAMPLES_PER_SECOND
    )


def test_the_wire_form_keeps_the_unit_and_reads_back() -> None:
    rate = parse("48 kHz", SampleRate)
    text = wire.dump(rate)
    assert text == "48 kHz"
    loaded = wire.load(text, SampleRate)
    assert loaded == rate
    assert loaded.unit is KILOHERTZ
    assert wire.load("48 kSa/s", SampleRate) == rate


def test_the_boundary_bridges_read_either() -> None:
    pydantic = pytest.importorskip("pydantic")
    from kuchka.pydantic import Quantity

    class Acquisition(pydantic.BaseModel):
        rate: Annotated[SampleRate, Quantity]

    from_hertz = Acquisition.model_validate({"rate": "20 kHz"})
    from_samples = Acquisition.model_validate({"rate": "20 kSa/s"})
    assert from_hertz.rate == from_samples.rate
    assert isinstance(from_hertz.rate, SampleRate)
    with pytest.raises(pydantic.ValidationError, match="not a unit of SampleRate"):
        Acquisition.model_validate({"rate": "20 rpm"})
