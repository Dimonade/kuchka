"""A capture of a 12 V supply rail, and the figures a test report takes from it.

The samples are what a digitizer would hand over, computed here so that the example
runs anywhere and gives the same record each time.
"""

from __future__ import annotations

from dataclasses import dataclass

import numpy as np

from kuchka import MegasamplePerSecond
from kuchka import Microsecond
from kuchka import Millivolt
from kuchka import Time
from kuchka import Voltage
from kuchka.numpy import QuantityArray
from kuchka.numpy import Trace
from kuchka.units import MILLIVOLT

# The limits of the rail, as the specification writes them.
LOWEST = Millivolt(11_400)
HIGHEST = Millivolt(12_600)
RIPPLE_LIMIT = Millivolt(120)
# The load switches on here, and the rail needs this long to settle again.
LOAD_STEP = Microsecond(0)
SETTLING = Microsecond(400)


def acquire() -> Trace[Voltage]:
    """Return 2 ms of the rail at 1 MSa/s, from 500 us before the load step.

    The rail carries 40 mV of switching ripple, and drops by 450 mV when the load
    switches on, recovering with a time constant of 80 us.
    A converter gives whole millivolts, so the samples are rounded to them.
    """
    seconds = (np.arange(2000) - 500) * 1e-6
    ripple = 40 * np.sin(2 * np.pi * 100_000 * seconds)
    droop = np.where(seconds >= 0, 450 * np.exp(-np.maximum(seconds, 0) / 80e-6), 0)
    counts = np.round(12_050 + ripple - droop).astype(np.int16)
    samples = QuantityArray.of(Voltage, counts, MILLIVOLT)
    return Trace.at_rate(samples, MegasamplePerSecond(1), start=Microsecond(-500))


@dataclass(frozen=True)
class Report:
    """The figures of one capture."""

    ripple: Voltage
    ripple_rms: Voltage
    deepest: Voltage
    deepest_at: Time
    within_limits: bool
    ripple_in_limit: bool


def analyze(rail: Trace[Voltage]) -> Report:
    """Return the figures of the capture of a rail.

    The ripple is measured before the load step and after the rail has settled,
    so that the droop is not counted as ripple.
    """
    steady = rail.between(rail.start, LOAD_STEP).samples
    settled = rail.between(SETTLING, rail.start + rail.duration).samples
    ripple = max(steady.peak_to_peak(), settled.peak_to_peak())
    lowest_sample = rail.samples.argmin()
    in_band = (rail.samples >= LOWEST) & (rail.samples <= HIGHEST)
    return Report(
        ripple=ripple,
        ripple_rms=(steady - steady.mean()).rms(),
        deepest=rail[lowest_sample],
        deepest_at=rail.time_at(lowest_sample),
        within_limits=bool(in_band.all()),
        ripple_in_limit=ripple <= RIPPLE_LIMIT,
    )
