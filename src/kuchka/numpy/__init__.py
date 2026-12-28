"""Array quantities: many readings of one quantity in one NumPy buffer.

    from kuchka import Voltage
    from kuchka.numpy import QuantityArray
    from kuchka.units import MILLIVOLT

    capture = QuantityArray.of(Voltage, samples, MILLIVOLT)

A digitizer returns a hundred thousand samples, and one quantity object for each of
them does not hold up.
A `QuantityArray[Q]` keeps them as one buffer of `float64` in the unit they were given
in, with `Q` in its static type, so a voltage capture cannot be passed where currents
are expected.

Nothing is converted on the way in, so a sample reads back as the quantity it was:
3297.3 mV stays `Millivolt(3297.3)`, and compares equal to it in any unit.
Arithmetic is floating point, and rounds as floats do, so compare computed values
with `is_close`.
A conversion to a unit of another scale, with `to` or `float_in`, rounds each sample.

`import kuchka` imports no NumPy; this module does, so it is imported by name.

Examples
--------
>>> from kuchka import Voltage
>>> from kuchka.units import MILLIVOLT
>>> ripple = QuantityArray.of(Voltage, [3297, 3304, 3300], MILLIVOLT)
>>> ripple
QuantityArray(Voltage, [3297, 3304, 3300] mV)
>>> ripple[1]
3304 mV

"""

try:
    import numpy as np  # noqa: F401 -- the dependency is checked at the import
except ImportError as exc:  # pragma: no cover -- the package is for installs with numpy
    msg = "Install kuchka[numpy] to use array quantities"
    raise ImportError(msg) from exc

from kuchka.numpy.quantity_array import QuantityArray
from kuchka.numpy.trace import Rounding
from kuchka.numpy.trace import Trace

__all__ = ["QuantityArray", "Rounding", "Trace"]
