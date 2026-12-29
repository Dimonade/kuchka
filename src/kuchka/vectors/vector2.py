"""`Vector2`: a vector of two components."""

from __future__ import annotations

from typing import TYPE_CHECKING
from typing import Any
from typing import cast

from kuchka.internal.typing import override
from kuchka.quantities.base.linear import _LinearT
from kuchka.vectors._vector2_operators import _Vector2Operators

if TYPE_CHECKING:
    from kuchka.numeric import Numeric
    from kuchka.quantities.base import LinearQuantity
    from kuchka.quantities.base import UnitDef
    from kuchka.vectors._vector2_operators import _ComponentT as _Component2T
from kuchka.vectors._base import _KindT
from kuchka.vectors._base import _of
from kuchka.vectors._base import _rule
from kuchka.vectors._base import _settle
from kuchka.vectors._base import _sub
from kuchka.vectors._base import _term
from kuchka.vectors._base import _Vector
from kuchka.vectors._base import _zero

__all__: list[str] = []


class Vector2(_Vector[_LinearT], _Vector2Operators[_LinearT]):
    """A vector in a plane: two components that are quantities of one linear type.

    Parameters
    ----------
    x, y : quantity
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
    >>> Vector2(Metre(3), Metre(4)).norm()
    5 m
    >>> x, y = Vector2(Metre(3), Metre(4))
    >>> y
    4 m

    """

    __slots__ = ("_x", "_y")

    _x: _LinearT
    _y: _LinearT

    def __init__(self: Vector2[_Component2T], x: _Component2T, y: _Component2T) -> None:
        """Make a vector of two components, shown in the unit of `x`."""
        settled = _settle("Vector2", (x, y))
        object.__setattr__(self, "_x", settled[0])
        object.__setattr__(self, "_y", settled[1])

    @property
    def x(self) -> _LinearT:
        """The first component."""
        return self._x

    @property
    def y(self) -> _LinearT:
        """The second component."""
        return self._y

    @property
    @override
    def components(self) -> tuple[_LinearT, _LinearT]:
        """The components, in the order of the axes."""
        return (self._x, self._y)

    @override
    def _cross(self, other: object) -> LinearQuantity:
        """Return the component of the cross product out of the plane, a quantity."""
        right = self._alongside("take the cross product of", other)
        if right is None:
            msg = f"cannot take the cross product of a Vector2 and {other!r}."
            raise TypeError(msg)
        result = _rule(self._x, right._x)  # noqa: SLF001 -- the same class
        return _sub(
            _term(self._x, right._y, result),  # noqa: SLF001
            _term(self._y, right._x, result),  # noqa: SLF001
        )

    @classmethod
    def of(
        cls, kind: type[_KindT], values: tuple[Numeric, Numeric], unit: UnitDef
    ) -> Vector2[_KindT]:
        """Build a vector of `kind` from numbers in `unit`, for a unit held as a value.

        `Vector2.of(Length, (3, 4), METRE)` is `Vector2(Metre(3), Metre(4))`.
        """
        x, y = _of("Vector2", kind, values, unit, 2)
        return cast("Vector2[_KindT]", Vector2(*cast("tuple[Any, Any]", (x, y))))

    @classmethod
    def zero(cls, kind: type[_KindT]) -> Vector2[_KindT]:
        """Return the zero vector of `kind`."""
        zero = _zero("Vector2", kind)
        return cast("Vector2[_KindT]", Vector2(*cast("tuple[Any, Any]", (zero, zero))))
