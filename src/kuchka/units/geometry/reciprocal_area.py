"""ReciprocalArea constructors: one over an area.

`ReciprocalArea` is what `Length / Volume` and a number divided by an `Area` are:

>>> from kuchka import SquareMetre
>>> 1 / SquareMetre(4)
0.25 1/m²

Examples
--------
A distance over the fuel it took is a reciprocal area, which reads as a fuel economy:

>>> from kuchka import Kilometre
>>> from kuchka import Litre
>>> (Kilometre(600) / Litre(40)).to_fuel_economy()
15 km/L

Notes
-----
`1/m²`, `m⁻²`, and `m/m³` are one unit.
`RECIPROCAL_AREA_UNITS` maps the published symbols to the constructor.

"""

from __future__ import annotations

from decimal import Decimal
from typing import TYPE_CHECKING

from kuchka.dimensions import RECIPROCAL_AREA
from kuchka.internal.unit_table import unit_table
from kuchka.quantities import ReciprocalArea
from kuchka.quantities import UnitDef

if TYPE_CHECKING:
    from collections.abc import Callable
    from collections.abc import Mapping

    from kuchka.numeric import Numeric

PER_SQUARE_METRE = UnitDef(
    "per_square_metre",
    "1/m²",
    Decimal(1),
    RECIPROCAL_AREA,
    aliases=("m⁻²", "/m²", "m/m³"),
    words=("per square metre",),
)

ReciprocalArea.canonical_unit = PER_SQUARE_METRE


def PerSquareMetre(value: Numeric) -> ReciprocalArea:
    """Construct a ReciprocalArea from reciprocal square metres.

    Parameters
    ----------
    value : Numeric
        Magnitude in reciprocal square metres.

    Returns
    -------
    ReciprocalArea
        ReciprocalArea represented in reciprocal square metres.

    Examples
    --------
    The reciprocal of the area of a 2 m by 2 m plot:

    >>> PerSquareMetre(0.25)
    0.25 1/m²

    A winding packs 1200 m of wire into 2 litres, and each metre of it has this share of
    the cross section:

    >>> from kuchka import CubicMetre
    >>> from kuchka import Metre
    >>> from kuchka.units import SQUARE_MILLIMETRE
    >>> (1 / (Metre(1200) / CubicMetre(0.002))).to(SQUARE_MILLIMETRE)
    1.666666666666666666666666667 mm²

    """
    return ReciprocalArea.of(value, PER_SQUARE_METRE)


RECIPROCAL_AREA_UNITS: Mapping[str, Callable[[Numeric], ReciprocalArea]] = unit_table(
    "RECIPROCAL_AREA_UNITS",
    {
        PER_SQUARE_METRE: PerSquareMetre,
    },
)

PER_SQUARE_METER = PER_SQUARE_METRE
PerSquareMeter = PerSquareMetre

__all__ = [
    "PER_SQUARE_METER",
    "PER_SQUARE_METRE",
    "RECIPROCAL_AREA_UNITS",
    "PerSquareMeter",
    "PerSquareMetre",
]
