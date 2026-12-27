"""Array quantities: many readings of one quantity in one NumPy buffer.

    from kuchka import Voltage
    from kuchka.numpy import QuantityArray
    from kuchka.units import MILLIVOLT

    capture = QuantityArray.of(Voltage, samples, MILLIVOLT)

A digitizer returns a hundred thousand samples, and one quantity object for each of
them does not hold up.
A `QuantityArray[Q]` keeps them as one buffer of `float64` in the unit they were given
in, with `Q` in its static type, so a voltage capture cannot be passed where currents
are expected.

Nothing is converted on the way in, so a sample reads back as the quantity it was:
3297.3 mV stays `Millivolt(3297.3)`, and compares equal to it in any unit.
Arithmetic is floating point, and rounds as floats do, so compare computed values
with `is_close`.
A conversion to a unit of another scale, with `to` or `float_in`, rounds each sample.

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

import math
import operator
from collections.abc import Sequence
from fractions import Fraction
from numbers import Number
from typing import TYPE_CHECKING
from typing import Any
from typing import Generic
from typing import Literal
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
from kuchka.errors import GridMismatchError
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
from kuchka.quantities.temporal import SampleRate
from kuchka.quantities.temporal import SamplingPeriod
from kuchka.quantities.temporal import Time

if TYPE_CHECKING:
    from collections.abc import Callable

    from numpy.typing import ArrayLike
    from numpy.typing import NDArray

    from kuchka.quantities.base import UnitDef

__all__ = ["QuantityArray", "Rounding", "Trace"]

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


def _scaled(values: NDArray[np.float64], ratio: Fraction) -> NDArray[np.float64]:
    """Return `values` times an exact ratio of two units, read-only.

    A division by a whole number, or a product with one, is rounded once, so it is
    used where the ratio allows it.
    A finite sample that leaves the range of a float, at either end, raises
    `InvalidMeasurementError`, as a scalar does.
    """
    try:
        with np.errstate(over="raise", under="raise"):
            if ratio.denominator == 1:
                scaled = np.multiply(values, float(ratio.numerator), dtype=_DTYPE)
            elif ratio.numerator == 1:
                scaled = np.true_divide(values, float(ratio.denominator), dtype=_DTYPE)
            else:
                scaled = np.multiply(values, float(ratio), dtype=_DTYPE)
    except FloatingPointError as exc:
        msg = "a sample is beyond the range of a float in the unit it is converted to."
        raise InvalidMeasurementError(msg) from exc
    return _locked(scaled)


def _numbers(buffer: ArrayLike) -> NDArray[Any]:
    """Return `buffer` as a one-dimensional array of real numbers, or raise."""
    if isinstance(buffer, np.ma.MaskedArray):
        msg = (
            "a masked array would lose its mask: pass `buffer.compressed()`, or "
            "`buffer.filled(value)` with the value that stands for a missing sample."
        )
        raise TypeError(msg)
    # NumPy would turn a `bool` among numbers into 0 or 1, which a scalar refuses.
    if isinstance(buffer, Sequence) and any(
        isinstance(x, bool | np.bool_) for x in buffer
    ):
        msg = "an array holds real numbers, and the samples include a bool."
        raise TypeError(msg)
    values = np.asarray(buffer)
    if values.dtype.kind not in _NUMBERS:
        msg = f"an array holds real numbers, and the samples are of {values.dtype}."
        raise TypeError(msg)
    if values.ndim != 1:
        msg = f"an array of quantities has one dimension, and this has {values.ndim}."
        raise ValueError(msg)
    return values


def _borrowed(buffer: ArrayLike) -> NDArray[np.float64]:
    """Return a read-only view of `buffer`, for `copy=False`."""
    if not isinstance(buffer, np.ndarray) or buffer.dtype != _DTYPE:
        found = getattr(buffer, "dtype", type(buffer).__name__)
        msg = f"`copy=False` borrows an array of float64, and this is {found}."
        raise TypeError(msg)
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
    msg = f"sample {index} is {data[index]} {unit.symbol}, which is not finite."
    raise InvalidMeasurementError(msg)


class QuantityArray(
    ElementwiseContainer, _QuantityArrayOperators[_LinearT], Generic[_LinearT]
):
    """Readings of one linear quantity, in one read-only buffer of `float64`.

    Build one with `of` for samples in a unit, or with `from_canonical` for samples in
    the canonical unit of the quantity.
    The samples are stored in that unit, and every quantity read from the array is in
    it.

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
        """Build an array from a read-only buffer in `unit`."""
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
            A unit of `kind`, which the samples are stored in.
        copy : bool, default True
            With `False` the array borrows `buffer`, which has to be a `float64`
            array.
            The array cannot write to it, and the owner still can.
        allow_nonfinite : bool, default False
            Keep NaN and infinity. Without it the buffer is scanned and the first one
            is refused. The scan is the larger part of a borrowed ingestion.

        Returns
        -------
        QuantityArray
            The samples as an array of `kind`, in `unit`.

        Raises
        ------
        TypeError
            `kind` is not linear, the samples are not real numbers, or `buffer`
            cannot be borrowed.
        ValueError
            `buffer` has another number of dimensions than one.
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
            data = _locked(np.array(_numbers(buffer), dtype=_DTYPE))
        else:
            data = _borrowed(buffer)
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

        This is `of` with the canonical unit of `kind`, such as volts for a
        `Voltage`.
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
        """The unit the samples are stored and shown in."""
        return self._unit

    @property
    def canonical(self) -> NDArray[np.float64]:
        """The samples in the canonical unit of `kind`, read-only.

        A view of the buffer where the unit of the array has scale one, and otherwise
        a new array, rounded as any conversion is, so compare through the array and
        not through these numbers.
        """
        return self.float_in(self._kind.canonical_unit)

    @property
    def nbytes(self) -> int:
        """The bytes the samples take: eight for each."""
        return self._data.nbytes

    def __len__(self) -> int:
        return len(self._data)

    def to(self, unit: UnitDef) -> Self:
        """Return the samples in `unit`.

        A unit of another scale converts them into a new buffer, rounding each.

        Raises
        ------
        InvalidConversionError
            `unit` is no unit of `kind`.
        InvalidMeasurementError
            A sample is beyond the range of a float in `unit`.

        Examples
        --------
        >>> from kuchka import Time
        >>> from kuchka.units import MICROSECOND
        >>> from kuchka.units import MILLISECOND
        >>> delays = QuantityArray.of(Time, [850, 1200], MICROSECOND)
        >>> delays.to(MILLISECOND)
        QuantityArray(Time, [0.85, 1.2] ms)

        """
        return self._holding(self.float_in(unit), unit)

    def float_in(self, unit: UnitDef) -> NDArray[np.float64]:
        """Return the samples as plain numbers in `unit`, read-only.

        In the unit of the array, or one of the same scale, this is a view of the
        buffer and the numbers are the ones given.
        Any other unit gives one new array, rounded once where the ratio of the two
        scales, or its reciprocal, is a whole number, and twice otherwise.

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
        if unit.scale == self._unit.scale:
            return self._data.view()
        return _scaled(self._data, self._unit.scale / unit.scale)

    def _require_unit(self, unit: UnitDef) -> None:
        """Raise `InvalidConversionError` unless `unit` is a unit of `kind`."""
        self._kind.of(0, self._kind.canonical_unit).value_in(unit)

    def format_parts(self, format_spec: str = "") -> tuple[tuple[str, ...], str]:
        """Return the formatted magnitude of every sample, and their unit symbol.

        Examples
        --------
        >>> from kuchka import Voltage
        >>> from kuchka.units import MILLIVOLT
        >>> QuantityArray.of(Voltage, [3297, 3310], MILLIVOLT).format_parts(".1f")
        (('3297.0', '3310.0'), 'mV')

        """
        parts = tuple(self._number(x, format_spec) for x in self._data.tolist())
        return parts, self._unit.symbol

    def _scalar(self, value: float) -> _LinearT:
        """Return a number in the unit of the array as a quantity."""
        return self._kind.of(value, self._unit)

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

        >>> rail.peak_to_peak()
        17 mV

        Arithmetic on floats rounds, and the quantity shows it, so give a report the
        digits it needs:

        >>> half = QuantityArray.of(Voltage, [0.1, 0.4], MILLIVOLT).peak_to_peak()
        >>> half
        0.30000000000000004 mV
        >>> f"{half:.1f}"
        '0.3 mV'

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
        """Raise `InvalidMeasurementError` unless there are samples, all finite."""
        if not len(self):
            msg = "an empty array has no minimum, mean, or other reduction."
            raise InvalidMeasurementError(msg)
        _require_finite(self._data, self._unit)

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
        return int(search(self._data))

    def _judged(
        self, other: object, operation: str
    ) -> tuple[NDArray[np.float64], NDArray[np.float64] | float]:
        """Return both sides of a comparison as finite numbers in one unit.

        A quantity is converted exactly into the unit of the array and rounded once, so
        a sample is equal to the quantity it was read from.
        Two arrays meet in the finer of their units, whichever side each is on.

        Raises `IncompatibleDimensionError` for a number or for another quantity,
        `ValueError` for an array of another length, and `InvalidMeasurementError`
        for a sample that is not finite, which no comparison could judge.
        """
        if isinstance(other, QuantityArray) and other.kind is self._kind:
            if len(other) != len(self):
                msg = f"the arrays hold {len(self)} and {len(other)} samples."
                raise ValueError(msg)
            unit = min(self._unit, other.unit, key=lambda u: u.scale)
            _require_finite(self._data, self._unit)
            _require_finite(other._data, other.unit)  # noqa: SLF001
            return self.float_in(unit), other.float_in(unit)
        if not (isinstance(other, LinearQuantity) and type(other) is self._kind):
            self._refuse_operand(other, operation)
        _require_finite(self._data, self._unit)
        return self._data, other.float_in(self._unit)

    def _refuse_operand(self, other: object, operation: str) -> NoReturn:
        """Raise `IncompatibleDimensionError` for what is not this quantity.

        What is no quantity, array, or number, such as a vector, raises `TypeError`.
        """
        if not isinstance(other, _COMPARED):
            msg = f"cannot {operation} a QuantityArray and a {type(other).__name__}."
            raise TypeError(msg)
        left = self._kind.of(0, self._unit)
        right = (
            other.kind.of(0, other.unit) if isinstance(other, QuantityArray) else other
        )
        raise IncompatibleDimensionError(operation, left, right)

    def __lt__(self, other: _LinearT | QuantityArray[_LinearT]) -> NDArray[np.bool_]:
        return np.less(*self._judged(other, "compare"))

    def __le__(self, other: _LinearT | QuantityArray[_LinearT]) -> NDArray[np.bool_]:
        return np.less_equal(*self._judged(other, "compare"))

    def __gt__(self, other: _LinearT | QuantityArray[_LinearT]) -> NDArray[np.bool_]:
        return np.greater(*self._judged(other, "compare"))

    def __ge__(self, other: _LinearT | QuantityArray[_LinearT]) -> NDArray[np.bool_]:
        return np.greater_equal(*self._judged(other, "compare"))

    @override
    def __eq__(  # type: ignore[override]  # ty: ignore[incompatible-method-override]
        self, other: _LinearT | QuantityArray[_LinearT]
    ) -> NDArray[np.bool_]:
        if not isinstance(other, _COMPARED):
            return NotImplemented
        return np.equal(*self._judged(other, "compare"))

    @override
    def __ne__(  # type: ignore[override]  # ty: ignore[incompatible-method-override]
        self, other: _LinearT | QuantityArray[_LinearT]
    ) -> NDArray[np.bool_]:
        if not isinstance(other, _COMPARED):
            return NotImplemented
        return np.not_equal(*self._judged(other, "compare"))

    def is_close(
        self, other: _LinearT | QuantityArray[_LinearT], *, tolerance: _LinearT
    ) -> NDArray[np.bool_]:
        """Return which samples are within `tolerance` of `other`, inclusive.

        The tolerance is a quantity of the same type with no default, as it is for a
        scalar.
        Against one quantity the two limits are found exactly, so a sample on a limit
        is inside, as it is for the scalars.
        Against an array the distances are taken between floats.

        Raises `InvalidMeasurementError` for a sample that is not finite.

        Examples
        --------
        >>> from kuchka import Millivolt
        >>> from kuchka import Voltage
        >>> from kuchka.units import MILLIVOLT
        >>> rail = QuantityArray.of(Voltage, [3297, 3362, 3350], MILLIVOLT)
        >>> rail.is_close(Millivolt(3300), tolerance=Millivolt(50)).tolist()
        [True, False, True]

        """
        zero = self._kind.of(0, self._unit)
        zero.is_close(zero, tolerance=tolerance)  # refuses what a scalar refuses
        if isinstance(other, LinearQuantity) and type(other) is self._kind:
            _require_finite(self._data, self._unit)
            middle = other.value_in(self._unit)
            reach = tolerance.value_in(self._unit)
            low, high = _as_float(middle - reach), _as_float(middle + reach)
            within: NDArray[np.bool_] = (self._data >= low) & (self._data <= high)
            return within
        mine, theirs = self._judged(other, "compare")
        unit = self._unit
        if isinstance(other, QuantityArray):
            unit = min(self._unit, other.unit, key=lambda u: u.scale)
        distance = np.abs(mine - theirs)
        near: NDArray[np.bool_] = np.less_equal(distance, tolerance.float_in(unit))
        return near

    def isfinite(self) -> NDArray[np.bool_]:
        """Return which samples are finite, to leave the others out.

        Examples
        --------
        >>> from kuchka import Voltage
        >>> from kuchka.units import VOLT
        >>> log = QuantityArray.of(
        ...     Voltage, [3.3, float("nan")], VOLT, allow_nonfinite=True
        ... )
        >>> log[log.isfinite()]
        QuantityArray(Voltage, [3.3] V)

        """
        finite: NDArray[np.bool_] = np.isfinite(self._data)
        return finite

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

    def __abs__(self) -> Self:
        return self._holding(_locked(np.abs(self._data)))

    if not TYPE_CHECKING:
        # Declared at run time only, for the message: a type checker rejects them.

        def _refuse_floor(self, other: object) -> NoReturn:  # noqa: ARG002
            """Refuse `//`, `%`, and `divmod`, which floats answer wrongly.

            `0.3 // 0.1` is 2 in floating point and 3 exactly: a rounding in the
            last bit moves a floor by a whole step.
            """
            msg = (
                "a QuantityArray has no `//`, `%`, or `divmod`: on floats a sample "
                "on a step boundary can land one step off. Use the scalars for an "
                "exact answer, or `float_in(unit)` and NumPy."
            )
            raise TypeError(msg)

        __floordiv__ = __rfloordiv__ = __mod__ = __rmod__ = _refuse_floor
        __divmod__ = __rdivmod__ = _refuse_floor

    def _holding(self, data: NDArray[np.float64], unit: UnitDef | None = None) -> Self:
        """Return an array of the same type over `data`."""
        made = self._make(self._kind, data, self._unit if unit is None else unit)
        return cast("Self", made)

    def _summed(
        self, ufunc: np.ufunc, operation: str, other: object, *, reflected: bool
    ) -> Any:  # noqa: ANN401 -- an array, or `NotImplemented`
        """Return the sum or the difference with an array or a quantity.

        The result is in the unit of the left operand.
        """
        if isinstance(other, Numeric | np.integer | np.floating):
            # The words of a scalar, which refuses a plain number in the same way.
            zero = self._kind.of(0, self._unit)
            zero._reject_naked_number(operation, other)  # noqa: SLF001
        if not isinstance(other, _COMPARED):
            return NotImplemented
        theirs: NDArray[np.float64] | float
        unit = self._unit
        if isinstance(other, QuantityArray) and other.kind is self._kind:
            if len(other) != len(self):
                msg = f"the arrays hold {len(self)} and {len(other)} samples."
                raise ValueError(msg)
            theirs = other.float_in(unit)
        elif isinstance(other, LinearQuantity) and type(other) is self._kind:
            if reflected:
                unit = other.unit
            theirs = other.float_in(unit)
        else:
            self._refuse_operand(other, operation)
        mine = self.float_in(unit)
        left, right = (theirs, mine) if reflected else (mine, theirs)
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
        beside: object = other
        if isinstance(other, QuantityArray):
            if len(other) != len(self):
                msg = f"the arrays hold {len(self)} and {len(other)} samples."
                raise ValueError(msg)
            beside, values = other.kind.of(1, other.unit), other._data  # noqa: SLF001
        elif not isinstance(other, LinearQuantity | Proportion | Numeric):
            return NotImplemented
        # One of each array's unit, so the result is the factor of the samples.
        sample = self._kind.of(1, self._unit)
        left, right = (beside, sample) if reflected else (sample, beside)
        apply = operator.truediv if divides else operator.mul
        result = apply(cast("Any", left), cast("Any", right))
        if divides:
            self._require_divisor(other, reflected=reflected)
        factor = _magnitude(result)
        if reflected and divides:
            # `other / array`: the samples divide the factor.
            data = _computed("divide", np.true_divide, _as_float(factor), self._data)
            return _wrapped(result, data)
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
        if divisors._data.all():  # noqa: SLF001
            return
        index = int(np.argmin(divisors._data != 0))  # noqa: SLF001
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
        factor = _magnitude(result)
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
        return _restore, (self._kind, self._data.view(), self._unit)

    @override
    def __repr__(self) -> str:
        return self._shown("")

    @override
    def __format__(self, format_spec: str) -> str:
        """Format every sample shown with `format_spec`, as a scalar formats.

        Examples
        --------
        >>> from kuchka import Voltage
        >>> from kuchka.units import MILLIVOLT
        >>> rail = QuantityArray.of(Voltage, [3297.25, 3310], MILLIVOLT)
        >>> f"{rail:.1f}"
        'QuantityArray(Voltage, [3297.3, 3310.0] mV)'

        """
        return self._shown(format_spec)

    def _shown(self, spec: str) -> str:
        """Return the text of the array: its ends, if it is long."""
        size = len(self)
        length = ""
        if size > 2 * _PREVIEW:
            ends = [self._data[:_PREVIEW], self._data[size - _PREVIEW :]]
            length = f", len={size}"
        else:
            ends = [self._data]
        shown = ", ..., ".join(
            ", ".join(self._number(x, spec) for x in end.tolist()) for end in ends
        )
        return (
            f"QuantityArray({self._kind.__name__}, [{shown}] "
            f"{self._unit.symbol}{length})"
        )

    def _number(self, value: float, spec: str) -> str:
        """Return one sample as the scalar of it shows its magnitude."""
        if not np.isfinite(value):
            return str(value)
        return self._scalar(value).format_parts(spec)[0]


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


def _magnitude(result: object) -> Fraction:
    """Return the magnitude of a result of a scalar operation, in its own unit."""
    if isinstance(result, Fraction):
        return result
    quantity = cast("LinearQuantity", result)
    _require_kind(type(quantity))
    return quantity.value_in(quantity.unit)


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
    return QuantityArray.of(kind, data, unit, allow_nonfinite=True)


_R = TypeVar("_R", bound=LinearQuantity)
"""The type of the samples that `Trace.with_samples` is given."""

Rounding = Literal["exact", "floor", "ceil", "nearest"]
"""How `Trace.index_at` treats a time that falls between two samples."""

_ROUNDINGS: dict[str, Callable[[Fraction], int]] = {
    "floor": math.floor,
    "ceil": math.ceil,
    # A time halfway between two samples goes to the later one.
    "nearest": lambda steps: math.floor(steps + Fraction(1, 2)),
}

_EXACT_INTEGERS = 2**53
"""Every integer up to this is a `float64`."""


def _require(value: object, kind: type, what: str, hint: str = "") -> None:
    """Raise `TypeError` unless `value` is exactly of the type `kind`."""
    if type(value) is not kind:
        msg = f"{what} is a {kind.__name__}, not {value!r}.{hint}"
        raise TypeError(msg)


class Trace(ElementwiseContainer, Generic[_LinearT]):
    """A uniformly sampled record: the samples, and the exact times they were taken.

    The samples are a `QuantityArray`, in floating point.
    The grid is three exact values: the start, the sampling period, and the number of
    samples, so the time of a sample is exact however long the record is.

    Build one with `at_rate` or `at_interval`.
    Traces of one quantity on one grid add and subtract, a trace takes an offset of
    its quantity, and it scales by a number or a `Proportion`.
    Everything else goes through `samples` and `with_samples`, which keeps the grid.

    It has no comparisons, truth value, hash, or iteration: compare `samples`.

    Examples
    --------
    An oscilloscope capture at 1 MSa/s that starts 2 us before its trigger:

    >>> from kuchka import MegasamplePerSecond
    >>> from kuchka import Microsecond
    >>> from kuchka import Voltage
    >>> from kuchka.units import MILLIVOLT
    >>> samples = QuantityArray.of(Voltage, [2, 3, 850, 3300], MILLIVOLT)
    >>> edge = Trace.at_rate(samples, MegasamplePerSecond(1), start=Microsecond(-2))
    >>> edge.time_at(2)
    0 µs
    >>> edge[2]
    850 mV
    >>> edge[edge.index_at(Microsecond(1))]
    3300 mV

    """

    __slots__ = ("_period", "_rate", "_samples", "_start")

    __array_ufunc__: None = None
    __hash__: None = None  # type: ignore[assignment]

    _samples: QuantityArray[_LinearT]
    _rate: SampleRate
    _period: SamplingPeriod
    _start: Time

    def __init__(self, *args: object, **kwargs: object) -> None:  # noqa: ARG002
        """Refuse a call of the class, which does not say what the grid is."""
        msg = (
            "Trace is not built by calling the class: use "
            "`Trace.at_rate(samples, sample_rate)` or "
            "`Trace.at_interval(samples, interval)`."
        )
        raise TypeError(msg)

    @classmethod
    def _make(
        cls,
        samples: QuantityArray[_R],
        rate: SampleRate,
        period: SamplingPeriod,
        start: Time,
    ) -> Trace[_R]:
        made = cast("Trace[_R]", cls.__new__(cls))
        object.__setattr__(made, "_samples", samples)
        object.__setattr__(made, "_rate", rate)
        object.__setattr__(made, "_period", period)
        object.__setattr__(made, "_start", start)
        return made

    @classmethod
    def _checked(
        cls,
        samples: QuantityArray[_R],
        rate: SampleRate,
        period: SamplingPeriod,
        start: Time | None,
    ) -> Trace[_R]:
        _require(
            samples,
            QuantityArray,
            "the samples of a trace",
            " Build one with `QuantityArray.of(kind, buffer, unit)`.",
        )
        if start is None:
            start = period.to_time() * 0
        _require(start, Time, "the start of a trace")
        return cls._make(samples, rate, period, start)

    @classmethod
    def at_rate(
        cls,
        samples: QuantityArray[_R],
        sample_rate: SampleRate,
        *,
        start: Time | None = None,
    ) -> Trace[_R]:
        """Build a trace of samples taken at `sample_rate`.

        Parameters
        ----------
        samples : QuantityArray
            The samples, the first taken at `start`.
        sample_rate : SampleRate
            Above zero. A `Frequency` is not a sample rate.
        start : Time, optional
            The time of the first sample, negative before a trigger. Zero if not
            given.

        Raises
        ------
        TypeError
            An argument is of another type.
        InvalidMeasurementError
            The rate is not above zero.

        """
        _require(sample_rate, SampleRate, "a sample rate")
        _require_positive(sample_rate)
        period = 1 / sample_rate
        return cls._checked(samples, sample_rate, period, start)

    @classmethod
    def at_interval(
        cls,
        samples: QuantityArray[_R],
        interval: SamplingPeriod,
        *,
        start: Time | None = None,
    ) -> Trace[_R]:
        """Build a trace of samples taken every `interval`.

        The parameters and errors are those of `at_rate`.

        Examples
        --------
        >>> from kuchka import Millisecond
        >>> from kuchka import Voltage
        >>> from kuchka.units import VOLT
        >>> samples = QuantityArray.of(Voltage, [1, 2, 3], VOLT)
        >>> log = Trace.at_interval(samples, Millisecond(5).to_sampling_period())
        >>> log.duration, log.sample_rate
        (15 ms, 200 Sa/s)

        """
        _require(
            interval,
            SamplingPeriod,
            "a sampling interval",
            " A `Time` becomes one with `.to_sampling_period()`.",
        )
        _require_positive(interval)
        rate = 1 / interval
        return cls._checked(samples, rate, interval, start)

    @property
    def samples(self) -> QuantityArray[_LinearT]:
        """The samples, for comparisons, reductions, and signal processing."""
        return self._samples

    @property
    def sample_rate(self) -> SampleRate:
        """How often a sample was taken."""
        return self._rate

    @property
    def sampling_period(self) -> SamplingPeriod:
        """The time between two samples."""
        return self._period

    @property
    def start(self) -> Time:
        """The time of the first sample."""
        return self._start

    @property
    def duration(self) -> Time:
        """The length of the record, `len` periods: one past the last sample."""
        return self._period.to_time() * len(self)

    @property
    def kind(self) -> type[_LinearT]:
        """The quantity type of every sample."""
        return self._samples.kind

    @property
    def unit(self) -> UnitDef:
        """The unit of the samples."""
        return self._samples.unit

    def to(self, unit: UnitDef) -> Self:
        """Return the trace with its samples in `unit`, on the same grid."""
        return self._holding(self._samples.to(unit))

    def float_in(self, unit: UnitDef) -> NDArray[np.float64]:
        """Return the samples as plain numbers in `unit`, as the array does."""
        return self._samples.float_in(unit)

    def format_parts(self, format_spec: str = "") -> tuple[tuple[str, ...], str]:
        """Return the formatted samples and their unit symbol, as the array does."""
        return self._samples.format_parts(format_spec)

    def __len__(self) -> int:
        return len(self._samples)

    def time_at(self, index: int) -> Time:
        """Return the exact time of sample `index`, counting from the end if negative.

        Raises `IndexError` for an index outside the record.
        """
        steps = range(len(self))[index]
        return self._start + self._period.to_time() * steps

    def index_at(self, time: Time, *, rounding: Rounding = "exact") -> int:
        """Return the index of the sample at `time`.

        Parameters
        ----------
        time : Time
            The time to find.
        rounding : {"exact", "floor", "ceil", "nearest"}
            What a time between two samples gives. `"exact"` refuses it, `"floor"`
            takes the sample before, `"ceil"` the one after, and `"nearest"` the
            closer one, the later of the two halfway.

        Raises
        ------
        IndexError
            The index, after rounding, is outside the record.
        InvalidMeasurementError
            `rounding` is `"exact"` and no sample is at `time`.

        Examples
        --------
        >>> from kuchka import Millisecond
        >>> from kuchka import Voltage
        >>> from kuchka.units import VOLT
        >>> samples = QuantityArray.of(Voltage, [1, 2, 3], VOLT)
        >>> log = Trace.at_interval(samples, Millisecond(10).to_sampling_period())
        >>> log.index_at(Millisecond(20))
        2
        >>> log.index_at(Millisecond(14), rounding="floor")
        1

        """
        _require(time, Time, "a time")
        steps = self._steps(time)
        if rounding == "exact":
            if steps.denominator != 1:
                msg = (
                    f"no sample is at {time}: say which to take with "
                    '`rounding="floor"`, `"ceil"`, or `"nearest"`.'
                )
                raise InvalidMeasurementError(msg)
            index = steps.numerator
        elif rounding in _ROUNDINGS:
            index = _ROUNDINGS[rounding](steps)
        else:
            msg = f"rounding is one of exact, floor, ceil, nearest, not {rounding!r}."
            raise ValueError(msg)
        if not 0 <= index < len(self):
            msg = f"{time} is outside the record, which starts at {self._start}."
            raise IndexError(msg)
        return index

    def _steps(self, time: Time) -> Fraction:
        """Return `time` as an exact number of periods after the start."""
        second = Time.canonical_unit
        return (time.value_in(second) - self._start.value_in(second)) / (
            self._period.value_in(SamplingPeriod.canonical_unit)
        )

    def between(self, begin: Time, end: Time) -> Self:
        """Return the samples taken from `begin` up to, not including, `end`.

        The window has to lie inside the record, from `start` to `start + duration`,
        so that a part of it cannot go missing unnoticed.

        Raises
        ------
        IndexError
            The window reaches outside the record.
        ValueError
            `end` is before `begin`.

        """
        _require(begin, Time, "a time")
        _require(end, Time, "a time")
        first, last = self._steps(begin), self._steps(end)
        if last < first:
            msg = f"the window ends at {end}, before it begins at {begin}."
            raise ValueError(msg)
        if first < 0 or last > len(self):
            msg = (
                f"the window from {begin} to {end} reaches outside the record, which "
                f"starts at {self._start} and lasts {self.duration}."
            )
            raise IndexError(msg)
        return self[math.ceil(first) : math.ceil(last)]

    def times(self) -> QuantityArray[Time]:
        """Return the time of every sample as an array, in the unit of `start`.

        The array is floating point, for plots and fits; `time_at` is the exact grid.
        Each time is the exact one rounded once while the grid fits in the integers
        of a float, which any practical record does.
        """
        unit = self._start.unit
        first = self._start.value_in(unit)
        step = self._period.to_time().value_in(unit)
        over = math.lcm(first.denominator, step.denominator)
        a, b = int(first * over), int(step * over)
        count = np.arange(len(self), dtype=np.int64)
        if max(abs(a), abs(a + b * len(self)), over) < _EXACT_INTEGERS:
            values = (a + b * count) / float(over)
        else:
            values = float(first) + float(step) * count
        return QuantityArray.of(Time, values, unit)

    @overload
    def __getitem__(self, key: int | np.integer[Any]) -> _LinearT: ...
    @overload
    def __getitem__(self, key: slice) -> Self: ...
    def __getitem__(self, key: int | np.integer[Any] | slice) -> _LinearT | Self:
        """Return one sample as a quantity, or a part of the record as a trace.

        A slice is a view. Its start moves exactly, and a step of `k` makes the
        period `k` times longer, without a filter against aliasing.
        """
        if isinstance(key, int | np.integer) and not isinstance(key, bool):
            return self._samples[key]
        if not isinstance(key, slice):
            msg = (
                f"a trace is indexed by an int or a slice, not {key!r}: a mask or a "
                "list would break its uniform grid. Index `samples` instead."
            )
            raise TypeError(msg)
        first, _, step = key.indices(len(self))
        if step < 0:
            msg = "a trace does not run backwards in time: reverse `samples` instead."
            raise ValueError(msg)
        start = self._start + self._period.to_time() * first
        rate, period = self._rate, self._period
        if step != 1:
            rate, period = rate / step, period * step
        made = self._make(self._samples[key], rate, period, start)
        return cast("Self", made)

    def with_samples(self, samples: QuantityArray[_R]) -> Trace[_R]:
        """Return other samples, of any linear quantity, on the grid of this trace.

        Raises `GridMismatchError` for another number of samples.

        Examples
        --------
        >>> from kuchka import Current
        >>> from kuchka import KilosamplePerSecond
        >>> from kuchka import Voltage
        >>> from kuchka.units import AMPERE
        >>> from kuchka.units import VOLT
        >>> rail = QuantityArray.of(Voltage, [12, 12], VOLT)
        >>> load = QuantityArray.of(Current, [1, 3], AMPERE)
        >>> voltage = Trace.at_rate(rail, KilosamplePerSecond(1))
        >>> voltage.with_samples(voltage.samples * load).samples
        QuantityArray(Power, [12, 36] W)

        """
        _require(samples, QuantityArray, "the samples of a trace")
        if len(samples) != len(self):
            msg = f"the grid has {len(self)} samples, and {len(samples)} were given."
            raise GridMismatchError(msg)
        return self._make(samples, self._rate, self._period, self._start)

    def _holding(self, samples: QuantityArray[_LinearT]) -> Self:
        made = self._make(samples, self._rate, self._period, self._start)
        return cast("Self", made)

    def _summed(
        self,
        apply: Callable[[Any, Any], Any],
        other: object,
        *,
        reflected: bool,
    ) -> Any:  # noqa: ANN401 -- a trace, or `NotImplemented`
        """Return the sum or difference with a trace on this grid, or a quantity."""
        if isinstance(other, Trace):
            self._require_grid(other)
            other = other.samples
        elif isinstance(other, _SEQUENCES):
            msg = "an array has no grid: put it on this one with `with_samples`."
            raise TypeError(msg)
        left, right = (other, self._samples) if reflected else (self._samples, other)
        return self._holding(apply(left, right))

    def _require_grid(self, other: Trace[Any]) -> None:
        """Raise `GridMismatchError` unless `other` has the same exact grid."""
        if (
            len(other) != len(self)
            or other.start != self._start
            or other.sampling_period != self._period
        ):
            msg = (
                f"the traces are on two grids: {len(self)} samples every "
                f"{self._period} from {self._start}, and {len(other)} every "
                f"{other.sampling_period} from {other.start}."
            )
            raise GridMismatchError(msg)

    def __add__(self, other: Self | _LinearT) -> Self:
        return cast("Self", self._summed(operator.add, other, reflected=False))

    def __radd__(self, other: _LinearT) -> Self:
        return cast("Self", self._summed(operator.add, other, reflected=True))

    def __sub__(self, other: Self | _LinearT) -> Self:
        return cast("Self", self._summed(operator.sub, other, reflected=False))

    def __rsub__(self, other: _LinearT) -> Self:
        return cast("Self", self._summed(operator.sub, other, reflected=True))

    def __neg__(self) -> Self:
        return self._holding(-self._samples)

    def __abs__(self) -> Self:
        return self._holding(abs(self._samples))

    def __mul__(self, other: Numeric | Proportion) -> Self:
        self._require_factor(other)
        return self._holding(self._samples * other)

    def __rmul__(self, other: Numeric | Proportion) -> Self:
        return self.__mul__(other)

    def __truediv__(self, other: Numeric | Proportion) -> Self:
        self._require_factor(other)
        return self._holding(self._samples / other)

    def _require_factor(self, other: object) -> None:
        if not isinstance(other, Numeric | Proportion | np.integer | np.floating):
            msg = (
                f"a trace scales by a number or a Proportion, not by {other!r}: do "
                "the arithmetic on `samples`, and keep the grid with `with_samples`."
            )
            raise TypeError(msg)

    @override
    def __eq__(self, other: object) -> bool:
        if isinstance(other, (Trace, *_COMPARED)):
            self._refuse("a comparison")
        return NotImplemented

    @override
    def __ne__(self, other: object) -> bool:
        if isinstance(other, (Trace, *_COMPARED)):
            self._refuse("a comparison")
        return NotImplemented

    def _refuse(self, what: str) -> NoReturn:
        msg = f"{what} of a Trace is not defined: use its `samples`."
        raise TypeError(msg)

    def __iter__(self) -> NoReturn:
        self._refuse("iteration")

    def __reversed__(self) -> NoReturn:
        self._refuse("iteration")

    def __bool__(self) -> NoReturn:  # noqa: PLE0304 -- it raises
        self._refuse("the truth value")

    if not TYPE_CHECKING:
        # Declared at run time only, so that a type checker rejects what raises.

        def __array__(self, *args: object, **kwargs: object) -> NoReturn:
            self._refuse("a plain NumPy array")

        def _refuse_order(self, other: object) -> NoReturn:  # noqa: ARG002
            self._refuse("a comparison")

        __lt__ = __le__ = __gt__ = __ge__ = _refuse_order

    @override
    def __setattr__(self, name: str, value: object) -> NoReturn:
        msg = f"{type(self).__name__} is immutable: build a new one instead."
        raise AttributeError(msg)

    @override
    def __delattr__(self, name: str) -> NoReturn:
        msg = f"{type(self).__name__} is immutable: build a new one instead."
        raise AttributeError(msg)

    @override
    def __reduce__(self) -> tuple[Callable[..., Any], tuple[Any, ...]]:
        return Trace._make, (self._samples, self._rate, self._period, self._start)

    @override
    def __repr__(self) -> str:
        return f"Trace({self._samples!r}, {self._rate} from {self._start})"


_SEQUENCES = (QuantityArray, np.ndarray)
"""The operands that hold samples and no grid."""


def _require_positive(grid: SampleRate | SamplingPeriod) -> None:
    """Raise `InvalidMeasurementError` unless a rate or a period is above zero."""
    if grid.value_in(type(grid).canonical_unit) <= 0:
        msg = f"a trace is sampled forwards in time, and {grid} is not above zero."
        raise InvalidMeasurementError(msg)
