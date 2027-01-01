"""Unit constructors for how heat changes a temperature.

from kuchka import CelsiusPerMinute
from kuchka import JoulePerKelvin
from kuchka import KilojoulePerKilogramKelvin

ramp = CelsiusPerMinute(5)
kettle = JoulePerKelvin(1200)
water = KilojoulePerKilogramKelvin(4.184)
"""

from __future__ import annotations

from kuchka.units.thermodynamics import entropy
from kuchka.units.thermodynamics import heat_capacity
from kuchka.units.thermodynamics import heat_flux
from kuchka.units.thermodynamics import heating_rate
from kuchka.units.thermodynamics import length_temperature
from kuchka.units.thermodynamics import reciprocal_temperature
from kuchka.units.thermodynamics import specific_entropy
from kuchka.units.thermodynamics import specific_heat_capacity
from kuchka.units.thermodynamics import temperature_gradient
from kuchka.units.thermodynamics import thermal_conductance
from kuchka.units.thermodynamics import thermal_conductivity
from kuchka.units.thermodynamics import thermal_resestance
from kuchka.units.thermodynamics.entropy import *
from kuchka.units.thermodynamics.heat_capacity import *
from kuchka.units.thermodynamics.heat_flux import *
from kuchka.units.thermodynamics.heating_rate import *
from kuchka.units.thermodynamics.length_temperature import *
from kuchka.units.thermodynamics.reciprocal_temperature import *
from kuchka.units.thermodynamics.specific_entropy import *
from kuchka.units.thermodynamics.specific_heat_capacity import *
from kuchka.units.thermodynamics.temperature_gradient import *
from kuchka.units.thermodinamics.thermal_conductance import *
from kuchka.units.thermodynamics.thermal_conductivity import *
from kuchka.units.thermodynamics.thermal_resistance import *

__all__: list[str] = []
__all__ += entropy.__all__
__all__ += heat_capacity.__all__
__all__ += heat_flux.__all__
__all__ += heating_rate.__all__
__all__ += length_temperature.__all__
__all__ += reciprocal_temperature.__all__
__all__ += temperature_gradient.__all__
__all__ += specific_entropy.__all__
__all__ += specific_heat_capacity.__all__
__all__ += thermal_conductance.__all__
__all__ += thermal_conductivity.__all__
__all__ += thermal_resistance.__all__
