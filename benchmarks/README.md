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
Every timing includes the loop of the timer itself, 6.7 ns per iteration here, a little under half of the raw float row.

The unit of every figure is the microsecond per sample, `us/sample`, where a sample is one execution of the case, and `MSa/s` is the same figure as millions of samples per second.
Lower is faster in the first, and higher is faster in the second.
In the tables that compare two columns, the change is in percent, and a negative change is faster.

## Results

The figures below are from Python 3.11 and the version of `kuchka` named in the environment.

```text
environment:
  python:   3.11.16 (CPython)
  platform: Linux-6.18.67-1-lts-x86_64-with-glibc2.44
  machine:  x86_64
  decimal:  C (_decimal)
  version:  0.3.0
  kuchka:   /home/dimonade/repositories/kuchka/src/kuchka/__init__.py
  method:   best of 7 repeats, each at least 0.2 s
  loop:     6.7 ns per empty iteration
```

| Case                                                                  | us/sample |   MSa/s | spread |
| --------------------------------------------------------------------- | --------: | ------: | -----: |
| `raw / 1000.0`: a raw float divide, no correctness guarantees         |    0.0153 | 65.3243 |   0.9% |
| `Fraction(raw) * SCALE`: the conversion `kuchka` inherits, no wrapper |    0.9646 |  1.0367 |   0.3% |
| `Millivolt(x)`: a single `kuchka` construction                        |    2.8549 |  0.3503 |   0.0% |
| `Millivolt(x)` over a batch of 1000 raw readings                      |    2.8346 |  0.3528 |   0.2% |
| `Voltage.of(x, MILLIVOLT)`: a unit held as a value                    |    2.8093 |  0.3560 |   0.1% |
| `Celsius(x)`: an affine construction, with its offset                 |    4.0501 |  0.2469 |   0.1% |
| `parse("2350 mV", Voltage)`: reading a value from text                |    8.5103 |  0.1175 |   0.2% |
| `wire.dump(value)`: writing a value as text                           |    1.8588 |  0.5380 |   0.4% |
| `model_validate` of a Pydantic field `Annotated[Voltage, Quantity]`   |    9.8896 |  0.1011 |   0.8% |
| `repr(value)`: display cost, not construction                         |    3.9726 |  0.2517 |   0.7% |
| `value.auto_scale()`: the unit that reads best                        |   11.3442 |  0.0882 |   0.6% |
| `value.to(VOLT)`: a conversion to another unit                        |    1.8552 |  0.5390 |   0.2% |
| `value.float_in(VOLT)`: a plain `float` at a hardware boundary        |    1.9319 |  0.5176 |   0.1% |
| `a + b`: `Voltage + Voltage`, steady-state hot-loop addition          |    1.8114 |  0.5521 |   1.2% |
| `a < b`: `Voltage < Voltage`, a threshold check                       |    0.3500 |  2.8573 |   1.2% |
| `voltage * current` -> `Power`: one multiplication                    |    5.1557 |  0.1940 |   0.5% |
| `voltage / current` -> `Resistance`: Ohm's law, one division          |    5.5055 |  0.1816 |   1.9% |
| `window // step`: whole steps of a duration, exact                    |    2.6031 |  0.3842 |   0.4% |
| `rate * window`: the samples in a window, a count                     |    3.5499 |  0.2817 |   0.4% |

Every row reproduces within 2 %, which is the margin to read a difference of two figures against.

### Python versions

The same cases on five interpreters, in microseconds per sample, best of 7 repeats, with the change from 3.11 in percent.
The empty loop costs 7.4, 6.2, 5.2, 6.2, and 4.8 ns per iteration on them.
3.15 is a release candidate, `3.15.0rc1`.

| Case                                                                  | 3.11 (us/sample) | 3.12 (us/sample) | 3.13 (us/sample) | 3.14 (us/sample) | 3.15 (us/sample) | 3.12 vs 3.11 | 3.13 vs 3.11 | 3.14 vs 3.11 | 3.15 vs 3.11 |
| --------------------------------------------------------------------- | ---------------: | ---------------: | ---------------: | ---------------: | ---------------: | -----------: | -----------: | -----------: | -----------: |
| `raw / 1000.0`: a raw float divide, no correctness guarantees         |            0.015 |            0.016 |            0.015 |            0.024 |            0.016 |          +9% |          +1% |         +59% |          +6% |
| `Fraction(raw) * SCALE`: the conversion `kuchka` inherits, no wrapper |            0.873 |            0.504 |            0.467 |            0.604 |            0.499 |         -42% |         -46% |         -31% |         -43% |
| `Millivolt(x)`: a single `kuchka` construction                        |            2.782 |            1.933 |            1.752 |            2.237 |            1.771 |         -30% |         -37% |         -20% |         -36% |
| `Millivolt(x)` over a batch of 1000 raw readings                      |            2.801 |            1.953 |            1.757 |            2.229 |            1.755 |         -30% |         -37% |         -20% |         -37% |
| `Voltage.of(x, MILLIVOLT)`: a unit held as a value                    |            2.792 |            1.900 |            1.716 |            2.209 |            1.727 |         -32% |         -39% |         -21% |         -38% |
| `Celsius(x)`: an affine construction, with its offset                 |            3.955 |            2.509 |            2.367 |            2.923 |            2.352 |         -37% |         -40% |         -26% |         -41% |
| `parse("2350 mV", Voltage)`: reading a value from text                |            8.369 |            6.648 |            6.468 |            8.364 |            6.161 |         -21% |         -23% |          -0% |         -26% |
| `wire.dump(value)`: writing a value as text                           |            1.841 |            1.316 |            1.151 |            1.520 |            1.161 |         -29% |         -37% |         -17% |         -37% |
| `model_validate` of a Pydantic field `Annotated[Voltage, Quantity]`   |            9.726 |            8.057 |            7.746 |            9.861 |            7.568 |         -17% |         -20% |          +1% |         -22% |
| `repr(value)`: display cost, not construction                         |            4.050 |            3.786 |            3.653 |            4.560 |            2.587 |          -7% |         -10% |         +13% |         -36% |
| `value.auto_scale()`: the unit that reads best                        |           11.438 |            7.740 |            6.981 |            8.682 |            7.108 |         -32% |         -39% |         -24% |         -38% |
| `value.to(VOLT)`: a conversion to another unit                        |            1.859 |            1.595 |            1.281 |            1.538 |            1.255 |         -14% |         -31% |         -17% |         -33% |
| `value.float_in(VOLT)`: a plain `float` at a hardware boundary        |            1.915 |            1.394 |            1.037 |            1.301 |            1.041 |         -27% |         -46% |         -32% |         -46% |
| `a + b`: `Voltage + Voltage`, steady-state hot-loop addition          |            1.793 |            1.239 |            1.194 |            1.425 |            1.146 |         -31% |         -33% |         -21% |         -36% |
| `a < b`: `Voltage < Voltage`, a threshold check                       |            0.336 |            0.300 |            0.279 |            0.336 |            0.269 |         -11% |         -17% |          +0% |         -20% |
| `voltage * current` -> `Power`: one multiplication                    |            5.036 |            4.505 |            3.789 |            4.359 |            3.552 |         -11% |         -25% |         -13% |         -29% |
| `voltage / current` -> `Resistance`: Ohm's law, one division          |            5.306 |            4.612 |            4.001 |            4.619 |            3.756 |         -13% |         -25% |         -13% |         -29% |
| `window // step`: whole steps of a duration, exact                    |            2.470 |            1.660 |            1.528 |            1.919 |            1.478 |         -33% |         -38% |         -22% |         -40% |
| `rate * window`: the samples in a window, a count                     |            3.447 |            3.019 |            2.503 |            2.916 |            2.435 |         -12% |         -27% |         -15% |         -29% |

Everything that builds a quantity is faster on a newer interpreter, and by a lot.
A construction falls by 30 % on 3.12 (2.78 to 1.93 us), by 37 % on 3.13 and 36 % on 3.15 (1.75 and 1.77 us), and the `Fraction` conversion alone by more than 40 %, which fits a cost that is almost all Python and `Fraction` arithmetic.
Reading from text and validating a Pydantic field fall by about a fifth to a quarter, writing a value and an addition by a third, and a multiplication or a division by 11 to 29 %.

3.14 is the exception, and the likely cause is the interpreter and not `kuchka`: it is slower than both of its neighbours on every row, the raw float divide included, which is 59 % slower than on 3.11 where 3.12, 3.13, and 3.15 are 1 to 9 % off, and its empty loop is 6.2 ns against 5.2 and 4.8.
A construction still falls by 20 % on it, and reading from text and Pydantic validation do not fall at all.
Treat its column as a property of this build of this interpreter on this machine.

Display moves least, and in one place most: `repr` falls by 7 % and 10 % on 3.12 and 3.13 and rises by 13 % on 3.14, since display is dominated by the `Decimal` of the standard library, which is written in C, and then falls by 36 % on 3.15, which none of the others show.

### Against the previous release

The same script on the same interpreter and the same machine, for the release 0.2.0 installed from the index and for this tree.
`Voltage.of`, `float_in`, `//`, and the counts are new in this release, and have no earlier figure.

On Python 3.11:

| Case                                                                  | 0.2.0 (us/sample) | this tree (us/sample) | change |
| --------------------------------------------------------------------- | ----------------: | --------------------: | -----: |
| `raw / 1000.0`: a raw float divide, no correctness guarantees         |             0.013 |                 0.013 |    +3% |
| `Fraction(raw) * SCALE`: the conversion `kuchka` inherits, no wrapper |             0.908 |                 0.891 |    -2% |
| `Millivolt(x)`: a single `kuchka` construction                        |             2.862 |                 2.814 |    -2% |
| `Millivolt(x)` over a batch of 1000 raw readings                      |             2.889 |                 2.831 |    -2% |
| `Voltage.of(x, MILLIVOLT)`: a unit held as a value                    |                 - |                 2.788 |      - |
| `Celsius(x)`: an affine construction, with its offset                 |             4.126 |                 4.042 |    -2% |
| `parse("2350 mV", Voltage)`: reading a value from text                |             8.471 |                 8.663 |    +2% |
| `wire.dump(value)`: writing a value as text                           |             2.140 |                 1.846 |   -14% |
| `model_validate` of a Pydantic field `Annotated[Voltage, Quantity]`   |            10.051 |                10.144 |    +1% |
| `repr(value)`: display cost, not construction                         |             3.855 |                 4.132 |    +7% |
| `value.auto_scale()`: the unit that reads best                        |            11.492 |                11.602 |    +1% |
| `value.to(VOLT)`: a conversion to another unit                        |             2.100 |                 1.897 |   -10% |
| `value.float_in(VOLT)`: a plain `float` at a hardware boundary        |                 - |                 2.000 |      - |
| `a + b`: `Voltage + Voltage`, steady-state hot-loop addition          |             1.994 |                 1.794 |   -10% |
| `a < b`: `Voltage < Voltage`, a threshold check                       |             0.338 |                 0.357 |    +5% |
| `voltage * current` -> `Power`: one multiplication                    |             5.125 |                 5.009 |    -2% |
| `voltage / current` -> `Resistance`: Ohm's law, one division          |             5.425 |                 5.277 |    -3% |
| `window // step`: whole steps of a duration, exact                    |                 - |                 2.489 |      - |
| `rate * window`: the samples in a window, a count                     |                 - |                 3.464 |      - |

On Python 3.15, the newest interpreter:

| Case                                                                  | 0.2.0 (us/sample) | this tree (us/sample) | change |
| --------------------------------------------------------------------- | ----------------: | --------------------: | -----: |
| `raw / 1000.0`: a raw float divide, no correctness guarantees         |             0.015 |                 0.015 |    +1% |
| `Fraction(raw) * SCALE`: the conversion `kuchka` inherits, no wrapper |             0.474 |                 0.474 |    -0% |
| `Millivolt(x)`: a single `kuchka` construction                        |             1.953 |                 1.767 |   -10% |
| `Millivolt(x)` over a batch of 1000 raw readings                      |             1.932 |                 1.730 |   -10% |
| `Voltage.of(x, MILLIVOLT)`: a unit held as a value                    |                 - |                 1.753 |      - |
| `Celsius(x)`: an affine construction, with its offset                 |             2.491 |                 2.331 |    -6% |
| `parse("2350 mV", Voltage)`: reading a value from text                |             6.466 |                 6.285 |    -3% |
| `wire.dump(value)`: writing a value as text                           |             1.344 |                 1.180 |   -12% |
| `model_validate` of a Pydantic field `Annotated[Voltage, Quantity]`   |             7.851 |                 7.518 |    -4% |
| `repr(value)`: display cost, not construction                         |             2.605 |                 2.616 |    +0% |
| `value.auto_scale()`: the unit that reads best                        |             7.481 |                 7.210 |    -4% |
| `value.to(VOLT)`: a conversion to another unit                        |             1.527 |                 1.270 |   -17% |
| `value.float_in(VOLT)`: a plain `float` at a hardware boundary        |                 - |                 1.052 |      - |
| `a + b`: `Voltage + Voltage`, steady-state hot-loop addition          |             1.392 |                 1.126 |   -19% |
| `a < b`: `Voltage < Voltage`, a threshold check                       |             0.270 |                 0.272 |    +1% |
| `voltage * current` -> `Power`: one multiplication                    |             4.025 |                 3.628 |   -10% |
| `voltage / current` -> `Resistance`: Ohm's law, one division          |             4.244 |                 3.836 |   -10% |
| `window // step`: whole steps of a duration, exact                    |                 - |                 1.482 |      - |
| `rate * window`: the samples in a window, a count                     |                 - |                 2.450 |      - |

Nothing is slower beyond the noise, and what builds a result from existing state is faster.
A construction costs 2 % less on 3.11 and 10 % less on 3.15, an addition 10 % and 19 % less, a conversion with `to` 10 % and 17 % less, writing a value as text 14 % and 12 % less, and a multiplication or a division 2 to 3 % and 10 % less, which fits the private constructor that builds a result without a guard that an object just made does not need.
Reading from text, Pydantic validation, and `auto_scale()` are within 4 % of 0.2.0 on both interpreters.

Two rows are above 0.2.0 on 3.11 and level on 3.15: `repr`, 7 % above, and the comparison, 5 % above.
The same tree measured 3.97 to 4.13 us for `repr` and 0.336 to 0.357 us for `a < b` across the runs of this file on 3.11, so both lie at the edge of what two runs differ by.

## Conclusion

A single `Millivolt(x)` costs 2.85 us.
The `Fraction` conversion accounts for 0.96 us of that, about 34 %, and the class machinery around it for the remaining 1.89 us, about 66 %.
Against a raw float divide, which does no checking at all, a construction costs roughly 190 times as much.

Batch construction over a Python list costs almost the same per value as a single call (2.83 us against 2.85 us), since no vectorized path exists yet.
`Voltage.of(x, MILLIVOLT)` costs the same, 2.81 us, since every unit constructor is built on it, and an affine construction, `Celsius(x)`, costs 4.05 us, 1.4 times as much, since it adds the offset and checks the reading against absolute zero.

Reading a value from text with `parse` costs 8.51 us, 3.0 times a construction, and a Pydantic field validates a text for 9.89 us, 1.4 us more than `parse` alone.
Writing a value as text with `wire.dump` costs 1.86 us, less than a construction.
Displaying a value costs 3.97 us, about 1.4 times a construction, and `auto_scale()`, which finds the unit that reads best, costs 11.34 us, 4 times a construction and the dearest single operation measured.
Construction and arithmetic never touch `Decimal`, since storage and arithmetic stay in `Fraction` end to end; `parse` and `repr` are where it comes in.

At a hardware boundary the cost is below a construction: a conversion with `to(VOLT)` costs 1.86 us and a plain `float` with `float_in(VOLT)` costs 1.93 us.

Arithmetic that keeps the dimension is cheap: an addition costs 1.81 us and a comparison 0.35 us, the cheapest `kuchka` operation measured.
Arithmetic that changes the dimension costs about three times an addition: a multiplication costs 5.16 us and a division 5.51 us, because both go through the dimension-exponent-vector `_promote` path and a registry lookup, not just scaling.
Exact whole steps are in between, a `//` costing 2.60 us, and the samples in a window, a product that ends in a plain number, cost 3.55 us.

On one core that is about 350,000 constructions, 552,000 additions, 194,000 multiplications, 182,000 divisions, and 384,000 whole-step divisions per second, and 2.9 million comparisons.
That serves configuration, reporting, and control loops at kilohertz rates.
An acquisition path in the MSa/s range keeps raw floats inside it and builds quantities where the values leave it.

Against 0.2.0 on the same machine this release is no slower beyond the noise, and 12 to 19 % faster at an addition, a conversion, and writing a value as text, on the newest interpreter.
The interpreters 3.12, 3.13, and 3.15 take 30 to 37 % off a construction, and 3.14 is an outlier of its own build.

## Arrays

A `QuantityArray` adds a fixed cost to each NumPy operation: the checks, and the wrapper around the result.
The table is written by `uv run python benchmarks/arrays.py --write`, on one million samples, best of seven.
Ingestion with the default scan reads every sample once more, so borrowing with `allow_nonfinite=True` is the fast path.
Comparisons and reductions first look for samples that are not finite, which is why a mask and a mean take about twice the raw operation: a limit check must not pass over a dropout.

<!-- arrays:begin -->

Python 3.11.15, NumPy 2.4.6, x86_64.

| Case                             | `kuchka`, ms | NumPy, ms | Ratio | Spread |
| -------------------------------- | -----------: | --------: | ----: | -----: |
| ingestion, copy and scan         |        0.946 |     0.557 |   1.7 |   25 % |
| ingestion, borrowed with scan    |        0.369 |     0.346 |   1.1 |   16 % |
| ingestion, borrowed without scan |        0.005 |     0.000 |   n/a |  148 % |
| conversion, V to mV              |        0.598 |     0.560 |   1.1 |   14 % |
| product, V times A               |        0.911 |     0.840 |   1.1 |    5 % |
| sum of two arrays                |        0.605 |     0.556 |   1.1 |    5 % |
| read-out, same unit              |        0.006 |     0.000 |   n/a |  196 % |
| mask against a limit             |        0.700 |     0.315 |   2.2 |   10 % |
| mean                             |        0.683 |     0.297 |   2.3 |   12 % |
| rms                              |        1.229 |     0.870 |   1.4 |   16 % |

<!-- arrays:end -->

## Refreshing the results

The results of this file are what these commands print, in the order of the sections.
If you wish to recreate them -- run them on a quiet machine, one after another and with nothing else running, since two figures of one run compare and two of different machines do not.
Each prints the Markdown to paste, and the sentences that quote a figure are the ones to reread after.

```sh
uv run python benchmarks/construction.py
uv run python benchmarks/matrix.py 3.11 3.12 3.13 3.14 3.15
uv run python benchmarks/matrix.py 3.11 --against 0.2.0
uv run python benchmarks/matrix.py 3.15 --against 0.2.0
```

1. The first is the environment block and the table of Results, on the default interpreter, which is the oldest the package supports.
2. The second is the table of Python versions, and its bullet lines are the loop costs that the text quotes.
3. The third and the fourth are the two tables against the previous release, on the oldest and on the newest interpreter, where `0.2.0` is the release before the one that is being cut.
   They refuse to run when the release was shadowed by the working tree, and say where `kuchka` was imported from.

`just bench 0.2.0` runs the four of them, with the previous release as its argument.

For where the time of one construction goes, per function:

```sh
uv run python benchmarks/construction.py --profile
```

## Installed-wheel type checking

```sh
uv run python benchmarks/typecheck.py --user-file
uv run python benchmarks/typecheck.py --user-file --checkers mypy pyright --baseline-wheel PATH
```

The script builds the checkout's wheel, installs it with the `numpy` extra into a temporary environment outside the checkout, and runs the available checkers against that environment.
It measures separate import-only and checked arithmetic files for core quantities, exact arrays, traces, scalar uncertainty, and uncertain arrays. The arithmetic includes mixed exact/uncertain and reflected operands.
Every check must pass, including the arithmetic files' exact `assert_type` checks, for the script to report a time for that row.

For a before/after comparison, build the baseline wheel before making the change and pass it with `--baseline-wheel PATH`. Both wheels must support the same imports. The candidate comes from the current checkout unless you pass `--wheel PATH`. The script isolates the two installations, reports their NumPy and checker versions, alternates their run order per workload, and shows the candidate's percentage change. Negative is faster.
Use `--repeats N` to choose the sample count for each median and observed range. Compare the ranges as well as the medians; a small difference inside the run-to-run spread is not conclusive.
Cold times start a fresh checker process; warm mypy times use a cache primed separately for each file.
These are CLI timings, not editor-session timings.

For cold Pyright, use the wheel built from `992e801` as the reference until the
next baseline is recorded. Compare each workload with the same workload on that
wheel in the same run, using the same checker and Python versions:

```sh
git worktree add --detach ../kuchka-typecheck-baseline 992e801
uv build --wheel --out-dir ../kuchka-typecheck-baseline/dist ../kuchka-typecheck-baseline
uv run --group pyright python benchmarks/typecheck.py --user-file --checkers pyright --repeats 3 --baseline-wheel ../kuchka-typecheck-baseline/dist/kuchka-0.3.0-py3-none-any.whl
```

- **Import-only budget:** at most `max(0.25 s, 10%)` above the reference median for
  that feature. This catches accidental dependencies in opt-in imports.
- **Arithmetic budget:** at most `max(0.50 s, 10%)` above the reference median for
  that feature. Compare exact and uncertain workloads separately.

The fixed allowances leave room for CLI startup and run-to-run noise.
If a result crosses its budget, repeat on a quiet machine with more samples and
inspect the ranges before treating it as a regression. The goal is to preserve
or improve today's cost without giving up exact inference or operand refusals.

The benchmark is not a CI timing gate. The installed-wheel CI checks correctness separately:

```sh
uv run --no-project python .ci/run_consumer_tests.py wheel --typing
```

That runs the core tests before installing the NumPy extra, then tests import isolation, runtime propagation, exact inference, and intentional refusals with the four supported checkers.
