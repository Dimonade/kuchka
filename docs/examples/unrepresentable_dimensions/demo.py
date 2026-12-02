"""Run this file directly: `python demo.py` from this directory."""

from __future__ import annotations

from decimal import Decimal

from circuit_helpers import melts_fuse
from circuit_helpers import parallel
from circuit_helpers import series

from kuchka import Kiloampere
from kuchka import Millisecond
from kuchka import Ohm


def main() -> None:
    """Show parallel/series resistance and a fuse check."""
    print(f"100 ohm || 100 ohm = {parallel(Ohm(100), Ohm(100))}")
    print(f"60 ohm || 30 ohm   = {parallel(Ohm(60), Ohm(30))}")
    print(f"60 ohm + 30 ohm    = {series(Ohm(60), Ohm(30))}")

    blown = melts_fuse(Kiloampere(2), Millisecond(5), Decimal(10_000))
    print(f"2 kA for 5 ms melts a fuse rated 10000 A2s = {blown}")


if __name__ == "__main__":
    main()
