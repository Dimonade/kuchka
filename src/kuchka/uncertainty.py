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
from typing import ClassVar
from typing import Generic
from typing import Never
from typing import NoReturn
from typing import Protocol
from typing import Self
from typing import TypeVar
from typing import cast
from typing import final
from typing import overload

from kuchka._uncertain_operators import _UncertainOperators
from kuchka.errors import InvalidMeasurementError
from kuchka.internal.display import render_uncertain
from kuchka.internal.roots import square_root
from kuchka.internal.typing import override
from kuchka.numeric import Numeric
from kuchka.numeric import to_exact
from kuchka.quantities.base import ScalarQuantity

if TYPE_CHECKING:
    from collections.abc import Callable
    from collections.abc import Mapping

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
class Uncertain(_UncertainOperators[_Q], Generic[_Q]):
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

    def _add(self, other: object) -> Any:  # noqa: ANN401 -- may be NotImplemented
        """Add values and combine independent uncertainties in quadrature."""
        if not isinstance(other, (Uncertain, ScalarQuantity, Numeric)):
            return NotImplemented
        return _binary(operator.add, self, other)

    def _radd(self, other: object) -> Any:  # noqa: ANN401 -- may be NotImplemented
        """Add an exact value on the left to this uncertain value."""
        if not isinstance(other, (Uncertain, ScalarQuantity, Numeric)):
            return NotImplemented
        return _binary(operator.add, other, self)

    def _sub(self, other: object) -> Any:  # noqa: ANN401 -- may be NotImplemented
        """Subtract values and combine independent uncertainties in quadrature."""
        if not isinstance(other, (Uncertain, ScalarQuantity, Numeric)):
            return NotImplemented
        return _binary(operator.sub, self, other)

    def _rsub(self, other: object) -> Any:  # noqa: ANN401 -- may be NotImplemented
        """Subtract this uncertain value from an exact value."""
        if not isinstance(other, (Uncertain, ScalarQuantity, Numeric)):
            return NotImplemented
        return _binary(operator.sub, other, self)

    def _neg(self, _: None) -> Uncertain[Any]:
        """Negate the value and keep its standard uncertainty."""
        nominal: Any = self._nominal
        return _construct(operator.neg(nominal), self._uncertainty)

    def __abs__(self: Uncertain[_A]) -> Uncertain[_A]:
        """Take the absolute value of the value and keep its standard uncertainty."""
        nominal: Any = self._nominal
        return cast("Uncertain[_A]", _construct(abs(nominal), self._uncertainty))

    def _mul(self, other: object) -> Any:  # noqa: ANN401 -- may be NotImplemented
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
                other._nominal,  # noqa: SLF001 -- same class
                other._uncertainty,  # noqa: SLF001 -- same class
            )
        if isinstance(other, ScalarQuantity):
            return _product(self._nominal, self._uncertainty, other, None)
        return NotImplemented

    def _rmul(self, other: object) -> Any:  # noqa: ANN401 -- may be NotImplemented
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

    def _truediv(self, other: object) -> Any:  # noqa: ANN401 -- may be NotImplemented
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
                other._nominal,  # noqa: SLF001 -- same class
                other._uncertainty,  # noqa: SLF001 -- same class
            )
        if isinstance(other, ScalarQuantity):
            return _quotient(self._nominal, self._uncertainty, other, None)
        return NotImplemented

    def _rtruediv(self, other: object) -> Any:  # noqa: ANN401 -- may be NotImplemented
        """Divide an exact number or quantity on the left by this `Uncertain`."""
        if isinstance(other, Numeric):
            return _quotient(other, None, self._nominal, self._uncertainty)
        if isinstance(other, ScalarQuantity):
            return _quotient(other, None, self._nominal, self._uncertainty)
        return NotImplemented

    def _pow(self, exponent: int) -> Any:  # noqa: ANN401 -- may be NotImplemented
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
            _as_propagation_quantity(nominal)._uncertainty_with_magnitude(Fraction(0)),  # noqa: SLF001
        )
        if (
            exponent == 0
            or _as_propagation_quantity(self._nominal)._canonical_magnitude() == 0  # noqa: SLF001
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

    _IMPLEMENTATIONS: ClassVar[Mapping[str, Callable[..., Any]]] = {
        "__add__": _add,
        "__radd__": _radd,
        "__sub__": _sub,
        "__rsub__": _rsub,
        "__neg__": _neg,
        "__mul__": _mul,
        "__rmul__": _rmul,
        "__truediv__": _truediv,
        "__rtruediv__": _rtruediv,
        "__pow__": _pow,
    }

    @override
    def _operate(self, method: str, other: object) -> Any:  # noqa: ANN401 -- the mixin types each operator
        """Return what the operator `method` of the mixin gives with `other`."""
        return self._IMPLEMENTATIONS[method](self, other)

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
