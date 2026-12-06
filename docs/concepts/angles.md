# Angles and phase: which kind do I want

`kuchka` has two kinds of plane angle, and which one a value is decides what it can do.

| Kind                  | What it is                            | Wraps | Adds, orders, has limits | Build it with                                                                 |
| --------------------- | ------------------------------------- | ----- | ------------------------ | ----------------------------------------------------------------------------- |
| `Angle`               | A position on a circle                | yes   | no                       | `Degree(10)`, `Radian(0.5)`, `Turn(0.25)`                                     |
| `AngularDisplacement` | The angle swept, counting past a turn | no    | yes                      | `DegreeDisplacement(10)`, `RadianDisplacement(0.5)`, `TurnDisplacement(0.25)` |

An `Angle` is where something points: a heading, a bearing, a shaft position.
`Degree(370)` and `Degree(10)` are the same position, and 350 degrees is as far before 10 degrees as it is after them, so an `Angle` has no order.
An `AngularDisplacement` is how far something has turned: a joint's travel, a jog, 720 degrees of shaft rotation.
It does not wrap, it adds and compares like any linear quantity, and it multiplies and divides like one (`AngularVelocity * Time`, `Energy / AngularDisplacement`).

The units are the same, and so is the text: `"-135 °"` reads into either kind, and the type of the field decides.
That makes the choice one to make when the field is declared, and a signed range is the case that shows it:

```python
from kuchka import DegreeDisplacement
from kuchka.bounds import Bounds

joint = Bounds(ge=DegreeDisplacement(-135), le=DegreeDisplacement(135))
joint.check(DegreeDisplacement(-100))  # -100 °
```

The same bounds of `Degree` are refused when they are made, and the error names `AngularDisplacement`, as a comparison of two angles does.

## Phase

Phase is not a kind of its own, since it is one of the two kinds above depending on what is asked of it.
The ruling is that a name earns a kind when it changes an operation or a result, and a phase does not: it adds and orders like a displacement and wraps like an angle, and it has no arithmetic of its own.

| The phase is                                                                | It is                      | Why                                                      |
| --------------------------------------------------------------------------- | -------------------------- | -------------------------------------------------------- |
| What a signal or a phasor reads at an instant, the argument of an impedance | `Angle`                    | It is a position on a circle, and it wraps.              |
| The difference between two signals' phases                                  | `Angle`, by `difference()` | The short way round, within half a turn.                 |
| Accumulated across a sweep, a filter, or a count of cycles                  | `AngularDisplacement`      | It keeps counting, and a lag of 720 degrees is not none. |
| A margin, a limit, a lag a spec allows                                      | `AngularDisplacement`      | It needs an order.                                       |

A value moves from one to the other with three operations:

```python
from kuchka import Degree
from kuchka import DegreeDisplacement
from kuchka import RadianDisplacement

DegreeDisplacement(720).to_angle()
# 0 °, the position it ends at, which has lost the turns
Degree(350).to_angular_displacement()
# 350 °, a position as the angle swept from zero
Degree(350).unwrapped(DegreeDisplacement(370))
# 350 °, nearest the angle accumulated so far
```

## Carrying readings into an accumulated phase

Hardware reports a position: an encoder, a lock-in amplifier, the argument of an FFT bin.
The turns it has made are what a loop, a sweep, or a limit needs, and `Angle.unwrapped` carries an `AngularDisplacement` forward by the next reading.
It returns the displacement that is the reading, to within whole turns, nearest the one before, so the step from the previous reading is the short way round in either direction:

```python
previous = DegreeDisplacement(370)  # the last reading was 10 °
Degree(350).unwrapped(previous)  # 350 °, it went back 20
Degree(30).unwrapped(previous)  # 390 °, it went on 20
```

The first reading has no previous one, and `unwrapped(RadianDisplacement(0))` starts nearest zero, so a lag is negative from the start and is not 340 degrees:

```python
Degree(340).unwrapped(RadianDisplacement(0))  # -20 °
```

A step of exactly half a turn counts as forward, as `difference()` has it, and the method holds while the angle moves less than half a turn between readings: faster than that is sampled too coarsely to tell the direction, and no unwrapping can say.
It is exact, so a long record does not drift.
`Angle.to_angular_displacement()` is no substitute, since it lifts a position into `[0, 360)`: it makes a reading of -20 degrees into 340, and a falling phase into a jump of a turn.

## Cycles, radians, and the boundary

A count of cycles is a `Fraction`: `Frequency * Time` stays one, since a period count is not an angle.
`TurnDisplacement(frequency * time)` makes it a phase, and an angular velocity makes one directly:

```python
from kuchka import Hertz
from kuchka import Millisecond
from kuchka import RadianPerSecond
from kuchka import Second
from kuchka import TurnDisplacement

TurnDisplacement(Hertz(50) * Millisecond(3))  # 0.15 tr
RadianPerSecond(100) * Second(0.5)  # 50 rad
Hertz(50).to_angular_velocity()  # 314.159... rad/s
```

The sine of a phase is `math.sin(phase.float_in(RADIAN))`, with `float_in` as the one place the exact value becomes a float, and `Radian(math.atan2(y, x))` is how an angle comes back.
The group delay, `-d(phase) / d(omega)`, is an `AngularDisplacement` over an `AngularVelocity`, which is a `Time`.

[A worked example][docs/examples/filter_phase_sweep/README.md] measures the phase of a filter with an FFT, carries the wrapped readings into the accumulated phase, takes the group delay, and holds the lag to a limit.
