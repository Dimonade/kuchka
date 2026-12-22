# A stage move: three axes, one displacement

A probe on a three-axis stage moves from one position to another in a straight line at a feed rate.
How long the path is, how long the move takes, how fast each axis has to go, and what work the probe does against its cable are all arithmetic on one displacement, and the stage has a travel and a speed limit for every axis.
With the positions as three separate numbers each, that arithmetic is a norm written out by hand, a division of each axis, and a check of each against the right limit, and a position in millimetres meets a speed in metres per second without anything to say so.
With vectors of quantities the same plan is a few lines, and the mistakes in it are refused.

| File                                           | What it is                                                   |
| ---------------------------------------------- | ------------------------------------------------------------ |
| [`stage_spec.toml`](stage_spec.toml)           | The stage and the move, with every vector written as text.   |
| [`stage.py`](stage.py)                         | The limits, the plan of a move, and the reading of the spec. |
| [`demo.py`](demo.py)                           | Plans the move, then tries what the stage must refuse.       |
| [`test_stage.py`](test_stage.py)               | The tests of `stage.py`.                                     |
| [`test_stage_readme.py`](test_stage_readme.py) | Holds the code in this README to the code of the modules.    |

Run it with `python demo.py` from this directory, and the tests with `pytest` from the repository root.

## What it shows

- **A vector keeps its axes and its unit.** A position is a `Vector3[Length]`, a speed limit is a `Vector3[Velocity]`, and a drag is a `Vector3[Force]`, so a position added to a velocity is an error and not a number.
- **The wire form reads a spec.** `[10, 10, 5] mm` is a position, the unit is written once, and a spec with two axes, a unit on each axis, or a speed where a position is wanted says which line is wrong.
- **One displacement gives the plan.** The norm is the path, a length over a speed is the time, and a displacement over a time is the velocity of each axis.
- **A dot product is work.** A force dotted with a displacement is an energy, whatever units each is written in.
- **Exact where it can be.** The numbers of this move come out as whole numbers, and where a root enters, the plan says so.

## The spec is vectors

```toml
[stage]
travel_min = "[0, 0, 0] mm"
travel_max = "[300, 200, 50] mm"
max_speed = "[0.2, 0.2, 0.02] m/s"
```

`wire.load(text, Vector3[Length])` reads each of them, and a text that is not a vector of that type is a `ParseError` that `stage.py` reports with the name of the key:

```python
return wire.load(table[key], target)
```

## One displacement gives the plan

```python
displacement = move.target - move.start
path_length = displacement.norm()
duration = path_length / move.feed
stationary = path_length == Metre(0)
velocity = Vector3.zero(Velocity) if stationary else displacement / duration
```

`displacement` is a `Vector3[Length]`, `path_length` is a `Length`, `duration` is a `Time`, and `velocity` is a `Vector3[Velocity]`.
A type checker infers each of them, and the move of the spec comes out whole: 300 mm in 3 s, at 0.08 m/s along x and 0.06 m/s along y.

## The limits are per axis

A vector has no order, since a position is not less than another, so a limit is a check of each axis against its own limit:

```python
axes = zip(AXES, self.max_speed.components, velocity.components, strict=True)
for axis, limit, speed in axes:
    if abs(speed) > limit:
```

A feed that one axis cannot follow is a `MoveError` that names the axis, the speed it would have, and its limit.

## The work is a dot product

```python
return Plan(displacement, path_length, duration, velocity, move.drag.dot(displacement))
```

A drag of `[-0.8, -0.6, 0] N` over `[240, 180, 0] mm` is `-0.3 J`: a `Force` dotted with a `Length` is an `Energy`, which is what `Force * Length` gives, and the dot product is the sum of those over the axes.
The cross product of the same two is not an energy but a torque, and `Vector3.cross` is declared for that pair and not for the product.

## Where a root enters

The path of a move that is not a whole number of millimetres is a square root, which is not a fraction, so `norm()` is evaluated at the precision of the decimal context.
Everything else stays exact, so the exact square of the path is the `norm_squared()` of the displacement and the square of the path is a hair away from it, and the move still arrives, which is a question of closeness:

```python
reached = move.start + planned.velocity * planned.duration
return reached.is_close(move.target, tolerance=ARRIVED)
```

`is_close` compares the squares of the distance and of the tolerance, so it takes no root and loses nothing.

## What the stage refuses

```text
  a target off the travel:
    the target z is 55 mm, outside the travel 0 mm to 50 mm.
  a feed an axis cannot follow:
    axis x would move at 0.4 m/s, above its 0.2 m/s.
  a position that is written with a speed:
    'mm/s' is not a unit of Length (see LENGTH_UNITS).
  a position with two axes:
    a Vector3[Length] has 3 components, and 2 are written in '[250, 190] mm'.
  a unit on each axis:
    a Vector3[Length] writes its unit once, after the brackets, and '[250 mm, 190 mm, 5 mm]' has 'mm' inside them.
  a position added to a velocity:
    Cannot add `Length` and `Velocity`.
```

None of these is a number that would have been wrong without a word.
The target off the travel and the feed an axis cannot follow are limits of the stage, `MoveError`, and the other four are the vectors and the quantities saying what a position, a speed, and the text of either are.

## What it does not do

It does not plan an acceleration, a curved path, or a move through several points, and it does not check the length of a move against a time limit.
A vector of the plan has no order, so the limits of the axes are checked axis by axis, in the order x, y, z, and the first that fails is the one that is reported.
