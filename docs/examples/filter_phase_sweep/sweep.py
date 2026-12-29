"""The phase and the group delay of a filter, measured with an FFT.

A network analyzer, a lock-in amplifier, and a soundcard measurement end the same way:
the stimulus and the response are recorded, an FFT turns each into a spectrum, and the
phase of the response against the stimulus is read at each frequency.
That phase is a position on a circle, so it wraps at 180 degrees, and a filter that lags
by 320 degrees reads as a lead of 40.
What the filter does, and what a limit or a group delay needs, is the phase accumulated
across the sweep, which does not wrap.

`kuchka` supplies the angles, the frequencies, and the arithmetic between them, and
`Angle.unwrapped` that joins the two.
This file supplies the signal processing: a multisine stimulus, a simulated response, an
FFT, and the reading of one bin.
"""

from __future__ import annotations

import cmath
import math
import tomllib
from dataclasses import dataclass
from typing import TYPE_CHECKING

from kuchka import AngularDisplacement
from kuchka import Capacitance
from kuchka import Radian
from kuchka import RadianDisplacement
from kuchka import Ratio
from kuchka import Resistance
from kuchka import SampleRate
from kuchka import parse
from kuchka.units import RADIAN

if TYPE_CHECKING:
    from collections.abc import Sequence
    from pathlib import Path

    from kuchka import Angle
    from kuchka import Frequency
    from kuchka import Proportion
    from kuchka import Time


class SweepError(ValueError):
    """A specification or a record the sweep cannot be measured from."""


@dataclass(frozen=True)
class RcLadder:
    """Identical RC low-pass sections in a row, each isolated from the next.

    One section lags by `atan(omega * tau)`, with the time constant `tau = R * C`, and
    the ladder lags by that many times over.
    The product `omega * tau` is the angle one radian per `tau` sweeps in a time `tau`,
    so it reads as a number of radians, the argument of the arctangent.
    """

    sections: int
    resistance: Resistance
    capacitance: Capacitance

    @property
    def time_constant(self) -> Time:
        """Return `R * C` of one section."""
        return self.resistance * self.capacitance

    def _angle_per_tau(self, frequency: Frequency) -> float:
        """Return `omega * tau` of `frequency`, the arctangent's argument."""
        return (frequency.to_angular_velocity() * self.time_constant).float_in(RADIAN)

    def phase(self, frequency: Frequency) -> AngularDisplacement:
        """Return the phase of the output against the input, a lag, so negative."""
        lag = math.atan(self._angle_per_tau(frequency))
        return RadianDisplacement(-self.sections * lag)

    def gain(self, frequency: Frequency) -> float:
        """Return the amplitude of the output over that of the input."""
        return math.pow(1 + self._angle_per_tau(frequency) ** 2, -self.sections / 2)

    def group_delay(self, frequency: Frequency) -> Time:
        """Return the delay of the envelope, `-d(phase) / d(omega)`."""
        scale = self.sections / (1 + self._angle_per_tau(frequency) ** 2)
        return self.time_constant * scale


@dataclass(frozen=True)
class SweepSpec:
    """The acquisition, the filter under test, and the limit it is held to."""

    sample_rate: SampleRate
    record_length: int
    ladder: RcLadder
    first_bin: int
    last_bin: int
    phase_lag: AngularDisplacement

    @property
    def bins(self) -> range:
        """Return the bins of the sweep, one tone each."""
        return range(self.first_bin, self.last_bin + 1)

    def bin_frequency(self, bin_index: int) -> Frequency:
        """Return the frequency of an FFT bin: the bin's share of the sample rate."""
        return self.sample_rate.to_frequency() / self.record_length * bin_index


def load_spec(path: Path) -> SweepSpec:
    """Read the specification, so that every number in it carries its unit."""
    with path.open("rb") as handle:
        data = tomllib.load(handle)
    acquisition, filter_, sweep, limits = (
        data["acquisition"],
        data["filter"],
        data["sweep"],
        data["limits"],
    )
    spec = SweepSpec(
        sample_rate=parse(acquisition["sample_rate"], SampleRate),
        record_length=int(acquisition["record_length"]),
        ladder=RcLadder(
            sections=int(filter_["sections"]),
            resistance=parse(filter_["resistance"], Resistance),
            capacitance=parse(filter_["capacitance"], Capacitance),
        ),
        first_bin=int(sweep["first_bin"]),
        last_bin=int(sweep["last_bin"]),
        phase_lag=parse(limits["phase_lag"], AngularDisplacement),
    )
    length = spec.record_length
    if length < 2 or length & (length - 1):  # noqa: PLR2004 -- the smallest record
        msg = f"the record length is a power of two, not {length}."
        raise SweepError(msg)
    if not 0 < spec.first_bin <= spec.last_bin < length // 2:
        msg = (
            f"the bins {spec.first_bin} to {spec.last_bin} are not within "
            f"1 to {length // 2 - 1}, below the Nyquist bin."
        )
        raise SweepError(msg)
    return spec


@dataclass(frozen=True)
class Capture:
    """The stimulus and the response of one record, in volts."""

    stimulus: list[float]
    response: list[float]


def record(spec: SweepSpec) -> Capture:
    """Simulate recording a multisine through the filter.

    The stimulus has one tone at every bin of the sweep, with the phases of a Schroeder
    multisine, which keeps the peaks of the sum low.
    The tones sit on exact bins, so the record holds whole cycles of each and the FFT
    has no leakage.
    The response is each tone with the gain and the phase of the filter at its
    frequency.
    """
    length = spec.record_length
    bins = spec.bins
    tones = len(bins)
    stimulus = [0.0] * length
    response = [0.0] * length
    for k in bins:
        start = -math.pi * k * (k - 1) / tones
        frequency = spec.bin_frequency(k)
        gain = spec.ladder.gain(frequency)
        lag = spec.ladder.phase(frequency).float_in(RADIAN)
        for n in range(length):
            angle = 2 * math.pi * ((k * n) % length) / length + start
            stimulus[n] += math.cos(angle) / tones
            response[n] += gain * math.cos(angle + lag) / tones
    return Capture(stimulus, response)


def fft(samples: Sequence[complex]) -> list[complex]:
    """Return the discrete Fourier transform of a record of a power of two samples."""
    size = len(samples)
    if size == 1:
        return list(samples)
    if size & (size - 1):
        msg = f"an FFT of {size} samples needs a power of two."
        raise SweepError(msg)
    even = fft(samples[0::2])
    odd = fft(samples[1::2])
    twisted = [cmath.exp(-2j * math.pi * k / size) * odd[k] for k in range(size // 2)]
    return [e + t for e, t in zip(even, twisted, strict=True)] + [
        e - t for e, t in zip(even, twisted, strict=True)
    ]


@dataclass(frozen=True)
class Reading:
    """The response of the filter at one bin, as a recorded sweep gives it."""

    frequency: Frequency
    gain: Proportion
    phase: Angle


def measure(spec: SweepSpec, capture: Capture) -> list[Reading]:
    """Read the gain and the phase of the response against the stimulus, bin by bin.

    The phase is what `cmath.phase` returns, an angle within half a turn either side of
    zero, so it is an `Angle`, a position on a circle: it wraps, and it has no order.
    """
    stimulus = fft([complex(sample) for sample in capture.stimulus])
    response = fft([complex(sample) for sample in capture.response])
    readings: list[Reading] = []
    for k in spec.bins:
        transfer = response[k] / stimulus[k]
        readings.append(
            Reading(
                frequency=spec.bin_frequency(k),
                gain=Ratio(abs(transfer)),
                phase=Radian(cmath.phase(transfer)),
            )
        )
    return readings


def accumulated_phase(readings: Sequence[Reading]) -> list[AngularDisplacement]:
    """Carry the wrapped phases into one phase that keeps counting.

    The first reading starts nearest zero, so a filter that lags is negative from the
    first bin, and each next reading is the nearest turn to the one before, which holds
    while the phase moves less than half a turn between neighbouring bins.
    """
    total = RadianDisplacement(0)
    phases: list[AngularDisplacement] = []
    for reading in readings:
        total = reading.phase.unwrapped(total)
        phases.append(total)
    return phases


def group_delays(
    readings: Sequence[Reading], phases: Sequence[AngularDisplacement]
) -> list[Time]:
    """Return the delay of the envelope between each pair of neighbouring bins.

    The group delay is `-d(phase) / d(omega)`, here the change of phase over the change
    of angular frequency between two bins, which is a `Time`.
    """
    delays: list[Time] = []
    for i in range(len(readings) - 1):
        step = readings[i + 1].frequency - readings[i].frequency
        delays.append(-(phases[i + 1] - phases[i]) / step.to_angular_velocity())
    return delays


def first_lag_beyond(
    readings: Sequence[Reading],
    phases: Sequence[AngularDisplacement],
    limit: AngularDisplacement,
) -> Reading | None:
    """Return the first reading whose accumulated phase is below `limit`, or `None`.

    An ordering is needed here, and only an accumulated phase has one: the wrapped
    reading of a lag of 300 degrees is a lead of 60.
    """
    for reading, phase in zip(readings, phases, strict=True):
        if phase < limit:
            return reading
    return None
