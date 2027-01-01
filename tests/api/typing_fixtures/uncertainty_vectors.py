"""What every checker infers for the vectors with an uncertainty."""

from __future__ import annotations

from typing import assert_type

from kuchka import Metre
from kuchka import Newton
from kuchka import Ratio
from kuchka import Second
from kuchka import Vector2
from kuchka import Vector3
from kuchka.quantities import Area
from kuchka.quantities import Length
from kuchka.quantities import Power
from kuchka.quantities import Torque
from kuchka.quantities import Velocity
from kuchka.uncertainty import Uncertain
from kuchka.uncertainty import UncertainVector2
from kuchka.uncertainty import UncertainVector3
from kuchka.uncertainty import plus_minus

arm = plus_minus(Vector3(Metre(3), Metre(4), Metre(0)), Metre(1))
push = plus_minus(Vector3(Newton(1), Newton(1), Newton(0)), Newton(1))
flat = plus_minus(Vector2(Metre(3), Metre(4)), Metre(1))
period = plus_minus(Second(1), Second(1))
gain = plus_minus(Ratio(1), Ratio(0.1))

assert_type(arm, UncertainVector3[Length])
assert_type(flat, UncertainVector2[Length])
assert_type(arm.nominal, Vector3[Length])
assert_type(arm.uncertainty, Vector3[Length])
assert_type(flat.nominal, Vector2[Length])
assert_type(flat.uncertainty, Vector2[Length])
assert_type(gain * arm, UncertainVector3[Length])
assert_type(flat * gain, UncertainVector2[Length])
assert_type(arm + arm, UncertainVector3[Length])
assert_type(arm * 2, UncertainVector3[Length])
assert_type(2 * arm, UncertainVector3[Length])
assert_type(arm / period, UncertainVector3[Velocity])
assert_type(arm / Second(1), UncertainVector3[Velocity])
assert_type(arm.x, Uncertain[Length])
assert_type(arm.norm(), Uncertain[Length])
assert_type(arm.norm_squared(), Uncertain[Area])
assert_type(arm.cross(push), UncertainVector3[Torque])
assert_type(push.dot(arm / period), Uncertain[Power])

_add_force = arm + push  # type: ignore[operator]  # ty: ignore[unsupported-operator]
_add_plane = arm + flat  # type: ignore[operator]  # ty: ignore[unsupported-operator]
_add_number = arm + 1  # type: ignore[operator]  # ty: ignore[unsupported-operator]
_gain_times_exact_3d = gain * arm.nominal  # type: ignore[operator]  # ty: ignore[unsupported-operator]
_exact_3d_times_gain = arm.nominal * gain  # type: ignore[operator]  # ty: ignore[unsupported-operator]
_gain_times_exact_2d = gain * flat.nominal  # type: ignore[operator]  # ty: ignore[unsupported-operator]
_exact_2d_times_gain = flat.nominal * gain  # type: ignore[operator]  # ty: ignore[unsupported-operator]
