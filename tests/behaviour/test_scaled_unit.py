"""The unit a quantity is shown in once a dimensionless value has scaled it."""

from __future__ import annotations

import operator

import pytest

from kuchka import Millivolt
from kuchka import Percent
from kuchka import Ratio
from kuchka import Vector2
from kuchka.units import MILLIVOLT


@pytest.mark.parametrize("share", [Percent(50), Ratio(0.5)])
def test_a_scaled_quantity_keeps_its_unit_from_either_side(share):
    for result in (Millivolt(500) * share, share * Millivolt(500)):
        assert result.unit == MILLIVOLT
        assert result == Millivolt(250)
    assert (Millivolt(500) / share).unit == MILLIVOLT


@pytest.mark.parametrize("operation", [operator.mul, operator.truediv])
def test_a_scaled_vector_keeps_its_unit(operation):
    vector = Vector2(Millivolt(1), Millivolt(2))
    assert operation(vector, Percent(50)).unit == MILLIVOLT
