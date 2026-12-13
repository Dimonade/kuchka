# Quantity shapes and semantics

`kuchka` does not treat every physical quantity as an ordinary number.
Each quantity belongs to an arithmetic shape that defines which operations are meaningful and what those operations return.

## Any measurement

The five shapes below share one base, `ScalarQuantity`, importable from `kuchka.quantities`.
`isinstance(value, ScalarQuantity)` is true for a `Voltage`, a `Temperature`, an `Angle`, a `LogarithmicRatio` and a `PowerLevel` alike, and false for a number, a string or a unit, which makes it the check for code that handles a measurement without caring what it measures: a serializer, a report, a log record.
The base has no operator and no ordering, since what `+` or `<` means depends on the shape, and it is not meant to be subclassed outside kuchka.

Every concrete quantity type has a public `canonical_unit`, the unit in which `value_in` gives the stored number: the volt for `Voltage`, the kelvin for `Temperature`, the turn for `Angle`.

```python
from kuchka import Millivolt
from kuchka import Voltage
from kuchka.quantities import ScalarQuantity

reading = Millivolt(5)
isinstance(reading, ScalarQuantity)  # True
reading.value_in(Voltage.canonical_unit)  # Fraction(1, 200), volts.
```

## Linear

Linear quantities have units related by a scale factor.
Addition, subtraction, scalar multiplication, and ordering follow ordinary numeric behavior.

Examples include `Voltage`, `Current`, `Length`, `Mass`, and `Time`.

```python
from kuchka import Gram
from kuchka import Kilogram

Kilogram(2) + Gram(500) == Kilogram(2.5)
Kilogram(10) * 3 == Kilogram(30)
Kilogram(2) < Kilogram(3)
```

## Affine

Affine quantities represent readings on a scale whose units differ by both a scale and an offset.
A reading is a point, not a vector.

`Temperature` is the current example.
Subtracting two readings produces a linear temperature delta; adding a delta to a reading produces another reading.
Adding two readings is rejected.

```python
from kuchka import DeltaKelvin
from kuchka import Kelvin

setpoint = Kelvin(350)
reading = Kelvin(352)
tolerance = DeltaKelvin(5)

abs(reading - setpoint) <= tolerance
# True

Kelvin(20) * 2  # rejected: no __mul__ on an affine quantity.
```

Kelvin, Celsius, Fahrenheit, and Rankine readings are all `Temperature`.
Their units differ by a scale and an offset, and kuchka keeps both exact: a Fahrenheit degree is exactly 5/9 of a kelvin, and 0 °F sits at exactly 459.67 x 5/9 K.

```python
from kuchka import Celsius
from kuchka import DeltaCelsius
from kuchka import DeltaFahrenheit
from kuchka import Fahrenheit
from kuchka import Kelvin

Fahrenheit(32) == Celsius(0)
# True

Fahrenheit(-459.67) == Kelvin(0)
# True

Fahrenheit(77) - Fahrenheit(68) == DeltaFahrenheit(9)
# True

DeltaFahrenheit(9) == DeltaCelsius(5)
# True
```

A temperature difference is a size, not a position, so `DeltaFahrenheit` and `DeltaCelsius` differ by scale only (9 °F of difference is 5 °C of difference).

Absolute zero is enforced for temperature readings.

`AffineQuantity` is generic so that a future point-in-time type can reuse the same semantics without making `Temperature` special.

## Modular

Modular quantities wrap around after a fixed period.
`Angle` is the current example.

```python
from kuchka import Degree
from kuchka.units import TURN

commanded = Degree(370)  # construction never wraps.
commanded == Degree(10)
# True -- equality already compares wrapped magnitude.
commanded.value_in(TURN) == Degree(10).value_in(TURN)
# False -- the raw stored value is still 370 degrees worth.
commanded.normalize().value_in(TURN) == Degree(10).value_in(TURN)
# True.
```

`+` and `-` are ordinary wraparound group arithmetic over `[0, period)`. `difference()` is a separate shortest-signed-path operation over `(-period/2, +period/2]`. Scalar multiplication and division wrap their result the same way.

Construction does **not** normalize: `Degree(370)` is stored as-is and stays distinct from `Degree(10)` until it's compared (equality normalizes both sides) or explicitly wrapped with `.normalize()`.

There is deliberately no total order for modular quantities: a cyclic value has no universal `greater than` relationship without choosing a direction of travel.
The `TypeError` of a comparison names `AngularDisplacement`, the linear angle that has an order, and [Angles and phase](angles.md) says which of the two a value is, where phase fits, and how `Angle.unwrapped` carries wrapped readings into one that keeps counting.

`is_close(other, tolerance=...)` asks whether two readings are within a stated tolerance of each other, measured the short way round the circle.
It exists on every shape; see [Comparing with a tolerance](exactness.md#comparing-with-a-tolerance).

## Logarithmic

Logarithmic quantities are the logarithm of a ratio.
`LogarithmicRatio` is the current example, expressed in decibels or bels.

The level is stored exactly.
Multiplying two ratios adds their levels, so `+` and `-` combine stages in series and are exact:

```python
from kuchka import Bel
from kuchka import Decibel

amplifier = Decibel(20)
cable = Decibel(-3.5)
amplifier + cable  # 16.5 dB
amplifier - cable  # 23.5 dB
-cable  # 3.5 dB, the reciprocal ratio.
Bel(1) == Decibel(10)  # True
```

Scaling by a plain number scales the level: `Decibel(-0.2) * 30 == Decibel(-6)`.
Dividing a level by a level gives a `Proportion`: `Decibel(6) / Decibel(3) == Ratio(2)`.
Levels have a total order, since a larger ratio is a larger level.
`abs()` gives the size of a deviation, which is what a gain tolerance check compares.

Level times level, level plus a naked number, and level plus a linear `Proportion` are rejected.

### Converting to and from a linear ratio

The same number of decibels describes a different linear ratio depending on the kind of quantity.
`to_power_ratio()` uses `10 ** (level / 10)` for power, energy, and intensity.
`to_field_ratio()` uses `10 ** (level / 20)` for voltage, current, and pressure.
Both return a `Proportion`.
`LogarithmicRatio.from_power_ratio()` and `LogarithmicRatio.from_field_ratio()` go the other way and require a positive ratio.

```python
from kuchka import Decibel
from kuchka import LogarithmicRatio
from kuchka import Ratio

Decibel(30).to_power_ratio() == Ratio(1000)
Decibel(40).to_field_ratio() == Ratio(100)
Decibel(6).to_field_ratio() == Decibel(3).to_power_ratio()
LogarithmicRatio.from_field_ratio(Ratio(10)) == Decibel(20)
```

A logarithm of a general ratio is irrational, so this is the one place a logarithmic quantity leaves exact arithmetic.
The conversion is evaluated in `Decimal` at the active context precision, and the result is stored as the exact `Fraction` of that `Decimal`.
Whole multiples of 10 dB (power) or 20 dB (field) yield exact powers of ten and stay exact.
"The 3 dB point is a factor of two" is a close approximation: `Decibel(3).to_power_ratio()` is `1.99526...`.

### Levels against a reference

A level relative to a fixed reference, such as a power in dBm (against 1 mW) or dBW (against 1 W), is a point on a logarithmic scale, as a temperature is a point on a linear one.
`PowerLevel` and `VoltageLevel` are the examples, and `ReferencedLogarithmicQuantity` is their shape.
Its units differ by an exact offset, since 0 dBm is -30 dBW, and the level is stored in the canonical unit, the decibel-watt.

The arithmetic is that of a point and the difference between two points, and the difference is a `LogarithmicRatio`:

```python
from kuchka import Decibel
from kuchka import DecibelMilliwatt
from kuchka import DecibelWatt

DecibelMilliwatt(-10) + Decibel(20) == DecibelMilliwatt(10)  # a gain shifts a level.
Decibel(20) + DecibelMilliwatt(-10) == DecibelMilliwatt(10)
DecibelMilliwatt(-72) - DecibelMilliwatt(-90) == Decibel(18)  # a difference is a gain.
DecibelWatt(-30) == DecibelMilliwatt(0)  # the units differ by an exact offset.
DecibelMilliwatt(-3) < DecibelMilliwatt(0)  # levels have a total order.
```

Two levels do not add, since adding the logarithms of two powers multiplies the powers, and a level is not scaled by a plain number, since twice a level is not twice the power.
`is_close` takes a `LogarithmicRatio` tolerance, in line with the other shapes.
Sums of powers go through the linear quantity, and the level of the sum is taken last:

```python
from kuchka import DecibelMilliwatt
from kuchka import PowerLevel

each = DecibelMilliwatt(-3).to_power()
PowerLevel.from_power(each + each)  # about 0.01 dBm.
```

A level says how a quantity compares with a reference, so the quantity type of the reference fixes the number of decibels per factor of ten: 10 for a power, and 20 for a voltage, since the power a voltage delivers goes with its square.
`PowerLevel.to_power()` and `PowerLevel.from_power()` convert, as do `VoltageLevel.to_voltage()` and `VoltageLevel.from_voltage()`, and the conversion is the one place a level leaves exact arithmetic: it is evaluated in `Decimal` at the active context precision and stored as the exact `Fraction` of that `Decimal`.
A level that is a whole multiple of 10 dB from the reference converts exactly, and a power of zero or less has no level.

A voltage level and a power level describe one signal differently, and what links them is the resistance it works into.
The conversion takes it as an argument, and only its logarithm enters:

```python
from kuchka import DecibelUnloaded
from kuchka import Ohm

DecibelUnloaded(0).to_power_level(into=Ohm(600))  # 0 dBm, a milliwatt in 600 ohms.
```
