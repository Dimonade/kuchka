"""`QuantityArray`: construction, indexing, conversion, and display."""

from __future__ import annotations

from typing import TYPE_CHECKING
from typing import Any
from typing import Generic
from typing import NoReturn
from typing import Self
from typing import cast
from typing import overload

from kuchka.numpy._base import _KindT
from kuchka.numpy._base import _require_kind

try:
    import numpy as np
except ImportError as exc:  # pragma: no cover -- the module is for installs with numpy
    msg = "Install kuchka[numpy] to use array quantities"
    raise ImportError(msg) from exc

from kuchka.internal.typing import override
from kuchka.quantities.base.linear import _LinearT

if TYPE_CHECKING:
    from collections.abc import Callable

    from numpy.typing import ArrayLike
    from numpy.typing import NDArray

    from kuchka.quantities.base import UnitDef
from kuchka.numpy._arithmetic import _Arithmetic
from kuchka.numpy._array_operators import _QuantityArrayOperators
from kuchka.numpy._buffers import _DTYPE
from kuchka.numpy._buffers import _borrowed
from kuchka.numpy._buffers import _locked
from kuchka.numpy._buffers import _numbers
from kuchka.numpy._buffers import _require_finite
from kuchka.numpy._comparisons import _Comparisons
from kuchka.numpy._reductions import _Reductions

__all__: list[str] = []


_PREVIEW = 3
"""The samples `repr` shows at each end of a long array."""


class QuantityArray(
    _Reductions[_LinearT],
    _Comparisons[_LinearT],
    _Arithmetic[_LinearT],
    _QuantityArrayOperators[_LinearT],
    Generic[_LinearT],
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

    >>> from kuchka.numpy import QuantityArray
    >>> from kuchka import Current
    >>> from kuchka.units import AMPERE
    >>> from kuchka.units import MILLIAMPERE
    >>> inrush = QuantityArray.of(Current, [12, 1850, 430], MILLIAMPERE)
    >>> inrush[1]
    1850 mA
    >>> inrush.float_in(AMPERE).tolist()
    [0.012, 1.85, 0.43]

    """

    __slots__ = ()

    def __init__(self, *args: object, **kwargs: object) -> None:  # noqa: ARG002
        """Refuse a call of the class, which says nothing about the unit."""
        msg = (
            "QuantityArray is not built by calling the class: use "
            "`QuantityArray.of(kind, buffer, unit)`, or "
            "`QuantityArray.from_canonical(kind, buffer)`."
        )
        raise TypeError(msg)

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

        >>> from kuchka.numpy import QuantityArray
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
        >>> from kuchka.numpy import QuantityArray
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
        >>> from kuchka.numpy import QuantityArray
        >>> from kuchka import Time
        >>> from kuchka.units import MICROSECOND
        >>> from kuchka.units import MILLISECOND
        >>> delays = QuantityArray.of(Time, [850, 1200], MICROSECOND)
        >>> delays.to(MILLISECOND)
        QuantityArray(Time, [0.85, 1.2] ms)

        """
        return self._holding(self.float_in(unit), unit)

    def format_parts(self, format_spec: str = "") -> tuple[tuple[str, ...], str]:
        """Return the formatted magnitude of every sample, and their unit symbol.

        Examples
        --------
        >>> from kuchka.numpy import QuantityArray
        >>> from kuchka import Voltage
        >>> from kuchka.units import MILLIVOLT
        >>> QuantityArray.of(Voltage, [3297, 3310], MILLIVOLT).format_parts(".1f")
        (('3297.0', '3310.0'), 'mV')

        """
        parts = tuple(self._number(x, format_spec) for x in self._data.tolist())
        return parts, self._unit.symbol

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
        >>> from kuchka.numpy import QuantityArray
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


def _restore(
    kind: type[_KindT], data: NDArray[np.float64], unit: UnitDef
) -> QuantityArray[_KindT]:
    """Build the array that a pickle or a copy holds."""
    return QuantityArray.of(kind, data, unit, allow_nonfinite=True)
