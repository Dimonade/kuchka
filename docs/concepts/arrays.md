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
rail.peak_to_peak()  # 16.999999999999904 mV
rail.float_in(VOLT).tolist()  # [3.297, 3.31, 3.293, 3.3]
```

The array shows in the unit it was built with, and so do its samples and reductions.
`to(unit)` changes what is shown and copies nothing.

Numbers leave through `float_in(unit)` and `canonical`.
The array is no sequence and no NumPy array: iterating it, `np.asarray`, and NumPy functions raise, because each would make one object per sample or drop the unit.

```python
import numpy as np

np.median(rail)  # raises TypeError
np.median(rail.float_in(VOLT))  # median of plain volts
```

A plain array of numbers takes no unit by arithmetic either: `samples * Volt(1)` raises, and `QuantityArray.of` is the way in.

## Masks

A comparison with a quantity of the same type gives a boolean mask, which indexes the array:

```python
from kuchka import Millivolt

high = rail > Millivolt(3299)
rail[high]  # QuantityArray(Voltage, [3310, 3300] mV)
bool((rail > Millivolt(3305)).any())  # True
```

## Where precision changes

Inside, the samples are `float64` in the canonical unit, and nothing is exact.

- On the way in, a conversion rounds once where the scale of the unit, or its reciprocal, is a whole number that a float holds, such as a prefix up to `10**22`. It rounds twice otherwise, as for inches.
- A sample or a reduction comes out as a quantity at the shortest decimal form of its float.
- A comparison rounds the quantity on the other side to the nearest float.
- Arithmetic inside a reduction keeps the rounding of the floats, which shows in a difference such as `peak_to_peak`. Format the result to the digits a report needs, as in `f"{ripple:.1f}"`.

Two conversions can differ in the last bit, so compare measurements with `is_close` and a tolerance:

```python
rail.is_close(
    Millivolt(3300), tolerance=Millivolt(5)
).tolist()  # [True, False, False, True]
```

## Borrowing a buffer

`QuantityArray.of` copies.
With `copy=False` it borrows a `float64` array whose unit has a scale of one, and the owner of that array can still change it.
NaN and infinity are refused on the way in; `allow_nonfinite=True` keeps them and skips the scan, which is the larger part of a borrowed ingestion.
