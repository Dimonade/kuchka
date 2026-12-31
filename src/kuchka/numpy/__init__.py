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

The array is floating point where a scalar is exact.
The concept page on array quantities says where precision changes.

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

from typing import TYPE_CHECKING

from kuchka.numpy.quantity_array import QuantityArray
from kuchka.numpy.trace import Rounding
from kuchka.numpy.trace import Trace

if TYPE_CHECKING:
    from kuchka.numpy.uncertain_array import UncertainArray
else:

    def __getattr__(name: str) -> object:
        """Load `UncertainArray` on first use, so arrays alone load no uncertainty."""
        if name != "UncertainArray":
            msg = f"module {__name__!r} has no attribute {name!r}"
            raise AttributeError(msg)
        from kuchka.numpy.uncertain_array import UncertainArray  # noqa: PLC0415

        return UncertainArray


__all__ = ["QuantityArray", "Rounding", "Trace", "UncertainArray"]
