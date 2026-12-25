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
`Volt(0.1 + 0.2)` is.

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

from kuchka.errors import InvalidMeasurementError
from kuchka.internal.numpy_boundary import ElementwiseContainer
from kuchka.internal.typing import override
from kuchka.quantities.base import LinearQuantity
from kuchka.quantities.base.linear import _LinearT
from kuchka.quantities.base.shapes import shape_of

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


class QuantityArray(ElementwiseContainer, Generic[_LinearT]):
    """Readings of one linear quantity, in one read-only buffer of `float64`.

    Build one with `of` for samples in a unit, or with `from_canonical` for samples in
    the canonical unit of the quantity.
    The array shows in the unit it was built with, and so does every quantity read
    from it.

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


def _restore(
    kind: type[_KindT], data: NDArray[np.float64], unit: UnitDef
) -> QuantityArray[_KindT]:
    """Build the array that a pickle or a copy holds."""
    return QuantityArray.from_canonical(kind, data, allow_nonfinite=True).to(unit)
