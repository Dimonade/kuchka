"""`UncertainArray[Q]`: samples of one quantity, each with a standard uncertainty."""

from __future__ import annotations

import operator
from typing import TYPE_CHECKING
from typing import Any
from typing import Generic
from typing import NoReturn
from typing import TypeVar
from typing import cast
from typing import final
from typing import overload

import numpy as np

from kuchka.errors import InvalidMeasurementError
from kuchka.internal.numpy_boundary import ElementwiseContainer
from kuchka.internal.typing import override
from kuchka.numeric import Numeric
from kuchka.numpy._uncertain_array_operators import _UncertainArrayOperators
from kuchka.numpy.quantity_array import QuantityArray
from kuchka.quantities.base.linear import LinearQuantity
from kuchka.uncertainty import Uncertain

if TYPE_CHECKING:
    from collections.abc import Callable
    from typing import Self

    from numpy.typing import NDArray

    from kuchka.quantities.base import UnitDef

_LinearT = TypeVar("_LinearT", bound=LinearQuantity)
_SampleT = TypeVar("_SampleT", bound=LinearQuantity)


@final
class UncertainArray(
    ElementwiseContainer, _UncertainArrayOperators[_LinearT], Generic[_LinearT]
):
    """Samples of one quantity, each with its standard uncertainty.

    The values and the uncertainties are two `QuantityArray` of one type, length, and
    unit, and the arithmetic is theirs, so a result has the type and unit it has
    without an uncertainty.
    The operands of a product are taken as independent, as they are for `Uncertain`.
    The numbers are `float64`.

    >>> from kuchka import Millivolt
    >>> from kuchka import Voltage
    >>> from kuchka.numpy import QuantityArray
    >>> from kuchka.numpy.uncertain_array import UncertainArray
    >>> from kuchka.units import MILLIVOLT
    >>> samples = QuantityArray.of(Voltage, [1252, 1248, 1261], MILLIVOLT)
    >>> reading = UncertainArray(samples, Millivolt(3))
    >>> (reading.upper_bound(k=2) < Millivolt(1260)).tolist()
    [True, True, False]

    A reduction asks whether the errors of the samples are shared:

    >>> from kuchka import Percent
    >>> flat = QuantityArray.of(Voltage, [1000, 1000], MILLIVOLT)
    >>> noisy = UncertainArray(flat, Millivolt(2))
    >>> noisy.mean(correlated=False)
    1000.0 ± 1.4 mV
    >>> noisy.mean(correlated=True)
    1000.0 ± 2.0 mV

    Four exact 1 V samples multiplied by the same 10% gain share one error.
    Treating it as independent would halve the uncertainty of the mean.

    >>> from kuchka.uncertainty import plus_minus
    >>> gain = plus_minus(Percent(100), Percent(10))
    >>> flat = QuantityArray.of(Voltage, [1000] * 4, MILLIVOLT)
    >>> calibrated = UncertainArray.from_exact(flat) * gain
    >>> calibrated.mean(correlated=False).uncertainty
    50 mV
    >>> calibrated.mean(correlated=True).uncertainty
    100 mV
    >>> (flat.mean() * gain).uncertainty
    100 mV

    """

    __slots__ = ("_nominal", "_uncertainty")
    __array_ufunc__: None = None
    __hash__: None = None  # type: ignore[assignment]

    _nominal: QuantityArray[Any]
    _uncertainty: QuantityArray[Any]

    def __init__(
        self,
        nominal: QuantityArray[_LinearT],
        uncertainty: QuantityArray[_LinearT] | _LinearT,
    ) -> None:
        """Hold `nominal` with the standard `uncertainty` of each sample.

        `uncertainty` is an array as long as `nominal`, or one quantity for every
        sample. It is stored in the unit of `nominal`.

        Raises
        ------
        TypeError
            The types do not match.
        ValueError
            The lengths differ.
        InvalidMeasurementError
            An uncertainty is negative or not finite.

        """
        if not isinstance(nominal, QuantityArray):
            msg = f"the values are a QuantityArray, got {type(nominal).__name__}."
            raise TypeError(msg)
        kind: Any = nominal.kind
        unit = nominal.unit
        given: Any = uncertainty
        if isinstance(given, QuantityArray) and given.kind is kind:
            if len(given) != len(nominal):
                msg = f"the arrays hold {len(nominal)} and {len(given)} samples."
                raise ValueError(msg)
            spreads = given.float_in(unit)
        elif type(given) is kind:
            spreads = np.full(len(nominal), float(given.float_in(unit)))
        else:
            msg = f"the uncertainty of {kind.__name__} samples is a {kind.__name__}."
            raise TypeError(msg)
        # `of` refuses a sample that is not finite
        stored = QuantityArray.of(kind, spreads, unit)
        if bool((stored.float_in(unit) < 0).any()):
            msg = "a standard uncertainty is zero or positive."
            raise InvalidMeasurementError(msg)
        object.__setattr__(self, "_nominal", nominal)
        object.__setattr__(self, "_uncertainty", stored)

    @staticmethod
    def from_exact(samples: QuantityArray[_SampleT]) -> UncertainArray[_SampleT]:
        """Use `samples` unchanged as the nominal, with zero standard uncertainty.

        This makes promotion explicit before combining exact samples with an
        uncertain gain or offset. The nominal array is reused without copying.
        """
        if not isinstance(samples, QuantityArray):
            msg = f"the values are a QuantityArray, got {type(samples).__name__}."
            raise TypeError(msg)
        return UncertainArray(samples, samples.kind.of(0, samples.unit))

    @property
    def nominal(self) -> QuantityArray[_LinearT]:
        """The measured values."""
        return cast("QuantityArray[_LinearT]", self._nominal)

    @property
    def uncertainty(self) -> QuantityArray[_LinearT]:
        """The standard uncertainty of each value."""
        return cast("QuantityArray[_LinearT]", self._uncertainty)

    @property
    def kind(self) -> type[_LinearT]:
        """The quantity type of every sample."""
        return cast("type[_LinearT]", self._nominal.kind)

    @property
    def unit(self) -> UnitDef:
        """The unit the samples are stored and shown in."""
        return self._nominal.unit

    def __len__(self) -> int:
        return len(self._nominal)

    @overload
    def __getitem__(self, key: int | np.integer[Any]) -> Uncertain[_LinearT]: ...
    @overload
    def __getitem__(self, key: slice | NDArray[np.bool_]) -> Self: ...
    def __getitem__(self, key: Any) -> Any:
        """Return one sample as an `Uncertain`, or some samples as an array."""
        value: Any = self._nominal[key]
        spread: Any = self._uncertainty[key]
        if isinstance(value, QuantityArray):
            return type(self)(value, spread)
        build: Any = Uncertain
        return build(value, spread)

    def upper_bound(self, *, k: Numeric = 1) -> QuantityArray[_LinearT]:
        """Return `nominal + k * uncertainty`, to compare against a limit."""
        _require_coverage(k)
        bound: Any = self._nominal + self._uncertainty * k
        return cast("QuantityArray[_LinearT]", bound)

    def lower_bound(self, *, k: Numeric = 1) -> QuantityArray[_LinearT]:
        """Return `nominal - k * uncertainty`."""
        _require_coverage(k)
        bound: Any = self._nominal - self._uncertainty * k
        return cast("QuantityArray[_LinearT]", bound)

    def sum(self, *, correlated: bool) -> Uncertain[_LinearT]:
        """Return the sum of the samples.

        Parameters
        ----------
        correlated : bool
            `False` where each sample has its own error, such as noise: the
            uncertainties add in quadrature.
            `True` for perfectly positively correlated errors: the uncertainties
            add. For example, one gain has this effect on same-sign samples.

        Correlation is not stored. Neither choice accounts for a mixture of shared
        calibration and independent sample noise, or for shared errors that move
        different samples in opposite directions.

        """
        build: Any = Uncertain
        total: Any = self._nominal.sum()
        return cast("Uncertain[_LinearT]", build(total, self._reduced(correlated)))

    def mean(self, *, correlated: bool) -> Uncertain[_LinearT]:
        """Return the mean of the samples: `correlated` as for `sum`.

        Identical shared errors do not shrink however many samples are averaged.
        Use `correlated=True` only for fully positive correlation. With one
        uncertain gain and otherwise exact samples, average the nominal array
        first and apply the gain once to avoid losing the shared error.
        """
        build: Any = Uncertain
        mean: Any = self._nominal.mean()
        spread: Any = self._reduced(correlated) / len(self)
        return cast("Uncertain[_LinearT]", build(mean, spread))

    def _reduced(self, correlated: object) -> Any:  # noqa: ANN401
        if not isinstance(correlated, bool):
            msg = f"correlated is True or False, got {correlated!r}."
            raise TypeError(msg)
        spreads = self._uncertainty.float_in(self.unit)
        total = spreads.sum() if correlated else np.sqrt(np.square(spreads).sum())
        return self._nominal.kind.of(float(total), self.unit)

    def to(self, unit: UnitDef) -> Self:
        """Return the samples in `unit`."""
        return type(self)(self._nominal.to(unit), self._uncertainty.to(unit))

    def float_in(
        self, unit: UnitDef
    ) -> tuple[NDArray[np.float64], NDArray[np.float64]]:
        """Return the values and the uncertainties in `unit`, for a plot."""
        return self._nominal.float_in(unit), self._uncertainty.float_in(unit)

    def __add__(
        self, other: Self | QuantityArray[_LinearT] | _LinearT | Uncertain[_LinearT]
    ) -> Self:
        """Add sample by sample, the uncertainties in quadrature."""
        return cast("Self", self._summed(operator.add, other, reflected=False))

    def __radd__(
        self, other: QuantityArray[_LinearT] | _LinearT | Uncertain[_LinearT]
    ) -> Self:
        return cast("Self", self._summed(operator.add, other, reflected=True))

    def __sub__(
        self, other: Self | QuantityArray[_LinearT] | _LinearT | Uncertain[_LinearT]
    ) -> Self:
        return cast("Self", self._summed(operator.sub, other, reflected=False))

    def __rsub__(
        self, other: QuantityArray[_LinearT] | _LinearT | Uncertain[_LinearT]
    ) -> Self:
        return cast("Self", self._summed(operator.sub, other, reflected=True))

    def __neg__(self) -> Self:
        return type(self)(-self._nominal, self._uncertainty)

    def __abs__(self) -> Self:
        return type(self)(abs(self._nominal), self._uncertainty)

    def _summed(
        self,
        operation: Callable[[Any, Any], Any],
        other: object,
        *,
        reflected: bool,
    ) -> Any:  # noqa: ANN401
        value, spread = _split(other)
        left, right = (value, self._nominal) if reflected else (self._nominal, value)
        # the exact operation refuses a wrong type, length, or plain number
        total: Any = operation(left, right)
        unit = total.unit
        spreads = self._uncertainty.float_in(unit)
        if spread is not None:
            spreads = np.hypot(spreads, _floats(spread, unit))
        return type(self)(total, QuantityArray.of(total.kind, spreads, unit))

    @override
    def _operate(self, method: str, other: object) -> Any:  # noqa: ANN401
        """Run behind the generated `*`, `/`, and `**`."""
        if method == "__pow__":
            return self._powered(other)
        if isinstance(other, np.integer | np.floating):
            other = other.item()
        held = (UncertainArray, QuantityArray, Uncertain)
        if not (isinstance(other, LinearQuantity | Numeric) or type(other) in held):
            return NotImplemented
        value, spread = _split(other)
        reflected = method in {"__rmul__", "__rtruediv__"}
        divides = method in {"__truediv__", "__rtruediv__"}
        mine = (self._nominal, self._uncertainty)
        first, second = (
            ((value, spread), mine) if reflected else (mine, (value, spread))
        )
        apply = operator.truediv if divides else operator.mul
        result: Any = apply(first[0], second[0])
        if not isinstance(result, QuantityArray):
            msg = "the result is a plain number, which has no uncertainty of a type."
            raise TypeError(msg)
        unit = result.unit
        total = np.zeros(len(result))
        for (part, part_spread), (beside, _) in ((first, second), (second, first)):
            if part_spread is None:
                continue
            if divides and part is second[0]:
                # |result| times the relative uncertainty of the divisor
                term = np.abs(result.float_in(unit)) * _relative(part, part_spread)
            else:
                moved = apply if divides else operator.mul
                size = abs(cast("Any", beside))
                term = np.abs(cast("Any", moved(part_spread, size)).float_in(unit))
            total = np.hypot(total, term)
        return type(self)(result, QuantityArray.of(result.kind, total, unit))

    def _powered(self, exponent: object) -> Any:  # noqa: ANN401
        if not isinstance(exponent, int) or isinstance(exponent, bool):
            return NotImplemented
        nominal: Any = self._nominal
        result: Any = nominal**exponent
        unit = result.unit
        relative = _relative(self._nominal, self._uncertainty)
        spreads = abs(exponent) * np.abs(result.float_in(unit)) * relative
        return type(self)(result, QuantityArray.of(result.kind, spreads, unit))

    def __iter__(self) -> NoReturn:
        msg = (
            "iteration of an UncertainArray is not defined: index it, or take "
            "`float_in(unit)`."
        )
        raise TypeError(msg)

    def __bool__(self) -> NoReturn:
        msg = "the truth value of an UncertainArray is ambiguous."
        raise TypeError(msg)

    if not TYPE_CHECKING:
        # Declared at run time only, so that a type checker refuses them.

        def __lt__(self, _other: object) -> NoReturn:
            """Raise: samples with an uncertainty have no order."""
            msg = (
                "an UncertainArray has no order: compare a bound, such as "
                "`reading.upper_bound(k=2) < limit`."
            )
            raise TypeError(msg)

        __le__ = __gt__ = __ge__ = __lt__

        def __eq__(self, _other: object) -> NoReturn:
            """Raise: compare `.nominal` or `.uncertainty`."""
            msg = "an UncertainArray has no `==`: compare `.nominal` or a bound."
            raise TypeError(msg)

        __ne__ = __eq__

    @override
    def __setattr__(self, name: str, value: object) -> NoReturn:
        raise AttributeError(f"{type(self).__name__} is immutable")

    @override
    def __reduce__(self) -> tuple[type, tuple[object, object]]:
        return type(self), (self._nominal, self._uncertainty)

    @override
    def __repr__(self) -> str:
        values, symbol = self._nominal.format_parts()
        spreads, _ = self._uncertainty.format_parts(".2g")
        shown = ", ".join(f"{v} ± {u}" for v, u in zip(values, spreads, strict=True))
        return f"UncertainArray({self.kind.__name__}, [{shown}] {symbol})"


def _split(other: object) -> tuple[Any, Any]:
    """Return the value and the uncertainty of an operand: `None` if it is exact."""
    if type(other) in (UncertainArray, Uncertain):
        held: Any = other
        return held.nominal, held.uncertainty
    return other, None


def _floats(spread: Any, unit: UnitDef) -> Any:  # noqa: ANN401
    """Return an array of uncertainties, or one of a scalar, in `unit`."""
    return spread.float_in(unit)


def _relative(value: Any, spread: Any) -> NDArray[np.float64] | float:  # noqa: ANN401
    """Return `spread / |value|`, and zero where the value is zero.

    A zero divisor is refused by the division itself, and a zero base of a power from
    the second on has a zero derivative.
    """
    unit = value.unit
    sizes = np.abs(np.asarray(value.float_in(unit), dtype=np.float64))
    spreads = np.asarray(spread.float_in(unit), dtype=np.float64)
    spreads, sizes = np.broadcast_arrays(spreads, sizes)
    return np.divide(spreads, sizes, out=np.zeros_like(sizes), where=sizes != 0)


def _require_coverage(k: object) -> None:
    if not isinstance(k, Numeric) or isinstance(k, bool) or k < 0:
        msg = f"a coverage factor is a number of zero or more, got {k!r}."
        raise InvalidMeasurementError(msg)


__all__ = ["UncertainArray"]
