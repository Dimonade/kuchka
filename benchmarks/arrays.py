"""What a `QuantityArray` costs beside the NumPy operation it wraps.

    uv run python benchmarks/arrays.py
    uv run python benchmarks/arrays.py --write

Every case is timed on one million samples, best of seven repeats, with the spread of
the repeats, and reported as a ratio to the raw NumPy operation.
`--write` puts the table into the README of the benchmarks.
"""

from __future__ import annotations

import argparse
import platform
import timeit
from pathlib import Path
from typing import TYPE_CHECKING

import numpy as np

from kuchka import Current
from kuchka import Volt
from kuchka import Voltage
from kuchka.numpy import QuantityArray
from kuchka.units import AMPERE
from kuchka.units import MILLIVOLT
from kuchka.units import VOLT

if TYPE_CHECKING:
    from collections.abc import Callable

README = Path(__file__).parent / "README.md"
BEGIN = "<!-- arrays:begin -->"
END = "<!-- arrays:end -->"
SAMPLES = 1_000_000
REPEATS = 7
CALLS = 20
LIMIT = 3.3
"""The volts of the mask case, near the middle of the samples."""
TOO_FAST_MS = 0.01
"""Below this a case is a view, and its ratio to another view says nothing."""


def measure(work: Callable[[], object]) -> tuple[float, float]:
    """Return the best time of one call in ms, and the spread of the repeats in %."""
    times = timeit.repeat(work, number=CALLS, repeat=REPEATS)
    best = min(times)
    return best / CALLS * 1000, (max(times) - best) / best * 100


def cases() -> list[tuple[str, Callable[[], object], Callable[[], object]]]:
    """Return each case: its name, the array operation, and the NumPy one."""
    raw = np.random.default_rng(0).normal(3.3, 0.05, SAMPLES)
    other = raw.copy()
    volts = QuantityArray.of(Voltage, raw, VOLT)
    amps = QuantityArray.of(Current, other, AMPERE)
    return [
        (
            "ingestion, copy and scan",
            lambda: QuantityArray.of(Voltage, raw, VOLT),
            lambda: np.array(raw),
        ),
        (
            "ingestion, borrowed with scan",
            lambda: QuantityArray.of(Voltage, raw, VOLT, copy=False),
            lambda: np.isfinite(raw).all(),
        ),
        (
            "ingestion, borrowed without scan",
            lambda: QuantityArray.of(
                Voltage, raw, VOLT, copy=False, allow_nonfinite=True
            ),
            raw.view,
        ),
        (
            "conversion, V to mV",
            lambda: volts.to(MILLIVOLT),
            lambda: raw * 1000.0,
        ),
        ("product, V times A", lambda: volts * amps, lambda: raw * other),
        ("sum of two arrays", lambda: volts + volts, lambda: raw + raw),
        ("read-out, same unit", lambda: volts.float_in(VOLT), raw.view),
        ("mask against a limit", lambda: volts > Volt(LIMIT), lambda: raw > LIMIT),
        ("mean", volts.mean, lambda: np.mean(raw)),
        ("rms", volts.rms, lambda: np.sqrt(np.mean(np.square(raw)))),
    ]


def table() -> str:
    """Return the Markdown table of every case, with where it was measured."""
    where = (
        f"Python {platform.python_version()}, NumPy {np.__version__}, "
        f"{platform.machine()}."
    )
    lines = [
        where,
        "",
        "| Case | `kuchka`, ms | NumPy, ms | Ratio | Spread |",
        "| --- | ---: | ---: | ---: | ---: |",
    ]
    for name, mine, theirs in cases():
        (ours, spread), (raw, raw_spread) = measure(mine), measure(theirs)
        ratio = f"{ours / raw:.1f}" if raw > TOO_FAST_MS else "n/a"
        lines.append(
            f"| {name} | {ours:.3f} | {raw:.3f} | {ratio} | "
            f"{max(spread, raw_spread):.0f} % |"
        )
    return "\n".join(lines)


def main() -> None:
    """Print the table, and write it into the README where asked."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write", action="store_true", help="update the README")
    result = table()
    print(result)
    if parser.parse_args().write:
        text = README.read_text(encoding="utf-8")
        head, rest = text.split(BEGIN)
        tail = rest.split(END)[1]
        README.write_text(f"{head}{BEGIN}\n\n{result}\n\n{END}{tail}", "utf-8")


if __name__ == "__main__":
    main()
