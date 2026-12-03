"""Voltage squared constructors: square volts, from nanovolts to megavolts squared.

`VoltageSquared` is a voltage times a voltage, the square the formulas of an electric
circuit are written with.
The square volt (`V²`) is the canonical unit, and the other constructors are the exact
squares of the voltage units: a millivolt squared is 10⁻⁶ V².

>>> from kuchka import SquareKilovolt
>>> from kuchka import SquareMicrovolt
>>> bus = SquareKilovolt(121)
>>> alpha_rhythm = SquareMicrovolt(400)

The unit follows the size of the signal:

* nV² and µV² for noise and for the power of biosignals;
* mV² for sensor signals and small circuits;
* V² for circuits, and as the unit of SI calculations;
* kV² and MV² for power systems and high-voltage test equipment.

Examples
--------
The power a voltage dissipates in a resistance is its square over the resistance, and
the three groupings of `V * V / R` agree:

>>> from kuchka import Ohm
>>> from kuchka import Volt
>>> mains = Volt(230)
>>> mains * mains / Ohm(52.9)
1000 W
>>> mains ** 2 / Ohm(52.9)
1000 W
>>> mains * (mains / Ohm(52.9))
1000 W

The energy stored in a capacitor is half its capacitance times the voltage squared, in
any order:

>>> from kuchka import Microfarad
>>> 0.5 * Microfarad(100) * Volt(400) * Volt(400)
8 J
>>> Volt(400) * Volt(400) * Microfarad(100) * 0.5
8 J

The impedance behind a bus of 11 kV with a short-circuit power of 250 MW is the square
of the voltage over the power:

>>> from kuchka import Kilovolt
>>> from kuchka import Megawatt
>>> Kilovolt(11) ** 2 / Megawatt(250)
0.484 Ω

The mean square of a signal is exact where its root is not.
A sine wave of 2 V peak-to-peak has a mean square of half the square of its 1 V peak,
and its effective (RMS) voltage is the root of that:

>>> from kuchka import Ratio
>>> peak = Volt(1)
>>> mean_square = peak * peak * Ratio(0.5)
>>> mean_square
0.5 V²
>>> f"{mean_square.sqrt():.4f}"
'0.7071 V'

The root of a perfect square is exact:

>>> (Volt(3) ** 2).sqrt() == Volt(3)
True

A voltage and its square are different quantities, so the two refuse to add:

>>> Volt(1) + SquareKilovolt(1)  # doctest: +ELLIPSIS
Traceback (most recent call last):
...
kuchka.errors.IncompatibleDimensionError: ...

Notes
-----
A voltage that is a root mean square gives the mean square of a signal when squared,
and its square over a resistance is the average power of a steady load.
`VoltageSquared.sqrt()` returns the voltage; a root that is irrational is evaluated in
`Decimal` at the active context precision.
`VOLTAGE_SQUARED_UNITS` maps symbols such as ``"V²"``, ``"mV^2"``, and ``"kV**2"`` to
their constructors, for boundary code that reads a unit as a string.

See Also
--------
~kuchka.quantities.Voltage
    The voltage a voltage squared is the square of.
~kuchka.quantities.Resistance
    A voltage squared over a resistance is a power.
~kuchka.quantities.Capacitance
    A capacitance times a voltage squared is an energy.
~kuchka.quantities.ElectricFieldStrengthSquared
    A voltage squared over an area is a field strength squared.
~kuchka.quantities.CurrentSquared
    The current side of the same power: a current squared times a resistance.

"""

from __future__ import annotations

from typing import TYPE_CHECKING

from kuchka.dimensions import VOLTAGE_SQUARED
from kuchka.internal import symbols
from kuchka.internal.spelling import powered
from kuchka.internal.unit_table import unit_table
from kuchka.numeric import Numeric
from kuchka.numeric import to_exact
from kuchka.quantities import UnitDef
from kuchka.quantities import VoltageSquared
from kuchka.units.electromagnetics.voltage import KILOVOLT
from kuchka.units.electromagnetics.voltage import MEGAVOLT
from kuchka.units.electromagnetics.voltage import MICROVOLT
from kuchka.units.electromagnetics.voltage import MILLIVOLT
from kuchka.units.electromagnetics.voltage import NANOVOLT
from kuchka.units.electromagnetics.voltage import VOLT

if TYPE_CHECKING:
    from collections.abc import Callable
    from collections.abc import Mapping

_TWO = symbols.SUPERSCRIPT_TWO

SQUARE_NANOVOLT = UnitDef(
    "nanovolt_squared",
    f"nV{_TWO}",
    NANOVOLT.scale**2,
    VOLTAGE_SQUARED,
    aliases=powered("nV", 2),
    words=("square nanovolt", "nanovolt squared", "nanovolts squared"),
)
SQUARE_MICROVOLT = UnitDef(
    "microvolt_squared",
    f"µV{_TWO}",
    MICROVOLT.scale**2,
    VOLTAGE_SQUARED,
    aliases=(*powered("uV", 2), *powered(f"{symbols.SMALL_MICRO}V", 2)),
    words=("square microvolt", "microvolt squared", "microvolts squared"),
)
SQUARE_MILLIVOLT = UnitDef(
    "millivolt_squared",
    f"mV{_TWO}",
    MILLIVOLT.scale**2,
    VOLTAGE_SQUARED,
    aliases=powered("mV", 2),
    words=("square millivolt", "millivolt squared", "millivolts squared"),
)
SQUARE_VOLT = UnitDef(
    "volt_squared",
    f"V{_TWO}",
    VOLT.scale**2,
    VOLTAGE_SQUARED,
    aliases=powered("V", 2),
    words=("square volt", "volt squared", "volts squared"),
)
SQUARE_KILOVOLT = UnitDef(
    "kilovolt_squared",
    f"kV{_TWO}",
    KILOVOLT.scale**2,
    VOLTAGE_SQUARED,
    aliases=powered("kV", 2),
    words=("square kilovolt", "kilovolt squared", "kilovolts squared"),
)
SQUARE_MEGAVOLT = UnitDef(
    "megavolt_squared",
    f"MV{_TWO}",
    MEGAVOLT.scale**2,
    VOLTAGE_SQUARED,
    aliases=powered("MV", 2),
    words=("square megavolt", "megavolt squared", "megavolts squared"),
)

VoltageSquared._canonical_unit = SQUARE_VOLT  # noqa: SLF001 -- this module owns VoltageSquared's canonical unit


def SquareNanovolt(value: Numeric) -> VoltageSquared:
    """Construct a VoltageSquared from a magnitude in nV².

    Parameters
    ----------
    value : Numeric
        Voltage squared in nV².

    Returns
    -------
    VoltageSquared
        VoltageSquared in nV².

    Examples
    --------
    A low-noise preamplifier with 3 nV of noise has a mean square of 9 nV²:

    >>> from kuchka import Nanovolt
    >>> Nanovolt(3) ** 2 == SquareNanovolt(9)
    True

    In square microvolts, the same noise is a millionth of the number:

    >>> from kuchka.units import SQUARE_MICROVOLT
    >>> SquareNanovolt(9).to(SQUARE_MICROVOLT)
    0.000009 µV²

    """
    return VoltageSquared(to_exact(value) * SQUARE_NANOVOLT.scale, SQUARE_NANOVOLT)


def SquareMicrovolt(value: Numeric) -> VoltageSquared:
    """Construct a VoltageSquared from a magnitude in µV².

    Parameters
    ----------
    value : Numeric
        Voltage squared in µV².

    Returns
    -------
    VoltageSquared
        VoltageSquared in µV².

    Examples
    --------
    An alpha rhythm of 20 µV in an EEG has a power of 400 µV²:

    >>> from kuchka import Microvolt
    >>> alpha = Microvolt(20) ** 2
    >>> alpha == SquareMicrovolt(400)
    True

    In square millivolts, the same power is:

    >>> from kuchka.units import SQUARE_MILLIVOLT
    >>> alpha.to(SQUARE_MILLIVOLT)
    0.0004 mV²

    """
    return VoltageSquared(to_exact(value) * SQUARE_MICROVOLT.scale, SQUARE_MICROVOLT)


def SquareMillivolt(value: Numeric) -> VoltageSquared:
    """Construct a VoltageSquared from a magnitude in mV².

    Parameters
    ----------
    value : Numeric
        Voltage squared in mV².

    Returns
    -------
    VoltageSquared
        VoltageSquared in mV².

    Examples
    --------
    A sensor signal of 2 mV rms has a mean square of 4 mV²:

    >>> signal = SquareMillivolt(4)
    >>> signal
    4 mV²

    Into a load of 50 Ω, a mean square over the resistance is the power it delivers:

    >>> from kuchka import Ohm
    >>> from kuchka.units import NANOWATT
    >>> (signal / Ohm(50)).to(NANOWATT)
    80 nW

    """
    return VoltageSquared(to_exact(value) * SQUARE_MILLIVOLT.scale, SQUARE_MILLIVOLT)


def SquareVolt(value: Numeric) -> VoltageSquared:
    """Construct a VoltageSquared from a magnitude in V².

    Parameters
    ----------
    value : Numeric
        Voltage squared in V².

    Returns
    -------
    VoltageSquared
        VoltageSquared in V².

    Examples
    --------
    The mains of 230 V has a square of 52 900 V²:

    >>> mains = SquareVolt(52_900)
    >>> mains
    52900 V²

    The power it dissipates in a resistance is that over the resistance, and the square
    of the voltage is the same quantity:

    >>> from kuchka import Ohm
    >>> from kuchka import Volt
    >>> Volt(230) ** 2 == mains
    True
    >>> mains / Ohm(52.9)
    1000 W

    The energy of a capacitor is half its capacitance times the voltage squared:

    >>> from kuchka import Microfarad
    >>> 0.5 * Microfarad(100) * SquareVolt(160_000)
    8 J

    A square volt is a millionth of a square kilovolt:

    >>> from kuchka.units import SQUARE_KILOVOLT
    >>> SquareVolt(1).to(SQUARE_KILOVOLT)
    0.000001 kV²

    """
    return VoltageSquared(to_exact(value) * SQUARE_VOLT.scale, SQUARE_VOLT)


def SquareKilovolt(value: Numeric) -> VoltageSquared:
    """Construct a VoltageSquared from a magnitude in kV².

    Parameters
    ----------
    value : Numeric
        Voltage squared in kV².

    Returns
    -------
    VoltageSquared
        VoltageSquared in kV².

    Examples
    --------
    A distribution bus of 11 kV has a square of 121 kV²:

    >>> from kuchka import Kilovolt
    >>> bus = Kilovolt(11) ** 2
    >>> bus == SquareKilovolt(121)
    True

    The impedance a short-circuit power of 250 MW leaves behind a bus is its square over
    that power, and a square kilovolt over a megawatt is an ohm:

    >>> from kuchka import Megawatt
    >>> bus / Megawatt(250)
    0.484 Ω

    """
    return VoltageSquared(to_exact(value) * SQUARE_KILOVOLT.scale, SQUARE_KILOVOLT)


def SquareMegavolt(value: Numeric) -> VoltageSquared:
    """Construct a VoltageSquared from a magnitude in MV².

    Parameters
    ----------
    value : Numeric
        Voltage squared in MV².

    Returns
    -------
    VoltageSquared
        VoltageSquared in MV².

    Examples
    --------
    An impulse generator charged to 1 MV, with a capacitance of 5 nF, stores half the
    capacitance times the voltage squared:

    >>> from kuchka import Nanofarad
    >>> generator = SquareMegavolt(1)
    >>> 0.5 * Nanofarad(5) * generator
    2500 J

    A square megavolt is a million square kilovolts:

    >>> from kuchka.units import SQUARE_KILOVOLT
    >>> generator.to(SQUARE_KILOVOLT)
    1000000 kV²

    """
    return VoltageSquared(to_exact(value) * SQUARE_MEGAVOLT.scale, SQUARE_MEGAVOLT)


VOLTAGE_SQUARED_UNITS: Mapping[str, Callable[[Numeric], VoltageSquared]] = unit_table(
    "VOLTAGE_SQUARED_UNITS",
    {
        SQUARE_NANOVOLT: SquareNanovolt,
        SQUARE_MICROVOLT: SquareMicrovolt,
        SQUARE_MILLIVOLT: SquareMillivolt,
        SQUARE_VOLT: SquareVolt,
        SQUARE_KILOVOLT: SquareKilovolt,
        SQUARE_MEGAVOLT: SquareMegavolt,
    },
)

__all__ = [
    "SQUARE_KILOVOLT",
    "SQUARE_MEGAVOLT",
    "SQUARE_MICROVOLT",
    "SQUARE_MILLIVOLT",
    "SQUARE_NANOVOLT",
    "SQUARE_VOLT",
    "VOLTAGE_SQUARED_UNITS",
    "SquareKilovolt",
    "SquareMegavolt",
    "SquareMicrovolt",
    "SquareMillivolt",
    "SquareNanovolt",
    "SquareVolt",
]
