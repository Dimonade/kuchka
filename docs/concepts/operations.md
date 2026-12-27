# Operations by shape

What each operation gives for a quantity, a [vector](vectors.md), an [array](arrays.md), and a [trace](arrays.md#traces).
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

| Operation         | Quantity                                                     | Vector3                                         | QuantityArray                                 | Trace                                                  |
| ----------------- | ------------------------------------------------------------ | ----------------------------------------------- | --------------------------------------------- | ------------------------------------------------------ |
| `x + y`           | `Voltage`                                                    | `vector[Voltage]`                               | `array[Voltage]`                              | `trace[Voltage]` on one grid, else `GridMismatchError` |
| `x - y`           | `Voltage`                                                    | `vector[Voltage]`                               | `array[Voltage]`                              | `trace[Voltage]`                                       |
| `x + Volt(1)`     | `Voltage`                                                    | `TypeError`                                     | `array[Voltage]` shifts every sample          | `trace[Voltage]` offsets every sample                  |
| `Volt(1) - x`     | `Voltage`                                                    | `TypeError`                                     | `array[Voltage]`                              | `trace[Voltage]`                                       |
| `x + 2`           | `InvalidMeasurementError` a plain number has no unit         | `InvalidMeasurementError`                       | `InvalidMeasurementError`                     | `InvalidMeasurementError`                              |
| `2 - x`           | `InvalidMeasurementError`                                    | `InvalidMeasurementError`                       | `InvalidMeasurementError`                     | `InvalidMeasurementError`                              |
| `x * 2`           | `Voltage`                                                    | `vector[Voltage]`                               | `array[Voltage]`                              | `trace[Voltage]`                                       |
| `x / 2`           | `Voltage`                                                    | `vector[Voltage]`                               | `array[Voltage]`                              | `trace[Voltage]`                                       |
| `2 / x`           | `UnrepresentableDimensionError`                              | `TypeError`                                     | `UnrepresentableDimensionError`               | `TypeError`                                            |
| `x * i`           | `Power`                                                      | `TypeError` use `dot`, or scale by one quantity | `array[Power]`                                | `TypeError` ⚠ use `samples`, then `with_samples`       |
| `x / i`           | `Resistance`                                                 | `TypeError`                                     | `array[Resistance]`                           | `TypeError`                                            |
| `x / y`           | `Proportion`                                                 | `TypeError`                                     | `array[Proportion]`                           | `TypeError` ⚠ as `x * i`                               |
| `x * Ampere(2)`   | `Power`                                                      | `vector[Power]`                                 | `array[Power]`                                | `TypeError` ⚠ unlike an array: use `samples`           |
| `x * Percent(50)` | `Voltage` ⚠ shown in V even if `x` was in mV, unlike `x * 2` | `vector[Voltage]`                               | `array[Voltage]`                              | `trace[Voltage]`                                       |
| `x ** 2`          | `VoltageSquared`                                             | `TypeError`                                     | `array[VoltageSquared]`                       | `TypeError` ⚠ as `x * i`                               |
| `x // y`          | `int`                                                        | `TypeError`                                     | `TypeError` ⚠ a float floor can be a step off | `TypeError`                                            |
| `x % y`           | `Voltage`                                                    | `TypeError`                                     | `TypeError` ⚠ as `//`                         | `TypeError`                                            |
| `divmod(x, y)`    | `tuple`                                                      | `TypeError`                                     | `TypeError` ⚠ as `//`                         | `TypeError`                                            |
| `x @ y`           | `TypeError`                                                  | `TypeError`                                     | `TypeError`                                   | `TypeError`                                            |
| `-x`              | `Voltage`                                                    | `vector[Voltage]`                               | `array[Voltage]`                              | `trace[Voltage]`                                       |
| `+x`              | `TypeError`                                                  | `TypeError`                                     | `TypeError`                                   | `TypeError`                                            |
| `abs(x)`          | `Voltage`                                                    | `TypeError`                                     | `array[Voltage]`                              | `trace[Voltage]`                                       |
| `sum([x, x])`     | `InvalidMeasurementError` ⚠ give `sum` a `start=`            | `InvalidMeasurementError`                       | `InvalidMeasurementError`                     | `InvalidMeasurementError`                              |

## The time grid of a trace

These rows exist for a `Trace` alone: `time_at(i)`, `index_at(time)`, `between(begin, end)`, `times()`, `with_samples(array)`, `sample_rate`, `sampling_period`, `start`, and `duration`.

## Comparisons

| Operation                          | Quantity       | Vector3                                          | QuantityArray                                                      | Trace                                   |
| ---------------------------------- | -------------- | ------------------------------------------------ | ------------------------------------------------------------------ | --------------------------------------- |
| `x == y`                           | `bool`         | `bool` one answer for the whole vector           | `mask` one per sample                                              | `TypeError` ⚠ compare `samples`         |
| `x != y`                           | `bool`         | `bool`                                           | `mask`                                                             | `TypeError`                             |
| `x == Volt(1)`                     | `bool`         | `bool`                                           | `mask`                                                             | `TypeError`                             |
| `x == Ampere(1)`                   | `bool` `False` | `bool`                                           | `IncompatibleDimensionError` ⚠ raises where the others say `False` | `TypeError`                             |
| `x == 0`                           | `bool`         | `bool`                                           | `IncompatibleDimensionError` ⚠ as above                            | `TypeError`                             |
| `x < y`                            | `bool`         | `TypeError` a vector has no order                | `mask`                                                             | `TypeError`                             |
| `x >= y`                           | `bool`         | `TypeError`                                      | `mask`                                                             | `TypeError`                             |
| `x < Volt(1)`                      | `bool`         | `TypeError`                                      | `mask`                                                             | `TypeError`                             |
| `Volt(1) < x`                      | `bool`         | `TypeError`                                      | `mask`                                                             | `TypeError`                             |
| `x.is_close(y, tolerance=Volt(1))` | `bool`         | `bool` ⚠ by the distance between the two vectors | `mask` ⚠ each sample on its own                                    | `AttributeError` use `samples.is_close` |
| `bool(x)`                          | `TypeError`    | `TypeError`                                      | `TypeError` use `.all()` or `.any()` on a mask                     | `TypeError`                             |

## Methods

| Operation                          | Quantity       | Vector3                                          | QuantityArray                                                      | Trace                                   |
| ---------------------------------- | -------------- | ------------------------------------------------ | ------------------------------------------------------------------ | --------------------------------------- |
| `x == y`                           | `bool`         | `bool` one answer for the whole vector           | `mask` one per sample                                              | `TypeError` ⚠ compare `samples`         |
| `x != y`                           | `bool`         | `bool`                                           | `mask`                                                             | `TypeError`                             |
| `x == Volt(1)`                     | `bool`         | `bool`                                           | `mask`                                                             | `TypeError`                             |
| `x == Ampere(1)`                   | `bool` `False` | `bool`                                           | `IncompatibleDimensionError` ⚠ raises where the others say `False` | `TypeError`                             |
| `x == 0`                           | `bool`         | `bool`                                           | `IncompatibleDimensionError` ⚠ as above                            | `TypeError`                             |
| `x < y`                            | `bool`         | `TypeError` a vector has no order                | `mask`                                                             | `TypeError`                             |
| `x >= y`                           | `bool`         | `TypeError`                                      | `mask`                                                             | `TypeError`                             |
| `x < Volt(1)`                      | `bool`         | `TypeError`                                      | `mask`                                                             | `TypeError`                             |
| `Volt(1) < x`                      | `bool`         | `TypeError`                                      | `mask`                                                             | `TypeError`                             |
| `x.is_close(y, tolerance=Volt(1))` | `bool`         | `bool` ⚠ by the distance between the two vectors | `mask` ⚠ each sample on its own                                    | `AttributeError` use `samples.is_close` |
| `bool(x)`                          | `TypeError`    | `TypeError`                                      | `TypeError` use `.all()` or `.any()` on a mask                     | `TypeError`                             |

## With NumPy

| Operation              | Quantity                    | Vector3           | QuantityArray             | Trace                     |
| ---------------------- | --------------------------- | ----------------- | ------------------------- | ------------------------- |
| `np.float64(2) * x`    | `Voltage`                   | `vector[Voltage]` | `array[Voltage]`          | `trace[Voltage]`          |
| `x * np.int16(2)`      | `Voltage`                   | `vector[Voltage]` | `array[Voltage]`          | `trace[Voltage]`          |
| `np.ones(3) * x`       | `TypeError`                 | `TypeError`       | `TypeError`               | `TypeError`               |
| `np.sum(x)`            | `Voltage` `x` itself        | `TypeError`       | `TypeError` use `x.sum()` | `TypeError`               |
| `np.max(x)`            | `Voltage` `x` itself        | `TypeError`       | `TypeError`               | `TypeError` use `samples` |
| `np.abs(x)`            | `Voltage`                   | `TypeError`       | `TypeError` use `abs(x)`  | `TypeError`               |
| `np.sqrt(x * x)`       | `Voltage`                   | `TypeError`       | `TypeError`               | `TypeError`               |
| `np.asarray(x)`        | `objects` ⚠ an object array | `TypeError`       | `TypeError`               | `TypeError`               |
| `np.where(True, x, y)` | `objects` ⚠ an object array | `TypeError`       | `TypeError`               | `TypeError`               |
| `np.dot(x, x)`         | `VoltageSquared`            | `TypeError`       | `TypeError`               | `TypeError`               |
