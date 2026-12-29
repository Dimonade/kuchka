"""The reductions of an array, each a quantity or an index."""

from __future__ import annotations

from typing import TYPE_CHECKING
from typing import Any

try:
    import numpy as np
except ImportError as exc:  # pragma: no cover -- the module is for installs with numpy
    msg = "Install kuchka[numpy] to use array quantities"
    raise ImportError(msg) from exc

from kuchka.errors import InvalidMeasurementError
from kuchka.quantities.base.linear import _LinearT

if TYPE_CHECKING:
    from collections.abc import Callable

    from numpy.typing import NDArray

from kuchka.numpy._base import _ArrayBase
from kuchka.numpy._buffers import _require_finite

__all__: list[str] = []


class _Reductions(_ArrayBase[_LinearT]):
    """The reductions of `QuantityArray`."""

    __slots__ = ()

    def min(self) -> _LinearT:
        """Return the smallest sample.

        Every reduction returns a quantity in the unit of the array.
        It raises `InvalidMeasurementError` for an empty array, and where the result
        is not finite.

        Examples
        --------
        >>> from kuchka.numpy import QuantityArray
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
        >>> from kuchka.numpy import QuantityArray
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
