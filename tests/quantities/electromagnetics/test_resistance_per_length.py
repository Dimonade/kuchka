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
from kuchka import Watt
from kuchka.internal import symbols
from kuchka.units import current
from kuchka.units import length
from kuchka.units.electromagnetics import electric_field_strength as efs
from kuchka.units.electromagnetics import electrical_resistivity as er
from kuchka.units.electromagnetics import resistance
from kuchka.units.electromagnetics import resistance_per_length as rpl
from kuchka.units.electromagnetics import voltage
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
        (rpl.OhmPerKft, Fraction(5, 1524)),
        (rpl.MilliohmPerMetre, Fraction(1, 1000)),
        (rpl.MicroohmPerMetre, Fraction(1, 10**6)),
        (rpl.KiloohmPerMetre, 1000),
    ],
    ids=["ohm/km", "ohm/kft", "mohm/m", "uohm/m", "kohm/m"],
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
        f"{omega}/kft",
        f"{micro}{omega}/m",
        f"m{omega}/m",
        f"k{omega}/m",
    }


def test_an_awg_wire_table_value_calculates_a_circuit_drop_and_loss() -> None:
    wire = rpl.OhmPerKft(Decimal("1.59"))
    circuit_resistance = wire * length.Foot(100)
    assert circuit_resistance == resistance.Ohm(Decimal("0.159"))

    voltage_drop = circuit_resistance * current.Ampere(10)
    assert voltage_drop == voltage.Volt(Decimal("1.59"))
    assert voltage_drop * current.Ampere(10) == Watt(Decimal("15.9"))


def test_the_kft_names_are_aliases_of_the_thousand_feet_unit() -> None:
    assert rpl.OHM_PER_KFT is rpl.OHM_PER_THOUSAND_FEET
    assert rpl.OhmPerKft is rpl.OhmPerThousandFeet


def test_the_awg_unit_accepts_wire_table_spellings() -> None:
    table = rpl.RESISTANCE_PER_LENGTH_UNITS
    assert table["Ω/kft"] is rpl.OhmPerKft
    assert table["Ω/1000ft"] is rpl.OhmPerKft
    assert table["ohm/1000 ft"] is rpl.OhmPerKft
    assert table["ohm/kft"] is rpl.OhmPerKft
    assert table["ohm per thousand feet"] is rpl.OhmPerKft
