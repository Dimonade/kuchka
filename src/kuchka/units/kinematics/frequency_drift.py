"""FrequencyDrift constructors: hertz per second and its scales.

`FrequencyDrift` is the rate of change of a frequency.
`HertzPerSecond` is the coherent SI unit, `MegahertzPerHour` the unit of laser
datasheets, and `MegahertzPerMicrosecond` the chirp slope of FMCW radar:

>>> from kuchka import Hertz
>>> from kuchka import Second
>>> Hertz(50) / Second(10)
5 Hz/s

A drift times a wavelength is the acceleration along the line of sight, which is how a
Doppler track reads as motion:

>>> from kuchka import HertzPerSecond
>>> from kuchka import Metre
>>> HertzPerSecond(2) * Metre(0.5)
1 m/s²

Examples
--------
The slope of a radar chirp from its bandwidth and ramp time:

>>> from kuchka import Gigahertz
>>> from kuchka import Microsecond
>>> from kuchka.units import MEGAHERTZ_PER_MICROSECOND
>>> (Gigahertz(1) / Microsecond(50)).to(MEGAHERTZ_PER_MICROSECOND)
20 MHz/µs

Notes
-----
A rotation counts an angle and is an `AngularAcceleration`, which
`to_angular_acceleration()` gives: one hertz per second is one turn per second squared.
`FREQUENCY_DRIFT_UNITS` maps the published symbols to constructors for input that
arrives as a separate unit field.

"""

from __future__ import annotations

from fractions import Fraction
from typing import TYPE_CHECKING

from kuchka.dimensions import FREQUENCY_SQUARED
from kuchka.internal import prefixes
from kuchka.internal.prefixes import with_prefix
from kuchka.internal.unit_table import unit_table
from kuchka.quantities import FrequencyDrift
from kuchka.quantities import UnitDef
from kuchka.units.temporal import HERTZ
from kuchka.units.temporal import SECOND

if TYPE_CHECKING:
    from collections.abc import Callable
    from collections.abc import Mapping

    from kuchka.numeric import Numeric

HERTZ_PER_SECOND = UnitDef(
    "hertz_per_second",
    "Hz/s",
    HERTZ.scale / SECOND.scale,
    FREQUENCY_SQUARED,
    words=("hertz per second",),
)
MILLIHERTZ_PER_SECOND = with_prefix(prefixes.MILLI, HERTZ_PER_SECOND)
KILOHERTZ_PER_SECOND = with_prefix(prefixes.KILO, HERTZ_PER_SECOND)
MEGAHERTZ_PER_SECOND = with_prefix(prefixes.MEGA, HERTZ_PER_SECOND)
GIGAHERTZ_PER_SECOND = with_prefix(prefixes.GIGA, HERTZ_PER_SECOND)
MEGAHERTZ_PER_HOUR = UnitDef(
    "megahertz_per_hour",
    "MHz/h",
    Fraction(10**6, 3600),
    FREQUENCY_SQUARED,
    words=("megahertz per hour",),
)
MEGAHERTZ_PER_MICROSECOND = UnitDef(
    "megahertz_per_microsecond",
    "MHz/µs",
    Fraction(10**12),
    FREQUENCY_SQUARED,
    aliases=("MHz/us",),
    words=("megahertz per microsecond",),
)

FrequencyDrift.canonical_unit = HERTZ_PER_SECOND


def MillihertzPerSecond(value: Numeric) -> FrequencyDrift:
    """Construct a FrequencyDrift from millihertz per second.

    Parameters
    ----------
    value : Numeric
        Magnitude in millihertz per second.

    Returns
    -------
    FrequencyDrift
        FrequencyDrift represented in millihertz per second.

    Examples
    --------
    A 10 MHz reference oscillator still settling after power-up drifts:

    >>> from kuchka import Hour
    >>> drift = MillihertzPerSecond(0.5)
    >>> drift
    0.5 mHz/s

    Left for an hour at that rate, it has moved by:

    >>> drift * Hour(1)
    1.8 Hz

    """
    return FrequencyDrift.of(value, MILLIHERTZ_PER_SECOND)


def HertzPerSecond(value: Numeric) -> FrequencyDrift:
    """Construct a FrequencyDrift from hertz per second.

    Parameters
    ----------
    value : Numeric
        Magnitude in hertz per second.

    Returns
    -------
    FrequencyDrift
        FrequencyDrift represented in hertz per second.

    Examples
    --------
    A drift is read off two frequency readings and the time between them:

    >>> HertzPerSecond(-10)
    -10 Hz/s

    A receiver tracks a carrier that falls from 8.0 to 2.0 kHz of Doppler offset over a
    ten minute satellite pass:

    >>> from kuchka import Kilohertz
    >>> from kuchka import Minute
    >>> (Kilohertz(2) - Kilohertz(8)) / Minute(10)
    -10 Hz/s

    The time a tracking loop has before it is 100 Hz behind:

    >>> from kuchka import Hertz
    >>> from kuchka.units import SECOND
    >>> (Hertz(100) / HertzPerSecond(10)).to(SECOND)
    10 s

    """
    return FrequencyDrift.of(value, HERTZ_PER_SECOND)


def KilohertzPerSecond(value: Numeric) -> FrequencyDrift:
    """Construct a FrequencyDrift from kilohertz per second.

    Parameters
    ----------
    value : Numeric
        Magnitude in kilohertz per second.

    Returns
    -------
    FrequencyDrift
        FrequencyDrift represented in kilohertz per second.

    Examples
    --------
    A sweep generator crosses the audio band, 20 kHz, in four seconds:

    >>> from kuchka import Kilohertz
    >>> from kuchka import Second
    >>> KilohertzPerSecond(5) * Second(4) == Kilohertz(20)
    True

    A 5 kHz/s drift on a 3 cm radio line is the acceleration of the emitter along the
    line of sight:

    >>> from kuchka import Centimetre
    >>> KilohertzPerSecond(5) * Centimetre(3)
    150 m/s²

    """
    return FrequencyDrift.of(value, KILOHERTZ_PER_SECOND)


def MegahertzPerSecond(value: Numeric) -> FrequencyDrift:
    """Construct a FrequencyDrift from megahertz per second.

    Parameters
    ----------
    value : Numeric
        Magnitude in megahertz per second.

    Returns
    -------
    FrequencyDrift
        FrequencyDrift represented in megahertz per second.

    Examples
    --------
    A synthesiser slews its output at a fixed rate:

    >>> MegahertzPerSecond(200)
    200 MHz/s

    A retune of 50 MHz then takes:

    >>> from kuchka import Megahertz
    >>> from kuchka.units import MILLISECOND
    >>> (Megahertz(50) / MegahertzPerSecond(200)).to(MILLISECOND)
    250 ms

    A spectrum analyser sweeps 500 MHz in a quarter of a second:

    >>> from kuchka import Megahertz
    >>> from kuchka import Millisecond
    >>> from kuchka.units import MEGAHERTZ_PER_SECOND
    >>> (Megahertz(500) / Millisecond(250)).to(MEGAHERTZ_PER_SECOND)
    2000 MHz/s

    """
    return FrequencyDrift.of(value, MEGAHERTZ_PER_SECOND)


def GigahertzPerSecond(value: Numeric) -> FrequencyDrift:
    """Construct a FrequencyDrift from gigahertz per second.

    Parameters
    ----------
    value : Numeric
        Magnitude in gigahertz per second.

    Returns
    -------
    FrequencyDrift
        FrequencyDrift represented in gigahertz per second.

    Examples
    --------
    A laser is swept across an absorption line:

    >>> GigahertzPerSecond(2)
    2 GHz/s

    A line 500 MHz wide is crossed in:

    >>> from kuchka import Megahertz
    >>> from kuchka.units import MILLISECOND
    >>> (Megahertz(500) / GigahertzPerSecond(2)).to(MILLISECOND)
    250 ms

    A tunable laser scans 125 GHz of its line in half a second:

    >>> from kuchka import Gigahertz
    >>> from kuchka import Millisecond
    >>> from kuchka.units import GIGAHERTZ_PER_SECOND
    >>> (Gigahertz(125) / Millisecond(500)).to(GIGAHERTZ_PER_SECOND)
    250 GHz/s

    """
    return FrequencyDrift.of(value, GIGAHERTZ_PER_SECOND)


def MegahertzPerHour(value: Numeric) -> FrequencyDrift:
    """Construct a FrequencyDrift from megahertz per hour.

    Parameters
    ----------
    value : Numeric
        Magnitude in megahertz per hour.

    Returns
    -------
    FrequencyDrift
        FrequencyDrift represented in megahertz per hour.

    Examples
    --------
    A laser whose datasheet allows 180 MHz/h of drift moves per minute by at most:

    >>> from kuchka import Minute
    >>> from kuchka.units import MEGAHERTZ
    >>> (MegahertzPerHour(180) * Minute(1)).to(MEGAHERTZ)
    3 MHz

    A wavemeter log shows a lock that is due again once the laser has moved 30 MHz:

    >>> from kuchka import Megahertz
    >>> from kuchka.units import MINUTE
    >>> (Megahertz(30) / MegahertzPerHour(180)).to(MINUTE)
    10 min

    """
    return FrequencyDrift.of(value, MEGAHERTZ_PER_HOUR)


def MegahertzPerMicrosecond(value: Numeric) -> FrequencyDrift:
    """Construct a FrequencyDrift from megahertz per microsecond.

    Parameters
    ----------
    value : Numeric
        Magnitude in megahertz per microsecond.

    Returns
    -------
    FrequencyDrift
        FrequencyDrift represented in megahertz per microsecond.

    Examples
    --------
    The chirp slope of an automotive radar, as its datasheet writes it, sweeps during a
    40 µs ramp:

    >>> from kuchka import Microsecond
    >>> from kuchka.units import GIGAHERTZ
    >>> slope = MegahertzPerMicrosecond(30)
    >>> (slope * Microsecond(40)).to(GIGAHERTZ)
    1.2 GHz

    A radar needs 600 MHz of bandwidth, and its ramp at 20 MHz/µs lasts:

    >>> from kuchka import Megahertz
    >>> from kuchka.units import MICROSECOND
    >>> (Megahertz(600) / MegahertzPerMicrosecond(20)).to(MICROSECOND)
    30 µs

    """
    return FrequencyDrift.of(value, MEGAHERTZ_PER_MICROSECOND)


FREQUENCY_DRIFT_UNITS: Mapping[str, Callable[[Numeric], FrequencyDrift]] = unit_table(
    "FREQUENCY_DRIFT_UNITS",
    {
        MILLIHERTZ_PER_SECOND: MillihertzPerSecond,
        HERTZ_PER_SECOND: HertzPerSecond,
        KILOHERTZ_PER_SECOND: KilohertzPerSecond,
        MEGAHERTZ_PER_SECOND: MegahertzPerSecond,
        GIGAHERTZ_PER_SECOND: GigahertzPerSecond,
        MEGAHERTZ_PER_HOUR: MegahertzPerHour,
        MEGAHERTZ_PER_MICROSECOND: MegahertzPerMicrosecond,
    },
)

FREQUENCY_DRIFT_LADDERS: tuple[tuple[UnitDef, ...], ...] = (
    (
        MILLIHERTZ_PER_SECOND,
        HERTZ_PER_SECOND,
        KILOHERTZ_PER_SECOND,
        MEGAHERTZ_PER_SECOND,
        GIGAHERTZ_PER_SECOND,
    ),
)
"""The units `auto_scale` moves along, smallest first."""

__all__ = [
    "FREQUENCY_DRIFT_LADDERS",
    "FREQUENCY_DRIFT_UNITS",
    "GIGAHERTZ_PER_SECOND",
    "HERTZ_PER_SECOND",
    "KILOHERTZ_PER_SECOND",
    "MEGAHERTZ_PER_HOUR",
    "MEGAHERTZ_PER_MICROSECOND",
    "MEGAHERTZ_PER_SECOND",
    "MILLIHERTZ_PER_SECOND",
    "GigahertzPerSecond",
    "HertzPerSecond",
    "KilohertzPerSecond",
    "MegahertzPerHour",
    "MegahertzPerMicrosecond",
    "MegahertzPerSecond",
    "MillihertzPerSecond",
]
