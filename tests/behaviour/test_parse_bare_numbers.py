"""`parse` refuses a number with no unit, and reads one in the bare unit when told to.

A bare `2.8` does not say whether it is volts, and a bare `40` does not say whether it
is forty percent or a ratio of forty, so a number with no unit is refused by default
for every quantity.
`UnitPresencePolicy.Optional` reads it for a quantity whose table names a bare unit,
which is the `Proportion`, in that unit, the ratio: a proportion is a pure number, so
`"0.25"` says everything `"0.25 1"` does, for a text that is known to be one.
"""

from __future__ import annotations

from fractions import Fraction

import pytest
from hypothesis import given
from hypothesis import strategies as st

from kuchka import ParseError
from kuchka import Proportion
from kuchka import UnitPresencePolicy
from kuchka import UnknownUnitError
from kuchka import Voltage
from kuchka import parse
from kuchka.dimensions import DIMENSIONLESS
from kuchka.units import proportion
from tests.support.kinds import QUANTITY_TYPES
from tests.support.kinds import UNIT_TABLES

OPTIONAL = UnitPresencePolicy.Optional


@pytest.mark.parametrize(
    ("text", "expected"),
    [
        ("0.25", Fraction(1, 4)),
        (".25", Fraction(1, 4)),
        ("1/4", Fraction(1, 4)),
        ("-0.5", Fraction(-1, 2)),
        ("\u22120.5", Fraction(-1, 2)),
        ("+5", Fraction(5)),
        ("1e-2", Fraction(1, 100)),
        ("  0.25  ", Fraction(1, 4)),
        ("0.25\u00a0", Fraction(1, 4)),
        ("\uff10.\uff12\uff15", Fraction(1, 4)),
        ("0", Fraction(0)),
    ],
)
def test_a_proportion_reads_without_a_unit_as_a_ratio(
    text: str, expected: Fraction
) -> None:
    result = parse(text, Proportion, require_unit=OPTIONAL)
    assert result == proportion.Ratio(expected)
    assert result.unit is proportion.RATIO


@pytest.mark.parametrize("text", ["0.25", "40", "1/4", "0", "-5"])
def test_a_proportion_refuses_a_number_with_no_unit_by_default(text: str) -> None:
    with pytest.raises(ParseError, match="has no unit") as caught:
        parse(text, Proportion)
    assert f'"{text} ratio" or "{text} %"' in str(caught.value)
    assert "require_unit=UnitPresencePolicy.Optional" in str(caught.value)


@pytest.mark.parametrize("require_unit", [True, UnitPresencePolicy.Mandatory])
def test_mandatory_is_the_default_and_true_stands_for_it(
    require_unit: object,
) -> None:
    with pytest.raises(ParseError, match="has no unit"):
        parse("0.25", Proportion, require_unit=require_unit)


@pytest.mark.parametrize("require_unit", [False, UnitPresencePolicy.Optional])
def test_optional_is_false(require_unit: object) -> None:
    assert parse("0.25", Proportion, require_unit=require_unit) == proportion.Ratio(
        Fraction(1, 4)
    )


@pytest.mark.parametrize("text", ["0.25 1", "0.25 ratio", "0.25 ratios", "25 %"])
def test_a_proportion_with_its_unit_written_reads_under_either_policy(
    text: str,
) -> None:
    assert parse(text, Proportion) == parse(text, Proportion, require_unit=OPTIONAL)
    assert parse(text, Proportion) == proportion.Ratio(Fraction(1, 4))


def test_a_proportion_reads_the_same_with_the_unit_written() -> None:
    assert parse("0.25 1", Proportion) == parse(
        "0.25", Proportion, require_unit=OPTIONAL
    )
    assert parse("0.25 1", Proportion).unit is proportion.RATIO
    assert parse("0.25 ratio", Proportion).unit is proportion.RATIO


def test_a_percent_keeps_its_unit() -> None:
    result = parse("25 %", Proportion)
    assert result == parse("0.25", Proportion, require_unit=OPTIONAL)
    assert result.unit is proportion.PERCENT


def test_a_bare_number_is_a_ratio_and_not_a_percent() -> None:
    assert parse("25", Proportion, require_unit=OPTIONAL) == proportion.Percent(2500)


def test_a_policy_that_is_no_policy_is_refused() -> None:
    with pytest.raises(TypeError, match="UnitPresencePolicy"):
        parse("25 %", Proportion, require_unit="yes")  # type: ignore[arg-type]  # ty: ignore[invalid-argument-type]


@pytest.mark.parametrize("text", ["0.25 V", "0.25 x", "0.25 percentage", "0.25 %%"])
def test_a_proportion_with_any_other_unit_is_refused(text: str) -> None:
    with pytest.raises(UnknownUnitError):
        parse(text, Proportion)


@pytest.mark.parametrize("text", ["", "   ", "%", "abc", "nan", "inf", "0,25", "1_0"])
def test_text_that_is_no_number_is_refused_for_a_proportion(text: str) -> None:
    with pytest.raises(ParseError):
        parse(text, Proportion)


@pytest.mark.parametrize("text", ["5", "1/3", "5   ", "-5.5e3"])
def test_a_quantity_with_no_bare_unit_refuses_a_number_with_no_unit(text: str) -> None:
    with pytest.raises(ParseError, match="no unit"):
        parse(text, Voltage)


def test_only_the_proportion_names_a_bare_unit() -> None:
    named = {name for name, table in UNIT_TABLES.items() if table.bare is not None}
    assert named == {"PROPORTION_UNITS"}


def test_a_bare_unit_is_the_coherent_unit_of_a_dimensionless_quantity() -> None:
    for table in UNIT_TABLES.values():
        if table.bare is None:
            continue
        unit = table.bare[0]
        assert unit.dimension == DIMENSIONLESS  # type: ignore[attr-defined]
        assert unit.scale == 1  # type: ignore[attr-defined]


def test_every_other_quantity_type_refuses_a_number_with_no_unit() -> None:
    checked = []
    for quantity in QUANTITY_TYPES:
        table = vars(quantity).get("_unit_table")
        if table is None or table.bare is not None:
            continue
        for policy in (UnitPresencePolicy.Mandatory, OPTIONAL):
            with pytest.raises(ParseError, match="no unit"):
                parse("5", quantity, require_unit=policy)
        checked.append(quantity)
    assert Voltage in checked


@given(value=st.fractions(min_value=-1000, max_value=1000, max_denominator=10**6))
def test_a_ratio_reads_back_from_the_fraction_that_writes_it(value: Fraction) -> None:
    text = f"{value.numerator}/{value.denominator}"
    assert parse(text, Proportion, require_unit=OPTIONAL) == proportion.Ratio(value)
    assert parse(f"{text} ratio", Proportion) == proportion.Ratio(value)
