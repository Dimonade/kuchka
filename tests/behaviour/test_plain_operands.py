"""A plain number beside a quantity, from either side, and NumPy integers."""

from __future__ import annotations

import operator

import pytest

from kuchka import Celsius
from kuchka import Decibel
from kuchka import Degree
from kuchka import Percent
from kuchka import Volt
from kuchka import Voltage
from kuchka.errors import InvalidMeasurementError
from kuchka.units import VOLT
from tests.support.libraries import require_or_skip

SHAPES = [Volt(1), Celsius(1), Degree(1), Decibel(1), Percent(1)]


@pytest.mark.parametrize("quantity", SHAPES, ids=lambda q: type(q).__name__)
@pytest.mark.parametrize("operation", [operator.add, operator.sub])
def test_a_plain_number_is_refused_alike_from_both_sides(quantity, operation):
    for left, right in ((quantity, 2), (2, quantity)):
        with pytest.raises(InvalidMeasurementError):
            operation(left, right)


@pytest.mark.parametrize("name", ["int8", "int64", "uint16"])
def test_a_numpy_integer_is_an_integer(name):
    require_or_skip("numpy")
    import numpy as np  # after the check that it can be imported

    value = getattr(np, name)(3)
    assert Volt(value) == Volt(3)
    assert Voltage.of(value, VOLT) == Volt(3)


def test_a_numpy_bool_is_still_refused():
    require_or_skip("numpy")
    import numpy as np  # after the check that it can be imported

    with pytest.raises(InvalidMeasurementError):
        Volt(np.True_)
