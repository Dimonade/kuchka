"""Not a pytest file directly-- run through the checkers, like `should_fail.py`.

The static contract of `FieldParser` in an `attrs` class, which every held checker
reads: the attribute is the exact quantity type, the `__init__` takes what the
converter reads, and a bare number is refused before the program runs.
"""

import attrs

from kuchka import Ampere
from kuchka import Current
from kuchka import Length
from kuchka import Vector3
from kuchka import Volt
from kuchka import Voltage
from kuchka.attrs import FieldParser
from kuchka.uncertainty import Uncertain
from kuchka.uncertainty import plus_minus
from kuchka.uncertainty.attrs import FieldParser as UncertainFieldParser


@attrs.define(frozen=True)
class Probe:
    """A limit, a position, and a measured offset."""

    limit: Voltage = attrs.field(converter=FieldParser[Voltage])
    position: Vector3[Length] = attrs.field(converter=FieldParser[Vector3[Length]])
    offset: Uncertain[Voltage] = attrs.field(converter=UncertainFieldParser[Voltage])


probe = Probe("2800 mV", "[1, 2, 0] m", "5 V +/- 10 mV")  # OK
from_instances = Probe(Volt(3), "[1, 2, 0] m", plus_minus(Volt(5), Volt(1)))  # OK
limit: Voltage = probe.limit  # OK
position: Vector3[Length] = probe.position  # OK
offset: Uncertain[Voltage] = probe.offset  # OK
wrong_attribute: Current = probe.limit  # type: ignore[assignment]  # ty: ignore[invalid-assignment]
_bare_number = Probe(3.3, "[1, 2, 0] m", "5 V +/- 1 V")  # type: ignore[arg-type]  # ty: ignore[invalid-argument-type]
_wrong_quantity = Probe(Ampere(1), "[1, 2, 0] m", "5 V +/- 1 V")  # type: ignore[arg-type]  # ty: ignore[invalid-argument-type]
_exact_offset = Probe("1 V", "[1, 2, 0] m", Volt(5))  # type: ignore[arg-type]  # ty: ignore[invalid-argument-type]
