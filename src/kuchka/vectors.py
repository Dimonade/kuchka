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
The products with a quantity (`Vector3[Length] / Time` is a `Vector3[Velocity]`), the
`dot` product, the `cross` product, and `norm_squared()` are exact too.
The norm is exact where its root is, as `Voltage` is for `VoltageSquared.sqrt()`, and
otherwise it is evaluated in `Decimal` at the active context precision.
That one approximation is why `v.norm() ** 2 == v.norm_squared()` needs `is_close`, and
why `is_close` compares the squares and never takes a root.

The types a vector has products for are the ones of a physical vector (a length, a
velocity, a force, a field), and the pairs that are declared are the pairs the registry
has a result for, so what a type checker infers is what runs and any other pair is
refused by both.
The cross product is not the product of two quantities, since a `Length` times a `Force`
is an energy and their cross product is a torque, so each pair that has one is listed.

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
>>> from kuchka import Newton, Second
>>> stage / Second(2)
Vector3(1.5 m/s, 2 m/s, 0 m/s)
>>> lever = Vector3(Metre(1), Metre(0), Metre(0))
>>> lever.cross(Vector3(Newton(0), Newton(1), Newton(0)))
Vector3(0 N·m, 0 N·m, 1 N·m)

"""

from __future__ import annotations

import operator
from fractions import Fraction
from typing import TYPE_CHECKING
from typing import Any
from typing import Generic
from typing import NoReturn
from typing import Self
from typing import TypeVar
from typing import cast

from kuchka._vector2_operators import _Vector2Operators
from kuchka._vector3_operators import _Vector3Operators
from kuchka._vector_kinds import CROSS_RULES
from kuchka._vector_kinds import KINDS
from kuchka.errors import IncompatibleDimensionError
from kuchka.internal.numpy_boundary import ElementwiseContainer
from kuchka.internal.numpy_boundary import array_ufunc
from kuchka.internal.roots import square_root
from kuchka.internal.typing import override
from kuchka.numeric import Numeric
from kuchka.quantities.base import LinearQuantity
from kuchka.quantities.base.linear import _LinearT
from kuchka.quantities.base.shapes import shape_of
from kuchka.quantities.base.storage import ScalarQuantity
from kuchka.quantities.mechanics.torque import Torque
from kuchka.quantities.proportion import Proportion

if TYPE_CHECKING:
    from collections.abc import Callable
    from collections.abc import Iterator
    from collections.abc import Sequence

    from kuchka._vector2_operators import _ComponentT as _Component2T
    from kuchka._vector3_operators import _ComponentT as _Component3T
    from kuchka.quantities.base import UnitDef

_KindT = TypeVar("_KindT", bound=LinearQuantity)
"""The type a vector is made of, for the methods that name it as an argument."""

__all__ = ["Vector2", "Vector3"]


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
    shape = shape_of(type(component))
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
    cls: type[_LinearT] = type(component)
    return cls.of(component.value_in(unit), unit)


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


class _Vector(ElementwiseContainer, Generic[_LinearT]):
    """What `Vector2` and `Vector3` share: the algebra of the components."""

    __slots__ = ()

    if not TYPE_CHECKING:
        # Declared at run time only: it changes what NumPy does, and no signature.
        __array_ufunc__ = array_ufunc

        # Declared at run time only, so that a type checker rejects what raises.

        def __array__(self, *args: object, **kwargs: object) -> NoReturn:
            """Refuse the NumPy functions that would treat a vector as one object.

            `np.max(vector)` would return the vector itself, not its largest
            component.
            """
            msg = (
                f"a {type(self).__name__} is no NumPy array: take the numbers with "
                "`float_in(unit)`."
            )
            raise TypeError(msg)

        def _refuse_order(self, other: object) -> NoReturn:  # noqa: ARG002
            msg = (
                f"a {type(self).__name__} has no order: compare `norm()`, or one "
                "component."
            )
            raise TypeError(msg)

        __lt__ = __le__ = __gt__ = __ge__ = _refuse_order

        def __radd__(self, other: object) -> object:
            self._reject_number("add", other)
            return NotImplemented

        def __rsub__(self, other: object) -> object:
            self._reject_number("subtract", other)
            return NotImplemented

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

    def _reject_number(self, operation: str, other: object) -> None:
        """Raise for a plain number in a sum, as a component of the vector does."""
        if isinstance(other, Numeric):
            self.components[0]._reject_naked_number(operation, other)  # noqa: SLF001

    def to(self, unit: UnitDef) -> Self:
        """Return the vector shown in `unit`.

        The components are exact, so nothing is rounded.
        Raises `InvalidConversionError` if `unit` is no unit of their type.

        Examples
        --------
        >>> from kuchka import Metre
        >>> from kuchka.units import MILLIMETRE
        >>> Vector2(Metre(1), Metre(2)).to(MILLIMETRE)
        Vector2(1000 mm, 2000 mm)

        """
        return self._from([c.to(unit) for c in self.components])

    def float_in(self, unit: UnitDef) -> tuple[float, ...]:
        """Return the components as floats in `unit`, as a quantity gives its own.

        Examples
        --------
        >>> from kuchka import Metre
        >>> from kuchka.units import MILLIMETRE
        >>> Vector2(Metre(1), Metre(2)).float_in(MILLIMETRE)
        (1000.0, 2000.0)

        """
        return tuple(c.float_in(unit) for c in self.components)

    def format_parts(self, format_spec: str = "") -> tuple[tuple[str, ...], str]:
        """Return the formatted magnitudes of the components, and their unit symbol.

        Examples
        --------
        >>> from kuchka import Metre
        >>> Vector2(Metre(1), Metre(2)).format_parts(".1f")
        (('1.0', '2.0'), 'm')

        """
        parts = [c.format_parts(format_spec) for c in self.components]
        return tuple(magnitude for magnitude, _ in parts), parts[0][1]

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
            self._reject_number("add", other)
            return NotImplemented
        return self._from(
            [a + b for a, b in zip(self.components, right.components, strict=True)]
        )

    def __sub__(self, other: Self) -> Self:
        """Return the difference, component by component; the types must be the same."""
        right = self._alongside("subtract", other)
        if right is None:
            self._reject_number("subtract", other)
            return NotImplemented
        return self._from(
            [a - b for a, b in zip(self.components, right.components, strict=True)]
        )

    def __neg__(self) -> Self:
        """Return the vector pointing the other way."""
        return self._from([-c for c in self.components])

    def _operate(self, method: str, other: object) -> Any:  # noqa: ANN401
        """Return what the operator `method` gives with `other`.

        The signatures are the generated ones, and this is what runs behind each: a
        scaling by a number or a `Proportion`, a product or a quotient with a quantity,
        and `dot`, `cross`, and `norm_squared`.
        """
        if method == "norm_squared":
            return self._norm_squared()
        if method == "dot":
            return self._dot(other)
        if method in {"cross", "cross_z"}:
            return self._cross(other)
        if isinstance(other, Numeric | Proportion):
            return self._scaled(method, other)
        if isinstance(other, LinearQuantity):
            return self._with_quantity(method, other)
        return NotImplemented

    def _scaled(self, method: str, other: Numeric | Proportion) -> Self:
        """Return the vector scaled by a number or a `Proportion`.

        Each component is of its own type again.
        """
        scale = _OPERATORS[method]
        scaled: list[LinearQuantity] = []
        for component in self.components:
            result = scale(component, other)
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

    def _declared(self, what: str) -> None:
        """Raise `TypeError` unless `what` is declared for this type.

        What a type checker is told is what runs: the types a vector has products for
        are the ones of `kuchka._vector_kinds`, and nothing else is accepted here.
        """
        kind = type(self.components[0]).__name__
        if kind in KINDS:
            return
        msg = (
            f"{what} of a {type(self).__name__} of `{kind}` is not declared: the types "
            "of a vector with products are listed in `kuchka._vector_kinds`."
        )
        raise TypeError(msg)

    def _with_quantity(self, method: str, other: LinearQuantity) -> Self:
        """Return the vector times or over a quantity, as a vector of the result."""
        self._declared("the product")
        apply = _OPERATORS[method]
        results = [apply(component, other) for component in self.components]
        return self._from(_quantities(results))

    def _dot(self, other: object) -> LinearQuantity | Fraction:
        """Return the sum of the products of the components, a quantity."""
        right = self._alongside("take the dot product of", other)
        if right is None:
            msg = (
                f"cannot take the dot product of a {type(self).__name__} and {other!r}."
            )
            raise TypeError(msg)
        self._declared("the dot product")
        right._declared("the dot product")  # noqa: SLF001 -- the same class
        products: list[Any] = [
            a * b for a, b in zip(self.components, right.components, strict=True)
        ]
        total: Any = products[0]
        for product in products[1:]:
            total = total + product
        return cast("LinearQuantity | Fraction", total)

    def _norm_squared(self) -> LinearQuantity:
        """Return the square of the norm, exact, as the squared type."""
        self._declared("the square of the norm")
        squares: list[Any] = _quantities([c * c for c in self.components])
        total: Any = squares[0]
        for square in squares[1:]:
            total = total + square
        return cast("LinearQuantity", total)

    def _cross(self, other: object) -> Any:  # noqa: ANN401
        """Return the cross product: a vector in space, a component in a plane."""
        raise NotImplementedError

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
        cls: type[_LinearT] = type(first)
        canonical = cls.canonical_unit
        squares = sum(
            (c.value_in(canonical) ** 2 for c in self.components), start=Fraction(0)
        )
        root = square_root(squares, what="the sum of the squares of the components")
        return _shown_in(cls.of(root, canonical), first.unit)

    @override
    def __format__(self, format_spec: str) -> str:
        """Format each component with `format_spec`, as a quantity formats itself."""
        shown = ", ".join(format(c, format_spec) for c in self.components)
        return f"{type(self).__name__}({shown})"

    @override
    def __repr__(self) -> str:
        return format(self, "")


_OPERATORS: dict[str, Callable[[Any, Any], Any]] = {
    "__mul__": operator.mul,
    "__rmul__": lambda component, other: other * component,
    "__truediv__": operator.truediv,
}
"""What each operator of a vector does to a component and its operand."""

_BUILDERS: dict[tuple[str, str], Callable[[Any, Any], LinearQuantity]] = {
    ("Length", "Force"): lambda length, force: Torque.from_force(force, length),
}
"""The pairs whose cross product is not the product of the two quantities."""


def _quantities(results: Sequence[object]) -> list[LinearQuantity]:
    """Return `results` as quantities of one type, which is what a vector holds."""
    found = [r for r in results if isinstance(r, LinearQuantity)]
    if len(found) != len(results) or len({type(r) for r in found}) != 1:
        msg = "the result is not a quantity a vector can hold, such as a plain number."
        raise TypeError(msg)
    return found


def _rule(left: LinearQuantity, right: LinearQuantity) -> str:
    """Return the type that the cross product of `left` and `right` has."""
    names = (type(left).__name__, type(right).__name__)
    for first, second, result in CROSS_RULES:
        if (first, second) == names:
            return result
    msg = (
        f"the cross product of `{names[0]}` and `{names[1]}` is not declared: the "
        "pairs are listed in `kuchka._vector_kinds.CROSS_RULES`."
    )
    raise TypeError(msg)


def _term(left: Any, right: Any, result: str) -> LinearQuantity:  # noqa: ANN401
    """Return the product of two components in the type that the cross product has."""
    names = (type(left).__name__, type(right).__name__)
    build = _BUILDERS.get(names)
    product: Any = build(left, right) if build else left * right
    if type(product).__name__ != result:
        got = type(product).__name__
        msg = (
            f"the cross rule of `{names[0]}` and `{names[1]}` gives `{result}`, "
            f"and not `{got}`."
        )
        raise TypeError(msg)
    return cast("LinearQuantity", product)


def _sub(left: Any, right: Any) -> LinearQuantity:  # noqa: ANN401
    return cast("LinearQuantity", left - right)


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
