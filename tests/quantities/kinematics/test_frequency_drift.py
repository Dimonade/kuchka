"""FrequencyDrift and the relationships it forms."""

from __future__ import annotations

import pytest

from kuchka import Acceleration
from kuchka import Frequency
from kuchka import FrequencyDrift
from kuchka import FrequencySquared
from kuchka import Time
from kuchka.errors import IncompatibleDimensionError
from kuchka.units import length
from kuchka.units import temporal
from kuchka.units.kinematics import angular_acceleration as angular
from kuchka.units.kinematics import frequency_drift as drift


def test_a_frequency_over_a_time_is_a_drift() -> None:
    result = temporal.Hertz(50) / temporal.Second(10)
    assert type(result) is FrequencyDrift
    assert result == drift.HertzPerSecond(5)


def test_a_drift_gives_back_frequency_and_time() -> None:
    rate = drift.HertzPerSecond(5)
    swept = rate * temporal.Second(2)
    assert type(swept) is Frequency
    assert swept == temporal.Hertz(10)
    assert temporal.Second(2) * rate == swept
    needed = temporal.Hertz(10) / rate
    assert type(needed) is Time
    assert needed == temporal.Second(2)


def test_a_drift_times_a_wavelength_is_an_acceleration() -> None:
    result = drift.HertzPerSecond(2) * length.Metre(0.5)
    assert type(result) is Acceleration
    assert result.value_in(Acceleration.canonical_unit) == 1


def test_datasheet_units_are_exact() -> None:
    slope = drift.MegahertzPerMicrosecond(30)
    assert slope == drift.HertzPerSecond(30 * 10**12)
    assert drift.MegahertzPerHour(3600) == drift.MegahertzPerSecond(1)


def test_one_hertz_per_second_is_one_turn_per_second_squared() -> None:
    one = drift.HertzPerSecond(1)
    turned = one.to_angular_acceleration()
    assert turned == angular.TurnPerSecondSquared(1)
    assert turned.to_frequency_drift() == one


def test_a_squared_frequency_is_not_a_drift() -> None:
    square = temporal.Hertz(3) * temporal.Hertz(4)
    assert type(square) is FrequencySquared
    assert square.to_frequency_drift() == drift.HertzPerSecond(12)
    assert drift.HertzPerSecond(12).to_frequency_squared() == square
    with pytest.raises(IncompatibleDimensionError):
        _ = square + drift.HertzPerSecond(1)  # type: ignore[operator]  # ty: ignore[unsupported-operator]
