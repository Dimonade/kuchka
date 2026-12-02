"""Power level constructors: the decibel-watt and the decibel-milliwatt.

`PowerLevel` states a power on a logarithmic scale, as the number of decibels it lies
above a reference power: ``10 * log10(power / reference)``.
`DecibelWatt` measures against 1 W, `DecibelMilliwatt` against 1 mW, and the
decibel-watt is the canonical unit, so a level converts to the `Power` it describes by
evaluating a power of ten.

Radio, optical, and audio engineering quote powers this way because a chain of gains
and losses then adds, and because the powers involved span many orders of magnitude.
A radio transmitter, a receiver sensitivity, a laser, and a photodetector are all
specified in dBm, and a broadcast transmitter or an amplifier rating in dBW:

>>> from kuchka import DecibelMilliwatt
>>> DecibelMilliwatt(-10)
-10 dBm

The decibel-milliwatt is the unit of the small powers.
0 dBm is a milliwatt, the power a receiver sensitivity or a laser pointer starts from,
and -100 dBm is the power of a weak signal at a receiver input.
The decibel-watt is the unit of the large ones: 0 dBW is a watt, and a 1 kW transmitter
is 30 dBW.

Examples
--------
A radio transmitter puts 20 dBm into a cable that loses 3.5 dB, and an amplifier then
adds 10 dB.
A level moves by a gain or a loss, and the result is a level:

>>> from kuchka import Decibel
>>> transmitter = DecibelMilliwatt(20)
>>> cable = Decibel(-3.5)
>>> amplifier = Decibel(10)
>>> transmitter + cable + amplifier
26.5 dBm

A receiver needs -90 dBm to decode a signal, and the signal arrives at -72 dBm.
The margin is the difference of two levels, which is a gain and not a level:

>>> sensitivity = DecibelMilliwatt(-90)
>>> received = DecibelMilliwatt(-72)
>>> received - sensitivity
18 dB

The same power reads in either unit, and the conversion is exact.
A 1 kW transmitter is 60 dBm and 30 dBW:

>>> from kuchka import DecibelWatt
>>> from kuchka import Kilowatt
>>> from kuchka import PowerLevel
>>> from kuchka.units import DECIBEL_MILLIWATT
>>> transmitter_power = PowerLevel.from_power(Kilowatt(1))
>>> transmitter_power
30 dBW
>>> transmitter_power.to(DECIBEL_MILLIWATT)
60 dBm

A level is a logarithm, so it converts to power by a power of ten.
A level that is a whole multiple of 10 dB from the reference is an exact power of ten,
and 30 dBm is exactly a watt:

>>> from kuchka import Watt
>>> DecibelMilliwatt(30).to_power() == Watt(1)
True

Two signals of -3 dBm each do not make a signal of -6 dBm or of 0 dBm.
Powers add and levels do not, so the sum goes through the linear quantity.
It comes out near 0 dBm, since a doubling of power is about 3 dB:

>>> each = DecibelMilliwatt(-3).to_power()
>>> combined = PowerLevel.from_power(each + each).to(DECIBEL_MILLIWATT)
>>> f"{combined:.2f}"
'0.01 dBm'

A level adds to no other level, and a reading says so:

>>> DecibelMilliwatt(-3) + DecibelMilliwatt(-3)  # doctest: +ELLIPSIS
Traceback (most recent call last):
...
kuchka.errors.MeasurementError: Cannot add two `PowerLevel` values: ...

A configuration file or an instrument reply reads a level written as text:

>>> from kuchka import parse
>>> parse("-10 dBm", PowerLevel)
-10 dBm

Notes
-----
The level of a power against a reference is ``10 * log10(power / reference)``, and a
factor of ten in power is 10 dB.
The reference of the decibel-watt is 1 W, and that of the decibel-milliwatt is 1 mW,
so 0 dBm is -30 dBW, and the two units differ by an exact offset.
The unit says the reference: a level is not a ratio, and 20 dBm and 20 dB are
different things.
A ratio of two powers is a `LogarithmicRatio`, and a level shifts by one:
``DecibelMilliwatt(-10) + Decibel(20) == DecibelMilliwatt(10)``.

Adding the logarithms of two powers multiplies the powers, which describes no power,
so two levels do not add.
Subtracting them divides the powers, which is a ratio, so the difference of two levels
is a `LogarithmicRatio`.
A level is not scaled by a plain number either, because twice a level is not twice the
power.

Only the logarithm is irrational.
Levels combine, shift, compare, and convert between the two units exactly, and the
conversion to or from a `Power` evaluates a logarithm in `Decimal` at the precision of
the active context.
Converting a power to a level and back therefore returns the power to that precision,
and an exact power of ten returns exactly.
A power of zero or less has no level.

`POWER_LEVEL_UNITS` maps symbols such as ``"dBm"`` and ``"dBW"`` to their
constructors.
It is intended for boundary code that reads a level unit from configuration files,
instrument replies, and other external sources.

References
----------
BIPM, The International System of Units (SI Brochure), on the bel and logarithmic
quantities:
https://www.bipm.org/en/publications/si-brochure

See Also
--------
~kuchka.quantities.PowerLevel
    The quantity these units measure.
~kuchka.quantities.LogarithmicRatio
    The difference of two levels, and the gain a level shifts by.
~kuchka.quantities.Power
    The linear quantity a level describes.
kuchka.units.logarithmic
    The decibel and the bel, which state a ratio.

"""

from __future__ import annotations

from typing import TYPE_CHECKING

from kuchka.internal.unit_table import unit_table
from kuchka.numeric import to_exact
from kuchka.quantities import PowerLevel
from kuchka.quantities import ReferencedLogarithmicUnitDef

if TYPE_CHECKING:
    from collections.abc import Callable
    from collections.abc import Mapping

    from kuchka.numeric import Numeric

DECIBEL_WATT = ReferencedLogarithmicUnitDef(
    "decibel_watt",
    "dBW",
    1,
    0,
    aliases=("dB(W)",),
    words=("decibel-watt", "decibel watt"),
)
"""Decibel-watts: one unit is 1 dB, and 0 dBW is a power of 1 W."""
DECIBEL_MILLIWATT = ReferencedLogarithmicUnitDef(
    "decibel_milliwatt",
    "dBm",
    1,
    -30,
    aliases=("dB(mW)", "dBmW"),
    words=("decibel-milliwatt", "decibel milliwatt"),
)
"""Decibel-milliwatts: one unit is 1 dB, and 0 dBm is a power of 1 mW, or -30 dBW."""

PowerLevel._canonical_unit = DECIBEL_WATT  # noqa: SLF001 -- this module owns PowerLevel's canonical unit


def DecibelWatt(value: Numeric) -> PowerLevel:
    """Construct a power level from a magnitude expressed in decibel-watts.

    Parameters
    ----------
    value : Numeric
        Level in decibels above 1 W.

    Returns
    -------
    PowerLevel
        Level represented in decibel-watts.

    Notes
    -----
    0 dBW is a power of exactly 1 W, and a level of 10 dBW is 10 W.

    Examples
    --------
    A 5 kW broadcast transmitter works at about 37 dBW:

    >>> transmitter = DecibelWatt(37)
    >>> transmitter
    37 dBW

    The same transmitter in the unit of the small powers is 67 dBm, since 0 dBW is
    30 dBm:

    >>> from kuchka.units import DECIBEL_MILLIWATT
    >>> transmitter.to(DECIBEL_MILLIWATT)
    67 dBm

    """
    return PowerLevel(
        to_exact(value) * DECIBEL_WATT.scale + DECIBEL_WATT.offset, DECIBEL_WATT
    )


def DecibelMilliwatt(value: Numeric) -> PowerLevel:
    """Construct a power level from a magnitude expressed in decibel-milliwatts.

    Parameters
    ----------
    value : Numeric
        Level in decibels above 1 mW.

    Returns
    -------
    PowerLevel
        Level represented in decibel-milliwatts.

    Notes
    -----
    0 dBm is a power of exactly 1 mW, which is -30 dBW.

    Examples
    --------
    A Bluetooth Low Energy radio transmits at 0 dBm, and receives a signal at the
    bottom of its range at about -95 dBm:

    >>> transmit = DecibelMilliwatt(0)
    >>> receive = DecibelMilliwatt(-95)
    >>> transmit - receive
    95 dB

    The level and the power it describes are the same value, in two scales.
    0 dBm is a milliwatt, and 0 dBm is -30 dBW:

    >>> from kuchka import DecibelWatt
    >>> from kuchka import Milliwatt
    >>> transmit.to_power() == Milliwatt(1)
    True
    >>> transmit == DecibelWatt(-30)
    True

    """
    return PowerLevel(
        to_exact(value) * DECIBEL_MILLIWATT.scale + DECIBEL_MILLIWATT.offset,
        DECIBEL_MILLIWATT,
    )


POWER_LEVEL_UNITS: Mapping[str, Callable[[Numeric], PowerLevel]] = unit_table(
    "POWER_LEVEL_UNITS",
    {
        DECIBEL_WATT: DecibelWatt,
        DECIBEL_MILLIWATT: DecibelMilliwatt,
    },
)

__all__ = [
    "DECIBEL_MILLIWATT",
    "DECIBEL_WATT",
    "POWER_LEVEL_UNITS",
    "DecibelMilliwatt",
    "DecibelWatt",
]
