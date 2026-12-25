"""Array quantities that a type checker must accept and the lines it must reject.

Each line that ends in `# type: ignore` is wrong, and the checker has to say so;
`warn_unused_ignores` turns a line that is accepted into an error.
"""

import numpy as np
from numpy.typing import NDArray

from kuchka import Ampere
from kuchka import Current
from kuchka import Temperature
from kuchka import Volt
from kuchka import Voltage
from kuchka.numpy import QuantityArray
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
lowest: Voltage = capture.min()
middle: Voltage = capture.mean()
ripple: Voltage = capture.peak_to_peak()
where: int = capture.argmax()
above: NDArray[np.bool_] = capture > Volt(1)
mirrored: NDArray[np.bool_] = Volt(1) < capture
same: NDArray[np.bool_] = capture == shown
near: NDArray[np.bool_] = capture.is_close(Volt(1), tolerance=Volt(1))


# What is wrong.
def takes_currents(currents: QuantityArray[Current]) -> None: ...


takes_currents(capture)  # type: ignore[arg-type]
current: Current = capture[0]  # type: ignore[assignment]
capture + capture  # type: ignore[operator]
wrong = capture > Ampere(1)  # type: ignore[operator]
capture.is_close(Volt(1), tolerance=Ampere(1))  # type: ignore[arg-type]
QuantityArray.from_canonical(Temperature, [1.0])  # type: ignore[type-var]
np.median(capture)  # type: ignore[call-overload]
