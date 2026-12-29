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

Propagation
-----------
Arithmetic propagates the standard uncertainty to first order, taking every operand as
independent of every other -- including two uses of the same variable, so `x - x` has
`sqrt(2)` times the uncertainty of `x` (and is never zero), and `x * x` has `sqrt(2)`
times the relative uncertainty where `x ** 2` has twice.
First-order linearisation assumes small uncertainties relative to curvature: for `a / b`
it becomes unreliable as the uncertainty of `b` approaches `abs(b)`, and for `abs(x)` or
even powers near zero (`abs(x)` not large compared with its uncertainty) the output is
no longer approximately Gaussian.
An exact quantity or number mixed with an `Uncertain` counts as having zero uncertainty.
Every operation that `Q` refuses (such as `abs`, `*`, `/`, and `**` on `Angle` or a
point on a scale) is refused for `Uncertain[Q]` as well, as is a product whose
dimensions cancel to a plain number (`Frequency * Time`), since an `Uncertain` always
holds a quantity.
Equality (`==`) and hashing are exact on the canonical `(nominal, uncertainty)`
`Fraction`s, while irrational square roots round at the active `Decimal` precision.

Display and unit conversion
---------------------------
Formatting follows the GUM: by default (`repr`, `str`, `""`, `"g"`), the uncertainty is
rounded once from its exact value to two significant digits and the nominal is rounded
once to the same decimal place (`5.000 ± 0.010 V`), both shown in the display unit of
`.nominal`.
`f"{reading:.1g}"` chooses a number of significant digits of the uncertainty, and
`f"{reading:.3f}"` chooses a fixed number of decimal places for both.
When the uncertainty is zero, `g` and `""` show the nominal at full positional precision
alongside `0` (`5 ± 0 V`).
`reading.unit`, `reading.to(unit)`, `reading.auto_scale()`, and
`reading.format_parts(spec)` work like their counterparts on `ScalarQuantity`.

Examples
--------
>>> from kuchka import Ampere
>>> from kuchka import Milliampere
>>> from kuchka import Millivolt
>>> from kuchka import Volt
>>> from kuchka.uncertainty import plus_minus
>>> reading = plus_minus(Volt(5), Millivolt(10))
>>> reading
5.000 ± 0.010 V
>>> reading.nominal
5 V
>>> reading.uncertainty
10 mV
>>> reading.lower_bound()
4.99 V
>>> reading.upper_bound(k=2)
5.02 V
>>> plus_minus(Volt(4), Millivolt(30)) * plus_minus(Ampere(1), Milliampere(10))
4.000 ± 0.050 W

The uncertainty of a point is a difference, shown in steps of the point's unit:

>>> from kuchka import Celsius
>>> from kuchka import DeltaCelsius
>>> plus_minus(Celsius(20), DeltaCelsius(0.5))
20.00 ± 0.50 °C

An uncertainty is a quantity of the right type, and is not negative:

>>> plus_minus(Volt(5), Millivolt(-10))  # doctest: +ELLIPSIS
Traceback (most recent call last):
...
kuchka.errors.InvalidMeasurementError: the uncertainty must not be negative, ...

"""

from __future__ import annotations

import operator
from fractions import Fraction
from types import MethodType
from typing import TYPE_CHECKING
from typing import Any
from typing import Generic
from typing import Literal
from typing import Never
from typing import NoReturn
from typing import Protocol
from typing import Self
from typing import TypeVar
from typing import cast
from typing import final
from typing import overload

from kuchka.errors import InvalidMeasurementError
from kuchka.internal.display import render_uncertain
from kuchka.internal.roots import square_root
from kuchka.internal.typing import override
from kuchka.numeric import Numeric
from kuchka.numeric import to_exact
from kuchka.quantities.base import ScalarQuantity

if TYPE_CHECKING:
    from collections.abc import Callable

    from kuchka.quantities.amount import AmountOfSubstance
    from kuchka.quantities.angular import Angle
    from kuchka.quantities.angular import AngularDisplacement
    from kuchka.quantities.base import AffineQuantity
    from kuchka.quantities.base import LinearQuantity
    from kuchka.quantities.base import ModularQuantity
    from kuchka.quantities.base import PureLogarithmicQuantity
    from kuchka.quantities.base import ReferencedLogarithmicQuantity
    from kuchka.quantities.base.units import AffineUnitDef
    from kuchka.quantities.base.units import LogarithmicUnitDef
    from kuchka.quantities.base.units import ReferencedLogarithmicUnitDef
    from kuchka.quantities.base.units import UnitDef
    from kuchka.quantities.base.units import _DisplayUnit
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
    from kuchka.quantities.thermodynamics.length_temperature import LengthTemperature
    from kuchka.quantities.thermodynamics.reciprocal_temperature import (
        ReciprocalTemperature,
    )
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


_Q = TypeVar("_Q", bound="ScalarQuantity[Any]")
"""The quantity type of the value an `Uncertain` holds."""

_A = TypeVar("_A", bound="LinearQuantity | PureLogarithmicQuantity")
"""A quantity type that has an absolute value: the linear and pure logarithmic ones."""

_U = TypeVar("_U", bound="LinearQuantity | ModularQuantity")
"""A quantity type displayed in a `UnitDef`: linear and modular quantities."""

_Af = TypeVar("_Af", bound="AffineQuantity[Any]")
"""A quantity type displayed in an `AffineUnitDef`."""

_Pl = TypeVar("_Pl", bound="PureLogarithmicQuantity")
"""A quantity type displayed in a `LogarithmicUnitDef`."""

_Rl = TypeVar("_Rl", bound="ReferencedLogarithmicQuantity")
"""A quantity type displayed in a `ReferencedLogarithmicUnitDef`."""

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
    "LengthTemperature",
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
    "ReciprocalTemperature",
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
    if not isinstance(nominal, ScalarQuantity):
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
    assert isinstance(uncertainty, ScalarQuantity)  # noqa: S101 -- narrows for typing
    if _as_propagation_quantity(uncertainty)._canonical_magnitude() < 0:  # noqa: SLF001 -- protocol operation
        msg = f"the uncertainty must not be negative, got {uncertainty!r}."
        raise InvalidMeasurementError(msg)


class _PropagationQuantity(Protocol):
    """The quantity operations the uncertainty engine needs."""

    def _canonical_magnitude(self) -> Fraction: ...
    def _uncertainty_with_magnitude(self, magnitude: Fraction) -> Self: ...


class _ScaledDisplayUnit(Protocol):
    """A display unit with its symbol and canonical step size."""

    @property
    def symbol(self) -> str: ...
    @property
    def scale(self) -> Fraction: ...


class _UncertainLinear(Protocol):
    """Covariant view of an `Uncertain` holding a `LinearQuantity`."""

    @property
    def _nominal(self) -> LinearQuantity: ...
    @property
    def nominal(self) -> LinearQuantity: ...


def _as_propagation_quantity(value: ScalarQuantity[Any]) -> _PropagationQuantity:
    """Return `value` as an uncertainty-engine value.

    Validation guarantees that an uncertainty is a linear, modular, or pure
    logarithmic quantity, all of which implement the protocol.
    """
    return cast("_PropagationQuantity", value)


def _quadrature(
    first: ScalarQuantity[Any], second: ScalarQuantity[Any]
) -> ScalarQuantity[Any]:
    """Return the root-sum-of-squares of two independent uncertainties."""
    left = _as_propagation_quantity(first)
    right = _as_propagation_quantity(second)
    magnitude = square_root(
        left._canonical_magnitude() ** 2 + right._canonical_magnitude() ** 2,  # noqa: SLF001 -- protocol operation
        what=f"the quadrature of {first!r} and {second!r}",
    )
    return cast(
        "ScalarQuantity[Any]",
        left._uncertainty_with_magnitude(magnitude),  # noqa: SLF001 -- protocol operation
    )


def _scaled_uncertainty(
    uncertainty: ScalarQuantity[Any], factor: Fraction
) -> ScalarQuantity[Any]:
    """Return `uncertainty` scaled by the absolute size of `factor`."""
    value = _as_propagation_quantity(uncertainty)
    return cast(
        "ScalarQuantity[Any]",
        value._uncertainty_with_magnitude(  # noqa: SLF001 -- protocol operation
            value._canonical_magnitude() * abs(factor)  # noqa: SLF001 -- protocol operation
        ),
    )


def _construct(
    nominal: ScalarQuantity[Any], uncertainty: ScalarQuantity[Any]
) -> Uncertain[Any]:
    """Construct after propagation without exposing broad constructor overloads."""
    constructor = cast("Any", Uncertain)
    return cast("Uncertain[Any]", constructor(nominal, uncertainty))


def _require_quantity(
    result: object, operation: str, left: object, right: object
) -> ScalarQuantity[Any]:
    """Return `result` if it is a quantity, or raise `InvalidMeasurementError`."""
    if isinstance(result, ScalarQuantity):
        return result
    msg = (
        f"cannot {operation} {type(left).__name__} and {type(right).__name__} with an "
        f"uncertainty: the result is {type(result).__name__}, not a quantity."
    )
    raise InvalidMeasurementError(msg)


def _binary(operation: Any, left: object, right: object) -> Uncertain[Any]:  # noqa: ANN401 -- operator functions have heterogeneous types
    """Apply an additive quantity operation and propagate independent uncertainty."""
    left_nominal = left.nominal if isinstance(left, Uncertain) else left
    right_nominal = right.nominal if isinstance(right, Uncertain) else right
    nominal = _require_quantity(
        operation(left_nominal, right_nominal),
        operation.__name__,
        left_nominal,
        right_nominal,
    )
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


def _product(
    left: ScalarQuantity[Any],
    left_uncertainty: ScalarQuantity[Any] | None,
    right: ScalarQuantity[Any],
    right_uncertainty: ScalarQuantity[Any] | None,
) -> Uncertain[Any]:
    """Multiply two quantities and propagate independent uncertainties."""
    left_any: Any = left
    right_any: Any = right
    nominal = _require_quantity(left_any * right_any, "multiply", left, right)
    first: ScalarQuantity[Any] | None = None
    second: ScalarQuantity[Any] | None = None
    if left_uncertainty is not None:
        ua: Any = left_uncertainty
        first = _require_quantity(ua * abs(right_any), "multiply", left, right)
    if right_uncertainty is not None:
        ub: Any = right_uncertainty
        second = _require_quantity(abs(left_any) * ub, "multiply", left, right)
    if first is not None and second is not None:
        return _construct(nominal, _quadrature(first, second))
    uncertainty = first if first is not None else second
    assert uncertainty is not None  # noqa: S101 -- one operand is always uncertain
    return _construct(nominal, uncertainty)


def _quotient(
    left: ScalarQuantity[Any] | Numeric,
    left_uncertainty: ScalarQuantity[Any] | None,
    right: ScalarQuantity[Any],
    right_uncertainty: ScalarQuantity[Any] | None,
) -> Uncertain[Any]:
    """Divide `left` by `right` and propagate independent uncertainties."""
    left_any: Any = left
    right_any: Any = right
    nominal = _require_quantity(left_any / right_any, "divide", left, right)
    first: ScalarQuantity[Any] | None = None
    second: ScalarQuantity[Any] | None = None
    if left_uncertainty is not None:
        ua: Any = left_uncertainty
        first = _require_quantity(ua / abs(right_any), "divide", left, right)
    if right_uncertainty is not None:
        ub: Any = right_uncertainty
        nominal_any: Any = nominal
        second = _require_quantity(
            abs(nominal_any) * (ub / abs(right_any)), "divide", left, right
        )
    if first is not None and second is not None:
        return _construct(nominal, _quadrature(first, second))
    uncertainty = first if first is not None else second
    assert uncertainty is not None  # noqa: S101 -- one operand is always uncertain
    return _construct(nominal, uncertainty)


class _UncertaintyOf:
    """Types `Uncertain.uncertainty`: a difference for a point, else the quantity."""

    # NOTE: written by hand for the four quantities that are points on a scale; a test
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
    def __get__(
        self, obj: Uncertain[LinearQuantity], owner: type[Any] | None = None
    ) -> LinearQuantity: ...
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


class _UnitOf:
    """Types `Uncertain.unit`: the display unit kind of the nominal quantity."""

    @overload
    def __get__(self, obj: None, owner: type[Any] | None = None) -> _UnitOf: ...
    @overload
    def __get__(
        self, obj: Uncertain[_U], owner: type[Any] | None = None
    ) -> UnitDef: ...
    @overload
    def __get__(
        self, obj: Uncertain[_Af], owner: type[Any] | None = None
    ) -> AffineUnitDef: ...
    @overload
    def __get__(
        self, obj: Uncertain[_Pl], owner: type[Any] | None = None
    ) -> LogarithmicUnitDef: ...
    @overload
    def __get__(
        self, obj: Uncertain[_Rl], owner: type[Any] | None = None
    ) -> ReferencedLogarithmicUnitDef: ...
    @overload
    def __get__(
        self, obj: Uncertain[_Q], owner: type[Any] | None = None
    ) -> _DisplayUnit: ...

    def __get__(
        self, obj: Uncertain[Any] | None, owner: type[Any] | None = None
    ) -> Any:
        """Return the display unit of `obj`, or this descriptor on the class."""
        if obj is None:
            return self
        return obj._nominal.unit  # noqa: SLF001 -- its own state

    def __set__(self, obj: object, value: Never) -> NoReturn:
        """Refuse an assignment, which a checker then reports on the line it is on."""
        raise AttributeError(f"{type(obj).__name__} is immutable")


def _convert_to(self: Uncertain[Any], unit: object) -> Uncertain[Any]:
    """Return an equal `Uncertain` that displays in `unit`.

    The value is unchanged, so `reading.to(unit) == reading`.
    For a quantity that is its own uncertainty type, both `.nominal` and
    `.uncertainty` take `unit` as their display unit; for a point on a scale,
    `.nominal` takes `unit` and `.uncertainty` keeps its difference unit while
    the formatted `Uncertain` shows both in `unit`.

    Raises
    ------
    InvalidConversionError
        `unit` is no unit of the nominal's quantity type.

    Examples
    --------
    >>> from kuchka import Celsius
    >>> from kuchka import DeltaCelsius
    >>> from kuchka import Millivolt
    >>> from kuchka import Volt
    >>> from kuchka.uncertainty import plus_minus
    >>> from kuchka.units import FAHRENHEIT
    >>> from kuchka.units import MILLIVOLT
    >>> plus_minus(Volt(5), Millivolt(10)).to(MILLIVOLT)
    5000 ± 10 mV
    >>> plus_minus(Celsius(20), DeltaCelsius(0.5)).to(FAHRENHEIT)
    68.00 ± 0.90 °F

    """
    nominal_any: Any = self._nominal
    uncertainty_any: Any = self._uncertainty
    converted_nominal = nominal_any.to(unit)
    if type(uncertainty_any) is type(nominal_any):
        converted_uncertainty = uncertainty_any.to(unit)
    else:
        converted_uncertainty = uncertainty_any
    if (
        converted_nominal.unit == nominal_any.unit
        and converted_uncertainty.unit == uncertainty_any.unit
    ):
        return self
    return _construct(converted_nominal, converted_uncertainty)


_convert_to.__name__ = "to"
_convert_to.__qualname__ = "Uncertain.to"


class _ConvertTo:
    """Types `Uncertain.to` by algebraic shape so every checker narrows `unit`."""

    @overload
    def __get__(
        self, obj: None, owner: type[Any] | None = None
    ) -> Callable[[Uncertain[Any], Any], Uncertain[Any]]: ...
    @overload
    def __get__(
        self, obj: Uncertain[_U], owner: type[Any] | None = None
    ) -> Callable[[UnitDef], Uncertain[_U]]: ...
    @overload
    def __get__(
        self, obj: Uncertain[_Af], owner: type[Any] | None = None
    ) -> Callable[[AffineUnitDef], Uncertain[_Af]]: ...
    @overload
    def __get__(
        self, obj: Uncertain[_Pl], owner: type[Any] | None = None
    ) -> Callable[[LogarithmicUnitDef], Uncertain[_Pl]]: ...
    @overload
    def __get__(
        self, obj: Uncertain[_Rl], owner: type[Any] | None = None
    ) -> Callable[[ReferencedLogarithmicUnitDef], Uncertain[_Rl]]: ...
    @overload
    def __get__(
        self, obj: Uncertain[_Q], owner: type[Any] | None = None
    ) -> Callable[[_DisplayUnit], Uncertain[_Q]]: ...

    def __get__(
        self, obj: Uncertain[Any] | None, owner: type[Any] | None = None
    ) -> Any:
        """Return `to` bound to `obj`, or the unbound function on the class."""
        if obj is None:
            return _convert_to
        return MethodType(_convert_to, obj)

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
    _uncertainty: ScalarQuantity[Any]

    uncertainty = _UncertaintyOf()
    """The standard uncertainty, as it was given.

    A `Temperature` has a `TemperatureDelta`, an `Instant` a `Time`, a referenced
    logarithmic level a `LogarithmicRatio`, and every other quantity has its own type.
    """

    unit = _UnitOf()
    """The unit this `Uncertain` currently displays in (`self.nominal.unit`)."""

    to = _ConvertTo()
    """Return an equal `Uncertain` that displays in a given unit."""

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
        cls, nominal: ScalarQuantity[Any], uncertainty: ScalarQuantity[Any]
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

    # BEGIN GENERATED uncertainty __add__
    @overload
    def __add__(
        self: Uncertain[AbsorbedDose], other: Uncertain[AbsorbedDose] | AbsorbedDose
    ) -> Uncertain[AbsorbedDose]: ...
    @overload
    def __add__(
        self: Uncertain[AbsorbedDoseRate],
        other: Uncertain[AbsorbedDoseRate] | AbsorbedDoseRate,
    ) -> Uncertain[AbsorbedDoseRate]: ...
    @overload
    def __add__(
        self: Uncertain[Acceleration], other: Uncertain[Acceleration] | Acceleration
    ) -> Uncertain[Acceleration]: ...
    @overload
    def __add__(
        self: Uncertain[Activity], other: Uncertain[Activity] | Activity
    ) -> Uncertain[Activity]: ...
    @overload
    def __add__(
        self: Uncertain[ActivityConcentration],
        other: Uncertain[ActivityConcentration] | ActivityConcentration,
    ) -> Uncertain[ActivityConcentration]: ...
    @overload
    def __add__(
        self: Uncertain[AmountOfSubstance],
        other: Uncertain[AmountOfSubstance] | AmountOfSubstance,
    ) -> Uncertain[AmountOfSubstance]: ...
    @overload
    def __add__(
        self: Uncertain[Angle], other: Uncertain[Angle] | Angle
    ) -> Uncertain[Angle]: ...
    @overload
    def __add__(
        self: Uncertain[AngularAcceleration],
        other: Uncertain[AngularAcceleration] | AngularAcceleration,
    ) -> Uncertain[AngularAcceleration]: ...
    @overload
    def __add__(
        self: Uncertain[AngularDisplacement],
        other: Uncertain[AngularDisplacement] | AngularDisplacement,
    ) -> Uncertain[AngularDisplacement]: ...
    @overload
    def __add__(
        self: Uncertain[AngularJerk], other: Uncertain[AngularJerk] | AngularJerk
    ) -> Uncertain[AngularJerk]: ...
    @overload
    def __add__(
        self: Uncertain[AngularMomentum],
        other: Uncertain[AngularMomentum] | AngularMomentum,
    ) -> Uncertain[AngularMomentum]: ...
    @overload
    def __add__(
        self: Uncertain[AngularVelocity],
        other: Uncertain[AngularVelocity] | AngularVelocity,
    ) -> Uncertain[AngularVelocity]: ...
    @overload
    def __add__(
        self: Uncertain[AngularVelocitySquared],
        other: Uncertain[AngularVelocitySquared] | AngularVelocitySquared,
    ) -> Uncertain[AngularVelocitySquared]: ...
    @overload
    def __add__(
        self: Uncertain[ApparentPower], other: Uncertain[ApparentPower] | ApparentPower
    ) -> Uncertain[ApparentPower]: ...
    @overload
    def __add__(
        self: Uncertain[Area], other: Uncertain[Area] | Area
    ) -> Uncertain[Area]: ...
    @overload
    def __add__(
        self: Uncertain[BaudRate], other: Uncertain[BaudRate] | BaudRate
    ) -> Uncertain[BaudRate]: ...
    @overload
    def __add__(
        self: Uncertain[Capacitance], other: Uncertain[Capacitance] | Capacitance
    ) -> Uncertain[Capacitance]: ...
    @overload
    def __add__(
        self: Uncertain[CatalyticActivity],
        other: Uncertain[CatalyticActivity] | CatalyticActivity,
    ) -> Uncertain[CatalyticActivity]: ...
    @overload
    def __add__(
        self: Uncertain[Charge], other: Uncertain[Charge] | Charge
    ) -> Uncertain[Charge]: ...
    @overload
    def __add__(
        self: Uncertain[Conductance], other: Uncertain[Conductance] | Conductance
    ) -> Uncertain[Conductance]: ...
    @overload
    def __add__(
        self: Uncertain[Current], other: Uncertain[Current] | Current
    ) -> Uncertain[Current]: ...
    @overload
    def __add__(
        self: Uncertain[CurrentDensity],
        other: Uncertain[CurrentDensity] | CurrentDensity,
    ) -> Uncertain[CurrentDensity]: ...
    @overload
    def __add__(
        self: Uncertain[CurrentSquared],
        other: Uncertain[CurrentSquared] | CurrentSquared,
    ) -> Uncertain[CurrentSquared]: ...
    @overload
    def __add__(
        self: Uncertain[Data], other: Uncertain[Data] | Data
    ) -> Uncertain[Data]: ...
    @overload
    def __add__(
        self: Uncertain[DataRate], other: Uncertain[DataRate] | DataRate
    ) -> Uncertain[DataRate]: ...
    @overload
    def __add__(
        self: Uncertain[Density], other: Uncertain[Density] | Density
    ) -> Uncertain[Density]: ...
    @overload
    def __add__(
        self: Uncertain[DynamicViscosity],
        other: Uncertain[DynamicViscosity] | DynamicViscosity,
    ) -> Uncertain[DynamicViscosity]: ...
    @overload
    def __add__(
        self: Uncertain[ElectricFieldStrength],
        other: Uncertain[ElectricFieldStrength] | ElectricFieldStrength,
    ) -> Uncertain[ElectricFieldStrength]: ...
    @overload
    def __add__(
        self: Uncertain[ElectricFieldStrengthSquared],
        other: Uncertain[ElectricFieldStrengthSquared] | ElectricFieldStrengthSquared,
    ) -> Uncertain[ElectricFieldStrengthSquared]: ...
    @overload
    def __add__(
        self: Uncertain[ElectricFluxDensity],
        other: Uncertain[ElectricFluxDensity] | ElectricFluxDensity,
    ) -> Uncertain[ElectricFluxDensity]: ...
    @overload
    def __add__(
        self: Uncertain[ElectricalConductivity],
        other: Uncertain[ElectricalConductivity] | ElectricalConductivity,
    ) -> Uncertain[ElectricalConductivity]: ...
    @overload
    def __add__(
        self: Uncertain[ElectricalResistivity],
        other: Uncertain[ElectricalResistivity] | ElectricalResistivity,
    ) -> Uncertain[ElectricalResistivity]: ...
    @overload
    def __add__(
        self: Uncertain[Energy], other: Uncertain[Energy] | Energy
    ) -> Uncertain[Energy]: ...
    @overload
    def __add__(
        self: Uncertain[EnergyDensity], other: Uncertain[EnergyDensity] | EnergyDensity
    ) -> Uncertain[EnergyDensity]: ...
    @overload
    def __add__(
        self: Uncertain[EntitiesPerAmount],
        other: Uncertain[EntitiesPerAmount] | EntitiesPerAmount,
    ) -> Uncertain[EntitiesPerAmount]: ...
    @overload
    def __add__(
        self: Uncertain[Entropy], other: Uncertain[Entropy] | Entropy
    ) -> Uncertain[Entropy]: ...
    @overload
    def __add__(
        self: Uncertain[EquivalentDose],
        other: Uncertain[EquivalentDose] | EquivalentDose,
    ) -> Uncertain[EquivalentDose]: ...
    @overload
    def __add__(
        self: Uncertain[EquivalentDoseRate],
        other: Uncertain[EquivalentDoseRate] | EquivalentDoseRate,
    ) -> Uncertain[EquivalentDoseRate]: ...
    @overload
    def __add__(
        self: Uncertain[Exposure], other: Uncertain[Exposure] | Exposure
    ) -> Uncertain[Exposure]: ...
    @overload
    def __add__(
        self: Uncertain[ExposureRate], other: Uncertain[ExposureRate] | ExposureRate
    ) -> Uncertain[ExposureRate]: ...
    @overload
    def __add__(
        self: Uncertain[FirstMomentOfMass],
        other: Uncertain[FirstMomentOfMass] | FirstMomentOfMass,
    ) -> Uncertain[FirstMomentOfMass]: ...
    @overload
    def __add__(
        self: Uncertain[Fluence], other: Uncertain[Fluence] | Fluence
    ) -> Uncertain[Fluence]: ...
    @overload
    def __add__(
        self: Uncertain[Force], other: Uncertain[Force] | Force
    ) -> Uncertain[Force]: ...
    @overload
    def __add__(
        self: Uncertain[Frequency], other: Uncertain[Frequency] | Frequency
    ) -> Uncertain[Frequency]: ...
    @overload
    def __add__(
        self: Uncertain[HeatCapacity], other: Uncertain[HeatCapacity] | HeatCapacity
    ) -> Uncertain[HeatCapacity]: ...
    @overload
    def __add__(
        self: Uncertain[HeatFlux], other: Uncertain[HeatFlux] | HeatFlux
    ) -> Uncertain[HeatFlux]: ...
    @overload
    def __add__(
        self: Uncertain[HeatingRate], other: Uncertain[HeatingRate] | HeatingRate
    ) -> Uncertain[HeatingRate]: ...
    @overload
    def __add__(
        self: Uncertain[Illuminance], other: Uncertain[Illuminance] | Illuminance
    ) -> Uncertain[Illuminance]: ...
    @overload
    def __add__(
        self: Uncertain[Impedance], other: Uncertain[Impedance] | Impedance
    ) -> Uncertain[Impedance]: ...
    @overload
    def __add__(
        self: Uncertain[Impulse], other: Uncertain[Impulse] | Impulse
    ) -> Uncertain[Impulse]: ...
    @overload
    def __add__(
        self: Uncertain[Inductance], other: Uncertain[Inductance] | Inductance
    ) -> Uncertain[Inductance]: ...
    @overload
    def __add__(
        self: Uncertain[Jerk], other: Uncertain[Jerk] | Jerk
    ) -> Uncertain[Jerk]: ...
    @overload
    def __add__(
        self: Uncertain[KinematicViscosity],
        other: Uncertain[KinematicViscosity] | KinematicViscosity,
    ) -> Uncertain[KinematicViscosity]: ...
    @overload
    def __add__(
        self: Uncertain[Length], other: Uncertain[Length] | Length
    ) -> Uncertain[Length]: ...
    @overload
    def __add__(
        self: Uncertain[LengthTemperature],
        other: Uncertain[LengthTemperature] | LengthTemperature,
    ) -> Uncertain[LengthTemperature]: ...
    @overload
    def __add__(
        self: Uncertain[LinearChargeDensity],
        other: Uncertain[LinearChargeDensity] | LinearChargeDensity,
    ) -> Uncertain[LinearChargeDensity]: ...
    @overload
    def __add__(
        self: Uncertain[LogarithmicRatio],
        other: Uncertain[LogarithmicRatio] | LogarithmicRatio,
    ) -> Uncertain[LogarithmicRatio]: ...
    @overload
    def __add__(
        self: Uncertain[Luminance], other: Uncertain[Luminance] | Luminance
    ) -> Uncertain[Luminance]: ...
    @overload
    def __add__(
        self: Uncertain[LuminousEfficacy],
        other: Uncertain[LuminousEfficacy] | LuminousEfficacy,
    ) -> Uncertain[LuminousEfficacy]: ...
    @overload
    def __add__(
        self: Uncertain[LuminousEnergy],
        other: Uncertain[LuminousEnergy] | LuminousEnergy,
    ) -> Uncertain[LuminousEnergy]: ...
    @overload
    def __add__(
        self: Uncertain[LuminousExposure],
        other: Uncertain[LuminousExposure] | LuminousExposure,
    ) -> Uncertain[LuminousExposure]: ...
    @overload
    def __add__(
        self: Uncertain[LuminousFlux], other: Uncertain[LuminousFlux] | LuminousFlux
    ) -> Uncertain[LuminousFlux]: ...
    @overload
    def __add__(
        self: Uncertain[LuminousIntensity],
        other: Uncertain[LuminousIntensity] | LuminousIntensity,
    ) -> Uncertain[LuminousIntensity]: ...
    @overload
    def __add__(
        self: Uncertain[MagneticFieldStrength],
        other: Uncertain[MagneticFieldStrength] | MagneticFieldStrength,
    ) -> Uncertain[MagneticFieldStrength]: ...
    @overload
    def __add__(
        self: Uncertain[MagneticFlux], other: Uncertain[MagneticFlux] | MagneticFlux
    ) -> Uncertain[MagneticFlux]: ...
    @overload
    def __add__(
        self: Uncertain[MagneticFluxDensity],
        other: Uncertain[MagneticFluxDensity] | MagneticFluxDensity,
    ) -> Uncertain[MagneticFluxDensity]: ...
    @overload
    def __add__(
        self: Uncertain[Magnetization], other: Uncertain[Magnetization] | Magnetization
    ) -> Uncertain[Magnetization]: ...
    @overload
    def __add__(
        self: Uncertain[Mass], other: Uncertain[Mass] | Mass
    ) -> Uncertain[Mass]: ...
    @overload
    def __add__(
        self: Uncertain[MassFlowRate], other: Uncertain[MassFlowRate] | MassFlowRate
    ) -> Uncertain[MassFlowRate]: ...
    @overload
    def __add__(
        self: Uncertain[Molality], other: Uncertain[Molality] | Molality
    ) -> Uncertain[Molality]: ...
    @overload
    def __add__(
        self: Uncertain[MolarCharge], other: Uncertain[MolarCharge] | MolarCharge
    ) -> Uncertain[MolarCharge]: ...
    @overload
    def __add__(
        self: Uncertain[MolarConcentration],
        other: Uncertain[MolarConcentration] | MolarConcentration,
    ) -> Uncertain[MolarConcentration]: ...
    @overload
    def __add__(
        self: Uncertain[MolarEnergy], other: Uncertain[MolarEnergy] | MolarEnergy
    ) -> Uncertain[MolarEnergy]: ...
    @overload
    def __add__(
        self: Uncertain[MolarEntropy], other: Uncertain[MolarEntropy] | MolarEntropy
    ) -> Uncertain[MolarEntropy]: ...
    @overload
    def __add__(
        self: Uncertain[MolarFlowRate], other: Uncertain[MolarFlowRate] | MolarFlowRate
    ) -> Uncertain[MolarFlowRate]: ...
    @overload
    def __add__(
        self: Uncertain[MolarHeatCapacity],
        other: Uncertain[MolarHeatCapacity] | MolarHeatCapacity,
    ) -> Uncertain[MolarHeatCapacity]: ...
    @overload
    def __add__(
        self: Uncertain[MolarMass], other: Uncertain[MolarMass] | MolarMass
    ) -> Uncertain[MolarMass]: ...
    @overload
    def __add__(
        self: Uncertain[MolarVolume], other: Uncertain[MolarVolume] | MolarVolume
    ) -> Uncertain[MolarVolume]: ...
    @overload
    def __add__(
        self: Uncertain[MomentOfInertia],
        other: Uncertain[MomentOfInertia] | MomentOfInertia,
    ) -> Uncertain[MomentOfInertia]: ...
    @overload
    def __add__(
        self: Uncertain[Momentum], other: Uncertain[Momentum] | Momentum
    ) -> Uncertain[Momentum]: ...
    @overload
    def __add__(
        self: Uncertain[Permeability], other: Uncertain[Permeability] | Permeability
    ) -> Uncertain[Permeability]: ...
    @overload
    def __add__(
        self: Uncertain[Permittivity], other: Uncertain[Permittivity] | Permittivity
    ) -> Uncertain[Permittivity]: ...
    @overload
    def __add__(
        self: Uncertain[Power], other: Uncertain[Power] | Power
    ) -> Uncertain[Power]: ...
    @overload
    def __add__(
        self: Uncertain[Pressure], other: Uncertain[Pressure] | Pressure
    ) -> Uncertain[Pressure]: ...
    @overload
    def __add__(
        self: Uncertain[Proportion], other: Uncertain[Proportion] | Proportion
    ) -> Uncertain[Proportion]: ...
    @overload
    def __add__(
        self: Uncertain[Reactance], other: Uncertain[Reactance] | Reactance
    ) -> Uncertain[Reactance]: ...
    @overload
    def __add__(
        self: Uncertain[ReactivePower], other: Uncertain[ReactivePower] | ReactivePower
    ) -> Uncertain[ReactivePower]: ...
    @overload
    def __add__(
        self: Uncertain[ReciprocalTemperature],
        other: Uncertain[ReciprocalTemperature] | ReciprocalTemperature,
    ) -> Uncertain[ReciprocalTemperature]: ...
    @overload
    def __add__(
        self: Uncertain[Resistance], other: Uncertain[Resistance] | Resistance
    ) -> Uncertain[Resistance]: ...
    @overload
    def __add__(
        self: Uncertain[ResistancePerLength],
        other: Uncertain[ResistancePerLength] | ResistancePerLength,
    ) -> Uncertain[ResistancePerLength]: ...
    @overload
    def __add__(
        self: Uncertain[SampleRate], other: Uncertain[SampleRate] | SampleRate
    ) -> Uncertain[SampleRate]: ...
    @overload
    def __add__(
        self: Uncertain[SamplingPeriod],
        other: Uncertain[SamplingPeriod] | SamplingPeriod,
    ) -> Uncertain[SamplingPeriod]: ...
    @overload
    def __add__(
        self: Uncertain[Snap], other: Uncertain[Snap] | Snap
    ) -> Uncertain[Snap]: ...
    @overload
    def __add__(
        self: Uncertain[SolidAngle], other: Uncertain[SolidAngle] | SolidAngle
    ) -> Uncertain[SolidAngle]: ...
    @overload
    def __add__(
        self: Uncertain[SpecificActivity],
        other: Uncertain[SpecificActivity] | SpecificActivity,
    ) -> Uncertain[SpecificActivity]: ...
    @overload
    def __add__(
        self: Uncertain[SpecificCharge],
        other: Uncertain[SpecificCharge] | SpecificCharge,
    ) -> Uncertain[SpecificCharge]: ...
    @overload
    def __add__(
        self: Uncertain[SpecificCurrent],
        other: Uncertain[SpecificCurrent] | SpecificCurrent,
    ) -> Uncertain[SpecificCurrent]: ...
    @overload
    def __add__(
        self: Uncertain[SpecificEnergy],
        other: Uncertain[SpecificEnergy] | SpecificEnergy,
    ) -> Uncertain[SpecificEnergy]: ...
    @overload
    def __add__(
        self: Uncertain[SpecificEntropy],
        other: Uncertain[SpecificEntropy] | SpecificEntropy,
    ) -> Uncertain[SpecificEntropy]: ...
    @overload
    def __add__(
        self: Uncertain[SpecificHeatCapacity],
        other: Uncertain[SpecificHeatCapacity] | SpecificHeatCapacity,
    ) -> Uncertain[SpecificHeatCapacity]: ...
    @overload
    def __add__(
        self: Uncertain[SpecificPower], other: Uncertain[SpecificPower] | SpecificPower
    ) -> Uncertain[SpecificPower]: ...
    @overload
    def __add__(
        self: Uncertain[Stress], other: Uncertain[Stress] | Stress
    ) -> Uncertain[Stress]: ...
    @overload
    def __add__(
        self: Uncertain[SurfaceActivity],
        other: Uncertain[SurfaceActivity] | SurfaceActivity,
    ) -> Uncertain[SurfaceActivity]: ...
    @overload
    def __add__(
        self: Uncertain[SurfaceChargeDensity],
        other: Uncertain[SurfaceChargeDensity] | SurfaceChargeDensity,
    ) -> Uncertain[SurfaceChargeDensity]: ...
    @overload
    def __add__(
        self: Uncertain[SurfaceTension],
        other: Uncertain[SurfaceTension] | SurfaceTension,
    ) -> Uncertain[SurfaceTension]: ...
    @overload
    def __add__(
        self: Uncertain[TemperatureDelta],
        other: Uncertain[TemperatureDelta] | TemperatureDelta,
    ) -> Uncertain[TemperatureDelta]: ...
    @overload
    def __add__(
        self: Uncertain[TemperatureGradient],
        other: Uncertain[TemperatureGradient] | TemperatureGradient,
    ) -> Uncertain[TemperatureGradient]: ...
    @overload
    def __add__(
        self: Uncertain[ThermalConductivity],
        other: Uncertain[ThermalConductivity] | ThermalConductivity,
    ) -> Uncertain[ThermalConductivity]: ...
    @overload
    def __add__(
        self: Uncertain[Time], other: Uncertain[Time] | Time
    ) -> Uncertain[Time]: ...
    @overload
    def __add__(
        self: Uncertain[TimeCubed], other: Uncertain[TimeCubed] | TimeCubed
    ) -> Uncertain[TimeCubed]: ...
    @overload
    def __add__(
        self: Uncertain[TimeFourthPower],
        other: Uncertain[TimeFourthPower] | TimeFourthPower,
    ) -> Uncertain[TimeFourthPower]: ...
    @overload
    def __add__(
        self: Uncertain[TimeSquared], other: Uncertain[TimeSquared] | TimeSquared
    ) -> Uncertain[TimeSquared]: ...
    @overload
    def __add__(
        self: Uncertain[Torque], other: Uncertain[Torque] | Torque
    ) -> Uncertain[Torque]: ...
    @overload
    def __add__(
        self: Uncertain[Velocity], other: Uncertain[Velocity] | Velocity
    ) -> Uncertain[Velocity]: ...
    @overload
    def __add__(
        self: Uncertain[VelocitySquared],
        other: Uncertain[VelocitySquared] | VelocitySquared,
    ) -> Uncertain[VelocitySquared]: ...
    @overload
    def __add__(
        self: Uncertain[Voltage], other: Uncertain[Voltage] | Voltage
    ) -> Uncertain[Voltage]: ...
    @overload
    def __add__(
        self: Uncertain[VoltageSquared],
        other: Uncertain[VoltageSquared] | VoltageSquared,
    ) -> Uncertain[VoltageSquared]: ...
    @overload
    def __add__(
        self: Uncertain[Volume], other: Uncertain[Volume] | Volume
    ) -> Uncertain[Volume]: ...
    @overload
    def __add__(
        self: Uncertain[VolumeChargeDensity],
        other: Uncertain[VolumeChargeDensity] | VolumeChargeDensity,
    ) -> Uncertain[VolumeChargeDensity]: ...
    @overload
    def __add__(
        self: Uncertain[VolumetricFlowRate],
        other: Uncertain[VolumetricFlowRate] | VolumetricFlowRate,
    ) -> Uncertain[VolumetricFlowRate]: ...
    @overload
    def __add__(
        self: Uncertain[LinearQuantity],
        other: Uncertain[LinearQuantity] | LinearQuantity,
    ) -> Uncertain[LinearQuantity]: ...
    # END GENERATED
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
        if not isinstance(other, (Uncertain, ScalarQuantity, Numeric)):
            return NotImplemented
        return _binary(operator.add, self, other)

    # BEGIN GENERATED uncertainty __radd__
    @overload
    def __radd__(
        self: Uncertain[AbsorbedDose], other: AbsorbedDose
    ) -> Uncertain[AbsorbedDose]: ...
    @overload
    def __radd__(
        self: Uncertain[AbsorbedDoseRate], other: AbsorbedDoseRate
    ) -> Uncertain[AbsorbedDoseRate]: ...
    @overload
    def __radd__(
        self: Uncertain[Acceleration], other: Acceleration
    ) -> Uncertain[Acceleration]: ...
    @overload
    def __radd__(self: Uncertain[Activity], other: Activity) -> Uncertain[Activity]: ...
    @overload
    def __radd__(
        self: Uncertain[ActivityConcentration], other: ActivityConcentration
    ) -> Uncertain[ActivityConcentration]: ...
    @overload
    def __radd__(
        self: Uncertain[AmountOfSubstance], other: AmountOfSubstance
    ) -> Uncertain[AmountOfSubstance]: ...
    @overload
    def __radd__(self: Uncertain[Angle], other: Angle) -> Uncertain[Angle]: ...
    @overload
    def __radd__(
        self: Uncertain[AngularAcceleration], other: AngularAcceleration
    ) -> Uncertain[AngularAcceleration]: ...
    @overload
    def __radd__(
        self: Uncertain[AngularDisplacement], other: AngularDisplacement
    ) -> Uncertain[AngularDisplacement]: ...
    @overload
    def __radd__(
        self: Uncertain[AngularJerk], other: AngularJerk
    ) -> Uncertain[AngularJerk]: ...
    @overload
    def __radd__(
        self: Uncertain[AngularMomentum], other: AngularMomentum
    ) -> Uncertain[AngularMomentum]: ...
    @overload
    def __radd__(
        self: Uncertain[AngularVelocity], other: AngularVelocity
    ) -> Uncertain[AngularVelocity]: ...
    @overload
    def __radd__(
        self: Uncertain[AngularVelocitySquared], other: AngularVelocitySquared
    ) -> Uncertain[AngularVelocitySquared]: ...
    @overload
    def __radd__(
        self: Uncertain[ApparentPower], other: ApparentPower
    ) -> Uncertain[ApparentPower]: ...
    @overload
    def __radd__(self: Uncertain[Area], other: Area) -> Uncertain[Area]: ...
    @overload
    def __radd__(self: Uncertain[BaudRate], other: BaudRate) -> Uncertain[BaudRate]: ...
    @overload
    def __radd__(
        self: Uncertain[Capacitance], other: Capacitance
    ) -> Uncertain[Capacitance]: ...
    @overload
    def __radd__(
        self: Uncertain[CatalyticActivity], other: CatalyticActivity
    ) -> Uncertain[CatalyticActivity]: ...
    @overload
    def __radd__(self: Uncertain[Charge], other: Charge) -> Uncertain[Charge]: ...
    @overload
    def __radd__(
        self: Uncertain[Conductance], other: Conductance
    ) -> Uncertain[Conductance]: ...
    @overload
    def __radd__(self: Uncertain[Current], other: Current) -> Uncertain[Current]: ...
    @overload
    def __radd__(
        self: Uncertain[CurrentDensity], other: CurrentDensity
    ) -> Uncertain[CurrentDensity]: ...
    @overload
    def __radd__(
        self: Uncertain[CurrentSquared], other: CurrentSquared
    ) -> Uncertain[CurrentSquared]: ...
    @overload
    def __radd__(self: Uncertain[Data], other: Data) -> Uncertain[Data]: ...
    @overload
    def __radd__(self: Uncertain[DataRate], other: DataRate) -> Uncertain[DataRate]: ...
    @overload
    def __radd__(self: Uncertain[Density], other: Density) -> Uncertain[Density]: ...
    @overload
    def __radd__(
        self: Uncertain[DynamicViscosity], other: DynamicViscosity
    ) -> Uncertain[DynamicViscosity]: ...
    @overload
    def __radd__(
        self: Uncertain[ElectricFieldStrength], other: ElectricFieldStrength
    ) -> Uncertain[ElectricFieldStrength]: ...
    @overload
    def __radd__(
        self: Uncertain[ElectricFieldStrengthSquared],
        other: ElectricFieldStrengthSquared,
    ) -> Uncertain[ElectricFieldStrengthSquared]: ...
    @overload
    def __radd__(
        self: Uncertain[ElectricFluxDensity], other: ElectricFluxDensity
    ) -> Uncertain[ElectricFluxDensity]: ...
    @overload
    def __radd__(
        self: Uncertain[ElectricalConductivity], other: ElectricalConductivity
    ) -> Uncertain[ElectricalConductivity]: ...
    @overload
    def __radd__(
        self: Uncertain[ElectricalResistivity], other: ElectricalResistivity
    ) -> Uncertain[ElectricalResistivity]: ...
    @overload
    def __radd__(self: Uncertain[Energy], other: Energy) -> Uncertain[Energy]: ...
    @overload
    def __radd__(
        self: Uncertain[EnergyDensity], other: EnergyDensity
    ) -> Uncertain[EnergyDensity]: ...
    @overload
    def __radd__(
        self: Uncertain[EntitiesPerAmount], other: EntitiesPerAmount
    ) -> Uncertain[EntitiesPerAmount]: ...
    @overload
    def __radd__(self: Uncertain[Entropy], other: Entropy) -> Uncertain[Entropy]: ...
    @overload
    def __radd__(
        self: Uncertain[EquivalentDose], other: EquivalentDose
    ) -> Uncertain[EquivalentDose]: ...
    @overload
    def __radd__(
        self: Uncertain[EquivalentDoseRate], other: EquivalentDoseRate
    ) -> Uncertain[EquivalentDoseRate]: ...
    @overload
    def __radd__(self: Uncertain[Exposure], other: Exposure) -> Uncertain[Exposure]: ...
    @overload
    def __radd__(
        self: Uncertain[ExposureRate], other: ExposureRate
    ) -> Uncertain[ExposureRate]: ...
    @overload
    def __radd__(
        self: Uncertain[FirstMomentOfMass], other: FirstMomentOfMass
    ) -> Uncertain[FirstMomentOfMass]: ...
    @overload
    def __radd__(self: Uncertain[Fluence], other: Fluence) -> Uncertain[Fluence]: ...
    @overload
    def __radd__(self: Uncertain[Force], other: Force) -> Uncertain[Force]: ...
    @overload
    def __radd__(
        self: Uncertain[Frequency], other: Frequency
    ) -> Uncertain[Frequency]: ...
    @overload
    def __radd__(
        self: Uncertain[HeatCapacity], other: HeatCapacity
    ) -> Uncertain[HeatCapacity]: ...
    @overload
    def __radd__(self: Uncertain[HeatFlux], other: HeatFlux) -> Uncertain[HeatFlux]: ...
    @overload
    def __radd__(
        self: Uncertain[HeatingRate], other: HeatingRate
    ) -> Uncertain[HeatingRate]: ...
    @overload
    def __radd__(
        self: Uncertain[Illuminance], other: Illuminance
    ) -> Uncertain[Illuminance]: ...
    @overload
    def __radd__(
        self: Uncertain[Impedance], other: Impedance
    ) -> Uncertain[Impedance]: ...
    @overload
    def __radd__(self: Uncertain[Impulse], other: Impulse) -> Uncertain[Impulse]: ...
    @overload
    def __radd__(
        self: Uncertain[Inductance], other: Inductance
    ) -> Uncertain[Inductance]: ...
    @overload
    def __radd__(self: Uncertain[Jerk], other: Jerk) -> Uncertain[Jerk]: ...
    @overload
    def __radd__(
        self: Uncertain[KinematicViscosity], other: KinematicViscosity
    ) -> Uncertain[KinematicViscosity]: ...
    @overload
    def __radd__(self: Uncertain[Length], other: Length) -> Uncertain[Length]: ...
    @overload
    def __radd__(
        self: Uncertain[LengthTemperature], other: LengthTemperature
    ) -> Uncertain[LengthTemperature]: ...
    @overload
    def __radd__(
        self: Uncertain[LinearChargeDensity], other: LinearChargeDensity
    ) -> Uncertain[LinearChargeDensity]: ...
    @overload
    def __radd__(
        self: Uncertain[LogarithmicRatio], other: LogarithmicRatio
    ) -> Uncertain[LogarithmicRatio]: ...
    @overload
    def __radd__(
        self: Uncertain[Luminance], other: Luminance
    ) -> Uncertain[Luminance]: ...
    @overload
    def __radd__(
        self: Uncertain[LuminousEfficacy], other: LuminousEfficacy
    ) -> Uncertain[LuminousEfficacy]: ...
    @overload
    def __radd__(
        self: Uncertain[LuminousEnergy], other: LuminousEnergy
    ) -> Uncertain[LuminousEnergy]: ...
    @overload
    def __radd__(
        self: Uncertain[LuminousExposure], other: LuminousExposure
    ) -> Uncertain[LuminousExposure]: ...
    @overload
    def __radd__(
        self: Uncertain[LuminousFlux], other: LuminousFlux
    ) -> Uncertain[LuminousFlux]: ...
    @overload
    def __radd__(
        self: Uncertain[LuminousIntensity], other: LuminousIntensity
    ) -> Uncertain[LuminousIntensity]: ...
    @overload
    def __radd__(
        self: Uncertain[MagneticFieldStrength], other: MagneticFieldStrength
    ) -> Uncertain[MagneticFieldStrength]: ...
    @overload
    def __radd__(
        self: Uncertain[MagneticFlux], other: MagneticFlux
    ) -> Uncertain[MagneticFlux]: ...
    @overload
    def __radd__(
        self: Uncertain[MagneticFluxDensity], other: MagneticFluxDensity
    ) -> Uncertain[MagneticFluxDensity]: ...
    @overload
    def __radd__(
        self: Uncertain[Magnetization], other: Magnetization
    ) -> Uncertain[Magnetization]: ...
    @overload
    def __radd__(self: Uncertain[Mass], other: Mass) -> Uncertain[Mass]: ...
    @overload
    def __radd__(
        self: Uncertain[MassFlowRate], other: MassFlowRate
    ) -> Uncertain[MassFlowRate]: ...
    @overload
    def __radd__(self: Uncertain[Molality], other: Molality) -> Uncertain[Molality]: ...
    @overload
    def __radd__(
        self: Uncertain[MolarCharge], other: MolarCharge
    ) -> Uncertain[MolarCharge]: ...
    @overload
    def __radd__(
        self: Uncertain[MolarConcentration], other: MolarConcentration
    ) -> Uncertain[MolarConcentration]: ...
    @overload
    def __radd__(
        self: Uncertain[MolarEnergy], other: MolarEnergy
    ) -> Uncertain[MolarEnergy]: ...
    @overload
    def __radd__(
        self: Uncertain[MolarEntropy], other: MolarEntropy
    ) -> Uncertain[MolarEntropy]: ...
    @overload
    def __radd__(
        self: Uncertain[MolarFlowRate], other: MolarFlowRate
    ) -> Uncertain[MolarFlowRate]: ...
    @overload
    def __radd__(
        self: Uncertain[MolarHeatCapacity], other: MolarHeatCapacity
    ) -> Uncertain[MolarHeatCapacity]: ...
    @overload
    def __radd__(
        self: Uncertain[MolarMass], other: MolarMass
    ) -> Uncertain[MolarMass]: ...
    @overload
    def __radd__(
        self: Uncertain[MolarVolume], other: MolarVolume
    ) -> Uncertain[MolarVolume]: ...
    @overload
    def __radd__(
        self: Uncertain[MomentOfInertia], other: MomentOfInertia
    ) -> Uncertain[MomentOfInertia]: ...
    @overload
    def __radd__(self: Uncertain[Momentum], other: Momentum) -> Uncertain[Momentum]: ...
    @overload
    def __radd__(
        self: Uncertain[Permeability], other: Permeability
    ) -> Uncertain[Permeability]: ...
    @overload
    def __radd__(
        self: Uncertain[Permittivity], other: Permittivity
    ) -> Uncertain[Permittivity]: ...
    @overload
    def __radd__(self: Uncertain[Power], other: Power) -> Uncertain[Power]: ...
    @overload
    def __radd__(self: Uncertain[Pressure], other: Pressure) -> Uncertain[Pressure]: ...
    @overload
    def __radd__(
        self: Uncertain[Proportion], other: Proportion
    ) -> Uncertain[Proportion]: ...
    @overload
    def __radd__(
        self: Uncertain[Reactance], other: Reactance
    ) -> Uncertain[Reactance]: ...
    @overload
    def __radd__(
        self: Uncertain[ReactivePower], other: ReactivePower
    ) -> Uncertain[ReactivePower]: ...
    @overload
    def __radd__(
        self: Uncertain[ReciprocalTemperature], other: ReciprocalTemperature
    ) -> Uncertain[ReciprocalTemperature]: ...
    @overload
    def __radd__(
        self: Uncertain[Resistance], other: Resistance
    ) -> Uncertain[Resistance]: ...
    @overload
    def __radd__(
        self: Uncertain[ResistancePerLength], other: ResistancePerLength
    ) -> Uncertain[ResistancePerLength]: ...
    @overload
    def __radd__(
        self: Uncertain[SampleRate], other: SampleRate
    ) -> Uncertain[SampleRate]: ...
    @overload
    def __radd__(
        self: Uncertain[SamplingPeriod], other: SamplingPeriod
    ) -> Uncertain[SamplingPeriod]: ...
    @overload
    def __radd__(self: Uncertain[Snap], other: Snap) -> Uncertain[Snap]: ...
    @overload
    def __radd__(
        self: Uncertain[SolidAngle], other: SolidAngle
    ) -> Uncertain[SolidAngle]: ...
    @overload
    def __radd__(
        self: Uncertain[SpecificActivity], other: SpecificActivity
    ) -> Uncertain[SpecificActivity]: ...
    @overload
    def __radd__(
        self: Uncertain[SpecificCharge], other: SpecificCharge
    ) -> Uncertain[SpecificCharge]: ...
    @overload
    def __radd__(
        self: Uncertain[SpecificCurrent], other: SpecificCurrent
    ) -> Uncertain[SpecificCurrent]: ...
    @overload
    def __radd__(
        self: Uncertain[SpecificEnergy], other: SpecificEnergy
    ) -> Uncertain[SpecificEnergy]: ...
    @overload
    def __radd__(
        self: Uncertain[SpecificEntropy], other: SpecificEntropy
    ) -> Uncertain[SpecificEntropy]: ...
    @overload
    def __radd__(
        self: Uncertain[SpecificHeatCapacity], other: SpecificHeatCapacity
    ) -> Uncertain[SpecificHeatCapacity]: ...
    @overload
    def __radd__(
        self: Uncertain[SpecificPower], other: SpecificPower
    ) -> Uncertain[SpecificPower]: ...
    @overload
    def __radd__(self: Uncertain[Stress], other: Stress) -> Uncertain[Stress]: ...
    @overload
    def __radd__(
        self: Uncertain[SurfaceActivity], other: SurfaceActivity
    ) -> Uncertain[SurfaceActivity]: ...
    @overload
    def __radd__(
        self: Uncertain[SurfaceChargeDensity], other: SurfaceChargeDensity
    ) -> Uncertain[SurfaceChargeDensity]: ...
    @overload
    def __radd__(
        self: Uncertain[SurfaceTension], other: SurfaceTension
    ) -> Uncertain[SurfaceTension]: ...
    @overload
    def __radd__(
        self: Uncertain[TemperatureDelta], other: TemperatureDelta
    ) -> Uncertain[TemperatureDelta]: ...
    @overload
    def __radd__(
        self: Uncertain[TemperatureGradient], other: TemperatureGradient
    ) -> Uncertain[TemperatureGradient]: ...
    @overload
    def __radd__(
        self: Uncertain[ThermalConductivity], other: ThermalConductivity
    ) -> Uncertain[ThermalConductivity]: ...
    @overload
    def __radd__(self: Uncertain[Time], other: Time) -> Uncertain[Time]: ...
    @overload
    def __radd__(
        self: Uncertain[TimeCubed], other: TimeCubed
    ) -> Uncertain[TimeCubed]: ...
    @overload
    def __radd__(
        self: Uncertain[TimeFourthPower], other: TimeFourthPower
    ) -> Uncertain[TimeFourthPower]: ...
    @overload
    def __radd__(
        self: Uncertain[TimeSquared], other: TimeSquared
    ) -> Uncertain[TimeSquared]: ...
    @overload
    def __radd__(self: Uncertain[Torque], other: Torque) -> Uncertain[Torque]: ...
    @overload
    def __radd__(self: Uncertain[Velocity], other: Velocity) -> Uncertain[Velocity]: ...
    @overload
    def __radd__(
        self: Uncertain[VelocitySquared], other: VelocitySquared
    ) -> Uncertain[VelocitySquared]: ...
    @overload
    def __radd__(self: Uncertain[Voltage], other: Voltage) -> Uncertain[Voltage]: ...
    @overload
    def __radd__(
        self: Uncertain[VoltageSquared], other: VoltageSquared
    ) -> Uncertain[VoltageSquared]: ...
    @overload
    def __radd__(self: Uncertain[Volume], other: Volume) -> Uncertain[Volume]: ...
    @overload
    def __radd__(
        self: Uncertain[VolumeChargeDensity], other: VolumeChargeDensity
    ) -> Uncertain[VolumeChargeDensity]: ...
    @overload
    def __radd__(
        self: Uncertain[VolumetricFlowRate], other: VolumetricFlowRate
    ) -> Uncertain[VolumetricFlowRate]: ...
    @overload
    def __radd__(
        self: Uncertain[LinearQuantity], other: LinearQuantity
    ) -> Uncertain[LinearQuantity]: ...
    # END GENERATED
    @overload
    def __radd__(
        self: Uncertain[Temperature], other: TemperatureDelta
    ) -> Uncertain[Temperature]: ...
    @overload
    def __radd__(self: Uncertain[Instant], other: Time) -> Uncertain[Instant]: ...
    @overload
    def __radd__(
        self: Uncertain[PowerLevel], other: LogarithmicRatio
    ) -> Uncertain[PowerLevel]: ...
    @overload
    def __radd__(
        self: Uncertain[VoltageLevel], other: LogarithmicRatio
    ) -> Uncertain[VoltageLevel]: ...
    @overload
    def __radd__(
        self: Uncertain[TemperatureDelta], other: Temperature
    ) -> Uncertain[Temperature]: ...
    @overload
    def __radd__(self: Uncertain[Time], other: Instant) -> Uncertain[Instant]: ...
    @overload
    def __radd__(
        self: Uncertain[LogarithmicRatio], other: PowerLevel
    ) -> Uncertain[PowerLevel]: ...
    @overload
    def __radd__(
        self: Uncertain[LogarithmicRatio], other: VoltageLevel
    ) -> Uncertain[VoltageLevel]: ...

    def __radd__(self, other: object) -> Uncertain[Any]:
        """Add an exact value on the left to this uncertain value."""
        if not isinstance(other, (Uncertain, ScalarQuantity, Numeric)):
            return NotImplemented
        return _binary(operator.add, other, self)

    # BEGIN GENERATED uncertainty __sub__
    @overload
    def __sub__(
        self: Uncertain[AbsorbedDose], other: Uncertain[AbsorbedDose] | AbsorbedDose
    ) -> Uncertain[AbsorbedDose]: ...
    @overload
    def __sub__(
        self: Uncertain[AbsorbedDoseRate],
        other: Uncertain[AbsorbedDoseRate] | AbsorbedDoseRate,
    ) -> Uncertain[AbsorbedDoseRate]: ...
    @overload
    def __sub__(
        self: Uncertain[Acceleration], other: Uncertain[Acceleration] | Acceleration
    ) -> Uncertain[Acceleration]: ...
    @overload
    def __sub__(
        self: Uncertain[Activity], other: Uncertain[Activity] | Activity
    ) -> Uncertain[Activity]: ...
    @overload
    def __sub__(
        self: Uncertain[ActivityConcentration],
        other: Uncertain[ActivityConcentration] | ActivityConcentration,
    ) -> Uncertain[ActivityConcentration]: ...
    @overload
    def __sub__(
        self: Uncertain[AmountOfSubstance],
        other: Uncertain[AmountOfSubstance] | AmountOfSubstance,
    ) -> Uncertain[AmountOfSubstance]: ...
    @overload
    def __sub__(
        self: Uncertain[Angle], other: Uncertain[Angle] | Angle
    ) -> Uncertain[Angle]: ...
    @overload
    def __sub__(
        self: Uncertain[AngularAcceleration],
        other: Uncertain[AngularAcceleration] | AngularAcceleration,
    ) -> Uncertain[AngularAcceleration]: ...
    @overload
    def __sub__(
        self: Uncertain[AngularDisplacement],
        other: Uncertain[AngularDisplacement] | AngularDisplacement,
    ) -> Uncertain[AngularDisplacement]: ...
    @overload
    def __sub__(
        self: Uncertain[AngularJerk], other: Uncertain[AngularJerk] | AngularJerk
    ) -> Uncertain[AngularJerk]: ...
    @overload
    def __sub__(
        self: Uncertain[AngularMomentum],
        other: Uncertain[AngularMomentum] | AngularMomentum,
    ) -> Uncertain[AngularMomentum]: ...
    @overload
    def __sub__(
        self: Uncertain[AngularVelocity],
        other: Uncertain[AngularVelocity] | AngularVelocity,
    ) -> Uncertain[AngularVelocity]: ...
    @overload
    def __sub__(
        self: Uncertain[AngularVelocitySquared],
        other: Uncertain[AngularVelocitySquared] | AngularVelocitySquared,
    ) -> Uncertain[AngularVelocitySquared]: ...
    @overload
    def __sub__(
        self: Uncertain[ApparentPower], other: Uncertain[ApparentPower] | ApparentPower
    ) -> Uncertain[ApparentPower]: ...
    @overload
    def __sub__(
        self: Uncertain[Area], other: Uncertain[Area] | Area
    ) -> Uncertain[Area]: ...
    @overload
    def __sub__(
        self: Uncertain[BaudRate], other: Uncertain[BaudRate] | BaudRate
    ) -> Uncertain[BaudRate]: ...
    @overload
    def __sub__(
        self: Uncertain[Capacitance], other: Uncertain[Capacitance] | Capacitance
    ) -> Uncertain[Capacitance]: ...
    @overload
    def __sub__(
        self: Uncertain[CatalyticActivity],
        other: Uncertain[CatalyticActivity] | CatalyticActivity,
    ) -> Uncertain[CatalyticActivity]: ...
    @overload
    def __sub__(
        self: Uncertain[Charge], other: Uncertain[Charge] | Charge
    ) -> Uncertain[Charge]: ...
    @overload
    def __sub__(
        self: Uncertain[Conductance], other: Uncertain[Conductance] | Conductance
    ) -> Uncertain[Conductance]: ...
    @overload
    def __sub__(
        self: Uncertain[Current], other: Uncertain[Current] | Current
    ) -> Uncertain[Current]: ...
    @overload
    def __sub__(
        self: Uncertain[CurrentDensity],
        other: Uncertain[CurrentDensity] | CurrentDensity,
    ) -> Uncertain[CurrentDensity]: ...
    @overload
    def __sub__(
        self: Uncertain[CurrentSquared],
        other: Uncertain[CurrentSquared] | CurrentSquared,
    ) -> Uncertain[CurrentSquared]: ...
    @overload
    def __sub__(
        self: Uncertain[Data], other: Uncertain[Data] | Data
    ) -> Uncertain[Data]: ...
    @overload
    def __sub__(
        self: Uncertain[DataRate], other: Uncertain[DataRate] | DataRate
    ) -> Uncertain[DataRate]: ...
    @overload
    def __sub__(
        self: Uncertain[Density], other: Uncertain[Density] | Density
    ) -> Uncertain[Density]: ...
    @overload
    def __sub__(
        self: Uncertain[DynamicViscosity],
        other: Uncertain[DynamicViscosity] | DynamicViscosity,
    ) -> Uncertain[DynamicViscosity]: ...
    @overload
    def __sub__(
        self: Uncertain[ElectricFieldStrength],
        other: Uncertain[ElectricFieldStrength] | ElectricFieldStrength,
    ) -> Uncertain[ElectricFieldStrength]: ...
    @overload
    def __sub__(
        self: Uncertain[ElectricFieldStrengthSquared],
        other: Uncertain[ElectricFieldStrengthSquared] | ElectricFieldStrengthSquared,
    ) -> Uncertain[ElectricFieldStrengthSquared]: ...
    @overload
    def __sub__(
        self: Uncertain[ElectricFluxDensity],
        other: Uncertain[ElectricFluxDensity] | ElectricFluxDensity,
    ) -> Uncertain[ElectricFluxDensity]: ...
    @overload
    def __sub__(
        self: Uncertain[ElectricalConductivity],
        other: Uncertain[ElectricalConductivity] | ElectricalConductivity,
    ) -> Uncertain[ElectricalConductivity]: ...
    @overload
    def __sub__(
        self: Uncertain[ElectricalResistivity],
        other: Uncertain[ElectricalResistivity] | ElectricalResistivity,
    ) -> Uncertain[ElectricalResistivity]: ...
    @overload
    def __sub__(
        self: Uncertain[Energy], other: Uncertain[Energy] | Energy
    ) -> Uncertain[Energy]: ...
    @overload
    def __sub__(
        self: Uncertain[EnergyDensity], other: Uncertain[EnergyDensity] | EnergyDensity
    ) -> Uncertain[EnergyDensity]: ...
    @overload
    def __sub__(
        self: Uncertain[EntitiesPerAmount],
        other: Uncertain[EntitiesPerAmount] | EntitiesPerAmount,
    ) -> Uncertain[EntitiesPerAmount]: ...
    @overload
    def __sub__(
        self: Uncertain[Entropy], other: Uncertain[Entropy] | Entropy
    ) -> Uncertain[Entropy]: ...
    @overload
    def __sub__(
        self: Uncertain[EquivalentDose],
        other: Uncertain[EquivalentDose] | EquivalentDose,
    ) -> Uncertain[EquivalentDose]: ...
    @overload
    def __sub__(
        self: Uncertain[EquivalentDoseRate],
        other: Uncertain[EquivalentDoseRate] | EquivalentDoseRate,
    ) -> Uncertain[EquivalentDoseRate]: ...
    @overload
    def __sub__(
        self: Uncertain[Exposure], other: Uncertain[Exposure] | Exposure
    ) -> Uncertain[Exposure]: ...
    @overload
    def __sub__(
        self: Uncertain[ExposureRate], other: Uncertain[ExposureRate] | ExposureRate
    ) -> Uncertain[ExposureRate]: ...
    @overload
    def __sub__(
        self: Uncertain[FirstMomentOfMass],
        other: Uncertain[FirstMomentOfMass] | FirstMomentOfMass,
    ) -> Uncertain[FirstMomentOfMass]: ...
    @overload
    def __sub__(
        self: Uncertain[Fluence], other: Uncertain[Fluence] | Fluence
    ) -> Uncertain[Fluence]: ...
    @overload
    def __sub__(
        self: Uncertain[Force], other: Uncertain[Force] | Force
    ) -> Uncertain[Force]: ...
    @overload
    def __sub__(
        self: Uncertain[Frequency], other: Uncertain[Frequency] | Frequency
    ) -> Uncertain[Frequency]: ...
    @overload
    def __sub__(
        self: Uncertain[HeatCapacity], other: Uncertain[HeatCapacity] | HeatCapacity
    ) -> Uncertain[HeatCapacity]: ...
    @overload
    def __sub__(
        self: Uncertain[HeatFlux], other: Uncertain[HeatFlux] | HeatFlux
    ) -> Uncertain[HeatFlux]: ...
    @overload
    def __sub__(
        self: Uncertain[HeatingRate], other: Uncertain[HeatingRate] | HeatingRate
    ) -> Uncertain[HeatingRate]: ...
    @overload
    def __sub__(
        self: Uncertain[Illuminance], other: Uncertain[Illuminance] | Illuminance
    ) -> Uncertain[Illuminance]: ...
    @overload
    def __sub__(
        self: Uncertain[Impedance], other: Uncertain[Impedance] | Impedance
    ) -> Uncertain[Impedance]: ...
    @overload
    def __sub__(
        self: Uncertain[Impulse], other: Uncertain[Impulse] | Impulse
    ) -> Uncertain[Impulse]: ...
    @overload
    def __sub__(
        self: Uncertain[Inductance], other: Uncertain[Inductance] | Inductance
    ) -> Uncertain[Inductance]: ...
    @overload
    def __sub__(
        self: Uncertain[Jerk], other: Uncertain[Jerk] | Jerk
    ) -> Uncertain[Jerk]: ...
    @overload
    def __sub__(
        self: Uncertain[KinematicViscosity],
        other: Uncertain[KinematicViscosity] | KinematicViscosity,
    ) -> Uncertain[KinematicViscosity]: ...
    @overload
    def __sub__(
        self: Uncertain[Length], other: Uncertain[Length] | Length
    ) -> Uncertain[Length]: ...
    @overload
    def __sub__(
        self: Uncertain[LengthTemperature],
        other: Uncertain[LengthTemperature] | LengthTemperature,
    ) -> Uncertain[LengthTemperature]: ...
    @overload
    def __sub__(
        self: Uncertain[LinearChargeDensity],
        other: Uncertain[LinearChargeDensity] | LinearChargeDensity,
    ) -> Uncertain[LinearChargeDensity]: ...
    @overload
    def __sub__(
        self: Uncertain[LogarithmicRatio],
        other: Uncertain[LogarithmicRatio] | LogarithmicRatio,
    ) -> Uncertain[LogarithmicRatio]: ...
    @overload
    def __sub__(
        self: Uncertain[Luminance], other: Uncertain[Luminance] | Luminance
    ) -> Uncertain[Luminance]: ...
    @overload
    def __sub__(
        self: Uncertain[LuminousEfficacy],
        other: Uncertain[LuminousEfficacy] | LuminousEfficacy,
    ) -> Uncertain[LuminousEfficacy]: ...
    @overload
    def __sub__(
        self: Uncertain[LuminousEnergy],
        other: Uncertain[LuminousEnergy] | LuminousEnergy,
    ) -> Uncertain[LuminousEnergy]: ...
    @overload
    def __sub__(
        self: Uncertain[LuminousExposure],
        other: Uncertain[LuminousExposure] | LuminousExposure,
    ) -> Uncertain[LuminousExposure]: ...
    @overload
    def __sub__(
        self: Uncertain[LuminousFlux], other: Uncertain[LuminousFlux] | LuminousFlux
    ) -> Uncertain[LuminousFlux]: ...
    @overload
    def __sub__(
        self: Uncertain[LuminousIntensity],
        other: Uncertain[LuminousIntensity] | LuminousIntensity,
    ) -> Uncertain[LuminousIntensity]: ...
    @overload
    def __sub__(
        self: Uncertain[MagneticFieldStrength],
        other: Uncertain[MagneticFieldStrength] | MagneticFieldStrength,
    ) -> Uncertain[MagneticFieldStrength]: ...
    @overload
    def __sub__(
        self: Uncertain[MagneticFlux], other: Uncertain[MagneticFlux] | MagneticFlux
    ) -> Uncertain[MagneticFlux]: ...
    @overload
    def __sub__(
        self: Uncertain[MagneticFluxDensity],
        other: Uncertain[MagneticFluxDensity] | MagneticFluxDensity,
    ) -> Uncertain[MagneticFluxDensity]: ...
    @overload
    def __sub__(
        self: Uncertain[Magnetization], other: Uncertain[Magnetization] | Magnetization
    ) -> Uncertain[Magnetization]: ...
    @overload
    def __sub__(
        self: Uncertain[Mass], other: Uncertain[Mass] | Mass
    ) -> Uncertain[Mass]: ...
    @overload
    def __sub__(
        self: Uncertain[MassFlowRate], other: Uncertain[MassFlowRate] | MassFlowRate
    ) -> Uncertain[MassFlowRate]: ...
    @overload
    def __sub__(
        self: Uncertain[Molality], other: Uncertain[Molality] | Molality
    ) -> Uncertain[Molality]: ...
    @overload
    def __sub__(
        self: Uncertain[MolarCharge], other: Uncertain[MolarCharge] | MolarCharge
    ) -> Uncertain[MolarCharge]: ...
    @overload
    def __sub__(
        self: Uncertain[MolarConcentration],
        other: Uncertain[MolarConcentration] | MolarConcentration,
    ) -> Uncertain[MolarConcentration]: ...
    @overload
    def __sub__(
        self: Uncertain[MolarEnergy], other: Uncertain[MolarEnergy] | MolarEnergy
    ) -> Uncertain[MolarEnergy]: ...
    @overload
    def __sub__(
        self: Uncertain[MolarEntropy], other: Uncertain[MolarEntropy] | MolarEntropy
    ) -> Uncertain[MolarEntropy]: ...
    @overload
    def __sub__(
        self: Uncertain[MolarFlowRate], other: Uncertain[MolarFlowRate] | MolarFlowRate
    ) -> Uncertain[MolarFlowRate]: ...
    @overload
    def __sub__(
        self: Uncertain[MolarHeatCapacity],
        other: Uncertain[MolarHeatCapacity] | MolarHeatCapacity,
    ) -> Uncertain[MolarHeatCapacity]: ...
    @overload
    def __sub__(
        self: Uncertain[MolarMass], other: Uncertain[MolarMass] | MolarMass
    ) -> Uncertain[MolarMass]: ...
    @overload
    def __sub__(
        self: Uncertain[MolarVolume], other: Uncertain[MolarVolume] | MolarVolume
    ) -> Uncertain[MolarVolume]: ...
    @overload
    def __sub__(
        self: Uncertain[MomentOfInertia],
        other: Uncertain[MomentOfInertia] | MomentOfInertia,
    ) -> Uncertain[MomentOfInertia]: ...
    @overload
    def __sub__(
        self: Uncertain[Momentum], other: Uncertain[Momentum] | Momentum
    ) -> Uncertain[Momentum]: ...
    @overload
    def __sub__(
        self: Uncertain[Permeability], other: Uncertain[Permeability] | Permeability
    ) -> Uncertain[Permeability]: ...
    @overload
    def __sub__(
        self: Uncertain[Permittivity], other: Uncertain[Permittivity] | Permittivity
    ) -> Uncertain[Permittivity]: ...
    @overload
    def __sub__(
        self: Uncertain[Power], other: Uncertain[Power] | Power
    ) -> Uncertain[Power]: ...
    @overload
    def __sub__(
        self: Uncertain[Pressure], other: Uncertain[Pressure] | Pressure
    ) -> Uncertain[Pressure]: ...
    @overload
    def __sub__(
        self: Uncertain[Proportion], other: Uncertain[Proportion] | Proportion
    ) -> Uncertain[Proportion]: ...
    @overload
    def __sub__(
        self: Uncertain[Reactance], other: Uncertain[Reactance] | Reactance
    ) -> Uncertain[Reactance]: ...
    @overload
    def __sub__(
        self: Uncertain[ReactivePower], other: Uncertain[ReactivePower] | ReactivePower
    ) -> Uncertain[ReactivePower]: ...
    @overload
    def __sub__(
        self: Uncertain[ReciprocalTemperature],
        other: Uncertain[ReciprocalTemperature] | ReciprocalTemperature,
    ) -> Uncertain[ReciprocalTemperature]: ...
    @overload
    def __sub__(
        self: Uncertain[Resistance], other: Uncertain[Resistance] | Resistance
    ) -> Uncertain[Resistance]: ...
    @overload
    def __sub__(
        self: Uncertain[ResistancePerLength],
        other: Uncertain[ResistancePerLength] | ResistancePerLength,
    ) -> Uncertain[ResistancePerLength]: ...
    @overload
    def __sub__(
        self: Uncertain[SampleRate], other: Uncertain[SampleRate] | SampleRate
    ) -> Uncertain[SampleRate]: ...
    @overload
    def __sub__(
        self: Uncertain[SamplingPeriod],
        other: Uncertain[SamplingPeriod] | SamplingPeriod,
    ) -> Uncertain[SamplingPeriod]: ...
    @overload
    def __sub__(
        self: Uncertain[Snap], other: Uncertain[Snap] | Snap
    ) -> Uncertain[Snap]: ...
    @overload
    def __sub__(
        self: Uncertain[SolidAngle], other: Uncertain[SolidAngle] | SolidAngle
    ) -> Uncertain[SolidAngle]: ...
    @overload
    def __sub__(
        self: Uncertain[SpecificActivity],
        other: Uncertain[SpecificActivity] | SpecificActivity,
    ) -> Uncertain[SpecificActivity]: ...
    @overload
    def __sub__(
        self: Uncertain[SpecificCharge],
        other: Uncertain[SpecificCharge] | SpecificCharge,
    ) -> Uncertain[SpecificCharge]: ...
    @overload
    def __sub__(
        self: Uncertain[SpecificCurrent],
        other: Uncertain[SpecificCurrent] | SpecificCurrent,
    ) -> Uncertain[SpecificCurrent]: ...
    @overload
    def __sub__(
        self: Uncertain[SpecificEnergy],
        other: Uncertain[SpecificEnergy] | SpecificEnergy,
    ) -> Uncertain[SpecificEnergy]: ...
    @overload
    def __sub__(
        self: Uncertain[SpecificEntropy],
        other: Uncertain[SpecificEntropy] | SpecificEntropy,
    ) -> Uncertain[SpecificEntropy]: ...
    @overload
    def __sub__(
        self: Uncertain[SpecificHeatCapacity],
        other: Uncertain[SpecificHeatCapacity] | SpecificHeatCapacity,
    ) -> Uncertain[SpecificHeatCapacity]: ...
    @overload
    def __sub__(
        self: Uncertain[SpecificPower], other: Uncertain[SpecificPower] | SpecificPower
    ) -> Uncertain[SpecificPower]: ...
    @overload
    def __sub__(
        self: Uncertain[Stress], other: Uncertain[Stress] | Stress
    ) -> Uncertain[Stress]: ...
    @overload
    def __sub__(
        self: Uncertain[SurfaceActivity],
        other: Uncertain[SurfaceActivity] | SurfaceActivity,
    ) -> Uncertain[SurfaceActivity]: ...
    @overload
    def __sub__(
        self: Uncertain[SurfaceChargeDensity],
        other: Uncertain[SurfaceChargeDensity] | SurfaceChargeDensity,
    ) -> Uncertain[SurfaceChargeDensity]: ...
    @overload
    def __sub__(
        self: Uncertain[SurfaceTension],
        other: Uncertain[SurfaceTension] | SurfaceTension,
    ) -> Uncertain[SurfaceTension]: ...
    @overload
    def __sub__(
        self: Uncertain[TemperatureDelta],
        other: Uncertain[TemperatureDelta] | TemperatureDelta,
    ) -> Uncertain[TemperatureDelta]: ...
    @overload
    def __sub__(
        self: Uncertain[TemperatureGradient],
        other: Uncertain[TemperatureGradient] | TemperatureGradient,
    ) -> Uncertain[TemperatureGradient]: ...
    @overload
    def __sub__(
        self: Uncertain[ThermalConductivity],
        other: Uncertain[ThermalConductivity] | ThermalConductivity,
    ) -> Uncertain[ThermalConductivity]: ...
    @overload
    def __sub__(
        self: Uncertain[Time], other: Uncertain[Time] | Time
    ) -> Uncertain[Time]: ...
    @overload
    def __sub__(
        self: Uncertain[TimeCubed], other: Uncertain[TimeCubed] | TimeCubed
    ) -> Uncertain[TimeCubed]: ...
    @overload
    def __sub__(
        self: Uncertain[TimeFourthPower],
        other: Uncertain[TimeFourthPower] | TimeFourthPower,
    ) -> Uncertain[TimeFourthPower]: ...
    @overload
    def __sub__(
        self: Uncertain[TimeSquared], other: Uncertain[TimeSquared] | TimeSquared
    ) -> Uncertain[TimeSquared]: ...
    @overload
    def __sub__(
        self: Uncertain[Torque], other: Uncertain[Torque] | Torque
    ) -> Uncertain[Torque]: ...
    @overload
    def __sub__(
        self: Uncertain[Velocity], other: Uncertain[Velocity] | Velocity
    ) -> Uncertain[Velocity]: ...
    @overload
    def __sub__(
        self: Uncertain[VelocitySquared],
        other: Uncertain[VelocitySquared] | VelocitySquared,
    ) -> Uncertain[VelocitySquared]: ...
    @overload
    def __sub__(
        self: Uncertain[Voltage], other: Uncertain[Voltage] | Voltage
    ) -> Uncertain[Voltage]: ...
    @overload
    def __sub__(
        self: Uncertain[VoltageSquared],
        other: Uncertain[VoltageSquared] | VoltageSquared,
    ) -> Uncertain[VoltageSquared]: ...
    @overload
    def __sub__(
        self: Uncertain[Volume], other: Uncertain[Volume] | Volume
    ) -> Uncertain[Volume]: ...
    @overload
    def __sub__(
        self: Uncertain[VolumeChargeDensity],
        other: Uncertain[VolumeChargeDensity] | VolumeChargeDensity,
    ) -> Uncertain[VolumeChargeDensity]: ...
    @overload
    def __sub__(
        self: Uncertain[VolumetricFlowRate],
        other: Uncertain[VolumetricFlowRate] | VolumetricFlowRate,
    ) -> Uncertain[VolumetricFlowRate]: ...
    @overload
    def __sub__(
        self: Uncertain[LinearQuantity],
        other: Uncertain[LinearQuantity] | LinearQuantity,
    ) -> Uncertain[LinearQuantity]: ...
    # END GENERATED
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
        if not isinstance(other, (Uncertain, ScalarQuantity, Numeric)):
            return NotImplemented
        return _binary(operator.sub, self, other)

    # BEGIN GENERATED uncertainty __rsub__
    @overload
    def __rsub__(
        self: Uncertain[AbsorbedDose], other: AbsorbedDose
    ) -> Uncertain[AbsorbedDose]: ...
    @overload
    def __rsub__(
        self: Uncertain[AbsorbedDoseRate], other: AbsorbedDoseRate
    ) -> Uncertain[AbsorbedDoseRate]: ...
    @overload
    def __rsub__(
        self: Uncertain[Acceleration], other: Acceleration
    ) -> Uncertain[Acceleration]: ...
    @overload
    def __rsub__(self: Uncertain[Activity], other: Activity) -> Uncertain[Activity]: ...
    @overload
    def __rsub__(
        self: Uncertain[ActivityConcentration], other: ActivityConcentration
    ) -> Uncertain[ActivityConcentration]: ...
    @overload
    def __rsub__(
        self: Uncertain[AmountOfSubstance], other: AmountOfSubstance
    ) -> Uncertain[AmountOfSubstance]: ...
    @overload
    def __rsub__(self: Uncertain[Angle], other: Angle) -> Uncertain[Angle]: ...
    @overload
    def __rsub__(
        self: Uncertain[AngularAcceleration], other: AngularAcceleration
    ) -> Uncertain[AngularAcceleration]: ...
    @overload
    def __rsub__(
        self: Uncertain[AngularDisplacement], other: AngularDisplacement
    ) -> Uncertain[AngularDisplacement]: ...
    @overload
    def __rsub__(
        self: Uncertain[AngularJerk], other: AngularJerk
    ) -> Uncertain[AngularJerk]: ...
    @overload
    def __rsub__(
        self: Uncertain[AngularMomentum], other: AngularMomentum
    ) -> Uncertain[AngularMomentum]: ...
    @overload
    def __rsub__(
        self: Uncertain[AngularVelocity], other: AngularVelocity
    ) -> Uncertain[AngularVelocity]: ...
    @overload
    def __rsub__(
        self: Uncertain[AngularVelocitySquared], other: AngularVelocitySquared
    ) -> Uncertain[AngularVelocitySquared]: ...
    @overload
    def __rsub__(
        self: Uncertain[ApparentPower], other: ApparentPower
    ) -> Uncertain[ApparentPower]: ...
    @overload
    def __rsub__(self: Uncertain[Area], other: Area) -> Uncertain[Area]: ...
    @overload
    def __rsub__(self: Uncertain[BaudRate], other: BaudRate) -> Uncertain[BaudRate]: ...
    @overload
    def __rsub__(
        self: Uncertain[Capacitance], other: Capacitance
    ) -> Uncertain[Capacitance]: ...
    @overload
    def __rsub__(
        self: Uncertain[CatalyticActivity], other: CatalyticActivity
    ) -> Uncertain[CatalyticActivity]: ...
    @overload
    def __rsub__(self: Uncertain[Charge], other: Charge) -> Uncertain[Charge]: ...
    @overload
    def __rsub__(
        self: Uncertain[Conductance], other: Conductance
    ) -> Uncertain[Conductance]: ...
    @overload
    def __rsub__(self: Uncertain[Current], other: Current) -> Uncertain[Current]: ...
    @overload
    def __rsub__(
        self: Uncertain[CurrentDensity], other: CurrentDensity
    ) -> Uncertain[CurrentDensity]: ...
    @overload
    def __rsub__(
        self: Uncertain[CurrentSquared], other: CurrentSquared
    ) -> Uncertain[CurrentSquared]: ...
    @overload
    def __rsub__(self: Uncertain[Data], other: Data) -> Uncertain[Data]: ...
    @overload
    def __rsub__(self: Uncertain[DataRate], other: DataRate) -> Uncertain[DataRate]: ...
    @overload
    def __rsub__(self: Uncertain[Density], other: Density) -> Uncertain[Density]: ...
    @overload
    def __rsub__(
        self: Uncertain[DynamicViscosity], other: DynamicViscosity
    ) -> Uncertain[DynamicViscosity]: ...
    @overload
    def __rsub__(
        self: Uncertain[ElectricFieldStrength], other: ElectricFieldStrength
    ) -> Uncertain[ElectricFieldStrength]: ...
    @overload
    def __rsub__(
        self: Uncertain[ElectricFieldStrengthSquared],
        other: ElectricFieldStrengthSquared,
    ) -> Uncertain[ElectricFieldStrengthSquared]: ...
    @overload
    def __rsub__(
        self: Uncertain[ElectricFluxDensity], other: ElectricFluxDensity
    ) -> Uncertain[ElectricFluxDensity]: ...
    @overload
    def __rsub__(
        self: Uncertain[ElectricalConductivity], other: ElectricalConductivity
    ) -> Uncertain[ElectricalConductivity]: ...
    @overload
    def __rsub__(
        self: Uncertain[ElectricalResistivity], other: ElectricalResistivity
    ) -> Uncertain[ElectricalResistivity]: ...
    @overload
    def __rsub__(self: Uncertain[Energy], other: Energy) -> Uncertain[Energy]: ...
    @overload
    def __rsub__(
        self: Uncertain[EnergyDensity], other: EnergyDensity
    ) -> Uncertain[EnergyDensity]: ...
    @overload
    def __rsub__(
        self: Uncertain[EntitiesPerAmount], other: EntitiesPerAmount
    ) -> Uncertain[EntitiesPerAmount]: ...
    @overload
    def __rsub__(self: Uncertain[Entropy], other: Entropy) -> Uncertain[Entropy]: ...
    @overload
    def __rsub__(
        self: Uncertain[EquivalentDose], other: EquivalentDose
    ) -> Uncertain[EquivalentDose]: ...
    @overload
    def __rsub__(
        self: Uncertain[EquivalentDoseRate], other: EquivalentDoseRate
    ) -> Uncertain[EquivalentDoseRate]: ...
    @overload
    def __rsub__(self: Uncertain[Exposure], other: Exposure) -> Uncertain[Exposure]: ...
    @overload
    def __rsub__(
        self: Uncertain[ExposureRate], other: ExposureRate
    ) -> Uncertain[ExposureRate]: ...
    @overload
    def __rsub__(
        self: Uncertain[FirstMomentOfMass], other: FirstMomentOfMass
    ) -> Uncertain[FirstMomentOfMass]: ...
    @overload
    def __rsub__(self: Uncertain[Fluence], other: Fluence) -> Uncertain[Fluence]: ...
    @overload
    def __rsub__(self: Uncertain[Force], other: Force) -> Uncertain[Force]: ...
    @overload
    def __rsub__(
        self: Uncertain[Frequency], other: Frequency
    ) -> Uncertain[Frequency]: ...
    @overload
    def __rsub__(
        self: Uncertain[HeatCapacity], other: HeatCapacity
    ) -> Uncertain[HeatCapacity]: ...
    @overload
    def __rsub__(self: Uncertain[HeatFlux], other: HeatFlux) -> Uncertain[HeatFlux]: ...
    @overload
    def __rsub__(
        self: Uncertain[HeatingRate], other: HeatingRate
    ) -> Uncertain[HeatingRate]: ...
    @overload
    def __rsub__(
        self: Uncertain[Illuminance], other: Illuminance
    ) -> Uncertain[Illuminance]: ...
    @overload
    def __rsub__(
        self: Uncertain[Impedance], other: Impedance
    ) -> Uncertain[Impedance]: ...
    @overload
    def __rsub__(self: Uncertain[Impulse], other: Impulse) -> Uncertain[Impulse]: ...
    @overload
    def __rsub__(
        self: Uncertain[Inductance], other: Inductance
    ) -> Uncertain[Inductance]: ...
    @overload
    def __rsub__(self: Uncertain[Jerk], other: Jerk) -> Uncertain[Jerk]: ...
    @overload
    def __rsub__(
        self: Uncertain[KinematicViscosity], other: KinematicViscosity
    ) -> Uncertain[KinematicViscosity]: ...
    @overload
    def __rsub__(self: Uncertain[Length], other: Length) -> Uncertain[Length]: ...
    @overload
    def __rsub__(
        self: Uncertain[LengthTemperature], other: LengthTemperature
    ) -> Uncertain[LengthTemperature]: ...
    @overload
    def __rsub__(
        self: Uncertain[LinearChargeDensity], other: LinearChargeDensity
    ) -> Uncertain[LinearChargeDensity]: ...
    @overload
    def __rsub__(
        self: Uncertain[LogarithmicRatio], other: LogarithmicRatio
    ) -> Uncertain[LogarithmicRatio]: ...
    @overload
    def __rsub__(
        self: Uncertain[Luminance], other: Luminance
    ) -> Uncertain[Luminance]: ...
    @overload
    def __rsub__(
        self: Uncertain[LuminousEfficacy], other: LuminousEfficacy
    ) -> Uncertain[LuminousEfficacy]: ...
    @overload
    def __rsub__(
        self: Uncertain[LuminousEnergy], other: LuminousEnergy
    ) -> Uncertain[LuminousEnergy]: ...
    @overload
    def __rsub__(
        self: Uncertain[LuminousExposure], other: LuminousExposure
    ) -> Uncertain[LuminousExposure]: ...
    @overload
    def __rsub__(
        self: Uncertain[LuminousFlux], other: LuminousFlux
    ) -> Uncertain[LuminousFlux]: ...
    @overload
    def __rsub__(
        self: Uncertain[LuminousIntensity], other: LuminousIntensity
    ) -> Uncertain[LuminousIntensity]: ...
    @overload
    def __rsub__(
        self: Uncertain[MagneticFieldStrength], other: MagneticFieldStrength
    ) -> Uncertain[MagneticFieldStrength]: ...
    @overload
    def __rsub__(
        self: Uncertain[MagneticFlux], other: MagneticFlux
    ) -> Uncertain[MagneticFlux]: ...
    @overload
    def __rsub__(
        self: Uncertain[MagneticFluxDensity], other: MagneticFluxDensity
    ) -> Uncertain[MagneticFluxDensity]: ...
    @overload
    def __rsub__(
        self: Uncertain[Magnetization], other: Magnetization
    ) -> Uncertain[Magnetization]: ...
    @overload
    def __rsub__(self: Uncertain[Mass], other: Mass) -> Uncertain[Mass]: ...
    @overload
    def __rsub__(
        self: Uncertain[MassFlowRate], other: MassFlowRate
    ) -> Uncertain[MassFlowRate]: ...
    @overload
    def __rsub__(self: Uncertain[Molality], other: Molality) -> Uncertain[Molality]: ...
    @overload
    def __rsub__(
        self: Uncertain[MolarCharge], other: MolarCharge
    ) -> Uncertain[MolarCharge]: ...
    @overload
    def __rsub__(
        self: Uncertain[MolarConcentration], other: MolarConcentration
    ) -> Uncertain[MolarConcentration]: ...
    @overload
    def __rsub__(
        self: Uncertain[MolarEnergy], other: MolarEnergy
    ) -> Uncertain[MolarEnergy]: ...
    @overload
    def __rsub__(
        self: Uncertain[MolarEntropy], other: MolarEntropy
    ) -> Uncertain[MolarEntropy]: ...
    @overload
    def __rsub__(
        self: Uncertain[MolarFlowRate], other: MolarFlowRate
    ) -> Uncertain[MolarFlowRate]: ...
    @overload
    def __rsub__(
        self: Uncertain[MolarHeatCapacity], other: MolarHeatCapacity
    ) -> Uncertain[MolarHeatCapacity]: ...
    @overload
    def __rsub__(
        self: Uncertain[MolarMass], other: MolarMass
    ) -> Uncertain[MolarMass]: ...
    @overload
    def __rsub__(
        self: Uncertain[MolarVolume], other: MolarVolume
    ) -> Uncertain[MolarVolume]: ...
    @overload
    def __rsub__(
        self: Uncertain[MomentOfInertia], other: MomentOfInertia
    ) -> Uncertain[MomentOfInertia]: ...
    @overload
    def __rsub__(self: Uncertain[Momentum], other: Momentum) -> Uncertain[Momentum]: ...
    @overload
    def __rsub__(
        self: Uncertain[Permeability], other: Permeability
    ) -> Uncertain[Permeability]: ...
    @overload
    def __rsub__(
        self: Uncertain[Permittivity], other: Permittivity
    ) -> Uncertain[Permittivity]: ...
    @overload
    def __rsub__(self: Uncertain[Power], other: Power) -> Uncertain[Power]: ...
    @overload
    def __rsub__(self: Uncertain[Pressure], other: Pressure) -> Uncertain[Pressure]: ...
    @overload
    def __rsub__(
        self: Uncertain[Proportion], other: Proportion
    ) -> Uncertain[Proportion]: ...
    @overload
    def __rsub__(
        self: Uncertain[Reactance], other: Reactance
    ) -> Uncertain[Reactance]: ...
    @overload
    def __rsub__(
        self: Uncertain[ReactivePower], other: ReactivePower
    ) -> Uncertain[ReactivePower]: ...
    @overload
    def __rsub__(
        self: Uncertain[ReciprocalTemperature], other: ReciprocalTemperature
    ) -> Uncertain[ReciprocalTemperature]: ...
    @overload
    def __rsub__(
        self: Uncertain[Resistance], other: Resistance
    ) -> Uncertain[Resistance]: ...
    @overload
    def __rsub__(
        self: Uncertain[ResistancePerLength], other: ResistancePerLength
    ) -> Uncertain[ResistancePerLength]: ...
    @overload
    def __rsub__(
        self: Uncertain[SampleRate], other: SampleRate
    ) -> Uncertain[SampleRate]: ...
    @overload
    def __rsub__(
        self: Uncertain[SamplingPeriod], other: SamplingPeriod
    ) -> Uncertain[SamplingPeriod]: ...
    @overload
    def __rsub__(self: Uncertain[Snap], other: Snap) -> Uncertain[Snap]: ...
    @overload
    def __rsub__(
        self: Uncertain[SolidAngle], other: SolidAngle
    ) -> Uncertain[SolidAngle]: ...
    @overload
    def __rsub__(
        self: Uncertain[SpecificActivity], other: SpecificActivity
    ) -> Uncertain[SpecificActivity]: ...
    @overload
    def __rsub__(
        self: Uncertain[SpecificCharge], other: SpecificCharge
    ) -> Uncertain[SpecificCharge]: ...
    @overload
    def __rsub__(
        self: Uncertain[SpecificCurrent], other: SpecificCurrent
    ) -> Uncertain[SpecificCurrent]: ...
    @overload
    def __rsub__(
        self: Uncertain[SpecificEnergy], other: SpecificEnergy
    ) -> Uncertain[SpecificEnergy]: ...
    @overload
    def __rsub__(
        self: Uncertain[SpecificEntropy], other: SpecificEntropy
    ) -> Uncertain[SpecificEntropy]: ...
    @overload
    def __rsub__(
        self: Uncertain[SpecificHeatCapacity], other: SpecificHeatCapacity
    ) -> Uncertain[SpecificHeatCapacity]: ...
    @overload
    def __rsub__(
        self: Uncertain[SpecificPower], other: SpecificPower
    ) -> Uncertain[SpecificPower]: ...
    @overload
    def __rsub__(self: Uncertain[Stress], other: Stress) -> Uncertain[Stress]: ...
    @overload
    def __rsub__(
        self: Uncertain[SurfaceActivity], other: SurfaceActivity
    ) -> Uncertain[SurfaceActivity]: ...
    @overload
    def __rsub__(
        self: Uncertain[SurfaceChargeDensity], other: SurfaceChargeDensity
    ) -> Uncertain[SurfaceChargeDensity]: ...
    @overload
    def __rsub__(
        self: Uncertain[SurfaceTension], other: SurfaceTension
    ) -> Uncertain[SurfaceTension]: ...
    @overload
    def __rsub__(
        self: Uncertain[TemperatureDelta], other: TemperatureDelta
    ) -> Uncertain[TemperatureDelta]: ...
    @overload
    def __rsub__(
        self: Uncertain[TemperatureGradient], other: TemperatureGradient
    ) -> Uncertain[TemperatureGradient]: ...
    @overload
    def __rsub__(
        self: Uncertain[ThermalConductivity], other: ThermalConductivity
    ) -> Uncertain[ThermalConductivity]: ...
    @overload
    def __rsub__(self: Uncertain[Time], other: Time) -> Uncertain[Time]: ...
    @overload
    def __rsub__(
        self: Uncertain[TimeCubed], other: TimeCubed
    ) -> Uncertain[TimeCubed]: ...
    @overload
    def __rsub__(
        self: Uncertain[TimeFourthPower], other: TimeFourthPower
    ) -> Uncertain[TimeFourthPower]: ...
    @overload
    def __rsub__(
        self: Uncertain[TimeSquared], other: TimeSquared
    ) -> Uncertain[TimeSquared]: ...
    @overload
    def __rsub__(self: Uncertain[Torque], other: Torque) -> Uncertain[Torque]: ...
    @overload
    def __rsub__(self: Uncertain[Velocity], other: Velocity) -> Uncertain[Velocity]: ...
    @overload
    def __rsub__(
        self: Uncertain[VelocitySquared], other: VelocitySquared
    ) -> Uncertain[VelocitySquared]: ...
    @overload
    def __rsub__(self: Uncertain[Voltage], other: Voltage) -> Uncertain[Voltage]: ...
    @overload
    def __rsub__(
        self: Uncertain[VoltageSquared], other: VoltageSquared
    ) -> Uncertain[VoltageSquared]: ...
    @overload
    def __rsub__(self: Uncertain[Volume], other: Volume) -> Uncertain[Volume]: ...
    @overload
    def __rsub__(
        self: Uncertain[VolumeChargeDensity], other: VolumeChargeDensity
    ) -> Uncertain[VolumeChargeDensity]: ...
    @overload
    def __rsub__(
        self: Uncertain[VolumetricFlowRate], other: VolumetricFlowRate
    ) -> Uncertain[VolumetricFlowRate]: ...
    @overload
    def __rsub__(
        self: Uncertain[LinearQuantity], other: LinearQuantity
    ) -> Uncertain[LinearQuantity]: ...
    # END GENERATED
    @overload
    def __rsub__(
        self: Uncertain[TemperatureDelta], other: Temperature
    ) -> Uncertain[Temperature]: ...
    @overload
    def __rsub__(
        self: Uncertain[Temperature], other: Temperature
    ) -> Uncertain[TemperatureDelta]: ...
    @overload
    def __rsub__(self: Uncertain[Time], other: Instant) -> Uncertain[Instant]: ...
    @overload
    def __rsub__(self: Uncertain[Instant], other: Instant) -> Uncertain[Time]: ...
    @overload
    def __rsub__(
        self: Uncertain[LogarithmicRatio], other: PowerLevel
    ) -> Uncertain[PowerLevel]: ...
    @overload
    def __rsub__(
        self: Uncertain[PowerLevel], other: PowerLevel
    ) -> Uncertain[LogarithmicRatio]: ...
    @overload
    def __rsub__(
        self: Uncertain[LogarithmicRatio], other: VoltageLevel
    ) -> Uncertain[VoltageLevel]: ...
    @overload
    def __rsub__(
        self: Uncertain[VoltageLevel], other: VoltageLevel
    ) -> Uncertain[LogarithmicRatio]: ...

    def __rsub__(self, other: object) -> Uncertain[Any]:
        """Subtract this uncertain value from an exact value."""
        if not isinstance(other, (Uncertain, ScalarQuantity, Numeric)):
            return NotImplemented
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
    def __neg__(self: Uncertain[LengthTemperature]) -> Uncertain[LengthTemperature]: ...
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
    def __neg__(
        self: Uncertain[ReciprocalTemperature],
    ) -> Uncertain[ReciprocalTemperature]: ...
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
    @overload
    def __neg__(self: Uncertain[LinearQuantity]) -> Uncertain[LinearQuantity]: ...

    # END GENERATED

    def __neg__(self) -> Uncertain[Any]:
        """Negate the value and keep its standard uncertainty."""
        nominal: Any = self._nominal
        return _construct(operator.neg(nominal), self._uncertainty)

    def __abs__(self: Uncertain[_A]) -> Uncertain[_A]:
        """Take the absolute value of the value and keep its standard uncertainty."""
        nominal: Any = self._nominal
        return cast("Uncertain[_A]", _construct(abs(nominal), self._uncertainty))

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
        self: Uncertain[LengthTemperature], other: Numeric
    ) -> Uncertain[LengthTemperature]: ...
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
        self: Uncertain[ReciprocalTemperature], other: Numeric
    ) -> Uncertain[ReciprocalTemperature]: ...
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
    @overload
    def __mul__(
        self: Uncertain[LinearQuantity], other: Numeric
    ) -> Uncertain[LinearQuantity]: ...
    @overload
    def __mul__(
        self: _UncertainLinear, other: _UncertainLinear | LinearQuantity
    ) -> Uncertain[LinearQuantity]: ...

    # END GENERATED

    def __mul__(self, other: object) -> Uncertain[Any]:
        """Multiply by a plain number, an exact quantity, or another `Uncertain`."""
        if isinstance(other, Numeric):
            nominal_any: Any = self._nominal
            nominal = _require_quantity(
                nominal_any * other, "multiply", self._nominal, other
            )
            factor = to_exact(other)
            return _construct(nominal, _scaled_uncertainty(self._uncertainty, factor))
        if isinstance(other, Uncertain):
            return _product(
                self._nominal,
                self._uncertainty,
                other._nominal,
                other._uncertainty,
            )
        if isinstance(other, ScalarQuantity):
            return _product(self._nominal, self._uncertainty, other, None)
        return NotImplemented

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
        self: Uncertain[LengthTemperature], other: Numeric
    ) -> Uncertain[LengthTemperature]: ...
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
        self: Uncertain[ReciprocalTemperature], other: Numeric
    ) -> Uncertain[ReciprocalTemperature]: ...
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
    @overload
    def __rmul__(
        self: Uncertain[LinearQuantity], other: Numeric
    ) -> Uncertain[LinearQuantity]: ...
    @overload
    def __rmul__(
        self: _UncertainLinear, other: LinearQuantity
    ) -> Uncertain[LinearQuantity]: ...

    # END GENERATED

    def __rmul__(self, other: object) -> Uncertain[Any]:
        """Multiply an exact number or quantity on the left by this `Uncertain`."""
        if isinstance(other, Numeric):
            nominal_any: Any = self._nominal
            nominal = _require_quantity(
                other * nominal_any, "multiply", other, self._nominal
            )
            factor = to_exact(other)
            return _construct(nominal, _scaled_uncertainty(self._uncertainty, factor))
        if isinstance(other, ScalarQuantity):
            return _product(other, None, self._nominal, self._uncertainty)
        return NotImplemented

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
        self: Uncertain[LengthTemperature], other: Numeric
    ) -> Uncertain[LengthTemperature]: ...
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
        self: Uncertain[ReciprocalTemperature], other: Numeric
    ) -> Uncertain[ReciprocalTemperature]: ...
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
    @overload
    def __truediv__(
        self: Uncertain[LogarithmicRatio],
        other: Uncertain[LogarithmicRatio] | LogarithmicRatio,
    ) -> Uncertain[Proportion]: ...
    @overload
    def __truediv__(
        self: Uncertain[LinearQuantity], other: Numeric
    ) -> Uncertain[LinearQuantity]: ...
    @overload
    def __truediv__(
        self: _UncertainLinear, other: _UncertainLinear | LinearQuantity
    ) -> Uncertain[LinearQuantity]: ...

    # END GENERATED

    def __truediv__(self, other: object) -> Uncertain[Any]:
        """Divide by a plain number, an exact quantity, or another `Uncertain`."""
        if isinstance(other, Numeric):
            nominal_any: Any = self._nominal
            nominal = _require_quantity(
                nominal_any / other, "divide", self._nominal, other
            )
            factor = to_exact(other)
            return _construct(
                nominal,
                _scaled_uncertainty(self._uncertainty, Fraction(1) / factor),
            )
        if isinstance(other, Uncertain):
            return _quotient(
                self._nominal,
                self._uncertainty,
                other._nominal,
                other._uncertainty,
            )
        if isinstance(other, ScalarQuantity):
            return _quotient(self._nominal, self._uncertainty, other, None)
        return NotImplemented

    # BEGIN GENERATED uncertainty __rtruediv__
    @overload
    def __rtruediv__(
        self: Uncertain[AmountOfSubstance], other: Numeric
    ) -> Uncertain[EntitiesPerAmount]: ...
    @overload
    def __rtruediv__(
        self: Uncertain[Conductance], other: Numeric
    ) -> Uncertain[Resistance]: ...
    @overload
    def __rtruediv__(
        self: Uncertain[ElectricalConductivity], other: Numeric
    ) -> Uncertain[ElectricalResistivity]: ...
    @overload
    def __rtruediv__(
        self: Uncertain[ElectricalResistivity], other: Numeric
    ) -> Uncertain[ElectricalConductivity]: ...
    @overload
    def __rtruediv__(
        self: Uncertain[EntitiesPerAmount], other: Numeric
    ) -> Uncertain[AmountOfSubstance]: ...
    @overload
    def __rtruediv__(self: Uncertain[Frequency], other: Numeric) -> Uncertain[Time]: ...
    @overload
    def __rtruediv__(
        self: Uncertain[Molality], other: Numeric
    ) -> Uncertain[MolarMass]: ...
    @overload
    def __rtruediv__(
        self: Uncertain[MolarConcentration], other: Numeric
    ) -> Uncertain[MolarVolume]: ...
    @overload
    def __rtruediv__(
        self: Uncertain[MolarMass], other: Numeric
    ) -> Uncertain[Molality]: ...
    @overload
    def __rtruediv__(
        self: Uncertain[MolarVolume], other: Numeric
    ) -> Uncertain[MolarConcentration]: ...
    @overload
    def __rtruediv__(
        self: Uncertain[ReciprocalTemperature], other: Numeric
    ) -> Uncertain[TemperatureDelta]: ...
    @overload
    def __rtruediv__(
        self: Uncertain[Resistance], other: Numeric
    ) -> Uncertain[Conductance]: ...
    @overload
    def __rtruediv__(
        self: Uncertain[SampleRate], other: Numeric
    ) -> Uncertain[SamplingPeriod]: ...
    @overload
    def __rtruediv__(
        self: Uncertain[SamplingPeriod], other: Numeric
    ) -> Uncertain[SampleRate]: ...
    @overload
    def __rtruediv__(
        self: Uncertain[TemperatureDelta], other: Numeric
    ) -> Uncertain[ReciprocalTemperature]: ...
    @overload
    def __rtruediv__(self: Uncertain[Time], other: Numeric) -> Uncertain[Frequency]: ...
    @overload
    def __rtruediv__(
        self: Uncertain[LogarithmicRatio], other: LogarithmicRatio
    ) -> Uncertain[Proportion]: ...
    @overload
    def __rtruediv__(
        self: _UncertainLinear, other: LinearQuantity
    ) -> Uncertain[LinearQuantity]: ...

    # END GENERATED

    def __rtruediv__(self, other: object) -> Uncertain[Any]:
        """Divide an exact number or quantity on the left by this `Uncertain`."""
        if isinstance(other, Numeric):
            return _quotient(other, None, self._nominal, self._uncertainty)
        if isinstance(other, ScalarQuantity):
            return _quotient(other, None, self._nominal, self._uncertainty)
        return NotImplemented

    # BEGIN GENERATED uncertainty __pow__
    @overload
    def __pow__(
        self: Uncertain[AbsorbedDose], exponent: Literal[1]
    ) -> Uncertain[AbsorbedDose]: ...
    @overload
    def __pow__(
        self: Uncertain[AbsorbedDoseRate], exponent: Literal[1]
    ) -> Uncertain[AbsorbedDoseRate]: ...
    @overload
    def __pow__(
        self: Uncertain[Acceleration], exponent: Literal[1]
    ) -> Uncertain[Acceleration]: ...
    @overload
    def __pow__(
        self: Uncertain[Activity], exponent: Literal[1]
    ) -> Uncertain[Activity]: ...
    @overload
    def __pow__(
        self: Uncertain[ActivityConcentration], exponent: Literal[1]
    ) -> Uncertain[ActivityConcentration]: ...
    @overload
    def __pow__(
        self: Uncertain[AmountOfSubstance], exponent: Literal[1]
    ) -> Uncertain[AmountOfSubstance]: ...
    @overload
    def __pow__(
        self: Uncertain[AmountOfSubstance], exponent: Literal[-1]
    ) -> Uncertain[EntitiesPerAmount]: ...
    @overload
    def __pow__(
        self: Uncertain[AngularAcceleration], exponent: Literal[1]
    ) -> Uncertain[AngularAcceleration]: ...
    @overload
    def __pow__(
        self: Uncertain[AngularDisplacement], exponent: Literal[1]
    ) -> Uncertain[AngularDisplacement]: ...
    @overload
    def __pow__(
        self: Uncertain[AngularJerk], exponent: Literal[1]
    ) -> Uncertain[AngularJerk]: ...
    @overload
    def __pow__(
        self: Uncertain[AngularMomentum], exponent: Literal[1]
    ) -> Uncertain[AngularMomentum]: ...
    @overload
    def __pow__(
        self: Uncertain[AngularVelocity], exponent: Literal[1]
    ) -> Uncertain[AngularVelocity]: ...
    @overload
    def __pow__(
        self: Uncertain[AngularVelocity], exponent: Literal[2]
    ) -> Uncertain[AngularVelocitySquared]: ...
    @overload
    def __pow__(
        self: Uncertain[AngularVelocitySquared], exponent: Literal[1]
    ) -> Uncertain[AngularVelocitySquared]: ...
    @overload
    def __pow__(
        self: Uncertain[ApparentPower], exponent: Literal[1]
    ) -> Uncertain[ApparentPower]: ...
    @overload
    def __pow__(self: Uncertain[Area], exponent: Literal[1]) -> Uncertain[Area]: ...
    @overload
    def __pow__(
        self: Uncertain[BaudRate], exponent: Literal[1]
    ) -> Uncertain[BaudRate]: ...
    @overload
    def __pow__(
        self: Uncertain[Capacitance], exponent: Literal[1]
    ) -> Uncertain[Capacitance]: ...
    @overload
    def __pow__(
        self: Uncertain[CatalyticActivity], exponent: Literal[1]
    ) -> Uncertain[CatalyticActivity]: ...
    @overload
    def __pow__(self: Uncertain[Charge], exponent: Literal[1]) -> Uncertain[Charge]: ...
    @overload
    def __pow__(
        self: Uncertain[Conductance], exponent: Literal[1]
    ) -> Uncertain[Conductance]: ...
    @overload
    def __pow__(
        self: Uncertain[Conductance], exponent: Literal[-1]
    ) -> Uncertain[Resistance]: ...
    @overload
    def __pow__(
        self: Uncertain[Current], exponent: Literal[1]
    ) -> Uncertain[Current]: ...
    @overload
    def __pow__(
        self: Uncertain[Current], exponent: Literal[2]
    ) -> Uncertain[CurrentSquared]: ...
    @overload
    def __pow__(
        self: Uncertain[CurrentDensity], exponent: Literal[1]
    ) -> Uncertain[CurrentDensity]: ...
    @overload
    def __pow__(
        self: Uncertain[CurrentSquared], exponent: Literal[1]
    ) -> Uncertain[CurrentSquared]: ...
    @overload
    def __pow__(self: Uncertain[Data], exponent: Literal[1]) -> Uncertain[Data]: ...
    @overload
    def __pow__(
        self: Uncertain[DataRate], exponent: Literal[1]
    ) -> Uncertain[DataRate]: ...
    @overload
    def __pow__(
        self: Uncertain[Density], exponent: Literal[1]
    ) -> Uncertain[Density]: ...
    @overload
    def __pow__(
        self: Uncertain[DynamicViscosity], exponent: Literal[1]
    ) -> Uncertain[DynamicViscosity]: ...
    @overload
    def __pow__(
        self: Uncertain[ElectricFieldStrength], exponent: Literal[1]
    ) -> Uncertain[ElectricFieldStrength]: ...
    @overload
    def __pow__(
        self: Uncertain[ElectricFieldStrength], exponent: Literal[2]
    ) -> Uncertain[ElectricFieldStrengthSquared]: ...
    @overload
    def __pow__(
        self: Uncertain[ElectricFieldStrengthSquared], exponent: Literal[1]
    ) -> Uncertain[ElectricFieldStrengthSquared]: ...
    @overload
    def __pow__(
        self: Uncertain[ElectricFluxDensity], exponent: Literal[1]
    ) -> Uncertain[ElectricFluxDensity]: ...
    @overload
    def __pow__(
        self: Uncertain[ElectricalConductivity], exponent: Literal[1]
    ) -> Uncertain[ElectricalConductivity]: ...
    @overload
    def __pow__(
        self: Uncertain[ElectricalConductivity], exponent: Literal[-1]
    ) -> Uncertain[ElectricalResistivity]: ...
    @overload
    def __pow__(
        self: Uncertain[ElectricalResistivity], exponent: Literal[1]
    ) -> Uncertain[ElectricalResistivity]: ...
    @overload
    def __pow__(
        self: Uncertain[ElectricalResistivity], exponent: Literal[-1]
    ) -> Uncertain[ElectricalConductivity]: ...
    @overload
    def __pow__(self: Uncertain[Energy], exponent: Literal[1]) -> Uncertain[Energy]: ...
    @overload
    def __pow__(
        self: Uncertain[EnergyDensity], exponent: Literal[1]
    ) -> Uncertain[EnergyDensity]: ...
    @overload
    def __pow__(
        self: Uncertain[EntitiesPerAmount], exponent: Literal[1]
    ) -> Uncertain[EntitiesPerAmount]: ...
    @overload
    def __pow__(
        self: Uncertain[EntitiesPerAmount], exponent: Literal[-1]
    ) -> Uncertain[AmountOfSubstance]: ...
    @overload
    def __pow__(
        self: Uncertain[Entropy], exponent: Literal[1]
    ) -> Uncertain[Entropy]: ...
    @overload
    def __pow__(
        self: Uncertain[EquivalentDose], exponent: Literal[1]
    ) -> Uncertain[EquivalentDose]: ...
    @overload
    def __pow__(
        self: Uncertain[EquivalentDoseRate], exponent: Literal[1]
    ) -> Uncertain[EquivalentDoseRate]: ...
    @overload
    def __pow__(
        self: Uncertain[Exposure], exponent: Literal[1]
    ) -> Uncertain[Exposure]: ...
    @overload
    def __pow__(
        self: Uncertain[ExposureRate], exponent: Literal[1]
    ) -> Uncertain[ExposureRate]: ...
    @overload
    def __pow__(
        self: Uncertain[FirstMomentOfMass], exponent: Literal[1]
    ) -> Uncertain[FirstMomentOfMass]: ...
    @overload
    def __pow__(
        self: Uncertain[Fluence], exponent: Literal[1]
    ) -> Uncertain[Fluence]: ...
    @overload
    def __pow__(self: Uncertain[Force], exponent: Literal[1]) -> Uncertain[Force]: ...
    @overload
    def __pow__(
        self: Uncertain[Frequency], exponent: Literal[1]
    ) -> Uncertain[Frequency]: ...
    @overload
    def __pow__(
        self: Uncertain[Frequency], exponent: Literal[-1]
    ) -> Uncertain[Time]: ...
    @overload
    def __pow__(
        self: Uncertain[HeatCapacity], exponent: Literal[1]
    ) -> Uncertain[HeatCapacity]: ...
    @overload
    def __pow__(
        self: Uncertain[HeatFlux], exponent: Literal[1]
    ) -> Uncertain[HeatFlux]: ...
    @overload
    def __pow__(
        self: Uncertain[HeatingRate], exponent: Literal[1]
    ) -> Uncertain[HeatingRate]: ...
    @overload
    def __pow__(
        self: Uncertain[Illuminance], exponent: Literal[1]
    ) -> Uncertain[Illuminance]: ...
    @overload
    def __pow__(
        self: Uncertain[Impedance], exponent: Literal[1]
    ) -> Uncertain[Impedance]: ...
    @overload
    def __pow__(
        self: Uncertain[Impulse], exponent: Literal[1]
    ) -> Uncertain[Impulse]: ...
    @overload
    def __pow__(
        self: Uncertain[Inductance], exponent: Literal[1]
    ) -> Uncertain[Inductance]: ...
    @overload
    def __pow__(self: Uncertain[Jerk], exponent: Literal[1]) -> Uncertain[Jerk]: ...
    @overload
    def __pow__(
        self: Uncertain[KinematicViscosity], exponent: Literal[1]
    ) -> Uncertain[KinematicViscosity]: ...
    @overload
    def __pow__(self: Uncertain[Length], exponent: Literal[1]) -> Uncertain[Length]: ...
    @overload
    def __pow__(self: Uncertain[Length], exponent: Literal[2]) -> Uncertain[Area]: ...
    @overload
    def __pow__(self: Uncertain[Length], exponent: Literal[3]) -> Uncertain[Volume]: ...
    @overload
    def __pow__(
        self: Uncertain[LengthTemperature], exponent: Literal[1]
    ) -> Uncertain[LengthTemperature]: ...
    @overload
    def __pow__(
        self: Uncertain[LinearChargeDensity], exponent: Literal[1]
    ) -> Uncertain[LinearChargeDensity]: ...
    @overload
    def __pow__(
        self: Uncertain[Luminance], exponent: Literal[1]
    ) -> Uncertain[Luminance]: ...
    @overload
    def __pow__(
        self: Uncertain[LuminousEfficacy], exponent: Literal[1]
    ) -> Uncertain[LuminousEfficacy]: ...
    @overload
    def __pow__(
        self: Uncertain[LuminousEnergy], exponent: Literal[1]
    ) -> Uncertain[LuminousEnergy]: ...
    @overload
    def __pow__(
        self: Uncertain[LuminousExposure], exponent: Literal[1]
    ) -> Uncertain[LuminousExposure]: ...
    @overload
    def __pow__(
        self: Uncertain[LuminousFlux], exponent: Literal[1]
    ) -> Uncertain[LuminousFlux]: ...
    @overload
    def __pow__(
        self: Uncertain[LuminousIntensity], exponent: Literal[1]
    ) -> Uncertain[LuminousIntensity]: ...
    @overload
    def __pow__(
        self: Uncertain[MagneticFieldStrength], exponent: Literal[1]
    ) -> Uncertain[MagneticFieldStrength]: ...
    @overload
    def __pow__(
        self: Uncertain[MagneticFlux], exponent: Literal[1]
    ) -> Uncertain[MagneticFlux]: ...
    @overload
    def __pow__(
        self: Uncertain[MagneticFluxDensity], exponent: Literal[1]
    ) -> Uncertain[MagneticFluxDensity]: ...
    @overload
    def __pow__(
        self: Uncertain[Magnetization], exponent: Literal[1]
    ) -> Uncertain[Magnetization]: ...
    @overload
    def __pow__(self: Uncertain[Mass], exponent: Literal[1]) -> Uncertain[Mass]: ...
    @overload
    def __pow__(
        self: Uncertain[MassFlowRate], exponent: Literal[1]
    ) -> Uncertain[MassFlowRate]: ...
    @overload
    def __pow__(
        self: Uncertain[Molality], exponent: Literal[1]
    ) -> Uncertain[Molality]: ...
    @overload
    def __pow__(
        self: Uncertain[Molality], exponent: Literal[-1]
    ) -> Uncertain[MolarMass]: ...
    @overload
    def __pow__(
        self: Uncertain[MolarCharge], exponent: Literal[1]
    ) -> Uncertain[MolarCharge]: ...
    @overload
    def __pow__(
        self: Uncertain[MolarConcentration], exponent: Literal[1]
    ) -> Uncertain[MolarConcentration]: ...
    @overload
    def __pow__(
        self: Uncertain[MolarConcentration], exponent: Literal[-1]
    ) -> Uncertain[MolarVolume]: ...
    @overload
    def __pow__(
        self: Uncertain[MolarEnergy], exponent: Literal[1]
    ) -> Uncertain[MolarEnergy]: ...
    @overload
    def __pow__(
        self: Uncertain[MolarEntropy], exponent: Literal[1]
    ) -> Uncertain[MolarEntropy]: ...
    @overload
    def __pow__(
        self: Uncertain[MolarFlowRate], exponent: Literal[1]
    ) -> Uncertain[MolarFlowRate]: ...
    @overload
    def __pow__(
        self: Uncertain[MolarHeatCapacity], exponent: Literal[1]
    ) -> Uncertain[MolarHeatCapacity]: ...
    @overload
    def __pow__(
        self: Uncertain[MolarMass], exponent: Literal[1]
    ) -> Uncertain[MolarMass]: ...
    @overload
    def __pow__(
        self: Uncertain[MolarMass], exponent: Literal[-1]
    ) -> Uncertain[Molality]: ...
    @overload
    def __pow__(
        self: Uncertain[MolarVolume], exponent: Literal[1]
    ) -> Uncertain[MolarVolume]: ...
    @overload
    def __pow__(
        self: Uncertain[MolarVolume], exponent: Literal[-1]
    ) -> Uncertain[MolarConcentration]: ...
    @overload
    def __pow__(
        self: Uncertain[MomentOfInertia], exponent: Literal[1]
    ) -> Uncertain[MomentOfInertia]: ...
    @overload
    def __pow__(
        self: Uncertain[Momentum], exponent: Literal[1]
    ) -> Uncertain[Momentum]: ...
    @overload
    def __pow__(
        self: Uncertain[Permeability], exponent: Literal[1]
    ) -> Uncertain[Permeability]: ...
    @overload
    def __pow__(
        self: Uncertain[Permittivity], exponent: Literal[1]
    ) -> Uncertain[Permittivity]: ...
    @overload
    def __pow__(self: Uncertain[Power], exponent: Literal[1]) -> Uncertain[Power]: ...
    @overload
    def __pow__(
        self: Uncertain[Pressure], exponent: Literal[1]
    ) -> Uncertain[Pressure]: ...
    @overload
    def __pow__(
        self: Uncertain[Proportion], exponent: int
    ) -> Uncertain[Proportion]: ...
    @overload
    def __pow__(
        self: Uncertain[Reactance], exponent: Literal[1]
    ) -> Uncertain[Reactance]: ...
    @overload
    def __pow__(
        self: Uncertain[ReactivePower], exponent: Literal[1]
    ) -> Uncertain[ReactivePower]: ...
    @overload
    def __pow__(
        self: Uncertain[ReciprocalTemperature], exponent: Literal[1]
    ) -> Uncertain[ReciprocalTemperature]: ...
    @overload
    def __pow__(
        self: Uncertain[ReciprocalTemperature], exponent: Literal[-1]
    ) -> Uncertain[TemperatureDelta]: ...
    @overload
    def __pow__(
        self: Uncertain[Resistance], exponent: Literal[1]
    ) -> Uncertain[Resistance]: ...
    @overload
    def __pow__(
        self: Uncertain[Resistance], exponent: Literal[-1]
    ) -> Uncertain[Conductance]: ...
    @overload
    def __pow__(
        self: Uncertain[ResistancePerLength], exponent: Literal[1]
    ) -> Uncertain[ResistancePerLength]: ...
    @overload
    def __pow__(
        self: Uncertain[SampleRate], exponent: Literal[1]
    ) -> Uncertain[SampleRate]: ...
    @overload
    def __pow__(
        self: Uncertain[SampleRate], exponent: Literal[-1]
    ) -> Uncertain[SamplingPeriod]: ...
    @overload
    def __pow__(
        self: Uncertain[SamplingPeriod], exponent: Literal[1]
    ) -> Uncertain[SamplingPeriod]: ...
    @overload
    def __pow__(
        self: Uncertain[SamplingPeriod], exponent: Literal[-1]
    ) -> Uncertain[SampleRate]: ...
    @overload
    def __pow__(self: Uncertain[Snap], exponent: Literal[1]) -> Uncertain[Snap]: ...
    @overload
    def __pow__(
        self: Uncertain[SolidAngle], exponent: Literal[1]
    ) -> Uncertain[SolidAngle]: ...
    @overload
    def __pow__(
        self: Uncertain[SpecificActivity], exponent: Literal[1]
    ) -> Uncertain[SpecificActivity]: ...
    @overload
    def __pow__(
        self: Uncertain[SpecificCharge], exponent: Literal[1]
    ) -> Uncertain[SpecificCharge]: ...
    @overload
    def __pow__(
        self: Uncertain[SpecificCurrent], exponent: Literal[1]
    ) -> Uncertain[SpecificCurrent]: ...
    @overload
    def __pow__(
        self: Uncertain[SpecificEnergy], exponent: Literal[1]
    ) -> Uncertain[SpecificEnergy]: ...
    @overload
    def __pow__(
        self: Uncertain[SpecificEntropy], exponent: Literal[1]
    ) -> Uncertain[SpecificEntropy]: ...
    @overload
    def __pow__(
        self: Uncertain[SpecificHeatCapacity], exponent: Literal[1]
    ) -> Uncertain[SpecificHeatCapacity]: ...
    @overload
    def __pow__(
        self: Uncertain[SpecificPower], exponent: Literal[1]
    ) -> Uncertain[SpecificPower]: ...
    @overload
    def __pow__(self: Uncertain[Stress], exponent: Literal[1]) -> Uncertain[Stress]: ...
    @overload
    def __pow__(
        self: Uncertain[SurfaceActivity], exponent: Literal[1]
    ) -> Uncertain[SurfaceActivity]: ...
    @overload
    def __pow__(
        self: Uncertain[SurfaceChargeDensity], exponent: Literal[1]
    ) -> Uncertain[SurfaceChargeDensity]: ...
    @overload
    def __pow__(
        self: Uncertain[SurfaceTension], exponent: Literal[1]
    ) -> Uncertain[SurfaceTension]: ...
    @overload
    def __pow__(
        self: Uncertain[TemperatureDelta], exponent: Literal[1]
    ) -> Uncertain[TemperatureDelta]: ...
    @overload
    def __pow__(
        self: Uncertain[TemperatureDelta], exponent: Literal[-1]
    ) -> Uncertain[ReciprocalTemperature]: ...
    @overload
    def __pow__(
        self: Uncertain[TemperatureGradient], exponent: Literal[1]
    ) -> Uncertain[TemperatureGradient]: ...
    @overload
    def __pow__(
        self: Uncertain[ThermalConductivity], exponent: Literal[1]
    ) -> Uncertain[ThermalConductivity]: ...
    @overload
    def __pow__(self: Uncertain[Time], exponent: Literal[1]) -> Uncertain[Time]: ...
    @overload
    def __pow__(
        self: Uncertain[Time], exponent: Literal[-1]
    ) -> Uncertain[Frequency]: ...
    @overload
    def __pow__(
        self: Uncertain[Time], exponent: Literal[2]
    ) -> Uncertain[TimeSquared]: ...
    @overload
    def __pow__(
        self: Uncertain[Time], exponent: Literal[3]
    ) -> Uncertain[TimeCubed]: ...
    @overload
    def __pow__(
        self: Uncertain[Time], exponent: Literal[4]
    ) -> Uncertain[TimeFourthPower]: ...
    @overload
    def __pow__(
        self: Uncertain[TimeCubed], exponent: Literal[1]
    ) -> Uncertain[TimeCubed]: ...
    @overload
    def __pow__(
        self: Uncertain[TimeFourthPower], exponent: Literal[1]
    ) -> Uncertain[TimeFourthPower]: ...
    @overload
    def __pow__(
        self: Uncertain[TimeSquared], exponent: Literal[1]
    ) -> Uncertain[TimeSquared]: ...
    @overload
    def __pow__(
        self: Uncertain[TimeSquared], exponent: Literal[2]
    ) -> Uncertain[TimeFourthPower]: ...
    @overload
    def __pow__(self: Uncertain[Torque], exponent: Literal[1]) -> Uncertain[Torque]: ...
    @overload
    def __pow__(
        self: Uncertain[Velocity], exponent: Literal[1]
    ) -> Uncertain[Velocity]: ...
    @overload
    def __pow__(
        self: Uncertain[Velocity], exponent: Literal[2]
    ) -> Uncertain[VelocitySquared]: ...
    @overload
    def __pow__(
        self: Uncertain[VelocitySquared], exponent: Literal[1]
    ) -> Uncertain[VelocitySquared]: ...
    @overload
    def __pow__(
        self: Uncertain[Voltage], exponent: Literal[1]
    ) -> Uncertain[Voltage]: ...
    @overload
    def __pow__(
        self: Uncertain[Voltage], exponent: Literal[2]
    ) -> Uncertain[VoltageSquared]: ...
    @overload
    def __pow__(
        self: Uncertain[VoltageSquared], exponent: Literal[1]
    ) -> Uncertain[VoltageSquared]: ...
    @overload
    def __pow__(self: Uncertain[Volume], exponent: Literal[1]) -> Uncertain[Volume]: ...
    @overload
    def __pow__(
        self: Uncertain[VolumeChargeDensity], exponent: Literal[1]
    ) -> Uncertain[VolumeChargeDensity]: ...
    @overload
    def __pow__(
        self: Uncertain[VolumetricFlowRate], exponent: Literal[1]
    ) -> Uncertain[VolumetricFlowRate]: ...
    @overload
    def __pow__(
        self: _UncertainLinear, exponent: Literal[0]
    ) -> Uncertain[Proportion]: ...
    @overload
    def __pow__(
        self: Uncertain[LinearQuantity], exponent: Literal[1]
    ) -> Uncertain[LinearQuantity]: ...

    # END GENERATED

    def __pow__(self, exponent: int) -> Uncertain[Any]:
        """Raise the value to an integer power and propagate its uncertainty."""
        if isinstance(exponent, bool) or not isinstance(exponent, int):
            return NotImplemented
        nominal_any: Any = self._nominal
        nominal = _require_quantity(
            nominal_any**exponent, "raise to a power", self._nominal, exponent
        )
        if exponent == 1:
            return self
        zero = cast(
            "ScalarQuantity[Any]",
            _as_propagation_quantity(nominal)._uncertainty_with_magnitude(Fraction(0)),
        )
        if (
            exponent == 0
            or _as_propagation_quantity(self._nominal)._canonical_magnitude() == 0
        ):
            return _construct(nominal, zero)
        ua: Any = self._uncertainty
        result_any: Any = nominal
        uncertainty = _require_quantity(
            abs(exponent) * (abs(result_any) * (ua / abs(nominal_any))),
            "raise to a power",
            self._nominal,
            exponent,
        )
        return _construct(nominal, uncertainty)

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

    def auto_scale(self) -> Uncertain[_Q]:
        """Return an equal `Uncertain` in the unit of its ladder that suits its size.

        When `.nominal` is non-zero, the unit is chosen from `.nominal.auto_scale()`;
        when `.nominal` is zero and `.uncertainty` is non-zero, the unit is chosen
        from `.uncertainty` on `.nominal`'s ladder; when the display unit stands on no
        ladder, `self` is returned unchanged.

        Examples
        --------
        >>> from kuchka import Ampere
        >>> from kuchka import Microampere
        >>> from kuchka.uncertainty import plus_minus
        >>> plus_minus(Ampere(0.000045), Microampere(0.5)).auto_scale()
        45.00 ± 0.50 µA
        >>> plus_minus(Ampere(0), Microampere(2)).auto_scale()
        0.0 ± 2.0 µA

        """
        nominal: Any = self._nominal
        if nominal.unit not in type(nominal)._ladder_of:  # noqa: SLF001 -- same package
            return self
        if _as_propagation_quantity(self._nominal)._canonical_magnitude() != 0:  # noqa: SLF001
            chosen = nominal.auto_scale().unit
        elif _as_propagation_quantity(self._uncertainty)._canonical_magnitude() != 0:  # noqa: SLF001
            uncertainty: Any = self._uncertainty
            chosen = uncertainty.to(nominal.unit).auto_scale().unit
        else:
            chosen = nominal.unit
        return cast("Uncertain[_Q]", _convert_to(self, chosen))

    def format_parts(self, spec: str = "") -> tuple[str, str]:
        """Return the formatted `'nominal ± uncertainty'` and the unit symbol apart.

        `spec` is the format specification of `__format__`, and `" ".join` of the two
        strings equals `format(self, spec)`.

        Examples
        --------
        >>> from kuchka import Millivolt
        >>> from kuchka import Volt
        >>> from kuchka.uncertainty import plus_minus
        >>> plus_minus(Volt(5), Millivolt(10)).format_parts()
        ('5.000 ± 0.010', 'V')
        >>> plus_minus(Volt(5), Millivolt(10)).format_parts(".1g")
        ('5.00 ± 0.01', 'V')

        """
        if not isinstance(spec, str):
            msg = f"format_parts() argument 1 must be str, not {type(spec).__name__}"
            raise TypeError(msg)
        unit = cast("_ScaledDisplayUnit", self._nominal.unit)
        nominal_value = self._nominal.value_in(self._nominal.unit)
        uncertainty_value = (
            _as_propagation_quantity(self._uncertainty)._canonical_magnitude()  # noqa: SLF001
            / unit.scale
        )
        return render_uncertain(nominal_value, uncertainty_value, spec), unit.symbol

    @override
    def __repr__(self) -> str:
        return " ".join(self.format_parts())

    @override
    def __format__(self, format_spec: str) -> str:
        """Format the pair in the nominal's display unit per the GUM.

        Empty `format_spec` (`f"{reading}"`, `str(reading)`) matches `repr()`, showing
        two significant digits of the uncertainty and rounding the nominal to the same
        decimal place.
        `f"{reading:.Ng}"` chooses `N` significant digits of the uncertainty, and
        `f"{reading:.Nf}"` chooses `N` decimal places for both.
        """
        return " ".join(self.format_parts(format_spec))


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
    0.5000 ± 0.0020 A

    """
    return Uncertain(nominal, uncertainty)


__all__ = ["Uncertain", "plus_minus"]
