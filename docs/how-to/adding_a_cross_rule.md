# Adding a cross rule

A cross product of two vectors is declared for a pair of types and for no other, because it is not the product of the two quantities: a `Length` times a `Force` is an energy, and the cross product of a lever and a force is a torque.
This page adds a pair, and uses the pairs that exist, `Velocity` with `MagneticFluxDensity` and `Length` with `Force`, as its worked examples.

## 1. Check the formula and the result type

Write the formula of the pair and name the type it gives, and check that the type is registered: the cross product of two vectors has a result only where `kuchka` has a type for it.
Ask whether the product of the two quantities is that type.
If it is, as for a `Velocity` and a `MagneticFluxDensity`, which multiply into an `ElectricFieldStrength`, nothing more than the rule is needed.
If it is not, as for the torque, the pair also needs a builder (step 3).

## 2. Add the rule and the types

Add `(left, right, result)`, as names, to `CROSS_RULES` in `src/kuchka/_vector_kinds.py`, in the order of the table, which is how the pair of a velocity and a flux density is written:

<!-- doc-test: skip the table of a source file, shown as it is written there -->

```python
CROSS_RULES = (
    ("AngularVelocity", "Length", "Velocity"),
    ("Length", "Force", "Torque"),
    ("Length", "Length", "Area"),
    ("Velocity", "MagneticFluxDensity", "ElectricFieldStrength"),
)
```

A pair is declared for vectors of its two types, so each of them must be in `KINDS` of the same file, and a type that is not there is added with its name.
A type that is added also gets the products with a quantity, the dot product, and, where it has a square, `norm_squared()`, which is a few overloads for each, so add only the types of a physical vector.

## 3. Give the builder, if the product is not the result

The cross product is built from the products of the components, `left * right`, and the result has to be the type of the rule.
For a velocity and a flux density the product is an `ElectricFieldStrength`, and nothing more is needed.
For a length and a force the product is an energy, and the rule says torque, so the function that gives the right type is added to `_BUILDERS` in `src/kuchka/vectors.py`, and the torque is built from the force and the lever arm as `Torque.from_force` builds it:

<!-- doc-test: skip the builders of a source file, shown as they are written there -->

```python
_BUILDERS = {
    ("Length", "Force"): lambda length, force: Torque.from_force(force, length),
}
```

A rule whose builder, or product, gives another type than the rule names fails when it runs, with the pair and the two types.

## 4. Generate the overloads

```console
uv run python tools/generate_overloads.py
```

The tool writes the `cross` overloads of `Vector3` and the `cross_z` overloads of `Vector2` from the table, so the types a checker infers are the ones the table names.
`--check` fails when they are out of date, as it does for every generated overload.

## 5. Test it

The contract test of the overloads runs every declared overload and has each type checker infer its type, so the new pair is covered once the overloads are generated, and the test of the cross rules compares the table with the declarations.
Add the case that fixes the physics, a worked value, to `tests/behaviour/test_vector_products.py`: the cross product of two simple vectors, with the answer written out by hand, as the one for a velocity and a flux density is:

<!-- doc-test: skip a test of the repository, shown as it is written there -->

```python
def test_the_cross_product_of_a_velocity_and_a_flux_density_is_a_field() -> None:
    velocity = Vector3(MetrePerSecond(1), MetrePerSecond(0), MetrePerSecond(0))
    flux = Vector3(Tesla(0), Tesla(1), Tesla(0))
    assert repr(velocity.cross(flux)) == "Vector3(0 V/m, 0 V/m, 1 V/m)"
```

## 6. Document it

Add the row to the table of [Vectors](../concepts/vectors.md#products-the-dot-product-and-the-cross-product), and a line to the changelog if a user would notice.
