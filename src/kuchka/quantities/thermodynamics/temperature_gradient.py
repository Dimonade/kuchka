"""TemperatureGradient: how fast a temperature changes with distance."""

from __future__ import annotations

from typing import TYPE_CHECKING
from typing import ClassVar
from typing import overload

from kuchka.dimensions import TEMPERATURE_GRADIENT
from kuchka.internal.typing import override
from kuchka.quantities.base import LinearQuantity
from kuchka.quantities.base.registry import _register

if TYPE_CHECKING:
    from fractions import Fraction

    from kuchka.dimensions import Dimension
    from kuchka.numeric import Numeric
    from kuchka.quantities.geometry.area import Area
    from kuchka.quantities.geometry.reciprocal_area import ReciprocalArea
    from kuchka.quantities.kinematics.acceleration import Acceleration
    from kuchka.quantities.kinematics.velocity import Velocity
    from kuchka.quantities.length import Length
    from kuchka.quantities.mechanics.force import Force
    from kuchka.quantities.proportion import Proportion
    from kuchka.quantities.thermal import TemperatureDelta
    from kuchka.quantities.thermodynamics.heat_capacity import HeatCapacity
    from kuchka.quantities.thermodynamics.heat_flux import HeatFlux
    from kuchka.quantities.thermodynamics.heating_rate import HeatingRate
    from kuchka.quantities.thermodynamics.length_temperature import LengthTemperature
    from kuchka.quantities.thermodynamics.specific_heat_capacity import (
        SpecificHeatCapacity,
    )
    from kuchka.quantities.thermodynamics.thermal_conductivity import (
        ThermalConductivity,
    )


class TemperatureGradient(LinearQuantity):
    """How fast a temperature changes with distance: kelvin or degrees per length.

        wall = DeltaKelvin(20) / Metre(0.1)   # a TemperatureGradient of 200 K/m
        flux = WattPerMetreKelvin(0.035) * wall   # a HeatFlux of 7 W/m²

    It is the quotient `TemperatureDelta / Length`, and `TemperatureGradient * Length`
    is a `TemperatureDelta`.
    Fourier's law links it to the heat flux: `ThermalConductivity * TemperatureGradient`
    is a `HeatFlux`, and `HeatFlux / ThermalConductivity` is a `TemperatureGradient`.
    Heat flows against the gradient, and a quantity keeps no direction, so a gradient
    and a heat flux are magnitudes and the law reads `q = k * |gradT|`.
    """

    dimension: ClassVar[Dimension] = TEMPERATURE_GRADIENT
    __slots__ = ()

    # BEGIN GENERATED __mul__
    @overload
    def __mul__(self, other: Area) -> LengthTemperature: ...
    @overload
    def __mul__(self, other: HeatCapacity) -> Force: ...
    @overload
    def __mul__(self, other: Length) -> TemperatureDelta: ...
    @overload
    def __mul__(self, other: Proportion) -> TemperatureGradient: ...
    @overload
    def __mul__(self, other: SpecificHeatCapacity) -> Acceleration: ...
    @overload
    def __mul__(self, other: ThermalConductivity) -> HeatFlux: ...
    @overload
    def __mul__(self, other: Velocity) -> HeatingRate: ...
    @overload
    def __mul__(self, other: Numeric) -> TemperatureGradient: ...
    @overload
    def __mul__(self, other: LinearQuantity | Numeric) -> LinearQuantity | Fraction: ...

    # END GENERATED

    @override
    def __mul__(self, other: LinearQuantity | Numeric) -> LinearQuantity | Fraction:
        return super().__mul__(other)

    # BEGIN GENERATED __truediv__
    @overload
    def __truediv__(self, other: LengthTemperature) -> ReciprocalArea: ...
    @overload
    def __truediv__(self, other: Proportion) -> TemperatureGradient: ...
    @overload
    def __truediv__(self, other: ReciprocalArea) -> LengthTemperature: ...
    @overload
    def __truediv__(self, other: TemperatureGradient) -> Proportion: ...
    @overload
    def __truediv__(self, other: Numeric) -> TemperatureGradient: ...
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


_register(TEMPERATURE_GRADIENT, TemperatureGradient)

__all__ = ["TemperatureGradient"]
