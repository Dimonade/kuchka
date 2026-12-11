"""`magnitude` is gone, and the error says what reads the number now.

The property read the value in the canonical unit of a type, which was not the unit a
value displays in, and `value_in(unit)` names the unit it reads in.
"""

from __future__ import annotations

import pytest

from kuchka import Angle
from kuchka import LogarithmicRatio
from kuchka import PowerLevel
from kuchka import Temperature
from kuchka import Voltage
from kuchka.quantities import ScalarQuantity
from tests.support.kinds import sample_of

OF_EVERY_SHAPE = (Voltage, Temperature, Angle, LogarithmicRatio, PowerLevel)


@pytest.mark.parametrize("cls", OF_EVERY_SHAPE, ids=lambda cls: cls.__name__)
def test_a_quantity_of_any_shape_has_no_magnitude(cls: type) -> None:
    assert not hasattr(sample_of(cls), "magnitude")
    assert not hasattr(cls, "magnitude")


@pytest.mark.parametrize("cls", OF_EVERY_SHAPE, ids=lambda cls: cls.__name__)
def test_the_error_names_what_reads_the_number(cls: type) -> None:
    with pytest.raises(AttributeError) as caught:
        _ = sample_of(cls).magnitude  # type: ignore[attr-defined]
    message = str(caught.value)
    assert f"{cls.__name__} has no `magnitude`" in message
    assert f"value_in({cls.__name__}.canonical_unit)" in message


def test_another_missing_attribute_is_refused_as_python_does() -> None:
    with pytest.raises(
        AttributeError, match="'Voltage' object has no attribute 'size'"
    ):
        _ = sample_of(Voltage).size  # type: ignore[attr-defined]


def test_the_hint_is_a_descriptor_so_that_no_attribute_pays_for_it() -> None:
    assert "magnitude" in vars(ScalarQuantity)
    assert "__getattr__" not in vars(ScalarQuantity)

