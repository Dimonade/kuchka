"""CurrentSquared: a current times a current."""

from __future__ import annotations

from typing import TYPE_CHECKING
from typing import ClassVar
from typing import overload

from kuchka.dimensions import CURRENT_SQUARED
from kuchka.internal.typing import override
from kuchka.quantities.base import LinearQuantity
from kuchka.quantities.base.registry import _register

if TYPE_CHECKING:
    from fractions import Fraction

    from kuchka.dimensions import Dimension
    from kuchka.numeric import Numeric
    from kuchka.quantities.current import Current
    from kuchka.quantities.electromagnetics.conductance import Conductance
    from kuchka.quantities.electromagnetics.inductance import Inductance
    from kuchka.quantities.electromagnetics.permeability import Permeability
    from kuchka.quantities.electromagnetics.resistance import Resistance
    from kuchka.quantities.mechanics.energy import Energy
    from kuchka.quantities.mechanics.force import Force
    from kuchka.quantities.mechanics.power import Power
    from kuchka.quantities.proportion import Proportion


class CurrentSquared(LinearQuantity):
    """A current times a current, in square amperes.

        dissipated = Ampere(10) * Ampere(10) * Ohm(2)   # a Power of 200 W

    It is the square the Joule heating of a conductor is written with, so the formula
    holds in any grouping of the factors: `CurrentSquared * Resistance` is a `Power`,
    `CurrentSquared / Conductance` is a `Power`, and `Power / Resistance` is a
    `CurrentSquared`.
    A power of a `Current` is a `CurrentSquared` for the exponent 2.
    """

    dimension: ClassVar[Dimension] = CURRENT_SQUARED
    __slots__ = ()

    # BEGIN GENERATED __mul__
    @overload
    def __mul__(self, other: Inductance) -> Energy: ...
    @overload
    def __mul__(self, other: Permeability) -> Force: ...
    @overload
    def __mul__(self, other: Proportion) -> CurrentSquared: ...
    @overload
    def __mul__(self, other: Resistance) -> Power: ...
    @overload
    def __mul__(self, other: Numeric) -> CurrentSquared: ...
    @overload
    def __mul__(self, other: LinearQuantity | Numeric) -> LinearQuantity | Fraction: ...

    # END GENERATED

    @override
    def __mul__(self, other: LinearQuantity | Numeric) -> LinearQuantity | Fraction:
        return super().__mul__(other)

    # BEGIN GENERATED __truediv__
    @overload
    def __truediv__(self, other: Conductance) -> Power: ...
    @overload
    def __truediv__(self, other: Current) -> Current: ...
    @overload
    def __truediv__(self, other: CurrentSquared) -> Proportion: ...
    @overload
    def __truediv__(self, other: Power) -> Conductance: ...
    @overload
    def __truediv__(self, other: Proportion) -> CurrentSquared: ...
    @overload
    def __truediv__(self, other: Numeric) -> CurrentSquared: ...
    @overload
    def __truediv__(
        self, other: LinearQuantity | Numeric
    ) -> LinearQuantity | Fraction: ...

    # END GENERATED

    @override
    def __truediv__(self, other: LinearQuantity | Numeric) -> LinearQuantity | Fraction:
        return super().__truediv__(other)

    # BEGIN GENERATED __rtruediv__
    # END GENERATED

    @override
    def __rtruediv__(
        self, other: LinearQuantity | Numeric
    ) -> LinearQuantity | Fraction:
        return super().__rtruediv__(other)


_register(CURRENT_SQUARED, CurrentSquared)

__all__ = ["CurrentSquared"]
