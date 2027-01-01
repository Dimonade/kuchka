"""ThermalResistance constructors: kelvins per watt and scaled forms.

`ThermalResistance` is the temperature difference across a thermal path per unit of
heat-transfer power.
`KelvinPerWatt` is the coherent SI constructor; `CelsiusPerWatt` expresses the same
scale using a Celsius temperature difference, and `KelvinPerMilliwatt` covers very
small heat-transfer powers.
A path with a resistance of 2.5 °C/W develops a 25 K difference at 10 W:

>>> from kuchka import CelsiusPerWatt
>>> from kuchka import Watt
>>> CelsiusPerWatt(2.5) * Watt(10)
25 ΔK

K/W and °C/W are used for heat sinks, component packages, and insulated enclosures.
K/mW is useful for high-resistance thermal paths in low-power sensors and suspended
microheaters, where a few milliwatts can produce a measurable temperature rise.

Examples
--------
Two layers in series, rated at 2 K/W and 3 °C/W, have a total resistance of:

>>> from kuchka import CelsiusPerWatt
>>> from kuchka import KelvinPerWatt
>>> KelvinPerWatt(2) + CelsiusPerWatt(3)
5 K/W

The reciprocal of a 1 K/W path is a conductance of:

>>> from kuchka import KelvinPerWatt
>>> from kuchka import WattPerKelvin
>>> 1 / KelvinPerWatt(1)
1 W/K

Notes
-----
Thermal resistance is `R_th = ΔT / P`; its reciprocal is thermal conductance.
A Celsius degree and a kelvin have the same size as temperature differences, so
`1 °C/W = 1 K/W` exactly.
`1 K/mW = 1000 K/W` exactly.
Thermal resistance is not electrical `Resistance`, even though both names use the word
resistance.
`THERMAL_RESISTANCE_UNITS` maps the published symbols to constructors for input that
arrives as a separate unit field, such as a configuration entry or CSV column.

See Also
--------
ThermalConductance : the reciprocal power-per-temperature-difference quantity.
ThermalConductivity : heat-transfer power per length and temperature difference.

"""

from __future__ import annotations

from typing import TYPE_CHECKING

from kuchka.dimensions import THERMAL_RESISTANCE
from kuchka.internal.unit_table import unit_table
from kuchka.quantities import ThermalResistance
from kuchka.quantities import UnitDef
from kuchka.units.mechanics.power import MILLIWATT
from kuchka.units.mechanics.power import WATT
from kuchka.units.thermal import DELTA_CELSIUS
from kuchka.units.thermal import DELTA_KELVIN

if TYPE_CHECKING:
    from collections.abc import Callable
    from collections.abc import Mapping

    from kuchka.numeric import Numeric

KELVIN_PER_WATT = UnitDef(
    "kelvin_per_watt",
    "K/W",
    DELTA_KELVIN.scale / WATT.scale,
    THERMAL_RESISTANCE,
)
CELSIUS_PER_WATT = UnitDef(
    "celsius_per_watt",
    "°C/W",
    DELTA_CELSIUS.scale / WATT.scale,
    THERMAL_RESISTANCE,
    aliases=("degC/W",),
)
KELVIN_PER_MILLIWATT = UnitDef(
    "kelvin_per_milliwatt",
    "K/mW",
    DELTA_KELVIN.scale / MILLIWATT.scale,
    THERMAL_RESISTANCE,
)

ThermalResistance.canonical_unit = KELVIN_PER_WATT


def KelvinPerWatt(value: Numeric) -> ThermalResistance:
    """Construct a ThermalResistance from kelvins per watt.

    Parameters
    ----------
    value : Numeric
        Magnitude in kelvins per watt.

    Returns
    -------
    ThermalResistance
        ThermalResistance represented in kelvins per watt.

    Examples
    --------
    A compact heat sink with a two-kelvin rise per watt is rated:

    >>> KelvinPerWatt(2)
    2 K/W

    At a 5 W heat load, its temperature difference is:

    >>> from kuchka import Watt
    >>> KelvinPerWatt(2) * Watt(5)
    10 ΔK

    A measurement file can keep the number and unit in separate columns:

    >>> from kuchka.units import THERMAL_RESISTANCE_UNITS
    >>> THERMAL_RESISTANCE_UNITS["K/W"](2)
    2 K/W

    """
    return ThermalResistance.of(value, KELVIN_PER_WATT)


def CelsiusPerWatt(value: Numeric) -> ThermalResistance:
    """Construct a ThermalResistance from degrees Celsius per watt.

    Parameters
    ----------
    value : Numeric
        Magnitude in degrees Celsius per watt.

    Returns
    -------
    ThermalResistance
        ThermalResistance represented in degrees Celsius per watt.

    Examples
    --------
    A heat-sink data sheet specifies a 2.5 °C/W thermal resistance:

    >>> CelsiusPerWatt(2.5)
    2.5 °C/W

    The same rating in kelvins per watt is:

    >>> from kuchka import KelvinPerWatt
    >>> CelsiusPerWatt(2.5) == KelvinPerWatt(2.5)
    True

    A file using the degree-Celsius symbol can be read through the unit table:

    >>> from kuchka.units import THERMAL_RESISTANCE_UNITS
    >>> THERMAL_RESISTANCE_UNITS["°C/W"](2.5)
    2.5 °C/W

    """
    return ThermalResistance.of(value, CELSIUS_PER_WATT)


def KelvinPerMilliwatt(value: Numeric) -> ThermalResistance:
    """Construct a ThermalResistance from kelvins per milliwatt.

    Parameters
    ----------
    value : Numeric
        Magnitude in kelvins per milliwatt.

    Returns
    -------
    ThermalResistance
        ThermalResistance represented in kelvins per milliwatt.

    Examples
    --------
    A suspended microheater has a thermal resistance of 4 K/mW:

    >>> KelvinPerMilliwatt(4)
    4 K/mW

    At a 2 mW heat load, that resistance gives a temperature difference of:

    >>> from kuchka import Milliwatt
    >>> KelvinPerMilliwatt(4) * Milliwatt(2)
    8 ΔK

    """
    return ThermalResistance.of(value, KELVIN_PER_MILLIWATT)


THERMAL_RESISTANCE_UNITS: Mapping[str, Callable[[Numeric], ThermalResistance]] = (
    unit_table(
        "THERMAL_RESISTANCE_UNITS",
        {
            CELSIUS_PER_WATT: CelsiusPerWatt,
            KELVIN_PER_MILLIWATT: KelvinPerMilliwatt,
            KELVIN_PER_WATT: KelvinPerWatt,
        },
    )
)

__all__ = [
    "CELSIUS_PER_WATT",
    "KELVIN_PER_MILLIWATT",
    "KELVIN_PER_WATT",
    "THERMAL_RESISTANCE_UNITS",
    "CelsiusPerWatt",
    "KelvinPerMilliwatt",
    "KelvinPerWatt",
]
