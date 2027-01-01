"""What `plus_minus` gives for a container of quantities."""

from __future__ import annotations

from typing import Any

from kuchka.errors import InvalidMeasurementError
from kuchka.uncertainty._vectors import UncertainVector2
from kuchka.uncertainty._vectors import UncertainVector3
from kuchka.vectors import Vector2
from kuchka.vectors import Vector3


def with_uncertainty(nominal: object, uncertainty: Any) -> Any:  # noqa: ANN401
    """Return the container of `nominal` with the standard `uncertainty`."""
    if isinstance(nominal, Vector2):
        return UncertainVector2(nominal, uncertainty)
    if isinstance(nominal, Vector3):
        return UncertainVector3(nominal, uncertainty)
    if type(nominal).__name__ == "QuantityArray":
        msg = (
            "samples take their uncertainty as an array: import UncertainArray "
            "from kuchka.numpy.uncertain_array and call "
            "`UncertainArray(samples, uncertainty)`."
        )
        raise InvalidMeasurementError(msg)
    msg = (
        f"a {type(nominal).__name__} takes no uncertainty: give one reading at a time, "
        "such as a sample, or the values of a trace as an array."
    )
    raise InvalidMeasurementError(msg)
