"""Tests for generator.py.

This directory is documentation, not part of the installed `kuchka` package, so
`generator` is imported by adding this directory to `sys.path`, not through a package
import.

Run with `pytest docs/examples/function_generator` from the repository root, or
`pytest` from inside this directory.
"""

from __future__ import annotations

import sys
from decimal import Decimal
from fractions import Fraction
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))

import pytest
from generator import HIGH_Z
from generator import Effective
from generator import GeneratorError
from generator import Level
from generator import LimitError
from generator import PeakToPeak
from generator import Waveform
from generator import divider
from generator import load_spec
from generator import parse_amplitude
from generator import parse_load

from kuchka import Decibel
from kuchka import DecibelMilliwatt
from kuchka import Millivolt
from kuchka import Ohm
from kuchka import ParseError
from kuchka import Ratio
from kuchka import Volt
from kuchka import Watt

HERE = Path(__file__).parent
SPEC = load_spec(HERE / "generator_spec.toml")
FIFTY = Ohm(50)
SINE_INTO_FIFTY = SPEC.generator(Waveform.SINE, FIFTY)
SINE_INTO_HIGH_Z = SPEC.generator(Waveform.SINE, HIGH_Z)


def test_the_spec_is_read_with_its_units() -> None:
    assert SPEC.source == Ohm(50)
    assert SPEC.limits[FIFTY].describe() == "at most 2.5 V"
    assert SPEC.limits[HIGH_Z].describe() == "at most 5 V"


@pytest.mark.parametrize(
    ("text", "load"),
    [("50 Ω", Ohm(50)), ("50 ohm", Ohm(50)), ("75 Ω", Ohm(75)), ("High Z", HIGH_Z)],
)
def test_a_load_is_read_as_a_resistance_or_as_high_z(text: str, load: object) -> None:
    assert parse_load(text) == load


@pytest.mark.parametrize("text", ["High-Z", "hi z", "HIGH Z"])
def test_high_z_has_several_spellings(text: str) -> None:
    assert parse_load(text) is HIGH_Z


@pytest.mark.parametrize(
    ("text", "expected"),
    [
        ("2 Vpp", PeakToPeak(Volt(2))),
        ("500 mVpp", PeakToPeak(Millivolt(500))),
        ("707 mVrms", Effective(Millivolt(707))),
        ("10 dBm", Level(DecibelMilliwatt(10))),
        ("-3.5 dBm", Level(DecibelMilliwatt(-3.5))),
    ],
)
def test_an_amplitude_is_read_in_its_notation(text: str, expected: object) -> None:
    assert parse_amplitude(text) == expected


def test_an_amplitude_with_no_measure_is_refused() -> None:
    with pytest.raises(ParseError):
        parse_amplitude("2 V")


def test_a_divider_gives_half_into_a_matched_load_and_all_into_high_z() -> None:
    assert divider(FIFTY, Ohm(50)) == Ratio(Fraction(1, 2))
    assert divider(HIGH_Z, Ohm(50)) == Ratio(1)
    assert divider(Ohm(150), Ohm(50)) == Ratio(Fraction(3, 4))


def test_two_volts_peak_to_peak_of_a_sine_into_50_ohms_is_exactly_10_dbm() -> None:
    signal = SINE_INTO_FIFTY.configured_signal(parse_amplitude("2 Vpp"))
    assert signal.peak_to_peak == Volt(2)
    assert signal.power_into(FIFTY) == Watt(Fraction(1, 100))
    assert signal.level_into(FIFTY) == DecibelMilliwatt(10)


def test_one_volt_peak_to_peak_of_a_sine_into_50_ohms_is_about_4_dbm() -> None:
    signal = SINE_INTO_FIFTY.configured_signal(parse_amplitude("1 Vpp"))
    level = signal.level_into(FIFTY)
    assert level.is_close(DecibelMilliwatt(3.9794), tolerance=Decibel(0.0001))


def test_the_same_setting_is_twice_the_voltage_on_an_unterminated_cable() -> None:
    told_fifty = SINE_INTO_FIFTY.signal_into(parse_amplitude("2 Vpp"), HIGH_Z)
    assert told_fifty.peak_to_peak == Volt(4)


def test_the_same_setting_is_half_the_voltage_when_told_high_z_and_terminated() -> None:
    told_high_z = SINE_INTO_HIGH_Z.signal_into(parse_amplitude("2 Vpp"), FIFTY)
    assert told_high_z.peak_to_peak == Volt(1)


def test_the_load_the_generator_was_told_sees_the_amplitude_unchanged() -> None:
    amplitude = parse_amplitude("3 Vpp")
    assert SINE_INTO_FIFTY.signal_into(amplitude, FIFTY).peak_to_peak == Volt(3)
    assert SINE_INTO_HIGH_Z.signal_into(amplitude, HIGH_Z).peak_to_peak == Volt(3)


def test_a_mismatch_of_load_and_a_mismatch_of_the_other_way_cancel() -> None:
    amplitude = parse_amplitude("2 Vpp")
    there = SINE_INTO_FIFTY.signal_into(amplitude, HIGH_Z)
    back = SPEC.generator(Waveform.SINE, HIGH_Z).signal_into(
        PeakToPeak(there.peak_to_peak), FIFTY
    )
    assert back.peak_to_peak == Volt(2)


def test_three_notations_of_one_signal_agree() -> None:
    notations = ["2 Vpp", "10 dBm"]
    peaks = [
        SINE_INTO_FIFTY.configured_signal(parse_amplitude(text)).peak_to_peak
        for text in notations
    ]
    assert peaks[0] == peaks[1] == Volt(2)
    rms = SINE_INTO_FIFTY.configured_signal(parse_amplitude("707.1068 mVrms"))
    assert rms.peak_to_peak.is_close(Volt(2), tolerance=Millivolt(0.001))


@pytest.mark.parametrize(
    ("waveform", "effective", "level"),
    [
        (Waveform.SQUARE, Volt(1), DecibelMilliwatt(13.0103)),
        (Waveform.TRIANGLE, Millivolt(577.3503), DecibelMilliwatt(8.2391)),
    ],
)
def test_a_waveform_sets_the_effective_voltage_of_the_same_peak(
    waveform: Waveform, effective: object, level: object
) -> None:
    signal = SPEC.generator(waveform, FIFTY).configured_signal(parse_amplitude("2 Vpp"))
    assert signal.effective.is_close(effective, tolerance=Millivolt(0.001))  # type: ignore[arg-type]
    assert signal.level_into(FIFTY).is_close(level, tolerance=Decibel(0.0001))  # type: ignore[arg-type]


def test_a_square_wave_has_the_peak_it_is_set_to() -> None:
    signal = SPEC.generator(Waveform.SQUARE, FIFTY).configured_signal(
        parse_amplitude("2 Vpp")
    )
    assert signal.peak == Volt(1)
    assert signal.effective == Volt(1)


def test_the_mean_square_of_a_sine_stays_exact() -> None:
    signal = SINE_INTO_FIFTY.configured_signal(parse_amplitude("2 Vpp"))
    assert signal.mean_square == Volt(Fraction(1, 2)) ** 2 * Ratio(2)


@pytest.mark.parametrize("text", ["4 Vpp", "5 Vpp", "1.5 Vrms", "12 dBm"])
def test_a_setting_inside_the_limit_is_accepted_in_any_notation(text: str) -> None:
    assert SPEC.check(SINE_INTO_FIFTY, parse_amplitude(text))


@pytest.mark.parametrize("text", ["5.1 Vpp", "2.5 Vrms", "20 dBm"])
def test_a_setting_over_the_limit_is_refused_in_any_notation(text: str) -> None:
    with pytest.raises(LimitError, match=r"the limit is at most 2\.5 V"):
        SPEC.check(SINE_INTO_FIFTY, parse_amplitude(text))


def test_the_limit_follows_the_configured_load() -> None:
    assert SPEC.check(SINE_INTO_HIGH_Z, parse_amplitude("7 Vpp"))
    with pytest.raises(LimitError):
        SPEC.check(SINE_INTO_FIFTY, parse_amplitude("7 Vpp"))


def test_the_limit_is_inclusive_and_exact() -> None:
    assert SPEC.check(SINE_INTO_FIFTY, PeakToPeak(Volt(5)))
    over = PeakToPeak(Volt(Decimal("5.000000000001")))
    with pytest.raises(LimitError):
        SPEC.check(SINE_INTO_FIFTY, over)


def test_a_level_needs_a_load_that_takes_power() -> None:
    with pytest.raises(GeneratorError, match="High Z"):
        SINE_INTO_HIGH_Z.configured_signal(parse_amplitude("10 dBm"))
    signal = SINE_INTO_HIGH_Z.configured_signal(parse_amplitude("2 Vpp"))
    with pytest.raises(GeneratorError, match="no power"):
        signal.level_into(HIGH_Z)


def test_an_offset_shifts_both_extremes_of_the_wave() -> None:
    signal = SINE_INTO_FIFTY.configured_signal(parse_amplitude("2 Vpp"), Volt(1))
    assert signal.peak_to_peak == Volt(2)
    assert signal.offset + signal.peak == Volt(2)
    assert signal.offset - signal.peak == Volt(0)
    assert signal.reach == Volt(2)


def test_the_reach_is_the_larger_side_of_the_wave() -> None:
    above = SINE_INTO_FIFTY.configured_signal(parse_amplitude("2 Vpp"), Volt(1.5))
    below = SINE_INTO_FIFTY.configured_signal(parse_amplitude("2 Vpp"), Volt(-1.5))
    assert above.reach == below.reach == Volt(Fraction(5, 2))


def test_the_offset_is_defined_into_the_configured_load_too() -> None:
    signal = SINE_INTO_FIFTY.signal_into(parse_amplitude("2 Vpp"), HIGH_Z, Volt(1.5))
    assert signal.offset == Volt(3)
    assert signal.peak_to_peak == Volt(4)


def test_the_offset_is_in_the_reading_of_a_true_rms_meter() -> None:
    signal = SINE_INTO_FIFTY.configured_signal(parse_amplitude("2 Vpp"), Volt(1))
    assert signal.true_effective.is_close(
        Millivolt(1224.7449), tolerance=Millivolt(0.001)
    )
    assert signal.effective.is_close(Millivolt(707.1068), tolerance=Millivolt(0.001))


def test_the_offset_leaves_the_level_of_the_amplitude_alone() -> None:
    plain = SINE_INTO_FIFTY.configured_signal(parse_amplitude("2 Vpp"))
    shifted = SINE_INTO_FIFTY.configured_signal(parse_amplitude("2 Vpp"), Volt(1))
    assert shifted.level_into(FIFTY) == plain.level_into(FIFTY)


@pytest.mark.parametrize("offset", [0, 1.5, -1.5])
def test_the_limit_holds_for_an_offset_inside_it(offset: float) -> None:
    assert SPEC.check(SINE_INTO_FIFTY, parse_amplitude("2 Vpp"), Volt(offset))


@pytest.mark.parametrize("offset", [1.6, -2, 2])
def test_the_limit_holds_for_the_extreme_the_offset_pushes_out(offset: float) -> None:
    with pytest.raises(LimitError, match="reaches"):
        SPEC.check(SINE_INTO_FIFTY, parse_amplitude("2 Vpp"), Volt(offset))
