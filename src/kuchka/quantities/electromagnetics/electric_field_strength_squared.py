"""ElectricFieldStrengthSquared: an electric field strength times itself."""

from __future__ import annotations

from typing import TYPE_CHECKING
from typing import ClassVar
from typing import overload

from kuchka.dimensions import ELECTRIC_FIELD_STRENGTH_SQUARED
from kuchka.internal.typing import override
from kuchka.quantities.base import LinearQuantity
from kuchka.quantities.base.registry import _register
from kuchka.quantities.base.registry import _rule
from kuchka.quantities.electromagnetics.permittivity import Permittivity
from kuchka.quantities.mechanics.energy_density import EnergyDensity

if TYPE_CHECKING:
    from fractions import Fraction

    from kuchka.dimensions import Dimension
    from kuchka.numeric import Numeric
    from kuchka.quantities.electromagnetics.capacitance import Capacitance
    from kuchka.quantities.electromagnetics.conductance import Conductance
    from kuchka.quantities.electromagnetics.electric_field_strength import (
        ElectricFieldStrength,
    )
    from kuchka.quantities.electromagnetics.resistance import Resistance
    from kuchka.quantities.electromagnetics.voltage_squared import VoltageSquared
    from kuchka.quantities.geometry.area import Area
    from kuchka.quantities.geometry.reciprocal_area import ReciprocalArea
    from kuchka.quantities.mechanics.surface_tension import SurfaceTension
    from kuchka.quantities.proportion import Proportion
    from kuchka.quantities.thermodynamics.heat_flux import HeatFlux


class ElectricFieldStrengthSquared(LinearQuantity):
    """An electric field strength times itself, in square volts per square metre.

        density = 0.5 * permittivity * field * field   # an EnergyDensity

    It makes the formulas of an electric field hold in any grouping of the factors:
    `Permittivity * ElectricFieldStrengthSquared` is an `EnergyDensity`, twice the
    energy density of the field, which is `ε E² / 2`, and `Permittivity * E * E`,
    `E * E * Permittivity`, and `Permittivity * E ** 2` agree.
    `Conductance * ElectricFieldStrengthSquared` is a `HeatFlux`, twice the
    irradiance of a wave of that amplitude, and `ElectricFieldStrengthSquared * Area`
    is a `VoltageSquared`.
    A power of an `ElectricFieldStrength` is an `ElectricFieldStrengthSquared` for the
    exponent 2.
    """

    dimension: ClassVar[Dimension] = ELECTRIC_FIELD_STRENGTH_SQUARED
    __slots__ = ()

    # BEGIN GENERATED __mul__
    @overload
    def __mul__(self, other: Area) -> VoltageSquared: ...
    @overload
    def __mul__(self, other: Capacitance) -> SurfaceTension: ...
    @overload
    def __mul__(self, other: Conductance) -> HeatFlux: ...
    @overload
    def __mul__(self, other: Permittivity) -> EnergyDensity: ...
    @overload
    def __mul__(self, other: Proportion) -> ElectricFieldStrengthSquared: ...
    @overload
    def __mul__(self, other: Numeric) -> ElectricFieldStrengthSquared: ...
    @overload
    def __mul__(self, other: LinearQuantity | Numeric) -> LinearQuantity | Fraction: ...

    # END GENERATED

    @override
    def __mul__(self, other: LinearQuantity | Numeric) -> LinearQuantity | Fraction:
        return super().__mul__(other)

    # BEGIN GENERATED __truediv__
    @overload
    def __truediv__(self, other: ElectricFieldStrength) -> ElectricFieldStrength: ...
    @overload
    def __truediv__(self, other: ElectricFieldStrengthSquared) -> Proportion: ...
    @overload
    def __truediv__(self, other: HeatFlux) -> Resistance: ...
    @overload
    def __truediv__(self, other: Proportion) -> ElectricFieldStrengthSquared: ...
    @overload
    def __truediv__(self, other: ReciprocalArea) -> VoltageSquared: ...
    @overload
    def __truediv__(self, other: Resistance) -> HeatFlux: ...
    @overload
    def __truediv__(self, other: VoltageSquared) -> ReciprocalArea: ...
    @overload
    def __truediv__(self, other: Numeric) -> ElectricFieldStrengthSquared: ...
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


_register(ELECTRIC_FIELD_STRENGTH_SQUARED, ElectricFieldStrengthSquared)
_rule(Permittivity, "*", ElectricFieldStrengthSquared, EnergyDensity)

__all__ = ["ElectricFieldStrengthSquared"]
