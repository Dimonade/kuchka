"""Thermal resistance: the temperature difference per unit of transferred power.

Its dimension is `TemperatureDelta / Power`, and its coherent SI unit is the kelvin per
watt (`K/W`).
It is the reciprocal of `ThermalConductance`; it is not electrical `Resistance`.
Multiplying a thermal resistance by a power gives the resulting temperature difference.
"""

from __future__ import annotations

from typing import TYPE_CHECKING
from typing import ClassVar

from kuchka.dimensions import THERMAL_RESISTANCE
from kuchka.quantities.base import LinearQuantity
from kuchka.quantities.base.registry import _register

if TYPE_CHECKING:
    from kuchka.dimensions import Dimension


class ThermalResistance(LinearQuantity):
    """The temperature rise across a thermal path per watt of heat flow."""

    dimension: ClassVar[Dimension] = THERMAL_RESISTANCE
    __slots__ = ()


_register(THERMAL_RESISTANCE, ThermalResistance)

__all__ = ["ThermalResistance"]
