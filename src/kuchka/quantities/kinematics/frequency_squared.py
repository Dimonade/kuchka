"""FrequencySquared: one over a time squared."""

from __future__ import annotations

from typing import TYPE_CHECKING
from typing import ClassVar
from typing import overload

from kuchka.dimensions import FREQUENCY_SQUARED
from kuchka.internal.typing import override
from kuchka.quantities.base import LinearQuantity
from kuchka.quantities.base.registry import _register
from kuchka.quantities.base.registry import _result_unit

if TYPE_CHECKING:
    from fractions import Fraction

    from kuchka.dimensions import Dimension
    from kuchka.numeric import Numeric
    from kuchka.quantities.angular import AngularDisplacement
    from kuchka.quantities.electromagnetics.magnetic_flux_density import (
        MagneticFluxDensity,
    )
    from kuchka.quantities.electromagnetics.specific_current import SpecificCurrent
    from kuchka.quantities.geometry.reciprocal_area import ReciprocalArea
    from kuchka.quantities.kinematics.acceleration import Acceleration
    from kuchka.quantities.kinematics.angular_acceleration import AngularAcceleration
    from kuchka.quantities.kinematics.angular_jerk import AngularJerk
    from kuchka.quantities.kinematics.angular_velocity import AngularVelocity
    from kuchka.quantities.kinematics.frequency_drift import FrequencyDrift
    from kuchka.quantities.kinematics.jerk import Jerk
    from kuchka.quantities.kinematics.snap import Snap
    from kuchka.quantities.kinematics.time_cubed import TimeCubed
    from kuchka.quantities.kinematics.time_fourth_power import TimeFourthPower
    from kuchka.quantities.kinematics.time_squared import TimeSquared
    from kuchka.quantities.kinematics.velocity import Velocity
    from kuchka.quantities.length import Length
    from kuchka.quantities.mass import Mass
    from kuchka.quantities.mechanics.first_moment_of_mass import FirstMomentOfMass
    from kuchka.quantities.mechanics.force import Force
    from kuchka.quantities.mechanics.kinematic_viscosity import KinematicViscosity
    from kuchka.quantities.mechanics.mass_flow_rate import MassFlowRate
    from kuchka.quantities.mechanics.specific_energy import SpecificEnergy
    from kuchka.quantities.mechanics.specific_power import SpecificPower
    from kuchka.quantities.mechanics.surface_tension import SurfaceTension
    from kuchka.quantities.mechanics.velocity_squared import VelocitySquared
    from kuchka.quantities.mechanics.volumetric_flow_rate import VolumetricFlowRate
    from kuchka.quantities.proportion import Proportion
    from kuchka.quantities.radiation.activity_concentration import ActivityConcentration
    from kuchka.quantities.radiation.specific_activity import SpecificActivity
    from kuchka.quantities.radiation.surface_activity import SurfaceActivity
    from kuchka.quantities.temporal import Frequency
    from kuchka.quantities.temporal import Time
    from kuchka.quantities.thermodynamics.heat_flux import HeatFlux


class FrequencySquared(LinearQuantity):
    """A frequency times a frequency, in reciprocal seconds squared (1/s²).

    The square of a natural frequency `k / m`, of a pendulum `g / L`, and a number
    divided by a `TimeSquared` are all this type.
    The rate of change of a frequency is its role `FrequencyDrift`.
    """

    dimension: ClassVar[Dimension] = FREQUENCY_SQUARED
    __slots__ = ()

    # BEGIN GENERATED __mul__
    @overload
    def __mul__(self, other: Acceleration) -> Snap: ...
    @overload
    def __mul__(self, other: AngularDisplacement) -> AngularAcceleration: ...
    @overload
    def __mul__(self, other: AngularVelocity) -> AngularJerk: ...
    @overload
    def __mul__(self, other: FirstMomentOfMass) -> Force: ...
    @overload
    def __mul__(self, other: KinematicViscosity) -> SpecificPower: ...
    @overload
    def __mul__(self, other: Length) -> Acceleration: ...
    @overload
    def __mul__(self, other: Mass) -> SurfaceTension: ...
    @overload
    def __mul__(self, other: MassFlowRate) -> HeatFlux: ...
    @overload
    def __mul__(self, other: Proportion) -> FrequencySquared: ...
    @overload
    def __mul__(self, other: Time) -> Frequency: ...
    @overload
    def __mul__(self, other: TimeCubed) -> Time: ...
    @overload
    def __mul__(self, other: TimeFourthPower) -> TimeSquared: ...
    @overload
    def __mul__(self, other: TimeSquared) -> Fraction: ...
    @overload
    def __mul__(self, other: Velocity) -> Jerk: ...
    @overload
    def __mul__(self, other: Numeric) -> FrequencySquared: ...
    @overload
    def __mul__(self, other: LinearQuantity | Numeric) -> LinearQuantity | Fraction: ...

    # END GENERATED

    @override
    def __mul__(self, other: LinearQuantity | Numeric) -> LinearQuantity | Fraction:
        return super().__mul__(other)

    # BEGIN GENERATED __truediv__
    @overload
    def __truediv__(self, other: ActivityConcentration) -> VolumetricFlowRate: ...
    @overload
    def __truediv__(self, other: Frequency) -> Frequency: ...
    @overload
    def __truediv__(self, other: FrequencySquared) -> Proportion: ...
    @overload
    def __truediv__(self, other: KinematicViscosity) -> SurfaceActivity: ...
    @overload
    def __truediv__(self, other: MagneticFluxDensity) -> SpecificCurrent: ...
    @overload
    def __truediv__(self, other: MassFlowRate) -> SpecificActivity: ...
    @overload
    def __truediv__(self, other: Proportion) -> FrequencySquared: ...
    @overload
    def __truediv__(self, other: SpecificActivity) -> MassFlowRate: ...
    @overload
    def __truediv__(self, other: SpecificCurrent) -> MagneticFluxDensity: ...
    @overload
    def __truediv__(self, other: SpecificEnergy) -> ReciprocalArea: ...
    @overload
    def __truediv__(self, other: SurfaceActivity) -> KinematicViscosity: ...
    @overload
    def __truediv__(self, other: VelocitySquared) -> ReciprocalArea: ...
    @overload
    def __truediv__(self, other: VolumetricFlowRate) -> ActivityConcentration: ...
    @overload
    def __truediv__(self, other: Numeric) -> FrequencySquared: ...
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
    def __rtruediv__(self, other: Numeric) -> TimeSquared: ...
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

    def to_frequency_drift(self) -> FrequencyDrift:
        """Read this as a rate of change of a frequency, shown in Hz/s."""
        from kuchka.quantities.kinematics.frequency_drift import FrequencyDrift  # noqa: PLC0415

        return FrequencyDrift._make(self._magnitude, _result_unit(FrequencyDrift))


_register(FREQUENCY_SQUARED, FrequencySquared)

__all__ = ["FrequencySquared"]
