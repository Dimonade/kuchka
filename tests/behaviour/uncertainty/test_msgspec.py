"""`Uncertain` fields of a `msgspec` struct."""

from __future__ import annotations

from typing import Generic
from typing import TypeVar

import pytest

from kuchka import Celsius
from kuchka import DeltaCelsius
from kuchka import Millivolt
from kuchka import Volt
from kuchka import Voltage
from kuchka.uncertainty import Uncertain
from kuchka.uncertainty import plus_minus

msgspec = pytest.importorskip("msgspec")

from kuchka.msgspec import kuchka_dec_hook
from kuchka.msgspec import kuchka_enc_hook
from kuchka.msgspec import kuchka_schema_hook

READING = plus_minus(Volt(5), Millivolt(10))
_Q = TypeVar("_Q", bound=Voltage)
_AnyQ = TypeVar("_AnyQ")


class Calibration(msgspec.Struct):
    """A measured offset."""

    offset: Uncertain[Voltage]


class Bound(msgspec.Struct, Generic[_Q]):
    """A reading of a bound type."""

    value: Uncertain[_Q]


class Open(msgspec.Struct, Generic[_AnyQ]):
    """A reading of a type given later."""

    value: Uncertain[_AnyQ]  # type: ignore[type-var]  # ty: ignore[invalid-type-arguments]


def _read(data: object, target: type) -> object:
    return msgspec.convert(data, type=target, dec_hook=kuchka_dec_hook)


@pytest.mark.parametrize(
    "given",
    [
        READING,
        "5 V ± 10 mV",
        "5 V +/- 10 mV",
        {"value": "5", "unit": "V", "uncertainty": {"value": "10", "unit": "mV"}},
    ],
    ids=repr,
)
def test_each_form_of_a_reading_is_decoded(given: object) -> None:
    assert _read({"offset": given}, Calibration) == Calibration(READING)


@pytest.mark.parametrize(
    "bad",
    [Volt(5), "5 V", 5, "5 V ± -1 V", plus_minus(Celsius(1), DeltaCelsius(1))],
    ids=repr,
)
def test_what_is_no_reading_of_the_type_is_a_validation_error(bad: object) -> None:
    with pytest.raises(msgspec.ValidationError, match=r"\$\.offset"):
        _read({"offset": bad}, Calibration)


def test_a_struct_is_written_as_text_and_reads_back() -> None:
    written = msgspec.json.encode(Calibration(READING), enc_hook=kuchka_enc_hook)
    assert written == '{"offset":"5 V ± 10 mV"}'.encode()
    read = msgspec.json.decode(written, type=Calibration, dec_hook=kuchka_dec_hook)
    assert read == Calibration(READING)


def test_the_schema_of_a_reading_is_a_string() -> None:
    schema = msgspec.json.schema(Calibration, schema_hook=kuchka_schema_hook)
    field = schema["$defs"]["Calibration"]["properties"]["offset"]
    assert field["type"] == "string"
    assert field["examples"] == ["5 V ± 10 mV"]


def test_a_generic_struct_reads_text_with_a_type_or_a_bound() -> None:
    text = {"value": "5 V ± 10 mV"}
    assert _read(text, Open[Voltage]) == Open(READING)
    assert _read(text, Bound) == Bound(READING)


def test_an_open_struct_holds_only_a_built_reading() -> None:
    assert _read({"value": READING}, Open) == Open(READING)
    for bad in ("5 V ± 10 mV", Volt(5)):
        with pytest.raises(msgspec.ValidationError, match="once the type"):
            _read({"value": bad}, Open)


def test_uncertain_with_no_type_names_the_way_to_write_it() -> None:
    class Untyped(msgspec.Struct):
        value: Uncertain  # type: ignore[type-arg]

    with pytest.raises(msgspec.ValidationError, match=r"Uncertain\[Voltage\]"):
        _read({"value": "5 V ± 1 V"}, Untyped)
