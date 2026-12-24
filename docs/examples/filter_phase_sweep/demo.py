"""Run this file directly: `python demo.py` from this directory.

Records a multisine through a four-section RC filter, reads the phase of each bin of the
FFT, and carries the wrapped readings into the phase that keeps counting, the group
delay, and the frequency where the lag passes a limit.
"""

from __future__ import annotations

from pathlib import Path

from sweep import accumulated_phase
from sweep import first_lag_beyond
from sweep import group_delays
from sweep import load_spec
from sweep import measure
from sweep import record

from kuchka import Degree
from kuchka.units import DEGREE
from kuchka.units import MICROSECOND

HERE = Path(__file__).parent
SHOWN_BINS = (4, 12, 24, 40, 64, 80, 120, 200)


def main() -> None:
    """Measure the filter, and print its phase two ways, its delay, and the limit."""
    spec = load_spec(HERE / "sweep_spec.toml")
    ladder = spec.ladder
    readings = measure(spec, record(spec))
    phases = accumulated_phase(readings)
    delays = group_delays(readings, phases)

    print(
        f"{ladder.sections} RC sections of {ladder.resistance:g} and "
        f"{ladder.capacitance:g}, so one time constant of "
        f"{ladder.time_constant.to(MICROSECOND):g} each.\n"
        f"Recorded {spec.record_length} samples at {spec.sample_rate:g}: bins "
        f"{spec.first_bin} to {spec.last_bin}, "
        f"{spec.bin_frequency(spec.first_bin):g} to "
        f"{spec.bin_frequency(spec.last_bin):g}.\n"
    )

    print("The phase of the output against the input, two ways:\n")
    print(
        f"  {'frequency':>10}  {'as read':>9}  {'accumulated':>12}  {'group delay':>12}"
    )
    for index, reading in enumerate(readings):
        bin_index = spec.first_bin + index
        if bin_index not in SHOWN_BINS:
            continue
        read = reading.phase.difference(Degree(0)).to(DEGREE)  # +-180, as shown
        delay = delays[min(index, len(delays) - 1)].to(MICROSECOND)
        print(
            f"  {f'{reading.frequency:g}':>10}  {f'{read:.1f}':>9}  "
            f"{f'{phases[index].to(DEGREE):.1f}':>12}  {f'{delay:.1f}':>12}"
        )

    print(
        "\nThe 'as read' column is an Angle, a position on a circle: past -180 degrees "
        "the lag\nreads as a lead, and an Angle has no order to say which is further:"
    )
    try:
        _ = readings[-1].phase < readings[0].phase  # type: ignore[operator]  # ty: ignore[unsupported-operator]
    except TypeError as error:
        print(f"  TypeError: {str(error).split(':')[0]}.")

    beyond = first_lag_beyond(readings, phases, spec.phase_lag)
    print(
        f"\nThe accumulated phase is an AngularDisplacement, so a limit holds for it: "
        f"the lag passes {abs(spec.phase_lag.to(DEGREE)):g} at "
        f"{f'{beyond.frequency:g}' if beyond else 'no frequency'}."
    )


if __name__ == "__main__":
    main()
