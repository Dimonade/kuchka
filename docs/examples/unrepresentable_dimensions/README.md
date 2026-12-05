# Working around an unrepresentable intermediate dimension

Some engineering formulas pass through a physical dimension that your application doesn't need as a first-class type.

For example, a fuse datasheet rates the energy that melts the fuse as

I²t, in A²·s,

the square of a `Current` times a `Time`.
`Current * Current` is a `CurrentSquared`, but a current squared times a time has no registered type, and unless your project defines that intermediate dimension, kuchka raises `UnrepresentableDimensionError`.

The same principle appears in resistor networks:
parallel resistance is most naturally computed through `Conductance`, because `1 / Resistance` is already representable.

| File                      | Purpose                                  |
| ------------------------- | ---------------------------------------- |
| `circuit_helpers.py`      | `parallel()`, `series()`, `melts_fuse()` |
| `demo.py`                 | Example execution                        |
| `test_circuit_helpers.py` | Unit tests                               |

## The pattern

Keep the public API fully typed.
Drop to `.value_in(unit)` only for the single unrepresentable intermediate, then immediately leave it with a typed quantity or a decision.

```python
def melts_fuse(
    fault_current: Current, clearing_time: Time, melting_i2t: Decimal
) -> bool:
    return (
        fault_current.value_in(AMPERE) ** 2 * clearing_time.value_in(SECOND)
        >= melting_i2t
    )
```

The function accepts a `Current` and a `Time`, and exposes raw numbers only for the intermediate value that has no registered dimension: the datasheet's A²·s.
The magnitudes are always in canonical units, so `Kiloampere(2)` and `Milliampere(2_000_000)` give the same answer.

## Parallel and series resistance

Parallel resistance stays entirely within typed arithmetic by converting resistances into conductances:

```python
def parallel(*resistors: Resistance) -> Resistance:
    total = 1 / resistors[0]
    for resistor in resistors[1:]:
        total = total + 1 / resistor
    return 1 / total
```

Because `1 / Resistance` produces a `Conductance`, no manual unit conversion is needed.

## Running it

```bash
cd docs/examples/unrepresentable_dimensions
python demo.py
pytest
```

## Takeaway

Use typed quantities everywhere they are representable.
When a formula genuinely requires an unregistered intermediate dimension, read the values out with `value_in(unit)` for that step alone and immediately return to a typed quantity or a decision.
