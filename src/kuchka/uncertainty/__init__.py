"""A measurement with its standard uncertainty: `Uncertain[Q]`.

    from kuchka import Millivolt
    from kuchka import Volt
    from kuchka.uncertainty import plus_minus

    reading = plus_minus(Volt(5), Millivolt(10))

An instrument reading is a value and how far to trust it.
`Uncertain[Q]` holds both, as quantities of one type, so the unit of the value and the
unit of its uncertainty cannot be mixed up, and the bounds of the value are a call away.
A quantity that needs no uncertainty stays a `Q`, and nothing here changes it: an
`Uncertain` is a separate type, not a kind of quantity, so a function that takes a
`Voltage` does not take an `Uncertain[Voltage]`, and leaving the uncertainty behind is
the written `.nominal`.

What the uncertainty is
-----------------------
A *standard uncertainty*, one standard deviation in the sense of the GUM (JCGM 100),
of this value on its own. A limit from a specification is converted to one before it is
given.
It is a quantity of the type of a difference of `Q`, never negative, and it can be zero.

Arithmetic and comparison
-------------------------
The propagation is first order and takes every operand as independent, two uses of one
variable included: `x - x` has `sqrt(2)` times the uncertainty of `x`.
What `Q` refuses is refused here, and so is a product that cancels to a plain number.
An `Uncertain` has no order: a check states the bound it compares, as in
`reading.upper_bound(k=2) < limit`.

Containers
----------
`plus_minus` of a `Vector2` or `Vector3` gives an `UncertainVector2` or
`UncertainVector3`.
Samples are an `UncertainArray`, imported from `kuchka.numpy.uncertain_array`, whose
`sum` and `mean` take `correlated`, since an error the samples share does not average
out.

Examples
--------
>>> from kuchka import Ampere
>>> from kuchka import Milliampere
>>> from kuchka import Millivolt
>>> from kuchka import Volt
>>> from kuchka.uncertainty import plus_minus
>>> reading = plus_minus(Volt(5), Millivolt(10))
>>> reading
5.000 ± 0.010 V
>>> reading.nominal
5 V
>>> reading.uncertainty
10 mV
>>> reading.lower_bound()
4.99 V
>>> reading.upper_bound(k=2)
5.02 V
>>> plus_minus(Volt(4), Millivolt(30)) * plus_minus(Ampere(1), Milliampere(10))
4.000 ± 0.050 W

The uncertainty of a point is a difference, shown in steps of the point's unit:

>>> from kuchka import Celsius
>>> from kuchka import DeltaCelsius
>>> plus_minus(Celsius(20), DeltaCelsius(0.5))
20.00 ± 0.50 °C

An uncertainty is a quantity of the right type, and is not negative:

>>> plus_minus(Volt(5), Millivolt(-10))  # doctest: +ELLIPSIS
Traceback (most recent call last):
...
kuchka.errors.InvalidMeasurementError: the uncertainty must not be negative, ...

"""

from kuchka.uncertainty._scalar import Uncertain
from kuchka.uncertainty._scalar import plus_minus
from kuchka.uncertainty._vectors import UncertainVector2
from kuchka.uncertainty._vectors import UncertainVector3

__all__ = ["Uncertain", "UncertainVector2", "UncertainVector3", "plus_minus"]
