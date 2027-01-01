"""The attributes of `Uncertain` whose type depends on what it holds."""

from __future__ import annotations

from types import MethodType
from typing import TYPE_CHECKING
from typing import Generic
from typing import Protocol
from typing import TypeVar
from typing import cast
from typing import overload

from kuchka.numeric import to_float

if TYPE_CHECKING:
    from collections.abc import Callable
    from fractions import Fraction
    from typing import Any
    from typing import Never
    from typing import NoReturn

    from kuchka.quantities.base import LinearQuantity
    from kuchka.quantities.base.units import AffineUnitDef
    from kuchka.quantities.base.units import LogarithmicUnitDef
    from kuchka.quantities.base.units import ReferencedLogarithmicUnitDef
    from kuchka.quantities.base.units import UnitDef
    from kuchka.quantities.base.units import _DisplayUnit
    from kuchka.quantities.electromagnetics.voltage_level import VoltageLevel
    from kuchka.quantities.logarithmic import LogarithmicRatio
    from kuchka.quantities.mechanics.power_level import PowerLevel
    from kuchka.quantities.temporal import Instant
    from kuchka.quantities.temporal import Time
    from kuchka.quantities.thermal import Temperature
    from kuchka.quantities.thermal import TemperatureDelta
    from kuchka.uncertainty._scalar import Uncertain
    from kuchka.uncertainty._types import _Q
    from kuchka.uncertainty._types import _S
    from kuchka.uncertainty._types import _U
    from kuchka.uncertainty._types import _Af
    from kuchka.uncertainty._types import _Pl
    from kuchka.uncertainty._types import _Rl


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
    return type(self)(converted_nominal, converted_uncertainty)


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


_R = TypeVar("_R")
_NominalT_contra = TypeVar("_NominalT_contra", contravariant=True)
_ToleranceT_contra = TypeVar("_ToleranceT_contra", contravariant=True)


def _value_in(self: Uncertain[Any], unit: Any) -> tuple[Fraction, Fraction]:  # noqa: ANN401 -- a unit of any shape
    """Return both parts in `unit`, refusing a unit of another type."""
    nominal: Any = self.nominal
    uncertainty: Any = self.uncertainty
    value = cast("Fraction", nominal.value_in(unit))
    # the step of the unit, without its offset: the uncertainty is a difference
    spread = cast("Fraction", uncertainty._canonical_magnitude() / unit.scale)  # noqa: SLF001
    return value, spread


def _float_in(self: Uncertain[Any], unit: Any) -> tuple[float, float]:  # noqa: ANN401 -- a unit of any shape
    """Return `value_in` rounded to the nearest `float`, each part once."""
    value, uncertainty = _value_in(self, unit)
    return to_float(value), to_float(uncertainty)


class _InUnit(Generic[_R]):
    """Types a method that reads an `Uncertain` in a unit of its own shape."""

    def __init__(self, function: Callable[[Any, Any], _R]) -> None:
        self._function = function

    @overload
    def __get__(
        self, obj: None, owner: type[Any] | None = None
    ) -> Callable[[Uncertain[Any], Any], _R]: ...
    @overload
    def __get__(
        self, obj: Uncertain[_U], owner: type[Any] | None = None
    ) -> Callable[[UnitDef], _R]: ...
    @overload
    def __get__(
        self, obj: Uncertain[_Af], owner: type[Any] | None = None
    ) -> Callable[[AffineUnitDef], _R]: ...
    @overload
    def __get__(
        self, obj: Uncertain[_Pl], owner: type[Any] | None = None
    ) -> Callable[[LogarithmicUnitDef], _R]: ...
    @overload
    def __get__(
        self, obj: Uncertain[_Rl], owner: type[Any] | None = None
    ) -> Callable[[ReferencedLogarithmicUnitDef], _R]: ...
    @overload
    def __get__(
        self, obj: Uncertain[_Q], owner: type[Any] | None = None
    ) -> Callable[[_DisplayUnit], _R]: ...

    def __get__(
        self, obj: Uncertain[Any] | None, owner: type[Any] | None = None
    ) -> Any:
        """Return the method bound to `obj`, or the function on the class."""
        return self._function if obj is None else MethodType(self._function, obj)

    def __set__(self, obj: object, value: Never) -> NoReturn:
        """Refuse an assignment."""
        raise AttributeError(f"{type(obj).__name__} is immutable")


class _Close(Protocol[_NominalT_contra, _ToleranceT_contra]):
    def __call__(
        self, other: _NominalT_contra, *, tolerance: _ToleranceT_contra
    ) -> bool: ...


def _is_close(self: Uncertain[Any], other: object, *, tolerance: object) -> bool:
    """Compare the two parts of two records within one absolute `tolerance`."""
    if not isinstance(other, type(self)):
        msg = (
            f"is_close compares two Uncertain, got {type(other).__name__}: compare "
            ".nominal to leave the uncertainty out."
        )
        raise TypeError(msg)
    nominal: Any = self.nominal
    uncertainty: Any = self.uncertainty
    record: Any = other
    # both are asked, so that a wrong tolerance is an error whatever the values are
    values = nominal.is_close(record.nominal, tolerance=tolerance)
    spreads = uncertainty.is_close(record.uncertainty, tolerance=tolerance)
    return bool(values and spreads)


class _IsClose:
    """Types `is_close`: a point on a scale takes a difference as its tolerance."""

    @overload
    def __get__(
        self, obj: None, owner: type[Any] | None = None
    ) -> Callable[..., bool]: ...
    @overload
    def __get__(
        self, obj: Uncertain[Temperature], owner: type[Any] | None = None
    ) -> _Close[Uncertain[Temperature], TemperatureDelta]: ...
    @overload
    def __get__(
        self, obj: Uncertain[Instant], owner: type[Any] | None = None
    ) -> _Close[Uncertain[Instant], Time]: ...
    @overload
    def __get__(
        self, obj: Uncertain[PowerLevel], owner: type[Any] | None = None
    ) -> _Close[Uncertain[PowerLevel], LogarithmicRatio]: ...
    @overload
    def __get__(
        self, obj: Uncertain[VoltageLevel], owner: type[Any] | None = None
    ) -> _Close[Uncertain[VoltageLevel], LogarithmicRatio]: ...
    @overload
    def __get__(
        self, obj: Uncertain[_S], owner: type[Any] | None = None
    ) -> _Close[Uncertain[_S], _S]: ...

    def __get__(
        self, obj: Uncertain[Any] | None, owner: type[Any] | None = None
    ) -> Any:
        """Return `is_close` bound to `obj`, or the function on the class."""
        return _is_close if obj is None else MethodType(_is_close, obj)

    def __set__(self, obj: object, value: Never) -> NoReturn:
        """Refuse an assignment."""
        raise AttributeError(f"{type(obj).__name__} is immutable")
