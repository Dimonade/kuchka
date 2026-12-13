"""A rate counts how many fit in a duration: `SampleRate * Time` is a plain number.

The count is the one product of a specialisation and a kind of another dimension that is
allowed beyond a reciprocal pair, since a count is a plain number and makes no kind of
the dimension it comes from, so no concept is mixed.
"""

from __future__ import annotations

import pytest

from kuchka import BaudRate
from kuchka import Frequency
from kuchka import SampleRate
from kuchka import SamplingPeriod
from kuchka import Time
from kuchka.quantities.base import registry


def test_counts_are_fixed_once_the_registry_is_closed() -> None:
    with pytest.raises(RuntimeError, match="closed"):
        registry._register_count(SampleRate, Time)  # noqa: SLF001


def test_the_counts_of_the_library_are_the_rates_and_the_time() -> None:
    assert {SampleRate: Time, BaudRate: Time} == registry._COUNTS  # noqa: SLF001


def test_only_a_specialisation_and_a_kind_that_makes_it_dimensionless_count(
    open_registry: None,
) -> None:
    del open_registry
    with pytest.raises(TypeError, match="cannot be a count"):
        registry._register_count(Frequency, Time)  # noqa: SLF001 -- not a specialisation
    with pytest.raises(TypeError, match="cannot be a count"):
        registry._register_count(SampleRate, SampleRate)  # noqa: SLF001
    with pytest.raises(TypeError, match="cannot be a count"):
        registry._register_count(SampleRate, SamplingPeriod)  # noqa: SLF001
