"""Array quantities: many readings of one quantity in one NumPy buffer.

    from kuchka import Voltage
    from kuchka.numpy import QuantityArray
    from kuchka.units import MILLIVOLT

    capture = QuantityArray.of(Voltage, samples, MILLIVOLT)

A digitizer returns a hundred thousand samples, and one quantity object for each of
them does not hold up.
A `QuantityArray[Q]` keeps them as one buffer of `float64` in the canonical unit of
`Q`, with `Q` in its static type, so a voltage capture cannot be passed where currents
are expected.

The array is a floating point lane: nothing inside it is exact.
A conversion on the way in rounds once when the scale of the unit, or its reciprocal,
is a whole number that a `float` holds, such as a prefix up to `10**22`, and twice
otherwise, so the last bit of a sample can differ from the exact conversion.
A sample that is read out as a scalar is taken at its shortest decimal form, as
`Volt(0.1 + 0.2)` is, and so is the result of a reduction.
A comparison is made between floats: the quantity on the other side is rounded to the
nearest one.

`import kuchka` imports no NumPy; this module does, so it is imported by name.

Examples
--------
>>> from kuchka import Voltage
>>> from kuchka.units import MILLIVOLT
>>> ripple = QuantityArray.of(Voltage, [3297, 3304, 3300], MILLIVOLT)
>>> ripple
QuantityArray(Voltage, [3297, 3304, 3300] mV)
>>> ripple[1]
3304 mV

"""

from __future__ import annotations

import operator
from fractions import Fraction
from numbers import Number
from typing import TYPE_CHECKING
from typing import Any
from typing import Generic
from typing import NoReturn
from typing import Self
from typing import TypeVar
from typing import cast
from typing import overload

try:
    import numpy as np
except ImportError as exc:  # pragma: no cover -- the module is for installs with numpy
    msg = "Install kuchka[numpy] to use array quantities"
    raise ImportError(msg) from exc

from kuchka._array_operators import _QuantityArrayOperators
from kuchka.errors import DivisionByZeroError
from kuchka.errors import IncompatibleDimensionError
from kuchka.errors import InvalidMeasurementError
from kuchka.internal.numpy_boundary import ElementwiseContainer
from kuchka.internal.typing import override
from kuchka.numeric import Numeric
from kuchka.quantities.base import LinearQuantity
from kuchka.quantities.base.linear import _LinearT
from kuchka.quantities.base.shapes import shape_of
from kuchka.quantities.base.storage import ScalarQuantity
from kuchka.quantities.proportion import Proportion

if TYPE_CHECKING:
    from collections.abc import Callable

    from numpy.typing import ArrayLike
    from numpy.typing import NDArray

    from kuchka.quantities.base import UnitDef

__all__ = ["QuantityArray"]

_KindT = TypeVar("_KindT", bound=LinearQuantity)
"""The type an array is made of, for the constructors that name it."""

_DTYPE = np.float64
"""The type of every sample an array holds."""

_NUMBERS = "iuf"
"""The `dtype.kind` of the inputs that are real numbers: integers and floats."""

_PREVIEW = 3
"""The samples `repr` shows at each end of a long array."""


def _require_kind(kind: object) -> None:
    """Raise `TypeError` unless `kind` is a concrete linear quantity type."""
    if (
        isinstance(kind, type)
        and issubclass(kind, LinearQuantity)
        and "canonical_unit" in vars(kind)
    ):
        return
    what = ""
    if isinstance(kind, type) and not issubclass(kind, LinearQuantity):
        what = f": `{kind.__name__}` is {shape_of(kind)}"
    msg = (
        f"an array is made of a linear quantity type, such as `Voltage`, and {kind!r} "
        f"is not one{what}."
    )
    raise TypeError(msg)


def _scaled(
    values: NDArray[np.float64], factor: int, divisor: int, scale: float
) -> NDArray[np.float64]:
    """Return `values` times a scale that is `factor / divisor`, or `scale`.

    A division by a whole number, or a product with one, is rounded once, so it is
    used where the scale allows it.
    Raises `InvalidMeasurementError` where a finite sample leaves the range of a float.
    """
    try:
        with np.errstate(over="raise"):
            if divisor == 1:
                return np.multiply(values, float(factor), dtype=_DTYPE)
            if factor == 1:
                return np.true_divide(values, float(divisor), dtype=_DTYPE)
            return np.multiply(values, scale, dtype=_DTYPE)
    except FloatingPointError as exc:
        msg = "a sample is beyond the range of a float in the unit it is converted to."
        raise InvalidMeasurementError(msg) from exc


def _numbers(buffer: ArrayLike) -> NDArray[Any]:
    """Return `buffer` as a one-dimensional array of real numbers, or raise."""
    if isinstance(buffer, np.ma.MaskedArray):
        msg = (
            "a masked array would lose its mask: pass `buffer.compressed()`, or "
            "`buffer.filled(value)` with the value that stands for a missing sample."
        )
        raise TypeError(msg)
    values = np.asarray(buffer)
    if values.dtype.kind not in _NUMBERS:
        msg = f"an array holds real numbers, and the samples are of {values.dtype}."
        raise TypeError(msg)
    if values.ndim != 1:
        msg = f"an array of quantities has one dimension, and this has {values.ndim}."
        raise ValueError(msg)
    return values


def _borrowed(buffer: ArrayLike, unit: UnitDef) -> NDArray[np.float64]:
    """Return a read-only view of `buffer`, for `copy=False`."""
    if not isinstance(buffer, np.ndarray) or buffer.dtype != _DTYPE:
        found = getattr(buffer, "dtype", type(buffer).__name__)
        msg = f"`copy=False` borrows an array of float64, and this is {found}."
        raise TypeError(msg)
    if unit.scale != 1:
        msg = (
            f"`copy=False` cannot borrow samples in {unit.symbol}: converting them "
            "to the canonical unit writes a new buffer."
        )
        raise ValueError(msg)
    view = _numbers(buffer).view(np.ndarray)
    view.flags.writeable = False
    return view


def _locked(values: NDArray[np.float64]) -> NDArray[np.float64]:
    """Return a view of an owned buffer that no holder of the view can unlock."""
    values.flags.writeable = False
    return values.view()


def _require_finite(data: NDArray[np.float64], unit: UnitDef) -> None:
    """Raise `InvalidMeasurementError` at the first sample that is not finite."""
    finite = np.isfinite(data)
    if finite.all():
        return
    index = int(np.argmin(finite))
    msg = (
        f"sample {index} of the buffer in {unit.symbol} is {data[index]}: pass "
        "`allow_nonfinite=True` to keep it."
    )
    raise InvalidMeasurementError(msg)


class QuantityArray(
    ElementwiseContainer, _QuantityArrayOperators[_LinearT], Generic[_LinearT]
):
    """Readings of one linear quantity, in one read-only buffer of `float64`.

    Build one with `of` for samples in a unit, or with `from_canonical` for samples in
    the canonical unit of the quantity.
    The array shows in the unit it was built with, and so does every quantity read
    from it.

    A comparison with a quantity of its type, or with another such array, gives a
    boolean mask, and a comparison with a number or with another quantity raises.

    Arrays of one quantity add and subtract, and products, quotients, and powers have
    the type that the registry gives the scalars, in one new buffer.
    A dimensionless result is a read-only NumPy array.
    Arrays of two lengths do not combine, and nothing broadcasts.

    It has no truth value, no hash, and no iteration, and NumPy functions refuse it.
    Numbers leave it through `float_in` and `canonical`.

    Examples
    --------
    A current probe delivers its capture in milliamperes, and one sample of it is an
    ordinary `Current`:

    >>> from kuchka import Current
    >>> from kuchka.units import AMPERE
    >>> from kuchka.units import MILLIAMPERE
    >>> inrush = QuantityArray.of(Current, [12, 1850, 430], MILLIAMPERE)
    >>> inrush[1]
    1850 mA
    >>> inrush.float_in(AMPERE).tolist()
    [0.012, 1.85, 0.43]

    """

    __slots__ = ("_data", "_kind", "_unit")

    __array_ufunc__: None = None
    __hash__: None = None  # type: ignore[assignment]

    _data: NDArray[np.float64]
    _kind: type[_LinearT]
    _unit: UnitDef

    def __init__(self, *args: object, **kwargs: object) -> None:  # noqa: ARG002
        """Refuse a call of the class, which says nothing about the unit."""
        msg = (
            "QuantityArray is not built by calling the class: use "
            "`QuantityArray.of(kind, buffer, unit)`, or "
            "`QuantityArray.from_canonical(kind, buffer)`."
        )
        raise TypeError(msg)

    @classmethod
    def _make(
        cls, kind: type[_KindT], data: NDArray[np.float64], unit: UnitDef
    ) -> QuantityArray[_KindT]:
        """Build an array from a read-only buffer in the canonical unit."""
        made = cast("QuantityArray[_KindT]", cls.__new__(cls))
        object.__setattr__(made, "_data", data)
        object.__setattr__(made, "_kind", kind)
        object.__setattr__(made, "_unit", unit)
        return made

    @classmethod
    def of(
        cls,
        kind: type[_KindT],
        buffer: ArrayLike,
        unit: UnitDef,
        *,
        copy: bool = True,
        allow_nonfinite: bool = False,
    ) -> QuantityArray[_KindT]:
        """Build an array of `kind` from samples in `unit`.

        Parameters
        ----------
        kind : type
            A linear quantity type, such as `Voltage`.
        buffer : array_like
            Real numbers in one dimension, in `unit`.
            Integers and narrower floats are converted to `float64`.
        unit : UnitDef
            A unit of `kind`, which the array shows in.
        copy : bool, default True
            With `False` the array borrows `buffer`, which has to be a `float64` array
            in a unit of scale one.
            The array cannot write to it, and the owner still can.
        allow_nonfinite : bool, default False
            Keep NaN and infinity. Without it the buffer is scanned and the first one
            is refused. The scan is the larger part of a borrowed ingestion.

        Returns
        -------
        QuantityArray
            The samples as an array of `kind`, shown in `unit`.

        Raises
        ------
        TypeError
            `kind` is not linear, the samples are not real numbers, or `buffer`
            cannot be borrowed.
        ValueError
            `buffer` has another number of dimensions than one, or `copy=False` with a
            unit that needs a conversion.
        InvalidMeasurementError
            `unit` is no unit of `kind`, or a sample is not finite.

        Examples
        --------
        Raw counts of a 12-bit converter become a voltage by plain arithmetic, and
        the unit is put on the whole capture:

        >>> import numpy as np
        >>> from kuchka import Voltage
        >>> from kuchka.units import VOLT
        >>> counts = np.array([0, 2048, 4095], dtype=np.uint16)
        >>> QuantityArray.of(Voltage, counts * (3.3 / 4096), VOLT)[1]
        1.65 V

        """
        _require_kind(kind)
        kind.of(0, unit)  # refuses a unit of another quantity
        if copy:
            values = _numbers(buffer)
            scale = unit.scale
            if scale == 1:
                data = np.array(values, dtype=_DTYPE)
            else:
                data = _scaled(
                    values.astype(_DTYPE, copy=False),
                    scale.numerator,
                    scale.denominator,
                    float(scale),
                )
            data = _locked(data)
        else:
            data = _borrowed(buffer, unit)
        if not allow_nonfinite:
            _require_finite(data, unit)
        return cls._make(kind, data, unit)

    @classmethod
    def from_canonical(
        cls,
        kind: type[_KindT],
        buffer: ArrayLike,
        *,
        copy: bool = True,
        allow_nonfinite: bool = False,
    ) -> QuantityArray[_KindT]:
        """Build an array of `kind` from samples in its canonical unit.

        This is `of` with the unit that `kind` is stored in, such as volts for a
        `Voltage`, so it is the path that borrows a buffer without converting it.
        The parameters and errors are those of `of`.

        Examples
        --------
        >>> import numpy as np
        >>> from kuchka import Voltage
        >>> samples = np.array([1.2, 1.25])
        >>> rail = QuantityArray.from_canonical(Voltage, samples, copy=False)
        >>> np.shares_memory(rail.canonical, samples)
        True

        """
        _require_kind(kind)
        return cls.of(
            kind,
            buffer,
            kind.canonical_unit,
            copy=copy,
            allow_nonfinite=allow_nonfinite,
        )

    @property
    def kind(self) -> type[_LinearT]:
        """The quantity type of every sample."""
        return self._kind

    @property
    def unit(self) -> UnitDef:
        """The unit the array shows in."""
        return self._unit

    @property
    def canonical(self) -> NDArray[np.float64]:
        """The buffer itself, read-only, in the canonical unit of `kind`."""
        return self._data.view()

    @property
    def nbytes(self) -> int:
        """The bytes the samples take: eight for each."""
        return self._data.nbytes

    def __len__(self) -> int:
        return len(self._data)

    def to(self, unit: UnitDef) -> Self:
        """Return the same samples shown in `unit`, without copying them.

        Raises `InvalidConversionError` if `unit` is no unit of `kind`.

        Examples
        --------
        >>> from kuchka import Time
        >>> from kuchka.units import MICROSECOND
        >>> from kuchka.units import MILLISECOND
        >>> delays = QuantityArray.of(Time, [850, 1200], MICROSECOND)
        >>> delays.to(MILLISECOND)
        QuantityArray(Time, [0.85, 1.2] ms)

        """
        self._require_unit(unit)
        return cast("Self", self._make(self._kind, self._data, unit))

    def float_in(self, unit: UnitDef) -> NDArray[np.float64]:
        """Return the samples as plain numbers in `unit`, read-only.

        A unit of scale one gives a view of the buffer, and any other unit one new
        array, rounded as the conversion on the way in is.

        Raises
        ------
        InvalidConversionError
            `unit` is no unit of `kind`.
        InvalidMeasurementError
            A sample is beyond the range of a float in `unit`.

        Examples
        --------
        A plot takes the numbers in the unit of its axis:

        >>> from kuchka import Power
        >>> from kuchka.units import MILLIWATT
        >>> from kuchka.units import WATT
        >>> emitted = QuantityArray.of(Power, [1.5, 80], WATT)
        >>> emitted.float_in(MILLIWATT).tolist()
        [1500.0, 80000.0]

        """
        self._require_unit(unit)
        scale = unit.scale
        if scale == 1:
            return self.canonical
        inverse = 1 / scale
        return _locked(
            _scaled(self._data, inverse.numerator, inverse.denominator, float(inverse))
        )

    def _require_unit(self, unit: UnitDef) -> None:
        """Raise `InvalidConversionError` unless `unit` is a unit of `kind`."""
        self._kind.of(0, self._kind.canonical_unit).value_in(unit)

    def _scalar(self, value: float) -> _LinearT:
        """Return a number in the canonical unit as a quantity, shown in `unit`."""
        return self._kind.of(value, self._kind.canonical_unit).to(self._unit)

    @overload
    def __getitem__(self, key: int | np.integer[Any]) -> _LinearT: ...
    @overload
    def __getitem__(self, key: slice | NDArray[np.bool_]) -> Self: ...
    def __getitem__(
        self, key: int | np.integer[Any] | slice | NDArray[np.bool_]
    ) -> _LinearT | Self:
        """Return one sample as a quantity, or some samples as an array.

        A slice is a view of the same buffer, and a boolean mask is a copy.
        A sample that is not finite has no quantity, and raises
        `InvalidMeasurementError`.
        """
        if isinstance(key, int | np.integer) and not isinstance(key, bool):
            return self._scalar(float(self._data[key]))
        if isinstance(key, slice):
            data = self._data[key]
        elif isinstance(key, np.ndarray) and key.dtype == bool:
            data = _locked(self._data[key])
        else:
            msg = f"an array is indexed by an int, a slice, or a mask, not {key!r}."
            raise TypeError(msg)
        return cast("Self", self._make(self._kind, data, self._unit))

    def min(self) -> _LinearT:
        """Return the smallest sample.

        Every reduction returns a quantity in the unit of the array.
        It raises `InvalidMeasurementError` for an empty array, and where the result
        is not finite.

        Examples
        --------
        >>> from kuchka import Voltage
        >>> from kuchka.units import MILLIVOLT
        >>> rail = QuantityArray.of(Voltage, [3297, 3310, 3293, 3300], MILLIVOLT)
        >>> rail.min(), rail.max(), rail.mean()
        (3293 mV, 3310 mV, 3300 mV)
        >>> rail.argmax()
        1

        A difference of two floats carries their rounding with it, and the quantity
        shows it, so give a report the digits it needs:

        >>> ripple = rail.peak_to_peak()
        >>> ripple
        16.999999999999904 mV
        >>> f"{ripple:.1f}"
        '17.0 mV'

        """
        return self._reduced(np.min)

    def max(self) -> _LinearT:
        """Return the largest sample."""
        return self._reduced(np.max)

    def sum(self) -> _LinearT:
        """Return the sum of the samples."""
        return self._reduced(np.sum)

    def mean(self) -> _LinearT:
        """Return the arithmetic mean of the samples."""
        return self._reduced(np.mean)

    def std(self) -> _LinearT:
        """Return the standard deviation of the samples as a whole population.

        The sum of squared deviations is divided by the number of samples, which is
        NumPy's `ddof=0`.
        """
        return self._reduced(np.std)

    def rms(self) -> _LinearT:
        """Return the root mean square of the samples.

        Examples
        --------
        >>> from kuchka import Current
        >>> from kuchka.units import AMPERE
        >>> QuantityArray.of(Current, [3, -3, 3, -3], AMPERE).rms()
        3 A

        """
        return self._reduced(lambda data: np.sqrt(np.mean(np.square(data))))

    def peak_to_peak(self) -> _LinearT:
        """Return the largest sample less the smallest."""
        return self._reduced(np.ptp)

    def argmin(self) -> int:
        """Return the index of the first smallest sample.

        Raises `InvalidMeasurementError` for an empty array, and for one that holds
        a NaN.
        """
        return self._position(np.argmin)

    def argmax(self) -> int:
        """Return the index of the first largest sample.

        Raises `InvalidMeasurementError` as `argmin` does.
        """
        return self._position(np.argmax)

    def _require_samples(self) -> None:
        """Raise `InvalidMeasurementError` for an array with nothing to reduce."""
        if not len(self):
            msg = "an empty array has no minimum, mean, or other reduction."
            raise InvalidMeasurementError(msg)

    def _reduced(
        self, reduction: Callable[[NDArray[np.float64]], np.floating[Any]]
    ) -> _LinearT:
        """Return a reduction of the samples as a quantity."""
        self._require_samples()
        # A result that is not finite is refused by the quantity it becomes.
        with np.errstate(over="ignore", invalid="ignore"):
            value = float(reduction(self._data))
        return self._scalar(value)

    def _position(self, search: Callable[[NDArray[np.float64]], np.intp]) -> int:
        """Return the index that `search` finds."""
        self._require_samples()
        index = int(search(self._data))
        if np.isnan(self._data[index]):
            msg = f"sample {index} is not a number, so no sample is the extreme one."
            raise InvalidMeasurementError(msg)
        return index

    def _operand(self, other: object, operation: str) -> NDArray[np.float64] | float:
        """Return the other side of a comparison in the canonical unit.

        Raises `IncompatibleDimensionError` for a number or for another quantity, and
        `ValueError` for an array of another length.
        """
        if isinstance(other, QuantityArray) and other.kind is self._kind:
            if len(other) != len(self):
                msg = f"the arrays hold {len(self)} and {len(other)} samples."
                raise ValueError(msg)
            return other.canonical
        if isinstance(other, LinearQuantity) and type(other) is self._kind:
            return other.float_in(self._kind.canonical_unit)
        left = self._kind.of(0, self._unit)
        right = (
            other.kind.of(0, other.unit) if isinstance(other, QuantityArray) else other
        )
        raise IncompatibleDimensionError(operation, left, right)

    def __lt__(self, other: _LinearT | QuantityArray[_LinearT]) -> NDArray[np.bool_]:
        return np.less(self._data, self._operand(other, "compare"))

    def __le__(self, other: _LinearT | QuantityArray[_LinearT]) -> NDArray[np.bool_]:
        return np.less_equal(self._data, self._operand(other, "compare"))

    def __gt__(self, other: _LinearT | QuantityArray[_LinearT]) -> NDArray[np.bool_]:
        return np.greater(self._data, self._operand(other, "compare"))

    def __ge__(self, other: _LinearT | QuantityArray[_LinearT]) -> NDArray[np.bool_]:
        return np.greater_equal(self._data, self._operand(other, "compare"))

    @override
    def __eq__(  # type: ignore[override]  # ty: ignore[incompatible-method-override]
        self, other: _LinearT | QuantityArray[_LinearT]
    ) -> NDArray[np.bool_]:
        if not isinstance(other, _COMPARED):
            return NotImplemented
        return np.equal(self._data, self._operand(other, "compare"))

    @override
    def __ne__(  # type: ignore[override]  # ty: ignore[incompatible-method-override]
        self, other: _LinearT | QuantityArray[_LinearT]
    ) -> NDArray[np.bool_]:
        if not isinstance(other, _COMPARED):
            return NotImplemented
        return np.not_equal(self._data, self._operand(other, "compare"))

    def is_close(
        self, other: _LinearT | QuantityArray[_LinearT], *, tolerance: _LinearT
    ) -> NDArray[np.bool_]:
        """Return which samples are within `tolerance` of `other`, inclusive.

        The tolerance is a quantity of the same type with no default, as it is for a
        scalar, and the distances are taken between floats.
        A sample that is not finite is close to nothing.

        Examples
        --------
        >>> from kuchka import Millivolt
        >>> from kuchka import Voltage
        >>> from kuchka.units import MILLIVOLT
        >>> rail = QuantityArray.of(Voltage, [3297, 3362, 3300], MILLIVOLT)
        >>> rail.is_close(Millivolt(3300), tolerance=Millivolt(50)).tolist()
        [True, False, True]

        """
        zero = self._kind.of(0, self._unit)
        zero.is_close(zero, tolerance=tolerance)  # refuses what a scalar refuses
        limit = tolerance.float_in(self._kind.canonical_unit)
        with np.errstate(invalid="ignore"):
            distance = np.abs(self._data - self._operand(other, "compare"))
        within: NDArray[np.bool_] = np.less_equal(distance, limit)
        return within

    # Sums keep the type, so they are written here; the products, whose type the
    # registry gives, are the generated overloads of `_QuantityArrayOperators`.

    def __add__(self, other: _LinearT | Self) -> Self:
        """Return the elementwise sum, shown in the unit of the left operand.

        `other` is an array of the same type and length, or one quantity of it.

        Examples
        --------
        >>> from kuchka import Millivolt
        >>> from kuchka import Voltage
        >>> from kuchka.units import MILLIVOLT
        >>> raw = QuantityArray.of(Voltage, [1252, 1248], MILLIVOLT)
        >>> raw - Millivolt(1250)
        QuantityArray(Voltage, [2, -2] mV)

        """
        return cast("Self", self._summed(np.add, "add", other, reflected=False))

    def __radd__(self, other: _LinearT) -> Self:
        return cast("Self", self._summed(np.add, "add", other, reflected=True))

    def __sub__(self, other: _LinearT | Self) -> Self:
        return cast(
            "Self", self._summed(np.subtract, "subtract", other, reflected=False)
        )

    def __rsub__(self, other: _LinearT) -> Self:
        return cast(
            "Self", self._summed(np.subtract, "subtract", other, reflected=True)
        )

    def __neg__(self) -> Self:
        return self._holding(_locked(np.negative(self._data)))

    def __pos__(self) -> Self:
        return self

    def __abs__(self) -> Self:
        return self._holding(_locked(np.abs(self._data)))

    def _holding(self, data: NDArray[np.float64], unit: UnitDef | None = None) -> Self:
        """Return an array of the same type over `data`."""
        made = self._make(self._kind, data, self._unit if unit is None else unit)
        return cast("Self", made)

    def _summed(
        self, ufunc: np.ufunc, operation: str, other: object, *, reflected: bool
    ) -> Any:  # noqa: ANN401 -- an array, or `NotImplemented`
        """Return the sum or the difference with an array or a quantity."""
        if not isinstance(other, _COMPARED):
            return NotImplemented
        numbers = self._operand(other, operation)
        unit = self._unit
        if reflected and isinstance(other, LinearQuantity):
            unit = other.unit
        left, right = (numbers, self._data) if reflected else (self._data, numbers)
        return self._holding(_computed(operation, ufunc, left, right), unit)

    @override
    def _operate(self, method: str, other: object) -> Any:  # noqa: ANN401
        """Return a product, a quotient, or a power, which the registry types.

        One scalar operation on a sample of one gives the type of the result, the
        unit it shows in, the factor of the rule, and the error of a refused pair.
        """
        if method == "__pow__":
            return self._powered(other)
        if isinstance(other, np.integer | np.floating):
            other = other.item()
        reflected = method in {"__rmul__", "__rtruediv__"}
        divides = method in {"__truediv__", "__rtruediv__"}
        values: NDArray[np.float64] | None = None
        # The unit the other side contributes to the factor, per unit of this one.
        theirs = Fraction(1)
        beside: object = other
        if isinstance(other, QuantityArray):
            if len(other) != len(self):
                msg = f"the arrays hold {len(self)} and {len(other)} samples."
                raise ValueError(msg)
            beside, values = other.kind.of(1, other.unit), other.canonical
            theirs = 1 / other.unit.scale if divides else other.unit.scale
        elif not isinstance(other, LinearQuantity | Proportion | Numeric):
            return NotImplemented
        sample = self._kind.of(1, self._unit)
        left, right = (beside, sample) if reflected else (sample, beside)
        apply = operator.truediv if divides else operator.mul
        result = apply(cast("Any", left), cast("Any", right))
        if divides:
            self._require_divisor(other, reflected=reflected)
        if reflected and divides:
            # `other / array`: the samples divide the factor.
            factor = _canonical(result) * self._unit.scale
            data = _computed("divide", np.true_divide, _as_float(factor), self._data)
            return _wrapped(result, data)
        factor = _canonical(result) / (self._unit.scale * theirs)
        data = self._data
        if values is not None:
            ufunc = np.true_divide if divides else np.multiply
            operation = "divide" if divides else "multiply"
            data = _computed(operation, ufunc, data, values)
        if factor != 1 or values is None:
            data = _rescaled(data, factor)
        return _wrapped(result, data)

    def _require_divisor(self, other: object, *, reflected: bool) -> None:
        """Raise `DivisionByZeroError` if a divisor among the samples is zero.

        A divisor that is one quantity or number has been refused by the scalars.
        """
        if reflected:
            divisors = self
        elif isinstance(other, QuantityArray):
            divisors = other
        else:
            return
        if divisors.canonical.all():
            return
        index = int(np.argmin(divisors.canonical != 0))
        dividend = other
        if not reflected:
            # A sample that is not finite has no quantity to name it with.
            mine = self._data[index]
            dividend = self[index] if np.isfinite(mine) else mine
        raise DivisionByZeroError(dividend, divisors[index])

    def _powered(self, exponent: object) -> Any:  # noqa: ANN401
        """Return each sample to the power of `exponent`, for 2, 3, or 4."""
        if type(exponent) is not int or exponent not in _POWERS:
            msg = f"an array is raised to 2, 3, or 4, not to {exponent!r}."
            raise TypeError(msg)
        result = cast("Any", self._kind.of(1, self._unit)) ** exponent
        factor = _canonical(result) / self._unit.scale**exponent
        data = _computed("raise to a power", np.power, self._data, exponent)
        if factor != 1:
            data = _rescaled(data, factor)
        return _wrapped(result, data)

    def _refuse(self, what: str) -> NoReturn:
        msg = (
            f"{what} of a QuantityArray is not defined: take the numbers with "
            "`float_in(unit)`."
        )
        raise TypeError(msg)

    def __iter__(self) -> NoReturn:
        self._refuse("iteration")

    def __reversed__(self) -> NoReturn:
        self._refuse("iteration")

    if not TYPE_CHECKING:
        # Declared at run time only, for the message: to NumPy's stubs a class with
        # `__array__` is array-like, and a checker would accept what raises.
        def __array__(self, *args: object, **kwargs: object) -> NoReturn:
            self._refuse("a plain NumPy array")

    def __bool__(self) -> NoReturn:
        msg = (
            "the truth value of a QuantityArray is ambiguous: test `len(array)`, or "
            "reduce a comparison with `.any()` or `.all()`."
        )
        raise TypeError(msg)

    @override
    def __setattr__(self, name: str, value: object) -> NoReturn:
        msg = f"{type(self).__name__} is immutable: build a new one instead."
        raise AttributeError(msg)

    @override
    def __delattr__(self, name: str) -> NoReturn:
        msg = f"{type(self).__name__} is immutable: build a new one instead."
        raise AttributeError(msg)

    @override
    def __reduce__(
        self,
    ) -> tuple[Callable[..., Any], tuple[type, NDArray[np.float64], UnitDef]]:
        """Pickle and copy by the samples, so that a restored array is read-only."""
        return _restore, (self._kind, self.canonical, self._unit)

    @override
    def __repr__(self) -> str:
        size = len(self)
        if size > 2 * _PREVIEW:
            head = self[:_PREVIEW]
            tail = self[size - _PREVIEW :]
            shown = f"{head._numbers_shown()}, ..., {tail._numbers_shown()}"  # noqa: SLF001
            length = f", len={size}"
        else:
            shown, length = self._numbers_shown(), ""
        return (
            f"QuantityArray({self._kind.__name__}, [{shown}] "
            f"{self._unit.symbol}{length})"
        )

    def _numbers_shown(self) -> str:
        """Return the samples in `unit`, to the digits a reader needs."""
        return ", ".join(f"{x:.12g}" for x in self.float_in(self._unit).tolist())


_POWERS = (2, 3, 4)
"""The exponents an array takes."""


def _computed(
    operation: str, ufunc: np.ufunc, *operands: object
) -> NDArray[np.float64]:
    """Return one ufunc of the operands in a new read-only buffer.

    A result that leaves the floats raises, so no value that is not finite comes out
    of finite samples.
    """
    try:
        with np.errstate(over="raise", invalid="raise", divide="raise"):
            return _locked(ufunc(*operands, dtype=_DTYPE))
    except FloatingPointError as exc:
        msg = f"cannot {operation} the samples: {exc}."
        raise InvalidMeasurementError(msg) from exc


def _as_float(factor: Fraction) -> float:
    """Return an exact factor as the nearest float, or raise if it is beyond them."""
    try:
        return float(factor)
    except OverflowError as exc:
        msg = "the other operand is beyond the range of a float."
        raise InvalidMeasurementError(msg) from exc


def _rescaled(data: NDArray[np.float64], factor: Fraction) -> NDArray[np.float64]:
    """Return `data` times an exact factor, rounded once where a float allows it."""
    scale = _as_float(factor)
    if factor.numerator == 1:
        return _computed("scale", np.true_divide, data, float(factor.denominator))
    return _computed("scale", np.multiply, data, scale)


def _canonical(result: object) -> Fraction:
    """Return the canonical magnitude of the result of a scalar operation."""
    if isinstance(result, Fraction):
        return result
    quantity = cast("LinearQuantity", result)
    _require_kind(type(quantity))
    return quantity.value_in(type(quantity).canonical_unit)


def _wrapped(result: object, data: NDArray[np.float64]) -> Any:  # noqa: ANN401
    """Return `data` as the container of what `result` is a sample of."""
    if isinstance(result, Fraction):
        return data
    quantity = cast("LinearQuantity", result)
    return QuantityArray._make(type(quantity), data, quantity.unit)


_COMPARED = (ScalarQuantity, QuantityArray, Number, np.ndarray, np.generic)
"""What `==` judges: the rest is left to Python, as `None` is."""


def _restore(
    kind: type[_KindT], data: NDArray[np.float64], unit: UnitDef
) -> QuantityArray[_KindT]:
    """Build the array that a pickle or a copy holds."""
    return QuantityArray.from_canonical(kind, data, allow_nonfinite=True).to(unit)
