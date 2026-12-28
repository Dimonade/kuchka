"""The arithmetic of an array, typed by the registry as the scalars are."""

from __future__ import annotations

import operator
from fractions import Fraction
from typing import TYPE_CHECKING
from typing import Any
from typing import NoReturn
from typing import Self
from typing import cast

try:
    import numpy as np
except ImportError as exc:  # pragma: no cover -- the module is for installs with numpy
    msg = "Install kuchka[numpy] to use array quantities"
    raise ImportError(msg) from exc

from kuchka.errors import DivisionByZeroError
from kuchka.numeric import Numeric
from kuchka.quantities.base import LinearQuantity
from kuchka.quantities.base.linear import _LinearT
from kuchka.quantities.proportion import Proportion

if TYPE_CHECKING:
    from numpy.typing import NDArray

from kuchka.numpy._base import _COMPARED
from kuchka.numpy._base import _ArrayBase
from kuchka.numpy._base import _require_kind
from kuchka.numpy._buffers import _as_float
from kuchka.numpy._buffers import _computed
from kuchka.numpy._buffers import _locked
from kuchka.numpy._buffers import _rescaled

__all__: list[str] = []


class _Arithmetic(_ArrayBase[_LinearT]):
    """The sums, products, and powers of `QuantityArray`."""

    __slots__ = ()

    # Sums keep the type, so they are written here; the products, whose type the
    # registry gives, are the generated overloads of `_QuantityArrayOperators`.

    def __add__(self, other: _LinearT | Self) -> Self:
        """Return the elementwise sum, shown in the unit of the left operand.

        `other` is an array of the same type and length, or one quantity of it.

        Examples
        --------
        >>> from kuchka import Millivolt
        >>> from kuchka.numpy import QuantityArray
        >>> from kuchka import Voltage
        >>> from kuchka.units import MILLIVOLT
        >>> raw = QuantityArray.of(Voltage, [1252, 1248], MILLIVOLT)
        >>> raw - Millivolt(1250)
        QuantityArray(Voltage, [2, -2] mV)

        """
        return cast("Self", self._summed(np.add, "add", other, reflected=False))

    def __radd__(self, other: _LinearT) -> Self:
        return cast("Self", self._summed(np.add, "add", other, reflected=True))

    def __sub__(self, other: _LinearT | Self) -> Self:
        return cast(
            "Self", self._summed(np.subtract, "subtract", other, reflected=False)
        )

    def __rsub__(self, other: _LinearT) -> Self:
        return cast(
            "Self", self._summed(np.subtract, "subtract", other, reflected=True)
        )

    def __neg__(self) -> Self:
        return self._holding(_locked(np.negative(self._data)))

    def __abs__(self) -> Self:
        return self._holding(_locked(np.abs(self._data)))

    if not TYPE_CHECKING:
        # Declared at run time only, for the message: a type checker rejects them.

        def _refuse_floor(self, other: object) -> NoReturn:  # noqa: ARG002
            """Refuse `//`, `%`, and `divmod`, which floats answer wrongly.

            `0.3 // 0.1` is 2 in floating point and 3 exactly: a rounding in the
            last bit moves a floor by a whole step.
            """
            msg = (
                "a QuantityArray has no `//`, `%`, or `divmod`: on floats a sample "
                "on a step boundary can land one step off. Use the scalars for an "
                "exact answer, or `float_in(unit)` and NumPy."
            )
            raise TypeError(msg)

        __floordiv__ = __rfloordiv__ = __mod__ = __rmod__ = _refuse_floor
        __divmod__ = __rdivmod__ = _refuse_floor

    def _summed(
        self, ufunc: np.ufunc, operation: str, other: object, *, reflected: bool
    ) -> Any:  # noqa: ANN401 -- an array, or `NotImplemented`
        """Return the sum or the difference with an array or a quantity.

        The result is in the unit of the left operand.
        """
        if isinstance(other, Numeric | np.integer | np.floating):
            # The words of a scalar, which refuses a plain number in the same way.
            zero = self._kind.of(0, self._unit)
            zero._reject_naked_number(operation, other)  # noqa: SLF001
        if not isinstance(other, _COMPARED):
            return NotImplemented
        theirs: NDArray[np.float64] | float
        unit = self._unit
        if isinstance(other, _ArrayBase) and other.kind is self._kind:
            if len(other) != len(self):
                msg = f"the arrays hold {len(self)} and {len(other)} samples."
                raise ValueError(msg)
            theirs = other.float_in(unit)
        elif isinstance(other, LinearQuantity) and type(other) is self._kind:
            if reflected:
                unit = other.unit
            theirs = other.float_in(unit)
        else:
            self._refuse_operand(other, operation)
        mine = self.float_in(unit)
        left, right = (theirs, mine) if reflected else (mine, theirs)
        return self._holding(_computed(operation, ufunc, left, right), unit)

    def _operate(self, method: str, other: object) -> Any:  # noqa: ANN401
        """Return a product, a quotient, or a power, which the registry types.

        One scalar operation on a sample of one gives the type of the result, the
        unit it shows in, the factor of the rule, and the error of a refused pair.
        """
        if method == "__pow__":
            return self._powered(other)
        if isinstance(other, np.integer | np.floating):
            other = other.item()
        reflected = method in {"__rmul__", "__rtruediv__"}
        divides = method in {"__truediv__", "__rtruediv__"}
        values: NDArray[np.float64] | None = None
        beside: object = other
        if isinstance(other, _ArrayBase):
            if len(other) != len(self):
                msg = f"the arrays hold {len(self)} and {len(other)} samples."
                raise ValueError(msg)
            beside, values = other.kind.of(1, other.unit), other._data  # noqa: SLF001
        elif not isinstance(other, LinearQuantity | Proportion | Numeric):
            return NotImplemented
        # One of each array's unit, so the result is the factor of the samples.
        sample = self._kind.of(1, self._unit)
        left, right = (beside, sample) if reflected else (sample, beside)
        apply = operator.truediv if divides else operator.mul
        result = apply(cast("Any", left), cast("Any", right))
        if divides:
            self._require_divisor(other, reflected=reflected)
        factor = _magnitude(result)
        if reflected and divides:
            # `other / array`: the samples divide the factor.
            data = _computed("divide", np.true_divide, _as_float(factor), self._data)
            return _wrapped(type(self), result, data)
        data = self._data
        if values is not None:
            ufunc = np.true_divide if divides else np.multiply
            operation = "divide" if divides else "multiply"
            data = _computed(operation, ufunc, data, values)
        if factor != 1 or values is None:
            data = _rescaled(data, factor)
        return _wrapped(type(self), result, data)

    def _require_divisor(self, other: object, *, reflected: bool) -> None:
        """Raise `DivisionByZeroError` if a divisor among the samples is zero.

        A divisor that is one quantity or number has been refused by the scalars.
        """
        if reflected:
            divisors: _ArrayBase[Any] = self
        elif isinstance(other, _ArrayBase):
            divisors = other
        else:
            return
        if divisors._data.all():  # noqa: SLF001
            return
        index = int(np.argmin(divisors._data != 0))  # noqa: SLF001
        dividend = other
        if not reflected:
            # A sample that is not finite has no quantity to name it with.
            mine = self._data[index]
            dividend = self._scalar(float(mine)) if np.isfinite(mine) else mine
        raise DivisionByZeroError(dividend, divisors._scalar(0))  # noqa: SLF001

    def _powered(self, exponent: object) -> Any:  # noqa: ANN401
        """Return each sample to the power of `exponent`, for 2, 3, or 4."""
        if type(exponent) is not int or exponent not in _POWERS:
            msg = f"an array is raised to 2, 3, or 4, not to {exponent!r}."
            raise TypeError(msg)
        result = cast("Any", self._kind.of(1, self._unit)) ** exponent
        factor = _magnitude(result)
        data = _computed("raise to a power", np.power, self._data, exponent)
        if factor != 1:
            data = _rescaled(data, factor)
        return _wrapped(type(self), result, data)


_POWERS = (2, 3, 4)
"""The exponents an array takes."""


def _magnitude(result: object) -> Fraction:
    """Return the magnitude of a result of a scalar operation, in its own unit."""
    if isinstance(result, Fraction):
        return result
    quantity = cast("LinearQuantity", result)
    _require_kind(type(quantity))
    return quantity.value_in(quantity.unit)


def _wrapped(
    cls: type[_ArrayBase[Any]], result: object, data: NDArray[np.float64]
) -> Any:  # noqa: ANN401
    """Return `data` as the container of what `result` is a sample of."""
    if isinstance(result, Fraction):
        return data
    quantity = cast("LinearQuantity", result)
    return cls._make(type(quantity), data, quantity.unit)
