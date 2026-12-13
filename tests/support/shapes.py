"""The five shapes a quantity type can have."""

from __future__ import annotations

from kuchka.quantities.base import AffineQuantity
from kuchka.quantities.base import LinearQuantity
from kuchka.quantities.base import ModularQuantity
from kuchka.quantities.base import PureLogarithmicQuantity
from kuchka.quantities.base import ReferencedLogarithmicQuantity

SHAPES = [
    LinearQuantity,
    AffineQuantity,
    ModularQuantity,
    PureLogarithmicQuantity,
    ReferencedLogarithmicQuantity,
]


SHAPE_IDS = [shape.__name__ for shape in SHAPES]
