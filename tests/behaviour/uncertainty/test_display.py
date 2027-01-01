"""Display, GUM rounding, `format_parts`, and unit conversion on `Uncertain`."""

from __future__ import annotations

import decimal
from decimal import MAX_PREC
from decimal import Context
from decimal import Decimal
from decimal import localcontext
from fractions import Fraction

import pytest

from kuchka import Ampere
from kuchka import ArcMinute
from kuchka import Bel
from kuchka import Byte
from kuchka import Celsius
from kuchka import Decibel
from kuchka import DecibelMilliwatt
from kuchka import Degree
from kuchka import DeltaCelsius
from kuchka import Fahrenheit
from kuchka import Hertz
from kuchka import InvalidConversionError
from kuchka import Kibibyte
from kuchka import Megahertz
from kuchka import Microampere
from kuchka import Milliampere
from kuchka import Millisecond
from kuchka import Millivolt
from kuchka import Minute
from kuchka import Second
from kuchka import Volt
from kuchka.uncertainty import Uncertain
from kuchka.uncertainty import plus_minus
from kuchka.uncertainty._descriptors import _UnitOf
from kuchka.units import AMPERE
from kuchka.units import ARCMINUTE
from kuchka.units import BEL
from kuchka.units import CELSIUS
from kuchka.units import DECIBEL_WATT
from kuchka.units import DELTA_CELSIUS
from kuchka.units import FAHRENHEIT
from kuchka.units import GIGAHERTZ
from kuchka.units import INSTANT_SECOND
from kuchka.units import KELVIN
from kuchka.units import KILOBYTE
from kuchka.units import MICROAMPERE
from kuchka.units import MILLIAMPERE
from kuchka.units import MILLIVOLT
from kuchka.units import VOLT


def test_default_display_shows_two_significant_digits_of_uncertainty() -> None:
    reading = plus_minus(Volt(5), Millivolt(10))
    power = plus_minus(Volt(5.00), Millivolt(10)) * plus_minus(
        Ampere(0.500), Milliampere(2)
    )

    assert repr(reading) == "5.000 ± 0.010 V"
    assert str(reading) == "5.000 ± 0.010 V"
    assert f"{reading}" == "5.000 ± 0.010 V"
    assert f"{reading:g}" == "5.000 ± 0.010 V"
    assert f"{reading:G}" == "5.000 ± 0.010 V"
    assert f"{power}" == "2.500 ± 0.011 W"
    assert reading.nominal.unit == VOLT
    assert reading.uncertainty.unit == MILLIVOLT


def test_g_chooses_the_significant_digits_of_the_uncertainty_and_stays_positional() -> (
    None
):
    power = plus_minus(Volt(5.00), Millivolt(10)) * plus_minus(
        Ampere(0.500), Milliampere(2)
    )
    tiny = plus_minus(Volt(Fraction(1, 10**8)), Volt(Fraction(12, 10**11)))
    huge = plus_minus(Volt(12_345_678), Volt(25_000))

    assert f"{power:.1g}" == "2.50 ± 0.01 W"
    assert f"{power:.2g}" == "2.500 ± 0.011 W"
    assert f"{power:.3g}" == "2.5000 ± 0.0112 W"
    assert f"{power:.4G}" == "2.50000 ± 0.01118 W"
    assert f"{tiny}" == "0.00000001000 ± 0.00000000012 V"
    assert f"{huge:.1g}" == "12350000 ± 30000 V"


def test_f_chooses_a_fixed_number_of_decimal_places_for_both() -> None:
    power = plus_minus(Volt(5.00), Millivolt(10)) * plus_minus(
        Ampere(0.500), Milliampere(2)
    )

    assert f"{power:.3f}" == "2.500 ± 0.011 W"
    assert f"{power:.2F}" == "2.50 ± 0.01 W"
    assert f"{power:.0f}" == "3 ± 0 W"


@pytest.mark.parametrize(
    ("uncertainty", "expected"),
    [
        (Fraction(996, 10000), "1.23 ± 0.10 V"),
        (Fraction(995, 10000), "1.23 ± 0.10 V"),
        (Fraction(995, 10000) - Fraction(1, 10**40), "1.234 ± 0.099 V"),
        (Fraction(996, 1000), "12.3 ± 1.0 V"),
        (Fraction(996, 100), "124 ± 10 V"),
    ],
)
def test_a_carry_in_the_uncertainty_shifts_the_rounding_place_of_both(
    uncertainty: Fraction, expected: str
) -> None:
    nominals = {
        Fraction(996, 1000): Fraction(1234, 100),
        Fraction(996, 100): Fraction(1236, 10),
    }
    nominal = nominals.get(uncertainty, Fraction(1234, 1000))

    assert repr(plus_minus(Volt(nominal), Volt(uncertainty))) == expected


def test_ties_round_away_from_zero_once_from_the_exact_fraction() -> None:
    below_half_ten = Fraction(5) - Fraction(1, 10**40)
    below_tie_unc = Fraction(125, 10000) - Fraction(1, 10**40)

    assert f"{plus_minus(Volt(Decimal('2.665')), Volt(Decimal('0.015'))):.2f}" == (
        "2.67 ± 0.02 V"
    )
    assert f"{plus_minus(Volt(Decimal('-2.665')), Volt(Decimal('0.015'))):.2f}" == (
        "-2.67 ± 0.02 V"
    )
    assert repr(plus_minus(Volt(1), Volt(Fraction(125, 10000)))) == "1.000 ± 0.013 V"
    assert repr(plus_minus(Volt(1), Volt(below_tie_unc))) == "1.000 ± 0.012 V"
    assert f"{plus_minus(Volt(Fraction(5)), Volt(25)):.1g}" == "10 ± 30 V"
    assert f"{plus_minus(Volt(-Fraction(5)), Volt(25)):.1g}" == "-10 ± 30 V"
    assert f"{plus_minus(Volt(below_half_ten), Volt(25)):.1g}" == "0 ± 30 V"
    assert f"{plus_minus(Volt(-below_half_ten), Volt(25)):.1g}" == "-0 ± 30 V"
    assert f"{plus_minus(Volt(-below_half_ten), Volt(25)):z.1g}" == "0 ± 30 V"


def test_zero_uncertainty_renders_the_nominal_in_full_beside_zero() -> None:
    whole = plus_minus(Volt(5), Volt(0))
    fractional = plus_minus(Volt(Decimal("5.25")), Volt(0))
    repeating = plus_minus(Volt(Fraction(1, 3)), Volt(0))

    assert repr(whole) == "5 ± 0 V"
    assert f"{whole:.1g}" == "5 ± 0 V"
    assert repr(fractional) == "5.25 ± 0 V"
    assert repr(repeating) == "0.3333333333333333333333333333 ± 0 V"
    assert f"{whole:.3f}" == "5.000 ± 0.000 V"
    assert f"{whole:.0f}" == "5 ± 0 V"


def test_signs_grouping_width_and_format_parts_agree_with_format() -> None:
    reading = plus_minus(Volt(1234.5), Volt(12.3))

    assert reading.format_parts() == ("1235 ± 12", "V")
    assert f"{reading:+,.1f}" == "+1,234.5 ± 12.3 V"
    assert f"{reading: _.1f}" == " 1_234.5 ± 12.3 V"
    assert reading.format_parts("16") == ("       1235 ± 12", "V")
    assert reading.format_parts("*<14") == ("1235 ± 12*****", "V")
    assert reading.format_parts("^13") == ("  1235 ± 12  ", "V")
    assert reading.format_parts("\n>11") == ("\n\n1235 ± 12", "V")
    for spec in ("", "16", "*<14", "^13", "+,.1f", " _.1f", ".2g"):
        assert " ".join(reading.format_parts(spec)) == format(reading, spec)


@pytest.mark.parametrize(
    "bad_spec",
    [
        "f",
        "F",
        ".3",
        ".0g",
        ".0G",
        ".2e",
        ".1%",
        "d",
        "010.2f",
        "=16.2f",
        "#g",
        "q",
        f".{MAX_PREC // 2 + 1}f",
    ],
)
def test_invalid_format_specifications_raise_value_error(bad_spec: str) -> None:
    reading = plus_minus(Volt(5), Millivolt(10))

    with pytest.raises(ValueError, match="format"):
        format(reading, bad_spec)
    with pytest.raises(ValueError, match="format"):
        reading.format_parts(bad_spec)


@pytest.mark.parametrize("not_str", [None, 3, 1.5, b".2f"])
def test_format_parts_requires_a_str_specification(not_str: object) -> None:
    reading = plus_minus(Volt(5), Millivolt(10))

    with pytest.raises(TypeError, match="must be str"):
        reading.format_parts(not_str)  # type: ignore[arg-type]  # ty: ignore[invalid-argument-type]


def test_rendering_ignores_hostile_decimal_contexts_and_leaves_flags_clean() -> None:
    reading = plus_minus(Volt(Fraction(1, 3)), Volt(Fraction(1, 300)))
    large = plus_minus(Volt(1234), Volt(25))
    expected_default = repr(reading)
    expected_large = f"{large:.1g}"

    hostile = Context(
        prec=1,
        rounding=decimal.ROUND_DOWN,
        Emax=10,
        Emin=-10,
        traps=[decimal.Inexact, decimal.Rounded],
    )
    with localcontext(hostile):
        assert repr(reading) == expected_default
        assert f"{reading:.4f}" == "0.3333 ± 0.0033 V"
        assert f"{large:.1g}" == expected_large

    with localcontext(Context()) as clean:
        repr(reading)
        f"{reading:.4f}"
        f"{large:.1g}"
        assert not any(clean.flags.values())


def test_points_levels_and_angles_display_the_uncertainty_in_the_nominal_unit() -> None:
    room = plus_minus(Celsius(20), DeltaCelsius(0.5))
    warmer = plus_minus(Celsius(32), DeltaCelsius(1.2))
    stamp = plus_minus(Second(5).to_instant(), Millisecond(2))
    tx = plus_minus(DecibelMilliwatt(-10), Bel(0.05))
    rx = plus_minus(DecibelMilliwatt(-28), Decibel(0.5))
    heading = plus_minus(Degree(90), ArcMinute(30))

    assert repr(room) == "20.00 ± 0.50 °C"
    assert f"{room:.1g}" == "20.0 ± 0.5 °C"
    assert repr(room.to(FAHRENHEIT)) == "68.00 ± 0.90 °F"
    assert repr(room.to(KELVIN)) == "293.15 ± 0.50 K"
    assert repr(warmer - room) == "12.0 ± 1.3 ΔK"
    assert repr((warmer - room).to(DELTA_CELSIUS)) == "12.0 ± 1.3 Δ°C"
    assert stamp.unit == INSTANT_SECOND
    assert repr(stamp) == f"5.0000 ± 0.0020 {INSTANT_SECOND.symbol}"
    assert repr(tx) == "-10.00 ± 0.50 dBm"
    assert repr(tx.to(DECIBEL_WATT)) == "-40.00 ± 0.50 dBW"
    assert repr(tx - rx) == "18.00 ± 0.71 dB"
    assert repr(heading) == "90.00 ± 0.50 °"
    assert repr(heading.to(ARCMINUTE)) == "5400 ± 30 \u2032"


def test_unit_and_to_convert_the_display_unit_without_changing_the_value() -> None:
    reading = plus_minus(Volt(5), Millivolt(10))
    in_mv = reading.to(MILLIVOLT)
    room = plus_minus(Celsius(20), DeltaCelsius(0.5))
    in_f = room.to(FAHRENHEIT)
    ratio = plus_minus(Decibel(10), Decibel(0.5))

    assert isinstance(Uncertain.unit, _UnitOf)
    assert reading.unit == VOLT
    assert in_mv == reading
    assert in_mv.unit == MILLIVOLT
    assert in_mv.nominal.unit == MILLIVOLT
    assert in_mv.uncertainty.unit == MILLIVOLT
    assert repr(in_mv) == "5000 ± 10 mV"
    assert in_mv.to(MILLIVOLT) is in_mv
    assert Uncertain.to(reading, MILLIVOLT) == in_mv

    assert in_f == room
    assert in_f.unit == FAHRENHEIT
    assert in_f.uncertainty == DeltaCelsius(0.5)
    assert in_f.to(FAHRENHEIT) is in_f

    assert repr(ratio.to(BEL)) == "1.000 ± 0.050 B"

    with pytest.raises(InvalidConversionError):
        reading.to(AMPERE)
    with pytest.raises(InvalidConversionError):
        reading.to(CELSIUS)  # type: ignore[arg-type]  # ty: ignore[invalid-argument-type]
    with pytest.raises(InvalidConversionError):
        room.to(MILLIVOLT)  # type: ignore[arg-type]  # ty: ignore[invalid-argument-type]
    with pytest.raises(AttributeError, match="immutable"):
        reading.unit = MILLIVOLT  # type: ignore[assignment]  # ty: ignore[invalid-assignment]
    with pytest.raises(AttributeError, match="immutable"):
        object.__setattr__(reading, "unit", MILLIVOLT)
    with pytest.raises(AttributeError, match="immutable"):
        reading.to = None  # type: ignore[assignment]  # ty: ignore[invalid-assignment]
    with pytest.raises(AttributeError, match="immutable"):
        object.__setattr__(reading, "to", None)


def test_auto_scale_chooses_a_ladder_unit_from_nominal_or_uncertainty() -> None:
    small = plus_minus(Ampere(Decimal("0.000045")), Microampere(Decimal("0.5")))
    fast = plus_minus(Hertz(2_400_000_000), Megahertz(10))
    zero_current = plus_minus(Ampere(0), Microampere(2))
    zero_data_cross_ladder = plus_minus(Byte(0), Kibibyte(2))
    exact_zero = plus_minus(Milliampere(0), Ampere(0))
    room = plus_minus(Celsius(20), DeltaCelsius(0.5))
    clock = plus_minus(Minute(120), Second(5))

    scaled_small = small.auto_scale()
    assert scaled_small == small
    assert scaled_small.unit == MICROAMPERE
    assert repr(scaled_small) == "45.00 ± 0.50 µA"
    assert scaled_small.auto_scale() is scaled_small

    assert fast.auto_scale().unit == GIGAHERTZ
    assert repr(fast.auto_scale()) == "2.400 ± 0.010 GHz"

    scaled_zero = zero_current.auto_scale()
    assert scaled_zero == zero_current
    assert scaled_zero.unit == MICROAMPERE
    assert repr(scaled_zero) == "0.0 ± 2.0 µA"
    assert scaled_zero.auto_scale() is scaled_zero

    assert zero_data_cross_ladder.auto_scale().unit == KILOBYTE
    assert repr(zero_data_cross_ladder.auto_scale()) == "0.0 ± 2.0 kB"
    assert f"{zero_data_cross_ladder.auto_scale():.3g}" == "0.00 ± 2.05 kB"

    scaled_exact_zero = exact_zero.auto_scale()
    assert scaled_exact_zero.unit == MILLIAMPERE
    assert scaled_exact_zero.uncertainty.unit == MILLIAMPERE
    assert repr(scaled_exact_zero) == "0 ± 0 mA"
    assert scaled_exact_zero.auto_scale() is scaled_exact_zero

    assert room.auto_scale() is room
    assert clock.auto_scale() is clock
    assert Fahrenheit(68) == Celsius(20)
