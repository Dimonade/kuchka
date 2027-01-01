"""Thermal resistance: the temperature difference per unit of transferred power.

Its dimension is `TemperatureDelta / Power`, and its coherent SI unit is the kelvin per
watt (`K/W`).
It is the reciprocal of `ThermalConductance`; it is not electrical `Resistance`.
Multiplying a thermal resistance by a power gives the resulting temperature difference.
"""

from __future__ import annotations

from typing import TYPE_CHECKING
from typing import ClassVar
from typing import overload

from kuchka.dimensions import THERMAL_RESISTANCE
from kuchka.internal.typing import override
from kuchka.quantities.base import LinearQuantity
from kuchka.quantities.base.registry import _register

if TYPE_CHECKING:
    from fractions import Fraction

    from kuchka.dimensions import Dimension
    from kuchka.numeric import Numeric
    from kuchka.quantities.mechanics.power import Power
    from kuchka.quantities.proportion import Proportion
    from kuchka.quantities.temporal import Time
    from kuchka.quantities.thermal import TemperatureDelta
    from kuchka.quantities.thermodynamics.heat_capacity import HeatCapacity
    from kuchka.quantities.thermodynamics.thermal_conductance import ThermalConductance


class ThermalResistance(LinearQuantity):
    """The temperature rise across a thermal path per watt of heat flow."""

    dimension: ClassVar[Dimension] = THERMAL_RESISTANCE
    __slots__ = ()

    # BEGIN GENERATED __mul__
    @overload
    def __mul__(self, other: HeatCapacity) -> Time: ...
    @overload
    def __mul__(self, other: Power) -> TemperatureDelta: ...
    @overload
    def __mul__(self, other: Proportion) -> ThermalResistance: ...
    @overload
    def __mul__(self, other: ThermalConductance) -> Fraction: ...
    @overload
    def __mul__(self, other: Numeric) -> ThermalResistance: ...
    @overload
    def __mul__(self, other: LinearQuantity | Numeric) -> LinearQuantity | Fraction: ...

    # END GENERATED

    @override
    def __mul__(self, other: LinearQuantity | Numeric) -> LinearQuantity | Fraction:
        return super().__mul__(other)

    # BEGIN GENERATED __truediv__
    @overload
    def __truediv__(self, other: Proportion) -> ThermalResistance: ...
    @overload
    def __truediv__(self, other: ThermalResistance) -> Proportion: ...
    @overload
    def __truediv__(self, other: Numeric) -> ThermalResistance: ...
    @overload
    def __truediv__(
        self, other: LinearQuantity | Numeric
    ) -> LinearQuantity | Fraction: ...

    # END GENERATED

    @override
    def __truediv__(self, other: LinearQuantity | Numeric) -> LinearQuantity | Fraction:
        return super().__truediv__(other)

    # BEGIN GENERATED __rtruediv__
    @overload
    def __rtruediv__(self, other: Numeric) -> ThermalConductance: ...
    @overload
    def __rtruediv__(
        self, other: LinearQuantity | Numeric
    ) -> LinearQuantity | Fraction: ...

    # END GENERATED

    @override
    def __rtruediv__(
        self, other: LinearQuantity | Numeric
    ) -> LinearQuantity | Fraction:
        return super().__rtruediv__(other)


_register(THERMAL_RESISTANCE, ThermalResistance)

__all__ = ["ThermalResistance"]
