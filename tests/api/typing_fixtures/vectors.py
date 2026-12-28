"""Vectors that a type checker must accept and the lines it must reject.

Each line that ends in `# type: ignore` is wrong, and the checker has to say so;
`warn_unused_ignores` turns a line that is accepted into an error.
"""

from kuchka import Area
from kuchka import Celsius
from kuchka import Energy
from kuchka import Force
from kuchka import Kilogram
from kuchka import Length
from kuchka import Metre
from kuchka import MetrePerSecond
from kuchka import Newton
from kuchka import Second
from kuchka import Torque
from kuchka import Vector2
from kuchka import Vector3
from kuchka import Velocity
from kuchka.units import METRE

# What is accepted, and what it is.
position: Vector3[Length] = Vector3(Metre(1), Metre(2), Metre(0))
plane: Vector2[Length] = Vector2.of(Length, (1, 2), METRE)
zero: Vector3[Length] = Vector3.zero(Length)
doubled: Vector3[Length] = position * 2
halved: Vector3[Length] = position / 2
negated: Vector3[Length] = -position
moved: Vector3[Length] = position + zero
reach: Length = position.norm()
close: bool = position.is_close(zero, tolerance=Metre(1))
x, y, z = position
force: Vector3[Force] = Vector3(Newton(1), Newton(2), Newton(3))
speed: Vector3[Velocity] = position / Second(2)
back: Vector3[Length] = speed * Second(2)
flipped: Vector3[Length] = Second(2) * speed
work: Energy = Vector3(Newton(1), Newton(0), Newton(0)).dot(position)
turning: Vector3[Torque] = position.cross(Vector3(Newton(0), Newton(1), Newton(0)))
square: Area = position.norm_squared()
turn: Torque = plane.cross_z(Vector2(Newton(0), Newton(1)))

# What is refused.
areas: Vector3[Area] = position * Metre(1)
Vector3(Metre(1), Second(1), Metre(0))  # type: ignore[type-var]  # ty: ignore[invalid-argument-type]
Second(1) / position  # type: ignore[operator]  # ty: ignore[unsupported-operator]
position * Celsius(1)  # type: ignore[operator]  # ty: ignore[unsupported-operator]
Vector3(Kilogram(1), Kilogram(1), Kilogram(1)) * Second(1)  # type: ignore[operator]  # ty: ignore[unsupported-operator]
Vector3(Newton(1), Newton(1), Newton(1)).cross(force)  # type: ignore[misc]  # ty: ignore[no-matching-overload]
force.cross(position)  # type: ignore[misc]  # ty: ignore[no-matching-overload]
position.dot(plane)  # type: ignore[call-overload]  # ty: ignore[no-matching-overload]
speeds = Vector3(MetrePerSecond(1), MetrePerSecond(1), MetrePerSecond(1))
wrong_square: Area = speeds.norm_squared()  # type: ignore[assignment]  # ty: ignore[invalid-assignment]
position + force  # type: ignore[operator]  # ty: ignore[unsupported-operator]
Vector3(Celsius(1), Celsius(2), Celsius(3))  # type: ignore[type-var]  # ty: ignore[invalid-argument-type]
Vector2(1, 2)  # type: ignore[type-var]  # ty: ignore[invalid-argument-type]
Vector3(Metre(1), Metre(2))  # type: ignore[call-arg]  # ty: ignore[missing-argument]
position + 2  # type: ignore[operator]  # ty: ignore[unsupported-operator]
position * Second(2)  # type: ignore[operator]  # ty: ignore[unsupported-operator]
_ = position < zero  # type: ignore[operator]  # ty: ignore[unsupported-operator]
position[0]  # type: ignore[index]  # ty: ignore[not-subscriptable]
position.x = Metre(1)  # type: ignore[misc]  # ty: ignore[invalid-assignment]
bad_close: bool = position.is_close(zero)  # type: ignore[call-arg]  # ty: ignore[missing-argument]
bad_tolerance: bool = position.is_close(zero, tolerance=2)  # type: ignore[arg-type]  # ty: ignore[invalid-argument-type]
wrong_type: Length = Vector3(Newton(1), Newton(2), Newton(3)).norm()  # type: ignore[assignment]  # ty: ignore[invalid-assignment]
mixed_arity: Vector3[Length] = Vector2(Metre(1), Metre(2))  # type: ignore[assignment]  # ty: ignore[invalid-assignment]
