# Array quantities

A `QuantityArray[Q]` holds many readings of one quantity: the capture of an oscilloscope, a digitizer, or a profiler.
It lives in `kuchka.numpy` and needs the `numpy` extra:

```sh
pip install "kuchka[numpy]"
```

`import kuchka` imports no NumPy.

## In and out

The quantity type and the unit of the samples are both given:

```python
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

The array shows in the unit it was built with, and so do its samples and reductions.
The samples are stored in that unit; `to(unit)` converts them.

Numbers leave through `float_in(unit)` and `canonical`.
The array is no sequence and no NumPy array: iterating it, `np.asarray`, and NumPy functions raise, because each would make one object per sample or drop the unit.

```python
import numpy as np

np.median(rail)  # raises TypeError
np.median(rail.float_in(VOLT))  # median of plain volts
```

A plain array of numbers takes no unit by arithmetic either: `samples * Volt(1)` raises, and `QuantityArray.of` is the way in.

## Arithmetic

Arrays have the algebra of their quantities, element by element:

```python
from kuchka import Current
from kuchka.units import AMPERE

current = QuantityArray.of(Current, [2, 2, 2, 2], AMPERE)
dissipated = rail * current  # QuantityArray(Power, [6.594, 6.62, 6.586, 6.6] W)
load = rail / current  # a QuantityArray[Resistance]
sag = rail - rail.max()  # QuantityArray(Voltage, [-13, 0, -17, -10] mV)
```

- There is no `//`, `%`, or `divmod`: on floats a sample on a step boundary can land one step off, as `0.3 // 0.1` is 2.
- `+`, `-`, unary `-`, and `abs` keep the type and the unit of the left operand, between arrays of one quantity or with one quantity of it.
- `*`, `/`, and `**` (2, 3, or 4) have the type the scalars have, with an array, a quantity, a number, or a `Proportion` on the other side. A pair that the scalars refuse is refused.
- A dimensionless result is what it is for the scalars, so a ratio of two voltages is a `QuantityArray[Proportion]`.
- Two arrays have to be of one length. Nothing broadcasts, and a plain NumPy array is no operand.

A result that leaves the floats raises `InvalidMeasurementError`, and a zero among divisors raises `DivisionByZeroError`.
A NaN kept with `allow_nonfinite=True` propagates.

## Masks

A comparison with a quantity of the same type gives a boolean mask, which indexes the array:

```python
from kuchka import Millivolt

high = rail > Millivolt(3299)
rail[high]  # QuantityArray(Voltage, [3310, 3300] mV)
bool((rail > Millivolt(3305)).any())  # True
```

## Where precision changes

The samples are `float64` in the unit they were given in.

- Nothing is converted on the way in. A sample reads back as the quantity it was, and `==`, `<=`, and the other comparisons with a quantity agree with the scalars, whichever unit the quantity is written in. Integers beyond `2**53` are the exception, since a float does not hold them.
- `to` and `float_in` in a unit of another scale round each sample.
- Arithmetic and reductions round as floats do, which the quantity shows. Format a result to the digits a report needs, as in `f"{ripple:.1f}"`.
- Two arrays meet in the finer of their two units for a comparison.

Compare computed values with `is_close` and a tolerance:

```python
rail.is_close(
    Millivolt(3300), tolerance=Millivolt(5)
).tolist()  # [True, False, False, True]
```

The first design of the array stored samples in the canonical unit of the quantity.
It divided them in binary on the way in, while a scalar converts exactly and rounds once, so a sample sitting on a limit could compare as beyond it.

## Samples that are not finite

A NaN or an infinity is refused on the way in.
`allow_nonfinite=True` keeps them, for a log with dropouts, and then every comparison, `is_close`, and reduction raises: a mask cannot say anything about a dropout, and a limit check must not pass over one.
Leave them out first:

```python
log = QuantityArray.of(Voltage, [3.3, float("nan")], VOLT, allow_nonfinite=True)
log[log.isfinite()]  # QuantityArray(Voltage, [3.3] V)
```

Arithmetic carries a NaN through.

## What NumPy still does with a single quantity

Operators and universal functions between a quantity and an array of numbers raise.
Other NumPy functions, such as `np.dot`, `np.where`, and `np.full`, treat a quantity as any Python object, and can build an array of objects.

## Traces

A `Trace` is an array with the times its samples were taken: a start, a sampling period, and their number, all must be exact.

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
- Traces add and subtract on one grid, else `GridMismatchError`; they take an offset of their quantity and scale by a number or a `Proportion`.
- A trace has no comparisons: compare `samples`. Put a result back on the grid with `with_samples`, as in `edge.with_samples(edge.samples * current)`.

## Borrowing a buffer

`QuantityArray.of` copies.
With `copy=False` it borrows a `float64` array, and the owner of that array can still change it.
The scan for NaN and infinity is the larger part of a borrowed ingestion.
