"""Not a pytest file directly-- run through mypy directly.

Every line below is something the design proposal explicitly says must be a type error,
not just a runtime one.
`reveal_type()`` calls double as documentation of what mypy infers.
"""

from decimal import Decimal
from fractions import Fraction
from typing import TypeVar

from kuchka import Ampere
from kuchka import AngularVelocity
from kuchka import ApparentPower
from kuchka import Area
from kuchka import Baud
from kuchka import BaudRate
from kuchka import Becquerel
from kuchka import Celsius
from kuchka import Conductance
from kuchka import ConvertibleToFrequency
from kuchka import CubicMetre
from kuchka import Current
from kuchka import Decibel
from kuchka import DecibelMilliwatt
from kuchka import DecibelVolt
from kuchka import DecibelWatt
from kuchka import Degree
from kuchka import DegreeDisplacement
from kuchka import Energy
from kuchka import EnergyDensity
from kuchka import Fahrenheit
from kuchka import Frequency
from kuchka import Gibibyte
from kuchka import Hertz
from kuchka import Joule
from kuchka import Kilogram
from kuchka import KilovoltAmpere
from kuchka import Length
from kuchka import LogarithmicRatio
from kuchka import MegabitPerSecond
from kuchka import Meter
from kuchka import MetrePerSecond
from kuchka import Millisecond
from kuchka import Newton
from kuchka import NewtonMetre
from kuchka import Ohm
from kuchka import Pascal
from kuchka import Percent
from kuchka import Power
from kuchka import PowerLevel
from kuchka import Pressure
from kuchka import Proportion
from kuchka import RadianDisplacement
from kuchka import RadianPerSecond
from kuchka import Ratio
from kuchka import Resistance
from kuchka import SampleRate
from kuchka import SamplesPerSecond
from kuchka import SamplingPeriod
from kuchka import Second
from kuchka import Siemens
from kuchka import SquareMetre
from kuchka import Temperature
from kuchka import Time
from kuchka import Torque
from kuchka import Var
from kuchka import Volt
from kuchka import Voltage
from kuchka import VoltAmpere
from kuchka import Volume
from kuchka import Watt
from kuchka import parse
from kuchka import wire
from kuchka.quantities import LinearQuantity
from kuchka.units import BAUD
from kuchka.units import MILLIVOLT
from kuchka.units import SAMPLES_PER_SECOND


def analyse_voltage(_voltage: Voltage) -> None: ...


# Naked numerics must be statically rejected.
analyse_voltage(4.2)  # type: ignore[arg-type]  # ty: ignore[invalid-argument-type]

# Incompatible dimensions must be statically rejected.
analyse_voltage(Ampere(2))  # type: ignore[arg-type]  # ty: ignore[invalid-argument-type]

# Temperature cannot be scaled as no __mul__ exists on it at all.
_scale_temp_a = Celsius(20) * 2  # type: ignore[operator]  # ty: ignore[unsupported-operator]
_scale_temp_b = 2 * Celsius(20)  # type: ignore[operator]  # ty: ignore[unsupported-operator]
_scale_temp_c = Fahrenheit(68) * 2  # type: ignore[operator]  # ty: ignore[unsupported-operator]
_scale_temp_d = 2 * Fahrenheit(68)  # type: ignore[operator]  # ty: ignore[unsupported-operator]

_bad_add = Volt(5) + Ampere(2)  # type: ignore[operator]  # ty: ignore[unsupported-operator]
_bad_sub = Volt(5) - Ampere(2)  # type: ignore[operator]  # ty: ignore[unsupported-operator]
_bad_temp_add = Celsius(20) + Celsius(5)  # type: ignore[operator]  # ty: ignore[unsupported-operator]
_bad_fahrenheit_add = Fahrenheit(68) + Fahrenheit(9)  # type: ignore[operator]  # ty: ignore[unsupported-operator]

# Things that are OK to do.
power: Power = Volt(5) * Ampere(2)  # OK: statically known to be Power.
current: Current = Watt(10) / Volt(5)  # OK: statically known to be Current.
resistance: Resistance = Volt(5) / Ampere(2)  # OK: statically known to be Resistance.

# And things that are not OK to do.
wrong: Current = Volt(5) * Ampere(2)  # type: ignore[assignment]  # ty: ignore[invalid-assignment]

# A square and a cube are statically known where their type exists.
square: Area = Meter(2) ** 2  # OK
cube: Volume = Meter(2) ** 3  # OK
wrong_power: Volume = Meter(2) ** 2  # type: ignore[assignment]  # ty: ignore[invalid-assignment]

# Frequency and SampleRate share a dimension but must be rejected as statically
# incompatible, the same way Voltage and Current are.
_bad_temporal_add = Hertz(50) + SamplesPerSecond(50)  # type: ignore[operator]  # ty: ignore[unsupported-operator]

# Reciprocals of the registered pair fall out of the general `1 / x` mechanism and are
# statically precise about which type they produce.
reciprocal_of_time: Frequency = 1 / Second(2)  # OK: statically known to be Frequency.
reciprocal_of_frequency: Time = 1 / Hertz(50)  # OK: statically known to be Time.
wrong_temporal_reciprocal: SampleRate = 1 / Second(2)  # type: ignore[assignment]  # ty: ignore[invalid-assignment]

# SamplingPeriod and SampleRate are reciprocals of each other specifically, not of
# Time/Frequency, even though they share the same dimensions.
reciprocal_of_sampling_period: SampleRate = 1 / Second(2).to_sampling_period()  # OK
reciprocal_of_sample_rate: SamplingPeriod = 1 / SamplesPerSecond(500)  # OK
wrong_sampling_reciprocal: SamplingPeriod = 1 / Second(2).to_sampling_period()  # type: ignore[assignment]  # ty: ignore[invalid-assignment]

# BaudRate has no reciprocal and no to_frequency(): both are deliberately unmodelled,
# so neither should exist as an attribute at all.
_no_as_frequency = Baud(9600).to_frequency()  # type: ignore[attr-defined]  # ty: ignore[unresolved-attribute]


def take_frequency_like(value: ConvertibleToFrequency) -> Frequency:
    return value.to_frequency()


# BaudRate does not satisfy ConvertibleToFrequency: it has no to_frequency().
take_frequency_like(Baud(9600))  # type: ignore[arg-type]  # ty: ignore[invalid-argument-type]

# Frequency and SampleRate do satisfy it.
take_frequency_like(Hertz(50))
take_frequency_like(SamplesPerSecond(500))

# BaudRate still type-checks against its own type, same as any other quantity.
baud_rate: BaudRate = Baud(9600)

# Percent and Ratio construct the same type, the Volt/Millivolt shape, not a
# domain-specific sibling like SampleRate/BaudRate.
tolerance: Proportion = Percent(5)
duty_cycle: Proportion = Ratio(Decimal("0.8"))

# A Proportion is still statically incompatible with a dimensioned quantity:
# dimensionless is not the same as "any dimension".
_bad_proportion_add = Percent(5) + Volt(5)  # type: ignore[operator]  # ty: ignore[unsupported-operator]

# Multiplying a dimensioned quantity by a Proportion keeps its type, statically too.
scaled_voltage: Voltage = Volt(5) * Ratio(Decimal("0.1"))  # OK: statically a Voltage.

# Length * Length is statically known to produce Area, and Area * Length / Length *
# Area both statically produce Volume -- the same overload-table shape Voltage,
# Current, Power, and Resistance already get for the power triangle.
area: Area = Meter(5) * Meter(2)  # OK: statically known to be Area.
volume_a: Volume = area * Meter(3)  # OK: statically known to be Volume.
volume_b: Volume = Meter(3) * area  # OK: statically known to be Volume.
side: Length = area / Meter(5)  # OK: statically known to be Length.
base: Area = volume_a / Meter(3)  # OK: statically known to be Area.
height: Length = volume_a / area  # OK: statically known to be Length.

# Area * Length is Volume, not Area -- the fallback `object` overload accepts the
# assignment statically (the same known gap Ohm(5) * Ohm(2) already has), and only
# the runtime type actually disagrees.
wrong_area: Area = area * Meter(3)  # type: ignore[assignment]  # ty: ignore[invalid-assignment]

# Energy / Volume is an EnergyDensity, and Force / Area a Pressure: the two kinds share
# a dimension, and the overloads tell them apart.
density_of_energy: EnergyDensity = Joule(5) / CubicMetre(
    1
)  # OK: statically an EnergyDensity.
pressure_of_force: Pressure = Newton(5) / SquareMetre(1)  # OK: statically a Pressure.
energy_back: Energy = density_of_energy * CubicMetre(2)  # OK: statically an Energy.
volume_back: Volume = Joule(5) / density_of_energy  # OK: statically a Volume.
wrong_kind: Pressure = Joule(5) / CubicMetre(1)  # type: ignore[assignment]  # ty: ignore[invalid-assignment]

# A quotient of two quantities of one dimension is a Proportion, and a product of two
# proportions stays one.
voltage_ratio: Proportion = Volt(5) / Volt(2)  # OK: statically a Proportion.
pressure_ratio: Proportion = (
    pressure_of_force / density_of_energy
)  # OK: kinds that share a dimension.
tolerance_squared: Proportion = Percent(5) * Percent(5)  # OK: statically a Proportion.
wrong_voltage_ratio: Fraction = Volt(5) / Volt(2)  # type: ignore[assignment]  # ty: ignore[invalid-assignment]

# Resistance and Conductance are reciprocals of each other, the same shape
# Time/Frequency already have, and Ohm's law works from either side of that
# reciprocal.
conductance: Conductance = 1 / Ohm(5)  # OK: statically known to be Conductance.
resistance_back: Resistance = 1 / Siemens(Decimal("0.2"))  # OK: back to Resistance.
current_via_conductance: Current = Volt(10) * Siemens(Decimal("0.5"))  # OK: Current.
conductance_via_current: Conductance = Ampere(5) / Volt(10)  # OK: Conductance.
voltage_via_conductance: Voltage = Ampere(5) / Siemens(Decimal("0.5"))  # OK: Voltage.

# The reciprocal only narrows for the two registered canonical types -- a plain
# assignment mismatch between them is still statically rejected.
wrong_conductance_reciprocal: Resistance = 1 / Ohm(5)  # type: ignore[assignment]  # ty: ignore[invalid-assignment]

# Levels add, subtract, and scale; they neither multiply each other nor mix with
# linear ratios or naked numbers.
_bad_level_mul = Decibel(3) * Decibel(3)  # type: ignore[operator]  # ty: ignore[unsupported-operator]
_bad_level_add_ratio = Decibel(3) + Ratio(2)  # type: ignore[operator]  # ty: ignore[unsupported-operator]
_bad_level_add_number = Decibel(3) + 3  # type: ignore[operator]  # ty: ignore[unsupported-operator]
_bad_level_reciprocal = 2 / Decibel(3)  # type: ignore[operator]  # ty: ignore[unsupported-operator]

cascade: LogarithmicRatio = Decibel(20) + Decibel(-3)  # OK: statically a level.
loss: LogarithmicRatio = Decibel(-0.2) * 30  # OK: scaling a level gives a level.
steps: Proportion = Decibel(6) / Decibel(3)  # OK: level over level is a proportion.
scaled_down: LogarithmicRatio = Decibel(6) / 3  # OK: level over a number is a level.
linear: Proportion = Decibel(3).to_power_ratio()  # OK: a linear ratio.
wrong_steps: LogarithmicRatio = Decibel(6) / Decibel(3)  # type: ignore[assignment]  # ty: ignore[invalid-assignment]

# A level against a reference is a point on a scale: two of them do not add, and
# neither scales; a gain shifts one and a difference of two is a gain.
_bad_power_level_add = DecibelMilliwatt(-3) + DecibelMilliwatt(-3)  # type: ignore[operator]  # ty: ignore[unsupported-operator]
_bad_power_level_scale = DecibelMilliwatt(-3) * 2  # type: ignore[operator]  # ty: ignore[unsupported-operator]
_bad_power_level_number = DecibelMilliwatt(-3) + 3  # type: ignore[operator]  # ty: ignore[unsupported-operator]
_bad_gain_minus_level = Decibel(3) - DecibelMilliwatt(-3)  # type: ignore[operator]  # ty: ignore[unsupported-operator]

_bad_voltage_level_add = DecibelVolt(0) + DecibelVolt(0)  # type: ignore[operator]  # ty: ignore[unsupported-operator]

output: PowerLevel = DecibelMilliwatt(20) + Decibel(-3.5)  # OK: a gain shifts a level.
margin: LogarithmicRatio = DecibelWatt(-60) - DecibelMilliwatt(-90)  # OK: a gain.
effective: Voltage = (Volt(1) ** 2).sqrt()  # OK: a root of a square is a voltage.
bridge: PowerLevel = DecibelVolt(0).to_power_level(into=Ohm(50))  # OK
_bad_bridge_load = DecibelVolt(0).to_power_level(into=Volt(50))  # type: ignore[arg-type]  # ty: ignore[invalid-argument-type]
wrong_margin: PowerLevel = DecibelMilliwatt(3) - DecibelMilliwatt(1)  # type: ignore[assignment]  # ty: ignore[invalid-assignment]

# With the angle axis counted, torque is energy per angle and angular velocity is angle
# per time; the overloads tell them apart from energy and from the hertz.
torque_of_work: Torque = Joule(5) / RadianDisplacement(1)  # OK: a Torque.
work_back: Energy = torque_of_work * RadianDisplacement(2)  # OK: an Energy.
turn_rate: AngularVelocity = DegreeDisplacement(90) / Second(
    1
)  # OK: an AngularVelocity.
shaft_power: Power = NewtonMetre(2) * RadianPerSecond(5)  # OK: a Power.
shaft_torque: Torque = Watt(10) / RadianPerSecond(5)  # OK: a Torque.
wrong_torque_kind: Energy = Joule(5) / RadianDisplacement(1)  # type: ignore[assignment]  # ty: ignore[invalid-assignment]

# Data and DataRate have dimensions of their own: neither mixes with the other, with
# time, or with a frequency, which a bit rate is not.
_data_plus_rate = Gibibyte(4) + MegabitPerSecond(100)  # type: ignore[operator]  # ty: ignore[unsupported-operator]
_rate_plus_frequency = MegabitPerSecond(100) + Hertz(1)  # type: ignore[operator]  # ty: ignore[unsupported-operator]
duration: Time = Gibibyte(4) / MegabitPerSecond(100)  # OK
wrong_duration: Frequency = Gibibyte(4) / MegabitPerSecond(100)  # type: ignore[assignment]  # ty: ignore[invalid-assignment]

# Apparent power, reactive power, activity, and stress are roles of Power, Frequency,
# and Pressure, and each adds only with its own kind.
_va_plus_watt = VoltAmpere(1) + Watt(1)  # type: ignore[operator]  # ty: ignore[unsupported-operator]
_va_plus_var = VoltAmpere(1) + Var(1)  # type: ignore[operator]  # ty: ignore[unsupported-operator]
_bq_plus_hz = Becquerel(1) + Hertz(1)  # type: ignore[operator]  # ty: ignore[unsupported-operator]
_stress_plus_pressure = Pascal(1).to_stress() + Pascal(1)  # type: ignore[operator]  # ty: ignore[unsupported-operator]
headroom: ApparentPower = KilovoltAmpere(5) - VoltAmpere(3200)  # OK
wrong_headroom: Power = KilovoltAmpere(5) - VoltAmpere(3200)  # type: ignore[assignment]  # ty: ignore[invalid-assignment]

# `parse` builds the quantity type it is given from text.
parsed: Voltage = parse("5 mV", Voltage)  # OK
wrong_quantity: Current = parse("5 mV", Voltage)  # type: ignore[assignment]  # ty: ignore[invalid-assignment]
_parse_a_number = parse(5, Voltage)  # type: ignore[call-overload]  # ty: ignore[invalid-argument-type]
_parse_a_constructor = parse("5 mV", Volt)  # type: ignore[type-var]  # ty: ignore[invalid-argument-type]
_parse_with_a_word = parse("5 mV", Voltage, allow_archaic="yes")  # type: ignore[call-overload]  # ty: ignore[invalid-argument-type]

# `format_parts` returns the magnitude and the symbol as two strings.
parts: tuple[str, str] = Volt(1234.5).format_parts(".2f")  # OK
_bad_spec = Volt(1).format_parts(2)  # type: ignore[arg-type]  # ty: ignore[invalid-argument-type]

# `wire.load` builds the quantity type it is given from what a boundary delivers.
loaded: Voltage = wire.load("5 mV", Voltage)  # OK
wrong_loaded: Current = wire.load("5 mV", Voltage)  # type: ignore[assignment]  # ty: ignore[invalid-assignment]
_load_a_constructor = wire.load("5 mV", Volt)  # type: ignore[type-var]  # ty: ignore[invalid-argument-type]
dumped: str = wire.dump(Volt(5))  # OK
_dump_a_string = wire.dump("5 V")  # type: ignore[arg-type]  # ty: ignore[invalid-argument-type]

# `auto_scale` returns the type it is called on.
scaled_current: Current = Ampere(0.000045).auto_scale()  # OK
scaled_frequency: Frequency = Hertz(2_400_000_000).auto_scale()  # OK
scaled_reading: Temperature = Celsius(25).auto_scale()  # OK
wrong_scaled: Voltage = Ampere(0.000045).auto_scale()  # type: ignore[assignment]  # ty: ignore[invalid-assignment]

# `clock_parts` returns parts of the type it is called on.
clock: tuple[Time, ...] = Second(90).clock_parts()  # OK
wrong_clock: tuple[Frequency, ...] = Second(90).clock_parts()  # type: ignore[assignment]  # ty: ignore[invalid-assignment]

# `magnitude` is gone: a number is read out in a unit that is named.
_stored_number = Volt(1).magnitude  # type: ignore[attr-defined]  # ty: ignore[unresolved-attribute]

# An `Angle` is a position on a circle and has no order, so it is not compared.
_ordered_angle = Degree(350) < Degree(10)  # type: ignore[operator]  # ty: ignore[unsupported-operator]

# `of` builds the type it is called on, from a unit given as a value.
from_a_held_unit: Voltage = Voltage.of(5, MILLIVOLT)  # OK
wrong_from_a_held_unit: Current = Voltage.of(5, MILLIVOLT)  # type: ignore[assignment]  # ty: ignore[invalid-assignment]

# A class is not called to build a measurement: a magnitude and a unit read as a number
# in that unit would be a thousand times out for millivolts.
_called_class = Voltage(5, MILLIVOLT)  # type: ignore[arg-type]  # ty: ignore[invalid-argument-type]

# Whole steps and what is left: a count is an `int`, the rest is of the dividend's type.
whole_steps: int = Second(1.6) // Millisecond(250)  # OK
leftover: Time = Second(1.6) % Millisecond(250)  # OK
whole, rest = divmod(Second(1.6), Millisecond(250))  # OK
wrong_leftover: Frequency = Second(1.6) % Millisecond(250)  # type: ignore[assignment]  # ty: ignore[invalid-assignment]
_steps_of_another_type = Second(1.6) // Volt(1)  # type: ignore[operator]  # ty: ignore[unsupported-operator]
_steps_of_a_number = Second(1.6) // 2  # type: ignore[operator]  # ty: ignore[unsupported-operator]

# A rate times a duration is how many fit in it, a plain number.
symbols_in_a_window: Fraction = BaudRate.of(115200, BAUD) * Millisecond(10)  # OK
samples_in_a_window: Fraction = Millisecond(250) * SampleRate.of(
    48, SAMPLES_PER_SECOND
)  # OK
wrong_count: Frequency = BaudRate.of(115200, BAUD) * Millisecond(10)  # type: ignore[assignment]  # ty: ignore[invalid-assignment]

# Scaling by a number types the same in either order for every concrete type.
kinetic_energy: Energy = 0.5 * Kilogram(2) * MetrePerSecond(3) ** 2  # OK
kinetic_energy_scaled_second: Energy = Kilogram(2) * 0.5 * MetrePerSecond(3) ** 2  # OK


# Code generic over the quantity type keeps the type of `number * q`, and the
# spellings `q * number` and `q / number` are typed `LinearQuantity | Fraction`:
# mypy rejects a signature of the operator in a subclass that takes wider arguments
# than its base, and every concrete type ends with a catch-all overload, so the base
# cannot be narrowed. When this changes, the two ignores below are reported as unused.
_LinearT = TypeVar("_LinearT", bound=LinearQuantity)


def generic_scaled_from_the_left(quantity: _LinearT) -> _LinearT:
    return Fraction(1, 2) * quantity  # OK


def generic_scaled_from_the_right(quantity: _LinearT) -> _LinearT:
    return quantity * Fraction(1, 2)  # type: ignore[return-value]  # ty: ignore[invalid-explicit-return]


def generic_divided(quantity: _LinearT) -> _LinearT:
    return quantity / 2  # type: ignore[return-value]  # ty: ignore[invalid-explicit-return]
