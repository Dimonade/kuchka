"""`Vector3`: a vector of three components."""

from __future__ import annotations

from typing import TYPE_CHECKING
from typing import Any
from typing import cast

from kuchka.internal.typing import override
from kuchka.quantities.base.linear import _LinearT
from kuchka.vectors._vector3_operators import _Vector3Operators

if TYPE_CHECKING:
    from kuchka.numeric import Numeric
    from kuchka.quantities.base import LinearQuantity
    from kuchka.quantities.base import UnitDef
    from kuchka.vectors._vector3_operators import _ComponentT as _Component3T
from kuchka.vectors._base import _KindT
from kuchka.vectors._base import _of
from kuchka.vectors._base import _rule
from kuchka.vectors._base import _settle
from kuchka.vectors._base import _sub
from kuchka.vectors._base import _term
from kuchka.vectors._base import _Vector
from kuchka.vectors._base import _zero

__all__: list[str] = []


class Vector3(_Vector[_LinearT], _Vector3Operators[_LinearT]):
    """A vector in space: three components that are quantities of one linear type.

    Parameters
    ----------
    x, y, z : quantity
        The components, quantities of one type, which is a linear quantity.
        They are shown in the unit of `x`.

    Raises
    ------
    TypeError
        A component is no quantity, or its type is not linear: a temperature, an angle,
        and a level in decibels are not.
    IncompatibleDimensionError
        The components are quantities of different types.

    Attributes
    ----------
    components : tuple
        The components, in the order of the axes.
    unit : UnitDef
        The unit the components are shown in.

    Examples
    --------
    >>> from kuchka import Metre
    >>> from kuchka import Millimetre
    >>> position = Vector3(Metre(1), Millimetre(2000), Metre(0))
    >>> position
    Vector3(1 m, 2 m, 0 m)
    >>> position * 2
    Vector3(2 m, 4 m, 0 m)
    >>> -position
    Vector3(-1 m, -2 m, 0 m)

    """

    __slots__ = ("_x", "_y", "_z")

    _x: _LinearT
    _y: _LinearT
    _z: _LinearT

    def __init__(
        self: Vector3[_Component3T], x: _Component3T, y: _Component3T, z: _Component3T
    ) -> None:
        """Make a vector of three components, shown in the unit of `x`."""
        settled = _settle("Vector3", (x, y, z))
        object.__setattr__(self, "_x", settled[0])
        object.__setattr__(self, "_y", settled[1])
        object.__setattr__(self, "_z", settled[2])

    @property
    def x(self) -> _LinearT:
        """The first component."""
        return self._x

    @property
    def y(self) -> _LinearT:
        """The second component."""
        return self._y

    @property
    def z(self) -> _LinearT:
        """The third component."""
        return self._z

    @property
    @override
    def components(self) -> tuple[_LinearT, _LinearT, _LinearT]:
        """The components, in the order of the axes."""
        return (self._x, self._y, self._z)

    @override
    def _cross(self, other: object) -> Vector3[Any]:
        """Return the cross product, a vector of the type the rule of the pair names."""
        right = self._alongside("take the cross product of", other)
        if right is None:
            msg = f"cannot take the cross product of a Vector3 and {other!r}."
            raise TypeError(msg)
        a, b, c = self.components
        d, e, f = right.components
        result = _rule(a, d)

        def part(
            p: LinearQuantity, q: LinearQuantity, r: LinearQuantity, t: LinearQuantity
        ) -> LinearQuantity:
            return _sub(_term(p, q, result), _term(r, t, result))

        parts = (part(b, f, c, e), part(c, d, a, f), part(a, e, b, d))
        return Vector3(*cast("tuple[Any, Any, Any]", parts))

    @classmethod
    def of(
        cls,
        kind: type[_KindT],
        values: tuple[Numeric, Numeric, Numeric],
        unit: UnitDef,
    ) -> Vector3[_KindT]:
        """Build a vector of `kind` from numbers in `unit`, for a unit held as a value.

        `Vector3.of(Length, (1, 2, 0), METRE)` is
        `Vector3(Metre(1), Metre(2), Metre(0))`.
        """
        x, y, z = _of("Vector3", kind, values, unit, 3)
        return cast(
            "Vector3[_KindT]", Vector3(*cast("tuple[Any, Any, Any]", (x, y, z)))
        )

    @classmethod
    def zero(cls, kind: type[_KindT]) -> Vector3[_KindT]:
        """Return the zero vector of `kind`."""
        zero = _zero("Vector3", kind)
        return cast(
            "Vector3[_KindT]",
            Vector3(*cast("tuple[Any, Any, Any]", (zero, zero, zero))),
        )
