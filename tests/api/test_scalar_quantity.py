"""`ScalarQuantity` is the public type of any measurement; so is `canonical_unit`.

Code that handles a measurement without caring what it measures, such as a serializer
or a report, checks `isinstance(value, ScalarQuantity)` and reads the canonical unit of
the type; both stand for every shape, the five that exist and the ones to come.
"""

from __future__ import annotations

from fractions import Fraction

import pytest

import kuchka
from kuchka import Angle
from kuchka import LogarithmicRatio
from kuchka import PowerLevel
from kuchka import Temperature
from kuchka import Voltage
from kuchka import quantities
from kuchka.quantities import AffineQuantity
from kuchka.quantities import LinearQuantity
from kuchka.quantities import ModularQuantity
from kuchka.quantities import PureLogarithmicQuantity
from kuchka.quantities import ReferencedLogarithmicQuantity
from kuchka.quantities import ScalarQuantity
from kuchka.quantities import UnitDef
from tests.support.kinds import QUANTITY_TYPES
from tests.support.kinds import TYPE_IDS
from tests.support.kinds import sample_of

SHAPES = (
    LinearQuantity,
    AffineQuantity,
    ModularQuantity,
    PureLogarithmicQuantity,
    ReferencedLogarithmicQuantity,
)
OF_EVERY_SHAPE = (Voltage, Temperature, Angle, LogarithmicRatio, PowerLevel)
SAMPLE = 5
TWO_VOLTS = 2


def test_the_public_name_is_exported_with_the_shapes_and_not_at_the_top() -> None:
    assert quantities.ScalarQuantity is ScalarQuantity
    assert "ScalarQuantity" in quantities.base.__all__
    assert not hasattr(kuchka, "ScalarQuantity")


@pytest.mark.parametrize("shape", SHAPES, ids=lambda shape: shape.__name__)
def test_every_shape_is_a_scalar_quantity(shape: type) -> None:
    assert issubclass(shape, ScalarQuantity)


def test_a_type_of_every_shape_is_covered() -> None:
    covered = {
        shape for shape in SHAPES for cls in OF_EVERY_SHAPE if issubclass(cls, shape)
    }
    assert covered == set(SHAPES)


@pytest.mark.parametrize("cls", OF_EVERY_SHAPE, ids=lambda cls: cls.__name__)
def test_a_measurement_of_any_shape_is_a_scalar_quantity(cls: type) -> None:
    assert isinstance(sample_of(cls), ScalarQuantity)


@pytest.mark.parametrize("value", [5, 5.0, "5 V", Fraction(5), None, (5, "V")])
def test_what_is_not_a_measurement_is_not_a_scalar_quantity(value: object) -> None:
    assert not isinstance(value, ScalarQuantity)


@pytest.mark.parametrize("cls", QUANTITY_TYPES, ids=TYPE_IDS)
def test_every_concrete_type_has_a_public_canonical_unit(cls: type) -> None:
    unit = cls.canonical_unit
    assert unit.scale == 1
    assert sample_of(cls).value_in(unit) == SAMPLE


def test_the_canonical_unit_is_the_unit_the_stored_number_is_in() -> None:
    assert Voltage.canonical_unit.symbol == "V"
    assert Temperature.canonical_unit.symbol == "K"
    assert kuchka.Volt(2).value_in(Voltage.canonical_unit) == TWO_VOLTS
    assert kuchka.Millivolt(5).value_in(Voltage.canonical_unit) == Fraction(5, 1000)
    assert kuchka.Celsius(0).value_in(Temperature.canonical_unit) == Fraction(5463, 20)


def test_the_unit_definitions_are_exported_beside_the_base() -> None:
    assert isinstance(Voltage.canonical_unit, UnitDef)
