"""How many samples or symbols fit in a duration is a rate times that duration.

`SampleRate * Time` and `BaudRate * Time`, in either order, are a count: a plain exact
`Fraction`, which makes no kind of the frequency dimension, so no concept is mixed.
The refusals around it stay as they were, and `1 / BaudRate`, the time of one symbol,
is refused with the count named.
"""

from __future__ import annotations

from fractions import Fraction

import pytest

from kuchka import BaudRate
from kuchka import Frequency
from kuchka import Hertz
from kuchka import IncompatibleDimensionError
from kuchka import Metre
from kuchka import Microsecond
from kuchka import Millisecond
from kuchka import SampleRate
from kuchka import SamplingPeriod
from kuchka import Second
from kuchka.units import BAUD
from kuchka.units import KILOHERTZ
from kuchka.units import KILOSAMPLES_PER_SECOND
from kuchka.units import MILLISECOND
from kuchka.units import SAMPLES_PER_SECOND

SAMPLES_IN_A_WINDOW = 12_000
SYMBOLS_IN_A_WINDOW = 1_152
BYTES_IN_A_WINDOW = 115
BITS_PER_BYTE = 10  # a start bit, eight data bits, and a stop bit


def test_the_samples_in_a_window_are_the_rate_times_the_window() -> None:
    window = Millisecond(250)
    for rate in (
        SampleRate.of(48, KILOSAMPLES_PER_SECOND),
        SampleRate.of(48, KILOHERTZ),
        SampleRate.of(48_000, SAMPLES_PER_SECOND),
    ):
        assert rate * window == SAMPLES_IN_A_WINDOW
        assert window * rate == SAMPLES_IN_A_WINDOW


def test_the_symbols_in_a_window_are_the_baud_rate_times_the_window() -> None:
    baud = BaudRate.of(115_200, BAUD)
    assert baud * Millisecond(10) == SYMBOLS_IN_A_WINDOW
    assert Millisecond(10) * baud == SYMBOLS_IN_A_WINDOW


def test_the_bytes_that_fit_are_the_whole_symbols_over_the_bits_of_a_byte() -> None:
    symbols = BaudRate.of(115_200, BAUD) * Millisecond(10)
    assert symbols // BITS_PER_BYTE == BYTES_IN_A_WINDOW
    assert symbols % BITS_PER_BYTE == Fraction(BITS_PER_BYTE) / 5


def test_a_count_is_an_exact_plain_number() -> None:
    for count in (
        SampleRate.of(48, KILOHERTZ) * Millisecond(250),
        Millisecond(10) * BaudRate.of(115_200, BAUD),
        SampleRate.of(3, SAMPLES_PER_SECOND) * Millisecond(100),
    ):
        assert type(count) is Fraction
    assert SampleRate.of(3, SAMPLES_PER_SECOND) * Millisecond(100) == Fraction(3, 10)
    assert SampleRate.of(0, SAMPLES_PER_SECOND) * Second(5) == 0


def test_the_count_is_what_the_explicit_door_gives() -> None:
    rate = SampleRate.of(48, KILOHERTZ)
    window = Microsecond(333)
    assert rate * window == rate.to_frequency() * window


def test_a_count_follows_the_sign_of_the_duration() -> None:
    assert SampleRate.of(10, SAMPLES_PER_SECOND) * Second(-2) == -20  # noqa: PLR2004


def test_a_period_and_a_rate_still_count_one() -> None:
    rate = SampleRate.of(500, SAMPLES_PER_SECOND)
    period = SamplingPeriod.of(2, MILLISECOND)
    assert rate * period == 1
    assert 1 / rate == period
    assert 1 / period == rate


@pytest.mark.parametrize(
    "refused",
    [
        lambda: SampleRate.of(500, SAMPLES_PER_SECOND) / Second(1),
        lambda: Second(1) / SampleRate.of(500, SAMPLES_PER_SECOND),
        lambda: BaudRate.of(9600, BAUD) / Second(1),
        lambda: Second(1) / BaudRate.of(9600, BAUD),
        lambda: BaudRate.of(9600, BAUD) * SamplingPeriod.of(2, MILLISECOND),
        lambda: BaudRate.of(9600, BAUD) * Hertz(2),
        lambda: SampleRate.of(500, SAMPLES_PER_SECOND) * Hertz(2),
        lambda: Hertz(5) * SamplingPeriod.of(1, MILLISECOND),
        lambda: SampleRate.of(500, SAMPLES_PER_SECOND) * Metre(1),
        lambda: BaudRate.of(9600, BAUD) * Metre(1),
    ],
)
def test_every_other_product_and_quotient_stays_refused(refused: object) -> None:
    with pytest.raises(IncompatibleDimensionError):
        refused()  # type: ignore[operator]


@pytest.mark.parametrize("numerator", [1, Fraction(3), 2.5])
def test_the_time_of_one_symbol_is_refused_and_the_count_is_named(
    numerator: object,
) -> None:
    with pytest.raises(IncompatibleDimensionError) as caught:
        numerator / BaudRate.of(9600, BAUD)  # type: ignore[operator]
    message = str(caught.value)
    assert "`BaudRate * Time` is how many fit in the duration" in message
    assert "divided by it" in message
    assert "to_frequency" not in message


def test_the_time_of_one_symbol_is_found_from_the_count() -> None:
    window = Millisecond(10)
    baud = BaudRate.of(115_200, BAUD)
    symbol_time = window / (baud * window)
    assert symbol_time == Second(1) / 115_200
    assert Frequency.of(1, KILOHERTZ) * Millisecond(3) == 3  # noqa: PLR2004
