"""Length-temperature product units.

``m·K`` is the coherent unit of ``LengthTemperature``.
The quantity is useful as an intermediate in thermal-conductivity and thermal-expansion
formulas, even though it has no separate conventional name.

Examples
--------
Build the product from a length and a temperature difference:

>>> from kuchka import DeltaKelvin, Metre
>>> Metre(2) * DeltaKelvin(3)
6 m·K

Convert an explicitly constructed value to centimetre-kelvin:

>>> from kuchka import MetreKelvin
>>> from kuchka.units import CENTIMETRE_KELVIN
>>> MetreKelvin(1).to(CENTIMETRE_KELVIN)
100 cm·K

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
