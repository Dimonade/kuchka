# Measurement uncertainty: design proposal

This page records what the `uncertainty` branch builds and why.
It describes the library as it will be, not as it is, so it is a proposal and not a concept page.
When the feature is released, the concept page `docs/concepts/uncertainty.md` replaces it and this file is removed.

## Summary

`kuchka.uncertainty.Uncertain[Q]` pairs a quantity with its standard uncertainty and carries the uncertainty through arithmetic, to first order, with the result type kuchka already gives the quantities.
`Q` stays what it is, and a quantity that does not need an uncertainty never meets this module.

```python
from kuchka import Ampere, Milliampere, Millivolt, Power, Volt
from kuchka.uncertainty import Uncertain, plus_minus

v = plus_minus(Volt(5.00), Millivolt(10))
i = plus_minus(Ampere(0.500), Milliampere(2))

p: Uncertain[Power] = v * i
assert f"{p}" == "2.500 ± 0.011 W"
assert f"{p:.3f}" == "2.500 ± 0.011 W"
assert f"{p:.1g}" == "2.50 ± 0.01 W"
p.nominal  # 2.5 W
p.uncertainty  # 0.01118... W
p.lower_bound()  # 2.4888... W
p.upper_bound(k=2)  # 2.5223... W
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

Every input is taken as independent of every other, including two uses of the same variable.
Because `Uncertain` holds only a marginal value and standard uncertainty, with no variable identity or correlation graph, repeating an operand treats each occurrence as an independent reading rather than cancelling:

- `x - x` has nominal `0` and uncertainty `sqrt(2) * ux`, **not** zero;
- `x / x` has nominal `1` and relative uncertainty `sqrt(2) * ux / abs(x)`, **not** zero;
- `x * x` has relative uncertainty `sqrt(2) * ux / abs(x)`, whereas `x ** 2` has `2 * ux / abs(x)`.

The documentation states these cases loudly, and `**` with an integer exponent has its own rule so that powers of one reading are propagated as one variable.

### Propagation

For independent inputs the result is first order:

| Operation         | Uncertainty of the result                                                                              |
| ----------------- | ------------------------------------------------------------------------------------------------------ |
| `a + b`, `a - b`  | `sqrt(ua**2 + ub**2)`                                                                                  |
| `-a`, `abs(a)`    | `ua`                                                                                                   |
| `k * a`, `a / k`  | `abs(k) * ua`, or `ua / abs(k)`, for an exact number `k`                                               |
| `a * b`           | `sqrt((abs(b) * ua)**2 + (abs(a) * ub)**2)`                                                            |
| `a / b`           | `sqrt((ua / abs(b))**2 + (abs(a / b) * ub / abs(b))**2)`                                               |
| `a ** n`, `n` int | `abs(n) * abs(a ** n) * ua / abs(a)`; `0 ** n` is zero for `n > 1`, and a division by zero for `n < 0` |

First-order GUM propagation linearises around the nominal values, so its standard uncertainty ceases to be a reliable summary where curvature or folding dominates over the interval:

- For `a / b` (and `1 / b` or negative powers `b ** -n`), linearisation requires `ub << abs(b)`. As the divisor's uncertainty `ub` approaches `abs(b)` (and once `b ± k * ub` approaches or crosses zero), the true quotient distribution becomes strongly skewed and heavy-tailed (with no finite variance if `b` can be zero), so the first-order result understates or misrepresents the spread.
- For `abs(a)` and even powers (`a ** 2`, `a ** 4`) when `abs(a)` is not large compared with `ua` (such as `0 V ± 10 mV`), folding or squaring around zero makes the output non-Gaussian; `abs(0 V ± 10 mV)` returns `0 V ± 10 mV`, and `(0 m ± 5 cm) ** 2` returns `0 m² ± 0 m²` because the first derivative at zero is zero.

Each term is computed with the arithmetic of the quantity types, so the registry, the angle bridges, and the result type apply to the uncertainty as they do to the nominal.
`Uncertain` refuses every operation whose quantity arithmetic is refused, raising the same error:

- **`Angle`** supports wrap-around `+` and `-`, negation, and scaling by a plain number, and refuses `abs`, `*` (`Angle * Angle` and `Angle * Q`), `/`, `1 / Angle`, and `**` (rates and bridges use linear `AngularDisplacement`, not modular `Angle`).
- **Affine points** (`Temperature`, `Instant`) and **referenced logarithmic levels** (`PowerLevel`, `VoltageLevel`) support only point-and-difference `+` and `-`; scaling by a number, negation, `abs`, `*`, `/`, and `**` are all refused.
- **`LogarithmicRatio`** supports `+`, `-`, negation, `abs`, scaling by a number, and `LogarithmicRatio / LogarithmicRatio -> Uncertain[Proportion]`, and refuses `*`, `1 / ratio`, and `**`.
- Any product or quotient whose dimensions cancel to a plain `Fraction` (such as `Frequency * Time`, `SampleRate * Time`, or `BaudRate * Time`) raises `InvalidMeasurementError`, because there is no `Uncertain` of a plain number.

### Exactness and equality

A magnitude in kuchka is an exact `Fraction`, and the propagation keeps it exact as far as mathematics allows:

- scaling by a number, and a sum with a single non-zero term, stay exact;
- a sum of squares that is the square of a rational, such as 3 and 4 giving 5, is exact;
- any other square root is evaluated in `Decimal` at the active context precision (28 significant digits by default) and stored as the exact `Fraction` of that result, as the conversions of `Decibel` do. The `Radian` does not set the precedent: it uses a fixed rational pi, and not the context.

`Uncertain` equality (`==`) and `hash` are **exact** on the canonical `Fraction` magnitudes of `(nominal, uncertainty)`, matching `ScalarQuantity` (`5 V ± 10 mV == 5000 mV ± 0.01 V` is `True`, with no implicit tolerance).
Because each irrational square root is rounded to the active `Decimal` precision and stored back as an exact `Fraction`, two algebraically equivalent chains of operations can differ at around `1e-28` in `.uncertainty` and compare unequal under `==`.
Approximate checks compare `.nominal` and `.uncertainty` explicitly with `is_close`.

## Coverage: every quantity type

An operation is available on `Uncertain[Q]` when it is available on `Q`, and the rule has no exceptions by unit or by family.
A contract test discovers the quantity types from the class hierarchy, so a type added later is covered without an edit, and a type that cannot be wrapped fails the suite.

| Shape                        | Uncertainty is     | Operations                                         |
| ---------------------------- | ------------------ | -------------------------------------------------- |
| Linear                       | `Q`                | `+`, `-`, `*`, `/`, `**`, scaling, negation, `abs` |
| Affine                       | delta of `Q`       | point and delta arithmetic only, no scaling        |
| Modular (`Angle`)            | `Q`                | wrap-around `+` and `-`, scaling, negation         |
| Pure logarithmic (ratio)     | `Q`                | `+`, `-`, scaling, `/`, negation, `abs`            |
| Referenced logarithmic level | `LogarithmicRatio` | point and ratio arithmetic only, no scaling        |

`abs(Uncertain[Q])` ships with a constrained receiver: `def __abs__(self: Uncertain[_A]) -> Uncertain[_A]`, where `_A` is bound to the scalar shapes implementing `SupportsAbs` (`LinearQuantity | PureLogarithmicQuantity`, satisfying `_Q`'s `ScalarQuantity` upper bound on `Uncertain`).
Under [Tooling guarantees](../concepts/tooling_guarantees.md), `ty` and `pyright` enforce that bound—accepting `Voltage` and `LogarithmicRatio` and refusing `Angle`, `Temperature`, `Instant`, and referenced levels—while `mypy` (1.11 through 2.4) accepts all `Uncertain[Q]` due to its documented `self`-bound gap, with the runtime still raising `TypeError` where `Q` has no `abs`.

## Static typing

### How

A checker cannot infer that a voltage times a current is a power from the dimensions, so each product is declared as an overload.
`tools/generate_overloads.py` writes the operator overloads from the registry into a mixin module of their own (`kuchka._uncertain_operators`), and `Uncertain` derives from `_UncertainOperators[_Q]` and implements `_operate(method, other)`, keeping the hand-written `src/kuchka/uncertainty/` small and under `mypy --strict`.

- `Uncertain` is invariant in `Q`. On `mypy` and `pyright`, `Uncertain[Voltage] + Uncertain[Current]` is an error and not a join to `LinearQuantity`. Note the `ty` 1.x gap in [Tooling guarantees](../concepts/tooling_guarantees.md): anywhere an operator types its operand as `Self`, `ty` reads `Self` from the argument and accepts mixed kinds, so contract tests hold `ty` with a strict `xfail` rather than claiming every checker refuses a `Self`-typed mixed pair.
- `.uncertainty` is typed by a descriptor with overloaded `__get__`: the delta type for a point `Q`, and `Q` for the rest.
- The constructor and `plus_minus` take a type variable constrained to every quantity type that is its own uncertainty type, which the generator writes out, so `plus_minus(Volt(5), Ampere(1))` is an error.
  A bound would not do: a checker joins a voltage and a current to `LinearQuantity`, and a constraint is never joined.
  The constructor is `__new__`, because `ty` reads the class again from the arguments of an `__init__`.
- `+`, `-`, and negation are generated into the mixin with the other operators, including the point-and-difference overloads such as `Temperature - Temperature -> TemperatureDelta`, since written by hand their overload sets are past the limit at which `mypy` reports `performance-limit`. `abs` is written by hand on `Uncertain`.
- A product or quotient with no registered type is an error to every checker. For a
  voltage reading, the general `int` overload for `v ** n` returns
  `Uncertain[LinearQuantity]` and also matches the unregistered literal `v ** 3`.
  The cube is refused at runtime; see [Powers](../concepts/dimensional_algebra.md#powers).
- Before U-5 adds `Uncertain` to `CONTAINERS`, a small preparatory patch to `tools/generate_overloads.py` extends `Container` for the non-linear shapes `Uncertain` holds (which `Vector` and `QuantityArray` do not): per-kind `Numeric` scaling instead of blanket `-> Self` (which would falsely accept `Uncertain[Temperature] * 2`), non-linear types in `kinds`/`operands` and `Table` entries (such as `LogarithmicRatio / LogarithmicRatio -> Proportion`) with a `ScalarQuantity` mixin `TypeVar`, `Uncertain`'s `0`/`1`/`-1`/`Proportion ** int` power forms, and separate toggling of `Uncertain <op> Q` vs reflected `Q <op> Uncertain`.

### What a spike measured

A prototype wrapped all 117 concrete quantity types at the time (113 linear, `Temperature`, `Instant`, `Angle`, and `LogarithmicRatio`) with generated overloads for `Uncertain` with `Uncertain`, `Uncertain` with an exact quantity, and an exact quantity with `Uncertain`, about 5,500 overloads in all.
The runtime and the table agreed on all 1,818 pairs of `*` and `/` in each of the three forms, 5,454 expressions, and `mypy`, `pyright`, and `ty` inferred the declared type for every one of them, and rejected a wrong assertion.
The timings are from one Windows machine with Python 3.11, `mypy` 2.4.1, `pyright` 1.1.414, and `ty` 0.0.107 (and `benchmarks/typecheck.py` later measured `+2.2 s` on `pyright` at 6,600 overloads):

| What runs                                               | Without the module | With it |
| ------------------------------------------------------- | ------------------ | ------- |
| mypy, a user file, cold cache, kuchka installed         | 1.6 s              | 2.1 s   |
| mypy, a user file, warm cache                           | 0.4 s              | 0.5 s   |
| pyright, a small user file                              | 1.9 s              | 3.1 s   |
| ty, a small user file                                   | 0.25 s             | 0.31 s  |
| `mypy --strict src/kuchka`, cold cache, module left out | 2.9 s              | -       |
| `mypy --strict src/kuchka`, cold cache, module checked  | -                  | 116 s   |

`mypy` checks the overloads of an installed package lightly, so a user pays about half a second at start.
Each `Uncertain` expression in a user file costs about 15 ms in `mypy` and 20 ms in `pyright`.
The cost on `kuchka` itself comes from `mypy` comparing overloads of one method pairwise, which grows with the square of their number:

| Overloads in the module                       | mypy on the module |
| --------------------------------------------- | ------------------ |
| `Uncertain` with `Uncertain`: 1,862           | 22 s               |
| and with an exact quantity: 3,688             | 84 s               |
| and an exact quantity with `Uncertain`: 5,514 | 100 s              |

### Policy

- The policy follows [Tooling guarantees](../concepts/tooling_guarantees.md): held checkers (newest `ty`, `mypy`, and `pyright`) enforce every claim except the documented checker gaps; older kept releases down to the `typing-min` floor (`mypy` 1.11) may be weaker (missing a refusal where the runtime still raises) and never wrong (never refusing valid code or crashing), and must accept all valid `Uncertain` code. A floor never removes a feature.
- The generated mixin lives in `kuchka._uncertain_operators` and is listed in `[[tool.mypy.overrides]]` with `ignore_errors = true` in `pyproject.toml`. `ty`, `pyright`, and `pyrefly` check the generated module in full, and `mypy --strict` checks `src/kuchka/uncertainty/` against its types.
- Every operator is declared per type. A generic overload with a constrained type variable on `self` is not used, because `mypy` does not enforce the constraint there and accepts invalid code.
- `*` is the same in either order, so `__rmul__` is `__mul__` and costs no overloads.
- **Type-checking cost.** The original 1 s target was not met by every cold Pyright
  workload. Use separate [installed-wheel budgets](../../benchmarks/README.md#installed-wheel-type-checking)
  for imports and checked arithmetic, compared with a pinned baseline wheel.
  Keep the forms with exact operands, such as `v / Ohm(10)`, and their exact types
  and refusals when optimising overloads.

## Display

The display follows the GUM: the uncertainty is shown to a small number of significant digits, and the nominal to the same decimal place, so that no digit of the nominal is more precise than the uncertainty.

- With no format spec (`repr`, `str`, `""`, or `"g"`), the uncertainty is shown to **two significant digits** and the nominal is rounded to the same decimal place: `2.500 ± 0.011 W`.
- A spec with a precision and `g` (`.Ng`, `N >= 1`) chooses `N` significant digits of the uncertainty, so `f"{p:.1g}"` is `2.50 ± 0.01 W`. Unlike `Decimal`'s `g`, `Uncertain`'s `g` counts significant digits of the uncertainty (retaining trailing zeros within those digits) and is always positional, never switching to scientific notation; `.0g` and bare `f` without a `.precision` raise `ValueError`.
- A spec with a precision and `f` (`.Nf`, `N >= 0`) chooses `N` decimal places for both nominal and uncertainty, as for a quantity: `f"{p:.3f}"` is `2.500 ± 0.011 W` and `f"{p:.0f}"` is `3 ± 0 W`.
- Both parts are shown in the display unit of `.nominal` (`reading.unit`), so `Volt(5)` with `Millivolt(10)` reads `5.000 ± 0.010 V`, while `.nominal` and `.uncertainty` keep the display units they were built with.
- Ties round away from zero (`ROUND_HALF_UP`) and each number is rounded **once** from its exact `Fraction` independently of the caller's active `Decimal` context.
- **Carry:** the decimal place of the least significant digit is read from the *rounded* uncertainty (`rounded_unc.adjusted() - (N - 1)`), so `1.234 ± 0.0996 V` (or exact tie `0.0995 V`) at `2` significant digits shifts up a decade and renders `1.23 ± 0.10 V` rather than `1.234 ± 0.100 V`. When that least significant digit lies left of the decimal point (e.g. `1234 ± 25 V` at `.1g`), both render positionally rounded to that power of ten (`1230 ± 30 V`).
- **Zero uncertainty:** when `.uncertainty` is zero, `""` and `.Ng` have no leading non-zero uncertainty digit to pick a decimal place, so the nominal renders positionally at full `ScalarQuantity` precision alongside `0` (`5 ± 0 V`, `5.25 ± 0 V`); `.Nf` formats both to the requested `N` decimal places (`5.000 ± 0.000 V`).
- **Points and differences:** for an affine point or referenced logarithmic level, the uncertainty is converted into steps of the nominal's unit (`uncertainty_canonical / unit.scale`) and shown with the nominal's unit symbol: `plus_minus(Celsius(20), DeltaCelsius(0.5))` reads `20.00 ± 0.50 °C` (`20.0 ± 0.5 °C` at `.1g`), `.to(FAHRENHEIT)` reads `68.00 ± 0.90 °F`, `plus_minus(DecibelMilliwatt(-10), Decibel(0.5))` reads `-10.00 ± 0.50 dBm`, and subtracting two points produces an `Uncertain` of the difference type (`TemperatureDelta`, `Time`, `LogarithmicRatio`) displayed in its difference unit (`ΔK`, `s`, `dB`, convertible to `Δ°C` or `Δ°F` via `.to(...)`).
- **Formatting parts and unit conversion:** `reading.format_parts(spec)` returns `("nominal ± uncertainty", unit.symbol)` with `" ".join(reading.format_parts(spec)) == format(reading, spec)`. `reading.to(unit)` returns an equal `Uncertain` displaying in `unit` (converting both parts when they share a quantity type, and `.nominal` for a point on a scale), and `reading.auto_scale()` picks the ladder unit from `.nominal` when non-zero or from `.uncertainty` on `.nominal`'s ladder when `.nominal` is zero.

## Boundaries

The text form lives in `kuchka.wire`, which is the one place that decides what an `Uncertain` is written as, and `kuchka.pydantic`, `kuchka.msgspec`, and `kuchka.attrs` call it, as they do for a quantity.
They ship together.
The form is the nominal and the uncertainty, each as a quantity with its unit, so that both display units read back: `5 V ± 10 mV`, with `+/-` accepted on reading.
A mapping carries `value`, `unit`, and `uncertainty`, the last a mapping of its own `value` and `unit`, so that both display units survive.
A unit written once for both parts, as in `5 ± 0.01 V`, is refused, since it would have to be guessed.
A value that is read back is an independent source, because a correlation does not survive a boundary.

## Keeping containers open

Vectors, arrays, traces, and phasors are not part of this work, and these choices keep them possible:

- `Uncertain` is the outermost layer: `Uncertain[Vector3[Q]]`, and not `Vector3[Uncertain[Q]]`. An element that is an object per number would make arrays slow and could not hold a relation between components. The uncertainty of a container has the shape of the container.
- The propagation works through a small internal protocol: a canonical magnitude and construction of the same uncertainty type and display unit from a new magnitude.
  Root-sum-of-squares uses the shared exact `internal.roots.square_root`: a perfect square remains a `Fraction`, and an irrational root uses the active `Decimal` context.
  The engine does not depend on scalar storage, so a future container can implement the protocol with its own component-wise magnitude and root.
  Each shape names its uncertainty type with a class method and not with a list of classes.
- Each linear container (`Vector`, `QuantityArray`, and so on) declares its own single-container operator mixin through `CONTAINERS` in `tools/generate_overloads.py`, while cross-multiplying `Uncertain` with every container type would multiply those tables; `Uncertain` over containers therefore starts with `+`, `-`, and scaling.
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

| Ticket | Delivers                                                                                    | Size   | After      |
| ------ | ------------------------------------------------------------------------------------------- | ------ | ---------- |
| U-0    | This proposal                                                                               | small  | -          |
| U-1    | The container: validation, bounds with `k`, equality, hash, pickle                          | small  | U-0        |
| U-2    | Propagation of `+`, `-`, negation, `abs`, and scaling, and exact quadrature                 | medium | U-1        |
| U-3    | Propagation of `*`, `/`, and integer powers, with exact operands                            | medium | U-2        |
| U-4    | The display, rounding to the GUM, and unit conversion                                       | medium | U-1        |
| U-5    | Static typing: `_uncertain_operators` mixin, pre-U-5 generator hooks, fixtures, 1 s budgets | large  | U-3        |
| U-6    | `kuchka.wire` writes text and mappings; `kuchka.uncertainty.wire` reads them                  | medium | U-4, U-5   |
| U-7    | `kuchka.pydantic`                                                                           | medium | U-6        |
| U-8    | `kuchka.msgspec`                                                                            | medium | U-6        |
| U-9    | `kuchka.attrs`                                                                              | small  | U-6        |
| U-10   | The export, the concept page, the example, and the changelog                                | medium | U-7 to U-9 |

## Decisions made

- The uncertainty is a standard uncertainty and a marginal, with independent inputs (`x - x` is `sqrt(2) * ux`) and first-order limits documented explicitly.
- The wrapper is outside `Q`, with no implicit conversion in either direction, and an exact operand counts as having no uncertainty.
- Every shape is covered, `abs` ships for linear and pure logarithmic quantities with a constrained `self`, and every operation refused by `Q` (including arithmetic on `Angle` and points) is refused on `Uncertain[Q]`.
- The propagation is exact where it can be, uses the active `Decimal` context for an irrational root, and compares `(nominal, uncertainty)` `Fraction`s exactly under `==` and `hash`.
- The operator overloads live in generated `kuchka._uncertain_operators` (`ignore_errors = true` in `mypy`, checked in full by `ty`, `pyright`, and `pyrefly`), under the _weaker, never wrong_ policy in `docs/concepts/tooling_guarantees.md`.
- The display follows the GUM (positional `g` showing 2 significant digits of the uncertainty by default, `.Ng` for `N` significant digits, `.Nf` for `N` decimal places, carry read from the rounded uncertainty, full-precision nominal alongside `0` when uncertainty is zero, and point uncertainties scaled into steps of the nominal's unit), paired with `format_parts`, `unit`, `to`, and `auto_scale`.
- The integrations ship together, behind one text form.
- The module is not exported from `kuchka` before the last ticket.

## Vectors and arrays

Each container has its own class, so that `Uncertain` stays a wrapper of one quantity.
The rules of propagation and the types of results are shared.

- `UncertainVector2` and `UncertainVector3` come from `plus_minus`, and combine their components by the arithmetic of `Uncertain`.
- `UncertainArray` is imported from `kuchka.numpy.uncertain_array`, so exact array users do not load its overloads.
  It holds two `QuantityArray`, so units and result types are theirs, and its numbers are `float64`.
  It is built by its own constructor: an array overload on `plus_minus` costs every user of a scalar about 2 s of `pyright`.
- `UncertainArray.sum` and `.mean` require `correlated`. Independent errors add
  in quadrature; perfectly positively correlated errors add directly. There is
  no default. Treating identical shared errors as independent understates their
  contribution by a factor of the square root of the number of samples.
- For this release, keep the marginal-only model. After a vector or array is
  scaled by one uncertain gain, a later `norm` or `mean(correlated=False)` reads
  its error as independent between the parts. With otherwise exact inputs,
  reduce the exact samples or take the exact norm first and apply that gain once.
  Neither array flag handles a mix of independent and shared errors, or a shared
  error whose effects have opposite signs. A future design for those cases must
  retain signed covariances or source contributions without changing the
  marginal meaning of `.uncertainty`.
- A `Trace` takes no uncertainty. Exact arrays do not promote implicitly: use
  `UncertainArray.from_exact(samples) * gain` for an uncertain calibration gain.

