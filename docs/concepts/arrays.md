# Array quantities

A `QuantityArray[Q]` holds many readings of one quantity, and a `Trace[Q]` adds the times they were taken: the capture of an oscilloscope, a digitizer, or a profiler.
Both live in `kuchka.numpy` and need the `numpy` extra:

```sh
pip install "kuchka[numpy]"
```

`import kuchka` imports no NumPy.
[Operations by shape](operations.md) lists what every operator, method, and NumPy function gives, beside the scalars and the vectors.

## In and out

The quantity type and the unit of the samples are both given:

```python
from kuchka import Millivolt
from kuchka import Voltage
from kuchka.numpy import QuantityArray
from kuchka.units import MILLIVOLT
from kuchka.units import VOLT

rail = QuantityArray.of(Voltage, [3297, 3310, 3293, 3300], MILLIVOLT)
rail  # QuantityArray(Voltage, [3297, 3310, 3293, 3300] mV)
rail[1]  # 3310 mV
rail.mean()  # 3300 mV
rail.peak_to_peak()  # 17 mV
rail.float_in(VOLT).tolist()  # [3.297, 3.31, 3.293, 3.3]
```

`from_canonical` takes samples in the canonical unit of the type, `to(unit)` converts, and `float_in(unit)` hands out plain numbers.

## The float boundary

A scalar quantity is exact.
An array is `float64` in the unit its samples were given in, and precision changes at these crossings only:

- **A conversion to another unit**, by `to`, `float_in`, or `canonical`, rounds each sample. It rounds once where the ratio of the two units, or its reciprocal, is a whole number, and twice otherwise.
- **Arithmetic and reductions** round as floats do, and the quantity that comes out is the shortest decimal form of the float: the peak-to-peak of `[0.1, 0.4]` mV is `0.30000000000000004 mV`. Format a result to the digits a report needs, as in `f"{ripple:.1f}"`.
- **The time grid of a trace** is exact and never a float, until `times()` rounds each time once for a plot.

Nothing is converted on the way in, so a sample reads back as the quantity it was.
A comparison converts the quantity on the other side into the unit of the array, exactly, and rounds once, so `==` and `<=` agree with the scalars in whichever unit the quantity is written.
An integer beyond `2**53` is the exception, since a float does not hold it.

Compare computed values with a tolerance:

```python
rail.is_close(
    Millivolt(3300), tolerance=Millivolt(5)
).tolist()  # [True, False, False, True]
```

## Arithmetic

```python
from kuchka import Current
from kuchka.units import AMPERE

current = QuantityArray.of(Current, [2, 2, 2, 2], AMPERE)
dissipated = rail * current  # QuantityArray(Power, [6.594, 6.62, 6.586, 6.6] W)
load = rail / current  # a QuantityArray[Resistance]
sag = rail - rail.max()  # QuantityArray(Voltage, [-13, 0, -17, -10] mV)
```

- `+`, `-`, unary `-`, and `abs` keep the type and the unit of the left operand, between arrays of one quantity or with one quantity of it.
- `*`, `/`, and `**` (2, 3, or 4) have the type the scalars have, with an array, a quantity, a number, or a `Proportion` on the other side.
- There is no `//`, `%`, or `divmod`: on floats a sample on a step boundary can land one step off, as `0.3 // 0.1` is 2.
- Two arrays have to be of one length, nothing broadcasts, and a plain NumPy array is no operand.

A result that leaves the floats raises `InvalidMeasurementError`, and a zero among divisors raises `DivisionByZeroError`.

`QuantityArray` and `UncertainArray` both require a literal `2`, `3`, or `4` in checked code, and only when that power has a registered result type.
For example, `rail ** 2` gives an array of `VoltageSquared`, but `rail ** 3` and `rail ** exponent` with an arbitrary `int` are refused by the checker.
At runtime an `int` whose value is a supported exponent works; the typing rule keeps an unknown exponent from hiding an unsupported one.

## Masks

A comparison with a quantity of the same type gives a boolean mask, which indexes the array:

```python
high = rail > Millivolt(3299)
rail[high]  # QuantityArray(Voltage, [3310, 3300] mV)
bool((rail > Millivolt(3305)).any())  # True
```

A **mask** is an array of `True` and `False`, one for each sample.
`rail[1:3]` is a view, which shares the buffer, and `rail[high]` is a copy.

## Samples that are not finite

A NaN or an infinity is refused on the way in.
`allow_nonfinite=True` keeps them, for a log with dropouts, and then every comparison, `is_close`, and reduction raises: a mask cannot say anything about a dropout, and a limit check must not pass over one.
Leave them out first:

```python
log = QuantityArray.of(Voltage, [3.3, float("nan")], VOLT, allow_nonfinite=True)
log[log.isfinite()]  # QuantityArray(Voltage, [3.3] V)
```

Arithmetic carries a NaN through, and raises where a result is undefined, such as infinity minus infinity.

## Read-only and borrowed buffers

The buffer of an array is read-only, and so is every view of it.
`QuantityArray.of` copies.
With `copy=False` it borrows a `float64` array: nothing is copied, the array cannot write to it, and **the owner still can**, so a check made before a change does not hold after it.
The scan for NaN and infinity is the larger part of a borrowed ingestion, and `allow_nonfinite=True` skips it.

## Why NumPy cannot take an array

`np.asarray(rail)`, a NumPy function, and a ufunc all raise `TypeError`.
Each would either drop the unit or build one quantity object for each sample, and both look right while they are wrong.
The way out is named: `float_in(unit)` says which numbers are wanted.

```python
import numpy as np

np.median(rail.float_in(VOLT))  # median of plain volts
```

For the same reason `samples * Volt(1)` raises: `QuantityArray.of` is how numbers get a unit.
NumPy functions other than operators and ufuncs, such as `np.dot` and `np.where`, treat a single quantity as any Python object and can build an array of objects.

## Traces

A `Trace` is an array on a uniform time grid: a start, a sampling period, and the number of samples, all exact.

```python
from kuchka import MegasamplePerSecond
from kuchka import Microsecond
from kuchka.numpy import Trace

edge = Trace.at_rate(rail, MegasamplePerSecond(1), start=Microsecond(-2))
edge.time_at(2)  # 0 µs
edge.index_at(Microsecond(1))  # 3
edge.between(
    Microsecond(-1), Microsecond(1)
).samples  # QuantityArray(Voltage, [3310, 3293] mV)
edge[::2].sample_rate  # 500000 Sa/s
```

- `index_at` refuses a time between two samples unless `rounding` says what to take, and raises `IndexError` outside the record.
- `between` takes the half-open window, which has to lie inside the record.
- A slice with a step keeps every `k`-th sample with no filter against aliasing.
- Traces add and subtract on one grid, else `GridMismatchError`; they take an offset of their quantity.
- With one value on the other side, a number or a quantity, a trace multiplies, divides, and takes powers as an array does: `edge / Ohm(10)` is a trace of currents.
    A result that would be plain numbers, such as hertz times seconds, stays with `samples`.
- A trace has no comparisons or reductions: use `samples`. Put a result back on the grid with `with_samples`, as in `edge.with_samples(edge.samples * current)`.

## What an array does not do

`QuantityArray` and `Trace` do not carry uncertainty.
For samples with a standard uncertainty, import `UncertainArray` from `kuchka.numpy.uncertain_array`.

Complex samples and FFTs, filtering, resampling, interpolation, irregular sampling, more than one dimension, arrays of vectors, a wire form, and pandas or SciPy wrappers are not part of it.
For signal processing, take `float_in(unit)`, work on the numbers, and give the result its unit again with `QuantityArray.of` and `with_samples`.
