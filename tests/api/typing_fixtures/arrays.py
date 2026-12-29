"""Array quantities that a type checker must accept and the lines it must reject.

Each line that ends in `# type: ignore` is wrong, and the checker has to say so;
`warn_unused_ignores` turns a line that is accepted into an error.
"""

import numpy as np
from numpy.typing import NDArray

from kuchka import Ampere
from kuchka import Current
from kuchka import Hertz
from kuchka import Ohm
from kuchka import Power
from kuchka import Proportion
from kuchka import Resistance
from kuchka import SamplePerSecond
from kuchka import Second
from kuchka import Temperature
from kuchka import Time
from kuchka import Volt
from kuchka import Voltage
from kuchka import VoltageSquared
from kuchka.numpy import QuantityArray
from kuchka.numpy import Trace
from kuchka.units import MILLIVOLT
from kuchka.units import VOLT

# What is accepted, and what it is.
capture: QuantityArray[Voltage] = QuantityArray.of(Voltage, [1, 2], MILLIVOLT)
borrowed: QuantityArray[Voltage] = QuantityArray.from_canonical(
    Voltage, np.zeros(2), copy=False
)
shown: QuantityArray[Voltage] = capture.to(VOLT)
sample: Voltage = capture[0]
part: QuantityArray[Voltage] = capture[1:]
picked: QuantityArray[Voltage] = capture[capture.canonical > 0]
numbers: NDArray[np.float64] = capture.float_in(VOLT)
kind: type[Voltage] = capture.kind
size: int = len(capture) + capture.nbytes
currents: QuantityArray[Current] = QuantityArray.from_canonical(Current, [1.0])
lowest: Voltage = capture.min()
middle: Voltage = capture.mean()
ripple: Voltage = capture.peak_to_peak()
where: int = capture.argmax()
above: NDArray[np.bool_] = capture > Volt(1)
mirrored: NDArray[np.bool_] = Volt(1) < capture
same: NDArray[np.bool_] = capture == shown
near: NDArray[np.bool_] = capture.is_close(Volt(1), tolerance=Volt(1))
finite: NDArray[np.bool_] = capture.isfinite()
total: QuantityArray[Voltage] = capture + capture - Volt(1)
mirrored_total: QuantityArray[Voltage] = Volt(1) - abs(-capture)
power: QuantityArray[Power] = capture * currents
ohms: QuantityArray[Resistance] = capture / currents
squared: QuantityArray[VoltageSquared] = capture**2
doubled: QuantityArray[Voltage] = 2 * capture
scalar_first: QuantityArray[Power] = Volt(1) * currents
gain: QuantityArray[Proportion] = capture / capture


# What is wrong.
def takes_currents(currents: QuantityArray[Current]) -> None: ...


takes_currents(capture)  # type: ignore[arg-type]
current: Current = capture[0]  # type: ignore[assignment]
capture + currents  # type: ignore[operator]
capture + 1  # type: ignore[operator]
capture * capture.canonical  # type: ignore[operator]
wrong = capture > Ampere(1)  # type: ignore[operator]
capture.is_close(Volt(1), tolerance=Ampere(1))  # type: ignore[arg-type]
QuantityArray.from_canonical(Temperature, [1.0])  # type: ignore[type-var]
np.median(capture)  # type: ignore[call-overload]

# A trace: what is accepted, and what it is.
record: Trace[Voltage] = Trace.at_rate(capture, SamplePerSecond(10))
logged: Trace[Voltage] = Trace.at_interval(
    capture, Second(1).to_sampling_period(), start=Second(-1)
)
cut: Trace[Voltage] = record[1:].between(Second(0), Second(1))
first: Voltage = record[0]
at: Time = record.time_at(0)
found: int = record.index_at(at, rounding="floor")
combined: Trace[Voltage] = Volt(1) - record + logged * 2 - Volt(1)
multiplied: Trace[Power] = record.with_samples(record.samples * currents)
axis: QuantityArray[Time] = record.times()
drawn: Trace[Current] = record / Ohm(1)
dissipation: Trace[Power] = Ampere(1) * record
energy: Trace[VoltageSquared] = record**2

# And what is wrong.
amperes: Trace[Current] = record.with_samples(currents)
record + amperes  # type: ignore[operator]
record * record  # type: ignore[operator]
record.index_at(at, rounding="up")  # type: ignore[arg-type]
Trace.at_rate(capture, Hertz(1))  # type: ignore[arg-type]
Trace.at_interval(capture, Second(1))  # type: ignore[arg-type]
masked = record > Volt(1)  # type: ignore[operator]
