"""Electric field strength squared constructors: square volts per square metre and more.

`ElectricFieldStrengthSquared` is an electric field strength times itself, the square
the formulas of an electric field are written with.
The square volt per square metre (`V²/m²`) is the canonical unit, and the other
constructors are the exact squares of the field strength units: a kilovolt per
centimetre squared is 10¹⁰ V²/m².

>>> from kuchka import SquareKilovoltPerSquareCentimetre
>>> from kuchka import SquareVoltPerSquareMetre
>>> radio_field = SquareVoltPerSquareMetre(10_000)
>>> air_breakdown = SquareKilovoltPerSquareCentimetre(900)

The unit follows the field it is the square of:

* µV²/m² and mV²/m² for radio signals and emission limits;
* V²/m², V²/cm², and V²/mm² for waves, gels, and ceramics;
* kV²/m² for the fields of power lines;
* kV²/cm², kV²/mm², and MV²/m² for insulation and breakdown.

Examples
--------
The energy density of an electric field is half the permittivity times the square of
the field, and it is the same in every grouping of the factors.
Air breaks down in a field of 3 MV/m:

>>> from kuchka import MegavoltPerMetre
>>> from kuchka import PicofaradPerMetre
>>> vacuum = PicofaradPerMetre(8.854)
>>> breakdown = MegavoltPerMetre(3)
>>> 0.5 * vacuum * breakdown * breakdown
39.843 J/m³
>>> breakdown * breakdown * vacuum * 0.5
39.843 J/m³
>>> vacuum * breakdown ** 2 * 0.5
39.843 J/m³

The intensity of a plane wave is half the product of the speed of light, the
permittivity, and the square of the amplitude.
A wave with an amplitude of 1 kV/m, near that of sunlight above the atmosphere,
carries:

>>> from kuchka import KilovoltPerMetre
>>> from kuchka import MetrePerSecond
>>> admittance = vacuum * MetrePerSecond(299_792_458)
>>> f"{0.5 * admittance * KilovoltPerMetre(1) ** 2:.0f}"
'1327 W/m²'

A voltage over a length is a field, and a square voltage over an area is its square:

>>> from kuchka import Metre
>>> from kuchka import SquareKilovolt
>>> from kuchka import SquareMetre
>>> SquareKilovolt(25) / SquareMetre(1)
25000000 V²/m²

A field and its square are different quantities, so the two refuse to add:

>>> KilovoltPerMetre(1) + SquareVoltPerSquareMetre(1)  # doctest: +ELLIPSIS
Traceback (most recent call last):
...
kuchka.errors.IncompatibleDimensionError: ...

Notes
-----
A field strength is the amplitude of an oscillating field, and the energy density and
the intensity above are those of its peak, where a root-mean-square amplitude gives
the mean values with the factor of one half left out.
`ELECTRIC_FIELD_STRENGTH_SQUARED_UNITS` maps symbols such as ``"V²/m²"`` and
``"(kV/cm)^2"`` to their constructors, for boundary code that reads a unit as a string.

See Also
--------
~kuchka.quantities.ElectricFieldStrength
    The field strength a square is the square of.
~kuchka.quantities.Permittivity
    A permittivity times a field strength squared is an energy density.
~kuchka.quantities.VoltageSquared
    A field strength squared times an area is a voltage squared.

"""

from __future__ import annotations

from typing import TYPE_CHECKING

from kuchka.dimensions import ELECTRIC_FIELD_STRENGTH_SQUARED
from kuchka.internal import symbols
from kuchka.internal.unit_table import unit_table
from kuchka.numeric import Numeric
from kuchka.numeric import to_exact
from kuchka.quantities import ElectricFieldStrengthSquared
from kuchka.quantities import UnitDef
from kuchka.units.electromagnetics.electric_field_strength import (
    KILOVOLT_PER_CENTIMETRE,
)
from kuchka.units.electromagnetics.electric_field_strength import KILOVOLT_PER_METRE
from kuchka.units.electromagnetics.electric_field_strength import (
    KILOVOLT_PER_MILLIMETRE,
)
from kuchka.units.electromagnetics.electric_field_strength import MEGAVOLT_PER_METRE
from kuchka.units.electromagnetics.electric_field_strength import MICROVOLT_PER_METRE
from kuchka.units.electromagnetics.electric_field_strength import MILLIVOLT_PER_METRE
from kuchka.units.electromagnetics.electric_field_strength import VOLT_PER_CENTIMETRE
from kuchka.units.electromagnetics.electric_field_strength import VOLT_PER_METRE
from kuchka.units.electromagnetics.electric_field_strength import VOLT_PER_MILLIMETRE

if TYPE_CHECKING:
    from collections.abc import Callable
    from collections.abc import Mapping

_TWO = symbols.SUPERSCRIPT_TWO


def _powered_ratio(volts: str, length: str) -> tuple[str, ...]:
    """Return the ASCII ways to write a squared field: `V^2/m^2` and `(V/m)^2`."""
    return (
        *(f"{volts}{a}/{length}{a}" for a in ("^2", "**2")),
        *(f"({volts}/{length}){a}" for a in ("^2", "**2")),
    )


SQUARE_MICROVOLT_PER_SQUARE_METRE = UnitDef(
    "square_microvolt_per_square_metre",
    f"µV{_TWO}/m{_TWO}",
    MICROVOLT_PER_METRE.scale**2,
    ELECTRIC_FIELD_STRENGTH_SQUARED,
    aliases=(
        *_powered_ratio("uV", "m"),
        *_powered_ratio(f"{symbols.SMALL_MICRO}V", "m"),
    ),
    words=(
        "square microvolt per square metre",
        "square microvolts per square metre",
        "square microvolt per square meter",
        "square microvolts per square meter",
    ),
)
SQUARE_MILLIVOLT_PER_SQUARE_METRE = UnitDef(
    "square_millivolt_per_square_metre",
    f"mV{_TWO}/m{_TWO}",
    MILLIVOLT_PER_METRE.scale**2,
    ELECTRIC_FIELD_STRENGTH_SQUARED,
    aliases=(*_powered_ratio("mV", "m"),),
    words=(
        "square millivolt per square metre",
        "square millivolts per square metre",
        "square millivolt per square meter",
        "square millivolts per square meter",
    ),
)
SQUARE_VOLT_PER_SQUARE_METRE = UnitDef(
    "square_volt_per_square_metre",
    f"V{_TWO}/m{_TWO}",
    VOLT_PER_METRE.scale**2,
    ELECTRIC_FIELD_STRENGTH_SQUARED,
    aliases=(*_powered_ratio("V", "m"),),
    words=(
        "square volt per square metre",
        "square volts per square metre",
        "square volt per square meter",
        "square volts per square meter",
    ),
)
SQUARE_VOLT_PER_SQUARE_CENTIMETRE = UnitDef(
    "square_volt_per_square_centimetre",
    f"V{_TWO}/cm{_TWO}",
    VOLT_PER_CENTIMETRE.scale**2,
    ELECTRIC_FIELD_STRENGTH_SQUARED,
    aliases=(*_powered_ratio("V", "cm"),),
    words=(
        "square volt per square centimetre",
        "square volts per square centimetre",
        "square volt per square centimeter",
        "square volts per square centimeter",
    ),
)
SQUARE_VOLT_PER_SQUARE_MILLIMETRE = UnitDef(
    "square_volt_per_square_millimetre",
    f"V{_TWO}/mm{_TWO}",
    VOLT_PER_MILLIMETRE.scale**2,
    ELECTRIC_FIELD_STRENGTH_SQUARED,
    aliases=(*_powered_ratio("V", "mm"),),
    words=(
        "square volt per square millimetre",
        "square volts per square millimetre",
        "square volt per square millimeter",
        "square volts per square millimeter",
    ),
)
SQUARE_KILOVOLT_PER_SQUARE_METRE = UnitDef(
    "square_kilovolt_per_square_metre",
    f"kV{_TWO}/m{_TWO}",
    KILOVOLT_PER_METRE.scale**2,
    ELECTRIC_FIELD_STRENGTH_SQUARED,
    aliases=(*_powered_ratio("kV", "m"),),
    words=(
        "square kilovolt per square metre",
        "square kilovolts per square metre",
        "square kilovolt per square meter",
        "square kilovolts per square meter",
    ),
)
SQUARE_KILOVOLT_PER_SQUARE_CENTIMETRE = UnitDef(
    "square_kilovolt_per_square_centimetre",
    f"kV{_TWO}/cm{_TWO}",
    KILOVOLT_PER_CENTIMETRE.scale**2,
    ELECTRIC_FIELD_STRENGTH_SQUARED,
    aliases=(*_powered_ratio("kV", "cm"),),
    words=(
        "square kilovolt per square centimetre",
        "square kilovolts per square centimetre",
        "square kilovolt per square centimeter",
        "square kilovolts per square centimeter",
    ),
)
SQUARE_KILOVOLT_PER_SQUARE_MILLIMETRE = UnitDef(
    "square_kilovolt_per_square_millimetre",
    f"kV{_TWO}/mm{_TWO}",
    KILOVOLT_PER_MILLIMETRE.scale**2,
    ELECTRIC_FIELD_STRENGTH_SQUARED,
    aliases=(*_powered_ratio("kV", "mm"),),
    words=(
        "square kilovolt per square millimetre",
        "square kilovolts per square millimetre",
        "square kilovolt per square millimeter",
        "square kilovolts per square millimeter",
    ),
)
SQUARE_MEGAVOLT_PER_SQUARE_METRE = UnitDef(
    "square_megavolt_per_square_metre",
    f"MV{_TWO}/m{_TWO}",
    MEGAVOLT_PER_METRE.scale**2,
    ELECTRIC_FIELD_STRENGTH_SQUARED,
    aliases=(*_powered_ratio("MV", "m"),),
    words=(
        "square megavolt per square metre",
        "square megavolts per square metre",
        "square megavolt per square meter",
        "square megavolts per square meter",
    ),
)

ElectricFieldStrengthSquared._canonical_unit = SQUARE_VOLT_PER_SQUARE_METRE  # noqa: SLF001 -- this module owns ElectricFieldStrengthSquared's canonical unit


def SquareMicrovoltPerSquareMetre(value: Numeric) -> ElectricFieldStrengthSquared:
    """Construct an ElectricFieldStrengthSquared from a magnitude in µV²/m².

    Parameters
    ----------
    value : Numeric
        Field strength squared in µV²/m².

    Returns
    -------
    ElectricFieldStrengthSquared
        ElectricFieldStrengthSquared in µV²/m².

    Examples
    --------
    A radiated-emission limit of 100 µV/m has a square of 10 000 µV²/m²:

    >>> from kuchka import MicrovoltPerMetre
    >>> limit = MicrovoltPerMetre(100) ** 2
    >>> limit == SquareMicrovoltPerSquareMetre(10_000)
    True

    In square millivolts per square metre, the same square is:

    >>> from kuchka.units import SQUARE_MILLIVOLT_PER_SQUARE_METRE
    >>> limit.to(SQUARE_MILLIVOLT_PER_SQUARE_METRE)
    0.01 mV²/m²

    """
    return ElectricFieldStrengthSquared(
        to_exact(value) * SQUARE_MICROVOLT_PER_SQUARE_METRE.scale,
        SQUARE_MICROVOLT_PER_SQUARE_METRE,
    )


def SquareMillivoltPerSquareMetre(value: Numeric) -> ElectricFieldStrengthSquared:
    """Construct an ElectricFieldStrengthSquared from a magnitude in mV²/m².

    Parameters
    ----------
    value : Numeric
        Field strength squared in mV²/m².

    Returns
    -------
    ElectricFieldStrengthSquared
        ElectricFieldStrengthSquared in mV²/m².

    Examples
    --------
    A broadcast signal of 20 mV/m has a square of 400 mV²/m²:

    >>> from kuchka import MillivoltPerMetre
    >>> signal = MillivoltPerMetre(20) ** 2
    >>> signal == SquareMillivoltPerSquareMetre(400)
    True

    In square volts per square metre, the same square is:

    >>> from kuchka.units import SQUARE_VOLT_PER_SQUARE_METRE
    >>> signal.to(SQUARE_VOLT_PER_SQUARE_METRE)
    0.0004 V²/m²

    """
    return ElectricFieldStrengthSquared(
        to_exact(value) * SQUARE_MILLIVOLT_PER_SQUARE_METRE.scale,
        SQUARE_MILLIVOLT_PER_SQUARE_METRE,
    )


def SquareVoltPerSquareMetre(value: Numeric) -> ElectricFieldStrengthSquared:
    """Construct an ElectricFieldStrengthSquared from a magnitude in V²/m².

    Parameters
    ----------
    value : Numeric
        Field strength squared in V²/m².

    Returns
    -------
    ElectricFieldStrengthSquared
        ElectricFieldStrengthSquared in V²/m².

    Examples
    --------
    A strong radio field of 100 V/m has a square of 10 000 V²/m²:

    >>> field = SquareVoltPerSquareMetre(10_000)
    >>> field
    10000 V²/m²

    The square of the field strength is the same quantity:

    >>> from kuchka import VoltPerMetre
    >>> VoltPerMetre(100) ** 2 == field
    True

    A wave with that amplitude carries half the product of the speed of light, the
    permittivity of vacuum, and the square:

    >>> from kuchka import MetrePerSecond
    >>> from kuchka import PicofaradPerMetre
    >>> admittance = PicofaradPerMetre(8.854) * MetrePerSecond(299_792_458)
    >>> f"{0.5 * admittance * field:.1f}"
    '13.3 W/m²'

    A square volt per square metre is a millionth of a square kilovolt per square metre:

    >>> from kuchka.units import SQUARE_KILOVOLT_PER_SQUARE_METRE
    >>> SquareVoltPerSquareMetre(1).to(SQUARE_KILOVOLT_PER_SQUARE_METRE)
    0.000001 kV²/m²

    """
    return ElectricFieldStrengthSquared(
        to_exact(value) * SQUARE_VOLT_PER_SQUARE_METRE.scale,
        SQUARE_VOLT_PER_SQUARE_METRE,
    )


def SquareVoltPerSquareCentimetre(value: Numeric) -> ElectricFieldStrengthSquared:
    """Construct an ElectricFieldStrengthSquared from a magnitude in V²/cm².

    Parameters
    ----------
    value : Numeric
        Field strength squared in V²/cm².

    Returns
    -------
    ElectricFieldStrengthSquared
        ElectricFieldStrengthSquared in V²/cm².

    Examples
    --------
    A gel for electrophoresis is run at 5 V/cm, a square of 25 V²/cm²:

    >>> from kuchka import VoltPerCentimetre
    >>> gel = VoltPerCentimetre(5) ** 2
    >>> gel == SquareVoltPerSquareCentimetre(25)
    True

    In square volts per square metre, the same square is ten thousand times the number:

    >>> from kuchka.units import SQUARE_VOLT_PER_SQUARE_METRE
    >>> gel.to(SQUARE_VOLT_PER_SQUARE_METRE)
    250000 V²/m²

    """
    return ElectricFieldStrengthSquared(
        to_exact(value) * SQUARE_VOLT_PER_SQUARE_CENTIMETRE.scale,
        SQUARE_VOLT_PER_SQUARE_CENTIMETRE,
    )


def SquareVoltPerSquareMillimetre(value: Numeric) -> ElectricFieldStrengthSquared:
    """Construct an ElectricFieldStrengthSquared from a magnitude in V²/mm².

    Parameters
    ----------
    value : Numeric
        Field strength squared in V²/mm².

    Returns
    -------
    ElectricFieldStrengthSquared
        ElectricFieldStrengthSquared in V²/mm².

    Examples
    --------
    A ceramic of 2 mm with 600 V across it has a field of 300 V/mm, a square of
    90 000 V²/mm²:

    >>> from kuchka import Millimetre
    >>> from kuchka import Volt
    >>> ceramic = (Volt(600) / Millimetre(2)) ** 2
    >>> ceramic == SquareVoltPerSquareMillimetre(90_000)
    True

    In square volts per square metre, the same square is a million times the number:

    >>> from kuchka.units import SQUARE_VOLT_PER_SQUARE_METRE
    >>> ceramic.to(SQUARE_VOLT_PER_SQUARE_METRE)
    90000000000 V²/m²

    """
    return ElectricFieldStrengthSquared(
        to_exact(value) * SQUARE_VOLT_PER_SQUARE_MILLIMETRE.scale,
        SQUARE_VOLT_PER_SQUARE_MILLIMETRE,
    )


def SquareKilovoltPerSquareMetre(value: Numeric) -> ElectricFieldStrengthSquared:
    """Construct an ElectricFieldStrengthSquared from a magnitude in kV²/m².

    Parameters
    ----------
    value : Numeric
        Field strength squared in kV²/m².

    Returns
    -------
    ElectricFieldStrengthSquared
        ElectricFieldStrengthSquared in kV²/m².

    Examples
    --------
    The field under a power line must stay below 5 kV/m where the public stands, a
    square of 25 kV²/m²:

    >>> from kuchka import KilovoltPerMetre
    >>> limit = KilovoltPerMetre(5) ** 2
    >>> limit == SquareKilovoltPerSquareMetre(25)
    True

    The energy density of the field in air, half the permittivity times the square, is:

    >>> from kuchka import PicofaradPerMetre
    >>> 0.5 * PicofaradPerMetre(8.854) * limit
    0.000110675 J/m³

    """
    return ElectricFieldStrengthSquared(
        to_exact(value) * SQUARE_KILOVOLT_PER_SQUARE_METRE.scale,
        SQUARE_KILOVOLT_PER_SQUARE_METRE,
    )


def SquareKilovoltPerSquareCentimetre(value: Numeric) -> ElectricFieldStrengthSquared:
    """Construct an ElectricFieldStrengthSquared from a magnitude in kV²/cm².

    Parameters
    ----------
    value : Numeric
        Field strength squared in kV²/cm².

    Returns
    -------
    ElectricFieldStrengthSquared
        ElectricFieldStrengthSquared in kV²/cm².

    Examples
    --------
    Air breaks down near 30 kV/cm, a square of 900 kV²/cm²:

    >>> from kuchka import KilovoltPerCentimetre
    >>> air = KilovoltPerCentimetre(30) ** 2
    >>> air == SquareKilovoltPerSquareCentimetre(900)
    True

    In square megavolts per square metre, that field of 3 MV/m is a square of 9:

    >>> from kuchka.units import SQUARE_MEGAVOLT_PER_SQUARE_METRE
    >>> air.to(SQUARE_MEGAVOLT_PER_SQUARE_METRE)
    9 MV²/m²

    """
    return ElectricFieldStrengthSquared(
        to_exact(value) * SQUARE_KILOVOLT_PER_SQUARE_CENTIMETRE.scale,
        SQUARE_KILOVOLT_PER_SQUARE_CENTIMETRE,
    )


def SquareKilovoltPerSquareMillimetre(value: Numeric) -> ElectricFieldStrengthSquared:
    """Construct an ElectricFieldStrengthSquared from a magnitude in kV²/mm².

    Parameters
    ----------
    value : Numeric
        Field strength squared in kV²/mm².

    Returns
    -------
    ElectricFieldStrengthSquared
        ElectricFieldStrengthSquared in kV²/mm².

    Examples
    --------
    The insulation of a high-voltage cable is designed for about 10 kV/mm, a square of
    100 kV²/mm²:

    >>> from kuchka import KilovoltPerMillimetre
    >>> design = KilovoltPerMillimetre(10) ** 2
    >>> design == SquareKilovoltPerSquareMillimetre(100)
    True

    Crosslinked polyethylene has a permittivity of 20.36 pF/m, so the energy density in
    the insulation is half that times the square:

    >>> from kuchka import PicofaradPerMetre
    >>> from kuchka.units import KILOJOULE_PER_CUBIC_METRE
    >>> density = 0.5 * PicofaradPerMetre(20.36) * design
    >>> density.to(KILOJOULE_PER_CUBIC_METRE)
    1.018 kJ/m³

    """
    return ElectricFieldStrengthSquared(
        to_exact(value) * SQUARE_KILOVOLT_PER_SQUARE_MILLIMETRE.scale,
        SQUARE_KILOVOLT_PER_SQUARE_MILLIMETRE,
    )


def SquareMegavoltPerSquareMetre(value: Numeric) -> ElectricFieldStrengthSquared:
    """Construct an ElectricFieldStrengthSquared from a magnitude in MV²/m².

    Parameters
    ----------
    value : Numeric
        Field strength squared in MV²/m².

    Returns
    -------
    ElectricFieldStrengthSquared
        ElectricFieldStrengthSquared in MV²/m².

    Examples
    --------
    The field at which air breaks down, 3 MV/m, has a square of 9 MV²/m²:

    >>> from kuchka import MegavoltPerMetre
    >>> breakdown = MegavoltPerMetre(3) ** 2
    >>> breakdown == SquareMegavoltPerSquareMetre(9)
    True

    The energy density of that field in vacuum, half the permittivity times the square,
    is stored in each cubic metre of the gap:

    >>> from kuchka import PicofaradPerMetre
    >>> 0.5 * PicofaradPerMetre(8.854) * breakdown
    39.843 J/m³

    """
    return ElectricFieldStrengthSquared(
        to_exact(value) * SQUARE_MEGAVOLT_PER_SQUARE_METRE.scale,
        SQUARE_MEGAVOLT_PER_SQUARE_METRE,
    )


ELECTRIC_FIELD_STRENGTH_SQUARED_UNITS: Mapping[
    str, Callable[[Numeric], ElectricFieldStrengthSquared]
] = unit_table(
    "ELECTRIC_FIELD_STRENGTH_SQUARED_UNITS",
    {
        SQUARE_MICROVOLT_PER_SQUARE_METRE: SquareMicrovoltPerSquareMetre,
        SQUARE_MILLIVOLT_PER_SQUARE_METRE: SquareMillivoltPerSquareMetre,
        SQUARE_VOLT_PER_SQUARE_METRE: SquareVoltPerSquareMetre,
        SQUARE_VOLT_PER_SQUARE_CENTIMETRE: SquareVoltPerSquareCentimetre,
        SQUARE_VOLT_PER_SQUARE_MILLIMETRE: SquareVoltPerSquareMillimetre,
        SQUARE_KILOVOLT_PER_SQUARE_METRE: SquareKilovoltPerSquareMetre,
        SQUARE_KILOVOLT_PER_SQUARE_CENTIMETRE: SquareKilovoltPerSquareCentimetre,
        SQUARE_KILOVOLT_PER_SQUARE_MILLIMETRE: SquareKilovoltPerSquareMillimetre,
        SQUARE_MEGAVOLT_PER_SQUARE_METRE: SquareMegavoltPerSquareMetre,
    },
)

__all__ = [
    "ELECTRIC_FIELD_STRENGTH_SQUARED_UNITS",
    "SQUARE_KILOVOLT_PER_SQUARE_CENTIMETRE",
    "SQUARE_KILOVOLT_PER_SQUARE_METRE",
    "SQUARE_KILOVOLT_PER_SQUARE_MILLIMETRE",
    "SQUARE_MEGAVOLT_PER_SQUARE_METRE",
    "SQUARE_MICROVOLT_PER_SQUARE_METRE",
    "SQUARE_MILLIVOLT_PER_SQUARE_METRE",
    "SQUARE_VOLT_PER_SQUARE_CENTIMETRE",
    "SQUARE_VOLT_PER_SQUARE_METRE",
    "SQUARE_VOLT_PER_SQUARE_MILLIMETRE",
    "SquareKilovoltPerSquareCentimetre",
    "SquareKilovoltPerSquareMetre",
    "SquareKilovoltPerSquareMillimetre",
    "SquareMegavoltPerSquareMetre",
    "SquareMicrovoltPerSquareMetre",
    "SquareMillivoltPerSquareMetre",
    "SquareVoltPerSquareCentimetre",
    "SquareVoltPerSquareMetre",
    "SquareVoltPerSquareMillimetre",
]
