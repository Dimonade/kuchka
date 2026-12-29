"""What a container of quantities can hold: the linear shape, and why not the others."""

from __future__ import annotations

from kuchka.quantities.base.affine import AffineQuantity
from kuchka.quantities.base.logarithmic import PureLogarithmicQuantity
from kuchka.quantities.base.modular import ModularQuantity
from kuchka.quantities.base.referenced import ReferencedLogarithmicQuantity

__all__: list[str] = []

_SHAPES = (
    (AffineQuantity, "an affine quantity, a point on a scale"),
    (ModularQuantity, "a modular quantity, a point on a circle"),
    (PureLogarithmicQuantity, "a logarithmic quantity, a ratio on a log scale"),
    (ReferencedLogarithmicQuantity, "a logarithmic level against a reference"),
)


def shape_of(quantity_type: type) -> str:
    """Return the words for the shape of a type that is not linear, for an error."""
    return next(
        (what for base, what in _SHAPES if issubclass(quantity_type, base)),
        "not a linear quantity",
    )
