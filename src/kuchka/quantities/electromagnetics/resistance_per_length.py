"""ResistancePerLength: the resistance of a conductor for each unit of its length."""

from __future__ import annotations

from typing import TYPE_CHECKING
from typing import ClassVar
from typing import overload

from kuchka.dimensions import RESISTANCE_PER_LENGTH
from kuchka.internal.typing import override
from kuchka.quantities.base import LinearQuantity
from kuchka.quantities.base.registry import _register

if TYPE_CHECKING:
    from fractions import Fraction

    from kuchka.dimensions import Dimension
    from kuchka.numeric import Numeric
    from kuchka.quantities.current import Current
    from kuchka.quantities.electromagnetics.electric_field_strength import (
        ElectricFieldStrength,
    )
    from kuchka.quantities.electromagnetics.electrical_conductivity import (
        ElectricalConductivity,
    )
    from kuchka.quantities.electromagnetics.electrical_resistivity import (
        ElectricalResistivity,
    )
    from kuchka.quantities.electromagnetics.linear_charge_density import (
        LinearChargeDensity,
    )
    from kuchka.quantities.electromagnetics.magnetic_flux_density import (
        MagneticFluxDensity,
    )
    from kuchka.quantities.electromagnetics.permeability import Permeability
    from kuchka.quantities.electromagnetics.resistance import Resistance
    from kuchka.quantities.geometry.area import Area
    from kuchka.quantities.geometry.reciprocal_area import ReciprocalArea
    from kuchka.quantities.length import Length
    from kuchka.quantities.proportion import Proportion
    from kuchka.quantities.temporal import Frequency
    from kuchka.quantities.temporal import Time


class ResistancePerLength(LinearQuantity):
    """The resistance of a conductor for each unit of its length.

    The figure of a cable datasheet or a wire table.
    `ElectricalResistivity / Area` is a `ResistancePerLength`, and
    `ResistancePerLength * Length` is a `Resistance`, so the resistance of a conductor
    of uniform cross-section is its resistivity over the area, times the length.
    `ResistancePerLength * Current` is an `ElectricFieldStrength`: the voltage drop
    along each metre of the conductor.
    """

    dimension: ClassVar[Dimension] = RESISTANCE_PER_LENGTH
    __slots__ = ()

    # BEGIN GENERATED __mul__
    @overload
    def __mul__(self, other: Area) -> ElectricalResistivity: ...
    @overload
    def __mul__(self, other: Current) -> ElectricFieldStrength: ...
    @overload
    def __mul__(self, other: ElectricalConductivity) -> ReciprocalArea: ...
    @overload
    def __mul__(self, other: Length) -> Resistance: ...
    @overload
    def __mul__(self, other: LinearChargeDensity) -> MagneticFluxDensity: ...
    @overload
    def __mul__(self, other: Proportion) -> ResistancePerLength: ...
    @overload
    def __mul__(self, other: Time) -> Permeability: ...
    @overload
    def __mul__(self, other: Numeric) -> ResistancePerLength: ...
    @overload
    def __mul__(self, other: LinearQuantity | Numeric) -> LinearQuantity | Fraction: ...

    # END GENERATED

    @override
    def __mul__(self, other: LinearQuantity | Numeric) -> LinearQuantity | Fraction:
        return super().__mul__(other)

    # BEGIN GENERATED __truediv__
    @overload
    def __truediv__(self, other: ElectricalResistivity) -> ReciprocalArea: ...
    @overload
    def __truediv__(self, other: Frequency) -> Permeability: ...
    @overload
    def __truediv__(self, other: Permeability) -> Frequency: ...
    @overload
    def __truediv__(self, other: Proportion) -> ResistancePerLength: ...
    @overload
    def __truediv__(self, other: ReciprocalArea) -> ElectricalResistivity: ...
    @overload
    def __truediv__(self, other: ResistancePerLength) -> Proportion: ...
    @overload
    def __truediv__(self, other: Numeric) -> ResistancePerLength: ...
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


_register(RESISTANCE_PER_LENGTH, ResistancePerLength)

__all__ = ["ResistancePerLength"]
