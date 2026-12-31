"""Vectors with a standard uncertainty on each component.

The arithmetic is that of `Uncertain` on the components, so a result has the same type
and the same uncertainty as the same sum written out by hand.
The components are taken as independent of each other, and so are the parts of one
product: a vector scaled by an uncertain gain has the right uncertainty on each axis,
and its `norm` then reads the shared gain as if each axis had its own.
"""

from __future__ import annotations

import operator
from fractions import Fraction
from typing import TYPE_CHECKING
from typing import Any
from typing import Generic
from typing import NoReturn
from typing import TypeVar
from typing import cast
from typing import final

from kuchka.errors import InvalidMeasurementError
from kuchka.internal.numpy_boundary import ElementwiseContainer
from kuchka.internal.numpy_boundary import array_ufunc
from kuchka.internal.roots import square_root
from kuchka.internal.typing import override
from kuchka.numeric import Numeric
from kuchka.quantities.base.linear import LinearQuantity
from kuchka.uncertainty._scalar import Uncertain
from kuchka.uncertainty._vector2_operators import _UncertainVector2Operators
from kuchka.uncertainty._vector3_operators import _UncertainVector3Operators
from kuchka.vectors import Vector2
from kuchka.vectors import Vector3
from kuchka.vectors._base import _term

if TYPE_CHECKING:
    from collections.abc import Callable
    from collections.abc import Sequence
    from typing import Self

    from kuchka.quantities.base import UnitDef

_LinearT = TypeVar("_LinearT", bound=LinearQuantity)
_VectorT = TypeVar("_VectorT", bound="Vector2[Any] | Vector3[Any]")

_OPERATORS: dict[str, Callable[[Any, Any], Any]] = {
    "__mul__": operator.mul,
    "__rmul__": operator.mul,
    "__truediv__": operator.truediv,
}


def _component(value: Any, factors: Sequence[tuple[Any, Any]]) -> Any:  # noqa: ANN401
    """Return one component of a cross product with the uncertainty of its factors.

    `factors` are the two pairs whose difference of products is `value`, the first of
    each pair uncertain.
    Each uncertainty enters once, times the size of the factor beside it.
    """
    squares: Fraction = Fraction(0)
    for first, second in factors:
        uncertain = isinstance(second, Uncertain)
        other: Any = second.nominal if uncertain else second
        squares += _size(first.uncertainty, other, value) ** 2
        if uncertain:
            # the order of the two is that of the rule of the pair
            squares += _size(first.nominal, second.uncertainty, value) ** 2
    spread = square_root(squares, what=f"the uncertainty of {value!r}")
    return Uncertain(value, value._uncertainty_with_magnitude(spread))  # noqa: SLF001


def _size(left: Any, right: Any, value: Any) -> Fraction:  # noqa: ANN401
    """Return the size of one cross term, in the type of the component `value`."""
    term: Any = _term(left, right, type(value).__name__)
    return abs(cast("Fraction", term._canonical_magnitude()))  # noqa: SLF001


class _UncertainVector(ElementwiseContainer, Generic[_LinearT, _VectorT]):
    """What `UncertainVector2` and `UncertainVector3` share."""

    __slots__ = ("_components",)
    _components: tuple[Any, ...]
    _exact: type[Vector2[Any] | Vector3[Any]]

    if not TYPE_CHECKING:
        # Declared at run time only: it changes what NumPy does, and no signature.
        __array_ufunc__ = array_ufunc

        def __lt__(self, _other: object) -> NoReturn:
            """Raise: a vector has no order."""
            msg = (
                f"an {type(self).__name__} has no order: compare a bound of `norm()`, "
                "or of one component."
            )
            raise TypeError(msg)

        __le__ = __gt__ = __ge__ = __lt__

    def __init__(self, nominal: Any, uncertainty: Any) -> None:  # noqa: ANN401
        """Hold `nominal` with the standard `uncertainty` of each component.

        Parameters
        ----------
        nominal : Vector2 or Vector3
            The measured vector, of the arity of this class.
        uncertainty : vector or quantity
            A vector of the same type with the uncertainty of each component, or one
            quantity, the uncertainty of every component, each on its own.

        Raises
        ------
        InvalidMeasurementError
            The two do not fit together, or an uncertainty is negative.

        """
        if type(nominal) is not self._exact:
            msg = (
                f"the value of an {type(self).__name__} is a "
                f"{self._exact.__name__}, got {type(nominal).__name__}."
            )
            raise InvalidMeasurementError(msg)
        if type(uncertainty) is self._exact:
            spreads: tuple[Any, ...] = uncertainty.components
        else:
            spreads = (uncertainty,) * len(nominal.components)
        parts = [
            Uncertain(value, spread)
            for value, spread in zip(nominal.components, spreads, strict=True)
        ]
        object.__setattr__(self, "_components", tuple(parts))

    @property
    def components(self) -> tuple[Uncertain[_LinearT], ...]:
        """Each component with its uncertainty."""
        return cast("tuple[Uncertain[_LinearT], ...]", self._components)

    @property
    def x(self) -> Uncertain[_LinearT]:
        """The first component."""
        return cast("Uncertain[_LinearT]", self._components[0])

    @property
    def y(self) -> Uncertain[_LinearT]:
        """The second component."""
        return cast("Uncertain[_LinearT]", self._components[1])

    def _vector(self, parts: Sequence[Any]) -> Any:  # noqa: ANN401
        return self._exact(*parts)

    def _from(self, parts: Sequence[Uncertain[Any]]) -> Any:  # noqa: ANN401
        """Return the vector with these components, of this arity."""
        return type(self)(
            self._vector([part.nominal for part in parts]),
            self._vector([part.uncertainty for part in parts]),
        )

    def _parts(self, other: object) -> tuple[Any, ...] | None:
        """Return the components of a vector beside this one, exact or uncertain."""
        if type(other) is type(self) or type(other) is self._exact:
            return cast("tuple[Any, ...]", cast("Any", other).components)
        if hasattr(other, "components"):
            msg = (
                f"cannot combine a {type(self).__name__} and a "
                f"{type(other).__name__}: a vector has a fixed number of axes."
            )
            raise TypeError(msg)
        return None

    def _zip(self, operation: Callable[[Any, Any], Any], other: object) -> Any:  # noqa: ANN401
        parts = self._parts(other)
        if parts is None:
            return NotImplemented
        pairs = zip(self._components, parts, strict=True)
        return self._from([operation(mine, theirs) for mine, theirs in pairs])

    def __add__(self, other: Any) -> Any:  # noqa: ANN401
        """Add component by component."""
        return self._zip(operator.add, other)

    def __radd__(self, other: Any) -> Any:  # noqa: ANN401
        """Add this vector to an exact one."""
        return self._zip(operator.add, other)

    def __sub__(self, other: Any) -> Any:  # noqa: ANN401
        """Subtract component by component."""
        return self._zip(operator.sub, other)

    def __rsub__(self, other: Any) -> Any:  # noqa: ANN401
        """Subtract this vector from an exact one."""
        return self._zip(lambda mine, theirs: theirs - mine, other)

    def __neg__(self) -> Any:  # noqa: ANN401
        """Negate each component and keep its uncertainty."""
        return self._from([-part for part in self._components])

    def _operate(self, method: str, other: object) -> Any:  # noqa: ANN401
        """Run behind the generated signatures."""
        if method == "norm_squared":
            return self._sum([part**2 for part in self._components])
        if method == "dot":
            parts = self._parts(other)
            if parts is None:
                return NotImplemented
            pairs = zip(self._components, parts, strict=True)
            return self._sum([mine * theirs for mine, theirs in pairs])
        if method in {"cross", "cross_z"}:
            return self._cross(other)
        if isinstance(other, Numeric | LinearQuantity) or type(other) is Uncertain:
            scale = _OPERATORS[method]
            return self._from([scale(part, other) for part in self._components])
        return NotImplemented

    @staticmethod
    def _sum(terms: Sequence[Uncertain[Any]]) -> Uncertain[Any]:
        total: Any = terms[0]
        for term in terms[1:]:
            total = total + term
        return cast("Uncertain[Any]", total)

    def _crossed(self, other: object) -> Any:  # noqa: ANN401
        """Return the exact cross product and the other components, or `None`.

        The product of the values says what type each component has, and refuses a
        pair with no rule, as it does without an uncertainty.
        """
        parts = self._parts(other)
        if parts is None:
            return None
        values = [p.nominal if isinstance(p, Uncertain) else p for p in parts]
        nominal: Any = self.nominal
        return nominal.cross(self._vector(values)), parts

    def _cross(self, other: object) -> Any:  # noqa: ANN401
        raise NotImplementedError

    def norm(self) -> Uncertain[_LinearT]:
        """Return the length, with the uncertainty of the components along it.

        This treats the component errors as independent. If one uncertain gain is
        their only source, take the exact norm first and apply the gain once.
        Applying it to the vector first gives the right marginal per component
        but loses their shared error in the norm:

        >>> from kuchka import Metre
        >>> from kuchka import Ratio
        >>> from kuchka import Vector2
        >>> from kuchka.uncertainty import plus_minus
        >>> arm = Vector2(Metre(3), Metre(4))
        >>> gain = plus_minus(Ratio(1), Ratio(0.1))
        >>> (plus_minus(arm, Metre(0)) * gain).norm()
        5.00 ± 0.37 m
        >>> arm.norm() * gain
        5.00 ± 0.50 m

        Raises
        ------
        InvalidMeasurementError
            Every component is zero: the length has no first-order uncertainty there,
            since it grows whichever way a component moves.

        """
        nominal: Any = self.nominal.norm()
        values: list[Fraction] = [
            part.nominal._canonical_magnitude()  # noqa: SLF001
            for part in self._components
        ]
        spreads: list[Fraction] = [
            part.uncertainty._canonical_magnitude()  # noqa: SLF001
            for part in self._components
        ]
        total = sum((value * value for value in values), Fraction(0))
        if total == 0:
            msg = (
                "the norm of a zero vector has no first-order uncertainty: read the "
                "components, or `norm_squared()`."
            )
            raise InvalidMeasurementError(msg)
        pairs = zip(values, spreads, strict=True)
        products = (value * spread for value, spread in pairs)
        squared = sum((term * term for term in products), Fraction(0)) / total
        spread = square_root(squared, what=f"the norm of {self!r}")
        build: Any = Uncertain
        uncertainty = nominal._uncertainty_with_magnitude(spread)  # noqa: SLF001
        return cast("Uncertain[_LinearT]", build(nominal, uncertainty))

    @property
    def nominal(self) -> _VectorT:
        """The measured vector."""
        return cast(
            "_VectorT", self._vector([part.nominal for part in self._components])
        )

    @property
    def uncertainty(self) -> _VectorT:
        """The standard uncertainty of each component, as a vector."""
        return cast(
            "_VectorT", self._vector([part.uncertainty for part in self._components])
        )

    def to(self, unit: UnitDef) -> Self:
        """Return an equal vector that displays in `unit`."""
        parts = [part.to(unit) for part in self._components]
        return cast("Self", self._from(parts))

    def value_in(
        self, unit: UnitDef
    ) -> tuple[tuple[Fraction, ...], tuple[Fraction, ...]]:
        """Return the values and the uncertainties in `unit`, exact."""
        read = [part.value_in(unit) for part in self._components]
        values = cast("list[Fraction]", [value for value, _ in read])
        spreads = cast("list[Fraction]", [spread for _, spread in read])
        return tuple(values), tuple(spreads)

    def float_in(self, unit: UnitDef) -> tuple[tuple[float, ...], tuple[float, ...]]:
        """Return the values and the uncertainties in `unit` as `float`."""
        read = [part.float_in(unit) for part in self._components]
        values = cast("list[float]", [value for value, _ in read])
        spreads = cast("list[float]", [spread for _, spread in read])
        return tuple(values), tuple(spreads)

    @override
    def __eq__(self, other: object) -> bool:
        if type(other) is not type(self):
            return NotImplemented
        return self._components == cast("_UncertainVector[Any, Any]", other)._components

    @override
    def __hash__(self) -> int:
        return hash((type(self), self._components))

    def __bool__(self) -> NoReturn:
        """Raise: a vector with an uncertainty has no truth value."""
        msg = f"the truth value of an {type(self).__name__} is ambiguous."
        raise TypeError(msg)

    @override
    def __setattr__(self, name: str, value: object) -> NoReturn:
        raise AttributeError(f"{type(self).__name__} is immutable")

    @override
    def __delattr__(self, name: str) -> NoReturn:
        raise AttributeError(f"{type(self).__name__} is immutable")

    @override
    def __reduce__(self) -> tuple[type, tuple[object, object]]:
        return type(self), (self.nominal, self.uncertainty)

    @override
    def __repr__(self) -> str:
        parts = ", ".join(repr(part) for part in self._components)
        return f"{type(self).__name__}({parts})"


@final
class UncertainVector2(
    _UncertainVector[_LinearT, Vector2[_LinearT]], _UncertainVector2Operators[_LinearT]
):
    """A `Vector2` with a standard uncertainty on each component.

    >>> from kuchka import Metre
    >>> from kuchka import Millimetre
    >>> from kuchka import Vector2
    >>> from kuchka.uncertainty import plus_minus
    >>> offset = plus_minus(Vector2(Metre(3), Metre(4)), Millimetre(10))
    >>> offset.norm()
    5.000 ± 0.010 m

    """

    __slots__ = ()
    _exact = Vector2

    if TYPE_CHECKING:
        # typed per arity, so that another arity or type of vector is refused
        @override
        def __add__(
            self, other: UncertainVector2[_LinearT] | Vector2[_LinearT]
        ) -> Self: ...
        @override
        def __radd__(self, other: Vector2[_LinearT]) -> Self: ...
        @override
        def __sub__(
            self, other: UncertainVector2[_LinearT] | Vector2[_LinearT]
        ) -> Self: ...
        @override
        def __rsub__(self, other: Vector2[_LinearT]) -> Self: ...
        @override
        def __neg__(self) -> Self: ...

    @override
    def _cross(self, other: object) -> Any:  # noqa: ANN401
        crossed = self._crossed(other)
        if crossed is None:
            return NotImplemented
        result, parts = crossed
        mine = self._components
        return _component(result, [(mine[0], parts[1]), (mine[1], parts[0])])


@final
class UncertainVector3(
    _UncertainVector[_LinearT, Vector3[_LinearT]], _UncertainVector3Operators[_LinearT]
):
    """A `Vector3` with a standard uncertainty on each component.

    >>> from kuchka import Metre
    >>> from kuchka import Newton
    >>> from kuchka import Vector3
    >>> from kuchka.uncertainty import plus_minus
    >>> arm = plus_minus(Vector3(Metre(2), Metre(0), Metre(0)), Metre(0.1))
    >>> push = Vector3(Newton(0), Newton(10), Newton(0))
    >>> arm.cross(push).z
    20.0 ± 1.0 N·m

    """

    __slots__ = ()
    _exact = Vector3

    if TYPE_CHECKING:
        # typed per arity, so that another arity or type of vector is refused
        @override
        def __add__(
            self, other: UncertainVector3[_LinearT] | Vector3[_LinearT]
        ) -> Self: ...
        @override
        def __radd__(self, other: Vector3[_LinearT]) -> Self: ...
        @override
        def __sub__(
            self, other: UncertainVector3[_LinearT] | Vector3[_LinearT]
        ) -> Self: ...
        @override
        def __rsub__(self, other: Vector3[_LinearT]) -> Self: ...
        @override
        def __neg__(self) -> Self: ...

    @property
    def z(self) -> Uncertain[_LinearT]:
        """The third component."""
        return cast("Uncertain[_LinearT]", self._components[2])

    @override
    def _cross(self, other: object) -> Any:  # noqa: ANN401
        crossed = self._crossed(other)
        if crossed is None:
            return NotImplemented
        result, parts = crossed
        mine = self._components
        return self._from(
            [
                _component(value, [(mine[i], parts[j]), (mine[j], parts[i])])
                for value, i, j in zip(
                    result.components, (1, 2, 0), (2, 0, 1), strict=True
                )
            ],
        )


__all__ = ["UncertainVector2", "UncertainVector3"]
