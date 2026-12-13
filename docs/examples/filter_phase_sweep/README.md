# The phase of a filter, from an FFT

A network analyzer, a lock-in amplifier, and a soundcard measurement end the same way: the stimulus and the response are recorded, an FFT turns each into a spectrum, and the phase of the response against the stimulus is read at each frequency.
That phase comes out as a position on a circle, within half a turn either side of zero, so a filter that lags by 248 degrees reads as a lead of 112.
Every question worth asking about a filter's phase is about the lag that has built up across the sweep: how far it has gone by a frequency, where it passes a limit, and how fast it is changing, which is the group delay.

This example measures four RC sections in a row with one recorded multisine.
It reads the wrapped phase of each bin, carries the readings into the phase that keeps counting, and takes the group delay and a limit from that.
`kuchka` supplies the angles, the frequencies, and the arithmetic between them, and `Angle.unwrapped` that joins the two.
The example supplies the signal processing: a multisine, a simulated response, an FFT, and the reading of a bin.

| File              | Purpose                                                                       |
| ----------------- | ----------------------------------------------------------------------------- |
| `sweep_spec.toml` | The acquisition, the four-section filter, the bins swept, and the lag limit.  |
| `sweep.py`        | The filter, the capture, the FFT, the reading of a bin, and the accumulation. |
| `demo.py`         | Measures the filter and prints its phase two ways, its delay, and the limit.  |
| `test_sweep.py`   | Checks the measurement against the filter's own phase, gain, and delay.       |

## What an FFT bin gives is an angle that wraps

The transfer function at a bin is the response over the stimulus, and its argument is the phase:

```python
transfer = response[k] / stimulus[k]
phase = Radian(cmath.phase(transfer))  # an Angle, a position on a circle
```

The number enters `kuchka` as an `Angle` because that is what it is: `cmath.phase` returns a value within half a turn of zero, which wraps, and an `Angle` has no order, since 350 degrees is as far before 10 degrees as it is after them.
Ask for one anyway and the error says what to use:

```python
read = Degree(112)
read < Degree(-248)  # TypeError: Angle is a position on a circle and has no order ...
```

## The accumulated phase keeps counting

`Angle.unwrapped` carries an accumulated `AngularDisplacement` forward by a new reading, to the turn nearest the one before:

```python
total = RadianDisplacement(0)
for reading in readings:
    total = reading.phase.unwrapped(total)
```

The first reading starts nearest zero, so a lag is negative from the first bin, and each next one follows the short way round, which holds while the phase moves less than half a turn between neighbouring bins.
Here it moves at most 6.7 degrees, so the sweep could be about twenty-five times coarser.
The arithmetic is exact, so a long record does not drift, and it displays in radians because the readings were in radians.

The result is the filter's own phase to a thousandth of a degree:

```text
   frequency    as read   accumulated   group delay
    187.5 Hz    -26.9 °       -26.9 °      393.1 µs
    562.5 Hz    -77.9 °       -77.9 °      352.2 µs
     1125 Hz   -141.0 °      -141.0 °      263.0 µs
     1875 Hz    161.3 °      -198.7 °      165.1 µs
     3000 Hz    111.8 °      -248.2 °       86.8 µs
     3750 Hz     92.0 °      -268.0 °       60.4 µs
     5625 Hz     63.2 °      -296.8 °       29.4 µs
     9375 Hz     38.5 °      -321.5 °       11.3 µs
```

The two columns agree up to the first -180 and part ways after it: at 3 kHz the analyzer shows a lead of 111.8 degrees for a lag of 248.2.
Lifting each reading with `to_angular_displacement()` is no cure, since it puts every reading in `[0, 360)`: a lag of 20 degrees becomes 340.

## The group delay is a time

The group delay is `-d(phase) / d(omega)`, the change of phase over the change of angular frequency between neighbouring bins:

```python
step = readings[i + 1].frequency - readings[i].frequency
delay = -(phases[i + 1] - phases[i]) / step.to_angular_velocity()  # a Time
```

An angle over an angular velocity is a `Time`, so the units are checked, and `step.to_angular_velocity()` is the one place a frequency in cycles becomes radians per second.
The delay starts at the four time constants of the filter and falls as the sections stop passing the frequency: 393 µs at the bottom of the sweep, 11 µs at the top.

## A limit needs an order

The spec holds the accumulated lag to at most 270 degrees:

```toml
[limits]
phase_lag = "-270 °"
```

```python
parse(limits["phase_lag"], AngularDisplacement)
```

The limit is an `AngularDisplacement` and so is each accumulated phase, so they compare, and `first_lag_beyond` finds the bin where the lag passes it: 3843.75 Hz, where four sections lag by `4 * atan(omega * tau)` and that product is 270 degrees.
The wrapped readings could not say: the reading of a lag of 300 degrees is a lead of 60.
The spec also refuses a limit written as `-270` and no unit, as every number in it is.

## Where the floats are

The frequency of a bin is exact: bin 4 of 1024 at 48 kSa/s is `Hertz(375/2)`, and `SampleRate.to_frequency()` gives the rate as a frequency.
The floats are at the edges of the signal processing, where `math` and `cmath` live.
A number goes in as `Radian(cmath.phase(...))` and comes out as `phase.float_in(RADIAN)`, which raises where a float cannot hold the value, and `omega * tau` is read in radians for the arctangent because that is what the product of an angular velocity and a time is.

## Run it

From this directory:

```console
python demo.py
pytest
```

The demo records one multisine, reads the 197 bins, and prints the table above, the refusal of a comparison between wrapped phases, and the frequency where the lag passes the limit.
