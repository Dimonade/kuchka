"""FrequencyDrift: how fast a frequency changes."""

from __future__ import annotations

from typing import TYPE_CHECKING
from typing import ClassVar
from typing import overload

from kuchka.dimensions import FREQUENCY_SQUARED
from kuchka.internal.typing import override
from kuchka.quantities.base import LinearQuantity
from kuchka.quantities.base.registry import _register
from kuchka.quantities.base.registry import _rule
from kuchka.quantities.kinematics.acceleration import Acceleration
from kuchka.quantities.kinematics.frequency_squared import FrequencySquared
from kuchka.quantities.length import Length
from kuchka.quantities.temporal import Frequency
from kuchka.quantities.temporal import Time

if TYPE_CHECKING:
    from fractions import Fraction

    from kuchka.dimensions import Dimension
    from kuchka.numeric import Numeric
    from kuchka.quantities.kinematics.angular_acceleration import AngularAcceleration
    from kuchka.quantities.kinematics.time_squared import TimeSquared
    from kuchka.quantities.proportion import Proportion


class FrequencyDrift(LinearQuantity):
    """The rate of change of a frequency, in hertz per second (Hz/s).

    An oscillator that warms up, a laser that wanders, the chirp of a radar, and the
    Doppler track of a satellite are all drifts.
    `Frequency / Time` is a `FrequencyDrift`, the drift times a `Time` is a
    `Frequency`, and the drift times a wavelength is the `Acceleration` along the line
    of sight.

    It is the role of `FrequencySquared` that reads as a change over time.
    A rotation is an `AngularAcceleration`.
    """

    dimension: ClassVar[Dimension] = FREQUENCY_SQUARED
    __slots__ = ()

    # BEGIN GENERATED __mul__
    @overload
    def __mul__(self, other: Length) -> Acceleration: ...
    @overload
    def __mul__(self, other: Proportion) -> FrequencyDrift: ...
    @overload
    def __mul__(self, other: Time) -> Frequency: ...
    @overload
    def __mul__(self, other: Numeric) -> FrequencyDrift: ...
    @overload
    def __mul__(self, other: LinearQuantity | Numeric) -> LinearQuantity | Fraction: ...

    # END GENERATED

    @override
    def __mul__(self, other: LinearQuantity | Numeric) -> LinearQuantity | Fraction:
        return super().__mul__(other)

    # BEGIN GENERATED __truediv__
    @overload
    def __truediv__(self, other: FrequencyDrift) -> Proportion: ...
    @overload
    def __truediv__(self, other: Proportion) -> FrequencyDrift: ...
    @overload
    def __truediv__(self, other: Numeric) -> FrequencyDrift: ...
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

    def to_angular_acceleration(self) -> AngularAcceleration:
        """View this drift of cycles as the angular acceleration of a rotation.

        One hertz per second is one turn per second squared, two pi radians per
        second squared.
        """
        from kuchka.quantities.kinematics.angular_acceleration import (  # noqa: PLC0415
            AngularAcceleration,
        )

        return AngularAcceleration._make(
            self._magnitude,
            AngularAcceleration._result_unit,  # noqa: SLF001
        )

    def to_frequency_squared(self) -> FrequencySquared:
        """View this drift as the `FrequencySquared` it is dimensionally."""
        return FrequencySquared._make(self._magnitude, FrequencySquared.canonical_unit)


_register(FREQUENCY_SQUARED, FrequencyDrift, specialisation_of=FrequencySquared)
_rule(Frequency, "/", Time, FrequencyDrift)
_rule(FrequencyDrift, "*", Time, Frequency)
_rule(Frequency, "/", FrequencyDrift, Time)
_rule(FrequencyDrift, "*", Length, Acceleration)
_rule(Acceleration, "/", FrequencyDrift, Length)

__all__ = ["FrequencyDrift"]
