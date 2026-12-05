"""Read the number a quantity stores, for the tests that check what is stored."""

from __future__ import annotations

from typing import TYPE_CHECKING
from typing import Any

if TYPE_CHECKING:
    from fractions import Fraction

    from kuchka.quantities import ScalarQuantity


def stored(quantity: ScalarQuantity[Any]) -> Fraction:
    """Return the exact value of `quantity` in the canonical unit of its type."""
    return quantity.value_in(type(quantity).canonical_unit)
