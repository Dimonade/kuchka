"""Resistance per length."""

from __future__ import annotations

from decimal import Decimal
from fractions import Fraction

import pytest

from kuchka import ElectricalResistivity
from kuchka import ElectricFieldStrength
from kuchka import Resistance
from kuchka import ResistancePerLength
from kuchka import UnrepresentableDimensionError
from kuchka.internal import symbols
from kuchka.units import current
from kuchka.units import length
from kuchka.units.electromagnetics import electric_field_strength as efs
from kuchka.units.electromagnetics import electrical_resistivity as er
from kuchka.units.electromagnetics import resistance
from kuchka.units.electromagnetics import resistance_per_length as rpl
from kuchka.units.geometry import area


@pytest.mark.parametrize(
    ("build", "expected_type", "expected"),
    [
        (
            lambda: er.OhmMetre(12) / area.SquareMetre(3),
            ResistancePerLength,
            rpl.OhmPerMetre(4),
        ),
        (
            lambda: rpl.OhmPerMetre(4) * length.Metre(3),
            Resistance,
            resistance.Ohm(12),
        ),
        (
            lambda: length.Metre(3) * rpl.OhmPerMetre(4),
            Resistance,
            resistance.Ohm(12),
        ),
        (
            lambda: resistance.Ohm(12) / length.Metre(3),
            ResistancePerLength,
            rpl.OhmPerMetre(4),
        ),
        (
            lambda: resistance.Ohm(12) / rpl.OhmPerMetre(4),
            type(length.Metre(1)),
            length.Metre(3),
        ),
        (
            lambda: rpl.OhmPerMetre(4) * area.SquareMetre(3),
            ElectricalResistivity,
            er.OhmMetre(12),
        ),
        (
            lambda: rpl.OhmPerMetre(4) * current.Ampere(3),
            ElectricFieldStrength,
            efs.VoltPerMetre(12),
        ),
    ],
    ids=["rho/A", "R'*L", "L*R'", "R/L", "R/R'", "R'*A", "R'*I"],
)
def test_a_resistance_per_length_in_a_product_or_a_quotient(
    build, expected_type, expected
) -> None:
    result = build()
    assert type(result) is expected_type
    assert result == expected


def test_the_resistance_of_a_conductor_is_the_resistivity_over_area_times_length() -> (
    None
):
    copper = er.MicroohmCentimetre(Decimal("1.68"))
    cable = copper / area.SquareMillimetre(Decimal("2.5")) * length.Metre(50)
    assert cable == resistance.Ohm(Decimal("0.336"))


def test_a_resistivity_times_a_length_has_no_type() -> None:
    with pytest.raises(UnrepresentableDimensionError):
        er.OhmMetre(3) * length.Metre(2)


@pytest.mark.parametrize(
    ("unit", "ohms_per_metre"),
    [
        (rpl.OhmPerKilometre, Fraction(1, 1000)),
        (rpl.MilliohmPerMetre, Fraction(1, 1000)),
        (rpl.MicroohmPerMetre, Fraction(1, 10**6)),
        (rpl.KiloohmPerMetre, 1000),
    ],
    ids=["ohm/km", "mohm/m", "uohm/m", "kohm/m"],
)
def test_the_resistance_per_length_units_have_exact_scales(
    unit, ohms_per_metre
) -> None:
    assert unit(1) == rpl.OhmPerMetre(ohms_per_metre)


def test_the_table_lists_the_units_by_symbol() -> None:
    omega, micro = symbols.OMEGA, symbols.MICRO
    assert set(rpl.RESISTANCE_PER_LENGTH_UNITS) == {
        f"{omega}/m",
        f"{omega}/km",
        f"{micro}{omega}/m",
        f"m{omega}/m",
        f"k{omega}/m",
    }
