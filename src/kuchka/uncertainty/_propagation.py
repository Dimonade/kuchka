"""First-order propagation of independent standard uncertainties."""

from __future__ import annotations

from typing import TYPE_CHECKING
from typing import Protocol
from typing import cast

from kuchka.errors import InvalidMeasurementError
from kuchka.internal.roots import square_root
from kuchka.quantities.base import ScalarQuantity

if TYPE_CHECKING:
    from fractions import Fraction
    from typing import Any
    from typing import Self

    from kuchka.numeric import Numeric


class _PropagationQuantity(Protocol):
    """The quantity operations the uncertainty engine needs."""

    def _canonical_magnitude(self) -> Fraction: ...
    def _uncertainty_with_magnitude(self, magnitude: Fraction) -> Self: ...


def _as_propagation_quantity(value: ScalarQuantity[Any]) -> _PropagationQuantity:
    """Return `value` as an uncertainty-engine value.

    Validation guarantees that an uncertainty is a linear, modular, or pure
    logarithmic quantity, all of which implement the protocol.
    """
    return cast("_PropagationQuantity", value)


def _quadrature(
    first: ScalarQuantity[Any], second: ScalarQuantity[Any]
) -> ScalarQuantity[Any]:
    """Return the root-sum-of-squares of two independent uncertainties."""
    left = _as_propagation_quantity(first)
    right = _as_propagation_quantity(second)
    magnitude = square_root(
        left._canonical_magnitude() ** 2 + right._canonical_magnitude() ** 2,  # noqa: SLF001 -- protocol operation
        what=f"the quadrature of {first!r} and {second!r}",
    )
    return cast(
        "ScalarQuantity[Any]",
        left._uncertainty_with_magnitude(magnitude),  # noqa: SLF001 -- protocol operation
    )


def _scaled_uncertainty(
    uncertainty: ScalarQuantity[Any], factor: Fraction
) -> ScalarQuantity[Any]:
    """Return `uncertainty` scaled by the absolute size of `factor`."""
    value = _as_propagation_quantity(uncertainty)
    return cast(
        "ScalarQuantity[Any]",
        value._uncertainty_with_magnitude(  # noqa: SLF001 -- protocol operation
            value._canonical_magnitude() * abs(factor)  # noqa: SLF001 -- protocol operation
        ),
    )


def _require_quantity(
    result: object, operation: str, left: object, right: object
) -> ScalarQuantity[Any]:
    """Return `result` if it is a quantity, or raise `InvalidMeasurementError`."""
    if isinstance(result, ScalarQuantity):
        return result
    msg = (
        f"cannot {operation} {type(left).__name__} and {type(right).__name__} with an "
        f"uncertainty: the result is {type(result).__name__}, not a quantity."
    )
    raise InvalidMeasurementError(msg)


def _product(
    left: ScalarQuantity[Any],
    left_uncertainty: ScalarQuantity[Any] | None,
    right: ScalarQuantity[Any],
    right_uncertainty: ScalarQuantity[Any] | None,
) -> tuple[ScalarQuantity[Any], ScalarQuantity[Any]]:
    """Multiply two quantities and propagate independent uncertainties."""
    left_any: Any = left
    right_any: Any = right
    nominal = _require_quantity(left_any * right_any, "multiply", left, right)
    first: ScalarQuantity[Any] | None = None
    second: ScalarQuantity[Any] | None = None
    if left_uncertainty is not None:
        ua: Any = left_uncertainty
        first = _require_quantity(ua * abs(right_any), "multiply", left, right)
    if right_uncertainty is not None:
        ub: Any = right_uncertainty
        second = _require_quantity(abs(left_any) * ub, "multiply", left, right)
    if first is not None and second is not None:
        return nominal, _quadrature(first, second)
    uncertainty = first if first is not None else second
    assert uncertainty is not None  # noqa: S101 -- one operand is always uncertain
    return nominal, uncertainty


def _quotient(
    left: ScalarQuantity[Any] | Numeric,
    left_uncertainty: ScalarQuantity[Any] | None,
    right: ScalarQuantity[Any],
    right_uncertainty: ScalarQuantity[Any] | None,
) -> tuple[ScalarQuantity[Any], ScalarQuantity[Any]]:
    """Divide `left` by `right` and propagate independent uncertainties."""
    left_any: Any = left
    right_any: Any = right
    nominal = _require_quantity(left_any / right_any, "divide", left, right)
    first: ScalarQuantity[Any] | None = None
    second: ScalarQuantity[Any] | None = None
    if left_uncertainty is not None:
        ua: Any = left_uncertainty
        first = _require_quantity(ua / abs(right_any), "divide", left, right)
    if right_uncertainty is not None:
        ub: Any = right_uncertainty
        nominal_any: Any = nominal
        second = _require_quantity(
            abs(nominal_any) * (ub / abs(right_any)), "divide", left, right
        )
    if first is not None and second is not None:
        return nominal, _quadrature(first, second)
    uncertainty = first if first is not None else second
    assert uncertainty is not None  # noqa: S101 -- one operand is always uncertain
    return nominal, uncertainty
