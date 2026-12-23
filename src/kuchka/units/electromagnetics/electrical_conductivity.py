"""Electrical conductivity constructors: siemens per metre and per centimetre.

`ElectricalConductivity` is how readily a material carries current, σ: the conductance
between opposite faces of a cube of one metre.
Its canonical unit is the siemens per metre (`S/m`).
The module provides it with the siemens per centimetre and its milli and micro forms,
the units of water quality, electrolytes, and membranes, and with the metre per ohm
square millimetre of cable and wire tables:

>>> from kuchka import MicrosiemensPerCentimetre
>>> from kuchka import SiemensPerMetre
>>> seawater = SiemensPerMetre(5)
>>> tap_water = MicrosiemensPerCentimetre(500)

Metals conduct in tens of millions of siemens per metre, and the rest of the scale is
water and what is dissolved in it:

* microsiemens per centimetre (µS/cm) for water quality, from ultrapure water at a
  few hundredths of a µS/cm to drinking water at a few hundred;
* millisiemens per centimetre (mS/cm) for nutrient solutions, soil extracts, battery
  electrolytes, and body fluids, and in the same numbers as the decisiemens per metre
  of soil science;
* siemens per centimetre (S/cm) for solid electrolytes and fuel-cell membranes;
* metres per ohm square millimetre (m/(Ω·mm²)) for wire and cable tables, copper at
  56 to 58;
* siemens per metre (S/m) for seawater, tissue, and metals, and as the unit of SI
  calculations.

Examples
--------
A cathodic-protection anode feeds 0.2 A/m² into seawater of 5 S/m.
The field that drives that current in the water is the current density over the
conductivity, which is Ohm's law in its local form, `J = σE`:

>>> from kuchka import AmperePerSquareMetre
>>> from kuchka.units import MILLIVOLT_PER_METRE
>>> anode_current = AmperePerSquareMetre(0.2)
>>> (anode_current / seawater).to(MILLIVOLT_PER_METRE)
40 mV/m

A conductivity meter reports the conductance of its cell, and the conductivity follows
from the cell's shape.
A dip cell with plates of 1 cm² held 10 cm apart reads 5.5 nS in ultrapure water.
The area over the gap is a length, which turns a conductance into a conductivity:

>>> from kuchka import Centimetre
>>> from kuchka import Nanosiemens
>>> from kuchka import SquareCentimetre
>>> geometry_factor = SquareCentimetre(1) / Centimetre(10)
>>> reading = Nanosiemens(5.5)
>>> (reading / geometry_factor).to(MICROSIEMENS_PER_CENTIMETRE)
0.055 µS/cm

A conductivity stated as a percentage of the annealed copper standard, %IACS, is a
proportion of 58 MS/m, and the product with the standard is the conductivity in siemens
per metre:

>>> from kuchka import Percent
>>> annealed_copper = SiemensPerMetre(58_000_000)
>>> annealed_copper * Percent(101)
58580000 S/m

A conductance belongs to a conductor and a conductivity to its material, so the two
refuse to add:

>>> from kuchka import Siemens
>>> Siemens(1) + SiemensPerMetre(1)  # doctest: +ELLIPSIS
Traceback (most recent call last):
...
kuchka.errors.IncompatibleDimensionError: ...

Notes
-----
For a uniform conductor of length L and cross-section A, the conductance is
``G = σ A / L`` and the conductivity is ``σ = G L / A``.
The resistivity is the reciprocal, ``ρ = 1 / σ``, and `ElectricalResistivity` holds it
in ohm metres.
`ThermalConductivity` is the thermal counterpart, in watts per metre kelvin.

The conversions between the units are exact: 1 S/cm is 100 S/m, 1 mS/cm is 0.1 S/m,
and 1 µS/cm is 0.0001 S/m.
The conductivity of an electrolyte rises by about 2 % per kelvin, so a reading belongs
to a temperature, and 25 °C is the usual reference.
A metre per ohm square millimetre is 10⁶ S/m.
The annealed copper standard is 58 m/(Ω·mm²), which is 58 MS/m, at 20 °C, and a value
in %IACS is a `Proportion` of it, so no unit stands for %IACS.

Older water-quality reports write the unit as micromho per centimetre (``"umho/cm"``,
``"µmhos/cm"``), and the table reads those spellings.
`ELECTRICAL_CONDUCTIVITY_UNITS` maps symbols such as ``"S/m"``, ``"mS/cm"``, and
``"uS/cm"`` to their constructors, for boundary code that reads a unit from a
configuration file or an instrument report.

References
----------
BIPM, The International System of Units (SI Brochure), on derived units:
https://www.bipm.org/en/publications/si-brochure

See Also
--------
~kuchka.quantities.ElectricalResistivity
    The reciprocal of a conductivity.
~kuchka.quantities.Conductance
    A conductivity times a length is a conductance.
~kuchka.quantities.CurrentDensity
    A conductivity times a field strength is a current density.
~kuchka.quantities.ThermalConductivity
    How readily a material conducts heat.

"""  # noqa: RUF002 -- using the "sigma" and "rho" symbols.

from __future__ import annotations

from typing import TYPE_CHECKING

from kuchka.dimensions import ELECTRICAL_CONDUCTIVITY
from kuchka.internal import prefixes
from kuchka.internal import symbols
from kuchka.internal.prefixes import with_prefix
from kuchka.internal.unit_table import unit_table
from kuchka.quantities import ElectricalConductivity
from kuchka.quantities import UnitDef
from kuchka.units.electromagnetics.conductance import SIEMENS
from kuchka.units.electromagnetics.resistance import OHM
from kuchka.units.geometry.area import SQUARE_MILLIMETRE
from kuchka.units.length import CENTIMETRE
from kuchka.units.length import METRE

if TYPE_CHECKING:
    from collections.abc import Callable
    from collections.abc import Mapping

    from kuchka.numeric import Numeric

SIEMENS_PER_METRE = UnitDef(
    "siemens_per_metre",
    "S/m",
    1,
    ELECTRICAL_CONDUCTIVITY,
    aliases=("S m-1", "S·m-1", "S m^-1", "S·m^-1"),
)
SIEMENS_PER_METER = SIEMENS_PER_METRE
SIEMENS_PER_CENTIMETRE = UnitDef(
    "siemens_per_centimetre",
    "S/cm",
    SIEMENS.scale / CENTIMETRE.scale,
    ELECTRICAL_CONDUCTIVITY,
    aliases=("S cm-1", "S·cm-1", "S cm^-1", "S·cm^-1", "mho/cm", "mhos/cm"),
)
SIEMENS_PER_CENTIMETER = SIEMENS_PER_CENTIMETRE
METRE_PER_OHM_SQUARE_MILLIMETRE = UnitDef(
    "metre_per_ohm_square_millimetre",
    f"m/(Ω·mm{symbols.SUPERSCRIPT_TWO})",
    METRE.scale / (OHM.scale * SQUARE_MILLIMETRE.scale),
    ELECTRICAL_CONDUCTIVITY,
    aliases=(
        "m/(Ω mm2)",
        "m/(Ω·mm2)",
        "m/(Ω*mm2)",
        "m/(ohm mm2)",
        "m/(ohm·mm2)",
        "m/(ohm*mm2)",
    ),
)
METER_PER_OHM_SQUARE_MILLIMETER = METRE_PER_OHM_SQUARE_MILLIMETRE
MILLISIEMENS_PER_CENTIMETRE = with_prefix(prefixes.MILLI, SIEMENS_PER_CENTIMETRE)
MILLISIEMENS_PER_CENTIMETER = MILLISIEMENS_PER_CENTIMETRE
MICROSIEMENS_PER_CENTIMETRE = with_prefix(prefixes.MICRO, SIEMENS_PER_CENTIMETRE)
MICROSIEMENS_PER_CENTIMETER = MICROSIEMENS_PER_CENTIMETRE

ElectricalConductivity.canonical_unit = SIEMENS_PER_METRE


def SiemensPerMetre(value: Numeric) -> ElectricalConductivity:
    """Construct an ElectricalConductivity from a magnitude in siemens per metre.

    Parameters
    ----------
    value : Numeric
        Conductivity magnitude in siemens per metre.

    Returns
    -------
    ElectricalConductivity
        ElectricalConductivity represented in siemens per metre.

    Examples
    --------
    Seawater at 25 °C and a salinity of 35 conducts about 5 S/m:

    >>> seawater = SiemensPerMetre(5)
    >>> seawater
    5 S/m

    Marine sensors and water-quality reports quote the same reading in millisiemens per
    centimetre:

    >>> from kuchka.units import MILLISIEMENS_PER_CENTIMETRE
    >>> seawater.to(MILLISIEMENS_PER_CENTIMETRE)
    50 mS/cm

    A conductivity times a field strength is a current density.
    In a field of 40 mV/m, seawater carries:

    >>> from kuchka import MillivoltPerMetre
    >>> seawater * MillivoltPerMetre(40)
    0.2 A/m²

    """
    return ElectricalConductivity.of(value, SIEMENS_PER_METRE)


SiemensPerMeter = SiemensPerMetre


def SiemensPerCentimetre(value: Numeric) -> ElectricalConductivity:
    """Construct an ElectricalConductivity from a magnitude in siemens per centimetre.

    Parameters
    ----------
    value : Numeric
        Conductivity magnitude in siemens per centimetre.

    Returns
    -------
    ElectricalConductivity
        ElectricalConductivity represented in siemens per centimetre.

    Examples
    --------
    A fully hydrated perfluorosulfonic-acid membrane, the electrolyte of a hydrogen fuel
    cell, conducts protons at about 0.1 S/cm at 80 °C:

    >>> membrane = SiemensPerCentimetre(0.1)
    >>> membrane
    0.1 S/cm

    A siemens per centimetre is a hundred siemens per metre:

    >>> SiemensPerCentimetre(1) == SiemensPerMetre(100)
    True

    That membrane is 50 µm thick and 25 cm² in area.
    Its conductance through the thickness is the conductivity times the area over the
    thickness, and the resistance is the reciprocal:

    >>> from kuchka import Micrometre
    >>> from kuchka import SquareCentimetre
    >>> from kuchka.units import MILLIOHM
    >>> geometry_factor = SquareCentimetre(25) / Micrometre(50)
    >>> conductance = membrane * geometry_factor
    >>> conductance
    500 S
    >>> (1 / conductance).to(MILLIOHM)
    2 mΩ

    """
    return ElectricalConductivity.of(value, SIEMENS_PER_CENTIMETRE)


SiemensPerCentimeter = SiemensPerCentimetre


def MetrePerOhmSquareMillimetre(value: Numeric) -> ElectricalConductivity:
    """Construct an ElectricalConductivity from a magnitude in metres per ohm mm².

    Parameters
    ----------
    value : Numeric
        Conductivity magnitude in metres per ohm square millimetre.

    Returns
    -------
    ElectricalConductivity
        ElectricalConductivity represented in metres per ohm square millimetre.

    Examples
    --------
    Electrical-installation tables give the length of a wire of 1 mm² that has a
    resistance of 1 Ω, which is about 56 m/(Ω·mm²) for copper and 35 for aluminium:

    >>> copper = MetrePerOhmSquareMillimetre(56)
    >>> copper
    56 m/(Ω·mm²)

    A metre per ohm square millimetre is a million siemens per metre:

    >>> from kuchka.units import SIEMENS_PER_METRE
    >>> copper.to(SIEMENS_PER_METRE)
    56000000 S/m

    The annealed copper standard is 58 m/(Ω·mm²), and a value in %IACS is a proportion
    of it:

    >>> from kuchka import Percent
    >>> alloy = MetrePerOhmSquareMillimetre(58) * Percent(101)
    >>> alloy.to(METRE_PER_OHM_SQUARE_MILLIMETRE)
    58.58 m/(Ω·mm²)

    """
    return ElectricalConductivity.of(value, METRE_PER_OHM_SQUARE_MILLIMETRE)


MeterPerOhmSquareMillimeter = MetrePerOhmSquareMillimetre


MeterPerOhmSquareMillimetre = MetrePerOhmSquareMillimetre


def MillisiemensPerCentimetre(value: Numeric) -> ElectricalConductivity:
    """Construct an ElectricalConductivity from a magnitude in millisiemens per cm.

    Parameters
    ----------
    value : Numeric
        Conductivity magnitude in millisiemens per centimetre.

    Returns
    -------
    ElectricalConductivity
        ElectricalConductivity represented in millisiemens per centimetre.

    Examples
    --------
    A lithium-ion cell uses an electrolyte of 1 mol/L lithium hexafluorophosphate in
    organic carbonates, which conducts about 10 mS/cm at room temperature:

    >>> electrolyte = MillisiemensPerCentimetre(10)
    >>> electrolyte
    10 mS/cm

    Soil scientists report an extract in decisiemens per metre, which is the same number
    as in millisiemens per centimetre.
    A reading of 4 mS/cm, the usual threshold of a saline soil, is 0.4 S/m:

    >>> from kuchka.units import SIEMENS_PER_METRE
    >>> MillisiemensPerCentimetre(4).to(SIEMENS_PER_METRE)
    0.4 S/m

    """
    return ElectricalConductivity.of(value, MILLISIEMENS_PER_CENTIMETRE)


MillisiemensPerCentimeter = MillisiemensPerCentimetre


def MicrosiemensPerCentimetre(value: Numeric) -> ElectricalConductivity:
    """Construct an ElectricalConductivity from a magnitude in microsiemens per cm.

    Parameters
    ----------
    value : Numeric
        Conductivity magnitude in microsiemens per centimetre.

    Returns
    -------
    ElectricalConductivity
        ElectricalConductivity represented in microsiemens per centimetre.

    Examples
    --------
    A potassium chloride solution of 0.01 mol/L is a standard for calibrating a
    conductivity probe, and conducts 1413 µS/cm at 25 °C:

    >>> standard = MicrosiemensPerCentimetre(1413)
    >>> standard
    1413 µS/cm

    The same standard in siemens per metre:

    >>> from kuchka.units import SIEMENS_PER_METRE
    >>> standard.to(SIEMENS_PER_METRE)
    0.1413 S/m

    An older report writes the unit as micromhos per centimetre, and the reading is read
    as the same unit:

    >>> from kuchka import ElectricalConductivity
    >>> from kuchka import parse
    >>> parse("250 umhos/cm", ElectricalConductivity)
    250 µS/cm

    """
    return ElectricalConductivity.of(value, MICROSIEMENS_PER_CENTIMETRE)


MicrosiemensPerCentimeter = MicrosiemensPerCentimetre


ELECTRICAL_CONDUCTIVITY_UNITS: Mapping[
    str, Callable[[Numeric], ElectricalConductivity]
] = unit_table(
    "ELECTRICAL_CONDUCTIVITY_UNITS",
    {
        SIEMENS_PER_METRE: SiemensPerMetre,
        METRE_PER_OHM_SQUARE_MILLIMETRE: MetrePerOhmSquareMillimetre,
        SIEMENS_PER_CENTIMETRE: SiemensPerCentimetre,
        MILLISIEMENS_PER_CENTIMETRE: MillisiemensPerCentimetre,
        MICROSIEMENS_PER_CENTIMETRE: MicrosiemensPerCentimetre,
    },
)

ELECTRICAL_CONDUCTIVITY_LADDERS: tuple[tuple[UnitDef, ...], ...] = (
    (
        MICROSIEMENS_PER_CENTIMETRE,
        MILLISIEMENS_PER_CENTIMETRE,
        SIEMENS_PER_CENTIMETRE,
    ),
)
"""The run of units `auto_scale` moves an electrical conductivity along.

The run is the siemens per centimetre and its prefixed forms, smallest first.
"""

__all__ = [
    "ELECTRICAL_CONDUCTIVITY_LADDERS",
    "ELECTRICAL_CONDUCTIVITY_UNITS",
    "METER_PER_OHM_SQUARE_MILLIMETER",
    "METRE_PER_OHM_SQUARE_MILLIMETRE",
    "MICROSIEMENS_PER_CENTIMETER",
    "MICROSIEMENS_PER_CENTIMETRE",
    "MILLISIEMENS_PER_CENTIMETER",
    "MILLISIEMENS_PER_CENTIMETRE",
    "SIEMENS_PER_CENTIMETER",
    "SIEMENS_PER_CENTIMETRE",
    "SIEMENS_PER_METER",
    "SIEMENS_PER_METRE",
    "MeterPerOhmSquareMillimeter",
    "MeterPerOhmSquareMillimetre",
    "MetrePerOhmSquareMillimetre",
    "MicrosiemensPerCentimeter",
    "MicrosiemensPerCentimetre",
    "MillisiemensPerCentimeter",
    "MillisiemensPerCentimetre",
    "SiemensPerCentimeter",
    "SiemensPerCentimetre",
    "SiemensPerMeter",
    "SiemensPerMetre",
]
