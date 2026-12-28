"""Where a quantity meets NumPy, and the containers a comparison defers to.

Importing this module does not import NumPy.
"""

from __future__ import annotations

from typing import Any


class ElementwiseContainer:
    """A container that answers an ordering with a quantity itself.

    A quantity leaves an ordering comparison with such a container to the container,
    so `Volt(5) < samples` and `samples > Volt(5)` are the same question.
    """

    __slots__ = ()


def defers_ordering_to(other: object) -> bool:
    """Return whether an ordering comparison of a quantity is for `other` to make.

    It is for an `ElementwiseContainer`, and for an array with at least one dimension,
    such as a NumPy array or a pandas column, so that `Volt(2) > readings` is the
    mask that `readings < Volt(2)` is.
    A number of NumPy has no dimension and is no container.
    """
    return isinstance(other, ElementwiseContainer) or bool(getattr(other, "ndim", 0))


def array_ufunc(
    operand: object,
    ufunc: Any,  # noqa: ANN401 -- a NumPy ufunc, and NumPy is optional
    method: str,
    *inputs: Any,  # noqa: ANN401
    **kwargs: Any,  # noqa: ANN401
) -> Any:  # noqa: ANN401
    """Apply `ufunc` with `operand` as one value, and refuse arrays of plain numbers.

    This is the `__array_ufunc__` of a quantity and of a vector, which NumPy calls for
    an operator or a function that has one among its inputs.
    Arithmetic with an array of numbers would build one Python object per element and
    lose the type of the array, so it raises `TypeError`.
    A number of NumPy, an array of objects, and a comparison behave as they do for any
    Python object.
    """
    import numpy as np  # noqa: PLC0415 -- NumPy is optional, and it is what calls this

    # A reduction of one object returns it, so `np.max(vector)` would be the vector.
    if method != "__call__" and hasattr(operand, "components"):
        msg = (
            f"cannot reduce a {type(operand).__name__} with NumPy: take the numbers "
            "with `float_in(unit)`."
        )
        raise TypeError(msg)

    comparisons = (
        np.equal,
        np.not_equal,
        np.less,
        np.less_equal,
        np.greater,
        np.greater_equal,
    )
    if ufunc not in comparisons:
        for value in inputs:
            if value is operand:
                continue
            array = np.asanyarray(value)
            if array.ndim and array.dtype != object:
                name = type(operand).__name__
                msg = (
                    f"cannot apply NumPy `{ufunc.__name__}` to a {name} and an array "
                    f"of {array.dtype}: it would make one Python object per element. "
                    "Give the samples their unit first, with "
                    "`kuchka.numpy.QuantityArray.of(kind, samples, unit)`."
                )
                raise TypeError(msg)

    def boxed(value: object) -> object:
        if value is not operand:
            return value
        box = np.empty((), dtype=object)
        box[()] = value
        return box

    return getattr(ufunc, method)(*map(boxed, inputs), **kwargs)
