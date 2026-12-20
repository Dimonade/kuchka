# Tooling guarantees

`kuchka` makes its safety claims through type annotations, so each claim is made about a tool.
This page says which tools a claim covers, what a tool may get wrong without the claim being broken, where the tools differ today, and what a feature that adds types has to do to keep the claims.

## What is promised

| Tier         | Releases                               | Promise                                                                                                          |
| ------------ | -------------------------------------- | ---------------------------------------------------------------------------------------------------------------- |
| Held         | The newest `ty`, `mypy`, and `pyright` | Every claim of the library holds, and is checked on every change. The gaps listed below are the only exceptions. |
| Kept         | Older releases, down to the floor      | Valid code is accepted and no checker fails on the library. A refusal the newest tools make may be missing.      |
| Runtime only | Anything older                         | The library works at run time. It makes no static promise.                                                       |

The floor is `mypy` 1.11 today; `ty` and `pyright` are held on their newest release only.
The floor is reviewed at every minor release and only moves forward, so that it is a release no more than about a year old, and a move is a changelog line.
The oldest supported Python is the oldest minor version that has not reached the end of its life, which is 3.11 until October 2027.

## Weaker, never wrong

An older tool may be weaker than the newest ones and may not be wrong.
The two ways to differ are not the same:

- **A refusal is missing.** The tool accepts something the runtime refuses, such as `abs` of a quantity that has none. The runtime still raises, so the safety is weaker and nothing breaks. This is allowed below the held tier, and is recorded below.
- **A valid use is refused or the tool fails.** The tool reports an error on code the library says is valid, or crashes on an annotation. This is not allowed in any tier, because it keeps a user from adopting the library at all.

A floor never takes a feature away. A feature ships when the held tools enforce it, and a tool below the held tier gets the same annotations and enforces what it can.

## Where a checker is weaker today

| Checker            | What it does                                                                                                                                                                                                                                                                             | How it is held                                                                               |
| ------------------ | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------- |
| `ty` 1.x           | Accepts `+`, `-`, `<`, and `>=` between two different quantities: it reads the `Self` of the operand from the argument.                                                                                                                                                                  | A strict expected failure in the contract test, which fails once `ty` refuses the sum.       |
| `mypy` 1.11 to 2.4 | Does not enforce a constrained `self`: a method that exists for some quantity types is accepted on the others.                                                                                                                                                                           | The test of the feature runs its refusals on the tools that enforce them.                    |
| `mypy`             | Accepts a vector read into an annotation of another vector type, as in `x: Vector3[Time] = wire.load(text, Vector3[Length])`: before 2.2 it types `Vector3[Length]` as a call of the constructor and refuses a valid annotation, so the readers take any callable that returns a vector. | A strict expected failure in the contract test, which fails once the fallback is not needed. |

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

The budget of a feature is one second over the baseline of a file on any checker, and `benchmarks/typecheck.py` measures it for a container.
The tool refuses a container of more than 8,000 overloads, and a container that is over its budget declares fewer quantity types or drops the forms with a quantity on the left, which are the largest part of the table.

## Adding a feature that is generic over quantities

1. Name the quantity types it holds with one type variable, defined once, so that the shapes it accepts are decided in one place.
2. Declare the products, quotients, powers, `dot`, and listed tables through the generator, and write the rest of the signatures by hand with `Self` where an operand is the same kind. Mind the `ty` gap above for `+`, `-`, and ordering.
3. Hold the types against the runtime on every held checker: the type each operator infers, and each refusal, for every declared pair. The container tests of the generator are the model.
4. List the generated module in the `mypy` overrides, and run `benchmarks/typecheck.py` against the budget.
5. Run the tests on the oldest supported `mypy`: valid code must be accepted there, and a refusal that the tool does not make is recorded in the table above, with a test that holds it.
6. Declare an operation that exists for some types only with a constrained `self`, and test its refusals on the tools that enforce them.
7. Add the gap to the table above when a tool is weaker, and leave the feature in.
