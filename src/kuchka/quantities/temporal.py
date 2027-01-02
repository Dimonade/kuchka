"""Time and Frequency, plus the domain vocabulary that shares their dimensions.

`Time` (T¹) and `Frequency` (T⁻¹) are the SI-general pair:
they are the types the dimension registry hands back for any arithmetic that produces
a plain span or a plain rate, the same role `Voltage` plays for M L² T⁻³ I⁻¹.

`Time` is a span: a sample period, a timeout, or a duration between two readings.
`.to_sampling_period()` and `.to_instant()` read that same span as a different kind of
quantity, at whatever prefix it was already constructed with:

    period = Microsecond(2).to_sampling_period()
    reading = Second(1_700_000_000).to_instant()

`Instant` is the point-in-time counterpart to `Time`, the same affine relationship
`Temperature` has to `TemperatureDelta`:

    later = reading + Second(42)   # -> Instant
    later - reading                # -> Time(42)

`SamplingPeriod` and `SampleRate` are specialisations of `Time` and `Frequency`, a
second pair sharing the same two dimensions:
a sample period genuinely is the reciprocal of a sample rate, so they convert into each
other directly, without going through `Frequency`.
`BaudRate` is a specialisation of `Frequency` too, with no reciprocal partner, and
therefore is not given one:
baud is a rate of symbols, not of bits or of seconds, so a default numeric equivalence
with `Frequency` would be right only by coincidence, for any signal encoding more or
less than one bit per symbol.

See `_DIMENSION_REGISTRY`'s docstring for why only `Time` and `Frequency` are the
principal kinds of their dimensions, and `LinearQuantity.__rtruediv__` for how
`1 / SamplingPeriod(...)` is kept from silently answering with the wrong sibling type.
"""

from __future__ import annotations

from typing import TYPE_CHECKING
from typing import ClassVar
from typing import Literal
from typing import Protocol
from typing import Self
from typing import overload
from typing import runtime_checkable

from kuchka.dimensions import FREQUENCY
from kuchka.dimensions import TIME
from kuchka.internal.typing import override
from kuchka.numeric import Numeric
from kuchka.numeric import to_exact
from kuchka.quantities.base import AffineQuantity
from kuchka.quantities.base import LinearQuantity
from kuchka.quantities.base.registry import _register
from kuchka.quantities.base.registry import _register_count
from kuchka.quantities.base.registry import _register_reciprocal

if TYPE_CHECKING:
    from fractions import Fraction

    from kuchka.dimensions import Dimension
    from kuchka.quantities.amount import AmountOfSubstance
    from kuchka.quantities.angular import AngularDisplacement
    from kuchka.quantities.base.units import UnitDef
    from kuchka.quantities.chemistry.entities_per_amount import EntitiesPerAmount
    from kuchka.quantities.chemistry.molar_flow_rate import MolarFlowRate
    from kuchka.quantities.current import Current
    from kuchka.quantities.electromagnetics.capacitance import Capacitance
    from kuchka.quantities.electromagnetics.charge import Charge
    from kuchka.quantities.electromagnetics.conductance import Conductance
    from kuchka.quantities.electromagnetics.current_density import CurrentDensity
    from kuchka.quantities.electromagnetics.electrical_conductivity import (
        ElectricalConductivity,
    )
    from kuchka.quantities.electromagnetics.electrical_resistivity import (
        ElectricalResistivity,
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
    from kuchka.quantities.electromagnetics.specific_charge import SpecificCharge
    from kuchka.quantities.electromagnetics.specific_current import SpecificCurrent
    from kuchka.quantities.electromagnetics.surface_charge_density import (
        SurfaceChargeDensity,
    )
    from kuchka.quantities.electromagnetics.voltage import Voltage
    from kuchka.quantities.geometry.area import Area
    from kuchka.quantities.geometry.reciprocal_area import ReciprocalArea
    from kuchka.quantities.geometry.volume import Volume
    from kuchka.quantities.information.data import Data
    from kuchka.quantities.information.data_rate import DataRate
    from kuchka.quantities.kinematics.acceleration import Acceleration
    from kuchka.quantities.kinematics.angular_acceleration import AngularAcceleration
    from kuchka.quantities.kinematics.angular_jerk import AngularJerk
    from kuchka.quantities.kinematics.angular_velocity import AngularVelocity
    from kuchka.quantities.kinematics.frequency_drift import FrequencyDrift
    from kuchka.quantities.kinematics.frequency_squared import FrequencySquared
    from kuchka.quantities.kinematics.jerk import Jerk
    from kuchka.quantities.kinematics.snap import Snap
    from kuchka.quantities.kinematics.time_cubed import TimeCubed
    from kuchka.quantities.kinematics.time_fourth_power import TimeFourthPower
    from kuchka.quantities.kinematics.time_squared import TimeSquared
    from kuchka.quantities.kinematics.velocity import Velocity
    from kuchka.quantities.length import Length
    from kuchka.quantities.mass import Mass
    from kuchka.quantities.mechanics.angular_momentum import AngularMomentum
    from kuchka.quantities.mechanics.dynamic_viscosity import DynamicViscosity
    from kuchka.quantities.mechanics.energy import Energy
    from kuchka.quantities.mechanics.energy_density import EnergyDensity
    from kuchka.quantities.mechanics.first_moment_of_mass import FirstMomentOfMass
    from kuchka.quantities.mechanics.fluence import Fluence
    from kuchka.quantities.mechanics.force import Force
    from kuchka.quantities.mechanics.impulse import Impulse
    from kuchka.quantities.mechanics.kinematic_viscosity import KinematicViscosity
    from kuchka.quantities.mechanics.mass_flow_rate import MassFlowRate
    from kuchka.quantities.mechanics.momentum import Momentum
    from kuchka.quantities.mechanics.power import Power
    from kuchka.quantities.mechanics.pressure import Pressure
    from kuchka.quantities.mechanics.pressure import Stress
    from kuchka.quantities.mechanics.specific_energy import SpecificEnergy
    from kuchka.quantities.mechanics.specific_power import SpecificPower
    from kuchka.quantities.mechanics.surface_tension import SurfaceTension
    from kuchka.quantities.mechanics.torque import Torque
    from kuchka.quantities.mechanics.velocity_squared import VelocitySquared
    from kuchka.quantities.mechanics.volumetric_flow_rate import VolumetricFlowRate
    from kuchka.quantities.photometry.illuminance import Illuminance
    from kuchka.quantities.photometry.luminous_energy import LuminousEnergy
    from kuchka.quantities.photometry.luminous_exposure import LuminousExposure
    from kuchka.quantities.photometry.luminous_flux import LuminousFlux
    from kuchka.quantities.proportion import Proportion
    from kuchka.quantities.radiation.absorbed_dose import AbsorbedDose
    from kuchka.quantities.radiation.absorbed_dose_rate import AbsorbedDoseRate
    from kuchka.quantities.radiation.activity_concentration import ActivityConcentration
    from kuchka.quantities.radiation.equivalent_dose import EquivalentDose
    from kuchka.quantities.radiation.equivalent_dose_rate import EquivalentDoseRate
    from kuchka.quantities.radiation.exposure import Exposure
    from kuchka.quantities.radiation.exposure_rate import ExposureRate
    from kuchka.quantities.radiation.specific_activity import SpecificActivity
    from kuchka.quantities.radiation.surface_activity import SurfaceActivity
    from kuchka.quantities.thermal import TemperatureDelta
    from kuchka.quantities.thermodynamics.heat_capacity import HeatCapacity
    from kuchka.quantities.thermodynamics.heat_flux import HeatFlux
    from kuchka.quantities.thermodynamics.heating_rate import HeatingRate
    from kuchka.quantities.thermodynamics.reciprocal_temperature import (
        ReciprocalTemperature,
    )
    from kuchka.quantities.thermodynamics.thermal_conductance import ThermalConductance
    from kuchka.quantities.thermodynamics.thermal_resistance import ThermalResistance


class Time(LinearQuantity):
    """A span of time: a duration, a timeout, an interval between readings."""

    dimension: ClassVar[Dimension] = TIME
    _clock_units: ClassVar[tuple[UnitDef, ...]]
    __slots__ = ()

    def clock_parts(self) -> tuple[Self, ...]:
        """Split this span into whole days, hours, minutes, seconds, and smaller units.

        The parts are given from the largest unit to the smallest: the day, the hour,
        the minute, the second, the millisecond, the microsecond, the nanosecond, the
        picosecond, and the femtosecond.
        Each unit but the femtosecond takes as many whole counts as fit in what is
        left, and the femtosecond takes the exact remainder, which can be a fraction of
        a femtosecond.
        A unit with a count of zero is left out, every part has the sign of the span,
        and the parts add up to the span exactly.

        A day is exactly 86 400 s, so the split holds no calendar: a span of 25 hours
        is a day and an hour, and a longer span is a count of days.

        Returns
        -------
        tuple[Self, ...]
            The non-zero parts, largest unit first, or this span itself when it is
            zero.

        Examples
        --------
        A build that ran for 5 025 500 ms reads as hours, minutes, and seconds in a log:

        >>> from kuchka import Millisecond
        >>> parts = Millisecond(5_025_500).clock_parts()
        >>> parts
        (1 h, 23 min, 45 s, 500 ms)
        >>> " ".join(map(str, parts))
        '1 h 23 min 45 s 500 ms'

        A server that has been up for 100 000 s has been up for a day and a bit:

        >>> from kuchka import Second
        >>> " ".join(map(str, Second(100_000).clock_parts()))
        '1 d 3 h 46 min 40 s'

        The parts add up to the span exactly, down to a single picosecond:

        >>> from kuchka import Picosecond
        >>> span = Picosecond(10**12 + 1)
        >>> span.clock_parts()
        (1 s, 1 ps)
        >>> sum(span.clock_parts(), start=Second(0)) == span
        True

        A task that is 90 s late is a negative span, and each of its parts is negative:

        >>> Second(-90).clock_parts()
        (-1 min, -30 s)

        """
        return self._split(self._clock_units)

    # BEGIN GENERATED __mul__
    @overload  # type: ignore[performance-limit, unused-ignore]
    def __mul__(self, other: AbsorbedDoseRate) -> AbsorbedDose: ...
    @overload
    def __mul__(self, other: Acceleration) -> Velocity: ...
    @overload
    def __mul__(self, other: AngularAcceleration) -> AngularVelocity: ...
    @overload
    def __mul__(self, other: AngularJerk) -> AngularAcceleration: ...
    @overload
    def __mul__(self, other: AngularVelocity) -> AngularDisplacement: ...
    @overload
    def __mul__(self, other: BaudRate) -> Fraction: ...
    @overload
    def __mul__(self, other: Conductance) -> Capacitance: ...
    @overload
    def __mul__(self, other: Current) -> Charge: ...
    @overload
    def __mul__(self, other: CurrentDensity) -> SurfaceChargeDensity: ...
    @overload
    def __mul__(self, other: DataRate) -> Data: ...
    @overload
    def __mul__(self, other: ElectricalConductivity) -> Permittivity: ...
    @overload
    def __mul__(self, other: EnergyDensity) -> DynamicViscosity: ...
    @overload
    def __mul__(self, other: EquivalentDoseRate) -> EquivalentDose: ...
    @overload
    def __mul__(self, other: ExposureRate) -> Exposure: ...
    @overload
    def __mul__(self, other: Force) -> Impulse: ...
    @overload
    def __mul__(self, other: Frequency) -> Fraction: ...
    @overload
    def __mul__(self, other: FrequencyDrift) -> Frequency: ...
    @overload
    def __mul__(self, other: FrequencySquared) -> Frequency: ...
    @overload
    def __mul__(self, other: HeatFlux) -> Fluence: ...
    @overload
    def __mul__(self, other: HeatingRate) -> TemperatureDelta: ...
    @overload
    def __mul__(self, other: Illuminance) -> LuminousExposure: ...
    @overload
    def __mul__(self, other: Impulse) -> FirstMomentOfMass: ...
    @overload
    def __mul__(self, other: Jerk) -> Acceleration: ...
    @overload
    def __mul__(self, other: KinematicViscosity) -> Area: ...
    @overload
    def __mul__(self, other: LuminousFlux) -> LuminousEnergy: ...
    @overload
    def __mul__(self, other: MagneticFieldStrength) -> LinearChargeDensity: ...
    @overload
    def __mul__(self, other: MassFlowRate) -> Mass: ...
    @overload
    def __mul__(self, other: MolarFlowRate) -> AmountOfSubstance: ...
    @overload
    def __mul__(self, other: Momentum) -> FirstMomentOfMass: ...
    @overload
    def __mul__(self, other: Power) -> Energy: ...
    @overload
    def __mul__(self, other: Pressure) -> DynamicViscosity: ...
    @overload
    def __mul__(self, other: Proportion) -> Time: ...
    @overload
    def __mul__(self, other: Resistance) -> Inductance: ...
    @overload
    def __mul__(self, other: ResistancePerLength) -> Permeability: ...
    @overload
    def __mul__(self, other: SampleRate) -> Fraction: ...
    @overload
    def __mul__(self, other: Snap) -> Jerk: ...
    @overload
    def __mul__(self, other: SpecificCurrent) -> SpecificCharge: ...
    @overload
    def __mul__(self, other: SpecificEnergy) -> KinematicViscosity: ...
    @overload
    def __mul__(self, other: SpecificPower) -> SpecificEnergy: ...
    @overload
    def __mul__(self, other: Stress) -> DynamicViscosity: ...
    @overload
    def __mul__(self, other: SurfaceActivity) -> ReciprocalArea: ...
    @overload
    def __mul__(self, other: SurfaceTension) -> MassFlowRate: ...
    @overload
    def __mul__(self, other: ThermalConductance) -> HeatCapacity: ...
    @overload
    def __mul__(self, other: Time) -> TimeSquared: ...
    @overload
    def __mul__(self, other: TimeCubed) -> TimeFourthPower: ...
    @overload
    def __mul__(self, other: TimeSquared) -> TimeCubed: ...
    @overload
    def __mul__(self, other: Torque) -> AngularMomentum: ...
    @overload
    def __mul__(self, other: Velocity) -> Length: ...
    @overload
    def __mul__(self, other: VelocitySquared) -> KinematicViscosity: ...
    @overload
    def __mul__(self, other: Voltage) -> MagneticFlux: ...
    @overload
    def __mul__(self, other: VolumetricFlowRate) -> Volume: ...
    @overload
    def __mul__(self, other: Numeric) -> Time: ...
    @overload
    def __mul__(self, other: LinearQuantity | Numeric) -> LinearQuantity | Fraction: ...

    # END GENERATED

    @override
    def __mul__(self, other: LinearQuantity | Numeric) -> LinearQuantity | Fraction:
        return super().__mul__(other)

    # BEGIN GENERATED __truediv__
    @overload
    def __truediv__(self, other: Capacitance) -> Resistance: ...
    @overload
    def __truediv__(self, other: Conductance) -> Inductance: ...
    @overload
    def __truediv__(self, other: ElectricalResistivity) -> Permittivity: ...
    @overload
    def __truediv__(self, other: Frequency) -> TimeSquared: ...
    @overload
    def __truediv__(self, other: FrequencySquared) -> TimeCubed: ...
    @overload
    def __truediv__(self, other: HeatCapacity) -> ThermalResistance: ...
    @overload
    def __truediv__(self, other: Inductance) -> Conductance: ...
    @overload
    def __truediv__(self, other: Permittivity) -> ElectricalResistivity: ...
    @overload
    def __truediv__(self, other: Proportion) -> Time: ...
    @overload
    def __truediv__(self, other: Resistance) -> Capacitance: ...
    @overload
    def __truediv__(self, other: ThermalResistance) -> HeatCapacity: ...
    @overload
    def __truediv__(self, other: Time) -> Proportion: ...
    @overload
    def __truediv__(self, other: TimeCubed) -> FrequencySquared: ...
    @overload
    def __truediv__(self, other: TimeSquared) -> Frequency: ...
    @overload
    def __truediv__(self, other: Numeric) -> Time: ...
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
    def __rtruediv__(self, other: Numeric) -> Frequency: ...
    @overload
    def __rtruediv__(
        self, other: LinearQuantity | Numeric
    ) -> LinearQuantity | Fraction: ...

    # END GENERATED

    @override
    def __rtruediv__(
        self, other: LinearQuantity | Numeric
    ) -> LinearQuantity | Fraction:
        # NOTE: `Time` is the registered T¹ type, so the base implementation's
        # canonical-type guard passes and this reaches `Frequency` through
        # ordinary dimension algebra -- no override of the runtime logic needed, only
        # of the static signature.
        return super().__rtruediv__(other)

    def to_sampling_period(self) -> SamplingPeriod:
        """View a span as a `SamplingPeriod`, e.g. for use as `SampleRate` reciprocal.

            period = Millisecond(2).to_sampling_period()
            rate = 1 / period   # -> `SampleRate`

        `SamplingPeriod` shares `Time`'s own coordinate units.
        Display unit carries through.
        """
        return SamplingPeriod._make(self._magnitude, self._display_unit)

    def to_instant(self) -> Instant:
        """View this span as an `Instant` that many seconds from wherever zero is.

            reading = Second(1_700_000_000).to_instant()
            later = reading + Millisecond(500)   # -> Instant

        `Second`, `Millisecond`, `Microsecond`, `Minute`, and `Hour` all work here --
        `Hour(1).to_instant()` is the instant one hour past whatever the caller treats
        as zero, the same way `Kelvin(0)` is a `Temperature` reading, not a unit of
        its own.
        """
        return Instant._make(self._magnitude, Instant.canonical_unit)

    # BEGIN GENERATED __pow__
    @overload
    def __pow__(self, exponent: Literal[2]) -> TimeSquared: ...
    @overload
    def __pow__(self, exponent: Literal[3]) -> TimeCubed: ...
    @overload
    def __pow__(self, exponent: Literal[4]) -> TimeFourthPower: ...
    @overload
    def __pow__(self, exponent: int) -> LinearQuantity | Fraction: ...

    # END GENERATED

    @override
    def __pow__(self, exponent: int) -> LinearQuantity | Fraction:
        return super().__pow__(exponent)


class Instant(AffineQuantity[Time]):
    """A point in time: a clock reading, a log timestamp, a sensor's capture moment.

        reading = Second(1_700_000_000).to_instant()
        later = reading + Second(42)
        elapsed = later - reading   # -> Time(42)

    Reached from any `Time` value via `.to_instant()`, at whatever prefix that value
    was already constructed with.
    Where the zero point of the scale falls is entirely up to the caller:
    an `Instant` carries no calendar of its own, the same way a `Temperature` carries
    no opinion about which planet it was measured on.
    """

    dimension: ClassVar[Dimension] = TIME
    _delta_type: ClassVar[type[LinearQuantity]] = Time
    _conversion_target_hint: ClassVar[str] = "a matching affine instant unit"
    __slots__ = ()


class Frequency(LinearQuantity):
    """A rate of repetition: cycles per second, in the ordinary physics sense."""

    dimension: ClassVar[Dimension] = FREQUENCY
    __slots__ = ()

    # BEGIN GENERATED __mul__
    @overload
    def __mul__(self, other: Acceleration) -> Jerk: ...
    @overload
    def __mul__(self, other: AmountOfSubstance) -> MolarFlowRate: ...
    @overload
    def __mul__(self, other: AngularAcceleration) -> AngularJerk: ...
    @overload
    def __mul__(self, other: AngularDisplacement) -> AngularVelocity: ...
    @overload
    def __mul__(self, other: AngularMomentum) -> Torque: ...
    @overload
    def __mul__(self, other: AngularVelocity) -> AngularAcceleration: ...
    @overload
    def __mul__(self, other: Area) -> KinematicViscosity: ...
    @overload
    def __mul__(self, other: Capacitance) -> Conductance: ...
    @overload
    def __mul__(self, other: Charge) -> Current: ...
    @overload
    def __mul__(self, other: Data) -> DataRate: ...
    @overload
    def __mul__(self, other: DynamicViscosity) -> Stress: ...
    @overload
    def __mul__(self, other: Energy) -> Power: ...
    @overload
    def __mul__(self, other: Frequency) -> FrequencySquared: ...
    @overload
    def __mul__(self, other: HeatCapacity) -> ThermalConductance: ...
    @overload
    def __mul__(self, other: Impulse) -> Force: ...
    @overload
    def __mul__(self, other: Inductance) -> Resistance: ...
    @overload
    def __mul__(self, other: Jerk) -> Snap: ...
    @overload
    def __mul__(self, other: Length) -> Velocity: ...
    @overload
    def __mul__(self, other: LinearChargeDensity) -> MagneticFieldStrength: ...
    @overload
    def __mul__(self, other: LuminousEnergy) -> LuminousFlux: ...
    @overload
    def __mul__(self, other: LuminousExposure) -> Illuminance: ...
    @overload
    def __mul__(self, other: MagneticFlux) -> Voltage: ...
    @overload
    def __mul__(self, other: Mass) -> MassFlowRate: ...
    @overload
    def __mul__(self, other: MassFlowRate) -> SurfaceTension: ...
    @overload
    def __mul__(self, other: Momentum) -> Force: ...
    @overload
    def __mul__(self, other: Permeability) -> ResistancePerLength: ...
    @overload
    def __mul__(self, other: Permittivity) -> ElectricalConductivity: ...
    @overload
    def __mul__(self, other: Proportion) -> Frequency: ...
    @overload
    def __mul__(self, other: ReciprocalArea) -> SurfaceActivity: ...
    @overload
    def __mul__(self, other: SpecificCharge) -> SpecificCurrent: ...
    @overload
    def __mul__(self, other: SpecificEnergy) -> SpecificPower: ...
    @overload
    def __mul__(self, other: SurfaceChargeDensity) -> CurrentDensity: ...
    @overload
    def __mul__(self, other: SurfaceTension) -> HeatFlux: ...
    @overload
    def __mul__(self, other: TemperatureDelta) -> HeatingRate: ...
    @overload
    def __mul__(self, other: Time) -> Fraction: ...
    @overload
    def __mul__(self, other: TimeCubed) -> TimeSquared: ...
    @overload
    def __mul__(self, other: TimeFourthPower) -> TimeCubed: ...
    @overload
    def __mul__(self, other: TimeSquared) -> Time: ...
    @overload
    def __mul__(self, other: Velocity) -> Acceleration: ...
    @overload
    def __mul__(self, other: VelocitySquared) -> SpecificPower: ...
    @overload
    def __mul__(self, other: Volume) -> VolumetricFlowRate: ...
    @overload
    def __mul__(self, other: Numeric) -> Frequency: ...
    @overload
    def __mul__(self, other: LinearQuantity | Numeric) -> LinearQuantity | Fraction: ...

    # END GENERATED

    @override
    def __mul__(self, other: LinearQuantity | Numeric) -> LinearQuantity | Fraction:
        return super().__mul__(other)

    # BEGIN GENERATED __truediv__
    @overload
    def __truediv__(self, other: ActivityConcentration) -> Volume: ...
    @overload
    def __truediv__(self, other: Area) -> SurfaceActivity: ...
    @overload
    def __truediv__(self, other: EntitiesPerAmount) -> MolarFlowRate: ...
    @overload
    def __truediv__(self, other: Frequency) -> Proportion: ...
    @overload
    def __truediv__(self, other: FrequencyDrift) -> Time: ...
    @overload
    def __truediv__(self, other: FrequencySquared) -> Time: ...
    @overload
    def __truediv__(self, other: HeatingRate) -> ReciprocalTemperature: ...
    @overload
    def __truediv__(self, other: KinematicViscosity) -> ReciprocalArea: ...
    @overload
    def __truediv__(self, other: MagneticFluxDensity) -> SpecificCharge: ...
    @overload
    def __truediv__(self, other: Mass) -> SpecificActivity: ...
    @overload
    def __truediv__(self, other: MolarFlowRate) -> EntitiesPerAmount: ...
    @overload
    def __truediv__(self, other: Proportion) -> Frequency: ...
    @overload
    def __truediv__(self, other: ReciprocalArea) -> KinematicViscosity: ...
    @overload
    def __truediv__(self, other: ReciprocalTemperature) -> HeatingRate: ...
    @overload
    def __truediv__(self, other: SpecificActivity) -> Mass: ...
    @overload
    def __truediv__(self, other: SpecificCharge) -> MagneticFluxDensity: ...
    @overload
    def __truediv__(self, other: SurfaceActivity) -> Area: ...
    @overload
    def __truediv__(self, other: Time) -> FrequencyDrift: ...
    @overload
    def __truediv__(self, other: Volume) -> ActivityConcentration: ...
    @overload
    def __truediv__(self, other: Numeric) -> Frequency: ...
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
    def __rtruediv__(self, other: Numeric) -> Time: ...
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

    def to_frequency(self) -> Frequency:
        """Return this value unchanged, as a `Frequency`.

        This identity conversion exists so that code written against
        `ConvertibleToFrequency` can call `.to_frequency()` on a `Frequency` the same
        way it would on a `SampleRate`, without a special case for the type that
        already is one.
        """
        return self

    def to_angular_velocity(self) -> AngularVelocity:
        """View these cycles per second as the angle swept per second by a rotation.

            Mains frequency as angular velocity: Hertz(50).to_angular_velocity()

        One hertz is one turn per second, which is two pi radians per second.

        This fits a frequency counted in cycles.
        A rate that arrives as a `Frequency` but counts radians, such as a speed over a
        radius or a natural frequency `sqrt(k / m)`, reads two pi times too fast here:
        `AngularVelocity.from_tangential(velocity, radius)` builds the first, and
        `RadianPerSecond(rate.value_in(HERTZ))` the second.
        """
        from kuchka.quantities.kinematics.angular_velocity import AngularVelocity  # noqa: PLC0415

        return AngularVelocity._make(self._magnitude, AngularVelocity._result_unit)  # noqa: SLF001 -- AngularVelocity's own units

    # BEGIN GENERATED __pow__
    @overload
    def __pow__(self, exponent: Literal[2]) -> FrequencySquared: ...
    @overload
    def __pow__(self, exponent: int) -> LinearQuantity | Fraction: ...

    # END GENERATED

    @override
    def __pow__(self, exponent: int) -> LinearQuantity | Fraction:
        return super().__pow__(exponent)


@runtime_checkable
class ConvertibleToFrequency(Protocol):
    """Anything with a `to_frequency()` method.

    A `Frequency`, a `SampleRate`, and an `AngularVelocity` all have one.

    Intended for consumer-side type hints, e.g. a Nyquist check that should accept a
    `Frequency` or a `SampleRate` interchangeably:

        def nyquist_ok(signal: ConvertibleToFrequency, sample_rate: Frequency) -> bool:
            return signal.to_frequency() * 2 <= sample_rate

    `BaudRate` deliberately does not satisfy this protocol:
    see the module docstring for why it has no `to_frequency()` at all.
    """

    def to_frequency(self) -> Frequency:
        """Return this value's equivalent as a Frequency."""
        ...


class SamplingPeriod(LinearQuantity):
    """The interval between two samples, e.g. an ADC's per-reading spacing.

        period = Millisecond(2).to_sampling_period()
        rate = 1 / period   # -> SampleRate(500)

    Dimensionally identical to `Time`, and convertible to and from `SampleRate`
    directly (see the module docstring), but never produced by generic arithmetic:
    the only way to get one is `Time.to_sampling_period()`, the same way
    `Temperature` is never a side effect of ordinary arithmetic on other quantities.

    It scales by a plain number or a `Proportion`, divides by another `SamplingPeriod`
    into a `Proportion`, and multiplies with its reciprocal `SampleRate`.
    `to_time()` takes it as a `Time` for any other arithmetic.
    """

    dimension: ClassVar[Dimension] = TIME
    __slots__ = ()

    # BEGIN GENERATED __mul__
    @overload
    def __mul__(self, other: Proportion) -> SamplingPeriod: ...
    @overload
    def __mul__(self, other: SampleRate) -> Fraction: ...
    @overload
    def __mul__(self, other: Numeric) -> SamplingPeriod: ...
    @overload
    def __mul__(self, other: LinearQuantity | Numeric) -> LinearQuantity | Fraction: ...

    # END GENERATED

    @override
    def __mul__(self, other: LinearQuantity | Numeric) -> LinearQuantity | Fraction:
        return super().__mul__(other)

    # BEGIN GENERATED __truediv__
    @overload
    def __truediv__(self, other: Proportion) -> SamplingPeriod: ...
    @overload
    def __truediv__(self, other: SamplingPeriod) -> Proportion: ...
    @overload
    def __truediv__(self, other: Numeric) -> SamplingPeriod: ...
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
    def __rtruediv__(self, other: Numeric) -> SampleRate: ...
    @overload
    def __rtruediv__(
        self, other: LinearQuantity | Numeric
    ) -> LinearQuantity | Fraction: ...

    # END GENERATED

    @override
    def __rtruediv__(
        self, other: LinearQuantity | Numeric
    ) -> LinearQuantity | Fraction:
        # NOTE: Overridden and not inherited:
        # `SamplingPeriod` is not the registered type for T¹ (`Time` is), so the base
        # implementation's canonical-type guard would refuse this and not risk handing
        # back the wrong sibling.
        #
        # `SamplingPeriod` and `SampleRate` are genuine reciprocals of each other
        # specifically, so that conversion is spelled out here directly instead.
        if isinstance(other, Numeric):
            magnitude = to_exact(other) / self._magnitude
            return SampleRate._make(magnitude, SampleRate.canonical_unit)
        return NotImplemented

    def to_time(self) -> Time:
        """View this interval as an ordinary `Time`, e.g. to multiply it by a speed.

            Millisecond(2).to_sampling_period().to_time() == Millisecond(2)

        The unit it displays in carries over, and `Time.to_sampling_period()` takes
        the value back.
        """
        return Time._make(self._magnitude, self._display_unit)


class SampleRate(LinearQuantity):
    """How often an acquisition system takes a reading, e.g. an ADC's sample rate.

    Dimensionally identical to `Frequency`, and convertible to and from
    `SamplingPeriod` directly, but never produced by generic arithmetic:
    see the `SamplingPeriod` docstring for why.

    It is written in samples per second or in hertz, `48 kSa/s` or `48 kHz`, and reads
    as a `SampleRate` in either, since the hertz units belong to it as well as to
    `Frequency`; the sample per second belongs to it alone.

    It scales by a plain number or a `Proportion`, divides by another `SampleRate`
    into a `Proportion`, and multiplies with its reciprocal `SamplingPeriod`.
    `to_frequency()` takes it as a `Frequency` for any other arithmetic.
    """

    dimension: ClassVar[Dimension] = FREQUENCY
    __slots__ = ()

    # BEGIN GENERATED __mul__
    @overload
    def __mul__(self, other: Proportion) -> SampleRate: ...
    @overload
    def __mul__(self, other: SamplingPeriod) -> Fraction: ...
    @overload
    def __mul__(self, other: Time) -> Fraction: ...
    @overload
    def __mul__(self, other: Numeric) -> SampleRate: ...
    @overload
    def __mul__(self, other: LinearQuantity | Numeric) -> LinearQuantity | Fraction: ...

    # END GENERATED

    @override
    def __mul__(self, other: LinearQuantity | Numeric) -> LinearQuantity | Fraction:
        return super().__mul__(other)

    # BEGIN GENERATED __truediv__
    @overload
    def __truediv__(self, other: Proportion) -> SampleRate: ...
    @overload
    def __truediv__(self, other: SampleRate) -> Proportion: ...
    @overload
    def __truediv__(self, other: Numeric) -> SampleRate: ...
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
    def __rtruediv__(self, other: Numeric) -> SamplingPeriod: ...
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
            magnitude = to_exact(other) / self._magnitude
            return SamplingPeriod._make(magnitude, SamplingPeriod.canonical_unit)
        return NotImplemented

    def to_frequency(self) -> Frequency:
        """View this sample rate as an ordinary Frequency, e.g. for a Nyquist check.

        This is a one-way, explicit door: nothing on `Frequency` converts back into a
        `SampleRate`, since a bare frequency carries no information about which
        acquisition system it came from.
        """
        return Frequency._make(self._magnitude, Frequency.canonical_unit)


class BaudRate(LinearQuantity):
    """A symbol rate, e.g. a UART's configured baud rate.

    Dimensionally identical to `Frequency`, but not interchangeable with it or with
    `SampleRate`:
    baud counts symbols per second, not bits or cycles, so it is not a `Frequency` in
    disguise the way `SampleRate` is a `Frequency`-shaped concept restricted to
    acquisition.

    It is deliberately given no reciprocal and no `to_frequency()` -- neither is a
    well-defined, encoding-independent conversion, and a wrong default here would be
    wrong silently.

    It scales by a plain number or a `Proportion`, and divides by another `BaudRate`
    into a `Proportion`.
    """

    dimension: ClassVar[Dimension] = FREQUENCY
    __slots__ = ()

    # BEGIN GENERATED __mul__
    @overload
    def __mul__(self, other: Proportion) -> BaudRate: ...
    @overload
    def __mul__(self, other: Time) -> Fraction: ...
    @overload
    def __mul__(self, other: Numeric) -> BaudRate: ...
    @overload
    def __mul__(self, other: LinearQuantity | Numeric) -> LinearQuantity | Fraction: ...

    # END GENERATED

    @override
    def __mul__(self, other: LinearQuantity | Numeric) -> LinearQuantity | Fraction:
        return super().__mul__(other)

    # BEGIN GENERATED __truediv__
    @overload
    def __truediv__(self, other: BaudRate) -> Proportion: ...
    @overload
    def __truediv__(self, other: Proportion) -> BaudRate: ...
    @overload
    def __truediv__(self, other: Numeric) -> BaudRate: ...
    @overload
    def __truediv__(
        self, other: LinearQuantity | Numeric
    ) -> LinearQuantity | Fraction: ...

    # END GENERATED

    @override
    def __truediv__(self, other: LinearQuantity | Numeric) -> LinearQuantity | Fraction:
        return super().__truediv__(other)


_register(TIME, Time)
_register(FREQUENCY, Frequency)
_register(TIME, SamplingPeriod, specialisation_of=Time)
_register(FREQUENCY, SampleRate, specialisation_of=Frequency)
_register(FREQUENCY, BaudRate, specialisation_of=Frequency)
_register_reciprocal(SamplingPeriod, SampleRate)
_register_count(SampleRate, Time)
_register_count(BaudRate, Time)
_register(TIME, Instant)

__all__ = [
    "BaudRate",
    "ConvertibleToFrequency",
    "Frequency",
    "Instant",
    "SampleRate",
    "SamplingPeriod",
    "Time",
]
