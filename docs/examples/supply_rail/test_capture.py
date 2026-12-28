"""The figures of the supply rail example."""

from __future__ import annotations

from capture import LOAD_STEP
from capture import LOWEST
from capture import acquire
from capture import analyze

from kuchka import Millivolt


def test_the_capture_gives_the_same_report_each_time() -> None:
    assert analyze(acquire()) == analyze(acquire())


def test_the_droop_is_found_at_the_load_step() -> None:
    report = analyze(acquire())
    assert report.deepest < Millivolt(11_700)
    assert report.deepest_at >= LOAD_STEP


def test_the_ripple_is_the_switching_ripple() -> None:
    report = analyze(acquire())
    assert report.ripple_in_limit
    assert report.ripple.is_close(Millivolt(80), tolerance=Millivolt(10))


def test_the_limits_are_checked() -> None:
    assert analyze(acquire()).within_limits
    low = acquire() - Millivolt(300)
    assert low.samples.min() < LOWEST
    assert not analyze(low).within_limits
