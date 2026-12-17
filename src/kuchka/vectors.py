"""Geometric vectors of quantities: a position, a force, a field with its axes together.

    from kuchka import Metre
    from kuchka import Vector3

    stage = Vector3(Metre(3), Metre(4), Metre(0))
    stage.norm()

A stage position, a force on a body, or a field has a direction, and carrying three
separate quantities invites an axis swapped on the way and a norm written out by hand.
A `Vector2` or `Vector3` holds the components as quantities of one type, so the three
stay together, in the same unit, and the norm is a quantity of that type.

The components are exact, so a sum, a difference, and a scaling by a number are exact.
The norm is exact where its root is, as `Voltage` is for `VoltageSquared.sqrt()`, and
otherwise it is evaluated in `Decimal` at the active context precision.
That one approximation is why `v.norm() ** 2 == v.dot(v)` needs `is_close`, and why
`is_close` compares the squares and never takes a root.

A vector holds linear quantities, the ones that add, subtract, and scale: a `Length`, a
`Velocity`, a `Force`, a `MagneticFluxDensity`.
A `Temperature` is a point on a scale, an `Angle` is a point on a circle, and a level in
decibels is a ratio, so none of them has a sum of components that means a vector, and
a checker reports `Vector3(Celsius(1), Celsius(2), Celsius(3))` before the program runs.

Examples
--------
>>> from kuchka import Metre
>>> stage = Vector3(Metre(3), Metre(4), Metre(0))
>>> stage.norm()
5 m
>>> stage + Vector3(Metre(1), Metre(1), Metre(1))
Vector3(4 m, 5 m, 1 m)

"""

from __future__ import annotations

from fractions import Fraction
from typing import TYPE_CHECKING
from typing import Generic
from typing import NoReturn
from typing import Self
from typing import TypeVar
from typing import cast

from kuchka.errors import IncompatibleDimensionError
from kuchka.internal.roots import square_root
from kuchka.internal.typing import override
from kuchka.numeric import Numeric
from kuchka.quantities.base import AffineQuantity
from kuchka.quantities.base import LinearQuantity
from kuchka.quantities.base import ModularQuantity
from kuchka.quantities.base import PureLogarithmicQuantity
from kuchka.quantities.base import ReferencedLogarithmicQuantity
from kuchka.quantities.base.linear import _LinearT
from kuchka.quantities.base.storage import ScalarQuantity
from kuchka.quantities.proportion import Proportion

if TYPE_CHECKING:
    from collections.abc import Callable
    from collections.abc import Iterator
    from collections.abc import Sequence

    from kuchka.quantities.base import UnitDef

_KindT = TypeVar("_KindT", bound=LinearQuantity)
"""The type a vector is made of, for the methods that name it as an argument."""

__all__ = ["Vector2", "Vector3"]

_SHAPES = (
    (AffineQuantity, "an affine quantity, a point on a scale"),
    (ModularQuantity, "a modular quantity, a point on a circle"),
    (PureLogarithmicQuantity, "a logarithmic quantity, a ratio on a log scale"),
    (ReferencedLogarithmicQuantity, "a logarithmic level against a reference"),
)


def _require_linear(owner: str, component: object) -> LinearQuantity:
    """Return `component` if a vector can hold it, and raise `TypeError` if not.

    This is the one place that decides what a vector holds, so a later shape is one
    change here and in `_LinearT`.
    """
    if not isinstance(component, ScalarQuantity):
        msg = (
            f"a {owner} holds quantities, and `{component!r}` is "
            f"{type(component).__name__}: write `Metre(1)` and not `1`."
        )
        raise TypeError(msg)
    if isinstance(component, LinearQuantity):
        return component
    shape = next(
        (what for base, what in _SHAPES if isinstance(component, base)),
        "not a linear quantity",
    )
    msg = (
        f"a {owner} holds linear quantities, the ones that add and scale, and "
        f"{type(component).__name__} is {shape}."
    )
    raise TypeError(msg)


def _require_kind(owner: str, kind: object) -> None:
    """Raise `TypeError` unless `kind` is a linear quantity type, such as `Length`."""
    if isinstance(kind, type) and issubclass(kind, LinearQuantity):
        return
    msg = (
        f"a {owner} is made of a linear quantity type, such as `Length`, and "
        f"`{kind!r}` is not one."
    )
    raise TypeError(msg)


def _shown_in(component: _LinearT, unit: UnitDef) -> _LinearT:
    """Return `component` shown in `unit`, which does not change what it measures."""
    if component.unit == unit:
        return component
    return type(component).of(component.value_in(unit), unit)


def _settle(owner: str, given: tuple[_LinearT, ...]) -> tuple[_LinearT, ...]:
    """Check the components of a vector and show all of them in the unit of the first.

    Raises `TypeError` for a component that is no linear quantity, and
    `IncompatibleDimensionError` for components of different types.
    """
    components = [_require_linear(owner, c) for c in given]
    first = components[0]
    for other in components[1:]:
        if type(other) is not type(first):
            raise IncompatibleDimensionError(
                "put in one vector", first, other, hint=_ONE_TYPE_HINT
            )
    return tuple(_shown_in(c, first.unit) for c in given)


class _Vector(Generic[_LinearT]):
    """What `Vector2` and `Vector3` share: the algebra of the components."""

    __slots__ = ()

    @property
    def components(self) -> tuple[_LinearT, ...]:
        """The components, in the order of the axes."""
        raise NotImplementedError

    @override
    def __setattr__(self, name: str, value: object) -> NoReturn:
        msg = f"{type(self).__name__} is immutable: build a new one instead."
        raise AttributeError(msg)

    @override
    def __delattr__(self, name: str) -> NoReturn:
        msg = f"{type(self).__name__} is immutable: build a new one instead."
        raise AttributeError(msg)

    @override
    def __eq__(self, other: object) -> bool:
        """Return whether `other` is a vector of the same arity with equal components.

        Quantities are equal by what they measure and not by the unit they are shown
        in, so the vectors are too.
        """
        if not isinstance(other, type(self)):
            return NotImplemented
        return self.components == other.components

    @override
    def __hash__(self) -> int:
        return hash((type(self).__name__, self.components))

    @override
    def __reduce__(self) -> tuple[type, tuple[_LinearT, ...]]:
        """Pickle and copy by the components, so that a restored vector is checked."""
        return type(self), self.components

    @property
    def unit(self) -> UnitDef:
        """The unit the components are shown in, which is that of the first."""
        return self.components[0].unit

    def __iter__(self) -> Iterator[_LinearT]:
        return iter(self.components)

    def __bool__(self) -> NoReturn:
        """Raise: a vector has no truth value.

        A zero vector is a position or a force and not an absence, so `if not v:`
        cannot tell a missing reading from a vector of zeros.
        Test for a missing vector with `is None`, and for zero with an equality.
        """
        msg = (
            f"the truth value of a {type(self).__name__} is ambiguous: compare it "
            "with `is None` for a missing value, or with a zero vector of its own "
            "type."
        )
        raise TypeError(msg)

    def _alongside(self, verb: str, other: object) -> Self | None:
        """Return `other` as a vector of the same arity, or `None` if it is no vector.

        Raises `TypeError` for a vector of another arity.
        """
        if isinstance(other, type(self)):
            return other
        if not isinstance(other, _Vector):
            return None
        msg = (
            f"cannot {verb} a {type(self).__name__} and a "
            f"{type(other).__name__}: a vector has a fixed number of axes."
        )
        raise TypeError(msg)

    def _from(self, components: Sequence[LinearQuantity]) -> Self:
        """Return a vector of this arity from the quantities that were computed."""
        return type(self)(*cast("list[_LinearT]", components))

    def __add__(self, other: Self) -> Self:
        """Return the sum, component by component; the types must be the same."""
        right = self._alongside("add", other)
        if right is None:
            return NotImplemented
        return self._from(
            [a + b for a, b in zip(self.components, right.components, strict=True)]
        )

    def __sub__(self, other: Self) -> Self:
        """Return the difference, component by component; the types must be the same."""
        right = self._alongside("subtract", other)
        if right is None:
            return NotImplemented
        return self._from(
            [a - b for a, b in zip(self.components, right.components, strict=True)]
        )

    def __neg__(self) -> Self:
        """Return the vector pointing the other way."""
        return self._from([-c for c in self.components])

    def _scaled(self, other: object, scale: Callable[[LinearQuantity], object]) -> Self:
        """Return the components with `scale` applied, each of its own type again."""
        scaled: list[LinearQuantity] = []
        for component in self.components:
            result = scale(component)
            if not isinstance(result, LinearQuantity) or type(result) is not type(
                component
            ):
                msg = (
                    f"scaling a {type(component).__name__} by {other!r} gives "
                    f"{type(result).__name__}, and a vector keeps its type."
                )
                raise IncompatibleDimensionError("scale", component, other, hint=msg)
            scaled.append(result)
        return self._from(scaled)

    def __mul__(self, other: Numeric | Proportion) -> Self:
        """Return the vector scaled by a number or a `Proportion`."""
        if not isinstance(other, (Numeric, Proportion)):
            return NotImplemented
        return self._scaled(other, lambda c: c * other)

    def __rmul__(self, other: Numeric | Proportion) -> Self:
        """Return the vector scaled by a number or a `Proportion`, written first."""
        if not isinstance(other, (Numeric, Proportion)):
            return NotImplemented
        return self._scaled(other, lambda c: other * c)

    def __truediv__(self, other: Numeric | Proportion) -> Self:
        """Return the vector divided by a number or a `Proportion`."""
        if not isinstance(other, (Numeric, Proportion)):
            return NotImplemented
        return self._scaled(other, lambda c: c / other)

    def is_close(self, other: Self, *, tolerance: _LinearT) -> bool:
        """Return whether `other` is within `tolerance` of this vector, inclusive.

        The distance between the two is the norm of their difference, and the test is
        exact: it compares the squares, so no root is taken and no precision is lost.
        The tolerance is a quantity of the type of the components, with no default,
        and a vector of another type or arity is refused.
        Closeness is not transitive.
        """
        right = self._alongside("compare", other)
        if right is None:
            msg = f"cannot compare a {type(self).__name__} and {other!r}."
            raise TypeError(msg)
        return _within(self.components, right.components, tolerance)

    def norm(self) -> _LinearT:
        """Return the length of the vector, as a quantity of the type of the components.

        The root of a perfect square is exact, so the norm of (3 m, 4 m, 0 m) is
        exactly 5 m, and any other norm is evaluated in `Decimal` at the active
        context precision and stored as the exact `Fraction` of that result.
        The norm is shown in the unit of the vector.
        """
        first = self.components[0]
        canonical = type(first).canonical_unit
        squares = sum(
            (c.value_in(canonical) ** 2 for c in self.components), start=Fraction(0)
        )
        root = square_root(squares, what="the sum of the squares of the components")
        return _shown_in(type(first).of(root, canonical), first.unit)

    @override
    def __format__(self, format_spec: str) -> str:
        """Format each component with `format_spec`, as a quantity formats itself."""
        shown = ", ".join(format(c, format_spec) for c in self.components)
        return f"{type(self).__name__}({shown})"

    @override
    def __repr__(self) -> str:
        return format(self, "")


_ONE_TYPE_HINT = (
    "The components of a vector are quantities of one type, so that an axis is never "
    "a different kind of measurement from the others."
)


def _within(
    left: tuple[LinearQuantity, ...],
    right: tuple[LinearQuantity, ...],
    tolerance: LinearQuantity,
) -> bool:
    """Return whether two vectors are within `tolerance`, comparing squares exactly."""
    limit = left[0]._tolerance_limit(  # noqa: SLF001 -- one class family, one storage
        right[0], tolerance, type(left[0])
    )
    canonical = type(left[0]).canonical_unit
    squared = Fraction(0)
    for a, b in zip(left, right, strict=True):
        if type(b) is not type(a):
            raise IncompatibleDimensionError("compare", a, b)
        squared += (a.value_in(canonical) - b.value_in(canonical)) ** 2
    return squared <= limit * limit


def _of(
    owner: str,
    kind: type[_KindT],
    values: tuple[Numeric, ...],
    unit: UnitDef,
    arity: int,
) -> tuple[_KindT, ...]:
    """Return the components `values` in `unit` as quantities of `kind`."""
    _require_kind(owner, kind)
    if len(values) != arity:
        msg = f"a {owner} has {arity} components, and {len(values)} were given."
        raise TypeError(msg)
    return tuple(kind.of(value, unit) for value in values)


def _zero(owner: str, kind: type[_KindT]) -> _KindT:
    _require_kind(owner, kind)
    return kind.of(0, kind.canonical_unit)


class Vector2(_Vector[_LinearT]):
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

    def __init__(self, x: _LinearT, y: _LinearT) -> None:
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

    @classmethod
    def of(
        cls, kind: type[_KindT], values: tuple[Numeric, Numeric], unit: UnitDef
    ) -> Vector2[_KindT]:
        """Build a vector of `kind` from numbers in `unit`, for a unit held as a value.

        `Vector2.of(Length, (3, 4), METRE)` is `Vector2(Metre(3), Metre(4))`.
        """
        x, y = _of("Vector2", kind, values, unit, 2)
        return Vector2(x, y)

    @classmethod
    def zero(cls, kind: type[_KindT]) -> Vector2[_KindT]:
        """Return the zero vector of `kind`."""
        return Vector2(_zero("Vector2", kind), _zero("Vector2", kind))


class Vector3(_Vector[_LinearT]):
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

    def __init__(self, x: _LinearT, y: _LinearT, z: _LinearT) -> None:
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
        return Vector3(x, y, z)

    @classmethod
    def zero(cls, kind: type[_KindT]) -> Vector3[_KindT]:
        """Return the zero vector of `kind`."""
        return Vector3(*(_zero("Vector3", kind) for _ in range(3)))
