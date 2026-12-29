"""What every part of `QuantityArray` works on: the buffer, its type, and its unit."""

from __future__ import annotations

from numbers import Number
from typing import TYPE_CHECKING
from typing import Generic
from typing import NoReturn
from typing import Self
from typing import TypeVar
from typing import cast

from kuchka.quantities.base import LinearQuantity
from kuchka.quantities.base.shapes import shape_of

try:
    import numpy as np
except ImportError as exc:  # pragma: no cover -- the module is for installs with numpy
    msg = "Install kuchka[numpy] to use array quantities"
    raise ImportError(msg) from exc

from kuchka.errors import IncompatibleDimensionError
from kuchka.internal.numpy_boundary import ElementwiseContainer
from kuchka.internal.typing import override
from kuchka.quantities.base.linear import _LinearT
from kuchka.quantities.base.storage import ScalarQuantity

if TYPE_CHECKING:
    from numpy.typing import NDArray

    from kuchka.quantities.base import UnitDef
from kuchka.numpy._buffers import _scaled

if TYPE_CHECKING:
    from kuchka.numpy.quantity_array import QuantityArray

__all__: list[str] = []


_KindT = TypeVar("_KindT", bound=LinearQuantity)
"""The type an array is made of, for the constructors that name it."""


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


class _ArrayBase(ElementwiseContainer, Generic[_LinearT]):
    """The samples of one quantity, and the ways into them that all parts share."""

    __slots__ = ("_data", "_kind", "_unit")

    __array_ufunc__: None = None

    __hash__: None = None  # type: ignore[assignment]

    _data: NDArray[np.float64]

    _kind: type[_LinearT]

    _unit: UnitDef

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

        >>> from kuchka.numpy import QuantityArray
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

    def _scalar(self, value: float) -> _LinearT:
        """Return a number in the unit of the array as a quantity."""
        return self._kind.of(value, self._unit)

    def _holding(self, data: NDArray[np.float64], unit: UnitDef | None = None) -> Self:
        """Return an array of the same type over `data`."""
        made = self._make(self._kind, data, self._unit if unit is None else unit)
        return cast("Self", made)

    def _refuse_operand(self, other: object, operation: str) -> NoReturn:
        """Raise `IncompatibleDimensionError` for what is not this quantity.

        What is no quantity, array, or number, such as a vector, raises `TypeError`.
        """
        if not isinstance(other, _COMPARED):
            msg = f"cannot {operation} a QuantityArray and a {type(other).__name__}."
            raise TypeError(msg)
        left = self._kind.of(0, self._unit)
        right = other.kind.of(0, other.unit) if isinstance(other, _ArrayBase) else other
        raise IncompatibleDimensionError(operation, left, right)

    @override
    def __setattr__(self, name: str, value: object) -> NoReturn:
        msg = f"{type(self).__name__} is immutable: build a new one instead."
        raise AttributeError(msg)

    @override
    def __delattr__(self, name: str) -> NoReturn:
        msg = f"{type(self).__name__} is immutable: build a new one instead."
        raise AttributeError(msg)


_COMPARED = (ScalarQuantity, _ArrayBase, Number, np.ndarray, np.generic)
"""What `==` judges: the rest is left to Python, as `None` is."""
