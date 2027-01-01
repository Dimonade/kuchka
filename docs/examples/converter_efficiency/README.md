# Does the converter pass, and can the bench tell?

A 12 V to 5 V converter has to be at least 91 % efficient.
Board A-017 measures 91.29 %, so it passes, until someone asks how good the meter is.

With a handheld meter the result is `91.29 ± 0.64 %`.
At two standard uncertainties that reaches from 90.0 % to 92.6 %, on both sides of the limit, so the honest verdict is that this bench cannot tell.
The same board on a bench meter reads `91.292 ± 0.069 %`, and passes.

| File                 | What it is                                              |
| -------------------- | ------------------------------------------------------- |
| `converter.toml`     | The limit, the meters' accuracies, and the readings     |
| `efficiency.py`      | Uncertainty from accuracy, the efficiency, the verdicts |
| `demo.py`            | Run this: prints the report                             |
| `test_efficiency.py` | Tests for `efficiency.py`                               |

```sh
python demo.py
```

```text
Limit: at least 91 %, k = 2
A-017  handheld  91.29 ± 0.64 %  inconclusive
A-017  bench     91.292 ± 0.069 %  pass
A-018  handheld  89.51 ± 0.63 %  fail
A-018  bench     89.507 ± 0.068 %  fail

Where the handheld uncertainty on A-017 comes from:
  input voltage   0.077 %
  output voltage  0.144 %
  input current   0.544 %
  output current  0.405 %
```

Four things in the analysis are worth copying.

- A datasheet accuracy is a limit, not a standard uncertainty.
  Taken as equally likely anywhere inside, it is divided by the square root of three before it is used.
- The arithmetic is the arithmetic of the quantities: two `Voltage * Current` products and their quotient give an `Uncertain[Proportion]`, and a type checker knows it.
- The verdict has three answers.
  A board passes on its lower bound, fails on its upper bound, and is otherwise neither.
- The budget says what to buy.
  The two currents carry most of the uncertainty, so a better voltmeter alone changes little.

[Measurement uncertainty](../../concepts/uncertainty.md) explains what the numbers mean and what they assume.
