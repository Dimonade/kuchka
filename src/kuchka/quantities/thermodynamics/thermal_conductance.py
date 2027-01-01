"""Thermal conductance: the power transferred per temperature difference.

Its dimension is `Power / TemperatureDelta`, and its coherent SI unit is the watt per
kelvin (`W/K`).
It is the reciprocal of `ThermalResistance`.
Multiplying a thermal conductance by a temperature difference gives the transferred
power. Multiplying `ThermalConductivity` by the effective geometry factor
`Area / Length` gives a thermal conductance.
"""

from __future__ import annotations

from typing import TYPE_CHECKING
from typing import ClassVar

from kuchka.dimensions import THERMAL_CONDUCTANCE
from kuchka.quantities.base import LinearQuantity
from kuchka.quantities.base.registry import _register

if TYPE_CHECKING:
    from kuchka.dimensions import Dimension


class ThermalConductance(LinearQuantity):
    """The rate of heat transfer per kelvin of temperature difference."""

    dimension: ClassVar[Dimension] = THERMAL_CONDUCTANCE
    __slots__ = ()


_register(THERMAL_CONDUCTANCE, ThermalConductance)

__all__ = ["ThermalConductance"]
