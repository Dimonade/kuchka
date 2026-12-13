"""The generic quantity engine shared by every physically-typed quantity.

This is a package that is split by responsibility so it can keep growing
(more algebraic shapes: modular/circular, logarithmic, ...) by organically
extracting new features into modules:

- `units.py` -- the unit-definition types (`UnitDef`, `AffineUnitDef`,
  `LogarithmicUnitDef`, `ReferencedLogarithmicUnitDef`) and the structural
  `_DisplayUnit` protocol tying them together.
- `storage.py` -- `ScalarQuantity`, the base of every quantity of every shape: the
  immutable state, pickling, and text rendering every scalar-valued quantity needs
  regardless of its arithmetic shape, and the public type of "any measurement".
  Implements no operator at all.
- `ordering.py` -- `_OrderedScalarMixin`, equality/hashing/total-order for shapes
  where "greater than" is unambiguous.
  Deliberately not part of `ScalarQuantity`, so a shape with no total order, like
  modular/circular quantity, can build on the same storage without inheriting
  comparisons it would have to un-implement.
- `registry.py` -- the dimension-to-type registry (`_register`, `_promote`) that
  lets e.g. ``Volt(5) * Ampere(2)`` come back as a real `Power` instance.
- `linear.py` -- `LinearQuantity`: units differ by a pure scale factor.
- `affine.py` -- `AffineQuantity`: units differ by both a scale and an offset, so
  the quantity is a point on a scale and not a vector (`Temperature`).
- `modular.py` -- `ModularQuantity`: the quantity wraps around after a fixed
  period, so it is a position on a circle and not a point on a line (`Angle`).
- `logarithmic.py` -- `PureLogarithmicQuantity`: the quantity is the logarithm of a
  ratio, so combining two of them multiplies the ratios they describe
  (`LogarithmicRatio`).
- `referenced.py` -- `ReferencedLogarithmicQuantity`: the level of a quantity against
  a fixed reference, a point on a logarithmic scale (`PowerLevel`).

Every name below is re-exported here so existing imports
(``from kuchka.quantities.base import LinearQuantity``) keep working exactly as
before the split -- this package's import surface is unchanged even though its
internals are now spread across several files.
"""

from __future__ import annotations

from kuchka.quantities.base.affine import AffineQuantity
from kuchka.quantities.base.linear import LinearQuantity
from kuchka.quantities.base.logarithmic import PureLogarithmicQuantity
from kuchka.quantities.base.modular import ModularQuantity
from kuchka.quantities.base.referenced import ReferencedLogarithmicQuantity
from kuchka.quantities.base.storage import ScalarQuantity
from kuchka.quantities.base.units import AffineUnitDef
from kuchka.quantities.base.units import LogarithmicUnitDef
from kuchka.quantities.base.units import ReferencedLogarithmicUnitDef
from kuchka.quantities.base.units import UnitDef

__all__ = [
    "AffineQuantity",
    "AffineUnitDef",
    "LinearQuantity",
    "LogarithmicUnitDef",
    "ModularQuantity",
    "PureLogarithmicQuantity",
    "ReferencedLogarithmicQuantity",
    "ReferencedLogarithmicUnitDef",
    "ScalarQuantity",
    "UnitDef",
]
