"""Run this file directly: `python demo.py` from this directory.

Sets one amplitude on a function generator and follows it through three loads, three
ways of writing it, and three waveforms, then checks a few settings against the limits
of the instrument.
"""

from __future__ import annotations

from pathlib import Path

from generator import HIGH_Z
from generator import Generator
from generator import GeneratorError
from generator import Load
from generator import Waveform
from generator import load_spec
from generator import parse_amplitude
from generator import parse_load

from kuchka import Volt
from kuchka import Voltage
from kuchka import parse

HERE = Path(__file__).parent


def _readout(generator: Generator, amplitude: str, load: Load) -> str:
    """Write what a load reads of the amplitude: the voltage, and the power it takes."""
    signal = generator.signal_into(parse_amplitude(amplitude), load)
    text = f"{signal.peak_to_peak:.3f} pp, {signal.effective:.3f} RMS"
    try:
        return f"{text}, {signal.level_into(load):.2f}"
    except GeneratorError:
        return text


def _row(label: str, generator: Generator, load: Load) -> None:
    """Print what `load` reads of a 2 Vpp setting."""
    print(f"  {label:<36} {_readout(generator, '2 Vpp', load)}")


def main() -> None:
    """Follow one amplitude through the loads, the notations, and the limits."""
    spec = load_spec(HERE / "generator_spec.toml")
    fifty = parse_load("50 Ω")
    told_fifty = spec.generator(Waveform.SINE, fifty)
    told_high_z = spec.generator(Waveform.SINE, HIGH_Z)

    print("A sine of 2 Vpp, with the generator told 50 Ω:\n")
    _row("across 50 Ω, the load it was told", told_fifty, fifty)
    _row("across High Z, an oscilloscope", told_fifty, HIGH_Z)

    print("\nThe same setting with the generator told High Z:\n")
    _row("across High Z, the load it was told", told_high_z, HIGH_Z)
    _row("across 50 Ω, a terminated cable", told_high_z, fifty)

    print("\nOne signal, written three ways, on the generator told 50 Ω:\n")
    for text in ("2 Vpp", "707.1068 mVrms", "10 dBm"):
        signal = told_fifty.configured_signal(parse_amplitude(text))
        print(f"  {text:<16} is {signal.peak_to_peak:.4f} peak-to-peak")

    print("\nThe same 2 Vpp on three waveforms, into 50 Ω:\n")
    for waveform in Waveform:
        generator = spec.generator(waveform, fifty)
        readout = _readout(generator, "2 Vpp", fifty)
        print(f"  {waveform.name.lower():<9} {readout}")

    limit = spec.limits[fifty].describe()
    print(f"\nLimits into 50 Ω ({limit}), in any notation:\n")
    for text in ("4 Vpp", "1.5 Vrms", "12 dBm", "20 dBm", "2.5 Vrms"):
        try:
            spec.check(told_fifty, parse_amplitude(text))
        except GeneratorError as error:
            print(f"  refused  {error}")
        else:
            print(f"  accepted {text}")

    print("\nAn offset moves the whole wave, so it reaches the limit first:\n")
    for offset in ("1.5 V", "-1.5 V", "2 V"):
        try:
            spec.check(told_fifty, parse_amplitude("2 Vpp"), parse(offset, Voltage))
        except GeneratorError as error:
            print(f"  refused  {error}")
        else:
            print(f"  accepted 2 Vpp at {offset}")
    scope = told_fifty.signal_into(parse_amplitude("2 Vpp"), HIGH_Z, Volt(1.5))
    print("\nThe offset is defined into the load too, so a 1.5 V offset told 50 Ω")
    print(f"reads {scope.offset:.1f} on a High Z oscilloscope input.")

    print("\nA level has no meaning into High Z:\n")
    try:
        told_high_z.configured_signal(parse_amplitude("10 dBm"))
    except GeneratorError as error:
        print(f"  {error}")


if __name__ == "__main__":
    main()
