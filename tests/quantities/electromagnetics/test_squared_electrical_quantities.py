"""ElectricFieldStrengthSquared and VoltageSquared: the squares of a field and voltage.

A product of three factors gives one value in every grouping: `0.5 * eps * E * E`,
`E * E * eps * 0.5`, and `eps * E ** 2 * 0.5` read the same energy density.
"""

from __future__ import annotations

from decimal import Decimal
from fractions import Fraction

import pytest

from kuchka import ElectricFieldStrengthSquared
from kuchka import Energy
from kuchka import EnergyDensity
from kuchka import HeatFlux
from kuchka import Power
from kuchka import Resistance
from kuchka import VoltageSquared
from kuchka.internal import symbols
from kuchka.units.electromagnetics import capacitance
from kuchka.units.electromagnetics import conductance
from kuchka.units.electromagnetics import electric_field_strength as efs
from kuchka.units.electromagnetics import electric_field_strength_squared as efs2
from kuchka.units.electromagnetics import permittivity
from kuchka.units.electromagnetics import resistance
from kuchka.units.electromagnetics import voltage
from kuchka.units.electromagnetics import voltage_squared as v2
from kuchka.units.geometry import area
from kuchka.units.kinematics import velocity
from kuchka.units.mechanics import energy
from kuchka.units.mechanics import energy_density
from kuchka.units.mechanics import power
from kuchka.units.thermodynamics import heat_flux

EPSILON = permittivity.PicofaradPerMetre(8.854)
FIELD = efs.MegavoltPerMetre(3)


def test_the_energy_density_of_a_field_is_the_same_in_every_grouping() -> None:
    expected = energy_density.JoulePerCubicMetre(Decimal("39.843"))
    first = 0.5 * EPSILON * FIELD * FIELD
    second = FIELD * FIELD * EPSILON * 0.5
    third = EPSILON * FIELD**2 * 0.5
    assert type(first) is type(second) is type(third) is EnergyDensity
    assert first == second == third == expected


def test_a_field_times_itself_is_a_field_strength_squared() -> None:
    square = FIELD * FIELD
    assert type(square) is ElectricFieldStrengthSquared
    assert square == FIELD**2 == efs2.SquareMegavoltPerSquareMetre(9)


@pytest.mark.parametrize(
    ("build", "expected_type"),
    [
        (lambda: EPSILON * FIELD**2, EnergyDensity),
        (lambda: FIELD**2 * EPSILON, EnergyDensity),
        (lambda: conductance.Siemens(2) * FIELD**2, HeatFlux),
        (lambda: FIELD**2 * area.SquareMetre(2), VoltageSquared),
        (
            lambda: voltage.Volt(3) ** 2 / area.SquareMetre(1),
            ElectricFieldStrengthSquared,
        ),
    ],
    ids=["eps*E2", "E2*eps", "G*E2", "E2*A", "V2/A"],
)
def test_the_products_of_a_field_strength_squared_have_a_type(
    build, expected_type
) -> None:
    assert type(build()) is expected_type


def test_the_irradiance_of_a_wave_follows_from_its_amplitude() -> None:
    admittance = EPSILON * velocity.MetrePerSecond(299_792_458)
    flux = 0.5 * admittance * efs.KilovoltPerMetre(1) ** 2
    expected = Decimal("8.854e-12") * 299_792_458 * 10**6 / 2
    assert type(flux) is HeatFlux
    assert flux == heat_flux.WattPerSquareMetre(expected)


def test_a_voltage_times_itself_is_a_voltage_squared() -> None:
    square = voltage.Volt(230) * voltage.Volt(230)
    assert type(square) is VoltageSquared
    assert square == voltage.Volt(230) ** 2 == v2.SquareVolt(52_900)


def test_the_power_in_a_resistance_is_the_same_in_every_grouping() -> None:
    mains = voltage.Volt(230)
    load = resistance.Ohm(Decimal("52.9"))
    first = mains * mains / load
    second = mains**2 / load
    third = mains * (mains / load)
    assert type(first) is type(second) is type(third) is Power
    assert first == second == third == power.Watt(1000)


def test_the_energy_of_a_capacitor_is_the_same_in_every_grouping() -> None:
    capacity = capacitance.Microfarad(100)
    charge_voltage = voltage.Volt(400)
    first = 0.5 * capacity * charge_voltage * charge_voltage
    second = charge_voltage * charge_voltage * capacity * 0.5
    third = capacity * charge_voltage**2 * 0.5
    assert type(first) is type(second) is type(third) is Energy
    assert first == second == third == energy.Joule(8)


@pytest.mark.parametrize(
    ("build", "expected_type"),
    [
        (lambda: v2.SquareVolt(9) * conductance.Siemens(2), Power),
        (lambda: v2.SquareVolt(9) / power.Watt(3), Resistance),
        (lambda: power.Watt(3) * resistance.Ohm(3), VoltageSquared),
    ],
    ids=["V2*G", "V2/P", "P*R"],
)
def test_the_products_of_a_voltage_squared_have_a_type(build, expected_type) -> None:
    assert type(build()) is expected_type


@pytest.mark.parametrize(
    ("unit", "volts_squared"),
    [
        (v2.SquareNanovolt, Fraction(1, 10**18)),
        (v2.SquareMicrovolt, Fraction(1, 10**12)),
        (v2.SquareMillivolt, Fraction(1, 10**6)),
        (v2.SquareKilovolt, 10**6),
        (v2.SquareMegavolt, 10**12),
    ],
    ids=["nV2", "uV2", "mV2", "kV2", "MV2"],
)
def test_the_voltage_squared_units_are_exact_squares(unit, volts_squared) -> None:
    assert unit(1) == v2.SquareVolt(volts_squared)


@pytest.mark.parametrize(
    ("unit", "base_squared"),
    [
        (efs2.SquareVoltPerSquareCentimetre, 10**4),
        (efs2.SquareVoltPerSquareMillimetre, 10**6),
        (efs2.SquareKilovoltPerSquareMetre, 10**6),
        (efs2.SquareKilovoltPerSquareCentimetre, 10**10),
        (efs2.SquareKilovoltPerSquareMillimetre, 10**12),
        (efs2.SquareMegavoltPerSquareMetre, 10**12),
        (efs2.SquareMillivoltPerSquareMetre, Fraction(1, 10**6)),
        (efs2.SquareMicrovoltPerSquareMetre, Fraction(1, 10**12)),
    ],
    ids=[
        "V2/cm2",
        "V2/mm2",
        "kV2/m2",
        "kV2/cm2",
        "kV2/mm2",
        "MV2/m2",
        "mV2/m2",
        "uV2/m2",
    ],
)
def test_the_field_squared_units_are_exact_squares(unit, base_squared) -> None:
    assert unit(1) == efs2.SquareVoltPerSquareMetre(base_squared)


def test_the_tables_list_the_units_by_symbol() -> None:
    micro, two = symbols.MICRO, symbols.SUPERSCRIPT_TWO
    assert set(v2.VOLTAGE_SQUARED_UNITS) == {
        f"{prefix}V{two}" for prefix in ("n", micro, "m", "", "k", "M")
    }
    assert set(efs2.ELECTRIC_FIELD_STRENGTH_SQUARED_UNITS) == {
        f"{prefix}V{two}/{length}{two}"
        for prefix, length in (
            (micro, "m"),
            ("m", "m"),
            ("", "m"),
            ("", "cm"),
            ("", "mm"),
            ("k", "m"),
            ("k", "cm"),
            ("k", "mm"),
            ("M", "m"),
        )
    }
