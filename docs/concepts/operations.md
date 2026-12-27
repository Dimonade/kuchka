# Operations by shape

What each operation gives for a quantity, a [vector](vectors.md), and an [array](arrays.md).
A row is a Python expression and a test runs every cell, so the page says what the code does.
⚠ marks what is easy to get wrong.

In a row `x` is a voltage of the shape of the column, `y` is another of the same shape, and `i` is a current of that shape.

## Which shape

| You have                                                       | Use                           |
| -------------------------------------------------------------- | ----------------------------- |
| One reading, setpoint, or limit, with exact decimal arithmetic | a quantity, such as `Voltage` |
| Two or three components with a direction                       | `Vector2`, `Vector3`          |
| Many readings of one quantity, in floating point               | `QuantityArray`               |
| Plain numbers for a plot, a filter, or an FFT                  | `x.float_in(unit)`            |

## Arithmetic

| Operation         | Quantity                                                     | Vector3                                         | QuantityArray                                 |
| ----------------- | ------------------------------------------------------------ | ----------------------------------------------- | --------------------------------------------- |
| `x + y`           | `Voltage`                                                    | `vector[Voltage]`                               | `array[Voltage]`                              |
| `x - y`           | `Voltage`                                                    | `vector[Voltage]`                               | `array[Voltage]`                              |
| `x + Volt(1)`     | `Voltage`                                                    | `TypeError`                                     | `array[Voltage]` shifts every sample          |
| `Volt(1) - x`     | `Voltage`                                                    | `TypeError`                                     | `array[Voltage]`                              |
| `x + 2`           | `InvalidMeasurementError` a plain number has no unit         | `InvalidMeasurementError`                       | `InvalidMeasurementError`                     |
| `2 - x`           | `InvalidMeasurementError`                                    | `InvalidMeasurementError`                       | `InvalidMeasurementError`                     |
| `x * 2`           | `Voltage`                                                    | `vector[Voltage]`                               | `array[Voltage]`                              |
| `x / 2`           | `Voltage`                                                    | `vector[Voltage]`                               | `array[Voltage]`                              |
| `2 / x`           | `UnrepresentableDimensionError`                              | `TypeError`                                     | `UnrepresentableDimensionError`               |
| `x * i`           | `Power`                                                      | `TypeError` use `dot`, or scale by one quantity | `array[Power]`                                |
| `x / i`           | `Resistance`                                                 | `TypeError`                                     | `array[Resistance]`                           |
| `x / y`           | `Proportion`                                                 | `TypeError`                                     | `array[Proportion]`                           |
| `x * Ampere(2)`   | `Power`                                                      | `vector[Power]`                                 | `array[Power]`                                |
| `x * Percent(50)` | `Voltage` ⚠ shown in V even if `x` was in mV, unlike `x * 2` | `vector[Voltage]`                               | `array[Voltage]`                              |
| `x ** 2`          | `VoltageSquared`                                             | `TypeError`                                     | `array[VoltageSquared]`                       |
| `x // y`          | `int`                                                        | `TypeError`                                     | `TypeError` ⚠ a float floor can be a step off |
| `x % y`           | `Voltage`                                                    | `TypeError`                                     | `TypeError` ⚠ as `//`                         |
| `divmod(x, y)`    | `tuple`                                                      | `TypeError`                                     | `TypeError` ⚠ as `//`                         |
| `x @ y`           | `TypeError`                                                  | `TypeError`                                     | `TypeError`                                   |
| `-x`              | `Voltage`                                                    | `vector[Voltage]`                               | `array[Voltage]`                              |
| `+x`              | `TypeError`                                                  | `TypeError`                                     | `TypeError`                                   |
| `abs(x)`          | `Voltage`                                                    | `TypeError`                                     | `array[Voltage]`                              |
| `sum([x, x])`     | `InvalidMeasurementError` ⚠ give `sum` a `start=`            | `InvalidMeasurementError`                       | `InvalidMeasurementError`                     |

## Comparisons

| Operation                          | Quantity       | Vector3                                          | QuantityArray                                                      |
| ---------------------------------- | -------------- | ------------------------------------------------ | ------------------------------------------------------------------ |
| `x == y`                           | `bool`         | `bool` one answer for the whole vector           | `mask` one per sample                                              |
| `x != y`                           | `bool`         | `bool`                                           | `mask`                                                             |
| `x == Volt(1)`                     | `bool`         | `bool`                                           | `mask`                                                             |
| `x == Ampere(1)`                   | `bool` `False` | `bool`                                           | `IncompatibleDimensionError` ⚠ raises where the others say `False` |
| `x == 0`                           | `bool`         | `bool`                                           | `IncompatibleDimensionError` ⚠ as above                            |
| `x < y`                            | `bool`         | `TypeError` a vector has no order                | `mask`                                                             |
| `x >= y`                           | `bool`         | `TypeError`                                      | `mask`                                                             |
| `x < Volt(1)`                      | `bool`         | `TypeError`                                      | `mask`                                                             |
| `Volt(1) < x`                      | `bool`         | `TypeError`                                      | `mask`                                                             |
| `x.is_close(y, tolerance=Volt(1))` | `bool`         | `bool` ⚠ by the distance between the two vectors | `mask` ⚠ each sample on its own                                    |
| `bool(x)`                          | `TypeError`    | `TypeError`                                      | `TypeError` use `.all()` or `.any()` on a mask                     |

## Methods

| Operation          | Quantity         | Vector3                                                        | QuantityArray                             |
| ------------------ | ---------------- | -------------------------------------------------------------- | ----------------------------------------- |
| `x.to(MILLIVOLT)`  | `Voltage`        | `vector[Voltage]`                                              | `array[Voltage]`                          |
| `x.float_in(VOLT)` | `float`          | `tuple` one float per component                                | `numbers` a read-only NumPy array         |
| `x.format_parts()` | `tuple`          | `tuple`                                                        | `tuple`                                   |
| `x.dot(i)`         | `AttributeError` | `Power` for the pairs that are declared                        | `AttributeError`                          |
| `x.cross(x)`       | `AttributeError` | `TypeError` declared pairs only, such as `length.cross(force)` | `AttributeError`                          |
| `x.norm()`         | `AttributeError` | `Voltage`                                                      | `AttributeError`                          |
| `x.min()`          | `AttributeError` | `AttributeError`                                               | `Voltage`                                 |
| `x.max()`          | `AttributeError` | `AttributeError`                                               | `Voltage`                                 |
| `x.mean()`         | `AttributeError` | `AttributeError`                                               | `Voltage`                                 |
| `x.rms()`          | `AttributeError` | `AttributeError`                                               | `Voltage`                                 |
| `x[0]`             | `TypeError`      | `TypeError` ⚠ use `.x`, or unpack                              | `Voltage`                                 |
| `x[y > Volt(0)]`   | `TypeError`      | `TypeError`                                                    | `array[Voltage]`                          |
| `len(x)`           | `TypeError`      | `TypeError` ⚠ although it can be iterated                      | `int`                                     |
| `list(x)`          | `TypeError`      | `list`                                                         | `TypeError` no iteration: use `float_in`  |
| `hash(x)`          | `int`            | `int`                                                          | `TypeError` so no `dict` key and no `set` |

## With NumPy

| Operation              | Quantity                    | Vector3           | QuantityArray             |
| ---------------------- | --------------------------- | ----------------- | ------------------------- |
| `np.float64(2) * x`    | `Voltage`                   | `vector[Voltage]` | `array[Voltage]`          |
| `x * np.int16(2)`      | `Voltage`                   | `vector[Voltage]` | `array[Voltage]`          |
| `np.ones(3) * x`       | `TypeError`                 | `TypeError`       | `TypeError`               |
| `np.sum(x)`            | `Voltage` `x` itself        | `TypeError`       | `TypeError` use `x.sum()` |
| `np.max(x)`            | `Voltage` `x` itself        | `TypeError`       | `TypeError`               |
| `np.abs(x)`            | `Voltage`                   | `TypeError`       | `TypeError` use `abs(x)`  |
| `np.sqrt(x * x)`       | `Voltage`                   | `TypeError`       | `TypeError`               |
| `np.asarray(x)`        | `objects` ⚠ an object array | `TypeError`       | `TypeError`               |
| `np.where(True, x, y)` | `objects` ⚠ an object array | `TypeError`       | `TypeError`               |
| `np.dot(x, x)`         | `VoltageSquared`            | `TypeError`       | `TypeError`               |
