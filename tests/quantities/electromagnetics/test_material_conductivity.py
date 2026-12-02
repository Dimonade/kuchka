"""Electrical conductivity and electrical resistivity."""

from __future__ import annotations

from fractions import Fraction

import pytest

from kuchka import Conductance
from kuchka import CurrentDensity
from kuchka import ElectricalConductivity
from kuchka import ElectricalResistivity
from kuchka import ElectricFieldStrength
from kuchka import IncompatibleDimensionError
from kuchka import Resistance
from kuchka import ThermalConductivity
from kuchka import UnknownUnitError
from kuchka import UnrepresentableDimensionError
from kuchka import parse
from kuchka.internal import symbols
from kuchka.units import length
from kuchka.units.electromagnetics import conductance
from kuchka.units.electromagnetics import current_density as cd
from kuchka.units.electromagnetics import electric_field_strength as efs
from kuchka.units.electromagnetics import electrical_conductivity as ec
from kuchka.units.electromagnetics import electrical_resistivity as er
from kuchka.units.electromagnetics import resistance
from kuchka.units.geometry import area
from kuchka.units.thermodynamics import thermal_conductivity as tc

FIELD = efs.VoltPerMetre(2)
DENSITY = cd.AmperePerSquareMetre(6)


def test_a_current_density_over_a_field_is_a_conductivity() -> None:
    conductivity = DENSITY / FIELD
    assert type(conductivity) is ElectricalConductivity
    assert conductivity == ec.SiemensPerMetre(3)


@pytest.mark.parametrize(
    ("build", "expected_type", "expected"),
    [
        (
            lambda: FIELD / DENSITY,
            ElectricalResistivity,
            er.OhmMetre(Fraction(1, 3)),
        ),
        (lambda: ec.SiemensPerMetre(3) * FIELD, CurrentDensity, DENSITY),
        (lambda: FIELD * ec.SiemensPerMetre(3), CurrentDensity, DENSITY),
        (lambda: DENSITY / ec.SiemensPerMetre(3), ElectricFieldStrength, FIELD),
        (lambda: er.OhmMetre(3) * DENSITY, ElectricFieldStrength, efs.VoltPerMetre(18)),
        (lambda: DENSITY * er.OhmMetre(3), ElectricFieldStrength, efs.VoltPerMetre(18)),
        (lambda: efs.VoltPerMetre(18) / er.OhmMetre(3), CurrentDensity, DENSITY),
        (
            lambda: conductance.Siemens(6) / length.Metre(2),
            ElectricalConductivity,
            ec.SiemensPerMetre(3),
        ),
        (
            lambda: ec.SiemensPerMetre(3) * length.Metre(2),
            Conductance,
            conductance.Siemens(6),
        ),
        (
            lambda: length.Metre(2) * ec.SiemensPerMetre(3),
            Conductance,
            conductance.Siemens(6),
        ),
        (
            lambda: resistance.Ohm(6) * length.Metre(2),
            ElectricalResistivity,
            er.OhmMetre(12),
        ),
        (lambda: er.OhmMetre(12) / length.Metre(2), Resistance, resistance.Ohm(6)),
    ],
    ids=[
        "E/J",
        "sigma*E",
        "E*sigma",
        "J/sigma",
        "rho*J",
        "J*rho",
        "E/rho",
        "G/L",
        "sigma*L",
        "L*sigma",
        "R*L",
        "rho/L",
    ],
)
def test_a_conductivity_or_a_resistivity_in_a_product_or_a_quotient(
    build, expected_type, expected
) -> None:
    result = build()
    assert type(result) is expected_type
    assert result == expected


def test_a_conductivity_and_a_resistivity_are_exact_reciprocals() -> None:
    resistivity = 1 / ec.SiemensPerMetre(3)
    assert type(resistivity) is ElectricalResistivity
    assert resistivity * ec.SiemensPerMetre(3) == 1
    conductivity = 1 / er.OhmMetre(4)
    assert type(conductivity) is ElectricalConductivity
    assert conductivity == ec.SiemensPerMetre(Fraction(1, 4))


@pytest.mark.parametrize(
    "build",
    [
        lambda: er.OhmMetre(3) * length.Metre(2),
        lambda: ec.SiemensPerMetre(3) * area.SquareMetre(2),
    ],
    ids=["rho*L", "sigma*A"],
)
def test_a_product_with_no_type_is_refused(build) -> None:
    with pytest.raises(UnrepresentableDimensionError):
        build()


@pytest.mark.parametrize(
    ("unit", "siemens_per_metre"),
    [
        (ec.SiemensPerCentimetre, 100),
        (ec.MetrePerOhmSquareMillimetre, 10**6),
        (ec.MillisiemensPerCentimetre, Fraction(1, 10)),
        (ec.MicrosiemensPerCentimetre, Fraction(1, 10**4)),
    ],
    ids=["S/cm", "m/(ohm.mm2)", "mS/cm", "uS/cm"],
)
def test_the_conductivity_units_have_exact_scales(unit, siemens_per_metre) -> None:
    assert unit(1) == ec.SiemensPerMetre(siemens_per_metre)


@pytest.mark.parametrize(
    ("unit", "ohm_metres"),
    [
        (er.OhmCentimetre, Fraction(1, 100)),
        (er.OhmSquareMillimetrePerMetre, Fraction(1, 10**6)),
        (er.MicroohmCentimetre, Fraction(1, 10**8)),
        (er.MilliohmCentimetre, Fraction(1, 10**5)),
        (er.KiloohmCentimetre, 10),
        (er.MegaohmCentimetre, 10**4),
    ],
    ids=["ohm.cm", "ohm.mm2/m", "uohm.cm", "mohm.cm", "kohm.cm", "Mohm.cm"],
)
def test_the_resistivity_units_have_exact_scales(unit, ohm_metres) -> None:
    assert unit(1) == er.OhmMetre(ohm_metres)


def test_the_tables_list_the_units_by_symbol() -> None:
    micro, omega, dot = symbols.MICRO, symbols.OMEGA, symbols.MIDDLE_DOT
    two = symbols.SUPERSCRIPT_TWO
    assert set(ec.ELECTRICAL_CONDUCTIVITY_UNITS) == {
        "S/m",
        "S/cm",
        f"m/({omega}{dot}mm{two})",
        "mS/cm",
        f"{micro}S/cm",
    }
    assert set(er.ELECTRICAL_RESISTIVITY_UNITS) == {
        f"{omega}{dot}m",
        f"{omega}{dot}cm",
        f"{omega}{dot}mm{two}/m",
        f"{micro}{omega}{dot}cm",
        f"m{omega}{dot}cm",
        f"k{omega}{dot}cm",
        f"M{omega}{dot}cm",
    }


def test_a_percentage_of_the_copper_standard_is_no_unit() -> None:
    with pytest.raises(UnknownUnitError):
        parse("101 %IACS", ElectricalConductivity)


def test_electrical_and_thermal_conductivity_share_no_type_unit_or_spelling() -> None:
    assert ElectricalConductivity is not ThermalConductivity
    assert ElectricalConductivity.dimension != ThermalConductivity.dimension
    assert not set(ec.ELECTRICAL_CONDUCTIVITY_UNITS) & set(
        tc.THERMAL_CONDUCTIVITY_UNITS
    )
    with pytest.raises(IncompatibleDimensionError):
        ec.SiemensPerMetre(1) + tc.WattPerMetreKelvin(1)
