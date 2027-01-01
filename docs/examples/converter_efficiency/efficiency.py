"""Judge a DC-DC converter against its efficiency limit, as far as the meters allow.

Four readings give the efficiency, and each comes from a meter with an accuracy.
The accuracy becomes a standard uncertainty, the uncertainty goes through the two
products and the quotient, and the limit is then judged against the bounds of the
result: a board passes, fails, or cannot be told apart from the limit.
"""

from __future__ import annotations

import tomllib
from dataclasses import dataclass
from decimal import Decimal
from enum import Enum
from typing import TYPE_CHECKING

from kuchka import Current
from kuchka import Proportion
from kuchka import Voltage
from kuchka import wire
from kuchka.uncertainty import Uncertain
from kuchka.uncertainty import plus_minus

if TYPE_CHECKING:
    from pathlib import Path

# a datasheet limit is taken as equally likely anywhere inside it, so its standard
# uncertainty is the limit over the square root of three
_RECTANGULAR = Decimal(3).sqrt()


class Verdict(Enum):
    """What the bounds of a result say about a lower limit."""

    PASS = "pass"  # noqa: S105 -- a verdict, not a password
    FAIL = "fail"
    INCONCLUSIVE = "inconclusive"


@dataclass(frozen=True)
class Meter:
    """The accuracy of one meter, for voltage and for current."""

    voltage_of_reading: Proportion
    voltage_floor: Voltage
    current_of_reading: Proportion
    current_floor: Current

    def voltage(self, value: Voltage) -> Uncertain[Voltage]:
        """Return `value` with the standard uncertainty of this meter."""
        accuracy = abs(value) * self.voltage_of_reading + self.voltage_floor
        return plus_minus(value, accuracy / _RECTANGULAR)

    def current(self, value: Current) -> Uncertain[Current]:
        """Return `value` with the standard uncertainty of this meter."""
        accuracy = abs(value) * self.current_of_reading + self.current_floor
        return plus_minus(value, accuracy / _RECTANGULAR)


@dataclass(frozen=True)
class Board:
    """The four readings of one board, as the meter showed them."""

    serial: str
    input_voltage: Voltage
    input_current: Current
    output_voltage: Voltage
    output_current: Current


@dataclass(frozen=True)
class Limit:
    """The lowest efficiency a board may have, and how sure the verdict must be."""

    minimum_efficiency: Proportion
    coverage: int

    def judge(self, efficiency: Uncertain[Proportion]) -> Verdict:
        """Pass or fail only what the uncertainty allows."""
        if efficiency.lower_bound(k=self.coverage) >= self.minimum_efficiency:
            return Verdict.PASS
        if efficiency.upper_bound(k=self.coverage) < self.minimum_efficiency:
            return Verdict.FAIL
        return Verdict.INCONCLUSIVE


@dataclass(frozen=True)
class Bench:
    """The limit, the meters, and the boards of one test."""

    limit: Limit
    meters: dict[str, Meter]
    boards: list[Board]


def efficiency(board: Board, meter: Meter) -> Uncertain[Proportion]:
    """Return output power over input power, with its standard uncertainty."""
    power_in = meter.voltage(board.input_voltage) * meter.current(board.input_current)
    power_out = meter.voltage(board.output_voltage) * meter.current(
        board.output_current
    )
    return power_out / power_in


def budget(board: Board, meter: Meter) -> dict[str, Proportion]:
    """Return the relative uncertainty each reading brings to the efficiency.

    The efficiency is a product and quotient of the four, so these add in quadrature,
    and the largest is the one worth a better instrument.
    """
    volts = {
        "input voltage": meter.voltage(board.input_voltage),
        "output voltage": meter.voltage(board.output_voltage),
    }
    amps = {
        "input current": meter.current(board.input_current),
        "output current": meter.current(board.output_current),
    }
    shares = {name: v.uncertainty / v.nominal for name, v in volts.items()}
    shares.update({name: i.uncertainty / i.nominal for name, i in amps.items()})
    return shares


def load_bench(path: Path) -> Bench:
    """Read the test from TOML, where every number carries its unit."""
    data = tomllib.loads(path.read_text(encoding="utf-8"))
    limit = Limit(
        wire.load(data["limit"]["minimum_efficiency"], Proportion),
        data["limit"]["coverage"],
    )
    meters = {
        name: Meter(
            wire.load(spec["voltage"]["of_reading"], Proportion),
            wire.load(spec["voltage"]["floor"], Voltage),
            wire.load(spec["current"]["of_reading"], Proportion),
            wire.load(spec["current"]["floor"], Current),
        )
        for name, spec in data["meters"].items()
    }
    boards = [
        Board(
            row["serial"],
            wire.load(row["input_voltage"], Voltage),
            wire.load(row["input_current"], Current),
            wire.load(row["output_voltage"], Voltage),
            wire.load(row["output_current"], Current),
        )
        for row in data["boards"]
    ]
    return Bench(limit, meters, boards)
