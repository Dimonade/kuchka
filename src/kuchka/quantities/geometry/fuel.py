"""FuelConsumption and FuelEconomy: fuel per distance, and distance per fuel.

The two are reciprocals: `1 / consumption` is an economy and back.
"""

from __future__ import annotations

from typing import TYPE_CHECKING
from typing import ClassVar
from typing import overload

from kuchka.dimensions import AREA
from kuchka.dimensions import RECIPROCAL_AREA
from kuchka.internal.typing import override
from kuchka.numeric import Numeric
from kuchka.numeric import exact_quotient
from kuchka.numeric import to_exact
from kuchka.quantities.base import LinearQuantity
from kuchka.quantities.base.registry import _register
from kuchka.quantities.base.registry import _register_reciprocal
from kuchka.quantities.base.registry import _result_unit
from kuchka.quantities.base.registry import _rule
from kuchka.quantities.geometry.area import Area
from kuchka.quantities.geometry.reciprocal_area import ReciprocalArea
from kuchka.quantities.geometry.volume import Volume
from kuchka.quantities.length import Length

if TYPE_CHECKING:
    from fractions import Fraction

    from kuchka.dimensions import Dimension
    from kuchka.quantities.proportion import Proportion


class FuelConsumption(LinearQuantity):
    """The fuel burnt per distance covered, such as `8 L/100 km`.

    A volume over a length has the dimension of an `Area`, and this is the role of
    `Area` that reads as fuel per distance.
    `consumption * distance` and `distance * consumption` are the `Volume` burnt, and
    `volume / consumption` is the range as a `Length`.
    `Volume / Length` is an `Area`, which `to_fuel_consumption()` reads as this type.
    """

    dimension: ClassVar[Dimension] = AREA
    __slots__ = ()

    # BEGIN GENERATED __mul__
    @overload
    def __mul__(self, other: FuelEconomy) -> Fraction: ...
    @overload
    def __mul__(self, other: Length) -> Volume: ...
    @overload
    def __mul__(self, other: Proportion) -> FuelConsumption: ...
    @overload
    def __mul__(self, other: Numeric) -> FuelConsumption: ...
    @overload
    def __mul__(self, other: LinearQuantity | Numeric) -> LinearQuantity | Fraction: ...

    # END GENERATED

    @override
    def __mul__(self, other: LinearQuantity | Numeric) -> LinearQuantity | Fraction:
        return super().__mul__(other)

    # BEGIN GENERATED __truediv__
    @overload
    def __truediv__(self, other: FuelConsumption) -> Proportion: ...
    @overload
    def __truediv__(self, other: Proportion) -> FuelConsumption: ...
    @overload
    def __truediv__(self, other: Numeric) -> FuelConsumption: ...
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
    def __rtruediv__(self, other: Numeric) -> FuelEconomy: ...
    @overload
    def __rtruediv__(
        self, other: LinearQuantity | Numeric
    ) -> LinearQuantity | Fraction: ...

    # END GENERATED

    @override
    def __rtruediv__(
        self, other: LinearQuantity | Numeric
    ) -> LinearQuantity | Fraction:
        if isinstance(other, Numeric):
            magnitude = exact_quotient(
                to_exact(other), self._magnitude, left=other, right=self
            )
            return FuelEconomy._make(magnitude, _result_unit(FuelEconomy))
        return NotImplemented

    def to_fuel_economy(self) -> FuelEconomy:
        """Return the distance covered per volume of fuel, the reciprocal.

        Raises `DivisionByZeroError` for a consumption of zero.
        """
        magnitude = exact_quotient(to_exact(1), self._magnitude, left=1, right=self)
        return FuelEconomy._make(magnitude, _result_unit(FuelEconomy))

    def to_area(self) -> Area:
        """View this consumption as the `Area` it is dimensionally."""
        return Area._make(self._magnitude, Area.canonical_unit)


class FuelEconomy(LinearQuantity):
    """The distance covered per volume of fuel, such as `15 km/L` or `36 mpg`.

    The role of `ReciprocalArea` that reads as distance per fuel.
    `economy * volume` is the range as a `Length`, and `distance / economy` the
    `Volume` burnt.
    `Length / Volume` is a `ReciprocalArea`, which `to_fuel_economy()` reads as this
    type.
    """

    dimension: ClassVar[Dimension] = RECIPROCAL_AREA
    __slots__ = ()

    # BEGIN GENERATED __mul__
    @overload
    def __mul__(self, other: FuelConsumption) -> Fraction: ...
    @overload
    def __mul__(self, other: Proportion) -> FuelEconomy: ...
    @overload
    def __mul__(self, other: Volume) -> Length: ...
    @overload
    def __mul__(self, other: Numeric) -> FuelEconomy: ...
    @overload
    def __mul__(self, other: LinearQuantity | Numeric) -> LinearQuantity | Fraction: ...

    # END GENERATED

    @override
    def __mul__(self, other: LinearQuantity | Numeric) -> LinearQuantity | Fraction:
        return super().__mul__(other)

    # BEGIN GENERATED __truediv__
    @overload
    def __truediv__(self, other: FuelEconomy) -> Proportion: ...
    @overload
    def __truediv__(self, other: Proportion) -> FuelEconomy: ...
    @overload
    def __truediv__(self, other: Numeric) -> FuelEconomy: ...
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
    def __rtruediv__(self, other: Numeric) -> FuelConsumption: ...
    @overload
    def __rtruediv__(
        self, other: LinearQuantity | Numeric
    ) -> LinearQuantity | Fraction: ...

    # END GENERATED

    @override
    def __rtruediv__(
        self, other: LinearQuantity | Numeric
    ) -> LinearQuantity | Fraction:
        if isinstance(other, Numeric):
            magnitude = exact_quotient(
                to_exact(other), self._magnitude, left=other, right=self
            )
            return FuelConsumption._make(magnitude, _result_unit(FuelConsumption))
        return NotImplemented

    def to_fuel_consumption(self) -> FuelConsumption:
        """Return the fuel burnt per distance, the reciprocal.

        Raises `DivisionByZeroError` for an economy of zero.
        """
        magnitude = exact_quotient(to_exact(1), self._magnitude, left=1, right=self)
        return FuelConsumption._make(magnitude, _result_unit(FuelConsumption))

    def to_reciprocal_area(self) -> ReciprocalArea:
        """View this economy as the `ReciprocalArea` it is dimensionally."""
        return ReciprocalArea._make(self._magnitude, ReciprocalArea.canonical_unit)


_register(AREA, FuelConsumption, specialisation_of=Area)
_register(RECIPROCAL_AREA, FuelEconomy, specialisation_of=ReciprocalArea)
_register_reciprocal(FuelConsumption, FuelEconomy)
_rule(FuelConsumption, "*", Length, Volume)
_rule(Volume, "/", FuelConsumption, Length)
_rule(FuelEconomy, "*", Volume, Length)
_rule(Length, "/", FuelEconomy, Volume)

__all__ = ["FuelConsumption", "FuelEconomy"]
