"""TemperatureDelta and Temperature: linear and affine parts of thermal measurement.

A gap of N degrees can be added, subtracted, and scaled the same way a voltage or a
current can: "the gap doubled" is physically meaningful in a way "the temperature
doubled" is not.
That is what makes :class:`TemperatureDelta` an ordinary
:class:`~kuchka.quantities.base.LinearQuantity`, sitting alongside Voltage and Current,
while :class:`Temperature` is a :class:`~kuchka.quantities.base.AffineQuantity`
instead -- see that class's docstring for the operations a point on a scale supports
and the ones it deliberately omits, and why.

This module treats Kelvin, Celsius, and Fahrenheit identically:
all three construct the same ``Temperature`` type, and none supports scalar
multiplication, even though "2 x 300 K" has a defensible thermodynamic reading that
"2 x 20 degC" does not.
Giving Kelvin its own multiplicable type would be a reasonable extension for a use case
built around thermodynamic scaling, but it is out of scope for the device-engineering
vocabulary this library currently targets.
"""

from __future__ import annotations

from fractions import Fraction
from typing import TYPE_CHECKING
from typing import ClassVar
from typing import overload

from kuchka.dimensions import TEMPERATURE_DELTA
from kuchka.errors import InvalidMeasurementError
from kuchka.internal.typing import override
from kuchka.quantities.base import AffineQuantity
from kuchka.quantities.base import LinearQuantity
from kuchka.quantities.base.registry import _register

if TYPE_CHECKING:
    from kuchka.dimensions import Dimension
    from kuchka.numeric import Numeric
    from kuchka.quantities.chemistry.molar_energy import MolarEnergy
    from kuchka.quantities.chemistry.molar_heat_capacity import MolarHeatCapacity
    from kuchka.quantities.length import Length
    from kuchka.quantities.mechanics.energy import Energy
    from kuchka.quantities.mechanics.power import Power
    from kuchka.quantities.mechanics.specific_energy import SpecificEnergy
    from kuchka.quantities.proportion import Proportion
    from kuchka.quantities.temporal import Frequency
    from kuchka.quantities.temporal import Time
    from kuchka.quantities.thermodynamics.heat_capacity import HeatCapacity
    from kuchka.quantities.thermodynamics.heating_rate import HeatingRate
    from kuchka.quantities.thermodynamics.length_temperature import LengthTemperature
    from kuchka.quantities.thermodynamics.reciprocal_temperature import (
        ReciprocalTemperature,
    )
    from kuchka.quantities.thermodynamics.specific_heat_capacity import (
        SpecificHeatCapacity,
    )
    from kuchka.quantities.thermodynamics.temperature_gradient import (
        TemperatureGradient,
    )
    from kuchka.quantities.thermodynamics.thermal_conductance import ThermalConductance
    from kuchka.quantities.thermodynamics.thermal_resistance import ThermalResistance


class TemperatureDelta(LinearQuantity):
    """A difference between two temperatures, e.g. a tolerance band."""

    dimension: ClassVar[Dimension] = TEMPERATURE_DELTA
    __slots__ = ()

    # BEGIN GENERATED __mul__
    @overload
    def __mul__(self, other: Frequency) -> HeatingRate: ...
    @overload
    def __mul__(self, other: HeatCapacity) -> Energy: ...
    @overload
    def __mul__(self, other: Length) -> LengthTemperature: ...
    @overload
    def __mul__(self, other: MolarHeatCapacity) -> MolarEnergy: ...
    @overload
    def __mul__(self, other: Proportion) -> TemperatureDelta: ...
    @overload
    def __mul__(self, other: ReciprocalTemperature) -> Fraction: ...
    @overload
    def __mul__(self, other: SpecificHeatCapacity) -> SpecificEnergy: ...
    @overload
    def __mul__(self, other: ThermalConductance) -> Power: ...
    @overload
    def __mul__(self, other: Numeric) -> TemperatureDelta: ...
    @overload
    def __mul__(self, other: LinearQuantity | Numeric) -> LinearQuantity | Fraction: ...

    # END GENERATED

    @override
    def __mul__(self, other: LinearQuantity | Numeric) -> LinearQuantity | Fraction:
        return super().__mul__(other)

    # BEGIN GENERATED __truediv__
    @overload
    def __truediv__(self, other: HeatingRate) -> Time: ...
    @overload
    def __truediv__(self, other: Length) -> TemperatureGradient: ...
    @overload
    def __truediv__(self, other: Power) -> ThermalResistance: ...
    @overload
    def __truediv__(self, other: Proportion) -> TemperatureDelta: ...
    @overload
    def __truediv__(self, other: TemperatureDelta) -> Proportion: ...
    @overload
    def __truediv__(self, other: TemperatureGradient) -> Length: ...
    @overload
    def __truediv__(self, other: ThermalResistance) -> Power: ...
    @overload
    def __truediv__(self, other: Time) -> HeatingRate: ...
    @overload
    def __truediv__(self, other: Numeric) -> TemperatureDelta: ...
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
    def __rtruediv__(self, other: Numeric) -> ReciprocalTemperature: ...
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


_register(TEMPERATURE_DELTA, TemperatureDelta)


class Temperature(AffineQuantity[TemperatureDelta]):
    """An absolute thermodynamic temperature reading.

    Supports the operations that are physically meaningful for a point on an affine
    scale: comparison, subtracting another ``Temperature`` to get a
    ``TemperatureDelta``, and shifting by a ``TemperatureDelta``.

    See :class:`~kuchka.quantities.base.AffineQuantity` for the operations this
    deliberately omits, and why. `__add__`/`__sub__` are not restated here at all --
    parametrizing `AffineQuantity` with `TemperatureDelta` above is what gives this
    class its precise arithmetic signature (`TemperatureDelta -> Temperature`,
    `Temperature -> TemperatureDelta`) by inheritance alone.

    A reading below absolute zero (0 K) is rejected at construction:
    ordinary thermodynamic temperature has a hard lower bound, and this vocabulary
    targets device-engineering measurements, not the negative-thermodynamic-temperature
    regime physics reserves for specific bounded-spectrum systems
    (population inversions, certain spin systems).

    NOTE: A future release could add a distinct, explicitly-named quantity for that
    regime; this type stays restricted to ordinary readings.
    """

    dimension: ClassVar[Dimension] = TEMPERATURE_DELTA
    _delta_type: ClassVar[type[LinearQuantity]] = TemperatureDelta
    _conversion_target_hint: ClassVar[str] = (
        "a temperature unit such as Kelvin, Celsius, or Fahrenheit"
    )
    __slots__ = ()

    @classmethod
    @override
    def _validate(cls, magnitude: object, display_unit: object) -> None:
        """Validate the pair, and reject a reading below absolute zero (0 K)."""
        super()._validate(magnitude, display_unit)
        if isinstance(magnitude, Fraction) and magnitude < 0:
            msg = (
                f"cannot construct a Temperature of {float(magnitude)} K: physical "
                "temperature cannot be below absolute zero (0 K)."
            )
            raise InvalidMeasurementError(msg)

    @property
    def kelvin(self) -> Fraction:
        """Magnitude expressed in Kelvin, this type's canonical unit."""
        return self._magnitude


_register(TEMPERATURE_DELTA, Temperature)

__all__ = ["Temperature", "TemperatureDelta"]
