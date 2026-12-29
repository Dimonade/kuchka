"""The `float64` buffers that arrays hold, and the arithmetic that fills them."""

from __future__ import annotations

from collections.abc import Sequence
from typing import TYPE_CHECKING
from typing import Any

try:
    import numpy as np
except ImportError as exc:  # pragma: no cover -- the module is for installs with numpy
    msg = "Install kuchka[numpy] to use array quantities"
    raise ImportError(msg) from exc

from kuchka.errors import InvalidMeasurementError

if TYPE_CHECKING:
    from fractions import Fraction

    from numpy.typing import ArrayLike
    from numpy.typing import NDArray

    from kuchka.quantities.base import UnitDef

__all__: list[str] = []


_DTYPE = np.float64
"""The type of every sample an array holds."""


_NUMBERS = "iuf"
"""The `dtype.kind` of the inputs that are real numbers: integers and floats."""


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
