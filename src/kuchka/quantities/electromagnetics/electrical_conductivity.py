"""ElectricalConductivity: how readily a material carries current."""

from __future__ import annotations

from typing import TYPE_CHECKING
from typing import ClassVar
from typing import overload

from kuchka.dimensions import ELECTRICAL_CONDUCTIVITY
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
    from kuchka.quantities.electromagnetics.electrical_resistivity import (
        ElectricalResistivity,
    )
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
    from kuchka.quantities.electromagnetics.permittivity import Permittivity
    from kuchka.quantities.electromagnetics.resistance_per_length import (
        ResistancePerLength,
    )
    from kuchka.quantities.electromagnetics.voltage import Voltage
    from kuchka.quantities.electromagnetics.volume_charge_density import (
        VolumeChargeDensity,
    )
    from kuchka.quantities.geometry.reciprocal_area import ReciprocalArea
    from kuchka.quantities.length import Length
    from kuchka.quantities.proportion import Proportion
    from kuchka.quantities.temporal import Frequency
    from kuchka.quantities.temporal import Time


class ElectricalConductivity(LinearQuantity):
    """How readily a material carries current, σ: conductance per length.

    The local form of Ohm's law, `J = σE`, makes
    `CurrentDensity / ElectricFieldStrength` an `ElectricalConductivity`, and
    `ElectricalConductivity * ElectricFieldStrength` a `CurrentDensity`.
    `ElectricalConductivity * Length` is a `Conductance`: the conductivity is the
    property of the material, and the conductance that of a conductor of a given shape.
    """  # noqa: RUF002 -- using the "sigma" symbol.

    dimension: ClassVar[Dimension] = ELECTRICAL_CONDUCTIVITY
    __slots__ = ()

    # BEGIN GENERATED __mul__
    @overload
    def __mul__(self, other: ElectricFieldStrength) -> CurrentDensity: ...
    @overload
    def __mul__(self, other: ElectricalResistivity) -> Fraction: ...
    @overload
    def __mul__(self, other: Length) -> Conductance: ...
    @overload
    def __mul__(self, other: MagneticFlux) -> LinearChargeDensity: ...
    @overload
    def __mul__(self, other: MagneticFluxDensity) -> VolumeChargeDensity: ...
    @overload
    def __mul__(self, other: Proportion) -> ElectricalConductivity: ...
    @overload
    def __mul__(self, other: ResistancePerLength) -> ReciprocalArea: ...
    @overload
    def __mul__(self, other: Time) -> Permittivity: ...
    @overload
    def __mul__(self, other: Voltage) -> MagneticFieldStrength: ...
    @overload
    def __mul__(self, other: Numeric) -> ElectricalConductivity: ...
    @overload
    def __mul__(self, other: LinearQuantity | Numeric) -> LinearQuantity | Fraction: ...

    # END GENERATED

    @override
    def __mul__(self, other: LinearQuantity | Numeric) -> LinearQuantity | Fraction:
        return super().__mul__(other)

    # BEGIN GENERATED __truediv__
    @overload
    def __truediv__(self, other: ElectricalConductivity) -> Proportion: ...
    @overload
    def __truediv__(self, other: Frequency) -> Permittivity: ...
    @overload
    def __truediv__(self, other: Permittivity) -> Frequency: ...
    @overload
    def __truediv__(self, other: Proportion) -> ElectricalConductivity: ...
    @overload
    def __truediv__(self, other: Numeric) -> ElectricalConductivity: ...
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
    def __rtruediv__(self, other: Numeric) -> ElectricalResistivity: ...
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


_register(ELECTRICAL_CONDUCTIVITY, ElectricalConductivity)

__all__ = ["ElectricalConductivity"]
