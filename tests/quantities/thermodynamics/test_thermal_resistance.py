"""Thermal resistance and conductance: their units and arithmetic."""

from __future__ import annotations

from fractions import Fraction

import pytest

from kuchka import Power
from kuchka import TemperatureDelta
from kuchka import ThermalConductance
from kuchka import ThermalResistance
from kuchka.errors import IncompatibleDimensionError
from kuchka.units import length
from kuchka.units import thermal
from kuchka.units.electromagnetics import resistance as electrical_resistance
from kuchka.units.mechanics import power
from kuchka.units.thermodynamics import thermal_conductance as tc
from kuchka.units.thermodynamics import thermal_conductivity as conductivity
from kuchka.units.thermodynamics import thermal_resistance as tr


def test_thermal_resistance_units_have_exact_scales() -> None:
    assert tr.CelsiusPerWatt(1) == tr.KelvinPerWatt(1)
    assert tr.KelvinPerMilliwatt(1) == tr.KelvinPerWatt(1000)


def test_thermal_conductance_units_have_exact_scales() -> None:
    assert tc.MilliwattPerKelvin(1) == tc.WattPerKelvin(Fraction(1, 1000))


def test_temperature_difference_per_power_is_thermal_resistance() -> None:
    resistance = thermal.DeltaKelvin(25) / power.Watt(10)

    assert type(resistance) is ThermalResistance
    assert resistance == tr.KelvinPerWatt(Fraction(5, 2))


def test_power_per_temperature_difference_is_thermal_conductance() -> None:
    conductance = power.Watt(10) / thermal.DeltaKelvin(5)

    assert type(conductance) is ThermalConductance
    assert conductance == tc.WattPerKelvin(2)


def test_a_thermal_resistance_times_power_is_temperature_difference() -> None:
    delta = tr.CelsiusPerWatt(Fraction(5, 2)) * power.Watt(10)

    assert type(delta) is TemperatureDelta
    assert delta == thermal.DeltaKelvin(25)


def test_a_thermal_conductance_times_temperature_difference_is_power() -> None:
    result = tc.WattPerKelvin(2) * thermal.DeltaKelvin(5)

    assert type(result) is Power
    assert result == power.Watt(10)


def test_thermal_conductivity_times_effective_geometry_is_thermal_conductance() -> None:
    # Area / path length is the effective geometry factor in this relation.
    effective_geometry = length.Metre(3)
    result = conductivity.WattPerMetreKelvin(2) * effective_geometry

    assert type(result) is ThermalConductance
    assert result == tc.WattPerKelvin(6)


def test_reciprocal_thermal_resistance_and_conductance_are_each_other() -> None:
    resistance = tr.KelvinPerWatt(4)
    conductance = tc.WattPerKelvin(Fraction(1, 4))

    assert 1 / resistance == conductance
    assert resistance**-1 == conductance
    assert 1 / conductance == resistance
    assert conductance**-1 == resistance


def test_thermal_resistances_add_in_series() -> None:
    total = tr.KelvinPerWatt(2) + tr.CelsiusPerWatt(3)

    assert type(total) is ThermalResistance
    assert total == tr.KelvinPerWatt(5)


def test_thermal_resistance_is_not_electrical_resistance() -> None:
    with pytest.raises(IncompatibleDimensionError):
        tr.KelvinPerWatt(1) + electrical_resistance.Ohm(1)
