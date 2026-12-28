"""Capture a supply rail and print the report.

Run from this directory: `python demo.py`.
"""

from __future__ import annotations

from capture import HIGHEST
from capture import LOWEST
from capture import RIPPLE_LIMIT
from capture import acquire
from capture import analyze

from kuchka.units import VOLT


def verdict(*, passed: bool) -> str:
    """Return the word a report writes for a check."""
    return "pass" if passed else "FAIL"


def main() -> None:
    """Capture the rail and print its report."""
    rail = acquire()
    report = analyze(rail)
    print(f"Capture: {len(rail)} samples at {rail.sample_rate}, from {rail.start}")
    print(f"Ripple, peak to peak: {report.ripple:.0f}")
    print(f"Ripple, RMS:          {report.ripple_rms:.1f}")
    print(f"Deepest droop:        {report.deepest} at {report.deepest_at}")
    print(
        f"Band {LOWEST} to {HIGHEST}: {verdict(passed=report.within_limits)}",
        f"Ripple limit {RIPPLE_LIMIT}: {verdict(passed=report.ripple_in_limit)}",
        sep="\n",
    )
    # A plotting library takes plain numbers: this is where they leave.
    print(f"First samples for the plot, in volts: {rail.float_in(VOLT)[:4].tolist()}")


if __name__ == "__main__":
    main()
