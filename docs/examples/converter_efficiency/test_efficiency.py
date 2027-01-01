"""Tests for `efficiency.py`."""

from __future__ import annotations

from dataclasses import replace
from pathlib import Path

import pytest
from efficiency import Limit
from efficiency import Verdict
from efficiency import budget
from efficiency import efficiency
from efficiency import load_bench

from kuchka import Millivolt
from kuchka import Percent
from kuchka import Proportion
from kuchka import Volt
from kuchka import wire
from kuchka.uncertainty import plus_minus
from kuchka.uncertainty import wire as uncertain_wire

BENCH = load_bench(Path(__file__).with_name("converter.toml"))
GOOD, POOR = BENCH.boards


@pytest.mark.parametrize(
    ("board", "meter", "verdict"),
    [
        (GOOD, "handheld", Verdict.INCONCLUSIVE),
        (GOOD, "bench", Verdict.PASS),
        (POOR, "handheld", Verdict.FAIL),
        (POOR, "bench", Verdict.FAIL),
    ],
    ids=["good-handheld", "good-bench", "poor-handheld", "poor-bench"],
)
def test_the_verdict_depends_on_what_the_meter_resolves(
    board: object, meter: str, verdict: Verdict
) -> None:
    result = efficiency(board, BENCH.meters[meter])  # type: ignore[arg-type]
    assert BENCH.limit.judge(result) is verdict


def test_an_accuracy_becomes_a_standard_uncertainty() -> None:
    reading = BENCH.meters["handheld"].voltage(Volt(10))
    # 0.05 % of 10 V and 10 mV are 15 mV, over the square root of three
    expected = plus_minus(Volt(10), Millivolt(8.660254))
    assert reading.is_close(expected, tolerance=Millivolt(0.000001))


def test_the_input_current_dominates_the_budget() -> None:
    shares = budget(GOOD, BENCH.meters["handheld"])
    assert max(shares, key=shares.__getitem__) == "input current"


def test_a_stricter_coverage_asks_more_of_the_meter() -> None:
    limit = replace(BENCH.limit, coverage=5)
    result = efficiency(GOOD, BENCH.meters["bench"])
    assert limit.judge(result) is Verdict.INCONCLUSIVE


def test_a_result_is_recorded_and_read_back_exactly() -> None:
    result = efficiency(GOOD, BENCH.meters["bench"])
    assert uncertain_wire.load(wire.dump(result), Proportion) == result


def test_a_board_on_the_limit_cannot_be_told_apart() -> None:
    limit = Limit(Percent(91), 2)
    on_it = plus_minus(Percent(91), Percent(0.1))
    assert limit.judge(on_it) is Verdict.INCONCLUSIVE
