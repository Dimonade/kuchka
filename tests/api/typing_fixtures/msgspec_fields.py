"""Not a pytest file directly-- run through the checkers, like `should_fail.py`.

The static contract of the `kuchka.msgspec` hooks: a decoded struct is the struct that
was asked for, the field is the exact quantity type, and the constructor takes the
annotated type, so a string there is reported by both checkers.
"""

import msgspec

from kuchka import Ampere
from kuchka import Current
from kuchka import Length
from kuchka import Vector2
from kuchka import Vector3
from kuchka import Volt
from kuchka import Voltage
from kuchka.msgspec import kuchka_dec_hook
from kuchka.msgspec import kuchka_enc_hook
from kuchka.uncertainty import Uncertain
from kuchka.uncertainty import plus_minus


class Payload(msgspec.Struct):
    """A voltage."""

    v: Voltage


# Decoding returns the struct that was asked for.
decoded: Payload = msgspec.json.decode(
    b'{"v": "4.2 V"}', type=Payload, dec_hook=kuchka_dec_hook
)  # OK
encoded: bytes = msgspec.json.encode(decoded, enc_hook=kuchka_enc_hook)  # OK

# The field is the exact type.
v: Voltage = decoded.v  # OK
wrong_field: Current = decoded.v  # type: ignore[assignment]  # ty: ignore[invalid-assignment]

# The constructor takes the annotated type.
from_instance = Payload(v=Volt(4.2))  # OK
_string_constructor = Payload(v="4.2 V")  # type: ignore[arg-type]  # ty: ignore[invalid-argument-type]
_wrong_instance = Payload(v=Ampere(1))  # type: ignore[arg-type]  # ty: ignore[invalid-argument-type]


class Pose(msgspec.Struct):
    """A position that is a vector."""

    position: Vector3[Length]


pose: Pose = msgspec.json.decode(
    b'{"position": "[1, 2, 0] m"}', type=Pose, dec_hook=kuchka_dec_hook
)  # OK
at: Vector3[Length] = pose.position  # OK
wrong_vector: Vector2[Length] = pose.position  # type: ignore[assignment]  # ty: ignore[invalid-assignment]


class Calibration(msgspec.Struct):
    """A measured offset with its uncertainty."""

    offset: Uncertain[Voltage]


calibration: Calibration = msgspec.json.decode(
    '{"offset": "5 V ± 10 mV"}'.encode(), type=Calibration, dec_hook=kuchka_dec_hook
)  # OK
offset: Uncertain[Voltage] = calibration.offset  # OK
wrong_offset: Uncertain[Current] = calibration.offset  # type: ignore[assignment]  # ty: ignore[invalid-assignment]
exact_offset: Voltage = calibration.offset  # type: ignore[assignment]  # ty: ignore[invalid-assignment]
from_reading = Calibration(offset=plus_minus(Volt(5), Volt(1)))  # OK
_exact_reading = Calibration(offset=Volt(5))  # type: ignore[arg-type]  # ty: ignore[invalid-argument-type]
_text_reading = Calibration(offset="5 V ± 1 V")  # type: ignore[arg-type]  # ty: ignore[invalid-argument-type]
