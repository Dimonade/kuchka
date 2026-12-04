"""Voltage level constructors: the decibel-volt, -millivolt, -microvolt, and -unloaded.

`VoltageLevel` states an effective (RMS) voltage on a logarithmic scale, as the number
of decibels it lies above a reference voltage: ``20 * log10(voltage / reference)``.
`DecibelVolt` measures against 1 V, `DecibelMillivolt` against 1 mV,
`DecibelMicrovolt` against 1 µV, and `DecibelUnloaded` against the 0.7746 V that
dissipates 1 mW in 600 ohms.
The decibel-volt is the canonical unit, so a level converts to the `Voltage` it
describes by evaluating a power of ten.

Audio, cable television, and radio-frequency engineering quote voltages this way:
consumer audio gear in dBV, professional audio in dBu, a cable television signal in
dBmV, and a receiver input or an electromagnetic emission in dBµV.

>>> from kuchka import DecibelVolt
>>> DecibelVolt(-10)
-10 dBV

Examples
--------
Consumer audio equipment puts out a line level of -10 dBV, and professional equipment
one of +4 dBu.
Both are an ordinary voltage on a different scale, and the gap between the two scales
is the difference of the levels:

>>> from kuchka import DecibelUnloaded
>>> consumer = DecibelVolt(-10)
>>> professional = DecibelUnloaded(4)
>>> f"{professional - consumer:.2f}"
'11.78 dB'

The same levels read as the voltage on the wire.
A consumer output of -10 dBV is about 316 mV, and a professional output of +4 dBu is
about 1.23 V:

>>> from kuchka import Millivolt
>>> from kuchka.units import VOLT
>>> consumer.to_voltage().is_close(Millivolt(316), tolerance=Millivolt(1))
True
>>> f"{professional.to_voltage().to(VOLT):.2f}"
'1.23 V'

A cable television signal is 0 dBmV when it is a millivolt across the 75 ohms of the
cable.
The power a level delivers depends on the resistance it works into, so the conversion
names it, and a 0 dBmV signal is -48.75 dBm:

>>> from kuchka import DecibelMillivolt
>>> from kuchka import Ohm
>>> from kuchka.units import DECIBEL_MILLIWATT
>>> signal = DecibelMillivolt(0)
>>> f"{signal.to_power_level(into=Ohm(75)).to(DECIBEL_MILLIWATT):.2f}"
'-48.75 dBm'

The same signal at the 50 ohms of a radio-frequency system is a different power, and
107 dBµV is near 0 dBm there:

>>> from kuchka import DecibelMicrovolt
>>> receiver_input = DecibelMicrovolt(107)
>>> f"{receiver_input.to_power_level(into=Ohm(50)).to(DECIBEL_MILLIWATT):.2f}"
'0.01 dBm'

The units of one reference differ by an exact offset, and the voltage at a whole
multiple of 20 dB is exact.
60 dB above a millivolt is a volt, and 20 dBV is exactly 10 V:

>>> from kuchka import Volt
>>> DecibelMillivolt(60) == DecibelVolt(0)
True
>>> DecibelVolt(20).to_voltage() == Volt(10)
True

A level adds to no other level, and a gain shifts one:

>>> from kuchka import Decibel
>>> DecibelMicrovolt(40) + Decibel(20)
60 dBµV

A configuration file or an instrument reply reads a level written as text:

>>> from kuchka import VoltageLevel
>>> from kuchka import parse
>>> parse("-10 dBV", VoltageLevel)
-10 dBV

Notes
-----
The level of a voltage against a reference is ``20 * log10(voltage / reference)``, and
a factor of ten in voltage is 20 dB, since the power a voltage delivers goes with its
square.
The reference of the decibel-volt is 1 V, that of the decibel-millivolt is 1 mV, and
that of the decibel-microvolt is 1 µV, so 0 dBV is 60 dBmV and 120 dBµV.
The reference of the decibel-unloaded is the square root of 0.6 V, the voltage that
dissipates 1 mW in 600 ohms, so 0 dBu is about -2.2185 dBV.
That offset is irrational, and `kuchka` holds it as an exact rational to 100 decimal
places, as it holds pi.

The voltage of a level is an effective (RMS) voltage.
A peak voltage of a sine wave is the square root of 2 times the effective one.

A level moves by a gain or a loss, and the difference of two levels is a
`LogarithmicRatio`.
Two levels do not add, and a level is not scaled by a plain number.

A voltage level and a power level of the same signal differ by the resistance the
signal works into.
`VoltageLevel.to_power_level()` and `VoltageLevel.from_power_level()` take that
resistance as an argument, since the power is the voltage squared divided by it, and
only the logarithm of the resistance enters.
The resistance has to be positive.

`VOLTAGE_LEVEL_UNITS` maps symbols such as ``"dBV"`` and ``"dBu"`` to their
constructors.
It is intended for boundary code that reads a level unit from configuration files,
instrument replies, and other external sources.
Matching is case-sensitive, and the older spelling ``dBv`` is not read, since it has
meant both the decibel-volt and the decibel-unloaded.

References
----------
BIPM, The International System of Units (SI Brochure), on the bel and logarithmic
quantities:
https://www.bipm.org/en/publications/si-brochure

See Also
--------
~kuchka.quantities.VoltageLevel
    The quantity these units measure.
~kuchka.quantities.PowerLevel
    The level of a power, which a voltage level converts to through a resistance.
~kuchka.quantities.Voltage
    The linear quantity a level describes.
kuchka.units.mechanics.power_level
    The decibel-watt and the decibel-milliwatt.

"""

from __future__ import annotations

from typing import TYPE_CHECKING

from kuchka.internal import symbols
from kuchka.internal.constants import DBU_IN_DBV
from kuchka.internal.unit_table import unit_table
from kuchka.numeric import to_exact
from kuchka.quantities import ReferencedLogarithmicUnitDef
from kuchka.quantities import VoltageLevel

if TYPE_CHECKING:
    from collections.abc import Callable
    from collections.abc import Mapping

    from kuchka.numeric import Numeric

DECIBEL_VOLT = ReferencedLogarithmicUnitDef(
    "decibel_volt",
    "dBV",
    1,
    0,
    aliases=("dB(V)",),
    words=("decibel-volt", "decibel volt"),
)
"""Decibel-volts: one unit is 1 dB, and 0 dBV is a voltage of 1 V."""
DECIBEL_MILLIVOLT = ReferencedLogarithmicUnitDef(
    "decibel_millivolt",
    "dBmV",
    1,
    -60,
    aliases=("dB(mV)",),
    words=("decibel-millivolt", "decibel millivolt"),
)
"""Decibel-millivolts: one unit is 1 dB, and 0 dBmV is a voltage of 1 mV."""
DECIBEL_MICROVOLT = ReferencedLogarithmicUnitDef(
    "decibel_microvolt",
    f"dB{symbols.MICRO}V",
    1,
    -120,
    aliases=("dBuV", f"dB({symbols.MICRO}V)", "dB(uV)"),
    words=("decibel-microvolt", "decibel microvolt"),
)
"""Decibel-microvolts: one unit is 1 dB, and 0 dBµV is a voltage of 1 µV."""
DECIBEL_UNLOADED = ReferencedLogarithmicUnitDef(
    "decibel_unloaded",
    "dBu",
    1,
    DBU_IN_DBV,
    words=("decibel-unloaded", "decibel unloaded"),
)
"""Decibel-unloaded: one unit is 1 dB, and 0 dBu is 0.7746 V, 1 mW in 600 ohms."""

VoltageLevel._canonical_unit = DECIBEL_VOLT  # noqa: SLF001 -- this module owns VoltageLevel's canonical unit


def DecibelVolt(value: Numeric) -> VoltageLevel:
    """Construct a voltage level from a magnitude expressed in decibel-volts.

    Parameters
    ----------
    value : Numeric
        Level in decibels above 1 V.

    Returns
    -------
    VoltageLevel
        Level represented in decibel-volts.

    Notes
    -----
    0 dBV is an effective voltage of exactly 1 V, and a level of 20 dBV is 10 V.

    Examples
    --------
    A consumer CD player puts out a line level of -10 dBV:

    >>> line_level = DecibelVolt(-10)
    >>> line_level
    -10 dBV

    The voltage is a power of ten of the level, and a level of -20 dBV is exactly a
    tenth of a volt:

    >>> from kuchka import Millivolt
    >>> DecibelVolt(-20).to_voltage() == Millivolt(100)
    True

    """
    return VoltageLevel(
        to_exact(value) * DECIBEL_VOLT.scale + DECIBEL_VOLT.offset, DECIBEL_VOLT
    )


def DecibelMillivolt(value: Numeric) -> VoltageLevel:
    """Construct a voltage level from a magnitude expressed in decibel-millivolts.

    Parameters
    ----------
    value : Numeric
        Level in decibels above 1 mV.

    Returns
    -------
    VoltageLevel
        Level represented in decibel-millivolts.

    Notes
    -----
    0 dBmV is an effective voltage of exactly 1 mV, which is -60 dBV.

    Examples
    --------
    A cable television tuner needs a signal of at least 0 dBmV at its input and is
    overloaded above 15 dBmV, a window of 15 dB:

    >>> from kuchka import DecibelVolt
    >>> weakest = DecibelMillivolt(0)
    >>> strongest = DecibelMillivolt(15)
    >>> strongest - weakest
    15 dB

    The level and the voltage it describes are the same value on two scales:

    >>> weakest == DecibelVolt(-60)
    True

    """
    return VoltageLevel(
        to_exact(value) * DECIBEL_MILLIVOLT.scale + DECIBEL_MILLIVOLT.offset,
        DECIBEL_MILLIVOLT,
    )


def DecibelMicrovolt(value: Numeric) -> VoltageLevel:
    """Construct a voltage level from a magnitude expressed in decibel-microvolts.

    Parameters
    ----------
    value : Numeric
        Level in decibels above 1 µV.

    Returns
    -------
    VoltageLevel
        Level represented in decibel-microvolts.

    Notes
    -----
    0 dBµV is an effective voltage of exactly 1 µV, which is -120 dBV.

    Examples
    --------
    A conducted emission limit of 66 dBµV allows an effective voltage of about 2 mV:

    >>> from kuchka import Millivolt
    >>> limit = DecibelMicrovolt(66)
    >>> limit.to_voltage().is_close(Millivolt(2), tolerance=Millivolt(0.01))
    True

    A measured emission of 58.5 dBµV leaves a margin of 7.5 dB under it:

    >>> limit - DecibelMicrovolt(58.5)
    7.5 dB

    """
    return VoltageLevel(
        to_exact(value) * DECIBEL_MICROVOLT.scale + DECIBEL_MICROVOLT.offset,
        DECIBEL_MICROVOLT,
    )


def DecibelUnloaded(value: Numeric) -> VoltageLevel:
    """Construct a voltage level from a magnitude expressed in decibel-unloaded.

    Parameters
    ----------
    value : Numeric
        Level in decibels above 0.7746 V, the voltage of 1 mW in 600 ohms.

    Returns
    -------
    VoltageLevel
        Level represented in decibel-unloaded.

    Notes
    -----
    0 dBu is the square root of 0.6 V, which is -2.2185 dBV.
    The offset to the decibel-volt is irrational and is held to 100 decimal places.

    Examples
    --------
    A mixing console is aligned so that +4 dBu is its nominal level, a gain of 4 dB
    over the reference.
    Its headroom to a clipping level of +24 dBu is 20 dB:

    >>> nominal = DecibelUnloaded(4)
    >>> clipping = DecibelUnloaded(24)
    >>> clipping - nominal
    20 dB

    The reference is the voltage of a milliwatt in 600 ohms, the load of a telephone
    line, so 0 dBu is 0 dBm in that load:

    >>> from kuchka import Decibel
    >>> from kuchka import DecibelMilliwatt
    >>> from kuchka import Ohm
    >>> level = DecibelUnloaded(0).to_power_level(into=Ohm(600))
    >>> level.is_close(DecibelMilliwatt(0), tolerance=Decibel(1e-20))
    True

    """
    return VoltageLevel(
        to_exact(value) * DECIBEL_UNLOADED.scale + DECIBEL_UNLOADED.offset,
        DECIBEL_UNLOADED,
    )


VOLTAGE_LEVEL_UNITS: Mapping[str, Callable[[Numeric], VoltageLevel]] = unit_table(
    "VOLTAGE_LEVEL_UNITS",
    {
        DECIBEL_VOLT: DecibelVolt,
        DECIBEL_MILLIVOLT: DecibelMillivolt,
        DECIBEL_MICROVOLT: DecibelMicrovolt,
        DECIBEL_UNLOADED: DecibelUnloaded,
    },
)

__all__ = [
    "DECIBEL_MICROVOLT",
    "DECIBEL_MILLIVOLT",
    "DECIBEL_UNLOADED",
    "DECIBEL_VOLT",
    "VOLTAGE_LEVEL_UNITS",
    "DecibelMicrovolt",
    "DecibelMillivolt",
    "DecibelUnloaded",
    "DecibelVolt",
]
