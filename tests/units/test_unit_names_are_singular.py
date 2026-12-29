"""A unit is named in the singular, as the SI writes `metre per second`."""

from __future__ import annotations

import pytest

import kuchka.units

_SINGULAR_ENDING_IN_S = ("celsius", "siemens", "gauss")

NAMES = sorted(
    {
        unit.name
        for name in kuchka.units.__all__
        if "_per_" in getattr(unit := getattr(kuchka.units, name), "name", "")
    }
)


@pytest.mark.parametrize("name", NAMES)
def test_no_word_before_per_is_plural(name: str) -> None:
    numerator = name.partition("_per_")[0]
    plural = [
        word
        for word in numerator.split("_")
        if word != "us"  # the country, as in `us_gallon`
        and word.endswith("s")
        and not word.endswith(_SINGULAR_ENDING_IN_S)
    ]
    assert not plural
