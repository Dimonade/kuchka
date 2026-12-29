"""The masks of an array: comparisons, closeness, and finiteness."""

from __future__ import annotations

from typing import TYPE_CHECKING

try:
    import numpy as np
except ImportError as exc:  # pragma: no cover -- the module is for installs with numpy
    msg = "Install kuchka[numpy] to use array quantities"
    raise ImportError(msg) from exc

from kuchka.internal.typing import override
from kuchka.quantities.base import LinearQuantity
from kuchka.quantities.base.linear import _LinearT

if TYPE_CHECKING:
    from numpy.typing import NDArray

from kuchka.numpy._base import _COMPARED
from kuchka.numpy._base import _ArrayBase
from kuchka.numpy._buffers import _as_float
from kuchka.numpy._buffers import _require_finite

if TYPE_CHECKING:
    from kuchka.numpy.quantity_array import QuantityArray

__all__: list[str] = []


class _Comparisons(_ArrayBase[_LinearT]):
    """The comparisons of `QuantityArray`."""

    __slots__ = ()

    __hash__: None = None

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
        if isinstance(other, _ArrayBase) and other.kind is self._kind:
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
        >>> from kuchka.numpy import QuantityArray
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
        if isinstance(other, _ArrayBase):
            unit = min(self._unit, other.unit, key=lambda u: u.scale)
        distance = np.abs(mine - theirs)
        near: NDArray[np.bool_] = np.less_equal(distance, tolerance.float_in(unit))
        return near

    def isfinite(self) -> NDArray[np.bool_]:
        """Return which samples are finite, to leave the others out.

        Examples
        --------
        >>> from kuchka.numpy import QuantityArray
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
