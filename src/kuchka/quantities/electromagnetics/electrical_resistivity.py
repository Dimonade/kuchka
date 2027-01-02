"""ElectricalResistivity: how strongly a material opposes current."""

from __future__ import annotations

from typing import TYPE_CHECKING
from typing import ClassVar
from typing import overload

from kuchka.dimensions import ELECTRICAL_RESISTIVITY
from kuchka.internal.typing import override
from kuchka.quantities.base import LinearQuantity
from kuchka.quantities.base.registry import _register

if TYPE_CHECKING:
    from fractions import Fraction

    from kuchka.dimensions import Dimension
    from kuchka.numeric import Numeric
    from kuchka.quantities.electromagnetics.conductance import Conductance
    from kuchka.quantities.electromagnetics.current_density import CurrentDensity
    from kuchka.quantities.electromagnetics.electric_field_strength import (
        ElectricFieldStrength,
    )
    from kuchka.quantities.electromagnetics.electrical_conductivity import (
        ElectricalConductivity,
    )
    from kuchka.quantities.electromagnetics.inductance import Inductance
    from kuchka.quantities.electromagnetics.linear_charge_density import (
        LinearChargeDensity,
    )
    from kuchka.quantities.electromagnetics.magnetic_field_strength import (
        MagneticFieldStrength,
    )
    from kuchka.quantities.electromagnetics.magnetic_flux import MagneticFlux
    from kuchka.quantities.electromagnetics.magnetic_flux_density import (
        MagneticFluxDensity,
    )
    from kuchka.quantities.electromagnetics.permeability import Permeability
    from kuchka.quantities.electromagnetics.permittivity import Permittivity
    from kuchka.quantities.electromagnetics.resistance import Resistance
    from kuchka.quantities.electromagnetics.resistance_per_length import (
        ResistancePerLength,
    )
    from kuchka.quantities.electromagnetics.voltage import Voltage
    from kuchka.quantities.electromagnetics.volume_charge_density import (
        VolumeChargeDensity,
    )
    from kuchka.quantities.geometry.area import Area
    from kuchka.quantities.geometry.reciprocal_area import ReciprocalArea
    from kuchka.quantities.kinematics.velocity import Velocity
    from kuchka.quantities.length import Length
    from kuchka.quantities.mechanics.kinematic_viscosity import KinematicViscosity
    from kuchka.quantities.proportion import Proportion
    from kuchka.quantities.temporal import Time


class ElectricalResistivity(LinearQuantity):
    """How strongly a material opposes current, ρ: resistance times length.

    The local form of Ohm's law, `E = ρJ`, makes
    `ElectricFieldStrength / CurrentDensity` an `ElectricalResistivity`, and
    `ElectricalResistivity * CurrentDensity` an `ElectricFieldStrength`.
    `Resistance * Length` is an `ElectricalResistivity`, and
    `ElectricalResistivity / Length` a `Resistance`: the resistivity is the property of
    the material, and the resistance that of a conductor of a given shape.
    """  # noqa: RUF002 -- using the "rho" symbol.

    dimension: ClassVar[Dimension] = ELECTRICAL_RESISTIVITY
    __slots__ = ()

    # BEGIN GENERATED __mul__
    @overload
    def __mul__(self, other: Conductance) -> Length: ...
    @overload
    def __mul__(self, other: CurrentDensity) -> ElectricFieldStrength: ...
    @overload
    def __mul__(self, other: ElectricalConductivity) -> Fraction: ...
    @overload
    def __mul__(self, other: LinearChargeDensity) -> MagneticFlux: ...
    @overload
    def __mul__(self, other: MagneticFieldStrength) -> Voltage: ...
    @overload
    def __mul__(self, other: Permittivity) -> Time: ...
    @overload
    def __mul__(self, other: Proportion) -> ElectricalResistivity: ...
    @overload
    def __mul__(self, other: ReciprocalArea) -> ResistancePerLength: ...
    @overload
    def __mul__(self, other: VolumeChargeDensity) -> MagneticFluxDensity: ...
    @overload
    def __mul__(self, other: Numeric) -> ElectricalResistivity: ...
    @overload
    def __mul__(self, other: LinearQuantity | Numeric) -> LinearQuantity | Fraction: ...

    # END GENERATED

    @override
    def __mul__(self, other: LinearQuantity | Numeric) -> LinearQuantity | Fraction:
        return super().__mul__(other)

    # BEGIN GENERATED __truediv__
    @overload
    def __truediv__(self, other: Area) -> ResistancePerLength: ...
    @overload
    def __truediv__(self, other: ElectricalResistivity) -> Proportion: ...
    @overload
    def __truediv__(self, other: Inductance) -> Velocity: ...
    @overload
    def __truediv__(self, other: KinematicViscosity) -> Permeability: ...
    @overload
    def __truediv__(self, other: Length) -> Resistance: ...
    @overload
    def __truediv__(self, other: Permeability) -> KinematicViscosity: ...
    @overload
    def __truediv__(self, other: Proportion) -> ElectricalResistivity: ...
    @overload
    def __truediv__(self, other: Resistance) -> Length: ...
    @overload
    def __truediv__(self, other: ResistancePerLength) -> Area: ...
    @overload
    def __truediv__(self, other: Velocity) -> Inductance: ...
    @overload
    def __truediv__(self, other: Numeric) -> ElectricalResistivity: ...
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
    def __rtruediv__(self, other: Numeric) -> ElectricalConductivity: ...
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


_register(ELECTRICAL_RESISTIVITY, ElectricalResistivity)

__all__ = ["ElectricalResistivity"]
