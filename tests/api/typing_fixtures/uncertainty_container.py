"""Not a pytest file directly-- run through mypy and pyright, like `should_fail.py`.

The static contract of `kuchka.uncertainty.Uncertain` as a container: it holds a
quantity and its uncertainty, which is of the same quantity type, and for a point on a
scale of the type of a difference.
The checkers read each type from the arguments, and refuse an uncertainty of another
type.
"""

from typing import assert_type

from kuchka import Ampere
from kuchka import Angle
from kuchka import Celsius
from kuchka import DeltaCelsius
from kuchka import Millivolt
from kuchka import Temperature
from kuchka import TemperatureDelta
from kuchka import Time
from kuchka import Volt
from kuchka import Voltage
from kuchka.quantities import Instant
from kuchka.quantities import LogarithmicRatio
from kuchka.uncertainty import Uncertain
from kuchka.uncertainty import plus_minus
from kuchka.units import Decibel
from kuchka.units import Degree
from kuchka.units import Millisecond
from kuchka.units import Second

# A linear quantity is read from both arguments.
supply = plus_minus(Volt(5), Millivolt(10))
assert_type(supply, Uncertain[Voltage])
assert_type(supply.nominal, Voltage)
assert_type(supply.uncertainty, Voltage)
assert_type(supply.lower_bound(), Voltage)
assert_type(supply.upper_bound(k=2), Voltage)
built = Uncertain(Volt(5), Millivolt(10))
assert_type(built, Uncertain[Voltage])

# A point on a scale has the type of a difference as its uncertainty.
room = plus_minus(Celsius(20), DeltaCelsius(0.5))
assert_type(room, Uncertain[Temperature])
assert_type(room.nominal, Temperature)
assert_type(room.uncertainty, TemperatureDelta)
assert_type(room.upper_bound(), Temperature)
room_built = Uncertain(Celsius(20), DeltaCelsius(0.5))
assert_type(room_built, Uncertain[Temperature])
assert_type(room_built.uncertainty, TemperatureDelta)

# An instant has a duration.
stamp = plus_minus(Second(5).to_instant(), Millisecond(2))
assert_type(stamp, Uncertain[Instant])
assert_type(stamp.uncertainty, Time)
assert_type(stamp.lower_bound(), Instant)

# A modular and a logarithmic quantity are their own uncertainty types.
heading = plus_minus(Degree(90), Degree(1))
assert_type(heading, Uncertain[Angle])
assert_type(heading.uncertainty, Angle)
level = plus_minus(Decibel(3), Decibel(0.1))
assert_type(level, Uncertain[LogarithmicRatio])
assert_type(level.uncertainty, LogarithmicRatio)

# An uncertainty is of the type of the value, or of its difference type for a point.
_other_quantity = plus_minus(Volt(5), Ampere(1))  # type: ignore[type-var]  # ty: ignore[no-matching-overload]
_other_in_the_constructor = Uncertain(Volt(5), Ampere(1))  # type: ignore[type-var]  # ty: ignore[no-matching-overload]
_difference_for_a_linear = plus_minus(Volt(5), DeltaCelsius(1))  # type: ignore[type-var]  # ty: ignore[no-matching-overload]
_point_for_a_point = plus_minus(Celsius(20), Celsius(1))  # type: ignore[call-overload]  # ty: ignore[no-matching-overload]
_point_for_an_instant = plus_minus(Second(5).to_instant(), Second(1).to_instant())  # type: ignore[call-overload]  # ty: ignore[no-matching-overload]
_plain_number = plus_minus(Volt(5), 0.01)  # type: ignore[call-overload]  # ty: ignore[no-matching-overload]
_plain_nominal = plus_minus(5, Volt(1))  # type: ignore[call-overload]  # ty: ignore[no-matching-overload]

# The uncertainty of a value cannot be assigned.
supply.uncertainty = Volt(1)  # type: ignore[assignment]  # ty: ignore[invalid-assignment]
supply.nominal = Volt(1)  # type: ignore[misc]  # ty: ignore[invalid-assignment]
