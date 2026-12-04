"""A measurement with its standard uncertainty: `Uncertain[Q]`.

    from kuchka import Millivolt
    from kuchka import Volt
    from kuchka.uncertainty import plus_minus

    reading = plus_minus(Volt(5), Millivolt(10))

An instrument reading is a value and how far to trust it.
`Uncertain[Q]` holds both, as quantities of one type, so the unit of the value and the
unit of its uncertainty cannot be mixed up, and the bounds of the value are a call away.
A quantity that needs no uncertainty stays a `Q`, and nothing here changes it: an
`Uncertain` is a separate type, not a kind of quantity, so a function that takes a
`Voltage` does not take an `Uncertain[Voltage]`, and leaving the uncertainty behind is
the written `.nominal`.

What the uncertainty is
-----------------------
The uncertainty is a *standard uncertainty*, one standard deviation in the sense of
the GUM (JCGM 100), and it is the uncertainty of this value on its own.
A limit from a specification, such as the accuracy of a multimeter, is a bound and not
a standard uncertainty, so it is converted before it is given.

It is a quantity of the *uncertainty type* of `Q`: `Q` itself for a linear, modular, or
pure logarithmic quantity, and the type of a difference for a quantity that is a point
on a scale.
A `Temperature` has a `TemperatureDelta`, an `Instant` a `Time`, and a referenced
logarithmic level a `LogarithmicRatio`.
It is never negative, and it can be zero.

Bounds
------
`lower_bound(k)` and `upper_bound(k)` are the value minus and plus `k` standard
uncertainties.
For a normal distribution, `k=1` covers about 68% and `k=2` about 95%, so a check that
a value passes or fails chooses its `k`.

Examples
--------
>>> from kuchka import Millivolt
>>> from kuchka import Volt
>>> from kuchka.uncertainty import plus_minus
>>> reading = plus_minus(Volt(5), Millivolt(10))
>>> reading
5 V ± 10 mV
>>> reading.nominal
5 V
>>> reading.uncertainty
10 mV
>>> reading.lower_bound()
4.99 V
>>> reading.upper_bound(k=2)
5.02 V

The uncertainty of a point is a difference:

>>> from kuchka import Celsius
>>> from kuchka import DeltaCelsius
>>> plus_minus(Celsius(20), DeltaCelsius(0.5))
20 °C ± 0.5 Δ°C

An uncertainty is a quantity of the right type, and is not negative:

>>> plus_minus(Volt(5), Millivolt(-10))  # doctest: +ELLIPSIS
Traceback (most recent call last):
...
kuchka.errors.InvalidMeasurementError: the uncertainty must not be negative, ...

"""

from __future__ import annotations

import operator
from typing import TYPE_CHECKING
from typing import Any
from typing import Generic
from typing import Never
from typing import NoReturn
from typing import Protocol
from typing import Self
from typing import TypeVar
from typing import cast
from typing import final
from typing import overload

from kuchka.errors import InvalidMeasurementError
from kuchka.internal.roots import square_root
from kuchka.internal.typing import override
from kuchka.numeric import Numeric
from kuchka.numeric import to_exact
from kuchka.quantities.base.storage import _ScalarStorage

if TYPE_CHECKING:
    from fractions import Fraction

    from kuchka.quantities.amount import AmountOfSubstance
    from kuchka.quantities.angular import Angle
    from kuchka.quantities.angular import AngularDisplacement
    from kuchka.quantities.chemistry.catalytic_activity import CatalyticActivity
    from kuchka.quantities.chemistry.entities_per_amount import EntitiesPerAmount
    from kuchka.quantities.chemistry.molality import Molality
    from kuchka.quantities.chemistry.molar_charge import MolarCharge
    from kuchka.quantities.chemistry.molar_concentration import MolarConcentration
    from kuchka.quantities.chemistry.molar_energy import MolarEnergy
    from kuchka.quantities.chemistry.molar_flow_rate import MolarFlowRate
    from kuchka.quantities.chemistry.molar_heat_capacity import MolarEntropy
    from kuchka.quantities.chemistry.molar_heat_capacity import MolarHeatCapacity
    from kuchka.quantities.chemistry.molar_mass import MolarMass
    from kuchka.quantities.chemistry.molar_volume import MolarVolume
    from kuchka.quantities.current import Current
    from kuchka.quantities.electromagnetics.ac_power import ApparentPower
    from kuchka.quantities.electromagnetics.ac_power import ReactivePower
    from kuchka.quantities.electromagnetics.capacitance import Capacitance
    from kuchka.quantities.electromagnetics.charge import Charge
    from kuchka.quantities.electromagnetics.conductance import Conductance
    from kuchka.quantities.electromagnetics.current_density import CurrentDensity
    from kuchka.quantities.electromagnetics.current_squared import CurrentSquared
    from kuchka.quantities.electromagnetics.electric_field_strength import (
        ElectricFieldStrength,
    )
    from kuchka.quantities.electromagnetics.electric_field_strength_squared import (
        ElectricFieldStrengthSquared,
    )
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
    from kuchka.quantities.electromagnetics.magnetic_field_strength import Magnetization
    from kuchka.quantities.electromagnetics.magnetic_flux import MagneticFlux
    from kuchka.quantities.electromagnetics.magnetic_flux_density import (
        MagneticFluxDensity,
    )
    from kuchka.quantities.electromagnetics.permeability import Permeability
    from kuchka.quantities.electromagnetics.permittivity import Permittivity
    from kuchka.quantities.electromagnetics.resistance import Impedance
    from kuchka.quantities.electromagnetics.resistance import Reactance
    from kuchka.quantities.electromagnetics.resistance import Resistance
    from kuchka.quantities.electromagnetics.resistance_per_length import (
        ResistancePerLength,
    )
    from kuchka.quantities.electromagnetics.specific_charge import SpecificCharge
    from kuchka.quantities.electromagnetics.specific_current import SpecificCurrent
    from kuchka.quantities.electromagnetics.surface_charge_density import (
        ElectricFluxDensity,
    )
    from kuchka.quantities.electromagnetics.surface_charge_density import (
        SurfaceChargeDensity,
    )
    from kuchka.quantities.electromagnetics.voltage import Voltage
    from kuchka.quantities.electromagnetics.voltage_level import VoltageLevel
    from kuchka.quantities.electromagnetics.voltage_squared import VoltageSquared
    from kuchka.quantities.electromagnetics.volume_charge_density import (
        VolumeChargeDensity,
    )
    from kuchka.quantities.geometry.area import Area
    from kuchka.quantities.geometry.volume import Volume
    from kuchka.quantities.information.data import Data
    from kuchka.quantities.information.data_rate import DataRate
    from kuchka.quantities.kinematics.acceleration import Acceleration
    from kuchka.quantities.kinematics.angular_acceleration import AngularAcceleration
    from kuchka.quantities.kinematics.angular_jerk import AngularJerk
    from kuchka.quantities.kinematics.angular_velocity import AngularVelocity
    from kuchka.quantities.kinematics.angular_velocity_squared import (
        AngularVelocitySquared,
    )
    from kuchka.quantities.kinematics.jerk import Jerk
    from kuchka.quantities.kinematics.snap import Snap
    from kuchka.quantities.kinematics.time_cubed import TimeCubed
    from kuchka.quantities.kinematics.time_fourth_power import TimeFourthPower
    from kuchka.quantities.kinematics.time_squared import TimeSquared
    from kuchka.quantities.kinematics.velocity import Velocity
    from kuchka.quantities.length import Length
    from kuchka.quantities.logarithmic import LogarithmicRatio
    from kuchka.quantities.luminous_intensity import LuminousIntensity
    from kuchka.quantities.mass import Mass
    from kuchka.quantities.mechanics.angular_momentum import AngularMomentum
    from kuchka.quantities.mechanics.density import Density
    from kuchka.quantities.mechanics.dynamic_viscosity import DynamicViscosity
    from kuchka.quantities.mechanics.energy import Energy
    from kuchka.quantities.mechanics.energy_density import EnergyDensity
    from kuchka.quantities.mechanics.first_moment_of_mass import FirstMomentOfMass
    from kuchka.quantities.mechanics.fluence import Fluence
    from kuchka.quantities.mechanics.force import Force
    from kuchka.quantities.mechanics.impulse import Impulse
    from kuchka.quantities.mechanics.kinematic_viscosity import KinematicViscosity
    from kuchka.quantities.mechanics.mass_flow_rate import MassFlowRate
    from kuchka.quantities.mechanics.moment_of_inertia import MomentOfInertia
    from kuchka.quantities.mechanics.momentum import Momentum
    from kuchka.quantities.mechanics.power import Power
    from kuchka.quantities.mechanics.power_level import PowerLevel
    from kuchka.quantities.mechanics.pressure import Pressure
    from kuchka.quantities.mechanics.pressure import Stress
    from kuchka.quantities.mechanics.specific_energy import SpecificEnergy
    from kuchka.quantities.mechanics.specific_power import SpecificPower
    from kuchka.quantities.mechanics.surface_tension import SurfaceTension
    from kuchka.quantities.mechanics.torque import Torque
    from kuchka.quantities.mechanics.velocity_squared import VelocitySquared
    from kuchka.quantities.mechanics.volumetric_flow_rate import VolumetricFlowRate
    from kuchka.quantities.photometry.illuminance import Illuminance
    from kuchka.quantities.photometry.luminance import Luminance
    from kuchka.quantities.photometry.luminous_efficacy import LuminousEfficacy
    from kuchka.quantities.photometry.luminous_energy import LuminousEnergy
    from kuchka.quantities.photometry.luminous_exposure import LuminousExposure
    from kuchka.quantities.photometry.luminous_flux import LuminousFlux
    from kuchka.quantities.proportion import Proportion
    from kuchka.quantities.radiation.absorbed_dose import AbsorbedDose
    from kuchka.quantities.radiation.absorbed_dose_rate import AbsorbedDoseRate
    from kuchka.quantities.radiation.activity import Activity
    from kuchka.quantities.radiation.activity_concentration import ActivityConcentration
    from kuchka.quantities.radiation.equivalent_dose import EquivalentDose
    from kuchka.quantities.radiation.equivalent_dose_rate import EquivalentDoseRate
    from kuchka.quantities.radiation.exposure import Exposure
    from kuchka.quantities.radiation.exposure_rate import ExposureRate
    from kuchka.quantities.radiation.specific_activity import SpecificActivity
    from kuchka.quantities.radiation.surface_activity import SurfaceActivity
    from kuchka.quantities.solid_angle import SolidAngle
    from kuchka.quantities.temporal import BaudRate
    from kuchka.quantities.temporal import Frequency
    from kuchka.quantities.temporal import Instant
    from kuchka.quantities.temporal import SampleRate
    from kuchka.quantities.temporal import SamplingPeriod
    from kuchka.quantities.temporal import Time
    from kuchka.quantities.thermal import Temperature
    from kuchka.quantities.thermal import TemperatureDelta
    from kuchka.quantities.thermodynamics.heat_capacity import Entropy
    from kuchka.quantities.thermodynamics.heat_capacity import HeatCapacity
    from kuchka.quantities.thermodynamics.heat_flux import HeatFlux
    from kuchka.quantities.thermodynamics.heating_rate import HeatingRate
    from kuchka.quantities.thermodynamics.specific_heat_capacity import SpecificEntropy
    from kuchka.quantities.thermodynamics.specific_heat_capacity import (
        SpecificHeatCapacity,
    )
    from kuchka.quantities.thermodynamics.temperature_gradient import (
        TemperatureGradient,
    )
    from kuchka.quantities.thermodynamics.thermal_conductivity import (
        ThermalConductivity,
    )


_Q = TypeVar("_Q", bound="_ScalarStorage[Any]")
"""The quantity type of the value an `Uncertain` holds."""

# BEGIN GENERATED uncertainty types
_S = TypeVar(
    "_S",
    "AbsorbedDose",
    "AbsorbedDoseRate",
    "Acceleration",
    "Activity",
    "ActivityConcentration",
    "AmountOfSubstance",
    "Angle",
    "AngularAcceleration",
    "AngularDisplacement",
    "AngularJerk",
    "AngularMomentum",
    "AngularVelocity",
    "AngularVelocitySquared",
    "ApparentPower",
    "Area",
    "BaudRate",
    "Capacitance",
    "CatalyticActivity",
    "Charge",
    "Conductance",
    "Current",
    "CurrentDensity",
    "CurrentSquared",
    "Data",
    "DataRate",
    "Density",
    "DynamicViscosity",
    "ElectricFieldStrength",
    "ElectricFieldStrengthSquared",
    "ElectricFluxDensity",
    "ElectricalConductivity",
    "ElectricalResistivity",
    "Energy",
    "EnergyDensity",
    "EntitiesPerAmount",
    "Entropy",
    "EquivalentDose",
    "EquivalentDoseRate",
    "Exposure",
    "ExposureRate",
    "FirstMomentOfMass",
    "Fluence",
    "Force",
    "Frequency",
    "HeatCapacity",
    "HeatFlux",
    "HeatingRate",
    "Illuminance",
    "Impedance",
    "Impulse",
    "Inductance",
    "Jerk",
    "KinematicViscosity",
    "Length",
    "LinearChargeDensity",
    "LogarithmicRatio",
    "Luminance",
    "LuminousEfficacy",
    "LuminousEnergy",
    "LuminousExposure",
    "LuminousFlux",
    "LuminousIntensity",
    "MagneticFieldStrength",
    "MagneticFlux",
    "MagneticFluxDensity",
    "Magnetization",
    "Mass",
    "MassFlowRate",
    "Molality",
    "MolarCharge",
    "MolarConcentration",
    "MolarEnergy",
    "MolarEntropy",
    "MolarFlowRate",
    "MolarHeatCapacity",
    "MolarMass",
    "MolarVolume",
    "MomentOfInertia",
    "Momentum",
    "Permeability",
    "Permittivity",
    "Power",
    "Pressure",
    "Proportion",
    "Reactance",
    "ReactivePower",
    "Resistance",
    "ResistancePerLength",
    "SampleRate",
    "SamplingPeriod",
    "Snap",
    "SolidAngle",
    "SpecificActivity",
    "SpecificCharge",
    "SpecificCurrent",
    "SpecificEnergy",
    "SpecificEntropy",
    "SpecificHeatCapacity",
    "SpecificPower",
    "Stress",
    "SurfaceActivity",
    "SurfaceChargeDensity",
    "SurfaceTension",
    "TemperatureDelta",
    "TemperatureGradient",
    "ThermalConductivity",
    "Time",
    "TimeCubed",
    "TimeFourthPower",
    "TimeSquared",
    "Torque",
    "Velocity",
    "VelocitySquared",
    "Voltage",
    "VoltageSquared",
    "Volume",
    "VolumeChargeDensity",
    "VolumetricFlowRate",
)
"""A quantity type that is its own uncertainty type: all but the points."""
# END GENERATED


def _check(nominal: object, uncertainty: object) -> None:
    """Raise `InvalidMeasurementError` unless this is a value and its uncertainty."""
    if not isinstance(nominal, _ScalarStorage):
        hint = ""
        if isinstance(nominal, Numeric):
            hint = (
                "; a plain number has no unit, so wrap it in a unit constructor "
                "first, e.g. Volt(5)"
            )
        elif isinstance(nominal, Uncertain):
            hint = "; it has an uncertainty already"
        msg = (
            "the value of an Uncertain is a quantity, "
            f"got {type(nominal).__name__} ({nominal!r}){hint}."
        )
        raise InvalidMeasurementError(msg)
    expected = type(nominal)._uncertainty_type()  # noqa: SLF001 -- same class family
    if type(uncertainty) is not expected:
        msg = (
            f"the uncertainty of a {type(nominal).__name__} is a {expected.__name__}, "
            f"got {uncertainty!r}."
        )
        if isinstance(uncertainty, Numeric):
            msg += " A plain number has no unit to say what it measures."
        raise InvalidMeasurementError(msg)
    assert isinstance(uncertainty, _ScalarStorage)  # noqa: S101 -- narrows for typing
    if uncertainty._magnitude < 0:  # noqa: SLF001 -- same class family
        msg = f"the uncertainty must not be negative, got {uncertainty!r}."
        raise InvalidMeasurementError(msg)


class _PropagationQuantity(Protocol):
    """The quantity operations the uncertainty engine needs."""

    @property
    def magnitude(self) -> Fraction:
        """Magnitude in the canonical unit."""

    def _uncertainty_with_magnitude(self, magnitude: Fraction) -> Self:
        """Return the same type and display unit with `magnitude`."""


def _as_propagation_quantity(value: _ScalarStorage[Any]) -> _PropagationQuantity:
    """Return `value` as an uncertainty-engine value.

    Validation guarantees that an uncertainty is a linear, modular, or pure
    logarithmic quantity, all of which implement the protocol.
    """
    return cast("_PropagationQuantity", value)


def _quadrature(
    first: _ScalarStorage[Any], second: _ScalarStorage[Any]
) -> _ScalarStorage[Any]:
    """Return the root-sum-of-squares of two independent uncertainties."""
    left = _as_propagation_quantity(first)
    right = _as_propagation_quantity(second)
    magnitude = square_root(
        left.magnitude**2 + right.magnitude**2,
        what=f"the quadrature of {first!r} and {second!r}",
    )
    return cast(
        "_ScalarStorage[Any]",
        left._uncertainty_with_magnitude(magnitude),  # noqa: SLF001 -- protocol operation
    )


def _scaled_uncertainty(
    uncertainty: _ScalarStorage[Any], factor: Fraction
) -> _ScalarStorage[Any]:
    """Return `uncertainty` scaled by the absolute size of `factor`."""
    value = _as_propagation_quantity(uncertainty)
    return cast(
        "_ScalarStorage[Any]",
        value._uncertainty_with_magnitude(  # noqa: SLF001 -- protocol operation
            value.magnitude * abs(factor)
        ),
    )


def _construct(
    nominal: _ScalarStorage[Any], uncertainty: _ScalarStorage[Any]
) -> Uncertain[Any]:
    """Construct after propagation without exposing broad constructor overloads."""
    constructor = cast("Any", Uncertain)
    return cast("Uncertain[Any]", constructor(nominal, uncertainty))


def _binary(operation: Any, left: object, right: object) -> Uncertain[Any]:  # noqa: ANN401 -- operator functions have heterogeneous types
    """Apply a quantity operation and propagate independent uncertainty."""
    left_nominal = left.nominal if isinstance(left, Uncertain) else left
    right_nominal = right.nominal if isinstance(right, Uncertain) else right
    nominal = operation(left_nominal, right_nominal)
    if not isinstance(nominal, _ScalarStorage):
        msg = f"uncertainty propagation produced no quantity, got {nominal!r}"
        raise TypeError(msg)
    if isinstance(left, Uncertain) and isinstance(right, Uncertain):
        uncertainty = _quadrature(left._uncertainty, right._uncertainty)  # noqa: SLF001
    elif isinstance(left, Uncertain):
        uncertainty = left._uncertainty  # noqa: SLF001
    elif isinstance(right, Uncertain):
        uncertainty = right._uncertainty  # noqa: SLF001
    else:  # pragma: no cover - private helper always receives one uncertain operand
        msg = "uncertainty propagation needs at least one uncertain operand"
        raise TypeError(msg)
    return _construct(nominal, uncertainty)


class _UncertaintyOf:
    """Types `Uncertain.uncertainty`: a difference for a point, else the quantity."""

    # NOTE: written by hand for the two quantities that are points on a scale; a test
    # checks that every such type has an overload here and on the constructors.
    @overload
    def __get__(self, obj: None, owner: type[Any] | None = None) -> _UncertaintyOf: ...
    @overload
    def __get__(
        self, obj: Uncertain[Temperature], owner: type[Any] | None = None
    ) -> TemperatureDelta: ...
    @overload
    def __get__(
        self, obj: Uncertain[Instant], owner: type[Any] | None = None
    ) -> Time: ...
    @overload
    def __get__(
        self, obj: Uncertain[PowerLevel], owner: type[Any] | None = None
    ) -> LogarithmicRatio: ...
    @overload
    def __get__(
        self, obj: Uncertain[VoltageLevel], owner: type[Any] | None = None
    ) -> LogarithmicRatio: ...
    @overload
    def __get__(self, obj: Uncertain[_S], owner: type[Any] | None = None) -> _S: ...

    def __get__(
        self, obj: Uncertain[Any] | None, owner: type[Any] | None = None
    ) -> Any:
        """Return the uncertainty of `obj`, or this descriptor on the class."""
        if obj is None:
            return self
        return obj._uncertainty  # noqa: SLF001 -- its own state

    def __set__(self, obj: object, value: Never) -> NoReturn:
        """Refuse an assignment, which a checker then reports on the line it is on."""
        raise AttributeError(f"{type(obj).__name__} is immutable")


@final
class Uncertain(Generic[_Q]):
    """A quantity and its standard uncertainty.

    Both are quantities, kept as they were given, so a value of 5 V with an
    uncertainty of 10 mV reads back as the two.
    An `Uncertain` is immutable, equal to another when both parts are equal, and has no
    truth value, as a quantity has none.

    Parameters
    ----------
    nominal : Q
        The measured value, a quantity of any shape.
    uncertainty : Q or its uncertainty type
        The standard uncertainty: a quantity of the same type as `nominal`, and for a
        quantity that is a point on a scale, of its difference type.
        It is not negative.

    Raises
    ------
    InvalidMeasurementError
        `nominal` is no quantity, `uncertainty` is no quantity of the type it has to
        be, or `uncertainty` is negative.

    Examples
    --------
    >>> from kuchka import Millivolt
    >>> from kuchka import Volt
    >>> reading = Uncertain(Volt(5), Millivolt(10))
    >>> reading == Uncertain(Millivolt(5000), Volt(0.01))
    True

    """

    __slots__ = ("_nominal", "_uncertainty")
    _nominal: _Q
    _uncertainty: _ScalarStorage[Any]

    uncertainty = _UncertaintyOf()
    """The standard uncertainty, as it was given.

    A `Temperature` has a `TemperatureDelta`, an `Instant` a `Time`, and every other
    quantity has its own type.
    """

    # NOTE: see `_UncertaintyOf` for why the point types are written out, and why the
    # constructor is `__new__`: a checker solves `_S` from the arguments of a `__new__`
    # and keeps it a constraint, where for an `__init__` it can read the class again.
    @overload
    def __new__(
        cls, nominal: Temperature, uncertainty: TemperatureDelta
    ) -> Uncertain[Temperature]: ...
    @overload
    def __new__(cls, nominal: Instant, uncertainty: Time) -> Uncertain[Instant]: ...
    @overload
    def __new__(
        cls, nominal: PowerLevel, uncertainty: LogarithmicRatio
    ) -> Uncertain[PowerLevel]: ...
    @overload
    def __new__(
        cls, nominal: VoltageLevel, uncertainty: LogarithmicRatio
    ) -> Uncertain[VoltageLevel]: ...
    @overload
    def __new__(cls, nominal: _S, uncertainty: _S) -> Uncertain[_S]: ...

    def __new__(
        cls, nominal: _ScalarStorage[Any], uncertainty: _ScalarStorage[Any]
    ) -> Uncertain[Any]:
        """Hold `nominal` and its `uncertainty`, after checking both."""
        _check(nominal, uncertainty)
        self = object.__new__(cls)
        object.__setattr__(self, "_nominal", nominal)
        object.__setattr__(self, "_uncertainty", uncertainty)
        return self

    def __init_subclass__(cls, **kwargs: object) -> None:
        """Refuse a subclass: an `Uncertain` is one value type."""
        msg = f"{cls.__name__} cannot subclass Uncertain: it is not a base class."
        raise TypeError(msg)

    @property
    def nominal(self) -> _Q:
        """The measured value, as it was given."""
        return self._nominal

    def lower_bound(self, k: Numeric = 1) -> _Q:
        """Return the value minus `k` standard uncertainties.

        Parameters
        ----------
        k : int, float, Decimal or Fraction, optional
            The coverage factor, not negative; 1 by default.

        Returns
        -------
        Q
            The value, in the unit it displays in, less `k` times the uncertainty.
            For an angle the result wraps around, as subtracting does.

        Raises
        ------
        InvalidMeasurementError
            `k` is no number, or is negative.

        Examples
        --------
        >>> from kuchka import Millivolt
        >>> from kuchka import Volt
        >>> from kuchka.uncertainty import plus_minus
        >>> plus_minus(Volt(5), Millivolt(10)).lower_bound(k=2)
        4.98 V

        """
        nominal: Any = self._nominal
        uncertainty: Any = self._uncertainty
        bound: _Q = nominal - uncertainty * _coverage(k)
        return bound

    def upper_bound(self, k: Numeric = 1) -> _Q:
        """Return the value plus `k` standard uncertainties.

        Parameters
        ----------
        k : int, float, Decimal or Fraction, optional
            The coverage factor, not negative; 1 by default.

        Returns
        -------
        Q
            The value, in the unit it displays in, plus `k` times the uncertainty.
            For an angle the result wraps around, as adding does.

        Raises
        ------
        InvalidMeasurementError
            `k` is no number, or is negative.

        Examples
        --------
        >>> from kuchka import Millivolt
        >>> from kuchka import Volt
        >>> from kuchka.uncertainty import plus_minus
        >>> plus_minus(Volt(5), Millivolt(10)).upper_bound()
        5.01 V

        """
        nominal: Any = self._nominal
        uncertainty: Any = self._uncertainty
        bound: _Q = nominal + uncertainty * _coverage(k)
        return bound

    @overload
    def __add__(self: Uncertain[_S], other: Uncertain[_S] | _S) -> Uncertain[_S]: ...
    @overload
    def __add__(
        self: Uncertain[Temperature],
        other: Uncertain[TemperatureDelta] | TemperatureDelta,
    ) -> Uncertain[Temperature]: ...
    @overload
    def __add__(
        self: Uncertain[Instant], other: Uncertain[Time] | Time
    ) -> Uncertain[Instant]: ...
    @overload
    def __add__(
        self: Uncertain[PowerLevel],
        other: Uncertain[LogarithmicRatio] | LogarithmicRatio,
    ) -> Uncertain[PowerLevel]: ...
    @overload
    def __add__(
        self: Uncertain[VoltageLevel],
        other: Uncertain[LogarithmicRatio] | LogarithmicRatio,
    ) -> Uncertain[VoltageLevel]: ...
    @overload
    def __add__(
        self: Uncertain[TemperatureDelta],
        other: Uncertain[Temperature] | Temperature,
    ) -> Uncertain[Temperature]: ...
    @overload
    def __add__(
        self: Uncertain[Time], other: Uncertain[Instant] | Instant
    ) -> Uncertain[Instant]: ...
    @overload
    def __add__(
        self: Uncertain[LogarithmicRatio],
        other: Uncertain[PowerLevel] | PowerLevel,
    ) -> Uncertain[PowerLevel]: ...
    @overload
    def __add__(
        self: Uncertain[LogarithmicRatio],
        other: Uncertain[VoltageLevel] | VoltageLevel,
    ) -> Uncertain[VoltageLevel]: ...

    def __add__(self, other: object) -> Uncertain[Any]:
        """Add values and combine independent uncertainties in quadrature."""
        return _binary(operator.add, self, other)

    @overload
    def __radd__(self: Uncertain[_S], other: Uncertain[_S] | _S) -> Uncertain[_S]: ...
    @overload
    def __radd__(
        self: Uncertain[Temperature],
        other: Uncertain[TemperatureDelta] | TemperatureDelta,
    ) -> Uncertain[Temperature]: ...
    @overload
    def __radd__(
        self: Uncertain[Instant], other: Uncertain[Time] | Time
    ) -> Uncertain[Instant]: ...
    @overload
    def __radd__(
        self: Uncertain[PowerLevel],
        other: Uncertain[LogarithmicRatio] | LogarithmicRatio,
    ) -> Uncertain[PowerLevel]: ...
    @overload
    def __radd__(
        self: Uncertain[VoltageLevel],
        other: Uncertain[LogarithmicRatio] | LogarithmicRatio,
    ) -> Uncertain[VoltageLevel]: ...
    @overload
    def __radd__(
        self: Uncertain[TemperatureDelta],
        other: Uncertain[Temperature] | Temperature,
    ) -> Uncertain[Temperature]: ...
    @overload
    def __radd__(
        self: Uncertain[Time], other: Uncertain[Instant] | Instant
    ) -> Uncertain[Instant]: ...
    @overload
    def __radd__(
        self: Uncertain[LogarithmicRatio],
        other: Uncertain[PowerLevel] | PowerLevel,
    ) -> Uncertain[PowerLevel]: ...
    @overload
    def __radd__(
        self: Uncertain[LogarithmicRatio],
        other: Uncertain[VoltageLevel] | VoltageLevel,
    ) -> Uncertain[VoltageLevel]: ...

    def __radd__(self, other: object) -> Uncertain[Any]:
        """Add an exact value on the left to this uncertain value."""
        return _binary(operator.add, other, self)

    @overload
    def __sub__(self: Uncertain[_S], other: Uncertain[_S] | _S) -> Uncertain[_S]: ...
    @overload
    def __sub__(
        self: Uncertain[Temperature],
        other: Uncertain[TemperatureDelta] | TemperatureDelta,
    ) -> Uncertain[Temperature]: ...
    @overload
    def __sub__(
        self: Uncertain[Temperature],
        other: Uncertain[Temperature] | Temperature,
    ) -> Uncertain[TemperatureDelta]: ...
    @overload
    def __sub__(
        self: Uncertain[Instant], other: Uncertain[Time] | Time
    ) -> Uncertain[Instant]: ...
    @overload
    def __sub__(
        self: Uncertain[Instant], other: Uncertain[Instant] | Instant
    ) -> Uncertain[Time]: ...
    @overload
    def __sub__(
        self: Uncertain[PowerLevel],
        other: Uncertain[LogarithmicRatio] | LogarithmicRatio,
    ) -> Uncertain[PowerLevel]: ...
    @overload
    def __sub__(
        self: Uncertain[PowerLevel],
        other: Uncertain[PowerLevel] | PowerLevel,
    ) -> Uncertain[LogarithmicRatio]: ...
    @overload
    def __sub__(
        self: Uncertain[VoltageLevel],
        other: Uncertain[LogarithmicRatio] | LogarithmicRatio,
    ) -> Uncertain[VoltageLevel]: ...
    @overload
    def __sub__(
        self: Uncertain[VoltageLevel],
        other: Uncertain[VoltageLevel] | VoltageLevel,
    ) -> Uncertain[LogarithmicRatio]: ...

    def __sub__(self, other: object) -> Uncertain[Any]:
        """Subtract values and combine independent uncertainties in quadrature."""
        return _binary(operator.sub, self, other)

    @overload
    def __rsub__(self: Uncertain[_S], other: Uncertain[_S] | _S) -> Uncertain[_S]: ...
    @overload
    def __rsub__(
        self: Uncertain[TemperatureDelta],
        other: Uncertain[Temperature] | Temperature,
    ) -> Uncertain[Temperature]: ...
    @overload
    def __rsub__(
        self: Uncertain[Temperature],
        other: Uncertain[Temperature] | Temperature,
    ) -> Uncertain[TemperatureDelta]: ...
    @overload
    def __rsub__(
        self: Uncertain[Time], other: Uncertain[Instant] | Instant
    ) -> Uncertain[Instant]: ...
    @overload
    def __rsub__(
        self: Uncertain[Instant], other: Uncertain[Instant] | Instant
    ) -> Uncertain[Time]: ...
    @overload
    def __rsub__(
        self: Uncertain[LogarithmicRatio],
        other: Uncertain[PowerLevel] | PowerLevel,
    ) -> Uncertain[PowerLevel]: ...
    @overload
    def __rsub__(
        self: Uncertain[PowerLevel],
        other: Uncertain[PowerLevel] | PowerLevel,
    ) -> Uncertain[LogarithmicRatio]: ...
    @overload
    def __rsub__(
        self: Uncertain[LogarithmicRatio],
        other: Uncertain[VoltageLevel] | VoltageLevel,
    ) -> Uncertain[VoltageLevel]: ...
    @overload
    def __rsub__(
        self: Uncertain[VoltageLevel],
        other: Uncertain[VoltageLevel] | VoltageLevel,
    ) -> Uncertain[LogarithmicRatio]: ...

    def __rsub__(self, other: object) -> Uncertain[Any]:
        """Subtract this uncertain value from an exact value."""
        return _binary(operator.sub, other, self)

    # BEGIN GENERATED uncertainty __neg__
    @overload
    def __neg__(self: Uncertain[AbsorbedDose]) -> Uncertain[AbsorbedDose]: ...
    @overload
    def __neg__(self: Uncertain[AbsorbedDoseRate]) -> Uncertain[AbsorbedDoseRate]: ...
    @overload
    def __neg__(self: Uncertain[Acceleration]) -> Uncertain[Acceleration]: ...
    @overload
    def __neg__(self: Uncertain[Activity]) -> Uncertain[Activity]: ...
    @overload
    def __neg__(
        self: Uncertain[ActivityConcentration],
    ) -> Uncertain[ActivityConcentration]: ...
    @overload
    def __neg__(self: Uncertain[AmountOfSubstance]) -> Uncertain[AmountOfSubstance]: ...
    @overload
    def __neg__(self: Uncertain[Angle]) -> Uncertain[Angle]: ...
    @overload
    def __neg__(
        self: Uncertain[AngularAcceleration],
    ) -> Uncertain[AngularAcceleration]: ...
    @overload
    def __neg__(
        self: Uncertain[AngularDisplacement],
    ) -> Uncertain[AngularDisplacement]: ...
    @overload
    def __neg__(self: Uncertain[AngularJerk]) -> Uncertain[AngularJerk]: ...
    @overload
    def __neg__(self: Uncertain[AngularMomentum]) -> Uncertain[AngularMomentum]: ...
    @overload
    def __neg__(self: Uncertain[AngularVelocity]) -> Uncertain[AngularVelocity]: ...
    @overload
    def __neg__(
        self: Uncertain[AngularVelocitySquared],
    ) -> Uncertain[AngularVelocitySquared]: ...
    @overload
    def __neg__(self: Uncertain[ApparentPower]) -> Uncertain[ApparentPower]: ...
    @overload
    def __neg__(self: Uncertain[Area]) -> Uncertain[Area]: ...
    @overload
    def __neg__(self: Uncertain[BaudRate]) -> Uncertain[BaudRate]: ...
    @overload
    def __neg__(self: Uncertain[Capacitance]) -> Uncertain[Capacitance]: ...
    @overload
    def __neg__(self: Uncertain[CatalyticActivity]) -> Uncertain[CatalyticActivity]: ...
    @overload
    def __neg__(self: Uncertain[Charge]) -> Uncertain[Charge]: ...
    @overload
    def __neg__(self: Uncertain[Conductance]) -> Uncertain[Conductance]: ...
    @overload
    def __neg__(self: Uncertain[Current]) -> Uncertain[Current]: ...
    @overload
    def __neg__(self: Uncertain[CurrentDensity]) -> Uncertain[CurrentDensity]: ...
    @overload
    def __neg__(self: Uncertain[CurrentSquared]) -> Uncertain[CurrentSquared]: ...
    @overload
    def __neg__(self: Uncertain[Data]) -> Uncertain[Data]: ...
    @overload
    def __neg__(self: Uncertain[DataRate]) -> Uncertain[DataRate]: ...
    @overload
    def __neg__(self: Uncertain[Density]) -> Uncertain[Density]: ...
    @overload
    def __neg__(self: Uncertain[DynamicViscosity]) -> Uncertain[DynamicViscosity]: ...
    @overload
    def __neg__(
        self: Uncertain[ElectricFieldStrength],
    ) -> Uncertain[ElectricFieldStrength]: ...
    @overload
    def __neg__(
        self: Uncertain[ElectricFieldStrengthSquared],
    ) -> Uncertain[ElectricFieldStrengthSquared]: ...
    @overload
    def __neg__(
        self: Uncertain[ElectricFluxDensity],
    ) -> Uncertain[ElectricFluxDensity]: ...
    @overload
    def __neg__(
        self: Uncertain[ElectricalConductivity],
    ) -> Uncertain[ElectricalConductivity]: ...
    @overload
    def __neg__(
        self: Uncertain[ElectricalResistivity],
    ) -> Uncertain[ElectricalResistivity]: ...
    @overload
    def __neg__(self: Uncertain[Energy]) -> Uncertain[Energy]: ...
    @overload
    def __neg__(self: Uncertain[EnergyDensity]) -> Uncertain[EnergyDensity]: ...
    @overload
    def __neg__(self: Uncertain[EntitiesPerAmount]) -> Uncertain[EntitiesPerAmount]: ...
    @overload
    def __neg__(self: Uncertain[Entropy]) -> Uncertain[Entropy]: ...
    @overload
    def __neg__(self: Uncertain[EquivalentDose]) -> Uncertain[EquivalentDose]: ...
    @overload
    def __neg__(
        self: Uncertain[EquivalentDoseRate],
    ) -> Uncertain[EquivalentDoseRate]: ...
    @overload
    def __neg__(self: Uncertain[Exposure]) -> Uncertain[Exposure]: ...
    @overload
    def __neg__(self: Uncertain[ExposureRate]) -> Uncertain[ExposureRate]: ...
    @overload
    def __neg__(self: Uncertain[FirstMomentOfMass]) -> Uncertain[FirstMomentOfMass]: ...
    @overload
    def __neg__(self: Uncertain[Fluence]) -> Uncertain[Fluence]: ...
    @overload
    def __neg__(self: Uncertain[Force]) -> Uncertain[Force]: ...
    @overload
    def __neg__(self: Uncertain[Frequency]) -> Uncertain[Frequency]: ...
    @overload
    def __neg__(self: Uncertain[HeatCapacity]) -> Uncertain[HeatCapacity]: ...
    @overload
    def __neg__(self: Uncertain[HeatFlux]) -> Uncertain[HeatFlux]: ...
    @overload
    def __neg__(self: Uncertain[HeatingRate]) -> Uncertain[HeatingRate]: ...
    @overload
    def __neg__(self: Uncertain[Illuminance]) -> Uncertain[Illuminance]: ...
    @overload
    def __neg__(self: Uncertain[Impedance]) -> Uncertain[Impedance]: ...
    @overload
    def __neg__(self: Uncertain[Impulse]) -> Uncertain[Impulse]: ...
    @overload
    def __neg__(self: Uncertain[Inductance]) -> Uncertain[Inductance]: ...
    @overload
    def __neg__(self: Uncertain[Jerk]) -> Uncertain[Jerk]: ...
    @overload
    def __neg__(
        self: Uncertain[KinematicViscosity],
    ) -> Uncertain[KinematicViscosity]: ...
    @overload
    def __neg__(self: Uncertain[Length]) -> Uncertain[Length]: ...
    @overload
    def __neg__(
        self: Uncertain[LinearChargeDensity],
    ) -> Uncertain[LinearChargeDensity]: ...
    @overload
    def __neg__(self: Uncertain[LogarithmicRatio]) -> Uncertain[LogarithmicRatio]: ...
    @overload
    def __neg__(self: Uncertain[Luminance]) -> Uncertain[Luminance]: ...
    @overload
    def __neg__(self: Uncertain[LuminousEfficacy]) -> Uncertain[LuminousEfficacy]: ...
    @overload
    def __neg__(self: Uncertain[LuminousEnergy]) -> Uncertain[LuminousEnergy]: ...
    @overload
    def __neg__(self: Uncertain[LuminousExposure]) -> Uncertain[LuminousExposure]: ...
    @overload
    def __neg__(self: Uncertain[LuminousFlux]) -> Uncertain[LuminousFlux]: ...
    @overload
    def __neg__(self: Uncertain[LuminousIntensity]) -> Uncertain[LuminousIntensity]: ...
    @overload
    def __neg__(
        self: Uncertain[MagneticFieldStrength],
    ) -> Uncertain[MagneticFieldStrength]: ...
    @overload
    def __neg__(self: Uncertain[MagneticFlux]) -> Uncertain[MagneticFlux]: ...
    @overload
    def __neg__(
        self: Uncertain[MagneticFluxDensity],
    ) -> Uncertain[MagneticFluxDensity]: ...
    @overload
    def __neg__(self: Uncertain[Magnetization]) -> Uncertain[Magnetization]: ...
    @overload
    def __neg__(self: Uncertain[Mass]) -> Uncertain[Mass]: ...
    @overload
    def __neg__(self: Uncertain[MassFlowRate]) -> Uncertain[MassFlowRate]: ...
    @overload
    def __neg__(self: Uncertain[Molality]) -> Uncertain[Molality]: ...
    @overload
    def __neg__(self: Uncertain[MolarCharge]) -> Uncertain[MolarCharge]: ...
    @overload
    def __neg__(
        self: Uncertain[MolarConcentration],
    ) -> Uncertain[MolarConcentration]: ...
    @overload
    def __neg__(self: Uncertain[MolarEnergy]) -> Uncertain[MolarEnergy]: ...
    @overload
    def __neg__(self: Uncertain[MolarEntropy]) -> Uncertain[MolarEntropy]: ...
    @overload
    def __neg__(self: Uncertain[MolarFlowRate]) -> Uncertain[MolarFlowRate]: ...
    @overload
    def __neg__(self: Uncertain[MolarHeatCapacity]) -> Uncertain[MolarHeatCapacity]: ...
    @overload
    def __neg__(self: Uncertain[MolarMass]) -> Uncertain[MolarMass]: ...
    @overload
    def __neg__(self: Uncertain[MolarVolume]) -> Uncertain[MolarVolume]: ...
    @overload
    def __neg__(self: Uncertain[MomentOfInertia]) -> Uncertain[MomentOfInertia]: ...
    @overload
    def __neg__(self: Uncertain[Momentum]) -> Uncertain[Momentum]: ...
    @overload
    def __neg__(self: Uncertain[Permeability]) -> Uncertain[Permeability]: ...
    @overload
    def __neg__(self: Uncertain[Permittivity]) -> Uncertain[Permittivity]: ...
    @overload
    def __neg__(self: Uncertain[Power]) -> Uncertain[Power]: ...
    @overload
    def __neg__(self: Uncertain[Pressure]) -> Uncertain[Pressure]: ...
    @overload
    def __neg__(self: Uncertain[Proportion]) -> Uncertain[Proportion]: ...
    @overload
    def __neg__(self: Uncertain[Reactance]) -> Uncertain[Reactance]: ...
    @overload
    def __neg__(self: Uncertain[ReactivePower]) -> Uncertain[ReactivePower]: ...
    @overload
    def __neg__(self: Uncertain[Resistance]) -> Uncertain[Resistance]: ...
    @overload
    def __neg__(
        self: Uncertain[ResistancePerLength],
    ) -> Uncertain[ResistancePerLength]: ...
    @overload
    def __neg__(self: Uncertain[SampleRate]) -> Uncertain[SampleRate]: ...
    @overload
    def __neg__(self: Uncertain[SamplingPeriod]) -> Uncertain[SamplingPeriod]: ...
    @overload
    def __neg__(self: Uncertain[Snap]) -> Uncertain[Snap]: ...
    @overload
    def __neg__(self: Uncertain[SolidAngle]) -> Uncertain[SolidAngle]: ...
    @overload
    def __neg__(self: Uncertain[SpecificActivity]) -> Uncertain[SpecificActivity]: ...
    @overload
    def __neg__(self: Uncertain[SpecificCharge]) -> Uncertain[SpecificCharge]: ...
    @overload
    def __neg__(self: Uncertain[SpecificCurrent]) -> Uncertain[SpecificCurrent]: ...
    @overload
    def __neg__(self: Uncertain[SpecificEnergy]) -> Uncertain[SpecificEnergy]: ...
    @overload
    def __neg__(self: Uncertain[SpecificEntropy]) -> Uncertain[SpecificEntropy]: ...
    @overload
    def __neg__(
        self: Uncertain[SpecificHeatCapacity],
    ) -> Uncertain[SpecificHeatCapacity]: ...
    @overload
    def __neg__(self: Uncertain[SpecificPower]) -> Uncertain[SpecificPower]: ...
    @overload
    def __neg__(self: Uncertain[Stress]) -> Uncertain[Stress]: ...
    @overload
    def __neg__(self: Uncertain[SurfaceActivity]) -> Uncertain[SurfaceActivity]: ...
    @overload
    def __neg__(
        self: Uncertain[SurfaceChargeDensity],
    ) -> Uncertain[SurfaceChargeDensity]: ...
    @overload
    def __neg__(self: Uncertain[SurfaceTension]) -> Uncertain[SurfaceTension]: ...
    @overload
    def __neg__(self: Uncertain[TemperatureDelta]) -> Uncertain[TemperatureDelta]: ...
    @overload
    def __neg__(
        self: Uncertain[TemperatureGradient],
    ) -> Uncertain[TemperatureGradient]: ...
    @overload
    def __neg__(
        self: Uncertain[ThermalConductivity],
    ) -> Uncertain[ThermalConductivity]: ...
    @overload
    def __neg__(self: Uncertain[Time]) -> Uncertain[Time]: ...
    @overload
    def __neg__(self: Uncertain[TimeCubed]) -> Uncertain[TimeCubed]: ...
    @overload
    def __neg__(self: Uncertain[TimeFourthPower]) -> Uncertain[TimeFourthPower]: ...
    @overload
    def __neg__(self: Uncertain[TimeSquared]) -> Uncertain[TimeSquared]: ...
    @overload
    def __neg__(self: Uncertain[Torque]) -> Uncertain[Torque]: ...
    @overload
    def __neg__(self: Uncertain[Velocity]) -> Uncertain[Velocity]: ...
    @overload
    def __neg__(self: Uncertain[VelocitySquared]) -> Uncertain[VelocitySquared]: ...
    @overload
    def __neg__(self: Uncertain[Voltage]) -> Uncertain[Voltage]: ...
    @overload
    def __neg__(self: Uncertain[VoltageSquared]) -> Uncertain[VoltageSquared]: ...
    @overload
    def __neg__(self: Uncertain[Volume]) -> Uncertain[Volume]: ...
    @overload
    def __neg__(
        self: Uncertain[VolumeChargeDensity],
    ) -> Uncertain[VolumeChargeDensity]: ...
    @overload
    def __neg__(
        self: Uncertain[VolumetricFlowRate],
    ) -> Uncertain[VolumetricFlowRate]: ...

    # END GENERATED

    def __neg__(self) -> Uncertain[Any]:
        """Negate the value and keep its standard uncertainty."""
        nominal: Any = self._nominal
        return _construct(operator.neg(nominal), self._uncertainty)

    # BEGIN GENERATED uncertainty __mul__
    @overload
    def __mul__(
        self: Uncertain[AbsorbedDose], other: Numeric
    ) -> Uncertain[AbsorbedDose]: ...
    @overload
    def __mul__(
        self: Uncertain[AbsorbedDoseRate], other: Numeric
    ) -> Uncertain[AbsorbedDoseRate]: ...
    @overload
    def __mul__(
        self: Uncertain[Acceleration], other: Numeric
    ) -> Uncertain[Acceleration]: ...
    @overload
    def __mul__(self: Uncertain[Activity], other: Numeric) -> Uncertain[Activity]: ...
    @overload
    def __mul__(
        self: Uncertain[ActivityConcentration], other: Numeric
    ) -> Uncertain[ActivityConcentration]: ...
    @overload
    def __mul__(
        self: Uncertain[AmountOfSubstance], other: Numeric
    ) -> Uncertain[AmountOfSubstance]: ...
    @overload
    def __mul__(self: Uncertain[Angle], other: Numeric) -> Uncertain[Angle]: ...
    @overload
    def __mul__(
        self: Uncertain[AngularAcceleration], other: Numeric
    ) -> Uncertain[AngularAcceleration]: ...
    @overload
    def __mul__(
        self: Uncertain[AngularDisplacement], other: Numeric
    ) -> Uncertain[AngularDisplacement]: ...
    @overload
    def __mul__(
        self: Uncertain[AngularJerk], other: Numeric
    ) -> Uncertain[AngularJerk]: ...
    @overload
    def __mul__(
        self: Uncertain[AngularMomentum], other: Numeric
    ) -> Uncertain[AngularMomentum]: ...
    @overload
    def __mul__(
        self: Uncertain[AngularVelocity], other: Numeric
    ) -> Uncertain[AngularVelocity]: ...
    @overload
    def __mul__(
        self: Uncertain[AngularVelocitySquared], other: Numeric
    ) -> Uncertain[AngularVelocitySquared]: ...
    @overload
    def __mul__(
        self: Uncertain[ApparentPower], other: Numeric
    ) -> Uncertain[ApparentPower]: ...
    @overload
    def __mul__(self: Uncertain[Area], other: Numeric) -> Uncertain[Area]: ...
    @overload
    def __mul__(self: Uncertain[BaudRate], other: Numeric) -> Uncertain[BaudRate]: ...
    @overload
    def __mul__(
        self: Uncertain[Capacitance], other: Numeric
    ) -> Uncertain[Capacitance]: ...
    @overload
    def __mul__(
        self: Uncertain[CatalyticActivity], other: Numeric
    ) -> Uncertain[CatalyticActivity]: ...
    @overload
    def __mul__(self: Uncertain[Charge], other: Numeric) -> Uncertain[Charge]: ...
    @overload
    def __mul__(
        self: Uncertain[Conductance], other: Numeric
    ) -> Uncertain[Conductance]: ...
    @overload
    def __mul__(self: Uncertain[Current], other: Numeric) -> Uncertain[Current]: ...
    @overload
    def __mul__(
        self: Uncertain[CurrentDensity], other: Numeric
    ) -> Uncertain[CurrentDensity]: ...
    @overload
    def __mul__(
        self: Uncertain[CurrentSquared], other: Numeric
    ) -> Uncertain[CurrentSquared]: ...
    @overload
    def __mul__(self: Uncertain[Data], other: Numeric) -> Uncertain[Data]: ...
    @overload
    def __mul__(self: Uncertain[DataRate], other: Numeric) -> Uncertain[DataRate]: ...
    @overload
    def __mul__(self: Uncertain[Density], other: Numeric) -> Uncertain[Density]: ...
    @overload
    def __mul__(
        self: Uncertain[DynamicViscosity], other: Numeric
    ) -> Uncertain[DynamicViscosity]: ...
    @overload
    def __mul__(
        self: Uncertain[ElectricFieldStrength], other: Numeric
    ) -> Uncertain[ElectricFieldStrength]: ...
    @overload
    def __mul__(
        self: Uncertain[ElectricFieldStrengthSquared], other: Numeric
    ) -> Uncertain[ElectricFieldStrengthSquared]: ...
    @overload
    def __mul__(
        self: Uncertain[ElectricFluxDensity], other: Numeric
    ) -> Uncertain[ElectricFluxDensity]: ...
    @overload
    def __mul__(
        self: Uncertain[ElectricalConductivity], other: Numeric
    ) -> Uncertain[ElectricalConductivity]: ...
    @overload
    def __mul__(
        self: Uncertain[ElectricalResistivity], other: Numeric
    ) -> Uncertain[ElectricalResistivity]: ...
    @overload
    def __mul__(self: Uncertain[Energy], other: Numeric) -> Uncertain[Energy]: ...
    @overload
    def __mul__(
        self: Uncertain[EnergyDensity], other: Numeric
    ) -> Uncertain[EnergyDensity]: ...
    @overload
    def __mul__(
        self: Uncertain[EntitiesPerAmount], other: Numeric
    ) -> Uncertain[EntitiesPerAmount]: ...
    @overload
    def __mul__(self: Uncertain[Entropy], other: Numeric) -> Uncertain[Entropy]: ...
    @overload
    def __mul__(
        self: Uncertain[EquivalentDose], other: Numeric
    ) -> Uncertain[EquivalentDose]: ...
    @overload
    def __mul__(
        self: Uncertain[EquivalentDoseRate], other: Numeric
    ) -> Uncertain[EquivalentDoseRate]: ...
    @overload
    def __mul__(self: Uncertain[Exposure], other: Numeric) -> Uncertain[Exposure]: ...
    @overload
    def __mul__(
        self: Uncertain[ExposureRate], other: Numeric
    ) -> Uncertain[ExposureRate]: ...
    @overload
    def __mul__(
        self: Uncertain[FirstMomentOfMass], other: Numeric
    ) -> Uncertain[FirstMomentOfMass]: ...
    @overload
    def __mul__(self: Uncertain[Fluence], other: Numeric) -> Uncertain[Fluence]: ...
    @overload
    def __mul__(self: Uncertain[Force], other: Numeric) -> Uncertain[Force]: ...
    @overload
    def __mul__(self: Uncertain[Frequency], other: Numeric) -> Uncertain[Frequency]: ...
    @overload
    def __mul__(
        self: Uncertain[HeatCapacity], other: Numeric
    ) -> Uncertain[HeatCapacity]: ...
    @overload
    def __mul__(self: Uncertain[HeatFlux], other: Numeric) -> Uncertain[HeatFlux]: ...
    @overload
    def __mul__(
        self: Uncertain[HeatingRate], other: Numeric
    ) -> Uncertain[HeatingRate]: ...
    @overload
    def __mul__(
        self: Uncertain[Illuminance], other: Numeric
    ) -> Uncertain[Illuminance]: ...
    @overload
    def __mul__(self: Uncertain[Impedance], other: Numeric) -> Uncertain[Impedance]: ...
    @overload
    def __mul__(self: Uncertain[Impulse], other: Numeric) -> Uncertain[Impulse]: ...
    @overload
    def __mul__(
        self: Uncertain[Inductance], other: Numeric
    ) -> Uncertain[Inductance]: ...
    @overload
    def __mul__(self: Uncertain[Jerk], other: Numeric) -> Uncertain[Jerk]: ...
    @overload
    def __mul__(
        self: Uncertain[KinematicViscosity], other: Numeric
    ) -> Uncertain[KinematicViscosity]: ...
    @overload
    def __mul__(self: Uncertain[Length], other: Numeric) -> Uncertain[Length]: ...
    @overload
    def __mul__(
        self: Uncertain[LinearChargeDensity], other: Numeric
    ) -> Uncertain[LinearChargeDensity]: ...
    @overload
    def __mul__(
        self: Uncertain[LogarithmicRatio], other: Numeric
    ) -> Uncertain[LogarithmicRatio]: ...
    @overload
    def __mul__(self: Uncertain[Luminance], other: Numeric) -> Uncertain[Luminance]: ...
    @overload
    def __mul__(
        self: Uncertain[LuminousEfficacy], other: Numeric
    ) -> Uncertain[LuminousEfficacy]: ...
    @overload
    def __mul__(
        self: Uncertain[LuminousEnergy], other: Numeric
    ) -> Uncertain[LuminousEnergy]: ...
    @overload
    def __mul__(
        self: Uncertain[LuminousExposure], other: Numeric
    ) -> Uncertain[LuminousExposure]: ...
    @overload
    def __mul__(
        self: Uncertain[LuminousFlux], other: Numeric
    ) -> Uncertain[LuminousFlux]: ...
    @overload
    def __mul__(
        self: Uncertain[LuminousIntensity], other: Numeric
    ) -> Uncertain[LuminousIntensity]: ...
    @overload
    def __mul__(
        self: Uncertain[MagneticFieldStrength], other: Numeric
    ) -> Uncertain[MagneticFieldStrength]: ...
    @overload
    def __mul__(
        self: Uncertain[MagneticFlux], other: Numeric
    ) -> Uncertain[MagneticFlux]: ...
    @overload
    def __mul__(
        self: Uncertain[MagneticFluxDensity], other: Numeric
    ) -> Uncertain[MagneticFluxDensity]: ...
    @overload
    def __mul__(
        self: Uncertain[Magnetization], other: Numeric
    ) -> Uncertain[Magnetization]: ...
    @overload
    def __mul__(self: Uncertain[Mass], other: Numeric) -> Uncertain[Mass]: ...
    @overload
    def __mul__(
        self: Uncertain[MassFlowRate], other: Numeric
    ) -> Uncertain[MassFlowRate]: ...
    @overload
    def __mul__(self: Uncertain[Molality], other: Numeric) -> Uncertain[Molality]: ...
    @overload
    def __mul__(
        self: Uncertain[MolarCharge], other: Numeric
    ) -> Uncertain[MolarCharge]: ...
    @overload
    def __mul__(
        self: Uncertain[MolarConcentration], other: Numeric
    ) -> Uncertain[MolarConcentration]: ...
    @overload
    def __mul__(
        self: Uncertain[MolarEnergy], other: Numeric
    ) -> Uncertain[MolarEnergy]: ...
    @overload
    def __mul__(
        self: Uncertain[MolarEntropy], other: Numeric
    ) -> Uncertain[MolarEntropy]: ...
    @overload
    def __mul__(
        self: Uncertain[MolarFlowRate], other: Numeric
    ) -> Uncertain[MolarFlowRate]: ...
    @overload
    def __mul__(
        self: Uncertain[MolarHeatCapacity], other: Numeric
    ) -> Uncertain[MolarHeatCapacity]: ...
    @overload
    def __mul__(self: Uncertain[MolarMass], other: Numeric) -> Uncertain[MolarMass]: ...
    @overload
    def __mul__(
        self: Uncertain[MolarVolume], other: Numeric
    ) -> Uncertain[MolarVolume]: ...
    @overload
    def __mul__(
        self: Uncertain[MomentOfInertia], other: Numeric
    ) -> Uncertain[MomentOfInertia]: ...
    @overload
    def __mul__(self: Uncertain[Momentum], other: Numeric) -> Uncertain[Momentum]: ...
    @overload
    def __mul__(
        self: Uncertain[Permeability], other: Numeric
    ) -> Uncertain[Permeability]: ...
    @overload
    def __mul__(
        self: Uncertain[Permittivity], other: Numeric
    ) -> Uncertain[Permittivity]: ...
    @overload
    def __mul__(self: Uncertain[Power], other: Numeric) -> Uncertain[Power]: ...
    @overload
    def __mul__(self: Uncertain[Pressure], other: Numeric) -> Uncertain[Pressure]: ...
    @overload
    def __mul__(
        self: Uncertain[Proportion], other: Numeric
    ) -> Uncertain[Proportion]: ...
    @overload
    def __mul__(self: Uncertain[Reactance], other: Numeric) -> Uncertain[Reactance]: ...
    @overload
    def __mul__(
        self: Uncertain[ReactivePower], other: Numeric
    ) -> Uncertain[ReactivePower]: ...
    @overload
    def __mul__(
        self: Uncertain[Resistance], other: Numeric
    ) -> Uncertain[Resistance]: ...
    @overload
    def __mul__(
        self: Uncertain[ResistancePerLength], other: Numeric
    ) -> Uncertain[ResistancePerLength]: ...
    @overload
    def __mul__(
        self: Uncertain[SampleRate], other: Numeric
    ) -> Uncertain[SampleRate]: ...
    @overload
    def __mul__(
        self: Uncertain[SamplingPeriod], other: Numeric
    ) -> Uncertain[SamplingPeriod]: ...
    @overload
    def __mul__(self: Uncertain[Snap], other: Numeric) -> Uncertain[Snap]: ...
    @overload
    def __mul__(
        self: Uncertain[SolidAngle], other: Numeric
    ) -> Uncertain[SolidAngle]: ...
    @overload
    def __mul__(
        self: Uncertain[SpecificActivity], other: Numeric
    ) -> Uncertain[SpecificActivity]: ...
    @overload
    def __mul__(
        self: Uncertain[SpecificCharge], other: Numeric
    ) -> Uncertain[SpecificCharge]: ...
    @overload
    def __mul__(
        self: Uncertain[SpecificCurrent], other: Numeric
    ) -> Uncertain[SpecificCurrent]: ...
    @overload
    def __mul__(
        self: Uncertain[SpecificEnergy], other: Numeric
    ) -> Uncertain[SpecificEnergy]: ...
    @overload
    def __mul__(
        self: Uncertain[SpecificEntropy], other: Numeric
    ) -> Uncertain[SpecificEntropy]: ...
    @overload
    def __mul__(
        self: Uncertain[SpecificHeatCapacity], other: Numeric
    ) -> Uncertain[SpecificHeatCapacity]: ...
    @overload
    def __mul__(
        self: Uncertain[SpecificPower], other: Numeric
    ) -> Uncertain[SpecificPower]: ...
    @overload
    def __mul__(self: Uncertain[Stress], other: Numeric) -> Uncertain[Stress]: ...
    @overload
    def __mul__(
        self: Uncertain[SurfaceActivity], other: Numeric
    ) -> Uncertain[SurfaceActivity]: ...
    @overload
    def __mul__(
        self: Uncertain[SurfaceChargeDensity], other: Numeric
    ) -> Uncertain[SurfaceChargeDensity]: ...
    @overload
    def __mul__(
        self: Uncertain[SurfaceTension], other: Numeric
    ) -> Uncertain[SurfaceTension]: ...
    @overload
    def __mul__(
        self: Uncertain[TemperatureDelta], other: Numeric
    ) -> Uncertain[TemperatureDelta]: ...
    @overload
    def __mul__(
        self: Uncertain[TemperatureGradient], other: Numeric
    ) -> Uncertain[TemperatureGradient]: ...
    @overload
    def __mul__(
        self: Uncertain[ThermalConductivity], other: Numeric
    ) -> Uncertain[ThermalConductivity]: ...
    @overload
    def __mul__(self: Uncertain[Time], other: Numeric) -> Uncertain[Time]: ...
    @overload
    def __mul__(self: Uncertain[TimeCubed], other: Numeric) -> Uncertain[TimeCubed]: ...
    @overload
    def __mul__(
        self: Uncertain[TimeFourthPower], other: Numeric
    ) -> Uncertain[TimeFourthPower]: ...
    @overload
    def __mul__(
        self: Uncertain[TimeSquared], other: Numeric
    ) -> Uncertain[TimeSquared]: ...
    @overload
    def __mul__(self: Uncertain[Torque], other: Numeric) -> Uncertain[Torque]: ...
    @overload
    def __mul__(self: Uncertain[Velocity], other: Numeric) -> Uncertain[Velocity]: ...
    @overload
    def __mul__(
        self: Uncertain[VelocitySquared], other: Numeric
    ) -> Uncertain[VelocitySquared]: ...
    @overload
    def __mul__(self: Uncertain[Voltage], other: Numeric) -> Uncertain[Voltage]: ...
    @overload
    def __mul__(
        self: Uncertain[VoltageSquared], other: Numeric
    ) -> Uncertain[VoltageSquared]: ...
    @overload
    def __mul__(self: Uncertain[Volume], other: Numeric) -> Uncertain[Volume]: ...
    @overload
    def __mul__(
        self: Uncertain[VolumeChargeDensity], other: Numeric
    ) -> Uncertain[VolumeChargeDensity]: ...
    @overload
    def __mul__(
        self: Uncertain[VolumetricFlowRate], other: Numeric
    ) -> Uncertain[VolumetricFlowRate]: ...

    # END GENERATED

    def __mul__(self, other: Numeric) -> Any:
        """Scale the value and its uncertainty by a plain number."""
        if not isinstance(other, Numeric):
            return NotImplemented
        factor = to_exact(other)
        nominal: Any = self._nominal
        return _construct(
            nominal * factor,
            _scaled_uncertainty(self._uncertainty, factor),
        )

    # BEGIN GENERATED uncertainty __rmul__
    @overload
    def __rmul__(
        self: Uncertain[AbsorbedDose], other: Numeric
    ) -> Uncertain[AbsorbedDose]: ...
    @overload
    def __rmul__(
        self: Uncertain[AbsorbedDoseRate], other: Numeric
    ) -> Uncertain[AbsorbedDoseRate]: ...
    @overload
    def __rmul__(
        self: Uncertain[Acceleration], other: Numeric
    ) -> Uncertain[Acceleration]: ...
    @overload
    def __rmul__(self: Uncertain[Activity], other: Numeric) -> Uncertain[Activity]: ...
    @overload
    def __rmul__(
        self: Uncertain[ActivityConcentration], other: Numeric
    ) -> Uncertain[ActivityConcentration]: ...
    @overload
    def __rmul__(
        self: Uncertain[AmountOfSubstance], other: Numeric
    ) -> Uncertain[AmountOfSubstance]: ...
    @overload
    def __rmul__(self: Uncertain[Angle], other: Numeric) -> Uncertain[Angle]: ...
    @overload
    def __rmul__(
        self: Uncertain[AngularAcceleration], other: Numeric
    ) -> Uncertain[AngularAcceleration]: ...
    @overload
    def __rmul__(
        self: Uncertain[AngularDisplacement], other: Numeric
    ) -> Uncertain[AngularDisplacement]: ...
    @overload
    def __rmul__(
        self: Uncertain[AngularJerk], other: Numeric
    ) -> Uncertain[AngularJerk]: ...
    @overload
    def __rmul__(
        self: Uncertain[AngularMomentum], other: Numeric
    ) -> Uncertain[AngularMomentum]: ...
    @overload
    def __rmul__(
        self: Uncertain[AngularVelocity], other: Numeric
    ) -> Uncertain[AngularVelocity]: ...
    @overload
    def __rmul__(
        self: Uncertain[AngularVelocitySquared], other: Numeric
    ) -> Uncertain[AngularVelocitySquared]: ...
    @overload
    def __rmul__(
        self: Uncertain[ApparentPower], other: Numeric
    ) -> Uncertain[ApparentPower]: ...
    @overload
    def __rmul__(self: Uncertain[Area], other: Numeric) -> Uncertain[Area]: ...
    @overload
    def __rmul__(self: Uncertain[BaudRate], other: Numeric) -> Uncertain[BaudRate]: ...
    @overload
    def __rmul__(
        self: Uncertain[Capacitance], other: Numeric
    ) -> Uncertain[Capacitance]: ...
    @overload
    def __rmul__(
        self: Uncertain[CatalyticActivity], other: Numeric
    ) -> Uncertain[CatalyticActivity]: ...
    @overload
    def __rmul__(self: Uncertain[Charge], other: Numeric) -> Uncertain[Charge]: ...
    @overload
    def __rmul__(
        self: Uncertain[Conductance], other: Numeric
    ) -> Uncertain[Conductance]: ...
    @overload
    def __rmul__(self: Uncertain[Current], other: Numeric) -> Uncertain[Current]: ...
    @overload
    def __rmul__(
        self: Uncertain[CurrentDensity], other: Numeric
    ) -> Uncertain[CurrentDensity]: ...
    @overload
    def __rmul__(
        self: Uncertain[CurrentSquared], other: Numeric
    ) -> Uncertain[CurrentSquared]: ...
    @overload
    def __rmul__(self: Uncertain[Data], other: Numeric) -> Uncertain[Data]: ...
    @overload
    def __rmul__(self: Uncertain[DataRate], other: Numeric) -> Uncertain[DataRate]: ...
    @overload
    def __rmul__(self: Uncertain[Density], other: Numeric) -> Uncertain[Density]: ...
    @overload
    def __rmul__(
        self: Uncertain[DynamicViscosity], other: Numeric
    ) -> Uncertain[DynamicViscosity]: ...
    @overload
    def __rmul__(
        self: Uncertain[ElectricFieldStrength], other: Numeric
    ) -> Uncertain[ElectricFieldStrength]: ...
    @overload
    def __rmul__(
        self: Uncertain[ElectricFieldStrengthSquared], other: Numeric
    ) -> Uncertain[ElectricFieldStrengthSquared]: ...
    @overload
    def __rmul__(
        self: Uncertain[ElectricFluxDensity], other: Numeric
    ) -> Uncertain[ElectricFluxDensity]: ...
    @overload
    def __rmul__(
        self: Uncertain[ElectricalConductivity], other: Numeric
    ) -> Uncertain[ElectricalConductivity]: ...
    @overload
    def __rmul__(
        self: Uncertain[ElectricalResistivity], other: Numeric
    ) -> Uncertain[ElectricalResistivity]: ...
    @overload
    def __rmul__(self: Uncertain[Energy], other: Numeric) -> Uncertain[Energy]: ...
    @overload
    def __rmul__(
        self: Uncertain[EnergyDensity], other: Numeric
    ) -> Uncertain[EnergyDensity]: ...
    @overload
    def __rmul__(
        self: Uncertain[EntitiesPerAmount], other: Numeric
    ) -> Uncertain[EntitiesPerAmount]: ...
    @overload
    def __rmul__(self: Uncertain[Entropy], other: Numeric) -> Uncertain[Entropy]: ...
    @overload
    def __rmul__(
        self: Uncertain[EquivalentDose], other: Numeric
    ) -> Uncertain[EquivalentDose]: ...
    @overload
    def __rmul__(
        self: Uncertain[EquivalentDoseRate], other: Numeric
    ) -> Uncertain[EquivalentDoseRate]: ...
    @overload
    def __rmul__(self: Uncertain[Exposure], other: Numeric) -> Uncertain[Exposure]: ...
    @overload
    def __rmul__(
        self: Uncertain[ExposureRate], other: Numeric
    ) -> Uncertain[ExposureRate]: ...
    @overload
    def __rmul__(
        self: Uncertain[FirstMomentOfMass], other: Numeric
    ) -> Uncertain[FirstMomentOfMass]: ...
    @overload
    def __rmul__(self: Uncertain[Fluence], other: Numeric) -> Uncertain[Fluence]: ...
    @overload
    def __rmul__(self: Uncertain[Force], other: Numeric) -> Uncertain[Force]: ...
    @overload
    def __rmul__(
        self: Uncertain[Frequency], other: Numeric
    ) -> Uncertain[Frequency]: ...
    @overload
    def __rmul__(
        self: Uncertain[HeatCapacity], other: Numeric
    ) -> Uncertain[HeatCapacity]: ...
    @overload
    def __rmul__(self: Uncertain[HeatFlux], other: Numeric) -> Uncertain[HeatFlux]: ...
    @overload
    def __rmul__(
        self: Uncertain[HeatingRate], other: Numeric
    ) -> Uncertain[HeatingRate]: ...
    @overload
    def __rmul__(
        self: Uncertain[Illuminance], other: Numeric
    ) -> Uncertain[Illuminance]: ...
    @overload
    def __rmul__(
        self: Uncertain[Impedance], other: Numeric
    ) -> Uncertain[Impedance]: ...
    @overload
    def __rmul__(self: Uncertain[Impulse], other: Numeric) -> Uncertain[Impulse]: ...
    @overload
    def __rmul__(
        self: Uncertain[Inductance], other: Numeric
    ) -> Uncertain[Inductance]: ...
    @overload
    def __rmul__(self: Uncertain[Jerk], other: Numeric) -> Uncertain[Jerk]: ...
    @overload
    def __rmul__(
        self: Uncertain[KinematicViscosity], other: Numeric
    ) -> Uncertain[KinematicViscosity]: ...
    @overload
    def __rmul__(self: Uncertain[Length], other: Numeric) -> Uncertain[Length]: ...
    @overload
    def __rmul__(
        self: Uncertain[LinearChargeDensity], other: Numeric
    ) -> Uncertain[LinearChargeDensity]: ...
    @overload
    def __rmul__(
        self: Uncertain[LogarithmicRatio], other: Numeric
    ) -> Uncertain[LogarithmicRatio]: ...
    @overload
    def __rmul__(
        self: Uncertain[Luminance], other: Numeric
    ) -> Uncertain[Luminance]: ...
    @overload
    def __rmul__(
        self: Uncertain[LuminousEfficacy], other: Numeric
    ) -> Uncertain[LuminousEfficacy]: ...
    @overload
    def __rmul__(
        self: Uncertain[LuminousEnergy], other: Numeric
    ) -> Uncertain[LuminousEnergy]: ...
    @overload
    def __rmul__(
        self: Uncertain[LuminousExposure], other: Numeric
    ) -> Uncertain[LuminousExposure]: ...
    @overload
    def __rmul__(
        self: Uncertain[LuminousFlux], other: Numeric
    ) -> Uncertain[LuminousFlux]: ...
    @overload
    def __rmul__(
        self: Uncertain[LuminousIntensity], other: Numeric
    ) -> Uncertain[LuminousIntensity]: ...
    @overload
    def __rmul__(
        self: Uncertain[MagneticFieldStrength], other: Numeric
    ) -> Uncertain[MagneticFieldStrength]: ...
    @overload
    def __rmul__(
        self: Uncertain[MagneticFlux], other: Numeric
    ) -> Uncertain[MagneticFlux]: ...
    @overload
    def __rmul__(
        self: Uncertain[MagneticFluxDensity], other: Numeric
    ) -> Uncertain[MagneticFluxDensity]: ...
    @overload
    def __rmul__(
        self: Uncertain[Magnetization], other: Numeric
    ) -> Uncertain[Magnetization]: ...
    @overload
    def __rmul__(self: Uncertain[Mass], other: Numeric) -> Uncertain[Mass]: ...
    @overload
    def __rmul__(
        self: Uncertain[MassFlowRate], other: Numeric
    ) -> Uncertain[MassFlowRate]: ...
    @overload
    def __rmul__(self: Uncertain[Molality], other: Numeric) -> Uncertain[Molality]: ...
    @overload
    def __rmul__(
        self: Uncertain[MolarCharge], other: Numeric
    ) -> Uncertain[MolarCharge]: ...
    @overload
    def __rmul__(
        self: Uncertain[MolarConcentration], other: Numeric
    ) -> Uncertain[MolarConcentration]: ...
    @overload
    def __rmul__(
        self: Uncertain[MolarEnergy], other: Numeric
    ) -> Uncertain[MolarEnergy]: ...
    @overload
    def __rmul__(
        self: Uncertain[MolarEntropy], other: Numeric
    ) -> Uncertain[MolarEntropy]: ...
    @overload
    def __rmul__(
        self: Uncertain[MolarFlowRate], other: Numeric
    ) -> Uncertain[MolarFlowRate]: ...
    @overload
    def __rmul__(
        self: Uncertain[MolarHeatCapacity], other: Numeric
    ) -> Uncertain[MolarHeatCapacity]: ...
    @overload
    def __rmul__(
        self: Uncertain[MolarMass], other: Numeric
    ) -> Uncertain[MolarMass]: ...
    @overload
    def __rmul__(
        self: Uncertain[MolarVolume], other: Numeric
    ) -> Uncertain[MolarVolume]: ...
    @overload
    def __rmul__(
        self: Uncertain[MomentOfInertia], other: Numeric
    ) -> Uncertain[MomentOfInertia]: ...
    @overload
    def __rmul__(self: Uncertain[Momentum], other: Numeric) -> Uncertain[Momentum]: ...
    @overload
    def __rmul__(
        self: Uncertain[Permeability], other: Numeric
    ) -> Uncertain[Permeability]: ...
    @overload
    def __rmul__(
        self: Uncertain[Permittivity], other: Numeric
    ) -> Uncertain[Permittivity]: ...
    @overload
    def __rmul__(self: Uncertain[Power], other: Numeric) -> Uncertain[Power]: ...
    @overload
    def __rmul__(self: Uncertain[Pressure], other: Numeric) -> Uncertain[Pressure]: ...
    @overload
    def __rmul__(
        self: Uncertain[Proportion], other: Numeric
    ) -> Uncertain[Proportion]: ...
    @overload
    def __rmul__(
        self: Uncertain[Reactance], other: Numeric
    ) -> Uncertain[Reactance]: ...
    @overload
    def __rmul__(
        self: Uncertain[ReactivePower], other: Numeric
    ) -> Uncertain[ReactivePower]: ...
    @overload
    def __rmul__(
        self: Uncertain[Resistance], other: Numeric
    ) -> Uncertain[Resistance]: ...
    @overload
    def __rmul__(
        self: Uncertain[ResistancePerLength], other: Numeric
    ) -> Uncertain[ResistancePerLength]: ...
    @overload
    def __rmul__(
        self: Uncertain[SampleRate], other: Numeric
    ) -> Uncertain[SampleRate]: ...
    @overload
    def __rmul__(
        self: Uncertain[SamplingPeriod], other: Numeric
    ) -> Uncertain[SamplingPeriod]: ...
    @overload
    def __rmul__(self: Uncertain[Snap], other: Numeric) -> Uncertain[Snap]: ...
    @overload
    def __rmul__(
        self: Uncertain[SolidAngle], other: Numeric
    ) -> Uncertain[SolidAngle]: ...
    @overload
    def __rmul__(
        self: Uncertain[SpecificActivity], other: Numeric
    ) -> Uncertain[SpecificActivity]: ...
    @overload
    def __rmul__(
        self: Uncertain[SpecificCharge], other: Numeric
    ) -> Uncertain[SpecificCharge]: ...
    @overload
    def __rmul__(
        self: Uncertain[SpecificCurrent], other: Numeric
    ) -> Uncertain[SpecificCurrent]: ...
    @overload
    def __rmul__(
        self: Uncertain[SpecificEnergy], other: Numeric
    ) -> Uncertain[SpecificEnergy]: ...
    @overload
    def __rmul__(
        self: Uncertain[SpecificEntropy], other: Numeric
    ) -> Uncertain[SpecificEntropy]: ...
    @overload
    def __rmul__(
        self: Uncertain[SpecificHeatCapacity], other: Numeric
    ) -> Uncertain[SpecificHeatCapacity]: ...
    @overload
    def __rmul__(
        self: Uncertain[SpecificPower], other: Numeric
    ) -> Uncertain[SpecificPower]: ...
    @overload
    def __rmul__(self: Uncertain[Stress], other: Numeric) -> Uncertain[Stress]: ...
    @overload
    def __rmul__(
        self: Uncertain[SurfaceActivity], other: Numeric
    ) -> Uncertain[SurfaceActivity]: ...
    @overload
    def __rmul__(
        self: Uncertain[SurfaceChargeDensity], other: Numeric
    ) -> Uncertain[SurfaceChargeDensity]: ...
    @overload
    def __rmul__(
        self: Uncertain[SurfaceTension], other: Numeric
    ) -> Uncertain[SurfaceTension]: ...
    @overload
    def __rmul__(
        self: Uncertain[TemperatureDelta], other: Numeric
    ) -> Uncertain[TemperatureDelta]: ...
    @overload
    def __rmul__(
        self: Uncertain[TemperatureGradient], other: Numeric
    ) -> Uncertain[TemperatureGradient]: ...
    @overload
    def __rmul__(
        self: Uncertain[ThermalConductivity], other: Numeric
    ) -> Uncertain[ThermalConductivity]: ...
    @overload
    def __rmul__(self: Uncertain[Time], other: Numeric) -> Uncertain[Time]: ...
    @overload
    def __rmul__(
        self: Uncertain[TimeCubed], other: Numeric
    ) -> Uncertain[TimeCubed]: ...
    @overload
    def __rmul__(
        self: Uncertain[TimeFourthPower], other: Numeric
    ) -> Uncertain[TimeFourthPower]: ...
    @overload
    def __rmul__(
        self: Uncertain[TimeSquared], other: Numeric
    ) -> Uncertain[TimeSquared]: ...
    @overload
    def __rmul__(self: Uncertain[Torque], other: Numeric) -> Uncertain[Torque]: ...
    @overload
    def __rmul__(self: Uncertain[Velocity], other: Numeric) -> Uncertain[Velocity]: ...
    @overload
    def __rmul__(
        self: Uncertain[VelocitySquared], other: Numeric
    ) -> Uncertain[VelocitySquared]: ...
    @overload
    def __rmul__(self: Uncertain[Voltage], other: Numeric) -> Uncertain[Voltage]: ...
    @overload
    def __rmul__(
        self: Uncertain[VoltageSquared], other: Numeric
    ) -> Uncertain[VoltageSquared]: ...
    @overload
    def __rmul__(self: Uncertain[Volume], other: Numeric) -> Uncertain[Volume]: ...
    @overload
    def __rmul__(
        self: Uncertain[VolumeChargeDensity], other: Numeric
    ) -> Uncertain[VolumeChargeDensity]: ...
    @overload
    def __rmul__(
        self: Uncertain[VolumetricFlowRate], other: Numeric
    ) -> Uncertain[VolumetricFlowRate]: ...

    # END GENERATED

    def __rmul__(self, other: Numeric) -> Any:
        """Scale the value and its uncertainty by a plain number on the left."""
        if not isinstance(other, Numeric):
            return NotImplemented
        factor = to_exact(other)
        nominal: Any = self._nominal
        return _construct(
            nominal * factor,
            _scaled_uncertainty(self._uncertainty, factor),
        )

    # BEGIN GENERATED uncertainty __truediv__
    @overload
    def __truediv__(
        self: Uncertain[AbsorbedDose], other: Numeric
    ) -> Uncertain[AbsorbedDose]: ...
    @overload
    def __truediv__(
        self: Uncertain[AbsorbedDoseRate], other: Numeric
    ) -> Uncertain[AbsorbedDoseRate]: ...
    @overload
    def __truediv__(
        self: Uncertain[Acceleration], other: Numeric
    ) -> Uncertain[Acceleration]: ...
    @overload
    def __truediv__(
        self: Uncertain[Activity], other: Numeric
    ) -> Uncertain[Activity]: ...
    @overload
    def __truediv__(
        self: Uncertain[ActivityConcentration], other: Numeric
    ) -> Uncertain[ActivityConcentration]: ...
    @overload
    def __truediv__(
        self: Uncertain[AmountOfSubstance], other: Numeric
    ) -> Uncertain[AmountOfSubstance]: ...
    @overload
    def __truediv__(self: Uncertain[Angle], other: Numeric) -> Uncertain[Angle]: ...
    @overload
    def __truediv__(
        self: Uncertain[AngularAcceleration], other: Numeric
    ) -> Uncertain[AngularAcceleration]: ...
    @overload
    def __truediv__(
        self: Uncertain[AngularDisplacement], other: Numeric
    ) -> Uncertain[AngularDisplacement]: ...
    @overload
    def __truediv__(
        self: Uncertain[AngularJerk], other: Numeric
    ) -> Uncertain[AngularJerk]: ...
    @overload
    def __truediv__(
        self: Uncertain[AngularMomentum], other: Numeric
    ) -> Uncertain[AngularMomentum]: ...
    @overload
    def __truediv__(
        self: Uncertain[AngularVelocity], other: Numeric
    ) -> Uncertain[AngularVelocity]: ...
    @overload
    def __truediv__(
        self: Uncertain[AngularVelocitySquared], other: Numeric
    ) -> Uncertain[AngularVelocitySquared]: ...
    @overload
    def __truediv__(
        self: Uncertain[ApparentPower], other: Numeric
    ) -> Uncertain[ApparentPower]: ...
    @overload
    def __truediv__(self: Uncertain[Area], other: Numeric) -> Uncertain[Area]: ...
    @overload
    def __truediv__(
        self: Uncertain[BaudRate], other: Numeric
    ) -> Uncertain[BaudRate]: ...
    @overload
    def __truediv__(
        self: Uncertain[Capacitance], other: Numeric
    ) -> Uncertain[Capacitance]: ...
    @overload
    def __truediv__(
        self: Uncertain[CatalyticActivity], other: Numeric
    ) -> Uncertain[CatalyticActivity]: ...
    @overload
    def __truediv__(self: Uncertain[Charge], other: Numeric) -> Uncertain[Charge]: ...
    @overload
    def __truediv__(
        self: Uncertain[Conductance], other: Numeric
    ) -> Uncertain[Conductance]: ...
    @overload
    def __truediv__(self: Uncertain[Current], other: Numeric) -> Uncertain[Current]: ...
    @overload
    def __truediv__(
        self: Uncertain[CurrentDensity], other: Numeric
    ) -> Uncertain[CurrentDensity]: ...
    @overload
    def __truediv__(
        self: Uncertain[CurrentSquared], other: Numeric
    ) -> Uncertain[CurrentSquared]: ...
    @overload
    def __truediv__(self: Uncertain[Data], other: Numeric) -> Uncertain[Data]: ...
    @overload
    def __truediv__(
        self: Uncertain[DataRate], other: Numeric
    ) -> Uncertain[DataRate]: ...
    @overload
    def __truediv__(self: Uncertain[Density], other: Numeric) -> Uncertain[Density]: ...
    @overload
    def __truediv__(
        self: Uncertain[DynamicViscosity], other: Numeric
    ) -> Uncertain[DynamicViscosity]: ...
    @overload
    def __truediv__(
        self: Uncertain[ElectricFieldStrength], other: Numeric
    ) -> Uncertain[ElectricFieldStrength]: ...
    @overload
    def __truediv__(
        self: Uncertain[ElectricFieldStrengthSquared], other: Numeric
    ) -> Uncertain[ElectricFieldStrengthSquared]: ...
    @overload
    def __truediv__(
        self: Uncertain[ElectricFluxDensity], other: Numeric
    ) -> Uncertain[ElectricFluxDensity]: ...
    @overload
    def __truediv__(
        self: Uncertain[ElectricalConductivity], other: Numeric
    ) -> Uncertain[ElectricalConductivity]: ...
    @overload
    def __truediv__(
        self: Uncertain[ElectricalResistivity], other: Numeric
    ) -> Uncertain[ElectricalResistivity]: ...
    @overload
    def __truediv__(self: Uncertain[Energy], other: Numeric) -> Uncertain[Energy]: ...
    @overload
    def __truediv__(
        self: Uncertain[EnergyDensity], other: Numeric
    ) -> Uncertain[EnergyDensity]: ...
    @overload
    def __truediv__(
        self: Uncertain[EntitiesPerAmount], other: Numeric
    ) -> Uncertain[EntitiesPerAmount]: ...
    @overload
    def __truediv__(self: Uncertain[Entropy], other: Numeric) -> Uncertain[Entropy]: ...
    @overload
    def __truediv__(
        self: Uncertain[EquivalentDose], other: Numeric
    ) -> Uncertain[EquivalentDose]: ...
    @overload
    def __truediv__(
        self: Uncertain[EquivalentDoseRate], other: Numeric
    ) -> Uncertain[EquivalentDoseRate]: ...
    @overload
    def __truediv__(
        self: Uncertain[Exposure], other: Numeric
    ) -> Uncertain[Exposure]: ...
    @overload
    def __truediv__(
        self: Uncertain[ExposureRate], other: Numeric
    ) -> Uncertain[ExposureRate]: ...
    @overload
    def __truediv__(
        self: Uncertain[FirstMomentOfMass], other: Numeric
    ) -> Uncertain[FirstMomentOfMass]: ...
    @overload
    def __truediv__(self: Uncertain[Fluence], other: Numeric) -> Uncertain[Fluence]: ...
    @overload
    def __truediv__(self: Uncertain[Force], other: Numeric) -> Uncertain[Force]: ...
    @overload
    def __truediv__(
        self: Uncertain[Frequency], other: Numeric
    ) -> Uncertain[Frequency]: ...
    @overload
    def __truediv__(
        self: Uncertain[HeatCapacity], other: Numeric
    ) -> Uncertain[HeatCapacity]: ...
    @overload
    def __truediv__(
        self: Uncertain[HeatFlux], other: Numeric
    ) -> Uncertain[HeatFlux]: ...
    @overload
    def __truediv__(
        self: Uncertain[HeatingRate], other: Numeric
    ) -> Uncertain[HeatingRate]: ...
    @overload
    def __truediv__(
        self: Uncertain[Illuminance], other: Numeric
    ) -> Uncertain[Illuminance]: ...
    @overload
    def __truediv__(
        self: Uncertain[Impedance], other: Numeric
    ) -> Uncertain[Impedance]: ...
    @overload
    def __truediv__(self: Uncertain[Impulse], other: Numeric) -> Uncertain[Impulse]: ...
    @overload
    def __truediv__(
        self: Uncertain[Inductance], other: Numeric
    ) -> Uncertain[Inductance]: ...
    @overload
    def __truediv__(self: Uncertain[Jerk], other: Numeric) -> Uncertain[Jerk]: ...
    @overload
    def __truediv__(
        self: Uncertain[KinematicViscosity], other: Numeric
    ) -> Uncertain[KinematicViscosity]: ...
    @overload
    def __truediv__(self: Uncertain[Length], other: Numeric) -> Uncertain[Length]: ...
    @overload
    def __truediv__(
        self: Uncertain[LinearChargeDensity], other: Numeric
    ) -> Uncertain[LinearChargeDensity]: ...
    @overload
    def __truediv__(
        self: Uncertain[LogarithmicRatio], other: Numeric
    ) -> Uncertain[LogarithmicRatio]: ...
    @overload
    def __truediv__(
        self: Uncertain[Luminance], other: Numeric
    ) -> Uncertain[Luminance]: ...
    @overload
    def __truediv__(
        self: Uncertain[LuminousEfficacy], other: Numeric
    ) -> Uncertain[LuminousEfficacy]: ...
    @overload
    def __truediv__(
        self: Uncertain[LuminousEnergy], other: Numeric
    ) -> Uncertain[LuminousEnergy]: ...
    @overload
    def __truediv__(
        self: Uncertain[LuminousExposure], other: Numeric
    ) -> Uncertain[LuminousExposure]: ...
    @overload
    def __truediv__(
        self: Uncertain[LuminousFlux], other: Numeric
    ) -> Uncertain[LuminousFlux]: ...
    @overload
    def __truediv__(
        self: Uncertain[LuminousIntensity], other: Numeric
    ) -> Uncertain[LuminousIntensity]: ...
    @overload
    def __truediv__(
        self: Uncertain[MagneticFieldStrength], other: Numeric
    ) -> Uncertain[MagneticFieldStrength]: ...
    @overload
    def __truediv__(
        self: Uncertain[MagneticFlux], other: Numeric
    ) -> Uncertain[MagneticFlux]: ...
    @overload
    def __truediv__(
        self: Uncertain[MagneticFluxDensity], other: Numeric
    ) -> Uncertain[MagneticFluxDensity]: ...
    @overload
    def __truediv__(
        self: Uncertain[Magnetization], other: Numeric
    ) -> Uncertain[Magnetization]: ...
    @overload
    def __truediv__(self: Uncertain[Mass], other: Numeric) -> Uncertain[Mass]: ...
    @overload
    def __truediv__(
        self: Uncertain[MassFlowRate], other: Numeric
    ) -> Uncertain[MassFlowRate]: ...
    @overload
    def __truediv__(
        self: Uncertain[Molality], other: Numeric
    ) -> Uncertain[Molality]: ...
    @overload
    def __truediv__(
        self: Uncertain[MolarCharge], other: Numeric
    ) -> Uncertain[MolarCharge]: ...
    @overload
    def __truediv__(
        self: Uncertain[MolarConcentration], other: Numeric
    ) -> Uncertain[MolarConcentration]: ...
    @overload
    def __truediv__(
        self: Uncertain[MolarEnergy], other: Numeric
    ) -> Uncertain[MolarEnergy]: ...
    @overload
    def __truediv__(
        self: Uncertain[MolarEntropy], other: Numeric
    ) -> Uncertain[MolarEntropy]: ...
    @overload
    def __truediv__(
        self: Uncertain[MolarFlowRate], other: Numeric
    ) -> Uncertain[MolarFlowRate]: ...
    @overload
    def __truediv__(
        self: Uncertain[MolarHeatCapacity], other: Numeric
    ) -> Uncertain[MolarHeatCapacity]: ...
    @overload
    def __truediv__(
        self: Uncertain[MolarMass], other: Numeric
    ) -> Uncertain[MolarMass]: ...
    @overload
    def __truediv__(
        self: Uncertain[MolarVolume], other: Numeric
    ) -> Uncertain[MolarVolume]: ...
    @overload
    def __truediv__(
        self: Uncertain[MomentOfInertia], other: Numeric
    ) -> Uncertain[MomentOfInertia]: ...
    @overload
    def __truediv__(
        self: Uncertain[Momentum], other: Numeric
    ) -> Uncertain[Momentum]: ...
    @overload
    def __truediv__(
        self: Uncertain[Permeability], other: Numeric
    ) -> Uncertain[Permeability]: ...
    @overload
    def __truediv__(
        self: Uncertain[Permittivity], other: Numeric
    ) -> Uncertain[Permittivity]: ...
    @overload
    def __truediv__(self: Uncertain[Power], other: Numeric) -> Uncertain[Power]: ...
    @overload
    def __truediv__(
        self: Uncertain[Pressure], other: Numeric
    ) -> Uncertain[Pressure]: ...
    @overload
    def __truediv__(
        self: Uncertain[Proportion], other: Numeric
    ) -> Uncertain[Proportion]: ...
    @overload
    def __truediv__(
        self: Uncertain[Reactance], other: Numeric
    ) -> Uncertain[Reactance]: ...
    @overload
    def __truediv__(
        self: Uncertain[ReactivePower], other: Numeric
    ) -> Uncertain[ReactivePower]: ...
    @overload
    def __truediv__(
        self: Uncertain[Resistance], other: Numeric
    ) -> Uncertain[Resistance]: ...
    @overload
    def __truediv__(
        self: Uncertain[ResistancePerLength], other: Numeric
    ) -> Uncertain[ResistancePerLength]: ...
    @overload
    def __truediv__(
        self: Uncertain[SampleRate], other: Numeric
    ) -> Uncertain[SampleRate]: ...
    @overload
    def __truediv__(
        self: Uncertain[SamplingPeriod], other: Numeric
    ) -> Uncertain[SamplingPeriod]: ...
    @overload
    def __truediv__(self: Uncertain[Snap], other: Numeric) -> Uncertain[Snap]: ...
    @overload
    def __truediv__(
        self: Uncertain[SolidAngle], other: Numeric
    ) -> Uncertain[SolidAngle]: ...
    @overload
    def __truediv__(
        self: Uncertain[SpecificActivity], other: Numeric
    ) -> Uncertain[SpecificActivity]: ...
    @overload
    def __truediv__(
        self: Uncertain[SpecificCharge], other: Numeric
    ) -> Uncertain[SpecificCharge]: ...
    @overload
    def __truediv__(
        self: Uncertain[SpecificCurrent], other: Numeric
    ) -> Uncertain[SpecificCurrent]: ...
    @overload
    def __truediv__(
        self: Uncertain[SpecificEnergy], other: Numeric
    ) -> Uncertain[SpecificEnergy]: ...
    @overload
    def __truediv__(
        self: Uncertain[SpecificEntropy], other: Numeric
    ) -> Uncertain[SpecificEntropy]: ...
    @overload
    def __truediv__(
        self: Uncertain[SpecificHeatCapacity], other: Numeric
    ) -> Uncertain[SpecificHeatCapacity]: ...
    @overload
    def __truediv__(
        self: Uncertain[SpecificPower], other: Numeric
    ) -> Uncertain[SpecificPower]: ...
    @overload
    def __truediv__(self: Uncertain[Stress], other: Numeric) -> Uncertain[Stress]: ...
    @overload
    def __truediv__(
        self: Uncertain[SurfaceActivity], other: Numeric
    ) -> Uncertain[SurfaceActivity]: ...
    @overload
    def __truediv__(
        self: Uncertain[SurfaceChargeDensity], other: Numeric
    ) -> Uncertain[SurfaceChargeDensity]: ...
    @overload
    def __truediv__(
        self: Uncertain[SurfaceTension], other: Numeric
    ) -> Uncertain[SurfaceTension]: ...
    @overload
    def __truediv__(
        self: Uncertain[TemperatureDelta], other: Numeric
    ) -> Uncertain[TemperatureDelta]: ...
    @overload
    def __truediv__(
        self: Uncertain[TemperatureGradient], other: Numeric
    ) -> Uncertain[TemperatureGradient]: ...
    @overload
    def __truediv__(
        self: Uncertain[ThermalConductivity], other: Numeric
    ) -> Uncertain[ThermalConductivity]: ...
    @overload
    def __truediv__(self: Uncertain[Time], other: Numeric) -> Uncertain[Time]: ...
    @overload
    def __truediv__(
        self: Uncertain[TimeCubed], other: Numeric
    ) -> Uncertain[TimeCubed]: ...
    @overload
    def __truediv__(
        self: Uncertain[TimeFourthPower], other: Numeric
    ) -> Uncertain[TimeFourthPower]: ...
    @overload
    def __truediv__(
        self: Uncertain[TimeSquared], other: Numeric
    ) -> Uncertain[TimeSquared]: ...
    @overload
    def __truediv__(self: Uncertain[Torque], other: Numeric) -> Uncertain[Torque]: ...
    @overload
    def __truediv__(
        self: Uncertain[Velocity], other: Numeric
    ) -> Uncertain[Velocity]: ...
    @overload
    def __truediv__(
        self: Uncertain[VelocitySquared], other: Numeric
    ) -> Uncertain[VelocitySquared]: ...
    @overload
    def __truediv__(self: Uncertain[Voltage], other: Numeric) -> Uncertain[Voltage]: ...
    @overload
    def __truediv__(
        self: Uncertain[VoltageSquared], other: Numeric
    ) -> Uncertain[VoltageSquared]: ...
    @overload
    def __truediv__(self: Uncertain[Volume], other: Numeric) -> Uncertain[Volume]: ...
    @overload
    def __truediv__(
        self: Uncertain[VolumeChargeDensity], other: Numeric
    ) -> Uncertain[VolumeChargeDensity]: ...
    @overload
    def __truediv__(
        self: Uncertain[VolumetricFlowRate], other: Numeric
    ) -> Uncertain[VolumetricFlowRate]: ...

    # END GENERATED

    def __truediv__(self, other: Numeric) -> Any:
        """Divide the value and its uncertainty by a plain number."""
        if not isinstance(other, Numeric):
            return NotImplemented
        factor = to_exact(other)
        nominal: Any = self._nominal
        return _construct(
            nominal / factor,
            _scaled_uncertainty(self._uncertainty, 1 / factor),
        )

    @override
    def __eq__(self, other: object) -> bool:
        if not isinstance(other, Uncertain):
            return NotImplemented
        return bool(
            self._nominal == other._nominal and self._uncertainty == other._uncertainty
        )

    @override
    def __hash__(self) -> int:
        return hash((self._nominal, self._uncertainty))

    def __bool__(self) -> NoReturn:
        """Raise: an `Uncertain` has no truth value, as a quantity has none."""
        msg = (
            "the truth value of an Uncertain is ambiguous: compare its .nominal "
            "with `is None` for a missing value, or with a zero of its own type."
        )
        raise TypeError(msg)

    @override
    def __setattr__(self, name: str, value: object) -> None:
        raise AttributeError(f"{type(self).__name__} is immutable")

    @override
    def __delattr__(self, name: str) -> None:
        raise AttributeError(f"{type(self).__name__} is immutable")

    @override
    def __reduce__(self) -> tuple[object, ...]:
        """Pickle by building again, so a restored value is checked like a new one."""
        return (type(self), (self._nominal, self._uncertainty))

    @override
    def __repr__(self) -> str:
        return f"{self._nominal!r} ± {self._uncertainty!r}"


def _coverage(k: object) -> Any:  # noqa: ANN401 -- a Fraction, which the caller scales by
    """Return the coverage factor `k` as an exact number, which must not be negative."""
    factor = to_exact(k)
    if factor < 0:
        msg = f"the coverage factor must not be negative, got {k!r}."
        raise InvalidMeasurementError(msg)
    return factor


@overload
def plus_minus(
    nominal: Temperature, uncertainty: TemperatureDelta
) -> Uncertain[Temperature]: ...
@overload
def plus_minus(nominal: Instant, uncertainty: Time) -> Uncertain[Instant]: ...
@overload
def plus_minus(
    nominal: PowerLevel, uncertainty: LogarithmicRatio
) -> Uncertain[PowerLevel]: ...
@overload
def plus_minus(
    nominal: VoltageLevel, uncertainty: LogarithmicRatio
) -> Uncertain[VoltageLevel]: ...
@overload
def plus_minus(nominal: _S, uncertainty: _S) -> Uncertain[_S]: ...


def plus_minus(nominal: Any, uncertainty: Any) -> Any:
    """Return `nominal` with a standard `uncertainty`, as an `Uncertain`.

    Parameters
    ----------
    nominal : Q
        The measured value, a quantity of any shape.
    uncertainty : Q or its uncertainty type
        The standard uncertainty, which is not negative: a quantity of the type of
        `nominal`, and for a point on a scale the type of a difference.

    Returns
    -------
    Uncertain
        The pair, each part kept as it was given.

    Raises
    ------
    InvalidMeasurementError
        `nominal` is no quantity, `uncertainty` is no quantity of the type it has to
        be, or `uncertainty` is negative.

    Examples
    --------
    >>> from kuchka import Ampere
    >>> from kuchka import Milliampere
    >>> plus_minus(Ampere(0.5), Milliampere(2))
    0.5 A ± 2 mA

    """
    return Uncertain(nominal, uncertainty)


__all__ = ["Uncertain", "plus_minus"]
