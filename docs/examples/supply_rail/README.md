# A supply rail through a load step

An oscilloscope captures a 12 V rail while a load switches on.
The test report wants the ripple, the deepest droop and when it happened, and whether the rail stayed inside its limits.

The capture is a `Trace[Voltage]`: two thousand samples in millivolts on an exact time grid.
The limits are typed quantities, so a limit written in volts is checked against samples in millivolts without a conversion in the code.

| File              | What it is                                         |
| ----------------- | -------------------------------------------------- |
| `capture.py`      | The acquisition, computed here, and the analysis   |
| `demo.py`         | Run this: prints the report                        |
| `test_capture.py` | Tests for `capture.py`                             |

The example needs the `numpy` extra.

```sh
python demo.py
```

```text
Capture: 2000 samples at 1 MSa/s, from -500 µs
Ripple, peak to peak: 79 mV
Ripple, RMS:          28.4 mV
Deepest droop:        11600 mV at 0 µs
Band 11400 mV to 12600 mV: pass
Ripple limit 120 mV: pass
First samples for the plot, in volts: [12.05, 12.074, 12.088, 12.088]
```

Three things in the analysis are worth copying.

- The windows are cut by time, with `between`, which refuses a window that reaches outside the record.
- `argmin` finds the sample and `time_at` gives its exact time, with no floating point time axis in between.
- Plain numbers leave through `float_in`, once, for the plot.

[Array quantities](../../concepts/arrays.md) explains what is exact and what is floating point.
