"""Sample rate constructors: samples per second, with prefixes.

    from kuchka import KilosamplePerSecond
    from kuchka import SamplePerSecond

    rate = SamplePerSecond(500)
    high_speed_rate = KilosamplePerSecond(420)

`SampleRate` is dimensionally identical to `Frequency`, but is never produced by
generic arithmetic.

A sample rate is written in samples per second and, as often, in hertz: a datasheet
says `48 kSa/s` and `48 kHz` of the same converter.
The hertz family is a unit of `SampleRate` as well as of `Frequency`, units that belong
to both types, and the sample per second belongs to `SampleRate` alone:

    from kuchka import SampleRate, parse
    from kuchka.units import KILOHERTZ

    parse("48 kHz", SampleRate)  # a SampleRate, in kHz
    SampleRate.of(48, KILOHERTZ)  # the same

A read gives a `SampleRate` either way, since the type that is asked for decides, and
`Frequency` has no samples per second.
Nothing on `Frequency` turns into a `SampleRate`: a value read as a frequency has no
acquisition system to belong to, and the field that is declared a `SampleRate` says so.
How many samples fit in a duration is the rate times it, `SampleRate.of(48, KILOHERTZ) *
Millisecond(250)`, a plain number of 12000.

`SAMPLE_RATE_UNITS` maps each symbol to its constructor, for boundary code that reads a
unit as a string from outside the application.
"""

from __future__ import annotations

from decimal import Decimal
from typing import TYPE_CHECKING

from kuchka.dimensions import FREQUENCY
from kuchka.internal.unit_table import unit_table
from kuchka.internal.unit_table import units_of
from kuchka.quantities import SampleRate
from kuchka.quantities import UnitDef
from kuchka.units.temporal.frequency import FREQUENCY_LADDERS
from kuchka.units.temporal.frequency import FREQUENCY_UNITS

if TYPE_CHECKING:
    from collections.abc import Callable
    from collections.abc import Mapping

    from kuchka.numeric import Numeric

SAMPLE_PER_SECOND = UnitDef("sample_per_second", "Sa/s", Decimal(1), FREQUENCY)
KILOSAMPLE_PER_SECOND = UnitDef(
    "kilosample_per_second",
    "kSa/s",
    Decimal(1000),
    FREQUENCY,
)
MEGASAMPLE_PER_SECOND = UnitDef(
    "megasample_per_second",
    "MSa/s",
    Decimal(1_000_000),
    FREQUENCY,
)

SampleRate.canonical_unit = SAMPLE_PER_SECOND


def SamplePerSecond(value: Numeric) -> SampleRate:
    """Construct a SampleRate from a magnitude expressed in samples per second."""
    return SampleRate.of(value, SAMPLE_PER_SECOND)


def KilosamplePerSecond(value: Numeric) -> SampleRate:
    """Construct a SampleRate from a magnitude expressed in kilosamples per second."""
    return SampleRate.of(value, KILOSAMPLE_PER_SECOND)


def MegasamplePerSecond(value: Numeric) -> SampleRate:
    """Construct a SampleRate from a magnitude expressed in megasamples per second."""
    return SampleRate.of(value, MEGASAMPLE_PER_SECOND)


def _in_unit(unit: UnitDef) -> Callable[[Numeric], SampleRate]:
    """Return the constructor that reads a number in `unit` as a `SampleRate`."""

    def read_as_sample_rate(value: Numeric) -> SampleRate:
        return SampleRate.of(value, unit)

    return read_as_sample_rate


SAMPLE_RATE_UNITS: Mapping[str, Callable[[Numeric], SampleRate]] = unit_table(
    "SAMPLE_RATE_UNITS",
    {
        SAMPLE_PER_SECOND: SamplePerSecond,
        KILOSAMPLE_PER_SECOND: KilosamplePerSecond,
        MEGASAMPLE_PER_SECOND: MegasamplePerSecond,
        **{
            unit: _in_unit(unit)
            for unit in units_of(FREQUENCY_UNITS)
            if isinstance(unit, UnitDef)
        },
    },
)

SAMPLE_RATE_LADDERS: tuple[tuple[UnitDef, ...], ...] = (
    (
        SAMPLE_PER_SECOND,
        KILOSAMPLE_PER_SECOND,
        MEGASAMPLE_PER_SECOND,
    ),
    *FREQUENCY_LADDERS,
)
"""The units `auto_scale` moves a sample rate along, smallest first: samples per second
for a rate written in them, and hertz for one written in hertz."""

__all__ = [
    "KILOSAMPLE_PER_SECOND",
    "MEGASAMPLE_PER_SECOND",
    "SAMPLE_PER_SECOND",
    "SAMPLE_RATE_LADDERS",
    "SAMPLE_RATE_UNITS",
    "KilosamplePerSecond",
    "MegasamplePerSecond",
    "SamplePerSecond",
]
