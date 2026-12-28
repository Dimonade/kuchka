"""What `Vector2` and `Vector3` share: their components, algebra, and checks."""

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
from kuchka.vectors._kinds import CROSS_RULES
from kuchka.vectors._kinds import KINDS

if TYPE_CHECKING:
    from collections.abc import Callable
    from collections.abc import Iterator
    from collections.abc import Sequence

    from kuchka.quantities.base import UnitDef

_KindT = TypeVar("_KindT", bound=LinearQuantity)
"""The type a vector is made of, for the methods that name it as an argument."""

__all__: list[str] = []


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
        >>> from kuchka import Vector2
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
        >>> from kuchka import Vector2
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
        >>> from kuchka import Vector2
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
