"""ThermalConductance constructors: watts and milliwatts per kelvin.

`ThermalConductance` is the heat-transfer power per temperature difference.
The constructors `WattPerKelvin` and `MilliwattPerKelvin` express the same quantity at
scales suited to component-level heat paths and weak thermal links.
The coherent SI unit is the watt per kelvin (`W/K`): a path with a conductance of 2 W/K
transfers 6 W across a 3 K temperature difference:

>>> from kuchka import DeltaKelvin
>>> from kuchka import WattPerKelvin
>>> WattPerKelvin(2) * DeltaKelvin(3)
6 W

W/K is used for heat sinks, enclosures, and other paths that transfer watts per kelvin.
The milliwatt per kelvin is convenient for small sensors and weak thermal links where
heat transfer is measured in milliwatts.

Examples
--------
Two parallel thermal paths of 1 W/K and 2 W/K have a combined conductance of:

>>> from kuchka import WattPerKelvin
>>> first_path = WattPerKelvin(1)
>>> second_path = WattPerKelvin(2)
>>> first_path + second_path
3 W/K

A material with conductivity 2 W/(m·K) and an effective geometry factor
`Area / Length` of 0.5 m has an overall conductance of:

>>> from kuchka import Metre
>>> from kuchka import WattPerMetreKelvin
>>> WattPerMetreKelvin(2) * Metre(0.5)
1 W/K

Notes
-----
Thermal conductance is `G_th = P / ΔT`, the reciprocal of thermal resistance.
`W/°C` is an alias for `W/K` because a Celsius degree and a kelvin have the same size
as temperature differences.
`mW/K` is exactly `0.001 W/K`.
`THERMAL_CONDUCTANCE_UNITS` maps the published symbols to constructors for input that
arrives as a separate unit field, such as a configuration entry or CSV column.

See Also
--------
ThermalResistance : the reciprocal temperature-difference-per-power quantity.
ThermalConductivity : heat-transfer power per length and temperature difference.

"""

from __future__ import annotations

from typing import TYPE_CHECKING

from kuchka.dimensions import THERMAL_CONDUCTANCE
from kuchka.internal import prefixes
from kuchka.internal.prefixes import with_prefix
from kuchka.internal.unit_table import unit_table
from kuchka.quantities import ThermalConductance
from kuchka.quantities import UnitDef
from kuchka.units.mechanics.power import WATT
from kuchka.units.thermal import DELTA_KELVIN

if TYPE_CHECKING:
    from collections.abc import Callable
    from collections.abc import Mapping

    from kuchka.numeric import Numeric

WATT_PER_KELVIN = UnitDef(
    "watt_per_kelvin",
    "W/K",
    WATT.scale / DELTA_KELVIN.scale,
    THERMAL_CONDUCTANCE,
    aliases=("W/°C",),
)
MILLIWATT_PER_KELVIN = with_prefix(prefixes.MILLI, WATT_PER_KELVIN)

ThermalConductance.canonical_unit = WATT_PER_KELVIN


def WattPerKelvin(value: Numeric) -> ThermalConductance:
    """Construct a ThermalConductance from watts per kelvin.

    Parameters
    ----------
    value : Numeric
        Magnitude in watts per kelvin.

    Returns
    -------
    ThermalConductance
        ThermalConductance represented in watts per kelvin.

    Examples
    --------
    A heat sink rated to transfer 2 W for each kelvin of difference has:

    >>> WattPerKelvin(2)
    2 W/K

    Across a 3 K difference, that path transfers:

    >>> from kuchka import DeltaKelvin
    >>> WattPerKelvin(2) * DeltaKelvin(3)
    6 W

    A data logger that stores its value and unit in separate fields can use the table:

    >>> from kuchka.units import THERMAL_CONDUCTANCE_UNITS
    >>> THERMAL_CONDUCTANCE_UNITS["W/K"](2)
    2 W/K

    """
    return ThermalConductance.of(value, WATT_PER_KELVIN)


def MilliwattPerKelvin(value: Numeric) -> ThermalConductance:
    """Construct a ThermalConductance from milliwatts per kelvin.

    Parameters
    ----------
    value : Numeric
        Magnitude in milliwatts per kelvin.

    Returns
    -------
    ThermalConductance
        ThermalConductance represented in milliwatts per kelvin.

    Examples
    --------
    A sensor package's weak thermal link transfers 25 mW per kelvin:

    >>> MilliwattPerKelvin(25)
    25 mW/K

    Across a 4 K difference, the link transfers:

    >>> from kuchka import DeltaKelvin
    >>> from kuchka import Milliwatt
    >>> from kuchka.units import MILLIWATT
    >>> (MilliwattPerKelvin(25) * DeltaKelvin(4)).to(MILLIWATT)
    100 mW

    """
    return ThermalConductance.of(value, MILLIWATT_PER_KELVIN)


THERMAL_CONDUCTANCE_UNITS: Mapping[str, Callable[[Numeric], ThermalConductance]] = (
    unit_table(
        "THERMAL_CONDUCTANCE_UNITS",
        {
            MILLIWATT_PER_KELVIN: MilliwattPerKelvin,
            WATT_PER_KELVIN: WattPerKelvin,
        },
    )
)

THERMAL_CONDUCTANCE_LADDERS: tuple[tuple[UnitDef, ...], ...] = (
    (MILLIWATT_PER_KELVIN, WATT_PER_KELVIN),
)
"""The units `auto_scale` moves a thermal conductance along, smallest first."""

__all__ = [
    "MILLIWATT_PER_KELVIN",
    "THERMAL_CONDUCTANCE_LADDERS",
    "THERMAL_CONDUCTANCE_UNITS",
    "WATT_PER_KELVIN",
    "MilliwattPerKelvin",
    "WattPerKelvin",
]
