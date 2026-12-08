"""A power level is a point on a logarithmic scale against a reference power."""

from __future__ import annotations

from decimal import Decimal
from fractions import Fraction

import pytest

from kuchka import IncompatibleDimensionError
from kuchka import InvalidConversionError
from kuchka import InvalidMeasurementError
from kuchka import LogarithmicRatio
from kuchka import MeasurementError
from kuchka import PowerLevel
from kuchka import UnknownUnitError
from kuchka import parse
from kuchka.units import logarithmic
from kuchka.units import mass
from kuchka.units.electromagnetics import ac_power
from kuchka.units.mechanics import power
from kuchka.units.mechanics import power_level
from kuchka.units.thermal import Celsius

EXACT_OFFSET = -30


def test_the_two_units_differ_by_an_exact_offset() -> None:
    assert power_level.DecibelWatt(-30) == power_level.DecibelMilliwatt(0)
    assert power_level.DecibelWatt(0) == power_level.DecibelMilliwatt(30)
    assert (
        power_level.DecibelMilliwatt(0).value_in(power_level.DECIBEL_WATT)
        == EXACT_OFFSET
    )


def test_a_level_displays_in_the_unit_it_was_made_in() -> None:
    assert repr(power_level.DecibelMilliwatt(-10)) == "-10 dBm"
    assert repr(power_level.DecibelWatt(37)) == "37 dBW"
    assert (
        repr(power_level.DecibelWatt(-30).to(power_level.DECIBEL_MILLIWATT)) == "0 dBm"
    )


def test_a_level_is_not_a_ratio() -> None:
    with pytest.raises(InvalidConversionError, match="level unit"):
        power_level.DecibelMilliwatt(0).to(logarithmic.DECIBEL)  # type: ignore[arg-type]
    with pytest.raises(InvalidConversionError, match="level unit"):
        power_level.DecibelMilliwatt(0).value_in(logarithmic.DECIBEL)  # type: ignore[arg-type]
    with pytest.raises(InvalidConversionError):
        logarithmic.Decibel(0).to(power_level.DECIBEL_WATT)  # type: ignore[arg-type]


def test_levels_order_by_their_power() -> None:
    assert power_level.DecibelMilliwatt(-10) < power_level.DecibelWatt(-9)
    assert power_level.DecibelMilliwatt(0) >= power_level.DecibelWatt(-30)


def test_shifting_by_gain_a_gain_shifts_a_level() -> None:
    shifted = power_level.DecibelMilliwatt(-10) + logarithmic.Decibel(20)
    assert shifted == power_level.DecibelMilliwatt(10)
    assert repr(shifted) == "10 dBm"


def test_shifting_by_gain_the_gain_may_come_first() -> None:
    assert logarithmic.Decibel(20) + power_level.DecibelMilliwatt(-10) == (
        power_level.DecibelMilliwatt(10)
    )


def test_shifting_by_gain_a_loss_is_subtracted() -> None:
    assert power_level.DecibelMilliwatt(10) - logarithmic.Decibel(3.5) == (
        power_level.DecibelMilliwatt(6.5)
    )


def test_shifting_by_gain_a_chain_of_stages_is_exact() -> None:
    chain = (
        power_level.DecibelMilliwatt(0.1)
        + logarithmic.Decibel(0.2)
        - logarithmic.Decibel(0.3)
    )
    assert chain == power_level.DecibelMilliwatt(0)


def test_shifting_by_gain_a_gain_cannot_be_taken_from_a_level_the_wrong_way_round() -> (
    None
):
    with pytest.raises(TypeError):
        logarithmic.Decibel(3) - power_level.DecibelMilliwatt(1)  # type: ignore[operator]


def test_difference_two_levels_differ_by_a_ratio() -> None:
    margin = power_level.DecibelMilliwatt(-72) - power_level.DecibelMilliwatt(-90)
    assert margin == logarithmic.Decibel(18)
    assert type(margin).__name__ == "LogarithmicRatio"


def test_difference_the_units_of_the_operands_do_not_matter() -> None:
    margin = power_level.DecibelWatt(-100) - power_level.DecibelMilliwatt(-90)
    assert margin == logarithmic.Decibel(20)


def test_refusals_two_levels_do_not_add() -> None:
    with pytest.raises(MeasurementError, match="two `PowerLevel` values") as caught:
        power_level.DecibelMilliwatt(-3) + power_level.DecibelMilliwatt(-3)  # type: ignore[operator]
    assert "to_power()" in str(caught.value)


def test_refusals_a_level_of_another_kind_does_not_combine() -> None:
    other = _OtherLevel._make(Fraction(0), power_level.DECIBEL_WATT)
    with pytest.raises(IncompatibleDimensionError):
        power_level.DecibelMilliwatt(0) + other  # type: ignore[operator]
    with pytest.raises(IncompatibleDimensionError):
        power_level.DecibelMilliwatt(0) - other


@pytest.mark.parametrize("number", [3, 2.5, Decimal(1), Fraction(1, 3)], ids=repr)
def test_refusals_a_plain_number_is_no_gain(number: object) -> None:
    with pytest.raises(InvalidMeasurementError, match=r"Decibel\("):
        power_level.DecibelMilliwatt(0) + number  # type: ignore[operator]
    with pytest.raises(InvalidMeasurementError, match=r"Decibel\("):
        number + power_level.DecibelMilliwatt(0)  # type: ignore[operator]
    with pytest.raises(InvalidMeasurementError, match=r"Decibel\("):
        power_level.DecibelMilliwatt(0) - number  # type: ignore[operator]


def test_refusals_sum_points_at_the_linear_quantity() -> None:
    levels = [power_level.DecibelMilliwatt(-3), power_level.DecibelMilliwatt(-3)]
    with pytest.raises(InvalidMeasurementError, match=r"to_power\(\)"):
        sum(levels)  # type: ignore[arg-type]


def test_refusals_a_level_is_not_scaled() -> None:
    with pytest.raises(TypeError):
        power_level.DecibelMilliwatt(3) * 2  # type: ignore[operator]
    with pytest.raises(TypeError):
        power_level.DecibelMilliwatt(3) / 2  # type: ignore[operator]
    with pytest.raises(TypeError):
        -power_level.DecibelMilliwatt(3)  # type: ignore[operator]


def test_refusals_a_level_has_no_truth_value() -> None:
    with pytest.raises(TypeError, match="truth value"):
        bool(power_level.DecibelMilliwatt(0))


def test_refusals_an_unrelated_object_is_not_a_gain() -> None:
    with pytest.raises(TypeError):
        power_level.DecibelMilliwatt(0) + Celsius(1)  # type: ignore[operator]


def test_tolerance_the_tolerance_is_a_ratio_and_is_inclusive() -> None:
    reading = power_level.DecibelMilliwatt(-10.5)
    target = power_level.DecibelMilliwatt(-10)
    assert reading.is_close(target, tolerance=logarithmic.Decibel(0.5))
    assert not reading.is_close(target, tolerance=logarithmic.Decibel(0.4))


def test_tolerance_the_tolerance_is_required_to_be_a_ratio() -> None:
    with pytest.raises(InvalidMeasurementError, match="LogarithmicRatio"):
        power_level.DecibelMilliwatt(0).is_close(
            power_level.DecibelMilliwatt(0),
            tolerance=power_level.DecibelMilliwatt(1),  # type: ignore[arg-type]
        )


def test_conversion_to_power_whole_decades_are_exact() -> None:
    assert power_level.DecibelMilliwatt(30).to_power() == power.Watt(1)
    assert power_level.DecibelMilliwatt(0).to_power() == power.Milliwatt(1)
    assert power_level.DecibelMilliwatt(-30).to_power() == power.Microwatt(1)
    assert power_level.DecibelWatt(30).to_power() == power.Kilowatt(1)


def test_conversion_to_power_the_power_reads_in_watts() -> None:
    assert repr(power_level.DecibelMilliwatt(30).to_power()) == "1 W"


def test_conversion_to_power_three_decibels_is_about_a_doubling() -> None:
    doubled = power_level.DecibelMilliwatt(3).to_power()
    assert doubled.is_close(power.Milliwatt(2), tolerance=power.Microwatt(10))


def test_conversion_to_power_a_level_beyond_the_range_of_decimal_is_refused() -> None:
    with pytest.raises(InvalidMeasurementError, match="outside the range"):
        power_level.DecibelWatt(10**30).to_power()


def test_conversion_to_power_the_round_trip_keeps_working_precision() -> None:
    level = power_level.DecibelMilliwatt(Fraction(-7, 3))
    back = PowerLevel.from_power(level.to_power())
    assert back.is_close(level, tolerance=logarithmic.Decibel(Decimal("1e-20")))


def test_conversion_from_power_a_power_has_a_level_in_decibel_watts() -> None:
    level = PowerLevel.from_power(power.Milliwatt(1))
    assert level == power_level.DecibelMilliwatt(0)
    assert repr(level) == "-30 dBW"


def test_conversion_from_power_whole_decades_are_exact() -> None:
    assert PowerLevel.from_power(power.Kilowatt(1)) == power_level.DecibelWatt(30)
    assert PowerLevel.from_power(power.Microwatt(1)) == (
        power_level.DecibelMilliwatt(-30)
    )


def test_conversion_from_power_a_doubling_is_about_three_decibels() -> None:
    gain = PowerLevel.from_power(power.Watt(2)) - PowerLevel.from_power(power.Watt(1))
    assert gain.is_close(logarithmic.Decibel(3), tolerance=logarithmic.Decibel(0.02))


@pytest.mark.parametrize("watts", [0, -1], ids=["zero", "negative"])
def test_conversion_from_power_a_power_of_zero_or_less_has_no_level(watts: int) -> None:
    with pytest.raises(InvalidMeasurementError, match="positive Power"):
        PowerLevel.from_power(power.Watt(watts))


def test_conversion_from_power_only_a_power_has_a_level() -> None:
    with pytest.raises(TypeError, match="PowerLevel is made from a Power"):
        PowerLevel.from_power(ac_power.VoltAmpere(1))  # type: ignore[arg-type]
    with pytest.raises(TypeError, match="PowerLevel is made from a Power"):
        PowerLevel.from_power(mass.Kilogram(1))  # type: ignore[arg-type]


@pytest.mark.parametrize(
    ("text", "expected"),
    [
        ("-10 dBm", power_level.DecibelMilliwatt(-10)),
        ("-10dBm", power_level.DecibelMilliwatt(-10)),
        ("3.5 dB(mW)", power_level.DecibelMilliwatt(3.5)),
        ("0 decibel-milliwatt", power_level.DecibelMilliwatt(0)),
        ("20 decibel milliwatts", power_level.DecibelMilliwatt(20)),
        ("37 dBW", power_level.DecibelWatt(37)),
        ("0 dB(W)", power_level.DecibelWatt(0)),
    ],
)
def test_a_level_parses_from_its_spellings(text: str, expected: PowerLevel) -> None:
    assert parse(text, PowerLevel) == expected


def test_spellings_a_ratio_unit_is_not_a_level_unit() -> None:
    with pytest.raises(UnknownUnitError):
        parse("3 dB", PowerLevel)


def test_spellings_a_level_unit_is_not_a_ratio_unit() -> None:
    with pytest.raises(UnknownUnitError):
        parse("3 dBm", LogarithmicRatio)


def test_the_unit_table_holds_both_units() -> None:
    assert set(power_level.POWER_LEVEL_UNITS) == {"dBW", "dBm"}


class _OtherLevel(PowerLevel):
    """A second level type, to exercise the guard against mixing kinds."""

    __slots__ = ()


def test_conversion_from_power_names_the_power_in_watts() -> None:
    with pytest.raises(InvalidMeasurementError, match=r"a Power of 0 W"):
        PowerLevel.from_power(power.Kilowatt(0))


def test_a_power_beyond_the_range_of_float_has_a_level() -> None:
    assert PowerLevel.from_power(power.Watt(10**400)) == power_level.DecibelWatt(4000)


def test_a_level_beyond_the_range_of_float_is_refused_as_a_measurement() -> None:
    with pytest.raises(InvalidMeasurementError, match="outside the range"):
        power_level.DecibelWatt(10**400).to_power()
