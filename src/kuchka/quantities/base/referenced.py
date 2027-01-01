"""ReferencedLogarithmicQuantity: the base for a level against a reference.

A level against a reference, such as -10 dBm, is the logarithm of how many times a
quantity exceeds a fixed reference quantity: 1 mW for the decibel-milliwatt, 1 W for
the decibel-watt.
It is a point on a logarithmic scale, as a temperature is a point on a linear one, so
the arithmetic that makes sense is that of a point and the difference between two
points, and that difference is a `LogarithmicRatio`:
``DecibelMilliwatt(3) - DecibelMilliwatt(-7) == Decibel(10)``.

A level is stored as an exact `Fraction` of decibels, so every operation in this module
is exact.
Converting between a level and the linear quantity it describes involves a logarithm
and lives on the concrete type, which names the quantity it is the level of.
"""

from __future__ import annotations

from typing import TYPE_CHECKING
from typing import ClassVar
from typing import Self
from typing import overload

from kuchka.errors import IncompatibleDimensionError
from kuchka.errors import InvalidConversionError
from kuchka.errors import InvalidMeasurementError
from kuchka.errors import MeasurementError
from kuchka.internal.display import render
from kuchka.internal.logarithm import log10_of
from kuchka.internal.logarithm import power_of_ten
from kuchka.internal.typing import override
from kuchka.numeric import Numeric
from kuchka.quantities.base.ordering import _OrderedScalarMixin
from kuchka.quantities.base.storage import ScalarQuantity
from kuchka.quantities.base.units import ReferencedLogarithmicUnitDef

if TYPE_CHECKING:
    from fractions import Fraction

    from kuchka.dimensions import Dimension
    from kuchka.quantities.base.linear import LinearQuantity
    from kuchka.quantities.logarithmic import LogarithmicRatio


def _ratio_type() -> type[LogarithmicRatio]:
    """Return `LogarithmicRatio`, what a difference of two levels is.

    It is read when it is needed, since the module that defines it builds on this
    package.
    """
    from kuchka.quantities.logarithmic import LogarithmicRatio  # noqa: PLC0415

    return LogarithmicRatio


class ReferencedLogarithmicQuantity(
    _OrderedScalarMixin, ScalarQuantity[ReferencedLogarithmicUnitDef]
):
    """Base class for the level of a quantity against a fixed reference.

    Stores its magnitude in the canonical unit (the decibel against one canonical unit
    of the reference quantity) plus the unit most recently asked to be seen in
    (``_display_unit``), which affects only ``repr()``.
    The units of one type differ by an offset, since 0 dBm is -30 dBW, which makes a
    level a point on a scale and not a vector:

    * ``level - level``: how far apart two levels are, a `LogarithmicRatio`.
        ``DecibelMilliwatt(3) - DecibelMilliwatt(-7) == Decibel(10)``.
    * ``level + ratio``, ``level - ratio``: shift a level by a gain or a loss.
        ``DecibelMilliwatt(-10) + Decibel(20) == DecibelMilliwatt(10)``, a signal of
        -10 dBm through a 20 dB amplifier.
    * ``ratio + level``: the same shift, written the other way round.
    * ``level + level`` is rejected.
        Adding the logarithms of two powers multiplies the powers, which is no
        quantity: add the linear quantities, with `to_power()`, and take the level of
        the sum.
    * ``level * number`` and ``level / number`` are not defined, since twice a level
        depends on the reference it is measured against.
    * Comparison: ordinary numeric ordering of the levels.

    A concrete subclass assigns:
    - `dimension`: the dimension of the reference quantity, such as that of a power.
    - `_reference_type`: the linear quantity type this is the level of.
    - `_decibels_per_decade`: 10 for a power quantity and 20 for a root-power quantity.
    - `canonical_unit`: the unit the magnitude is stored in, set by the unit module.
    """

    dimension: ClassVar[Dimension]
    _reference_type: ClassVar[type[LinearQuantity]]
    _decibels_per_decade: ClassVar[int]
    canonical_unit: ClassVar[ReferencedLogarithmicUnitDef]
    _unit_type: ClassVar[type] = ReferencedLogarithmicUnitDef
    __slots__ = ()

    @classmethod
    @override
    def _uncertainty_type(cls) -> type[LogarithmicRatio]:
        """Return the ratio type: the uncertainty of a level is a difference."""
        return _ratio_type()

    def _require_unit(self, unit: object) -> None:
        """Raise `InvalidConversionError` unless `unit` is a unit of this quantity."""
        if not isinstance(unit, ReferencedLogarithmicUnitDef):
            msg = (
                f"invalid conversion target {unit!r}: expected a level unit "
                f"of {type(self).__name__}, such as {self.canonical_unit.symbol}"
            )
            raise InvalidConversionError(msg)
        self._reject_foreign_unit(unit)

    def to(self, unit: ReferencedLogarithmicUnitDef) -> Self:
        """Return an equal level that displays as ``unit``.

        This never changes the value being represented, only what ``repr()`` and
        ``value_in()`` return by default.

        Raises
        ------
        InvalidConversionError
            `unit` is no level unit, or a unit of another quantity.

        """
        self._require_unit(unit)
        return type(self)._make(self._magnitude, unit)

    @override
    def value_in(self, unit: ReferencedLogarithmicUnitDef) -> Fraction:
        """Exact magnitude expressed in ``unit``, which has to be a unit of this type.

        Raises
        ------
        InvalidConversionError
            `unit` is no level unit, or a unit of another quantity.

        """
        self._require_unit(unit)
        return self._magnitude_in(unit)

    @override
    def _magnitude_in(self, unit: ReferencedLogarithmicUnitDef) -> Fraction:
        return (self._magnitude - unit.offset) / unit.scale

    @classmethod
    @override
    def _magnitude_of(
        cls, value: Fraction, unit: ReferencedLogarithmicUnitDef
    ) -> Fraction:
        return value * unit.scale + unit.offset

    @override
    def _reject_naked_number(self, operation: str, other: object) -> None:
        """Raise `InvalidMeasurementError` for a plain number met in arithmetic.

        A level moves by a gain or a loss, which a plain number does not say.
        """
        msg = (
            f"cannot {operation} a plain number ({other!r}) to a "
            f"{type(self).__name__}; a level shifts by a `LogarithmicRatio`, "
            f"e.g. Decibel({other!r})"
        )
        if operation == "add" and type(other) is int and other == 0:
            msg += (
                f". If this came from `sum()`, note that levels do not add: sum the "
                f"linear quantities with `{self._to_reference_name()}()` and take the "
                "level of the total"
            )
        raise InvalidMeasurementError(msg)

    def _to_reference_name(self) -> str:
        """Return the name of the method that turns a level into its linear quantity."""
        return f"to_{_snake(self._reference_type.__name__)}"

    def _to_reference(self) -> LinearQuantity:
        """Return the linear quantity this level describes, in canonical units."""
        reference = self._reference_type
        level = render(self._magnitude, ".6g")
        magnitude = power_of_ten(
            self._magnitude / self._decibels_per_decade,
            what=f"a level of {level} dB as a {reference.__name__}",
        )
        return reference._make(magnitude, reference.canonical_unit)

    @classmethod
    def _from_reference(cls, quantity: LinearQuantity) -> Self:
        """Return the level of `quantity`, in the canonical unit.

        Raises
        ------
        TypeError
            `quantity` is not an instance of the reference type.
        InvalidMeasurementError
            `quantity` is not positive, which no level exists for.

        """
        reference = cls._reference_type
        if not isinstance(quantity, reference):
            msg = (
                f"a {cls.__name__} is made from a {reference.__name__}, "
                f"not {type(quantity).__name__} ({quantity!r})."
            )
            raise TypeError(msg)
        value = quantity._magnitude  # noqa: SLF001 -- the exact value, in its unit
        symbol = reference.canonical_unit.symbol
        what = f"a {reference.__name__} of {render(value, '.6g')} {symbol}"
        level = (
            log10_of(value, what=what, kind=reference.__name__)
            * cls._decibels_per_decade
        )
        return cls._make(level, cls.canonical_unit)

    def __add__(self, other: LogarithmicRatio) -> Self:
        # NOTE: `other` is typed as `LogarithmicRatio`, so `DecibelMilliwatt(3) +
        # DecibelMilliwatt(3)` is a *static* error, as `Celsius(20) + Celsius(5)` is.
        # The checks below remain the authoritative runtime guard for values that
        # arrive dynamically typed.
        if isinstance(other, ReferencedLogarithmicQuantity):
            if type(self) is not type(other):
                raise IncompatibleDimensionError("add", self, other)
            msg = (
                f"Cannot add two `{type(self).__name__}` values: adding two levels "
                f"multiplies the quantities they describe, which is no "
                f"`{self._reference_type.__name__}`. Add the quantities, with "
                f"`{self._to_reference_name()}()`, and take the level of the sum, or "
                f"shift a level by a `LogarithmicRatio`, such as Decibel(3)."
            )
            raise MeasurementError(msg)
        if isinstance(other, _ratio_type()):
            return type(self)._make(
                self._magnitude + other._magnitude, self._display_unit
            )
        if isinstance(other, Numeric):
            self._reject_naked_number("add", other)
        return NotImplemented

    def __radd__(self, other: LogarithmicRatio) -> Self:
        return self.__add__(other)

    @overload
    def __sub__(self, other: Self) -> LogarithmicRatio: ...
    @overload
    def __sub__(self, other: LogarithmicRatio) -> Self: ...

    def __sub__(self, other: object) -> Self | LogarithmicRatio:
        """Subtract a level for a `LogarithmicRatio`, or a ratio to shift the level."""
        ratio = _ratio_type()
        if isinstance(other, ReferencedLogarithmicQuantity):
            if type(self) is not type(other):
                raise IncompatibleDimensionError("subtract", self, other)
            return ratio._make(self._magnitude - other._magnitude, ratio.canonical_unit)
        if isinstance(other, ratio):
            return type(self)._make(
                self._magnitude - other._magnitude, self._display_unit
            )
        if isinstance(other, Numeric):
            self._reject_naked_number("subtract", other)
        return NotImplemented

    def is_close(self, other: Self, *, tolerance: LogarithmicRatio) -> bool:
        """Return whether `other` is within `tolerance` of `self`, inclusive.

        The tolerance is a `LogarithmicRatio`, what a difference of two levels is, such
        as ``Decibel(0.5)``, and has no default.
        """
        limit = self._tolerance_limit(other, tolerance, _ratio_type())
        return abs(self._magnitude - other._magnitude) <= limit

    # NOTE: Deliberately no __mul__ / __truediv__ / __neg__ / __abs__: see the class
    # docstring for why scaling a point on a scale is left undefined.


def _snake(name: str) -> str:
    """Return the snake_case form of a CamelCase class name."""
    out: list[str] = []
    for index, character in enumerate(name):
        if character.isupper() and index:
            out.append("_")
        out.append(character.lower())
    return "".join(out)


__all__ = ["ReferencedLogarithmicQuantity"]
