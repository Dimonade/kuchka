# Vectors

A stage position, a force on a body, and a field at a point have a direction, and three separate quantities for them invite an axis swapped on the way and a norm written out by hand.
A `Vector2` or `Vector3` holds the components as quantities of one type, so the axes stay together, in one unit, and the norm, the dot product, and the cross product come back as quantities of the right type.

```python
from kuchka import Length
from kuchka import Metre
from kuchka import Vector3

position = Vector3(Metre(3), Metre(4), Metre(0))
position.x  # 3 m
x, y, z = position
position.norm()  # 5 m
position + Vector3(Metre(1), Metre(1), Metre(1))  # Vector3(4 m, 5 m, 1 m)
-position * 2  # Vector3(-6 m, -8 m, 0 m)
```

A vector has a fixed number of axes, so there is no indexing and no length, and a vector of the type is `Vector3[Length]`.
It is immutable, hashable, equal to another by what the components measure and not by the unit they are shown in, and shown in the unit of its first component.
It has no truth value and no order, because a zero vector is a position and not an absence, and a position is not less than another.

## What a vector holds

A vector holds linear quantities, the ones that add, subtract, and scale: a `Length`, a `Velocity`, a `Force`, a `MagneticFluxDensity`.
The other shapes have no sum of components that means a vector, and a vector of them is a `TypeError` and a static error:

| Shape       | Example                          | Why it is not a vector                                  |
| ----------- | -------------------------------- | ------------------------------------------------------- |
| Affine      | `Temperature`, `Instant`         | a point on a scale, which has no sum with another point |
| Modular     | `Angle`                          | a point on a circle, which wraps                        |
| Logarithmic | `LogarithmicRatio`, `PowerLevel` | a level, which adds as a ratio and not as a magnitude   |

The components are quantities of one type, so `Vector3(Metre(1), Second(1), Metre(0))` is an error that names both types, and a type checker refuses it when it is written.

## The components are exact, and the norm is the one approximation

A component is an exact `Fraction`, so a sum, a difference, and a scaling by a number or a `Proportion` are exact.
The square of the norm is exact too, since it is a sum of squares:

```python
from kuchka import Metre
from kuchka import Vector2
from kuchka import Vector3

Vector2(Metre(3), Metre(4)).norm()  # 5 m, exact: the root of 25 is a whole number
stage = Vector3(Metre(1), Metre(2), Metre(0))
stage.norm_squared()  # 5 m², exact
stage.norm()  # 2.236067977499789696409173669 m
```

The root of a number that is not a perfect square is not a fraction, so `norm()` evaluates it in `Decimal` at the precision of the active context, as `VoltageSquared.sqrt()` does, and keeps the exact fraction of that result.
That is why `stage.norm() ** 2 == stage.norm_squared()` is false, and why the closeness of two vectors compares the squares and takes no root:

```python
from kuchka import Length
from kuchka import Metre
from kuchka import Vector3

origin = Vector3.zero(Length)
origin.is_close(
    Vector3(Metre(3), Metre(4), Metre(0)), tolerance=Metre(5)
)  # True: inclusive
origin.is_close(Vector3(Metre(3), Metre(4), Metre(0)), tolerance=Metre(4))  # False
```

## Products, the dot product, and the cross product

A vector times or over a quantity is a vector of the type the registry gives, a dot product is the sum of the products of the components, and a cross product is a vector that has its own rule.

```python
from kuchka import Newton
from kuchka import Second

# Vector3(1.5 m/s, 2 m/s, 0 m/s)
moved = Vector3(Metre(3), Metre(4), Metre(0)) / Second(2)
force = Vector3(Newton(0), Newton(1), Newton(0))
force.dot(Vector3(Metre(0), Metre(2), Metre(0)))  # 2 J, an Energy
lever = Vector3(Metre(1), Metre(0), Metre(0))
lever.cross(force)  # Vector3(0 N·m, 0 N·m, 1 N·m), a Torque
```

The cross product of a lever and a force is not the product of a `Length` and a `Force`: that product is an energy, and the torque carries the angle that the energy does not.
So each pair that has a cross product is written down, and every other pair is refused:

| Left              | Right                 | Result                  |
| ----------------- | --------------------- | ----------------------- |
| `AngularVelocity` | `Length`              | `Velocity`              |
| `Length`          | `Force`               | `Torque`                |
| `Length`          | `Length`              | `Area`                  |
| `Velocity`        | `MagneticFluxDensity` | `ElectricFieldStrength` |

A cross product in a plane has no vector to be, so `Vector2.cross_z` returns the component out of the plane, a quantity of the same result type.
Adding a pair is described in [adding a cross rule](../how-to/adding_a_cross_rule.md).

A vector has these products for the types of a physical vector, a length, a velocity, a force, or a field.
Such a vector scales by any quantity that its components scale by, and the result is a vector of the type the scalars give.
A pair that is not declared is refused when it runs and by a type checker, so what a checker is told is what happens.
A vector of any other linear type still adds, subtracts, scales by a number, and has a norm.

## Polar and axial vectors

A position, a velocity, and a force change sign when the axes are mirrored, and a torque, an angular velocity, and a magnetic flux density do not, because each is a cross product.
The types do not tell the two apart, so the cross product of two lengths is an `Area` vector and the sum of a polar and an axial vector of the same quantity type is accepted.
That is the physics of the pair and not something a type can hold here.

## A vector is a displacement, not a point

A `Vector3[Length]` is a displacement, or a position measured from an origin that the caller keeps, and there is no point type that cannot be added to another.
A position on a scale that does have such a rule, a temperature or an instant, is an affine quantity, and a vector of those is refused.

## Units and NumPy

`to(unit)` shows a vector in another unit, and `float_in(unit)` gives its components as a tuple of floats.

A vector is no NumPy array: `np.max(v)` and the other NumPy functions that would treat it as one object raise, so take `float_in(unit)` first.
A NumPy number still scales a vector.

## Reading, writing, and checking

A vector is written as the exact numbers of its components in brackets and the unit once, as in `[1, 2, 0] m`, and read by `parse`, `wire`, Pydantic, `msgspec`, and `attrs` as a measurement is, which [the wire form](wire_form.md) describes.
Which type checkers refuse what, including the one thing each does not refuse yet, is in [Tooling guarantees](tooling_guarantees.md), and [a stage move](../examples/stage_move/README.md) plans a move of a three-axis stage with vectors.
