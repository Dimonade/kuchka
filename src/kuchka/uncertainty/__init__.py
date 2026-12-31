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
The uncertainty is a *standard uncertainty*, one standard deviation in the sense of
the GUM (JCGM 100), and it is the uncertainty of this value on its own.
A limit from a specification, such as the accuracy of a multimeter, is a bound and not
a standard uncertainty, so it is converted before it is given.

It is a quantity of the *uncertainty type* of `Q`: `Q` itself for a linear, modular, or
pure logarithmic quantity, and the type of a difference for a quantity that is a point
on a scale.
A `Temperature` has a `TemperatureDelta`, an `Instant` a `Time`, and a referenced
logarithmic level a `LogarithmicRatio`.
It is never negative, and it can be zero.

Bounds
------
`lower_bound(k)` and `upper_bound(k)` are the value minus and plus `k` standard
uncertainties.
For a normal distribution, `k=1` covers about 68% and `k=2` about 95%, so a check that
a value passes or fails chooses its `k`.

Propagation
-----------
Arithmetic propagates the standard uncertainty to first order, taking every operand as
independent of every other -- including two uses of the same variable, so `x - x` has
`sqrt(2)` times the uncertainty of `x` (and is never zero), and `x * x` has `sqrt(2)`
times the relative uncertainty where `x ** 2` has twice.
First-order linearisation assumes small uncertainties relative to curvature: for `a / b`
it becomes unreliable as the uncertainty of `b` approaches `abs(b)`, and for `abs(x)` or
even powers near zero (`abs(x)` not large compared with its uncertainty) the output is
no longer approximately Gaussian.
An exact quantity or number mixed with an `Uncertain` counts as having zero uncertainty.
Every operation that `Q` refuses (such as `abs`, `*`, `/`, and `**` on `Angle` or a
point on a scale) is refused for `Uncertain[Q]` as well, as is a product whose
dimensions cancel to a plain number (`Frequency * Time`), since an `Uncertain` always
holds a quantity.
Equality (`==`) and hashing are exact on the canonical `(nominal, uncertainty)`
`Fraction`s, while irrational square roots round at the active `Decimal` precision.

Comparing and reading
---------------------
An `Uncertain` has no order: a check states which bound it compares, as in
`reading.upper_bound(k=2) < limit`.
`value_in(unit)` and `float_in(unit)` return the value and the uncertainty together, and
`is_close` compares two records within one absolute tolerance.
Arithmetic with a NumPy array of plain numbers raises, since it would give an array of
objects with no type.

Vectors
-------
`plus_minus` of a `Vector2` or a `Vector3` gives an `UncertainVector2` or an
`UncertainVector3`, with `dot`, `norm`, `norm_squared` and the cross product, each with
its uncertainty.
The uncertainty is one vector, or one quantity for every component.

Arrays
------
`UncertainArray(samples, uncertainty)`, imported from `kuchka.numpy.uncertain_array`,
holds a `QuantityArray` with one uncertainty for every sample or one for all of them.
To combine exact samples with an uncertain gain or offset, start with
`UncertainArray.from_exact(samples)`, which adds zero uncertainty before the operation.
Its `sum` and `mean` take `correlated`, since an error the samples share, such as one
calibration, does not average out.

Display and unit conversion
---------------------------
Formatting follows the GUM: by default (`repr`, `str`, `""`, `"g"`), the uncertainty is
rounded once from its exact value to two significant digits and the nominal is rounded
once to the same decimal place (`5.000 ± 0.010 V`), both shown in the display unit of
`.nominal`.
`f"{reading:.1g}"` chooses a number of significant digits of the uncertainty, and
`f"{reading:.3f}"` chooses a fixed number of decimal places for both.
When the uncertainty is zero, `g` and `""` show the nominal at full positional precision
alongside `0` (`5 ± 0 V`).
`reading.unit`, `reading.to(unit)`, `reading.auto_scale()`, and
`reading.format_parts(spec)` work like their counterparts on `ScalarQuantity`.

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
