# Measurement uncertainty: design proposal

This page records what the `uncertainty` branch builds and why.
It describes the library as it will be, not as it is, so it is a proposal and not a concept page.
When the feature is released, the concept page `docs/concepts/uncertainty.md` replaces it and this file is removed.

## Summary

`kuchka.uncertainty.Uncertain[Q]` pairs a quantity with its standard uncertainty and carries the uncertainty through arithmetic, to first order, with the result type kuchka already gives the quantities.
`Q` stays what it is, and a quantity that does not need an uncertainty never meets this module.

<!-- doc-test: skip proposed API, not implemented yet -->

```python
from kuchka import Ampere, Milliampere, Millivolt, Power, Volt
from kuchka.uncertainty import Uncertain, plus_minus

v = plus_minus(Volt(5.00), Millivolt(10))
i = plus_minus(Ampere(0.500), Milliampere(2))

p: Uncertain[Power] = v * i
p.nominal  # 2.5 W
p.uncertainty  # 0.01118... W
p.lower_bound()  # 2.4888... W
p.upper_bound(k=2)  # 2.5223... W
f"{p:.3f}"  # '2.500 ± 0.011 W'
```

## A wrapper, and what stays the same

- `Uncertain[Q]` is a separate type that holds a `Q`. It is not a subclass of `Q`, so a function that takes a `Voltage` does not accept an `Uncertain[Voltage]`. Dropping the uncertainty is a visible `.nominal`.
- A quantity is never promoted to an `Uncertain` with an uncertainty of zero. The one place an exact quantity meets an `Uncertain` is an operator, such as `v / Ohm(10)`, and there the exact operand counts as having none.
- Nothing in `import kuchka` loads the module, and no quantity type changes its behaviour or its signatures.

## Semantics

### What the number means

- The uncertainty is a **standard uncertainty**: one standard deviation, in the sense of the GUM (JCGM 100). A specification limit, such as the accuracy of a multimeter, is a bound and not a standard uncertainty, so it is not the value to pass without converting it.
- It is a **marginal**: the uncertainty of this value on its own. The documentation promises nothing about how two values are related, so a model with correlations can be added later without changing what `.uncertainty` means.
- `lower_bound(k=1)` and `upper_bound(k=1)` are the nominal minus and plus `k` standard uncertainties. At `k=1` the interval covers about 68% for a normal distribution, so a pass or fail check chooses its `k`.
- The uncertainty is a quantity of the difference type of `Q`: `Q` itself for linear, modular, and pure logarithmic quantities; `TemperatureDelta` for `Temperature`; `Time` for `Instant`; and `LogarithmicRatio` for a referenced logarithmic level. It is never negative, and it can be zero.

### Independence

Every input is taken as independent of every other, including two uses of one variable.
`x - x` is `sqrt(2)` times the uncertainty of `x` and not zero, and `x * x` has a relative uncertainty of `sqrt(2)` times that of `x`, where `x ** 2` has twice.
The documentation says so with those two examples, and `**` with an integer exponent has its own rule so that the common case is right.

### Propagation

For independent inputs the result is first order:

| Operation         | Uncertainty of the result                                                                              |
| ----------------- | ------------------------------------------------------------------------------------------------------ |
| `a + b`, `a - b`  | `sqrt(ua**2 + ub**2)`                                                                                  |
| `k * a`, `a / k`  | `abs(k) * ua`, or `ua / abs(k)`, for an exact number `k`                                               |
| `a * b`           | `sqrt((abs(b) * ua)**2 + (abs(a) * ub)**2)`                                                            |
| `a / b`           | `sqrt((ua / abs(b))**2 + (abs(a / b) * ub / abs(b))**2)`                                               |
| `a ** n`, `n` int | `abs(n) * abs(a ** n) * ua / abs(a)`; `0 ** n` is zero for `n > 1`, and a division by zero for `n < 0` |

Each term is computed with the arithmetic of the quantity types, so the registry, the angle bridges, and the result type apply to the uncertainty as they do to the nominal.
An operation that `Q` refuses, such as `Temperature + Temperature` or scaling a temperature, is refused for `Uncertain[Q]`, with the same error.
A result that is not a quantity, such as a frequency times a time, is refused as well, because there is no `Uncertain` of a plain number.

### Exactness

A magnitude in kuchka is an exact `Fraction`, and the propagation keeps it exact as far as mathematics allows:

- scaling by a number, and a sum with a single non-zero term, stay exact;
- a sum of squares that is the square of a rational, such as 3 and 4 giving 5, is exact;
- any other square root is evaluated in `Decimal` at the active context precision and stored as the exact `Fraction` of that result, as the conversions of `Decibel` do. The `Radian` does not set the precedent: it uses a fixed rational pi, and not the context.

## Coverage: every quantity type

An operation is available on `Uncertain[Q]` when it is available on `Q`, and the rule has no exceptions by unit or by family.
A contract test discovers the quantity types from the class hierarchy, so a type added later is covered without an edit, and a type that cannot be wrapped fails the suite.

| Shape                        | Uncertainty is     | Operations                                  |
| ---------------------------- | ------------------ | ------------------------------------------- |
| Linear                       | `Q`                | `+`, `-`, `*`, `/`, `**`, scaling, negation |
| Affine                       | delta of `Q`       | point and delta arithmetic only, no scaling |
| Modular (`Angle`)            | `Q`                | wrap-around `+` and `-`, scaling, negation  |
| Pure logarithmic (ratio)     | `Q`                | `+`, `-`, scaling, `/`, negation            |
| Referenced logarithmic level | `LogarithmicRatio` | point and ratio arithmetic only, no scaling |

`abs(Uncertain[Q])` is deliberately absent.
While `ty` (1.x) and `pyright` enforce constrained or overloaded `self` on `__abs__`, `mypy` (through 2.4) still accepts `abs(Uncertain[Angle])` whenever the generic class defines a `__abs__` method, and a callable generic descriptor that closes that hole on `mypy` 2.4, `pyright`, and `ty` is still bypassed by `mypy` 1.11 (the `typing-min` floor), which ignores descriptor `__get__` during `SupportsAbs` protocol matching.
Supporting it while `mypy` 1.11 is supported would therefore create a known static/runtime disagreement, against the library's typing policy.

## Static typing

### How

A checker cannot infer that a voltage times a current is a power from the dimensions, so each product is declared as an overload.
The quantity types already do that, and the declarations are generated from the runtime by `tools/generate_overloads.py`.
`Uncertain` follows the same approach and extends the generator, so the declarations cannot disagree with the runtime.

- `Uncertain` is invariant in `Q`, so `Uncertain[Voltage] + Uncertain[Current]` is an error and not a join to `LinearQuantity`.
- `.uncertainty` is typed by a descriptor with overloaded `__get__`: the delta type for an affine `Q`, and `Q` for the rest.
- The constructor and `plus_minus` take a type variable constrained to every quantity type that is its own uncertainty type, which the generator writes out, so `plus_minus(Volt(5), Ampere(1))` is an error.
  A bound would not do: a checker joins a voltage and a current to `LinearQuantity`, and a constraint is never joined.
  The constructor is `__new__`, because ty reads the class again from the arguments of an `__init__`.
- `+`, `-`, and scaling are a few generic overloads. Only the products and quotients of two quantity types need a table, one entry per pair the runtime accepts.

### What a spike measured

A prototype wrapped all 117 concrete quantity types (113 linear, `Temperature`, `Instant`, `Angle`, and `LogarithmicRatio`) with generated overloads for `Uncertain` with `Uncertain`, `Uncertain` with an exact quantity, and an exact quantity with `Uncertain`, about 5,500 overloads in all.
The runtime and the table agreed on all 1,818 pairs of `*` and `/` in each of the three forms, 5,454 expressions, and mypy, pyright, and ty inferred the declared type for every one of them, and rejected a wrong assertion.
The timings are from one Windows machine with Python 3.11, mypy 2.4.1, pyright 1.1.414, and ty 0.0.107:

| What runs                                               | Without the module | With it |
| ------------------------------------------------------- | ------------------ | ------- |
| mypy, a user file, cold cache, kuchka installed         | 1.6 s              | 2.1 s   |
| mypy, a user file, warm cache                           | 0.4 s              | 0.5 s   |
| pyright, a small user file                              | 1.9 s              | 3.1 s   |
| ty, a small user file                                   | 0.25 s             | 0.31 s  |
| `mypy --strict src/kuchka`, cold cache, module left out | 2.9 s              | -       |
| `mypy --strict src/kuchka`, cold cache, module checked  | -                  | 116 s   |

mypy checks the overloads of an installed package lightly, so a user pays about half a second at start.
Each `Uncertain` expression in a user file costs about 15 ms in mypy and 20 ms in pyright.
The cost that matters is on kuchka itself: mypy compares overloads pairwise, and the time grows with the square of the number of overloads of one method:

| Overloads in the module                       | mypy on the module |
| --------------------------------------------- | ------------------ |
| `Uncertain` with `Uncertain`: 1,862           | 22 s               |
| and with an exact quantity: 3,688             | 84 s               |
| and an exact quantity with `Uncertain`: 5,514 | 100 s              |

### Policy

- The generated overloads live in a module of their own. kuchka's own mypy run leaves that module out, and ty and pyright, which are fast on it, check it. The hand-written code stays under `mypy --strict`.
- The budgets are hard acceptance criteria of the typing ticket: `mypy --strict src/kuchka` at most 5 s over the 2.9 s above, a user file at most 1 s over its baseline, and an expression at most 25 ms.
- If a budget fails, the overloads for an exact quantity with `Uncertain` and the other way round are dropped first, because they are two thirds of the table. The operators still work and return `Uncertain` of an unknown quantity.

## Display

The display follows the GUM: the uncertainty is shown to a small number of significant digits, and the nominal to the same decimal place, so that no digit of the nominal is more precise than the uncertainty.

- With no format spec, `repr` and `str` show the uncertainty to two significant digits: `2.500 ± 0.011 W`.
- A spec with a precision and `f` is a number of decimal places for both, as for a quantity: `f"{p:.3f}"` is `2.500 ± 0.011 W`.
- A spec with a precision and `g` is a number of significant digits of the uncertainty, so `f"{p:.1g}"` is `2.50 ± 0.01 W`.
- The uncertainty is shown in the display unit of the nominal, so `Volt(5)` with `Millivolt(10)` reads `5.000 ± 0.010 V`.
- Ties round away from zero, as the rest of the display does, and the value is rounded once from its exact form.

These points are settled in the display ticket, with an implementation in hand:

- whether `g` is the right letter, since the `Decimal` format reads it as significant digits of the whole number and may switch to an exponent, where this display is always positional;
- the text for an uncertainty of zero, and for a carry such as 0.0996 rounding to 0.10;
- the delta unit shown beside an affine nominal: `Celsius` with a `TemperatureDelta` reads `20.0 ± 0.5 °C`, and the difference of two temperatures reads in the delta unit.

## Boundaries

The text form lives in `kuchka.wire`, which is the one place that decides what an `Uncertain` is written as, and `kuchka.pydantic`, `kuchka.msgspec`, and `kuchka.attrs` call it, as they do for a quantity.
They ship together.
The form is the nominal and the uncertainty, each as a quantity with its unit, so that both display units read back: `5 V ± 10 mV`, with `+/-` accepted on reading.
A mapping carries `value`, `unit`, and `uncertainty`.
A value that is read back is an independent source, because a correlation does not survive a boundary.

## Keeping containers open

Vectors, arrays, traces, and phasors are not part of this work, and these choices keep them possible:

- `Uncertain` is the outermost layer: `Uncertain[Vector3[Q]]`, and not `Vector3[Uncertain[Q]]`. An element that is an object per number would make arrays slow and could not hold a relation between components. The uncertainty of a container has the shape of the container.
- The propagation works through a small internal protocol: a canonical magnitude and construction of the same uncertainty type and display unit from a new magnitude.
  Root-sum-of-squares uses the shared exact `internal.roots.square_root`: a perfect square remains a `Fraction`, and an irrational root uses the active `Decimal` context.
  The engine does not depend on scalar storage, so a future container can implement the protocol with its own component-wise magnitude and root.
  Each shape names its uncertainty type with a class method and not with a list of classes.
- Static typing for a container is limited to `+`, `-`, and scaling. A table of products multiplies by the number of containers, and the containers themselves have no way to declare it.
- The independence assumption is weakest for containers, because a rotation correlates components and an offset correlates samples. The marginal meaning of `.uncertainty` is what lets a covariance be added later.

## Out of scope

- Containers, vectors, and phasors, as above.
- Correlations and covariance.
- Coverage distributions, and a constructor that takes a specification limit, such as a percent of the reading plus a percent of the range.
- Constants with their uncertainty, such as the CODATA values.
- `Bounds` on an `Uncertain` field.
- The `uncertainties` package. It works on floats and so is not exact, and it tracks correlations, so an expression could give a different answer from the one here.

## Work breakdown

Every ticket is a working deliverable with its tests and documentation, and lands on the `uncertainty` branch.
The module is not exported from `kuchka` until the last ticket.

| Ticket | Delivers                                                                    | Size   | After      |
| ------ | --------------------------------------------------------------------------- | ------ | ---------- |
| U-0    | This proposal                                                               | small  | -          |
| U-1    | The container: validation, bounds with `k`, equality, hash, pickle          | small  | U-0        |
| U-2    | Propagation of `+`, `-`, negation, and scaling, and exact quadrature        | medium | U-1        |
| U-3    | Propagation of `*`, `/`, and integer powers, with exact operands            | medium | U-2        |
| U-4    | The display, rounding to the GUM, and unit conversion                       | medium | U-1        |
| U-5    | Static typing: the generator, the descriptor, the fixtures, and the budgets | large  | U-3        |
| U-6    | `kuchka.wire`: text, mapping, and parsing                                   | medium | U-4, U-5   |
| U-7    | `kuchka.pydantic`                                                           | medium | U-6        |
| U-8    | `kuchka.msgspec`                                                            | medium | U-6        |
| U-9    | `kuchka.attrs`                                                              | small  | U-6        |
| U-10   | The export, the concept page, the example, and the changelog                | medium | U-7 to U-9 |

## Decisions made

- The uncertainty is a standard uncertainty and a marginal, with independent inputs, documented as such.
- The wrapper is outside `Q`, with no implicit conversion in either direction, and an exact operand counts as having no uncertainty.
- Every shape is covered, and an operation is refused exactly where the quantity refuses it.
- The propagation is exact where it can be, and uses the active `Decimal` context for an irrational root.
- The overloads are generated, `Uncertain` is invariant, and mypy leaves the generated module out of kuchka's own run.
- The display follows the GUM, with a choice of significant digits, and the points above are settled in the display ticket.
- The integrations ship together, behind one text form.
- The module is not exported from `kuchka` before the last ticket.
