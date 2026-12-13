# Benchmarking

Benchmarking construction of values with raw `float`s, `Fraction` (`kuchka`'s actual storage type), `kuchka`'s own objects, and the neighbouring operations: reading text, displaying, and arithmetic.

## Introduction

`kuchka`'s own design choice is `Fraction`, not `float` (see the README).
Every magnitude is stored as an exact rational number, and `Decimal` only re-enters the picture where a value is read from text, displayed, or taken through a logarithm.
The point of this benchmarking is to show where construction cost comes from - the `Fraction` conversion itself, and the class machinery wrapped around it - and what the operations around a construction cost in comparison.

Cases:

1. Raw float arithmetic -- the floor, no correctness guarantees at all.
2. `Fraction` construction alone (`Fraction(x) * scale`, same `int` input as case 3 so the two isolate the same layer) -- the cost `kuchka` inherits from its own design choice, independent of `kuchka`.
3. A single `kuchka` constructor call (`Millivolt(x)`) -- construction cost, what a boundary layer pays once per raw reading.
4. A batch of `kuchka` constructor calls over a list -- the realistic shape of translating a burst of acquisition samples, not just one call in isolation.
5. `Voltage.of(x, MILLIVOLT)` -- the same construction for a unit that is held as a value, which is how every unit constructor is built.
6. `Celsius(x)` -- a construction on an affine scale, which adds an offset.
7. `parse("2350 mV", Voltage)` -- reading a value from text, as a configuration file or a command line delivers it.
8. `wire.dump(value)` and a Pydantic `model_validate` of a `Voltage` field -- the two boundaries a value crosses on its way to and from a configuration or a report.
9. `repr`, `auto_scale()` -- displaying a value and finding the unit it reads best in.
10. `to(VOLT)` and `float_in(VOLT)` -- a conversion to another unit, and the plain `float` a driver or a plot takes.
11. Arithmetic on already-constructed quantities that keeps the dimension (`+`, `<`) -- the steady-state cost once inside the measurement domain, which is what dominates a hot loop that does more than one operation.
12. Arithmetic that changes the dimension (`*`, `/`) -- the same, for products and ratios such as Ohm's law.
13. Whole steps and counts (`//`, and a sample rate times a window) -- the exact count of steps in a duration, and of samples in a window.

## Method

Each case runs enough executions to fill at least 0.2 s and is timed 7 times.
The table reports the best repeat, because it is the one least disturbed by the rest of the machine, and `spread` is the median repeat over the best one, minus one.
A spread near zero means the figure reproduces; the script flags any row above 5 %.
Every timing includes the loop of the timer itself, 6.0 ns per iteration here, which is about half of the raw float row.

The unit of every figure is the microsecond per sample, `us/sample`, where a sample is one execution of the case, and `MSa/s` is the same figure as millions of samples per second.
Lower is faster in the first, and higher is faster in the second.

## Results

Run it with

```sh
uv run python benchmarks/construction.py
```

and with `--profile` to see where the time of one construction goes, per function.

The same script prints JSON with `--json`, which two other views are built on, both of them tables of microseconds per sample with the change in percent, where a negative change is faster.
The cases on several interpreters side by side, each in an environment of its own outside the repository, installing the interpreters `uv` does not have yet:

```sh
uv run python benchmarks/matrix.py 3.11 3.12 3.13
```

And a released `kuchka` against this tree, with the same script and the same interpreter, since the numbers of two machines do not compare and those of one machine do.
The release is installed from the index into an environment of its own, and the run is refused when the `kuchka` that was imported is the working tree.
A case that a release does not have is shown with a dash:

```sh
uv run python benchmarks/matrix.py 3.11 --against 0.2.0
```

Timings on a machine that is doing something else spread, and the best repeat is the one that survives it: run these on a quiet machine, and trust the ratios between rows before the microseconds.

The figures below are from Python 3.11.

```text
environment:
  python:   3.11.16 (CPython)
  platform: Linux-6.18.67-1-lts-x86_64-with-glibc2.44
  machine:  x86_64
  decimal:  C (_decimal)
  kuchka:   /home/dimonade/repositories/kuchka/src/kuchka/__init__.py
  method:   best of 7 repeats, each at least 0.2 s
  loop:     6.0 ns per empty iteration
```

| Case                                                                  | us/sample |   MSa/s | spread |
| --------------------------------------------------------------------- | --------: | ------: | -----: |
| `raw / 1000.0`: a raw float divide, no correctness guarantees         |    0.0127 | 78.4906 |   5.0% |
| `Fraction(raw) * SCALE`: the conversion `kuchka` inherits, no wrapper |    0.9275 |  1.0781 |   0.3% |
| `Millivolt(x)`: a single `kuchka` construction                        |    2.8837 |  0.3468 |   0.2% |
| `Millivolt(x)` over a batch of 1000 raw readings                      |    2.8705 |  0.3484 |   0.2% |
| `Voltage.of(x, MILLIVOLT)`: a unit held as a value                    |    2.8234 |  0.3542 |   0.2% |
| `Celsius(x)`: an affine construction, with its offset                 |    4.0390 |  0.2476 |   0.3% |
| `parse("2350 mV", Voltage)`: reading a value from text                |    8.5025 |  0.1176 |   0.2% |
| `wire.dump(value)`: writing a value as text                           |    1.8951 |  0.5277 |   0.3% |
| `model_validate` of a Pydantic field `Annotated[Voltage, Quantity]`   |    9.9871 |  0.1001 |   1.1% |
| `repr(value)`: display cost, not construction                         |    4.0025 |  0.2498 |   0.5% |
| `value.auto_scale()`: the unit that reads best                        |   11.5316 |  0.0867 |   0.4% |
| `value.to(VOLT)`: a conversion to another unit                        |    1.8982 |  0.5268 |   0.2% |
| `value.float_in(VOLT)`: a plain `float` at a hardware boundary        |    2.0060 |  0.4985 |   0.6% |
| `a + b`: `Voltage + Voltage`, steady-state hot-loop addition          |    1.8443 |  0.5422 |   0.3% |
| `a < b`: `Voltage < Voltage`, a threshold check                       |    0.3451 |  2.8978 |   0.6% |
| `voltage * current` -> `Power`: one multiplication                    |    5.1055 |  0.1959 |   0.4% |
| `voltage / current` -> `Resistance`: Ohm's law, one division          |    5.3069 |  0.1884 |   0.5% |
| `window // step`: whole steps of a duration, exact                    |    2.5338 |  0.3947 |   0.6% |
| `rate * window`: the samples in a window, a count                     |    3.5523 |  0.2815 |   0.3% |

The raw float divide is the one row that spreads: it takes about 7 ns beyond the 6 ns of the timer's own loop, which is within what a busy core moves by.

### Python versions

The same cases on three interpreters, in microseconds per sample, best of 7 repeats, with the change from 3.11 in percent.
The empty loop costs 7.5, 6.5, and 4.4 ns per iteration on them, and the figures of 3.11 differ from the table above by 3 % at most between two runs.

| Case                                                                  | 3.11 (us/sample) | 3.12 (us/sample) | 3.13 (us/sample) | 3.12 vs 3.11 | 3.13 vs 3.11 |
| --------------------------------------------------------------------- | ---------------: | ---------------: | ---------------: | -----------: | -----------: |
| `raw / 1000.0`: a raw float divide, no correctness guarantees         |            0.014 |            0.014 |            0.014 |          +0% |          +0% |
| `Fraction(raw) * SCALE`: the conversion `kuchka` inherits, no wrapper |            0.903 |            0.527 |            0.497 |         -42% |         -45% |
| `Millivolt(x)`: a single `kuchka` construction                        |            2.868 |            1.953 |            1.804 |         -32% |         -37% |
| `Millivolt(x)` over a batch of 1000 raw readings                      |            2.879 |            1.967 |            1.788 |         -32% |         -38% |
| `Voltage.of(x, MILLIVOLT)`: a unit held as a value                    |            2.839 |            1.931 |            1.753 |         -32% |         -38% |
| `Celsius(x)`: an affine construction, with its offset                 |            4.067 |            2.586 |            2.383 |         -36% |         -41% |
| `parse("2350 mV", Voltage)`: reading a value from text                |            8.728 |            6.521 |            6.490 |         -25% |         -26% |
| `wire.dump(value)`: writing a value as text                           |            1.876 |            1.334 |            1.197 |         -29% |         -36% |
| `model_validate` of a Pydantic field `Annotated[Voltage, Quantity]`   |           10.212 |            7.750 |            7.665 |         -24% |         -25% |
| `repr(value)`: display cost, not construction                         |            4.070 |            3.773 |            3.513 |          -7% |         -14% |
| `value.auto_scale()`: the unit that reads best                        |           11.464 |            7.905 |            6.994 |         -31% |         -39% |
| `value.to(VOLT)`: a conversion to another unit                        |            1.868 |            1.547 |            1.298 |         -17% |         -31% |
| `value.float_in(VOLT)`: a plain `float` at a hardware boundary        |            1.971 |            1.370 |            1.069 |         -30% |         -46% |
| `a + b`: `Voltage + Voltage`, steady-state hot-loop addition          |            1.837 |            1.259 |            1.175 |         -31% |         -36% |
| `a < b`: `Voltage < Voltage`, a threshold check                       |            0.354 |            0.319 |            0.285 |         -10% |         -19% |
| `voltage * current` -> `Power`: one multiplication                    |            5.160 |            4.504 |            3.858 |         -13% |         -25% |
| `voltage / current` -> `Resistance`: Ohm's law, one division          |            5.470 |            4.670 |            4.047 |         -15% |         -26% |
| `window // step`: whole steps of a duration, exact                    |            2.532 |            1.694 |            1.567 |         -33% |         -38% |
| `rate * window`: the samples in a window, a count                     |            3.558 |            3.013 |            2.530 |         -15% |         -29% |

Everything that builds a quantity is faster on a newer interpreter, and by a lot.
A construction falls by a third on 3.12 (2.87 to 1.95 us) and by more than a third on 3.13 (1.80 us), and the `Fraction` conversion alone by more than 40 %, which fits a cost that is almost all Python and `Fraction` arithmetic.
Reading from text and validating a Pydantic field fall by about a quarter, and an addition by a third.
The cases that spend their time elsewhere gain less: a multiplication falls by 13 % and 25 %, a comparison by 10 % and 19 %, and `repr` by 7 % and 14 %, since display is dominated by the `Decimal` of the standard library, which is written in C.

## Conclusion

A single `Millivolt(x)` costs 2.88 us.
The `Fraction` conversion accounts for 0.93 us of that, about 32 %, and the class machinery around it for the remaining 1.96 us, about 68 %.
Against a raw float divide, which does no checking at all, a construction costs roughly 200 times as much.

Batch construction over a Python list costs almost the same per value as a single call (2.87 us against 2.88 us), since no vectorized path exists yet.
`Voltage.of(x, MILLIVOLT)` costs the same, 2.82 us, since every unit constructor is built on it, and an affine construction, `Celsius(x)`, costs 4.04 us, 1.4 times as much, since it adds the offset and checks the reading against absolute zero.

Reading a value from text with `parse` costs 8.50 us, about 2.9 times a construction, and a Pydantic field validates a text for 9.99 us, 1.5 us more than `parse` alone.
Writing a value as text with `wire.dump` costs 1.90 us, less than a construction.
Displaying a value costs 4.00 us, about 1.4 times a construction, and `auto_scale()`, which finds the unit that reads best, costs 11.53 us, 4 times a construction and the dearest single operation measured.
Construction and arithmetic never touch `Decimal`, since storage and arithmetic stay in `Fraction` end to end; `parse` and `repr` are where it comes in.

At a hardware boundary the cost is below a construction: a conversion with `to(VOLT)` costs 1.90 us and a plain `float` with `float_in(VOLT)` costs 2.01 us.

Arithmetic that keeps the dimension is cheap: an addition costs 1.84 us and a comparison 0.35 us, the cheapest `kuchka` operation measured.
Arithmetic that changes the dimension costs about three times an addition: a multiplication costs 5.11 us and a division 5.31 us, because both go through the dimension-exponent-vector `_promote` path and a registry lookup, not just scaling.
Exact whole steps are in between, a `//` costing 2.53 us, and the samples in a window, a product that ends in a plain number, cost 3.55 us.

On one core that is about 347,000 constructions, 542,000 additions, 196,000 multiplications, 188,000 divisions, and 395,000 whole-step divisions per second, and 2.9 million comparisons.
That serves configuration, reporting, and control loops at kilohertz rates.
An acquisition path in the MSa/s range keeps raw floats inside it and builds quantities where the values leave it.

Against the table that this file had before the work of this release, taken on the same machine and the same interpreter, nothing moved beyond the noise: a construction costs 2.88 us in both, reading from text 8.50 us against 8.37 (+1.6 %), display 4.00 against 3.96 (+1.0 %), an addition 1.84 against 1.94 (-4.7 %), a comparison 0.345 against 0.343, a multiplication 5.11 against 5.10, and a division 5.31 against 5.36 (-1.0 %).
