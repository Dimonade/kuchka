"""The quantity types a vector is declared for, and the rules of its cross product.

A vector can hold any linear quantity, and the operators that give a vector another
type are declared for the types below, which are the ones a position, a field, a flow,
or a motion has a direction for.
Each pair that is declared is a pair the registry has a result for, so what a type
checker infers is what the operators return, and a pair that is not declared is refused
by a type checker and when it runs.
Adding a type is adding its name here and running `tools/generate_overloads.py`.

`CROSS_RULES` is the table of the cross product, as `(left, right, result)`: the cross
product of two vectors is not the product of two quantities (a `Length` times a `Force`
is an energy, and the cross product of the two is a torque), so each pair is declared
and every other pair is refused.
"""

from __future__ import annotations

__all__ = ["CROSS_RULES", "KINDS", "SCALES"]

KINDS = (
    "Acceleration",
    "AngularAcceleration",
    "AngularMomentum",
    "AngularVelocity",
    "Current",
    "CurrentDensity",
    "ElectricFieldStrength",
    "ElectricFluxDensity",
    "FirstMomentOfMass",
    "Force",
    "Impulse",
    "Jerk",
    "Length",
    "MagneticFieldStrength",
    "MagneticFluxDensity",
    "Magnetization",
    "Momentum",
    "Snap",
    "TemperatureGradient",
    "Torque",
    "Velocity",
    "Voltage",
)
"""The types a vector with products is declared for."""

SCALES = ("Charge", "Frequency", "Mass", "Time")
"""The types of a quantity that scales a vector or divides it, besides a number and a
`Proportion`, which scale a vector of any type."""

CROSS_RULES = (
    ("AngularVelocity", "Length", "Velocity"),
    ("Length", "Force", "Torque"),
    ("Length", "Length", "Area"),
    ("Velocity", "MagneticFluxDensity", "ElectricFieldStrength"),
)
"""The pairs with a cross product: `omega x r`, `r x F`, an area, and `v x B`."""
