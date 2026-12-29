"""Run this file directly: `python demo.py` from this directory.

Measures the span between two early Maya inscriptions. Both count days from the same
starting point, so their difference needs no calendar.
"""

from __future__ import annotations

from distance import dotted

from kuchka.units import DAY
from kuchka.units import JULIAN_YEAR
from kuchka.units.archaic.mayan.time import Baktun
from kuchka.units.archaic.mayan.time import Katun
from kuchka.units.archaic.mayan.time import Kin
from kuchka.units.archaic.mayan.time import Tun
from kuchka.units.archaic.mayan.time import Winal

TIKAL_STELA_29 = Baktun(8) + Katun(12) + Tun(14) + Winal(8) + Kin(15)
LEIDEN_PLAQUE = Baktun(8) + Katun(14) + Tun(3) + Winal(1) + Kin(12)


def main() -> None:
    """Print the distance between the inscriptions in three readings."""
    distance = LEIDEN_PLAQUE - TIKAL_STELA_29

    print(f"Tikal Stela 29    {dotted(TIKAL_STELA_29)}")
    print(f"Leiden Plaque     {dotted(LEIDEN_PLAQUE)}")
    print(f"Distance number   {dotted(distance)}")
    print(f"  in days         {distance.to(DAY)}")
    print(f"  in Julian years {distance.to(JULIAN_YEAR):.2f}")


if __name__ == "__main__":
    main()
