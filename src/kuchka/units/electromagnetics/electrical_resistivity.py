"""Electrical resistivity constructors: ohm metres and ohm centimetres.

`ElectricalResistivity` is how strongly a material opposes current, ρ: the resistance
between opposite faces of a cube of one metre.
Its canonical unit is the ohm metre (`Ω·m`).
The module provides it with the ohm centimetre and its micro, milli, kilo, and mega
forms, the units of metals, semiconductors, and water, and with the ohm square
millimetre per metre of cable and wire tables:

>>> from kuchka import MegaohmCentimetre
>>> from kuchka import MicroohmCentimetre
>>> from kuchka import OhmMetre
>>> topsoil = OhmMetre(100)
>>> copper = MicroohmCentimetre(1.68)
>>> ultrapure_water = MegaohmCentimetre(18.2)

The scale runs from the metals to the insulators, and each field has its own unit:

* microohm centimetres (µΩ·cm) for metals and alloys, copper at under 2 and a
  nickel-chromium heating wire at about 110;
* milliohm centimetres (mΩ·cm) for heavily doped silicon and transparent conducting
  oxides;
* ohm centimetres (Ω·cm) for silicon wafers, at a few ohm centimetres for a standard
  wafer;
* kiloohm centimetres (kΩ·cm) for high-resistivity silicon of radio-frequency devices
  and detectors;
* megaohm centimetres (MΩ·cm) for the purity of laboratory water, at 18.2 for the
  purest grade at 25 °C;
* ohm square millimetres per metre (Ω·mm²/m) for wire and cable tables, copper at
  0.0168 and constantan at 0.49;
* ohm metres (Ω·m) for soil, rock, and seawater in geophysics and earthing design, and
  as the unit of SI calculations.

Examples
--------
A workshop is fed through 50 m of copper cable of 2.5 mm².
The resistance of a conductor is the resistivity over the cross-section per length,
and the cross-section over the length is a length:

>>> from kuchka import Ampere
>>> from kuchka import Metre
>>> from kuchka import SquareMillimetre
>>> from kuchka.units import VOLT
>>> geometry_factor = SquareMillimetre(2.5) / Metre(50)
>>> wire = copper / geometry_factor
>>> wire
0.336 Ω

Out and back, the cable has twice that resistance, and at 10 A it drops:

>>> (wire * 2 * Ampere(10)).to(VOLT)
6.72 V

A nickel-chromium wire of 0.5 mm² and 2 m measures 4.4 Ω.
A resistance times the cross-section over the length is a resistivity:

>>> from kuchka import Ohm
>>> sample = Ohm(4.4) * (SquareMillimetre(0.5) / Metre(2))
>>> sample.to(MICROOHM_CENTIMETRE)
110 µΩ·cm

Soil with a resistivity of 100 Ω·m carries a fault current whose density near a
grounding rod is 5 A/m².
The field in the soil is the resistivity times the current density, which is Ohm's law
in its local form, `E = ρJ`, and across a stride of 0.8 m it is a voltage:

>>> from kuchka import AmperePerSquareMetre
>>> field = topsoil * AmperePerSquareMetre(5)
>>> field
500 V/m
>>> field * Metre(0.8)
400 V

The resistivity of water is the reciprocal of its conductivity.
Water that reads 10 MΩ·cm conducts 0.1 µS/cm:

>>> from kuchka.units import MICROSIEMENS_PER_CENTIMETRE
>>> (1 / MegaohmCentimetre(10)).to(MICROSIEMENS_PER_CENTIMETRE)
0.1 µS/cm

A resistance belongs to a conductor and a resistivity to its material, so the two
refuse to add:

>>> Ohm(1) + OhmMetre(1)  # doctest: +ELLIPSIS
Traceback (most recent call last):
...
kuchka.errors.IncompatibleDimensionError: ...

Notes
-----
For a uniform conductor of length L and cross-section A, the resistance is
``R = ρ L / A`` and the resistivity is ``ρ = R A / L``.
The conductivity is the reciprocal, ``σ = 1 / ρ``, and `ElectricalConductivity` holds
it in siemens per metre.

The conversions between the units are exact: 1 Ω·cm is 0.01 Ω·m, 1 µΩ·cm is 10⁻⁸ Ω·m,
and 1 MΩ·cm is 10⁴ Ω·m.
An ohm square millimetre per metre is 10⁻⁶ Ω·m, so copper at 0.0168 Ω·mm²/m is
1.68 µΩ·cm.
The resistivity of a metal rises with temperature, by about 0.4 % per kelvin for
copper, so a value belongs to a temperature, and 20 °C is the usual reference for
metals.
The 1.68 µΩ·cm used above is that of pure copper at 20 °C.

`ELECTRICAL_RESISTIVITY_UNITS` maps symbols such as ``"Ω·m"``, ``"ohm cm"``, and
``"uΩ-cm"`` to their constructors, for boundary code that reads a unit from a
configuration file, a datasheet, or an instrument report.

References
----------
BIPM, The International System of Units (SI Brochure), on derived units:
https://www.bipm.org/en/publications/si-brochure

See Also
--------
~kuchka.quantities.ElectricalConductivity
    The reciprocal of a resistivity.
~kuchka.quantities.Resistance
    A resistivity over a length is a resistance.
~kuchka.quantities.CurrentDensity
    A resistivity times a current density is a field strength.

"""  # noqa: RUF002 -- using the "sigma" and "rho" symbols.

from __future__ import annotations

from typing import TYPE_CHECKING

from kuchka.dimensions import ELECTRICAL_RESISTIVITY
from kuchka.internal import prefixes
from kuchka.internal import symbols
from kuchka.internal.prefixes import with_prefix
from kuchka.internal.unit_table import unit_table
from kuchka.quantities import ElectricalResistivity
from kuchka.quantities import UnitDef
from kuchka.units.electromagnetics.resistance import OHM
from kuchka.units.geometry.area import SQUARE_MILLIMETRE
from kuchka.units.length import CENTIMETRE
from kuchka.units.length import METRE

if TYPE_CHECKING:
    from collections.abc import Callable
    from collections.abc import Mapping

    from kuchka.numeric import Numeric

OHM_METRE = UnitDef(
    "ohm_metre",
    "Ω·m",
    1,
    ELECTRICAL_RESISTIVITY,
    aliases=("Ω m", "Ω*m", "Ω-m", "Ωm", "ohm m", "ohm-m", "ohm·m", "ohm*m"),
)
OHM_METER = OHM_METRE
OHM_CENTIMETRE = UnitDef(
    "ohm_centimetre",
    "Ω·cm",
    OHM.scale * CENTIMETRE.scale,
    ELECTRICAL_RESISTIVITY,
    aliases=("Ω cm", "Ω*cm", "Ω-cm", "Ωcm", "ohm cm", "ohm-cm", "ohm·cm", "ohm*cm"),
)
OHM_CENTIMETER = OHM_CENTIMETRE
OHM_SQUARE_MILLIMETRE_PER_METRE = UnitDef(
    "ohm_square_millimetre_per_metre",
    f"Ω·mm{symbols.SUPERSCRIPT_TWO}/m",
    OHM.scale * SQUARE_MILLIMETRE.scale / METRE.scale,
    ELECTRICAL_RESISTIVITY,
    aliases=(
        "Ω mm2/m",
        "Ω·mm2/m",
        "Ω*mm2/m",
        "Ω mm^2/m",
        "Ωmm2/m",
        "ohm mm2/m",
        "ohm·mm2/m",
        "ohm*mm2/m",
        "ohm mm^2/m",
    ),
)
OHM_SQUARE_MILLIMETER_PER_METER = OHM_SQUARE_MILLIMETRE_PER_METRE
MICROOHM_CENTIMETRE = with_prefix(prefixes.MICRO, OHM_CENTIMETRE)
MICROOHM_CENTIMETER = MICROOHM_CENTIMETRE
MILLIOHM_CENTIMETRE = with_prefix(prefixes.MILLI, OHM_CENTIMETRE)
MILLIOHM_CENTIMETER = MILLIOHM_CENTIMETRE
KILOOHM_CENTIMETRE = with_prefix(prefixes.KILO, OHM_CENTIMETRE)
KILOOHM_CENTIMETER = KILOOHM_CENTIMETRE
MEGAOHM_CENTIMETRE = with_prefix(
    prefixes.MEGA,
    OHM_CENTIMETRE,
    words=("megohm centimetre", "megohm centimeter", "megohm-cm", "megohm cm"),
)
MEGAOHM_CENTIMETER = MEGAOHM_CENTIMETRE

ElectricalResistivity.canonical_unit = OHM_METRE


def OhmMetre(value: Numeric) -> ElectricalResistivity:
    """Construct an ElectricalResistivity from a magnitude in ohm metres.

    Parameters
    ----------
    value : Numeric
        Resistivity magnitude in ohm metres.

    Returns
    -------
    ElectricalResistivity
        ElectricalResistivity represented in ohm metres.

    Examples
    --------
    Moist topsoil has a resistivity of about 100 Ω·m, which a geophysicist measures
    with four electrodes and an earthing designer needs for a grounding grid:

    >>> topsoil = OhmMetre(100)
    >>> topsoil
    100 Ω·m

    Seawater, at 5 S/m, has a resistivity of 0.2 Ω·m:

    >>> from kuchka import SiemensPerMetre
    >>> 1 / SiemensPerMetre(5)
    0.2 Ω·m

    The same topsoil in ohm centimetres is ten thousand:

    >>> from kuchka.units import OHM_CENTIMETRE
    >>> topsoil.to(OHM_CENTIMETRE)
    10000 Ω·cm

    """
    return ElectricalResistivity.of(value, OHM_METRE)


OhmMeter = OhmMetre


def OhmCentimetre(value: Numeric) -> ElectricalResistivity:
    """Construct an ElectricalResistivity from a magnitude in ohm centimetres.

    Parameters
    ----------
    value : Numeric
        Resistivity magnitude in ohm centimetres.

    Returns
    -------
    ElectricalResistivity
        ElectricalResistivity represented in ohm centimetres.

    Examples
    --------
    A p-type silicon wafer for CMOS circuits is specified at 10 Ω·cm:

    >>> wafer = OhmCentimetre(10)
    >>> wafer
    10 Ω·cm

    A photodiode chip of 1 cm², cut from a substrate 500 µm thick, has a series
    resistance through the bulk of the resistivity over the area per thickness:

    >>> from kuchka import Micrometre
    >>> from kuchka import SquareCentimetre
    >>> geometry_factor = SquareCentimetre(1) / Micrometre(500)
    >>> wafer / geometry_factor
    0.5 Ω

    A wafer of 10 Ω·cm is 0.1 Ω·m:

    >>> from kuchka import OhmMetre
    >>> wafer == OhmMetre(0.1)
    True

    """
    return ElectricalResistivity.of(value, OHM_CENTIMETRE)


OhmCentimeter = OhmCentimetre


def OhmSquareMillimetrePerMetre(value: Numeric) -> ElectricalResistivity:
    """Construct an ElectricalResistivity from a magnitude in ohm mm² per metre.

    Parameters
    ----------
    value : Numeric
        Resistivity magnitude in ohm square millimetres per metre.

    Returns
    -------
    ElectricalResistivity
        ElectricalResistivity represented in ohm square millimetres per metre.

    Examples
    --------
    Wire tables give the resistance of one metre of wire with a cross-section of one
    square millimetre, which is 0.0168 Ω·mm²/m for copper and 0.49 for constantan, the
    alloy of precision resistors:

    >>> constantan = OhmSquareMillimetrePerMetre(0.49)
    >>> constantan
    0.49 Ω·mm²/m

    A coil of 100 m of constantan wire of 0.5 mm² has the resistivity over the
    cross-section per length, times the length:

    >>> from kuchka import Metre
    >>> from kuchka import SquareMillimetre
    >>> constantan / SquareMillimetre(0.5) * Metre(100)
    98 Ω

    The same alloy in microohm centimetres is 49:

    >>> from kuchka.units import MICROOHM_CENTIMETRE
    >>> constantan.to(MICROOHM_CENTIMETRE)
    49 µΩ·cm

    """
    return ElectricalResistivity.of(value, OHM_SQUARE_MILLIMETRE_PER_METRE)


OhmSquareMillimeterPerMeter = OhmSquareMillimetrePerMetre


OhmSquareMillimetrePerMeter = OhmSquareMillimetrePerMetre


def MicroohmCentimetre(value: Numeric) -> ElectricalResistivity:
    """Construct an ElectricalResistivity from a magnitude in microohm centimetres.

    Parameters
    ----------
    value : Numeric
        Resistivity magnitude in microohm centimetres.

    Returns
    -------
    ElectricalResistivity
        ElectricalResistivity represented in microohm centimetres.

    Examples
    --------
    Copper at 20 °C has a resistivity of 1.68 µΩ·cm, and aluminium of 2.65 µΩ·cm:

    >>> copper = MicroohmCentimetre(1.68)
    >>> aluminium = MicroohmCentimetre(2.65)
    >>> copper
    1.68 µΩ·cm

    For the same resistance, a conductor of aluminium needs a larger cross-section than
    one of copper, in the ratio of the resistivities:

    >>> from kuchka.units import PERCENT
    >>> f"{(aluminium / copper).to(PERCENT):.0f}"
    '158 %'

    A table of SI values gives copper in ohm metres:

    >>> from kuchka.units import OHM_METRE
    >>> copper.to(OHM_METRE)
    0.0000000168 Ω·m

    """
    return ElectricalResistivity.of(value, MICROOHM_CENTIMETRE)


MicroohmCentimeter = MicroohmCentimetre


def MilliohmCentimetre(value: Numeric) -> ElectricalResistivity:
    """Construct an ElectricalResistivity from a magnitude in milliohm centimetres.

    Parameters
    ----------
    value : Numeric
        Resistivity magnitude in milliohm centimetres.

    Returns
    -------
    ElectricalResistivity
        ElectricalResistivity represented in milliohm centimetres.

    Examples
    --------
    Indium tin oxide, the transparent conductor of displays and touch screens, has a
    resistivity of about 0.15 mΩ·cm:

    >>> ito = MilliohmCentimetre(0.15)
    >>> ito
    0.15 mΩ·cm

    A film of 150 nm has a sheet resistance of the resistivity over the thickness,
    which is 10 Ω per square:

    >>> from kuchka import Nanometre
    >>> from kuchka.units import OHM
    >>> (ito / Nanometre(150)).to(OHM)
    10 Ω

    """
    return ElectricalResistivity.of(value, MILLIOHM_CENTIMETRE)


MilliohmCentimeter = MilliohmCentimetre


def KiloohmCentimetre(value: Numeric) -> ElectricalResistivity:
    """Construct an ElectricalResistivity from a magnitude in kiloohm centimetres.

    Parameters
    ----------
    value : Numeric
        Resistivity magnitude in kiloohm centimetres.

    Returns
    -------
    ElectricalResistivity
        ElectricalResistivity represented in kiloohm centimetres.

    Examples
    --------
    High-resistivity silicon for radio-frequency circuits and particle detectors starts
    at about 1 kΩ·cm, and a detector grade reaches 5 kΩ·cm:

    >>> detector_grade = KiloohmCentimetre(5)
    >>> detector_grade
    5 kΩ·cm

    Its conductivity, the reciprocal, is 200 µS/cm:

    >>> from kuchka.units import MICROSIEMENS_PER_CENTIMETRE
    >>> (1 / detector_grade).to(MICROSIEMENS_PER_CENTIMETRE)
    200 µS/cm

    """
    return ElectricalResistivity.of(value, KILOOHM_CENTIMETRE)


KiloohmCentimeter = KiloohmCentimetre


def MegaohmCentimetre(value: Numeric) -> ElectricalResistivity:
    """Construct an ElectricalResistivity from a magnitude in megaohm centimetres.

    Parameters
    ----------
    value : Numeric
        Resistivity magnitude in megaohm centimetres.

    Returns
    -------
    ElectricalResistivity
        ElectricalResistivity represented in megaohm centimetres.

    Examples
    --------
    Laboratory water of the purest grade has a resistivity of 18.2 MΩ·cm at 25 °C, and
    a deionizer cartridge is replaced when the water at its outlet falls below 10:

    >>> outlet = MegaohmCentimetre(18.2)
    >>> outlet
    18.2 MΩ·cm

    A resistivity monitor reads a text from a sensor board, in the notation of the
    water-treatment industry:

    >>> from kuchka import ElectricalResistivity
    >>> from kuchka import parse
    >>> parse("17.9 megohm-cm", ElectricalResistivity)
    17.9 MΩ·cm

    """
    return ElectricalResistivity.of(value, MEGAOHM_CENTIMETRE)


MegaohmCentimeter = MegaohmCentimetre


ELECTRICAL_RESISTIVITY_UNITS: Mapping[
    str, Callable[[Numeric], ElectricalResistivity]
] = unit_table(
    "ELECTRICAL_RESISTIVITY_UNITS",
    {
        OHM_METRE: OhmMetre,
        OHM_CENTIMETRE: OhmCentimetre,
        OHM_SQUARE_MILLIMETRE_PER_METRE: OhmSquareMillimetrePerMetre,
        MICROOHM_CENTIMETRE: MicroohmCentimetre,
        MILLIOHM_CENTIMETRE: MilliohmCentimetre,
        KILOOHM_CENTIMETRE: KiloohmCentimetre,
        MEGAOHM_CENTIMETRE: MegaohmCentimetre,
    },
)

ELECTRICAL_RESISTIVITY_LADDERS: tuple[tuple[UnitDef, ...], ...] = (
    (
        MICROOHM_CENTIMETRE,
        MILLIOHM_CENTIMETRE,
        OHM_CENTIMETRE,
        KILOOHM_CENTIMETRE,
        MEGAOHM_CENTIMETRE,
    ),
)
"""The run of units `auto_scale` moves an electrical resistivity along.

The run is the ohm centimetre and its prefixed forms, smallest first.
"""

__all__ = [
    "ELECTRICAL_RESISTIVITY_LADDERS",
    "ELECTRICAL_RESISTIVITY_UNITS",
    "KILOOHM_CENTIMETER",
    "KILOOHM_CENTIMETRE",
    "MEGAOHM_CENTIMETER",
    "MEGAOHM_CENTIMETRE",
    "MICROOHM_CENTIMETER",
    "MICROOHM_CENTIMETRE",
    "MILLIOHM_CENTIMETER",
    "MILLIOHM_CENTIMETRE",
    "OHM_CENTIMETER",
    "OHM_CENTIMETRE",
    "OHM_METER",
    "OHM_METRE",
    "OHM_SQUARE_MILLIMETER_PER_METER",
    "OHM_SQUARE_MILLIMETRE_PER_METRE",
    "KiloohmCentimeter",
    "KiloohmCentimetre",
    "MegaohmCentimeter",
    "MegaohmCentimetre",
    "MicroohmCentimeter",
    "MicroohmCentimetre",
    "MilliohmCentimeter",
    "MilliohmCentimetre",
    "OhmCentimeter",
    "OhmCentimetre",
    "OhmMeter",
    "OhmMetre",
    "OhmSquareMillimeterPerMeter",
    "OhmSquareMillimetrePerMeter",
    "OhmSquareMillimetrePerMetre",
]
