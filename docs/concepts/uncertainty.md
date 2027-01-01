# Measurement uncertainty: `Uncertain[Q]`

An instrument reading is a value and how far to trust it.
`Uncertain[Q]` holds both, as quantities, and carries the uncertainty through arithmetic with the result type the quantities already have.

```python
from kuchka import Ampere, Milliampere, Millivolt, Power, Volt
from kuchka.uncertainty import Uncertain, plus_minus

voltage = plus_minus(Volt(5), Millivolt(10))
current = plus_minus(Ampere(0.5), Milliampere(2))
power: Uncertain[Power] = voltage * current

print(power)
# 2.500 ± 0.011 W
print(power.nominal, power.upper_bound(k=2))
# 2.5 W 2.522360679774997896964091737 W
```

`Uncertain` is imported from `kuchka.uncertainty`, and `import kuchka` does not load it.
It is a separate type that holds a `Q`, so a function that takes a `Voltage` does not take an `Uncertain[Voltage]`, and leaving the uncertainty behind is the written `.nominal`.

## What the number means

The uncertainty is a **standard uncertainty**: one standard deviation, in the sense of the GUM (JCGM 100), of this value on its own.

A datasheet accuracy, such as 0.05 % of the reading plus 10 mV, is a limit and not a standard uncertainty.
Where nothing says how the error is spread inside the limit, it is usual to take every value as equally likely and divide the limit by the square root of three.
[The converter efficiency example][example] does this from end to end.

The uncertainty has the type of a difference of `Q`, is never negative, and can be zero.

| `Q`                          | Uncertainty        | Operations                                         |
| ---------------------------- | ------------------ | -------------------------------------------------- |
| Linear                       | `Q`                | `+`, `-`, `*`, `/`, `**`, scaling, negation, `abs` |
| `Temperature`                | `TemperatureDelta` | point and difference arithmetic                    |
| `Instant`                    | `Time`             | point and difference arithmetic                    |
| `PowerLevel`, `VoltageLevel` | `LogarithmicRatio` | level and ratio arithmetic                         |
| `LogarithmicRatio`           | `LogarithmicRatio` | `+`, `-`, `/`, scaling, negation, `abs`            |
| `Angle`                      | `Angle`            | wrapping `+` and `-`, scaling, negation            |

An operation that `Q` refuses is refused for `Uncertain[Q]` with the same error.
A product whose dimensions cancel to a plain number, such as `Frequency * Time`, is refused too, since an `Uncertain` always holds a quantity.

## Every operand is independent

The propagation takes every operand as independent of every other, including two uses of one variable.

```python
from kuchka import Millivolt, Volt
from kuchka.uncertainty import plus_minus

reading = plus_minus(Volt(5), Millivolt(10))

print(reading - reading)
# 0.000 ± 0.014 V
print(reading * reading)
# 25.000 ± 0.071 V²
print(reading**2)
# 25.00 ± 0.10 V²
```

`reading - reading` is zero with the uncertainty of two separate readings.
A power of one reading is written with `**`, which treats it as the one variable it is.

## Propagation is first order

| Operation        | Uncertainty of the result          |
| ---------------- | ---------------------------------- |
| `a + b`, `a - b` | `sqrt(ua² + ub²)`                  |
| `-a`, `abs(a)`   | `ua`                               |
| `k * a`, `a / k` | `abs(k) * ua`, or `ua / abs(k)`    |
| `a * b`          | `sqrt((b * ua)² + (a * ub)²)`      |
| `a / b`          | `sqrt((ua / b)² + (a * ub / b²)²)` |
| `a ** n`         | `abs(n * a ** (n - 1)) * ua`       |

A first-order result linearises around the nominal values, so it stops being a good summary where the curve matters over the width of the uncertainty:

- a quotient whose divisor has an uncertainty close to its own size has a skewed, long-tailed distribution;
- `abs(x)` and even powers near zero fold the distribution, and `x ** 2` at zero has a first-order uncertainty of zero.

The arithmetic is exact where a root allows it.
An irrational square root is taken at the precision of the active `Decimal` context.

## Comparing, reading, and converting

An `Uncertain` has no order.
A check says which bound it compares, and can so have three answers: passed, failed, and neither.

```python
from kuchka import Millivolt, Volt
from kuchka.uncertainty import plus_minus
from kuchka.units import MILLIVOLT

reading = plus_minus(Volt(5), Millivolt(10))
limit = Volt(5.015)

print(reading.upper_bound(k=2) < limit, reading.lower_bound(k=2) > limit)
# False False
print(reading.float_in(MILLIVOLT))
# (5000.0, 10.0)
```

- `==` and `hash` are exact on the value and the uncertainty.
  `is_close(other, tolerance=...)` compares two records within one absolute tolerance, which is not a test of whether two measurements agree.
- `value_in(unit)` and `float_in(unit)` return both parts, and `to(unit)` and `auto_scale()` work as on a quantity.
- The uncertainty is shown to two significant digits and the value to the same decimal place.
  `f"{reading:.1g}"` chooses the digits of the uncertainty, and `f"{reading:.3f}"` the decimal places of both.

## Vectors

`plus_minus` of a `Vector2` or `Vector3` gives an `UncertainVector2` or `UncertainVector3`.
The uncertainty is a vector, or one quantity for every component.
`+`, `-`, scaling, `dot`, `norm`, `norm_squared`, and the cross product carry it, each component by the rules above.

```python
from kuchka import Metre, Newton, Vector3
from kuchka.uncertainty import plus_minus

arm = plus_minus(Vector3(Metre(2), Metre(0), Metre(0)), Metre(0.1))
push = Vector3(Newton(0), Newton(10), Newton(0))

print(arm.cross(push).z)
# 20.0 ± 1.0 N·m
```

The `norm` of a zero vector has no first-order uncertainty, and is refused.

## Arrays

`UncertainArray` holds a `QuantityArray` of values and one of uncertainties, in `float64`.
It is imported from its own module, so that exact arrays do not load it, and needs the `numpy` extra.

```python
from kuchka import Millivolt, Voltage
from kuchka.numpy import QuantityArray
from kuchka.numpy.uncertain_array import UncertainArray
from kuchka.units import MILLIVOLT

samples = QuantityArray.of(Voltage, [1000, 1000, 1000, 1000], MILLIVOLT)
capture = UncertainArray(samples, Millivolt(8))

print(capture.mean(correlated=False))
# 1000.0 ± 4.0 mV
print(capture.mean(correlated=True))
# 1000.0 ± 8.0 mV
```

`sum` and `mean` require `correlated`.
Noise is independent from sample to sample, and averages out.
One calibration error shared by every sample does not, and taking it as independent understates it by the square root of the number of samples.

## What is not tracked

An `Uncertain` is a marginal: it says nothing about how two values are related.

- After a vector or an array is scaled by one uncertain gain, a later `norm` or `mean(correlated=False)` reads the gain's error as independent between the parts.
  Where the other inputs are exact, reduce them first and apply the gain once.
- A value that crosses a boundary and is read back is an independent source.
- A `Trace` takes no uncertainty.

## Boundaries

`wire.dump` writes the value and the uncertainty, each with its own unit: `5 V ± 10 mV`.
`kuchka.uncertainty.wire` reads it back, given the quantity type, and accepts `+/-`.
A unit written once for both, as in `5 ± 0.01 V`, is refused.
[The wire form](wire_form.md) has the mapping.

| Library   | A field that holds a reading                                                   |
| --------- | ------------------------------------------------------------------------------ |
| Pydantic  | `Annotated[Uncertain[Voltage], Quantity]`, from `kuchka.pydantic`              |
| `msgspec` | `Uncertain[Voltage]`, with the hooks of `kuchka.msgspec`                       |
| `attrs`   | `attrs.field(converter=parse_field(Voltage))`, from `kuchka.uncertainty.attrs` |

`Bounds` is not for such a field: a validator states which bound it compares.

## What a type checker knows

Every operator is declared per quantity type, so `voltage * current` is an `Uncertain[Power]` and a pair with no result is an error.
A cost comes with it: a checker, `pyright` most of all, reads the declarations of each operator a file uses.
[Tooling guarantees](tooling_guarantees.md) records where checkers differ, and the [benchmarks](../../benchmarks/README.md#installed-wheel-type-checking) hold the budgets.

## Not provided

Correlations and covariance, coverage distributions and degrees of freedom, complex and phasor quantities, and constants with their uncertainties.

[example]: ../examples/converter_efficiency/README.md
