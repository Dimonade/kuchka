"""Geometric vectors of quantities: a position, a force, a field with its axes together.

    from kuchka import Metre
    from kuchka import Vector3

    stage = Vector3(Metre(3), Metre(4), Metre(0))
    stage.norm()

A stage position, a force on a body, or a field has a direction, and carrying three
separate quantities invites an axis swapped on the way and a norm written out by hand.
A `Vector2` or `Vector3` holds the components as quantities of one type, so the three
stay together, in the same unit, and the norm is a quantity of that type.

The components are exact, so a sum, a difference, and a scaling by a number are exact.
The products with a quantity (`Vector3[Length] / Time` is a `Vector3[Velocity]`), the
`dot` product, the `cross` product, and `norm_squared()` are exact too.
The norm is exact where its root is, as `Voltage` is for `VoltageSquared.sqrt()`, and
otherwise it is evaluated in `Decimal` at the active context precision.
That one approximation is why `v.norm() ** 2 == v.norm_squared()` needs `is_close`, and
why `is_close` compares the squares and never takes a root.

The types a vector has products for are the ones of a physical vector (a length, a
velocity, a force, a field), and the pairs that are declared are the pairs the registry
has a result for, so what a type checker infers is what runs and any other pair is
refused by both.
The cross product is not the product of two quantities, since a `Length` times a `Force`
is an energy and their cross product is a torque, so each pair that has one is listed.

A vector holds linear quantities, the ones that add, subtract, and scale: a `Length`, a
`Velocity`, a `Force`, a `MagneticFluxDensity`.
A `Temperature` is a point on a scale, an `Angle` is a point on a circle, and a level in
decibels is a ratio, so none of them has a sum of components that means a vector, and
a checker reports `Vector3(Celsius(1), Celsius(2), Celsius(3))` before the program runs.

Examples
--------
>>> from kuchka import Metre
>>> stage = Vector3(Metre(3), Metre(4), Metre(0))
>>> stage.norm()
5 m
>>> stage + Vector3(Metre(1), Metre(1), Metre(1))
Vector3(4 m, 5 m, 1 m)
>>> from kuchka import Newton, Second
>>> stage / Second(2)
Vector3(1.5 m/s, 2 m/s, 0 m/s)
>>> lever = Vector3(Metre(1), Metre(0), Metre(0))
>>> lever.cross(Vector3(Newton(0), Newton(1), Newton(0)))
Vector3(0 N·m, 0 N·m, 1 N·m)

"""

from kuchka.vectors.vector2 import Vector2
from kuchka.vectors.vector3 import Vector3

__all__ = ["Vector2", "Vector3"]
