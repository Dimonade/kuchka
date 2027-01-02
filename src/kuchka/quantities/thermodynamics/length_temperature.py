"""LengthTemperature: the product of a length and a temperature difference.

This is an algebraic intermediate rather than a separately named physical
phenomenon.
It is kept as a quantity so equivalent groupings of a formula remain usable:
``Length * TemperatureDelta``, ``Area * TemperatureGradient``, and
``Power / ThermalConductivity`` all produce this type.
"""

from __future__ import annotations

from typing import TYPE_CHECKING
from typing import ClassVar
from typing import overload

from kuchka.dimensions import LENGTH_TEMPERATURE
from kuchka.internal.typing import override
from kuchka.quantities.base import LinearQuantity
from kuchka.quantities.base.registry import _register

if TYPE_CHECKING:
    from fractions import Fraction

    from kuchka.dimensions import Dimension
    from kuchka.numeric import Numeric
    from kuchka.quantities.geometry.area import Area
    from kuchka.quantities.geometry.reciprocal_area import ReciprocalArea
    from kuchka.quantities.length import Length
    from kuchka.quantities.mechanics.power import Power
    from kuchka.quantities.proportion import Proportion
    from kuchka.quantities.thermal import TemperatureDelta
    from kuchka.quantities.thermodynamics.reciprocal_temperature import (
        ReciprocalTemperature,
    )
    from kuchka.quantities.thermodynamics.temperature_gradient import (
        TemperatureGradient,
    )
    from kuchka.quantities.thermodynamics.thermal_conductivity import (
        ThermalConductivity,
    )


class LengthTemperature(LinearQuantity):
    """The product of a length and a temperature difference, in metre-kelvin.

    This type exists to preserve dimensional closure when users regroup a formula.
    For example, a thermal conductivity is power divided by a length-temperature
    product, regardless of whether that product was formed explicitly or obtained
    from another equivalent expression.
    """

    dimension: ClassVar[Dimension] = LENGTH_TEMPERATURE
    __slots__ = ()

    # BEGIN GENERATED __mul__
    @overload
    def __mul__(self, other: Proportion) -> LengthTemperature: ...
    @overload
    def __mul__(self, other: ReciprocalArea) -> TemperatureGradient: ...
    @overload
    def __mul__(self, other: ReciprocalTemperature) -> Length: ...
    @overload
    def __mul__(self, other: ThermalConductivity) -> Power: ...
    @overload
    def __mul__(self, other: Numeric) -> LengthTemperature: ...
    @overload
    def __mul__(self, other: LinearQuantity | Numeric) -> LinearQuantity | Fraction: ...

    # END GENERATED

    @override
    def __mul__(self, other: LinearQuantity | Numeric) -> LinearQuantity | Fraction:
        return super().__mul__(other)

    # BEGIN GENERATED __truediv__
    @overload
    def __truediv__(self, other: Area) -> TemperatureGradient: ...
    @overload
    def __truediv__(self, other: Length) -> TemperatureDelta: ...
    @overload
    def __truediv__(self, other: LengthTemperature) -> Proportion: ...
    @overload
    def __truediv__(self, other: Proportion) -> LengthTemperature: ...
    @overload
    def __truediv__(self, other: TemperatureDelta) -> Length: ...
    @overload
    def __truediv__(self, other: TemperatureGradient) -> Area: ...
    @overload
    def __truediv__(self, other: Numeric) -> LengthTemperature: ...
    @overload
    def __truediv__(
        self, other: LinearQuantity | Numeric
    ) -> LinearQuantity | Fraction: ...

    # END GENERATED

    @override
    def __truediv__(self, other: LinearQuantity | Numeric) -> LinearQuantity | Fraction:
        return super().__truediv__(other)


_register(LENGTH_TEMPERATURE, LengthTemperature)

__all__ = ["LengthTemperature"]
