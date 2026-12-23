"""Mayan Long Count units of time.

The Long Count is a count of days in five places.
Each place is worth twenty of the one below it, except the tun, which is eighteen winal.

========= ================= ============== ===============
Unit      Spellings         Relationship   Days
========= ================= ============== ===============
K'in      k’in, kin                        1
Winal     winal, uinal      20 k'in        20
Tun       tun               18 winal       360
K'atun    k’atun, katun     20 tun         7 200
B'ak'tun  bak’tun, baktun   20 k'atun      144 000
========= ================= ============== ===============

A day is exactly 86 400 s, and every unit is an exact whole number of days.
The units measure spans.
Placing a count on a calendar takes an epoch and a correlation, which stay with the
application.

`long_count` splits a span into the five places.
`MAYAN_TIME_UNITS` reads the spellings above at an application boundary, and `parse`
reads them with `allow_archaic=True` once this module is imported.
An apostrophe may be written as ``'`` or ``’``.
Text in positional notation, such as ``8.12.14.8.15``, is for the application to split.

The Japanese mass module has a `Kin` as well, so a program using both imports one of
them under another name.

Examples
--------
The count that began at 13.0.0.0.0 is thirteen b'ak'tun long:

>>> from kuchka.units import DAY
>>> (Baktun(13) + Katun(0) + Tun(0) + Winal(0) + Kin(0)).to(DAY)
1872000 d

For background, see https://en.wikipedia.org/wiki/Mesoamerican_Long_Count_calendar

"""

from __future__ import annotations

from typing import TYPE_CHECKING

from kuchka.dimensions import TIME
from kuchka.internal.unit_table import unit_table
from kuchka.quantities import Time
from kuchka.quantities import UnitDef
from kuchka.quantities.base.units import extend_units
from kuchka.units.temporal.time import DAY

if TYPE_CHECKING:
    from collections.abc import Callable
    from collections.abc import Mapping

    from kuchka.numeric import Numeric


KIN = UnitDef("kin", "k’in", DAY.scale, TIME, words=("k'in", "k’in"))
WINAL = UnitDef("winal", "winal", 20 * KIN.scale, TIME, words=("uinal",))
TUN = UnitDef("tun", "tun", 18 * WINAL.scale, TIME)
KATUN = UnitDef("katun", "k’atun", 20 * TUN.scale, TIME, words=("k'atun", "k’atun"))
BAKTUN = UnitDef(
    "baktun",
    "bak’tun",
    20 * KATUN.scale,
    TIME,
    words=("bak'tun", "bak’tun", "b'ak'tun", "b’ak’tun"),
)


def Kin(value: Numeric) -> Time:
    """Construct a time from a magnitude expressed in k'in.

    Parameters
    ----------
    value : Numeric
        Time magnitude in k'in.

    Returns
    -------
    Time
        Time displayed in k'in.

    Notes
    -----
    One k'in is one day of exactly 86 400 s.

    Examples
    --------
    Jupiter turns faster than any other planet, once in about 35 730 s:

    >>> from kuchka import Second
    >>> f"{Second(35_730).to(KIN):.4f}"
    '0.4135 k’in'

    """
    return Time.of(value, KIN)


def Winal(value: Numeric) -> Time:
    """Construct a time from a magnitude expressed in winal.

    Parameters
    ----------
    value : Numeric
        Time magnitude in winal.

    Returns
    -------
    Time
        Time displayed in winal.

    Notes
    -----
    One winal is 20 k'in, or 20 days.

    Examples
    --------
    Venus takes 19.414 149 12 Ms to orbit the Sun, a little over eleven winal:

    >>> from decimal import Decimal
    >>> from kuchka import Second
    >>> Second(Decimal("19414149.12")).to(WINAL)
    11.23504 winal

    """
    return Time.of(value, WINAL)


def Tun(value: Numeric) -> Time:
    """Construct a time from a magnitude expressed in tun.

    Parameters
    ----------
    value : Numeric
        Time magnitude in tun.

    Returns
    -------
    Time
        Time displayed in tun.

    Notes
    -----
    One tun is 18 winal, or 360 days.

    Examples
    --------
    Tikal Stela 29 is dated 8.12.14.8.15 and the Leiden Plaque 8.14.3.1.12, so the
    two inscriptions lie 1 k'atun, 8 tun, 10 winal, and 17 k'in apart:

    >>> span = Katun(1) + Tun(8) + Winal(10) + Kin(17)
    >>> f"{span.to(TUN):.3f}"
    '28.603 tun'

    """
    return Time.of(value, TUN)


def Katun(value: Numeric) -> Time:
    """Construct a time from a magnitude expressed in k'atun.

    Parameters
    ----------
    value : Numeric
        Time magnitude in k'atun.

    Returns
    -------
    Time
        Time displayed in k'atun.

    Notes
    -----
    One k'atun is 20 tun, or 7 200 days.

    Examples
    --------
    A life of 79 Julian years, typical of the developed world, is about four k'atun:

    >>> from kuchka import JulianYear
    >>> f"{JulianYear(79).to(KATUN):.2f}"
    '4.01 k’atun'

    """
    return Time.of(value, KATUN)


def Baktun(value: Numeric) -> Time:
    """Construct a time from a magnitude expressed in b'ak'tun.

    Parameters
    ----------
    value : Numeric
        Time magnitude in b'ak'tun.

    Returns
    -------
    Time
        Time displayed in b'ak'tun.

    Notes
    -----
    One b'ak'tun is 20 k'atun, or 144 000 days.

    Examples
    --------
    The Holocene began 11 700 years before AD 2000, more than 29 b'ak'tun:

    >>> from kuchka import JulianYear
    >>> f"{JulianYear(11_700).to(BAKTUN):.2f}"
    '29.68 bak’tun'

    """
    return Time.of(value, BAKTUN)


def long_count(span: Time) -> tuple[Time, Time, Time, Time, Time]:
    """Split a span into b'ak'tun, k'atun, tun, winal, and k'in.

    All five places are returned, zeros included, because the notation is positional.
    The first four are whole, and the k'in takes the exact remainder, fraction of a
    day included.
    The b'ak'tun place holds every whole b'ak'tun, so it can pass 13 or 20.
    Higher Long Count periods, such as the piktun, are not represented;
    the result is always a five-component decomposition.

    Parameters
    ----------
    span : Time
        The span to split.

    Returns
    -------
    tuple[Time, Time, Time, Time, Time]
        The five places, largest first, each displayed in its own unit.

    Examples
    --------
    Eighteen winal carry into one tun:

    >>> long_count(Winal(18))
    (0 bak’tun, 0 k’atun, 1 tun, 0 winal, 0 k’in)

    The Holocene, 11 700 years, in Long Count places:

    >>> from kuchka import JulianYear
    >>> long_count(JulianYear(11_700))
    (29 bak’tun, 13 k’atun, 10 tun, 11 winal, 5 k’in)

    A day on Uranus, 62 092 s by the Hubble measurement of 2025, stays in the k'in:

    >>> from kuchka import Second
    >>> f"{long_count(Second(62_092))[-1]:.4f}"
    '0.7187 k’in'

    The parts and spans are equal to each other after the decomposition:

    >>> from kuchka import JulianYear
    >>> span = JulianYear(12345.6789)
    >>> parts = long_count(span)
    >>> sum(parts, Kin(0)) == span
    True

    """
    sign = -1 if span < Kin(0) else 1
    rest = abs(span)
    baktun, rest = divmod(rest, Baktun(1))
    katun, rest = divmod(rest, Katun(1))
    tun, rest = divmod(rest, Tun(1))
    winal, rest = divmod(rest, Winal(1))
    return (
        Baktun(sign * baktun),
        Katun(sign * katun),
        Tun(sign * tun),
        Winal(sign * winal),
        (sign * rest).to(KIN),
    )


MAYAN_TIME_UNITS: Mapping[str, Callable[[Numeric], Time]] = unit_table(
    "MAYAN_TIME_UNITS",
    {KIN: Kin, WINAL: Winal, TUN: Tun, KATUN: Katun, BAKTUN: Baktun},
)
"""Long Count constructors by symbol, for configuration files and external interfaces."""

# Importing this module makes Time display in the units of its table.
extend_units(Time, MAYAN_TIME_UNITS)


__all__ = [
    "BAKTUN",
    "KATUN",
    "KIN",
    "MAYAN_TIME_UNITS",
    "TUN",
    "WINAL",
    "Baktun",
    "Katun",
    "Kin",
    "Tun",
    "Winal",
    "long_count",
]
