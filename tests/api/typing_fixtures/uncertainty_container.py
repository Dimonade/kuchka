"""Not a pytest file directly-- run through mypy and pyright, like `should_fail.py`.

The static contract of `kuchka.uncertainty.Uncertain` as a container: it holds a
quantity and its uncertainty, which is of the same quantity type, and for a point on a
scale of the type of a difference.
The checkers read each type from the arguments, and refuse an uncertainty of another
type.
"""

from typing import Any
from typing import TypeVar
from typing import assert_type

from kuchka import Ampere
from kuchka import Angle
from kuchka import Celsius
from kuchka import DecibelMilliwatt
from kuchka import DeltaCelsius
from kuchka import Millivolt
from kuchka import PowerLevel
from kuchka import Temperature
from kuchka import TemperatureDelta
from kuchka import Time
from kuchka import Volt
from kuchka import Voltage
from kuchka.quantities import Instant
from kuchka.quantities import LogarithmicRatio
from kuchka.quantities.base import ScalarQuantity
from kuchka.quantities.base.units import AffineUnitDef
from kuchka.quantities.base.units import LogarithmicUnitDef
from kuchka.quantities.base.units import ReferencedLogarithmicUnitDef
from kuchka.quantities.base.units import UnitDef
from kuchka.uncertainty import Uncertain
from kuchka.uncertainty import plus_minus
from kuchka.units import BEL
from kuchka.units import CELSIUS
from kuchka.units import DECIBEL
from kuchka.units import DECIBEL_MILLIWATT
from kuchka.units import DEGREE
from kuchka.units import FAHRENHEIT
from kuchka.units import INSTANT_SECOND
from kuchka.units import MILLIVOLT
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
supply.unit = MILLIVOLT  # type: ignore[assignment]  # ty: ignore[invalid-assignment]

# Display unit, unit conversion, auto_scale, and format_parts preserve Q and unit shape.
tx = plus_minus(DecibelMilliwatt(20), Decibel(0.5))
assert_type(supply.unit, UnitDef)
assert_type(room.unit, AffineUnitDef)
assert_type(stamp.unit, AffineUnitDef)
assert_type(heading.unit, UnitDef)
assert_type(level.unit, LogarithmicUnitDef)
assert_type(tx.unit, ReferencedLogarithmicUnitDef)
assert_type(supply.to(MILLIVOLT), Uncertain[Voltage])
assert_type(room.to(FAHRENHEIT), Uncertain[Temperature])
assert_type(stamp.to(INSTANT_SECOND), Uncertain[Instant])
assert_type(heading.to(DEGREE), Uncertain[Angle])
assert_type(level.to(BEL), Uncertain[LogarithmicRatio])
assert_type(tx.to(DECIBEL_MILLIWATT), Uncertain[PowerLevel])
assert_type(supply.auto_scale(), Uncertain[Voltage])
assert_type(room.auto_scale(), Uncertain[Temperature])
assert_type(supply.format_parts(), tuple[str, str])
assert_type(supply.format_parts(".2f"), tuple[str, str])

_G = TypeVar("_G", bound=ScalarQuantity[Any])


def generic_symbol(item: Uncertain[_G]) -> tuple[str, Uncertain[_G]]:
    return item.unit.symbol, item.auto_scale()


assert_type(generic_symbol(supply), tuple[str, Uncertain[Voltage]])


# Converting to a wrong unit kind, or formatting with a non-str, fails.
_linear_to_affine = supply.to(CELSIUS)  # type: ignore[arg-type]  # ty: ignore[invalid-argument-type]
_affine_to_linear = room.to(MILLIVOLT)  # type: ignore[arg-type]  # ty: ignore[invalid-argument-type]
_ratio_to_referenced = level.to(DECIBEL_MILLIWATT)  # type: ignore[arg-type]  # ty: ignore[invalid-argument-type]
_referenced_to_ratio = tx.to(DECIBEL)  # type: ignore[arg-type]  # ty: ignore[invalid-argument-type]
_unit_by_name = supply.to("mV")  # type: ignore[arg-type]  # ty: ignore[invalid-argument-type]
_bad_spec = supply.format_parts(2)  # type: ignore[arg-type]  # ty: ignore[invalid-argument-type]
