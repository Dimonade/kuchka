"""`Uncertain[Q]`, one measured quantity and its standard uncertainty."""

from __future__ import annotations

import operator
from fractions import Fraction
from typing import TYPE_CHECKING
from typing import Generic
from typing import Protocol
from typing import cast
from typing import final
from typing import overload

from kuchka._uncertain_operators import _UncertainOperators
from kuchka.errors import InvalidMeasurementError
from kuchka.internal.display import render_uncertain
from kuchka.internal.numpy_boundary import ElementwiseContainer
from kuchka.internal.numpy_boundary import array_ufunc
from kuchka.internal.typing import override
from kuchka.numeric import Numeric
from kuchka.numeric import to_exact
from kuchka.quantities.base import ScalarQuantity
from kuchka.uncertainty._descriptors import _convert_to
from kuchka.uncertainty._descriptors import _ConvertTo
from kuchka.uncertainty._descriptors import _float_in
from kuchka.uncertainty._descriptors import _InUnit
from kuchka.uncertainty._descriptors import _IsClose
from kuchka.uncertainty._descriptors import _UncertaintyOf
from kuchka.uncertainty._descriptors import _UnitOf
from kuchka.uncertainty._descriptors import _value_in
from kuchka.uncertainty._propagation import _as_propagation_quantity
from kuchka.uncertainty._propagation import _product
from kuchka.uncertainty._propagation import _quadrature
from kuchka.uncertainty._propagation import _quotient
from kuchka.uncertainty._propagation import _require_quantity
from kuchka.uncertainty._propagation import _scaled_uncertainty
from kuchka.uncertainty._types import _Q

if TYPE_CHECKING:
    from collections.abc import Callable
    from collections.abc import Mapping
    from typing import Any
    from typing import ClassVar
    from typing import NoReturn

    from kuchka.quantities.base.linear import _LinearT
    from kuchka.quantities.electromagnetics.voltage_level import VoltageLevel
    from kuchka.quantities.logarithmic import LogarithmicRatio
    from kuchka.quantities.mechanics.power_level import PowerLevel
    from kuchka.quantities.temporal import Instant
    from kuchka.quantities.temporal import Time
    from kuchka.quantities.thermal import Temperature
    from kuchka.quantities.thermal import TemperatureDelta
    from kuchka.uncertainty._types import _A
    from kuchka.uncertainty._types import _S
    from kuchka.uncertainty._vectors import UncertainVector2
    from kuchka.uncertainty._vectors import UncertainVector3
    from kuchka.vectors import Vector2
    from kuchka.vectors import Vector3


class _ScaledDisplayUnit(Protocol):
    """A display unit with its symbol and canonical step size."""

    @property
    def symbol(self) -> str: ...
    @property
    def scale(self) -> Fraction: ...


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


def _construct(
    nominal: ScalarQuantity[Any], uncertainty: ScalarQuantity[Any]
) -> Uncertain[Any]:
    """Construct after propagation without exposing broad constructor overloads."""
    constructor = cast("Any", Uncertain)
    return cast("Uncertain[Any]", constructor(nominal, uncertainty))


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


@final
class _NoValue:
    """A type with no instances in use, for an overload that no call matches."""


@final
class Uncertain(ElementwiseContainer, _UncertainOperators[_Q], Generic[_Q]):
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

    value_in = _InUnit[tuple[Fraction, Fraction]](_value_in)
    """Return `(value, uncertainty)` in a unit, exact.

    The uncertainty is a difference, so it is scaled to the unit and never offset:
    1 degree Celsius of uncertainty is 1.8 in degrees Fahrenheit.
    """

    float_in = _InUnit[tuple[float, float]](_float_in)
    """Return `(value, uncertainty)` in a unit as `float`, for a plot or an SDK.

    `plt.errorbar(x, *reading.float_in(MILLIVOLT))` takes the pair as it is.
    """

    is_close = _IsClose()
    """Return whether the value and the uncertainty are both within `tolerance`.

    This compares two records, such as a result and the one a test expects. Whether two
    measurements agree with each other is a question about their bounds.
    """

    if not TYPE_CHECKING:
        # Declared at run time only, so that a type checker refuses an ordering.
        __array_ufunc__ = array_ufunc

        def __lt__(self, _other: object) -> NoReturn:
            """Raise: a value with an uncertainty has no order."""
            _refuse_ordering()

        __le__ = __gt__ = __ge__ = __lt__

    # NOTE: see `_UncertaintyOf` for why the point types are written out, and why the
    # constructor is `__new__`: a checker solves `_S` from the arguments of a `__new__`
    # and keeps it a constraint, where for an `__init__` it can read the class again.
    # First on purpose, and matched by no call: an older mypy reads `Uncertain[Q]` as a
    # value, as `wire.load` is given it, by what the first overload returns.
    @overload
    def __new__(cls, nominal: _NoValue, uncertainty: _NoValue) -> Uncertain[_Q]: ...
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
        cls,
        nominal: Any,
        uncertainty: Any,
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
            return _construct(
                *_product(
                    self._nominal,
                    self._uncertainty,
                    other._nominal,  # noqa: SLF001 -- same class
                    other._uncertainty,  # noqa: SLF001 -- same class
                )
            )
        if isinstance(other, ScalarQuantity):
            return _construct(*_product(self._nominal, self._uncertainty, other, None))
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
            return _construct(
                *_quotient(
                    self._nominal,
                    self._uncertainty,
                    other._nominal,  # noqa: SLF001 -- same class
                    other._uncertainty,  # noqa: SLF001 -- same class
                )
            )
        if isinstance(other, ScalarQuantity):
            return _construct(*_quotient(self._nominal, self._uncertainty, other, None))
        return NotImplemented

    def _rtruediv(self, other: object) -> Any:  # noqa: ANN401 -- may be NotImplemented
        """Divide an exact number or quantity on the left by this `Uncertain`."""
        if isinstance(other, Numeric):
            return _construct(*_quotient(other, None, self._nominal, self._uncertainty))
        if isinstance(other, ScalarQuantity):
            return _construct(*_quotient(other, None, self._nominal, self._uncertainty))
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


def _refuse_ordering() -> NoReturn:
    msg = (
        "an Uncertain has no order: compare a bound, such as "
        "`reading.upper_bound(k=2) < limit`, or `.nominal` to leave the "
        "uncertainty out."
    )
    raise TypeError(msg)


def _coverage(k: object) -> Any:  # noqa: ANN401 -- a Fraction, which the caller scales by
    """Return the coverage factor `k` as an exact number, which must not be negative."""
    factor = to_exact(k)
    if factor < 0:
        msg = f"the coverage factor must not be negative, got {k!r}."
        raise InvalidMeasurementError(msg)
    return factor


@overload
def plus_minus(
    nominal: Vector2[_LinearT], uncertainty: Vector2[_LinearT] | _LinearT
) -> UncertainVector2[_LinearT]: ...
@overload
def plus_minus(
    nominal: Vector3[_LinearT], uncertainty: Vector3[_LinearT] | _LinearT
) -> UncertainVector3[_LinearT]: ...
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
    value: object = nominal
    if isinstance(value, ElementwiseContainer) and not isinstance(value, Uncertain):
        # imported here, since a vector is built from `Uncertain`
        from kuchka.uncertainty._containers import with_uncertainty  # noqa: PLC0415

        return with_uncertainty(nominal, uncertainty)
    return Uncertain(nominal, uncertainty)
