"""Tests for sweep.py.

This directory is documentation, not part of the installed `kuchka` package, so `sweep`
is imported by adding this directory to `sys.path`, not through a package import.

Run with `pytest docs/examples/filter_phase_sweep` from the repository root, or
`pytest` from inside this directory.
"""

from __future__ import annotations

import cmath
import math
import sys
from fractions import Fraction
from itertools import pairwise
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))

import pytest
from sweep import SweepError
from sweep import accumulated_phase
from sweep import fft
from sweep import first_lag_beyond
from sweep import group_delays
from sweep import load_spec
from sweep import measure
from sweep import record

from kuchka import AngularDisplacement
from kuchka import Degree
from kuchka import DegreeDisplacement
from kuchka import Hertz
from kuchka import Microsecond
from kuchka import SampleRate
from kuchka.units import HERTZ
from kuchka.units import RATIO
from kuchka.units import SECOND

HERE = Path(__file__).parent
SPEC = load_spec(HERE / "sweep_spec.toml")
READINGS = measure(SPEC, record(SPEC))
PHASES = accumulated_phase(READINGS)
PHASE_TOLERANCE = DegreeDisplacement(Fraction(1, 1000))
DELAY_TOLERANCE = Microsecond(Fraction(1, 10))


def test_the_specification_is_read_with_its_units() -> None:
    assert isinstance(SPEC.sample_rate, SampleRate)
    assert SPEC.record_length == 1024  # noqa: PLR2004 -- the file says so
    assert SPEC.ladder.time_constant == Microsecond(100)
    assert isinstance(SPEC.phase_lag, AngularDisplacement)
    assert SPEC.phase_lag == DegreeDisplacement(-270)


@pytest.mark.parametrize(
    ("change", "message"),
    [
        ("record_length = 1024", "record_length = 1000"),
        ("last_bin = 200", "last_bin = 600"),
        ("first_bin = 4", "first_bin = 0"),
    ],
)
def test_a_specification_that_cannot_be_measured_is_refused(
    tmp_path: Path, change: str, message: str
) -> None:
    text = (HERE / "sweep_spec.toml").read_text(encoding="utf-8")
    broken = tmp_path / "spec.toml"
    broken.write_text(text.replace(change, message), encoding="utf-8")
    with pytest.raises(SweepError):
        load_spec(broken)


def test_the_phase_limit_must_be_a_phase_that_accumulates(tmp_path: Path) -> None:
    text = (HERE / "sweep_spec.toml").read_text(encoding="utf-8")
    broken = tmp_path / "spec.toml"
    broken.write_text(text.replace('"-270 °"', '"-270"'), encoding="utf-8")
    with pytest.raises(ValueError, match="no unit"):
        load_spec(broken)


def test_a_bin_is_its_share_of_the_sample_rate_and_exact() -> None:
    assert SPEC.bin_frequency(4) == Hertz(Fraction(375, 2))
    assert SPEC.bin_frequency(512) == Hertz(24000)


def test_the_fft_agrees_with_the_definition() -> None:
    samples = [complex(math.sin(n), math.cos(3 * n)) for n in range(16)]
    expected = [
        sum(
            sample * cmath.exp(-2j * math.pi * k * n / 16)
            for n, sample in enumerate(samples)
        )
        for k in range(16)
    ]
    assert all(
        cmath.isclose(got, want, abs_tol=1e-9)
        for got, want in zip(fft(samples), expected, strict=True)
    )


def test_the_fft_needs_a_power_of_two() -> None:
    with pytest.raises(SweepError, match="power of two"):
        fft([0j] * 12)


def test_the_gain_is_the_filters() -> None:
    for reading in READINGS:
        assert reading.gain.float_in(RATIO) == pytest.approx(
            SPEC.ladder.gain(reading.frequency), rel=1e-9
        )


def test_the_accumulated_phase_is_the_filters_to_a_thousandth_of_a_degree() -> None:
    for reading, phase in zip(READINGS, PHASES, strict=True):
        analytic = SPEC.ladder.phase(reading.frequency)
        assert phase.is_close(analytic, tolerance=PHASE_TOLERANCE)


def test_the_phase_as_read_wraps_where_the_lag_passes_half_a_turn() -> None:
    wrapped = [reading.phase.difference(Degree(0)) for reading in READINGS]
    beyond = [
        (read, phase)
        for read, phase in zip(wrapped, PHASES, strict=True)
        if phase < DegreeDisplacement(-180)
    ]
    assert beyond
    assert all(read.value_in(Degree(0).unit) > 0 for read, _ in beyond)


def test_the_first_phase_starts_nearest_zero_so_a_lag_is_negative() -> None:
    assert PHASES[0] < DegreeDisplacement(0)
    assert PHASES[0] > DegreeDisplacement(-180)


def test_a_lag_only_grows_with_frequency() -> None:
    assert all(later < earlier for earlier, later in pairwise(PHASES))


def test_the_group_delay_is_the_filters_between_neighbouring_bins() -> None:
    delays = group_delays(READINGS, PHASES)
    assert len(delays) == len(READINGS) - 1
    for index, delay in enumerate(delays):
        middle = (READINGS[index].frequency + READINGS[index + 1].frequency) / 2
        assert delay.is_close(
            SPEC.ladder.group_delay(middle), tolerance=DELAY_TOLERANCE
        )


def test_the_group_delay_falls_from_its_low_frequency_value() -> None:
    delays = group_delays(READINGS, PHASES)
    assert delays[0] > delays[-1] > Microsecond(0)
    assert delays[0] < SPEC.ladder.sections * SPEC.ladder.time_constant


def test_the_limit_is_passed_where_the_filters_lag_passes_it() -> None:
    beyond = first_lag_beyond(READINGS, PHASES, SPEC.phase_lag)
    assert beyond is not None
    # 4 * atan(omega * tau) = 270 degrees at omega * tau = tan(67.5 degrees).
    omega_tau = math.tan(math.radians(67.5))
    crossing = omega_tau / (2 * math.pi * SPEC.ladder.time_constant.float_in(SECOND))
    step = SPEC.bin_frequency(1).float_in(HERTZ)
    assert abs(beyond.frequency.float_in(HERTZ) - crossing) <= step


def test_a_limit_the_lag_never_reaches_is_not_passed() -> None:
    assert first_lag_beyond(READINGS, PHASES, DegreeDisplacement(-1000)) is None


def test_the_phase_as_read_cannot_be_compared_and_says_what_to_use() -> None:
    with pytest.raises(TypeError, match="AngularDisplacement"):
        _ = READINGS[0].phase < READINGS[-1].phase  # type: ignore[operator]
