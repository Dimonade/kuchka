# A function generator's amplitude, with its waveform and its load

A function generator's amplitude is defined into the load it has been told about.
Told 50 Ω, a display of 2 Vpp is 2 Vpp across a terminated cable, and the same setting is 4 Vpp on an oscilloscope input of high impedance.
If the setting and the load that is connected disagree, the voltage is off by a factor of 2, and nothing complains.

The amplitude is also written three ways, as peak-to-peak volts, as effective (RMS) volts, and as a level in dBm.
The three are one signal only for a known waveform and load, so a program that range-checks the peak-to-peak value and leaves the other two to the instrument has checked a third of its inputs.

This example models the amplitude as a value that knows its waveform and its load, and checks a setting against the limits of the instrument whichever way it is written.
`kuchka` supplies the quantities, the power levels, and the arithmetic between them, and the example supplies what is particular to a generator.

| File                | Purpose                                                                            |
| ------------------- | ---------------------------------------------------------------------------------- |
| `generator_spec.toml` | The source impedance of the output, and the voltage limit for each load.           |
| `generator.py`      | The waveforms, the load, the offset, the three notations, and the limit check.     |
| `demo.py`           | Follows one setting through three loads, three notations, and three waveforms.     |
| `test_generator.py` | Checks the conversions are exact where they can be, and the limits hold.           |

## A signal is kept as its mean square

The effective (RMS) voltage of a signal is the root of its mean square, and a mean square is exact where the root is not.
A waveform is described by the share of its peak squared that is its mean square: a sine has 1/2 of it, a square wave all of it, and a triangle wave 1/3.
A `Signal` holds the mean square, a `VoltageSquared`, and reads the voltages and the power out of it:

```python
from kuchka import Ohm
from kuchka import Ratio
from kuchka import Volt

peak = Volt(1)  # a sine of 2 Vpp
mean_square = peak * peak * Ratio(0.5)  # 0.5 V², exactly
power = mean_square / Ohm(50)  # 10 mW, exactly
effective = mean_square.sqrt()  # 0.7071... V, the one irrational step
```

Because the mean square and the power are exact, a 2 Vpp sine into 50 Ω is exactly 10 dBm:

```python
from kuchka import PowerLevel
from kuchka.units import DECIBEL_MILLIWATT

PowerLevel.from_power(power).to(DECIBEL_MILLIWATT)  # 10 dBm
```

A 1 Vpp sine is 3.98 dBm, not +4, and the library says so.

## The load is a voltage divider

The source and the load form a divider, and the generator sets the open-circuit voltage that gives the amplitude into the load it was told about.
A load that is really connected takes its share of that, which is a `Proportion` of two resistances:

```python
source = Ohm(50)
told = Ohm(50) / (Ohm(50) + source)  # 1/2 of the open-circuit voltage
oscilloscope = Ratio(1)  # High Z draws no current and receives all of it
gain = oscilloscope / told  # 2: the factor that nothing complained about
```

An infinite resistance is no `Resistance`, so High Z is a type of its own in `generator.py`, and a level in dBm into it raises, since a load that draws no current takes no power.

## An offset is defined into the load too

A generator can add a constant voltage to the wave, an offset, which moves both extremes and changes how far the output reaches without changing the amplitude.
The offset is defined into the configured load like the amplitude, so the divider scales it too, and a 1.5 V offset told 50 Ω is 3 V on a High Z oscilloscope input.
The amplitude notations describe the alternating part, so the level in dBm does not move with the offset, and a true-RMS meter reads the offset in the effective voltage: a 2 Vpp sine at 1 V offset has an effective voltage of 0.707 V and a true-RMS reading of 1.225 V.

## One limit, in every notation and at any offset

The notations and the offset are read into one signal before the limit is looked at, so a limit on the largest voltage the output reaches holds for all of them:

```text
Limits into 50 Ω (at most 2.5 V), in any notation:

  accepted 4 Vpp
  accepted 1.5 Vrms
  accepted 12 dBm
  refused  20 dBm reaches 3.16 V into 50 Ω, and the limit is at most 2.5 V
  refused  2.5 V RMS reaches 3.54 V into 50 Ω, and the limit is at most 2.5 V

An offset moves the whole wave, so it reaches the limit first:

  accepted 2 Vpp at 1.5 V
  accepted 2 Vpp at -1.5 V
  refused  2 V peak-to-peak with an offset of 2 V reaches 3.00 V into 50 Ω, and the limit is at most 2.5 V
```

The limit is a `Bounds` of volts, read from the spec with its unit, and keyed by the load the generator was told about, since that is what the display means.

## Run it

From this directory:

```console
python demo.py
pytest
```

The demo prints the readouts of one 2 Vpp sine on each load, the three notations of one signal, the same peak on three waveforms, the limit checks above, and the offset.
