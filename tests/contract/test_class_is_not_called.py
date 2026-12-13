"""A quantity class is not called to build a measurement.

A call such as `Voltage(Fraction(5), MILLIVOLT)` would have to take the 5 as a magnitude
in the canonical unit and show it in millivolts, which reads `5000 mV` for what looks
like 5 mV, a thousand times out with no error.
So the class refuses every call, and a measurement is built from a number in a unit:
by a unit constructor, or by `of(value, unit)` for a unit that is held as a value.
"""

from __future__ import annotations

from fractions import Fraction

import pytest

from kuchka import Millivolt
from kuchka import Temperature
from kuchka import Voltage
from kuchka.units import CELSIUS
from kuchka.units import MILLIVOLT
from kuchka.units import VOLT
from tests.support.kinds import QUANTITY_TYPES
from tests.support.kinds import TYPE_IDS
from tests.support.kinds import sample_of


@pytest.mark.parametrize("cls", QUANTITY_TYPES, ids=TYPE_IDS)
def test_no_call_of_a_class_builds_a_measurement(cls: type) -> None:
    unit = sample_of(cls).unit
    for arguments in (
        (Fraction(5), unit),
        (5, unit),
        (5.0, unit),
        (Fraction(5),),
        (unit,),
        (),
    ):
        with pytest.raises(TypeError, match="not built by calling the class"):
            cls(*arguments)  # type: ignore[call-arg]
    with pytest.raises(TypeError, match="not built by calling the class"):
        cls(magnitude=Fraction(5), display_unit=unit)  # type: ignore[call-arg]


@pytest.mark.parametrize("cls", QUANTITY_TYPES, ids=TYPE_IDS)
def test_the_refusal_names_the_type_and_what_to_use(cls: type) -> None:
    with pytest.raises(TypeError) as caught:
        cls(Fraction(5), sample_of(cls).unit)  # type: ignore[call-arg]
    message = str(caught.value)
    assert message.startswith(f"{cls.__name__} is not built by calling the class")
    assert "unit constructor" in message
    assert f"{cls.__name__}.of(value, unit)" in message


def test_the_case_the_refusal_is_for() -> None:
    with pytest.raises(TypeError, match="not built by calling the class"):
        Voltage(Fraction(5), MILLIVOLT)  # type: ignore[call-arg]
    assert Millivolt(5) == Voltage.of(5, MILLIVOLT)
    assert Millivolt(5).value_in(VOLT) == Fraction(5, 1000)


def test_a_subclass_is_refused_as_well() -> None:
    with pytest.raises(TypeError, match="not built by calling the class"):
        Temperature(Fraction(300), CELSIUS)  # type: ignore[call-arg]
