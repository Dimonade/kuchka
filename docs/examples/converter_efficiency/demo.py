"""Judge two converters with two meters, and show where the uncertainty comes from.

Run it from this directory: `python demo.py`.
"""

from __future__ import annotations

from pathlib import Path

from efficiency import budget
from efficiency import efficiency
from efficiency import load_bench

from kuchka.units import PERCENT


def main() -> None:
    """Print each verdict, and the budget of the meter that could not decide."""
    bench = load_bench(Path(__file__).with_name("converter.toml"))
    print(
        f"Limit: at least {bench.limit.minimum_efficiency.to(PERCENT)}, "
        f"k = {bench.limit.coverage}"
    )
    for board in bench.boards:
        for name, meter in bench.meters.items():
            result = efficiency(board, meter)
            verdict = bench.limit.judge(result)
            print(f"{board.serial}  {name:8}  {result.to(PERCENT)}  {verdict.value}")

    print()
    print(f"Where the handheld uncertainty on {bench.boards[0].serial} comes from:")
    for reading, share in budget(bench.boards[0], bench.meters["handheld"]).items():
        print(f"  {reading:15} {share.to(PERCENT):.3f}")


if __name__ == "__main__":
    main()
