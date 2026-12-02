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
logarithmic quantity, and the type of a difference for a quantity that is a point on a
scale, so a `Temperature` has a `TemperatureDelta` and an `Instant` a `Time`.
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

from typing import TYPE_CHECKING
from typing import Any
from typing import Generic
from typing import Never
from typing import NoReturn
from typing import TypeVar
from typing import final
from typing import overload

from kuchka.errors import InvalidMeasurementError
from kuchka.internal.typing import override
from kuchka.numeric import Numeric
from kuchka.numeric import to_exact
from kuchka.quantities.base.storage import _ScalarStorage

if TYPE_CHECKING:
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
