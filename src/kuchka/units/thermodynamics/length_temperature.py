"""LengthTemperature constructors: metre-kelvin and its decimal relatives.

`LengthTemperature` is the product of a length and a temperature difference.
It is an algebraic intermediate, not an independently measured physical quantity.
Its coherent unit is the metre-kelvin (`m·K`); centimetre-kelvin and millimetre-kelvin
express the same product at the scales of the length used in an expression.

Examples
--------
A formula gives the same result whether its length-temperature product is explicit
or formed from its factors:

>>> from kuchka import DeltaKelvin
>>> from kuchka import Metre
>>> from kuchka import MetreKelvin
>>> from kuchka import Watt
>>> Watt(5) / (Metre(1) * DeltaKelvin(3)) == Watt(5) / MetreKelvin(3)
True

A metre-kelvin converts to one hundred centimetre-kelvin:

>>> from kuchka.units import CENTIMETRE_KELVIN
>>> MetreKelvin(1).to(CENTIMETRE_KELVIN)
100 cm·K

Notes
-----
The dimension is `LENGTH * TEMPERATURE_DELTA`.
`LengthTemperature` has no independent conventional physical name.
It preserves dimensional closure when expressions are regrouped:
`Power / (Length * TemperatureDelta)` and `Power / LengthTemperature` both
produce `ThermalConductivity`.

`LENGTH_TEMPERATURE_UNITS` maps the `m·K`, `cm·K`, and `mm·K` units, including
their plain ASCII spellings, for parsing and boundary code.

"""

from __future__ import annotations

from typing import TYPE_CHECKING

from kuchka.dimensions import LENGTH_TEMPERATURE
from kuchka.internal import symbols
from kuchka.internal.unit_table import unit_table
from kuchka.quantities import LengthTemperature
from kuchka.quantities import UnitDef
from kuchka.units.length import CENTIMETRE
from kuchka.units.length import METRE
from kuchka.units.length import MILLIMETRE

if TYPE_CHECKING:
    from collections.abc import Callable
    from collections.abc import Mapping

    from kuchka.numeric import Numeric

_DOT = symbols.MIDDLE_DOT

METRE_KELVIN = UnitDef(
    "metre_kelvin",
    f"m{_DOT}K",
    METRE.scale,
    LENGTH_TEMPERATURE,
    aliases=("m*K", "m K"),
)
METER_KELVIN = METRE_KELVIN
CENTIMETRE_KELVIN = UnitDef(
    "centimetre_kelvin",
    f"cm{_DOT}K",
    CENTIMETRE.scale,
    LENGTH_TEMPERATURE,
    aliases=("cm*K", "cm K"),
)
CENTIMETER_KELVIN = CENTIMETRE_KELVIN
MILLIMETRE_KELVIN = UnitDef(
    "millimetre_kelvin",
    f"mm{_DOT}K",
    MILLIMETRE.scale,
    LENGTH_TEMPERATURE,
    aliases=("mm*K", "mm K"),
)
MILLIMETER_KELVIN = MILLIMETRE_KELVIN

LengthTemperature.canonical_unit = METRE_KELVIN


def MetreKelvin(value: Numeric) -> LengthTemperature:
    """Construct a length-temperature product from metre-kelvin.

    Parameters
    ----------
    value : Numeric
        Magnitude in metre-kelvin.

    Returns
    -------
    LengthTemperature
        The product represented in metre-kelvin.

    Examples
    --------
    A one-metre length factor across a one-kelvin difference gives one metre-kelvin:

    >>> MetreKelvin(1)
    1 m·K

    A five-watt term divided by that product has thermal-conductivity dimensions:

    >>> from kuchka import Watt
    >>> from kuchka.units import WATT_PER_METRE_KELVIN
    >>> (Watt(5) / MetreKelvin(1)).to(WATT_PER_METRE_KELVIN)
    5 W/(m·K)

    """
    return LengthTemperature.of(value, METRE_KELVIN)


MeterKelvin = MetreKelvin


def CentimetreKelvin(value: Numeric) -> LengthTemperature:
    """Construct a length-temperature product from centimetre-kelvin.

    Parameters
    ----------
    value : Numeric
        Magnitude in centimetre-kelvin.

    Returns
    -------
    LengthTemperature
        The product represented in centimetre-kelvin.

    Examples
    --------
    Ten centimetres across a one-kelvin difference gives ten centimetre-kelvin:

    >>> CentimetreKelvin(10)
    10 cm·K

    A one-watt term divided by that product has thermal-conductivity dimensions:

    >>> from kuchka import Watt
    >>> from kuchka.units import WATT_PER_METRE_KELVIN
    >>> (Watt(1) / CentimetreKelvin(10)).to(WATT_PER_METRE_KELVIN)
    10 W/(m·K)

    """
    return LengthTemperature.of(value, CENTIMETRE_KELVIN)


CentimeterKelvin = CentimetreKelvin


def MillimetreKelvin(value: Numeric) -> LengthTemperature:
    """Construct a length-temperature product from millimetre-kelvin.

    Parameters
    ----------
    value : Numeric
        Magnitude in millimetre-kelvin.

    Returns
    -------
    LengthTemperature
        The product represented in millimetre-kelvin.

    Examples
    --------
    One hundred millimetres across a one-kelvin difference gives one hundred
    millimetre-kelvin:

    >>> MillimetreKelvin(100)
    100 mm·K

    A one-watt term divided by that product has thermal-conductivity dimensions:

    >>> from kuchka import Watt
    >>> from kuchka.units import WATT_PER_METRE_KELVIN
    >>> (Watt(1) / MillimetreKelvin(100)).to(WATT_PER_METRE_KELVIN)
    10 W/(m·K)

    """
    return LengthTemperature.of(value, MILLIMETRE_KELVIN)


MillimeterKelvin = MillimetreKelvin


LENGTH_TEMPERATURE_UNITS: Mapping[str, Callable[[Numeric], LengthTemperature]] = (
    unit_table(
        "LENGTH_TEMPERATURE_UNITS",
        {
            METRE_KELVIN: MetreKelvin,
            CENTIMETRE_KELVIN: CentimetreKelvin,
            MILLIMETRE_KELVIN: MillimetreKelvin,
        },
    )
)

LENGTH_TEMPERATURE_LADDERS: tuple[tuple[UnitDef, ...], ...] = (
    (MILLIMETRE_KELVIN, METRE_KELVIN),
)
"""The length-temperature units `auto_scale` moves along, smallest first."""

__all__ = [
    "CENTIMETER_KELVIN",
    "CENTIMETRE_KELVIN",
    "LENGTH_TEMPERATURE_LADDERS",
    "LENGTH_TEMPERATURE_UNITS",
    "METER_KELVIN",
    "METRE_KELVIN",
    "MILLIMETER_KELVIN",
    "MILLIMETRE_KELVIN",
    "CentimeterKelvin",
    "CentimetreKelvin",
    "MeterKelvin",
    "MetreKelvin",
    "MillimeterKelvin",
    "MillimetreKelvin",
]
