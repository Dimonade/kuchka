"""Small circuit helpers, one of them across an unrepresentable dimension.

`melts_fuse` compares a fault against the melting energy of a fuse, which a datasheet
rates as I²t in A²·s. `Current * Current` is a `CurrentSquared`, but a current squared
times a time has no registered kuchka type, so the product is formed from `value_in`
for that one step and only the decision leaves it.

`parallel` and `series` combine resistors using ordinary typed arithmetic: `1 /
Resistance` is a `Conductance`, so no manual unit handling is needed.
"""

from __future__ import annotations

from typing import TYPE_CHECKING

from kuchka import Current
from kuchka import Ohm
from kuchka import Resistance
from kuchka import Time
from kuchka.units import AMPERE
from kuchka.units import SECOND

if TYPE_CHECKING:
    from decimal import Decimal


def parallel(*resistors: Resistance) -> Resistance:
    """Return the equivalent Resistance of `resistors` combined in parallel.

    Sums each resistor's conductance (`1 / Resistance`) and inverts the total.
    Raises `ZeroDivisionError` if `resistors` is empty or any resistor is 0 ohms.
    """
    if not resistors:
        msg = "parallel() needs at least one resistor"
        raise ZeroDivisionError(msg)
    total_conductance = 1 / resistors[0]
    for resistor in resistors[1:]:
        total_conductance = total_conductance + 1 / resistor
    return 1 / total_conductance


def series(*resistors: Resistance) -> Resistance:
    """Return the equivalent Resistance of `resistors` combined in series."""
    total = Ohm(0)
    for resistor in resistors:
        total = total + resistor
    return total


def melts_fuse(
    fault_current: Current, clearing_time: Time, melting_i2t: Decimal
) -> bool:
    """Return whether a fault of `fault_current` for `clearing_time` melts the fuse.

    `melting_i2t` is the melting energy of the fuse in A²·s, as its datasheet gives it.
    Naming the unit in `value_in(AMPERE)` and `value_in(SECOND)` gives the numbers in
    amperes and seconds regardless of the prefix each value was constructed with, so no
    unit alignment is needed before the product.
    """
    return fault_current.value_in(AMPERE) ** 2 * clearing_time.value_in(SECOND) >= (
        melting_i2t
    )
