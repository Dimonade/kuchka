"""Tests for distance.py.

This directory is documentation, so `distance` is imported by adding it to `sys.path`.
"""

from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))

from distance import dotted

from kuchka.units.archaic.mayan.time import Katun
from kuchka.units.archaic.mayan.time import Kin
from kuchka.units.archaic.mayan.time import Tun
from kuchka.units.archaic.mayan.time import Winal


def test_the_distance_between_the_inscriptions_is_dotted_in_five_places() -> None:
    assert dotted(Katun(1) + Tun(8) + Winal(10) + Kin(17)) == "0.1.8.10.17"
