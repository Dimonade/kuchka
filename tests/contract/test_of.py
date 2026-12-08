"""`Cls.of(value, unit)` builds a measurement of a number in a unit held as data.

It is the inverse of `value_in`, it agrees with the unit constructor of the same unit
for every unit of every quantity type, and it refuses what is not a unit of the type.
The raw constructor, which takes the canonical magnitude, is what it keeps a caller
from.
"""

from __future__ import annotations

from fractions import Fraction

import pytest
from hypothesis import given
from hypothesis import strategies as st

from kuchka import Celsius
from kuchka import Current
from kuchka import Temperature
from kuchka import Voltage
from kuchka.errors import InvalidMeasurementError
from kuchka.units import CELSIUS
from kuchka.units import FAHRENHEIT
from kuchka.units import KELVIN
from kuchka.units import MILLIVOLT
from kuchka.units import SECOND
from kuchka.units import VOLT
from tests.support.kinds import QUANTITY_TYPES
from tests.support.kinds import TYPE_IDS

VALUES = (0, 1, 5, -7, Fraction(1, 3), Fraction(-22, 7), 0.5)


def _units_of(cls: type) -> list[object]:
    return list(cls._unit_table.units)  # type: ignore[attr-defined]


@pytest.mark.parametrize("cls", QUANTITY_TYPES, ids=TYPE_IDS)
def test_of_agrees_with_the_unit_constructor_of_every_unit(cls: type) -> None:
    table = vars(cls).get("_unit_table")
    units = (
        [unit for unit in table.units if isinstance(unit, cls._unit_type)]
        if table
        else []
    )  # type: ignore[attr-defined]
    if not units:
        pytest.skip(f"{cls.__name__} reads no text in a unit of its own")
    for unit in units:
        constructor = table.resolve(unit.symbol)[1]
        for value in VALUES:
            try:
                expected = constructor(value)
            except InvalidMeasurementError:  # a value outside the domain of the type
                with pytest.raises(InvalidMeasurementError):
                    cls.of(value, unit)  # type: ignore[attr-defined]
                continue
            built = cls.of(value, unit)  # type: ignore[attr-defined]
            assert built == expected
            assert built.unit is unit


@pytest.mark.parametrize("cls", QUANTITY_TYPES, ids=TYPE_IDS)
def test_of_is_the_inverse_of_value_in(cls: type) -> None:
    for unit in cls._applicable_units:  # type: ignore[attr-defined]
        for value in (Fraction(1), Fraction(5, 3), Fraction(0)):
            built = cls.of(value, unit)  # type: ignore[attr-defined]
            assert built.value_in(unit) == value
            assert built.unit is unit


@given(st.fractions(min_value=0, max_value=10_000))
def test_of_round_trips_any_value_in_a_scale_with_an_offset(value: Fraction) -> None:
    for unit in (CELSIUS, FAHRENHEIT, KELVIN):
        assert Temperature.of(value, unit).value_in(unit) == value


def test_the_raw_constructor_is_what_of_keeps_a_caller_from() -> None:
    assert Voltage(Fraction(5), MILLIVOLT) == Voltage.of(5000, MILLIVOLT)
    assert Voltage(Fraction(5), MILLIVOLT) != Voltage.of(5, MILLIVOLT)
    assert Voltage.of(5, MILLIVOLT) == Voltage.of(Fraction(5, 1000), VOLT)


def test_of_builds_in_the_unit_it_was_given() -> None:
    built = Voltage.of(5, MILLIVOLT)
    assert built.unit is MILLIVOLT
    assert str(built) == "5 mV"
    assert Temperature.of(25, CELSIUS) == Celsius(25)


def test_of_takes_the_numbers_a_unit_constructor_takes() -> None:
    assert Voltage.of(0.1, VOLT) == Voltage.of(Fraction(1, 10), VOLT)


@pytest.mark.parametrize("value", [True, "5", None, float("nan"), float("inf")])
def test_of_refuses_what_is_no_number(value: object) -> None:
    with pytest.raises(InvalidMeasurementError):
        Voltage.of(value, VOLT)  # type: ignore[arg-type]  # ty: ignore[invalid-argument-type]


@pytest.mark.parametrize("unit", [SECOND, "mV", None, 5])
def test_of_refuses_what_is_no_unit_of_the_type(unit: object) -> None:
    with pytest.raises((InvalidMeasurementError, TypeError, AttributeError)):
        Voltage.of(5, unit)  # type: ignore[arg-type]  # ty: ignore[invalid-argument-type]


def test_of_names_the_unit_kind_it_needs() -> None:
    with pytest.raises(InvalidMeasurementError, match="UnitDef"):
        Voltage.of(5, "mV")  # type: ignore[arg-type]  # ty: ignore[invalid-argument-type]
    with pytest.raises(InvalidMeasurementError, match="AffineUnitDef"):
        Temperature.of(5, VOLT)  # type: ignore[arg-type]  # ty: ignore[invalid-argument-type]


def test_a_unit_of_another_quantity_is_refused_and_names_the_type() -> None:
    with pytest.raises(InvalidMeasurementError, match="Voltage"):
        Voltage.of(5, SECOND)
    with pytest.raises(InvalidMeasurementError, match="Current"):
        Current.of(5, VOLT)
