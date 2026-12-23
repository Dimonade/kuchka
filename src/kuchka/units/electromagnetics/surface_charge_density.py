"""Surface charge density constructors: coulombs and ampere-hours per area.

    from kuchka import CoulombPerSquareMetre
    from kuchka import MicrocoulombPerSquareCentimetre

    plate = CoulombPerSquareMetre(0.02)
    film = MicrocoulombPerSquareCentimetre(10)

`SurfaceChargeDensity` is electric charge on a surface, `Charge / Area`.
Its canonical unit is the coulomb per square metre (`C/m²`), which is also how an
electric flux density and a polarization density are measured.
The microcoulomb per square centimetre is the unit ferroelectric polarization is quoted
in, and the milliampere-hour per square centimetre is the areal capacity of a battery
electrode: it is exactly 36000 C/m².

Examples
--------
A polarization of 10 µC/cm² is 0.1 C/m²:

>>> MicrocoulombPerSquareCentimetre(10).to(COULOMB_PER_SQUARE_METRE)
0.1 C/m²

A plate holding 2 C/m² over 3 m² holds 6 C:

>>> from kuchka import SquareMetre
>>> CoulombPerSquareMetre(2) * SquareMetre(3)
6 C

`SURFACE_CHARGE_DENSITY_UNITS` maps symbols such as ``"C/m2"`` and ``"uC/cm2"`` to
their constructors, for boundary code that reads a unit as a string from outside the
application.

"""

from __future__ import annotations

from typing import TYPE_CHECKING

from kuchka.dimensions import SURFACE_CHARGE_DENSITY
from kuchka.internal import prefixes
from kuchka.internal.prefixes import with_prefix
from kuchka.internal.spelling import powered
from kuchka.internal.unit_table import unit_table
from kuchka.quantities import SurfaceChargeDensity
from kuchka.quantities import UnitDef
from kuchka.units.electromagnetics.charge import COULOMB
from kuchka.units.electromagnetics.charge import MILLIAMPERE_HOUR
from kuchka.units.geometry.area import SQUARE_CENTIMETRE

if TYPE_CHECKING:
    from collections.abc import Callable
    from collections.abc import Mapping

    from kuchka.numeric import Numeric

COULOMB_PER_SQUARE_METRE = UnitDef(
    "coulomb_per_square_metre",
    "C/m²",
    1,
    SURFACE_CHARGE_DENSITY,
    aliases=powered("C/m", 2),
)
COULOMB_PER_SQUARE_METER = COULOMB_PER_SQUARE_METRE
MILLICOULOMB_PER_SQUARE_METRE = with_prefix(prefixes.MILLI, COULOMB_PER_SQUARE_METRE)
MILLICOULOMB_PER_SQUARE_METER = MILLICOULOMB_PER_SQUARE_METRE
MICROCOULOMB_PER_SQUARE_METRE = with_prefix(prefixes.MICRO, COULOMB_PER_SQUARE_METRE)
MICROCOULOMB_PER_SQUARE_METER = MICROCOULOMB_PER_SQUARE_METRE
NANOCOULOMB_PER_SQUARE_METRE = with_prefix(prefixes.NANO, COULOMB_PER_SQUARE_METRE)
NANOCOULOMB_PER_SQUARE_METER = NANOCOULOMB_PER_SQUARE_METRE
COULOMB_PER_SQUARE_CENTIMETRE = UnitDef(
    "coulomb_per_square_centimetre",
    "C/cm²",
    COULOMB.scale / SQUARE_CENTIMETRE.scale,
    SURFACE_CHARGE_DENSITY,
    aliases=powered("C/cm", 2),
)
COULOMB_PER_SQUARE_CENTIMETER = COULOMB_PER_SQUARE_CENTIMETRE
MILLICOULOMB_PER_SQUARE_CENTIMETRE = with_prefix(
    prefixes.MILLI, COULOMB_PER_SQUARE_CENTIMETRE
)
MILLICOULOMB_PER_SQUARE_CENTIMETER = MILLICOULOMB_PER_SQUARE_CENTIMETRE
MICROCOULOMB_PER_SQUARE_CENTIMETRE = with_prefix(
    prefixes.MICRO, COULOMB_PER_SQUARE_CENTIMETRE
)
MICROCOULOMB_PER_SQUARE_CENTIMETER = MICROCOULOMB_PER_SQUARE_CENTIMETRE
MILLIAMPERE_HOUR_PER_SQUARE_CENTIMETRE = UnitDef(
    "milliampere_hour_per_square_centimetre",
    "mAh/cm²",
    MILLIAMPERE_HOUR.scale / SQUARE_CENTIMETRE.scale,
    SURFACE_CHARGE_DENSITY,
    aliases=powered("mAh/cm", 2),
    words=("milliampere-hours per square centimetre",),
)
MILLIAMPERE_HOUR_PER_SQUARE_CENTIMETER = MILLIAMPERE_HOUR_PER_SQUARE_CENTIMETRE

SurfaceChargeDensity.canonical_unit = COULOMB_PER_SQUARE_METRE


def CoulombPerSquareMetre(value: Numeric) -> SurfaceChargeDensity:
    """Construct a SurfaceChargeDensity from coulombs per square metre.

    Parameters
    ----------
    value : Numeric
        Magnitude in coulombs per square metre.

    Returns
    -------
    SurfaceChargeDensity
        SurfaceChargeDensity represented in coulombs per square metre.

    """
    return SurfaceChargeDensity.of(value, COULOMB_PER_SQUARE_METRE)


CoulombPerSquareMeter = CoulombPerSquareMetre


def MillicoulombPerSquareMetre(value: Numeric) -> SurfaceChargeDensity:
    """Construct a SurfaceChargeDensity from millicoulombs per square metre.

    Parameters
    ----------
    value : Numeric
        Magnitude in millicoulombs per square metre.

    Returns
    -------
    SurfaceChargeDensity
        SurfaceChargeDensity represented in millicoulombs per square metre.

    """
    return SurfaceChargeDensity.of(value, MILLICOULOMB_PER_SQUARE_METRE)


MillicoulombPerSquareMeter = MillicoulombPerSquareMetre


def MicrocoulombPerSquareMetre(value: Numeric) -> SurfaceChargeDensity:
    """Construct a SurfaceChargeDensity from microcoulombs per square metre.

    Parameters
    ----------
    value : Numeric
        Magnitude in microcoulombs per square metre.

    Returns
    -------
    SurfaceChargeDensity
        SurfaceChargeDensity represented in microcoulombs per square metre.

    """
    return SurfaceChargeDensity.of(value, MICROCOULOMB_PER_SQUARE_METRE)


MicrocoulombPerSquareMeter = MicrocoulombPerSquareMetre


def NanocoulombPerSquareMetre(value: Numeric) -> SurfaceChargeDensity:
    """Construct a SurfaceChargeDensity from nanocoulombs per square metre.

    Parameters
    ----------
    value : Numeric
        Magnitude in nanocoulombs per square metre.

    Returns
    -------
    SurfaceChargeDensity
        SurfaceChargeDensity represented in nanocoulombs per square metre.

    """
    return SurfaceChargeDensity.of(value, NANOCOULOMB_PER_SQUARE_METRE)


NanocoulombPerSquareMeter = NanocoulombPerSquareMetre


def CoulombPerSquareCentimetre(value: Numeric) -> SurfaceChargeDensity:
    """Construct a SurfaceChargeDensity from coulombs per square centimetre.

    Parameters
    ----------
    value : Numeric
        Magnitude in coulombs per square centimetre.

    Returns
    -------
    SurfaceChargeDensity
        SurfaceChargeDensity represented in coulombs per square centimetre.

    """
    return SurfaceChargeDensity.of(value, COULOMB_PER_SQUARE_CENTIMETRE)


CoulombPerSquareCentimeter = CoulombPerSquareCentimetre


def MillicoulombPerSquareCentimetre(value: Numeric) -> SurfaceChargeDensity:
    """Construct a SurfaceChargeDensity from millicoulombs per square centimetre.

    Parameters
    ----------
    value : Numeric
        Magnitude in millicoulombs per square centimetre.

    Returns
    -------
    SurfaceChargeDensity
        SurfaceChargeDensity represented in millicoulombs per square centimetre.

    Examples
    --------
    A stimulation electrode coated with iridium oxide can inject a charge of the order
    of 1 to 5 mC/cm² in a pulse without damaging itself or the tissue:

    >>> injection_limit = MillicoulombPerSquareCentimetre(2)
    >>> injection_limit
    2 mC/cm²

    On a microelectrode of 0.002 cm², which is 0.2 mm², that density is a charge per
    pulse, and a constant current of 1 mA delivers it in a few milliseconds:

    >>> from kuchka import Milliampere
    >>> from kuchka import SquareCentimetre
    >>> from kuchka.units import MICROCOULOMB
    >>> from kuchka.units import MILLISECOND
    >>> charge = injection_limit * SquareCentimetre(0.002)
    >>> charge.to(MICROCOULOMB)
    4 µC
    >>> (charge / Milliampere(1)).to(MILLISECOND)
    4 ms

    """
    return SurfaceChargeDensity.of(value, MILLICOULOMB_PER_SQUARE_CENTIMETRE)


MillicoulombPerSquareCentimeter = MillicoulombPerSquareCentimetre


def MicrocoulombPerSquareCentimetre(value: Numeric) -> SurfaceChargeDensity:
    """Construct a SurfaceChargeDensity from microcoulombs per square centimetre.

    Parameters
    ----------
    value : Numeric
        Magnitude in microcoulombs per square centimetre.

    Returns
    -------
    SurfaceChargeDensity
        SurfaceChargeDensity represented in microcoulombs per square centimetre.

    """
    return SurfaceChargeDensity.of(value, MICROCOULOMB_PER_SQUARE_CENTIMETRE)


MicrocoulombPerSquareCentimeter = MicrocoulombPerSquareCentimetre


def MilliampereHourPerSquareCentimetre(value: Numeric) -> SurfaceChargeDensity:
    """Construct a SurfaceChargeDensity from milliampere-hours per square centimetre.

    Parameters
    ----------
    value : Numeric
        Magnitude in milliampere-hours per square centimetre.

    Returns
    -------
    SurfaceChargeDensity
        SurfaceChargeDensity represented in milliampere-hours per square centimetre.

    """
    return SurfaceChargeDensity.of(value, MILLIAMPERE_HOUR_PER_SQUARE_CENTIMETRE)


MilliampereHourPerSquareCentimeter = MilliampereHourPerSquareCentimetre


SURFACE_CHARGE_DENSITY_UNITS: Mapping[
    str, Callable[[Numeric], SurfaceChargeDensity]
] = unit_table(
    "SURFACE_CHARGE_DENSITY_UNITS",
    {
        COULOMB_PER_SQUARE_METRE: CoulombPerSquareMetre,
        MILLICOULOMB_PER_SQUARE_METRE: MillicoulombPerSquareMetre,
        MICROCOULOMB_PER_SQUARE_METRE: MicrocoulombPerSquareMetre,
        NANOCOULOMB_PER_SQUARE_METRE: NanocoulombPerSquareMetre,
        COULOMB_PER_SQUARE_CENTIMETRE: CoulombPerSquareCentimetre,
        MILLICOULOMB_PER_SQUARE_CENTIMETRE: MillicoulombPerSquareCentimetre,
        MICROCOULOMB_PER_SQUARE_CENTIMETRE: MicrocoulombPerSquareCentimetre,
        MILLIAMPERE_HOUR_PER_SQUARE_CENTIMETRE: MilliampereHourPerSquareCentimetre,
    },
)

SURFACE_CHARGE_DENSITY_LADDERS: tuple[tuple[UnitDef, ...], ...] = (
    (
        NANOCOULOMB_PER_SQUARE_METRE,
        MICROCOULOMB_PER_SQUARE_METRE,
        MILLICOULOMB_PER_SQUARE_METRE,
        COULOMB_PER_SQUARE_METRE,
    ),
    (
        MICROCOULOMB_PER_SQUARE_CENTIMETRE,
        MILLICOULOMB_PER_SQUARE_CENTIMETRE,
        COULOMB_PER_SQUARE_CENTIMETRE,
    ),
)
"""The runs of units `auto_scale` moves a surface charge density along.

There is one run for each family of prefixed units, smallest first.
"""

__all__ = [
    "COULOMB_PER_SQUARE_CENTIMETER",
    "COULOMB_PER_SQUARE_CENTIMETRE",
    "COULOMB_PER_SQUARE_METER",
    "COULOMB_PER_SQUARE_METRE",
    "MICROCOULOMB_PER_SQUARE_CENTIMETER",
    "MICROCOULOMB_PER_SQUARE_CENTIMETRE",
    "MICROCOULOMB_PER_SQUARE_METER",
    "MICROCOULOMB_PER_SQUARE_METRE",
    "MILLIAMPERE_HOUR_PER_SQUARE_CENTIMETER",
    "MILLIAMPERE_HOUR_PER_SQUARE_CENTIMETRE",
    "MILLICOULOMB_PER_SQUARE_CENTIMETER",
    "MILLICOULOMB_PER_SQUARE_CENTIMETRE",
    "MILLICOULOMB_PER_SQUARE_METER",
    "MILLICOULOMB_PER_SQUARE_METRE",
    "NANOCOULOMB_PER_SQUARE_METER",
    "NANOCOULOMB_PER_SQUARE_METRE",
    "SURFACE_CHARGE_DENSITY_LADDERS",
    "SURFACE_CHARGE_DENSITY_UNITS",
    "CoulombPerSquareCentimeter",
    "CoulombPerSquareCentimetre",
    "CoulombPerSquareMeter",
    "CoulombPerSquareMetre",
    "MicrocoulombPerSquareCentimeter",
    "MicrocoulombPerSquareCentimetre",
    "MicrocoulombPerSquareMeter",
    "MicrocoulombPerSquareMetre",
    "MilliampereHourPerSquareCentimeter",
    "MilliampereHourPerSquareCentimetre",
    "MillicoulombPerSquareCentimeter",
    "MillicoulombPerSquareCentimetre",
    "MillicoulombPerSquareMeter",
    "MillicoulombPerSquareMetre",
    "NanocoulombPerSquareMeter",
    "NanocoulombPerSquareMetre",
]
