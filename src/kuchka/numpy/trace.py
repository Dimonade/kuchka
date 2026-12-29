"""`Trace`: an array on an exact time grid."""

from __future__ import annotations

import math
import operator
from fractions import Fraction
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

from kuchka.errors import GridMismatchError
from kuchka.errors import InvalidMeasurementError
from kuchka.internal.numpy_boundary import ElementwiseContainer
from kuchka.internal.typing import override
from kuchka.numeric import Numeric
from kuchka.quantities.base import LinearQuantity
from kuchka.quantities.base.linear import _LinearT
from kuchka.quantities.proportion import Proportion
from kuchka.quantities.temporal import SampleRate
from kuchka.quantities.temporal import SamplingPeriod
from kuchka.quantities.temporal import Time

if TYPE_CHECKING:
    from collections.abc import Callable

    from numpy.typing import NDArray

    from kuchka.quantities.base import UnitDef
from kuchka.numpy._base import _COMPARED
from kuchka.numpy._trace_operators import _TraceOperators
from kuchka.numpy.quantity_array import QuantityArray

__all__: list[str] = []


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


class Trace(ElementwiseContainer, _TraceOperators[_LinearT], Generic[_LinearT]):
    """A uniformly sampled record: the samples, and the exact times they were taken.

    The samples are a `QuantityArray`, in floating point.
    The grid is three exact values: the start, the sampling period, and the number of
    samples, so the time of a sample is exact however long the record is.

    Build one with `at_rate` or `at_interval`.
    Traces of one quantity on one grid add and subtract, and a trace takes an offset
    of its quantity.
    With one value on the other side, a number or a quantity, it multiplies,
    divides, and takes powers as an array does.
    Arithmetic between samples goes through `samples` and `with_samples`, which
    keeps the grid.

    It has no comparisons, truth value, hash, or iteration: compare `samples`.

    Examples
    --------
    An oscilloscope capture at 1 MSa/s that starts 2 us before its trigger:

    >>> from kuchka.numpy import QuantityArray
    >>> from kuchka.numpy import Trace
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
        >>> from kuchka.numpy import QuantityArray
        >>> from kuchka.numpy import Trace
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
        >>> from kuchka.numpy import QuantityArray
        >>> from kuchka.numpy import Trace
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
        values: NDArray[np.floating[Any]]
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
        >>> from kuchka.numpy import QuantityArray
        >>> from kuchka.numpy import Trace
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

    @override
    def _operate(self, method: str, other: object) -> Any:  # noqa: ANN401
        """Return a product, a quotient, or a power, sample by sample, on this grid.

        A trace takes what an array takes with a single value on the other side, and
        the registry types the result, so `trace / Ohm(0.1)` is a trace of currents.
        """
        if method == "__pow__":
            return self._on_grid(self._samples ** cast("Any", other))
        if isinstance(other, (Trace, *_SEQUENCES)):
            msg = (
                "a trace takes one value on the other side, not samples: do the "
                "arithmetic on `samples`, and keep the grid with `with_samples`."
            )
            raise TypeError(msg)
        if not isinstance(
            other, LinearQuantity | Proportion | Numeric | np.integer | np.floating
        ):
            return NotImplemented
        mine, theirs = cast("Any", self._samples), cast("Any", other)
        divides = method in {"__truediv__", "__rtruediv__"}
        apply = operator.truediv if divides else operator.mul
        reflected = method in {"__rmul__", "__rtruediv__"}
        return self._on_grid(apply(theirs, mine) if reflected else apply(mine, theirs))

    def _on_grid(self, result: object) -> Any:  # noqa: ANN401
        """Return the samples of a result as a trace on this grid."""
        if not isinstance(result, QuantityArray):
            msg = (
                "the result is a plain number for each sample, which a trace does "
                "not hold: do the arithmetic on `samples`."
            )
            raise TypeError(msg)
        return self._make(result, self._rate, self._period, self._start)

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
