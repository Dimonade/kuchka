"""The amplitude of a function generator, with its waveform and its load.

A generator's display is defined into the load it has been told about, so one
setting is a different voltage on a cable that ends in 50 ohms, or in the high
impedance of an oscilloscope input.
It is also quoted three ways, as peak-to-peak volts, as effective (RMS) volts, and as
a level in dBm, and the three are one signal only for a known waveform and load.

`kuchka` supplies the quantities, the levels, and the arithmetic between them.
This file supplies what is particular to a generator: the waveforms, the load, and the
limits of one instrument.
"""

from __future__ import annotations

import tomllib
from dataclasses import dataclass
from dataclasses import replace
from enum import Enum
from fractions import Fraction
from typing import TYPE_CHECKING

from kuchka import PowerLevel
from kuchka import Ratio
from kuchka import Resistance
from kuchka import Volt
from kuchka import Voltage
from kuchka import parse
from kuchka.bounds import Bounds
from kuchka.units import DECIBEL_MILLIWATT

if TYPE_CHECKING:
    from pathlib import Path

    from kuchka import Power
    from kuchka import Proportion
    from kuchka import VoltageSquared


class GeneratorError(ValueError):
    """A setting the generator cannot take, or that has no meaning in its load."""


class Waveform(Enum):
    """The shape of the signal, told by the mean square it has at a peak of one volt.

    The effective (RMS) voltage of a signal is the root of its mean square, so a
    waveform is described by that share of its peak squared: a sine wave has half of
    it, a square wave all of it, and a triangle wave a third.
    The factors are rational, so every conversion stays exact until a voltage is read.
    """

    SINE = Fraction(1, 2)
    SQUARE = Fraction(1)
    TRIANGLE = Fraction(1, 3)

    @property
    def mean_square(self) -> Proportion:
        """The mean square of the waveform at a peak of one volt, as a ratio."""
        return Ratio(self.value)


@dataclass(frozen=True)
class HighZ:
    """The high-impedance input of an instrument, which draws no current.

    An infinite resistance is no `Resistance`, so the load that carries no current
    has a type of its own.
    """

    def __str__(self) -> str:
        """Write the load as the instrument does."""
        return "High Z"


HIGH_Z = HighZ()
ZERO = Volt(0)
Load = Resistance | HighZ


def parse_load(text: str) -> Load:
    """Read a load written as ``"50 Ω"`` or as ``"High Z"``."""
    if text.strip().lower().replace("-", " ") in {"high z", "highz", "hi z"}:
        return HIGH_Z
    return parse(text, Resistance)


def divider(load: Load, source: Resistance) -> Proportion:
    """Return the share of the open-circuit voltage that reaches `load`.

    The source and the load form a voltage divider, and a load that draws no current
    receives all of it.
    """
    if isinstance(load, HighZ):
        return Ratio(1)
    return load / (load + source)


@dataclass(frozen=True)
class PeakToPeak:
    """An amplitude set as the voltage between the extremes of the signal."""

    voltage: Voltage

    def __str__(self) -> str:
        """Write the amplitude with its measure."""
        return f"{self.voltage} peak-to-peak"


@dataclass(frozen=True)
class Effective:
    """An amplitude set as the effective (RMS) voltage of the signal."""

    voltage: Voltage

    def __str__(self) -> str:
        """Write the amplitude with its measure."""
        return f"{self.voltage} RMS"


@dataclass(frozen=True)
class Level:
    """An amplitude set as the level of the power the signal delivers."""

    level: PowerLevel

    def __str__(self) -> str:
        """Write the amplitude with its measure."""
        return str(self.level)


Amplitude = PeakToPeak | Effective | Level


def parse_amplitude(text: str) -> Amplitude:
    """Read an amplitude written as ``"2 Vpp"``, ``"707 mVrms"``, or ``"10 dBm"``."""
    written = text.strip()
    if written.endswith("pp"):
        return PeakToPeak(parse(written.removesuffix("pp"), Voltage))
    if written.endswith("rms"):
        return Effective(parse(written.removesuffix("rms"), Voltage))
    return Level(parse(written, PowerLevel))


@dataclass(frozen=True)
class Signal:
    """A signal at one point of the cable: its mean square, waveform, and offset.

    The mean square is that of the alternating part, which is what an amplitude
    describes, and the offset is the constant voltage the whole wave sits above zero.
    The mean square is the exact quantity, and the voltages and the power are read
    from it.
    """

    mean_square: VoltageSquared
    waveform: Waveform
    offset: Voltage = ZERO

    @property
    def effective(self) -> Voltage:
        """The effective (RMS) voltage."""
        return self.mean_square.sqrt()

    @property
    def peak(self) -> Voltage:
        """The voltage of the extreme of the signal."""
        return (self.mean_square / self.waveform.mean_square).sqrt()

    @property
    def peak_to_peak(self) -> Voltage:
        """The voltage between the two extremes of the signal."""
        return self.peak * 2

    @property
    def reach(self) -> Voltage:
        """The largest voltage the signal has, above or below zero, offset included."""
        return max(abs(self.offset + self.peak), abs(self.offset - self.peak))

    @property
    def true_effective(self) -> Voltage:
        """The effective voltage a true-RMS meter reads, with the offset in it."""
        return (self.mean_square + self.offset * self.offset).sqrt()

    def power_into(self, load: Resistance) -> Power:
        """Return the power the signal dissipates in `load`."""
        return self.mean_square / load

    def level_into(self, load: Load) -> PowerLevel:
        """Return the level, in dBm, of the power the signal dissipates in `load`.

        A load that draws no current takes no power, and a level of no power does
        not exist.
        """
        if isinstance(load, HighZ):
            msg = "a High Z load draws no current, so there is no power to give a level"
            raise GeneratorError(msg)
        return PowerLevel.from_power(self.power_into(load)).to(DECIBEL_MILLIWATT)

    def after(self, gain: Proportion) -> Signal:
        """Return the signal after a voltage `gain`, which acts squared on the mean."""
        return replace(
            self, mean_square=self.mean_square * gain * gain, offset=self.offset * gain
        )


@dataclass(frozen=True)
class Generator:
    """A generator told to expect `configured_load`, putting out `waveform`."""

    waveform: Waveform
    source: Resistance
    configured_load: Load

    def configured_signal(self, amplitude: Amplitude, offset: Voltage = ZERO) -> Signal:
        """Return the signal across the load the generator was told about.

        This is what the display means: the amplitude and the offset, into the
        configured load.
        """
        match amplitude:
            case PeakToPeak(voltage=voltage):
                half = voltage / 2
                mean_square = half * half * self.waveform.mean_square
            case Effective(voltage=voltage):
                mean_square = voltage * voltage
            case Level(level=level):
                if isinstance(self.configured_load, HighZ):
                    msg = "a level in dBm needs a load that draws power, not High Z"
                    raise GeneratorError(msg)
                mean_square = level.to_power() * self.configured_load
        return Signal(mean_square, self.waveform, offset)

    def signal_into(
        self, amplitude: Amplitude, load: Load, offset: Voltage = ZERO
    ) -> Signal:
        """Return the signal across `load`, the load that is really connected.

        The generator sets the open-circuit voltage that gives the amplitude and the
        offset into the load it was told about, and the load that is connected takes
        its share of that, offset included.
        """
        told = divider(self.configured_load, self.source)
        connected = divider(load, self.source)
        return self.configured_signal(amplitude, offset).after(connected / told)


class LimitError(GeneratorError):
    """A setting that drives the output harder than the generator may be driven."""


@dataclass(frozen=True)
class Spec:
    """The output stage of an instrument, and its limits by configured load."""

    source: Resistance
    limits: dict[Load, Bounds[Voltage]]

    def generator(self, waveform: Waveform, configured_load: Load) -> Generator:
        """Return a generator of this instrument."""
        return Generator(waveform, self.source, configured_load)

    def check(
        self, generator: Generator, amplitude: Amplitude, offset: Voltage = ZERO
    ) -> Signal:
        """Return the signal, or raise `LimitError` if it reaches farther than allowed.

        The limit is on the largest voltage the output reaches into the configured
        load, above or below zero, so it holds for an amplitude set in any of the
        three ways and for any offset, once the signal is converted.
        """
        load = generator.configured_load
        signal = generator.configured_signal(amplitude, offset)
        bounds = self.limits[load]
        if signal.reach not in bounds:
            setting = f"{amplitude}"
            if offset != ZERO:
                setting += f" with an offset of {offset}"
            msg = (
                f"{setting} reaches {signal.reach:.2f} into {load}, "
                f"and the limit is {bounds.describe()}"
            )
            raise LimitError(msg)
        return signal


def load_spec(path: Path) -> Spec:
    """Read the instrument spec from a TOML file, every value with its unit."""
    with path.open("rb") as handle:
        data = tomllib.load(handle)
    limits: dict[Load, Bounds[Voltage]] = {
        parse_load(load): Bounds(le=parse(text, Voltage))
        for load, text in data["maximum_voltage"].items()
    }
    return Spec(parse(data["source_impedance"], Resistance), limits)
