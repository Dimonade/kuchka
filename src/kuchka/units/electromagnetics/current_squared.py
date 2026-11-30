"""Current squared constructors: square amperes, from picoamperes to megaamperes.

`CurrentSquared` is a current times a current, the square the Joule heating of a
conductor is written with.
The square ampere (`A²`) is the canonical unit, and the other constructors are the
exact squares of the current units: a milliampere squared is 10⁻⁶ A².

>>> from kuchka import SquareAmpere
>>> from kuchka import SquareKiloampere
>>> circuit = SquareAmpere(100)
>>> fault = SquareKiloampere(625)

The unit follows the size of the current:

* pA² and nA² for leakage and detector currents;
* µA² and mA² for bias currents and signal loops;
* A² for circuits, and as the unit of SI calculations;
* kA² and MA² for faults, busbars, and plasmas.

Examples
--------
The power a current dissipates in a resistance is its square times the resistance,
and the groupings of `I * I * R` agree:

>>> from kuchka import Ampere
>>> from kuchka import Ohm
>>> current = Ampere(10)
>>> current * current * Ohm(2)
200 W
>>> Ohm(2) * current * current
200 W
>>> current ** 2 * Ohm(2)
200 W

The power of a load follows from its voltage, its current, or its resistance, and the
three ways of writing it agree:

>>> from kuchka import Volt
>>> voltage = Volt(100)
>>> resistance = Ohm(25)
>>> load = voltage / resistance
>>> voltage * load
400 W
>>> voltage ** 2 / resistance
400 W
>>> load ** 2 * resistance
400 W

The power over the resistance is the square of the current, and the power over that
square is the resistance:

>>> from kuchka import Watt
>>> Watt(400) / resistance
16 A²
>>> Watt(400) / SquareAmpere(16)
25 Ω

With the conductance of the load, a square of the current over it is the power:

>>> from kuchka import Siemens
>>> SquareAmpere(16) / Siemens(0.04)
400 W

A current and its square are different quantities, so the two refuse to add:

>>> Ampere(1) + SquareAmpere(1)  # doctest: +ELLIPSIS
Traceback (most recent call last):
...
kuchka.errors.IncompatibleDimensionError: ...

Notes
-----
A current that is a root mean square gives the mean square of a signal when squared,
and its square times a resistance is the average power of a steady load.
A square ampere times a time is the let-through energy of a fault, which has no kind,
so `CurrentSquared * Time` is refused.
`CURRENT_SQUARED_UNITS` maps symbols such as ``"A²"``, ``"mA^2"``, and ``"kA**2"`` to
their constructors, for boundary code that reads a unit as a string.

See Also
--------
~kuchka.quantities.Current
    The current a current squared is the square of.
~kuchka.quantities.Resistance
    A current squared times a resistance is a power.
~kuchka.quantities.VoltageSquared
    The voltage side of the same power: a voltage squared over a resistance.

"""

from __future__ import annotations

from typing import TYPE_CHECKING

from kuchka.dimensions import CURRENT_SQUARED
from kuchka.internal import symbols
from kuchka.internal.spelling import powered
from kuchka.internal.unit_table import unit_table
from kuchka.numeric import Numeric
from kuchka.numeric import to_exact
from kuchka.quantities import CurrentSquared
from kuchka.quantities import UnitDef
from kuchka.units.current import AMPERE
from kuchka.units.current import KILOAMPERE
from kuchka.units.current import MEGAAMPERE
from kuchka.units.current import MICROAMPERE
from kuchka.units.current import MILLIAMPERE
from kuchka.units.current import NANOAMPERE
from kuchka.units.current import PICOAMPERE

if TYPE_CHECKING:
    from collections.abc import Callable
    from collections.abc import Mapping

_TWO = symbols.SUPERSCRIPT_TWO

SQUARE_PICOAMPERE = UnitDef(
    "picoampere_squared",
    f"pA{_TWO}",
    PICOAMPERE.scale**2,
    CURRENT_SQUARED,
    aliases=powered("pA", 2),
    words=("square picoampere", "picoampere squared", "picoamperes squared"),
)
SQUARE_NANOAMPERE = UnitDef(
    "nanoampere_squared",
    f"nA{_TWO}",
    NANOAMPERE.scale**2,
    CURRENT_SQUARED,
    aliases=powered("nA", 2),
    words=("square nanoampere", "nanoampere squared", "nanoamperes squared"),
)
SQUARE_MICROAMPERE = UnitDef(
    "microampere_squared",
    f"µA{_TWO}",
    MICROAMPERE.scale**2,
    CURRENT_SQUARED,
    aliases=(*powered("uA", 2), *powered(f"{symbols.SMALL_MICRO}A", 2)),
    words=("square microampere", "microampere squared", "microamperes squared"),
)
SQUARE_MILLIAMPERE = UnitDef(
    "milliampere_squared",
    f"mA{_TWO}",
    MILLIAMPERE.scale**2,
    CURRENT_SQUARED,
    aliases=powered("mA", 2),
    words=("square milliampere", "milliampere squared", "milliamperes squared"),
)
SQUARE_AMPERE = UnitDef(
    "ampere_squared",
    f"A{_TWO}",
    AMPERE.scale**2,
    CURRENT_SQUARED,
    aliases=powered("A", 2),
    words=("square ampere", "ampere squared", "amperes squared"),
)
SQUARE_KILOAMPERE = UnitDef(
    "kiloampere_squared",
    f"kA{_TWO}",
    KILOAMPERE.scale**2,
    CURRENT_SQUARED,
    aliases=powered("kA", 2),
    words=("square kiloampere", "kiloampere squared", "kiloamperes squared"),
)
SQUARE_MEGAAMPERE = UnitDef(
    "megaampere_squared",
    f"MA{_TWO}",
    MEGAAMPERE.scale**2,
    CURRENT_SQUARED,
    aliases=powered("MA", 2),
    words=("square megaampere", "megaampere squared", "megaamperes squared"),
)

CurrentSquared._canonical_unit = SQUARE_AMPERE  # noqa: SLF001 -- this module owns CurrentSquared's canonical unit


def SquarePicoampere(value: Numeric) -> CurrentSquared:
    """Construct a CurrentSquared from a magnitude in pA².

    Parameters
    ----------
    value : Numeric
        Current squared in pA².

    Returns
    -------
    CurrentSquared
        CurrentSquared in pA².

    Examples
    --------
    A picoammeter reads a leakage of 4 pA, a mean square of 16 pA²:

    >>> from kuchka import Picoampere
    >>> Picoampere(4) ** 2 == SquarePicoampere(16)
    True

    In square nanoamperes, the same square is a millionth of the number:

    >>> from kuchka.units import SQUARE_NANOAMPERE
    >>> SquarePicoampere(16).to(SQUARE_NANOAMPERE)
    0.000016 nA²

    """
    return CurrentSquared(to_exact(value) * SQUARE_PICOAMPERE.scale, SQUARE_PICOAMPERE)


def SquareNanoampere(value: Numeric) -> CurrentSquared:
    """Construct a CurrentSquared from a magnitude in nA².

    Parameters
    ----------
    value : Numeric
        Current squared in nA².

    Returns
    -------
    CurrentSquared
        CurrentSquared in nA².

    Examples
    --------
    A photodiode with a dark current of 3 nA has a mean square of 9 nA²:

    >>> from kuchka import Nanoampere
    >>> dark = Nanoampere(3) ** 2
    >>> dark == SquareNanoampere(9)
    True

    In square microamperes, the same square is:

    >>> from kuchka.units import SQUARE_MICROAMPERE
    >>> dark.to(SQUARE_MICROAMPERE)
    0.000009 µA²

    """
    return CurrentSquared(to_exact(value) * SQUARE_NANOAMPERE.scale, SQUARE_NANOAMPERE)


def SquareMicroampere(value: Numeric) -> CurrentSquared:
    """Construct a CurrentSquared from a magnitude in µA².

    Parameters
    ----------
    value : Numeric
        Current squared in µA².

    Returns
    -------
    CurrentSquared
        CurrentSquared in µA².

    Examples
    --------
    A bias current of 50 µA has a square of 2500 µA²:

    >>> from kuchka import Microampere
    >>> bias = Microampere(50) ** 2
    >>> bias == SquareMicroampere(2500)
    True

    Through a resistor of 1 kΩ, it dissipates the square times the resistance:

    >>> from kuchka import Kiloohm
    >>> from kuchka.units import MICROWATT
    >>> (bias * Kiloohm(1)).to(MICROWATT)
    2.5 µW

    """
    return CurrentSquared(
        to_exact(value) * SQUARE_MICROAMPERE.scale, SQUARE_MICROAMPERE
    )


def SquareMilliampere(value: Numeric) -> CurrentSquared:
    """Construct a CurrentSquared from a magnitude in mA².

    Parameters
    ----------
    value : Numeric
        Current squared in mA².

    Returns
    -------
    CurrentSquared
        CurrentSquared in mA².

    Examples
    --------
    A current loop of 4 to 20 mA carries 20 mA at full scale, a square of 400 mA²:

    >>> loop = SquareMilliampere(400)
    >>> loop
    400 mA²

    Through the sense resistor of 250 Ω, it dissipates the square times the resistance:

    >>> from kuchka import Ohm
    >>> loop * Ohm(250)
    0.1 W

    """
    return CurrentSquared(
        to_exact(value) * SQUARE_MILLIAMPERE.scale, SQUARE_MILLIAMPERE
    )


def SquareAmpere(value: Numeric) -> CurrentSquared:
    """Construct a CurrentSquared from a magnitude in A².

    Parameters
    ----------
    value : Numeric
        Current squared in A².

    Returns
    -------
    CurrentSquared
        CurrentSquared in A².

    Examples
    --------
    A circuit of 10 A has a square of 100 A²:

    >>> circuit = SquareAmpere(100)
    >>> circuit
    100 A²

    The square of the current is the same quantity:

    >>> from kuchka import Ampere
    >>> Ampere(10) ** 2 == circuit
    True

    A heating element of 2 Ω in that circuit dissipates the square times the
    resistance:

    >>> from kuchka import Ohm
    >>> circuit * Ohm(2)
    200 W

    A square ampere is a millionth of a square kiloampere:

    >>> from kuchka.units import SQUARE_KILOAMPERE
    >>> circuit.to(SQUARE_KILOAMPERE)
    0.0001 kA²

    """
    return CurrentSquared(to_exact(value) * SQUARE_AMPERE.scale, SQUARE_AMPERE)


def SquareKiloampere(value: Numeric) -> CurrentSquared:
    """Construct a CurrentSquared from a magnitude in kA².

    Parameters
    ----------
    value : Numeric
        Current squared in kA².

    Returns
    -------
    CurrentSquared
        CurrentSquared in kA².

    Examples
    --------
    A fault level of 25 kA has a square of 625 kA²:

    >>> from kuchka import Kiloampere
    >>> fault = Kiloampere(25) ** 2
    >>> fault == SquareKiloampere(625)
    True

    In a busbar of 50 µΩ, the fault dissipates the square times the resistance:

    >>> from kuchka import Microohm
    >>> fault * Microohm(50)
    31250 W

    """
    return CurrentSquared(to_exact(value) * SQUARE_KILOAMPERE.scale, SQUARE_KILOAMPERE)


def SquareMegaampere(value: Numeric) -> CurrentSquared:
    """Construct a CurrentSquared from a magnitude in MA².

    Parameters
    ----------
    value : Numeric
        Current squared in MA².

    Returns
    -------
    CurrentSquared
        CurrentSquared in MA².

    Examples
    --------
    The plasma current of ITER is designed for 15 MA, a square of 225 MA²:

    >>> from kuchka import Megaampere
    >>> plasma = Megaampere(15) ** 2
    >>> plasma == SquareMegaampere(225)
    True

    In square kiloamperes, the same square is a million times the number:

    >>> from kuchka.units import SQUARE_KILOAMPERE
    >>> plasma.to(SQUARE_KILOAMPERE)
    225000000 kA²

    """
    return CurrentSquared(to_exact(value) * SQUARE_MEGAAMPERE.scale, SQUARE_MEGAAMPERE)


CURRENT_SQUARED_UNITS: Mapping[str, Callable[[Numeric], CurrentSquared]] = unit_table(
    "CURRENT_SQUARED_UNITS",
    {
        SQUARE_PICOAMPERE: SquarePicoampere,
        SQUARE_NANOAMPERE: SquareNanoampere,
        SQUARE_MICROAMPERE: SquareMicroampere,
        SQUARE_MILLIAMPERE: SquareMilliampere,
        SQUARE_AMPERE: SquareAmpere,
        SQUARE_KILOAMPERE: SquareKiloampere,
        SQUARE_MEGAAMPERE: SquareMegaampere,
    },
)

__all__ = [
    "CURRENT_SQUARED_UNITS",
    "SQUARE_AMPERE",
    "SQUARE_KILOAMPERE",
    "SQUARE_MEGAAMPERE",
    "SQUARE_MICROAMPERE",
    "SQUARE_MILLIAMPERE",
    "SQUARE_NANOAMPERE",
    "SQUARE_PICOAMPERE",
    "SquareAmpere",
    "SquareKiloampere",
    "SquareMegaampere",
    "SquareMicroampere",
    "SquareMilliampere",
    "SquareNanoampere",
    "SquarePicoampere",
]
