# Tooling guarantees

`kuchka` makes its safety claims through type annotations, so each claim is made about a tool.
This page says which tools a claim covers, what a tool may get wrong without the claim being broken, where the tools differ today, and what a feature that adds types has to do to keep the claims.

## What is promised

| Tier         | Releases                                          | Valid code | Refusals       | Checked         |
| ------------ | ------------------------------------------------- | ---------- | -------------- | --------------- |
| Held         | The newest `ty`, `mypy`, `pyright`, and `pyrefly` | accepted   | all of them    | on every change |
| Kept         | Older releases, down to the floor                 | accepted   | may be missing | on every change |
| Runtime only | Anything older                                    | no promise | no promise     | not checked     |

The held tier has every claim of the library, with the gaps listed below as the only exceptions.
A tool in the kept tier is not allowed to fail on the library, and a refusal that the newest tools make may be missing.
The library works at run time in every tier, and only the static promise differs.

The floor is `mypy` 1.11 today; `ty`, `pyright`, and `pyrefly` are held on their newest release only.
`pyrefly` is held on its `strict` preset.
A project that runs it with no configuration of its own gets the settings of its `mypy` configuration and the looser `legacy` preset, so name the preset in `[tool.pyrefly]`.
The floor is reviewed at every minor release and only moves forward, so that it is a release no more than about a year old, and a move is a changelog line.
The oldest supported Python is the oldest minor version that has not reached the end of its life, which is 3.11 until October 2027.

## Weaker, never wrong

An older tool may be weaker than the newest ones and may not be wrong.
The two ways to differ are not the same:

- **A refusal is missing.** The tool accepts something the runtime refuses, such as `abs` of a quantity that has none. The runtime still raises, so the safety is weaker and nothing breaks. This is allowed below the held tier, and is recorded below.
- **A valid use is refused or the tool fails.** The tool reports an error on code that is right when it runs, or crashes on an annotation. Nothing at run time can undo that, so it is held to the rule below.

### Valid code

**The documented API is accepted by every held and kept checker.**
The documented API is what the reference and the guides show a reader to write: the modules under `docs/examples` and the accepted lines of the typing fixtures, which the tests run through the checkers.
A refusal of it blocks a release.

**A limit of a checker is acceptable when another documented spelling passes it.**
It is then listed below with the releases it applies to, held by a test, and the spelling that passes is given.
A spelling that every held checker accepts is preferred to an ignore comment.
A limit that has no such spelling blocks a release.

A floor never takes a feature away. A feature ships when the held tools enforce it, and a tool below the held tier gets the same annotations and enforces what it can.

## Where a checker differs today

| Checker   | Releases      | Where                               | What happens                                | Held by                               |
| --------- | ------------- | ----------------------------------- | ------------------------------------------- | ------------------------------------- |
| `ty`      | 1.x           | `a + b`, `a - b`, `a < b`, `a >= b` | two different quantities are accepted       | an expected failure                   |
| `mypy`    | 1.11 to 2.4   | a method with a constrained `self`  | accepted on types it is not constrained to  | refusals tested on `ty` and `pyright` |
| `mypy`    | every release | `x: Vector3[Time] = wire.load(...)` | an annotation of another vector type passes | an expected failure                   |
| `mypy`    | every release | `converter=parse_field(Voltage)`    | valid code is refused                       | an expected failure                   |
| `pyrefly` | 1.5.3         | the constructor of a Pydantic model | an argument of another type is accepted     | an expected failure                   |
| `pyrefly` | 1.5.3         | `type(x).of(...)` on a bound `x`    | valid code is refused                       | the library names the class first     |
| `pyrefly` | 1.5.3, strict | `isinstance(x, Vector2 \| Vector3)` | valid code is refused; a tuple is accepted  | the library passes a tuple            |

The refusals of valid code each have a spelling that passes:

| Refused                             | Passes every held checker                           |
| ----------------------------------- | --------------------------------------------------- |
| `converter=parse_field(Voltage)`    | a [named converter](wire_form.md#in-an-attrs-class) |
| `type(x).of(...)`                   | `cls: type[Q] = type(x)`, then `cls.of(...)`        |
| `isinstance(x, Vector2 \| Vector3)` | `isinstance(x, (Vector2, Vector3))`                 |

An expected failure is a strict `xfail` in a contract test, which fails once the checker refuses the line, so that the row is removed when the gap is closed.

**`ty` and the sum of two quantities.**
`ty` reads the `Self` of an operand as the type of the argument, so `Volt(5) + Ampere(2)` is a `Voltage | Current` and not an error.
A vector is not affected, because its class is generic and `ty` refuses `Vector3[Length] + Vector3[Force]`.

**`mypy` and a constrained `self`.**
`mypy` does not enforce the type a `self` is constrained to, so a method that exists for some quantity types is accepted on the others, on every release from 1.11 to 2.4.1.

**`mypy` and a vector that is read.**
Before 2.2, `mypy` types `Vector3[Length]` as a call of the constructor, which refuses a valid annotation on `x: Vector3[Length] = wire.load(text, Vector3[Length])`.
`parse`, `load`, and `from_dict` therefore also take any callable that returns a vector, and `mypy` then accepts a vector of another type read into the annotation.

The uncertainty readers take the nominal quantity class (`Voltage`) instead of an
overloaded generic constructor (`Uncertain[Voltage]`). This lets old mypy infer
`Uncertain[Voltage]` from the target without relying on constructor overload order.

A method that exists only for some quantity types, such as `abs` on a wrapper of a quantity, is declared with a `self` bound to what supports it: `def __abs__(self: Wrapper[_A]) -> Wrapper[_A]` with `_A` bound to `SupportsAbs[Any]`.
`ty` and `pyright` refuse the wrapper of an `Angle` or a `Temperature`, and accept the wrapper of a `Voltage`.
`mypy` accepts all of them on every release from 1.11 to 2.4.1, and the runtime raises for the two.
A descriptor in place of the method does not close the gap on mypy, and on mypy 1.11 and 1.15 it refuses the valid case, which is not allowed.

## How the types of a generic container are built

A container that is generic over quantities (a vector, an array, a value with an uncertainty) needs the result type of every operator, and a checker cannot compute it from the dimensions.
`tools/generate_overloads.py` writes them from the registry, which is what the operators return at run time, so the two cannot disagree.

- The tool writes the operators into a module of their own, as a mixin with one overload list per operator and a delegation to `_operate(method, other)`.
- The container is written by hand. It derives from the mixin and implements `_operate`, so the behaviour is hand-written, small, and checked by `mypy --strict`.
- The `self` of each overload names the quantity type, and the result names the container: `def __mul__(self: _ArrayOperators[Voltage], other: Array[Current]) -> Array[Power]`.
- For exact and uncertain arrays, binary overloads with the same receiver and result combine their exact operand types in a union. The generator does not widen a quantity to a base class or combine different results, and numeric scaling, reciprocals of numbers, and powers keep their original signatures.
- A container declares the forms it has: container with container, container with a quantity in either order, container with a number, powers, `dot`, and listed tables such as a cross product.
  A pair the registry has no result for is not declared, so a checker refuses it.
- A container with its own type variable, because it holds more than linear quantities, names it in the specification, and it names any quantity type as a kind, whatever its shape.
- The kinds a plain number scales are listed when a shape is not scaled, such as a point on a scale, and a container with no meaning for `number / container` turns the reciprocal off.
- The constructor of a container is typed by a type variable constrained to the quantity types, which the tool writes into the module of the mixin, and a constraint is never joined: `Vector3(Metre(1), Second(1), Metre(0))` is refused by every checker, where a bound type variable would be joined to `LinearQuantity`.

<!-- doc-test: skip a specification for the generator tool, not library code -->

```python
Container(
    module="kuchka.numpy",
    name="QuantityArray",
    operators="kuchka._array_operators",
    with_containers=True,
    with_quantities=True,
    powers=True,
)
```

### Why the module is left out of the mypy run

mypy compares the overloads of one method pairwise, so the time to check a module grows with the square of their number, and from 2.5 it reports `performance-limit` for a method with 50 or more and compares fewer of them.
The generator puts an ignore for that report on the first overload of such a method, and names `unused-ignore` in it so that the older releases stay quiet.
For one container with every linear type declared, about 6,600 overloads, the measurement on one machine was:

| What runs                                  | Time   |
| ------------------------------------------ | ------ |
| `mypy` 2.4 `--strict`, the module checked  | 133 s  |
| `mypy` 2.5 `--strict`, the module checked  | 13 s   |
| `mypy` 2.5 `--strict`, the module left out | 1.7 s  |
| `ty`, the module and the container         | 0.14 s |
| `pyright`, the module and the container    | 10.8 s |

The project's `mypy` configuration lists each generated module with `ignore_errors`, which leaves its errors out and keeps its types, so the hand-written container is still checked against them.
A test holds the list to the containers the tool knows.
`ty` and `pyright` check the generated module in full.

### What it costs a user

A user who imports the container pays for loading the overloads, and `mypy` checks an installed package lightly.
For the same container, a small file that imports it, on the same machine, against a file that imports only `kuchka`:

| Checker   | Cold      | Warm   |
| --------- | --------- | ------ |
| `mypy`    | +0.6 s    | 0.13 s |
| `pyright` | +2.2 s    | -      |
| `ty`      | about 0 s | -      |

For checkers other than Pyright, the budget of a feature is one second over a core-only file.
For cold Pyright, compare against the same workload on a pinned baseline wheel,
using the separate [import and arithmetic budgets](../../benchmarks/README.md#installed-wheel-type-checking).
`benchmarks/typecheck.py --user-file` checks both workloads against an installed
wheel, with separate results for core quantities, exact arrays, traces, scalar
uncertainty, and uncertain arrays.
The generator refuses a container of more than 16,000 overloads.
Investigate a reproducible timing regression without weakening the types or
refusals of existing operations.

## Adding a feature that is generic over quantities

1. Name the quantity types it holds with one type variable, defined once, so that the shapes it accepts are decided in one place.
2. Declare the products, quotients, powers, `dot`, and listed tables through the generator, and write the rest of the signatures by hand with `Self` where an operand is the same kind. Mind the `ty` gap above for `+`, `-`, and ordering.
3. Hold the types against the runtime on every held checker: the type each operator infers, and each refusal, for every declared pair. The container tests of the generator are the model.
4. List the generated module in the `mypy` overrides, and run `benchmarks/typecheck.py` against the budget.
5. Run the tests on the oldest supported `mypy`: valid code must be accepted there, and a refusal that the tool does not make is recorded in the table above, with a test that holds it.
6. Declare an operation that exists for some types only with a constrained `self`, and test its refusals on the tools that enforce them.
7. Add the gap to the table above when a tool is weaker, and leave the feature in.
