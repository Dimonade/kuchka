"""Resistance per length constructors: ohms per metre, kilometre, and kft.

`ResistancePerLength` is the resistance of a conductor for each unit of its length, the
figure of cable datasheets, wire tables, busbars, and printed traces.
Its canonical unit is the ohm per metre (`Ω/m`).
The module also provides the ohm per kilometre used by cable datasheets, the ohm per
thousand feet (kft) used by US wire tables, and the micro, milli, and kilo forms of the
ohm per metre:

>>> from kuchka import MilliohmPerMetre
>>> from kuchka import OhmPerKilometre
>>> from kuchka import OhmPerMetre
>>> from kuchka import OhmPerKft
>>> heating_wire = OhmPerMetre(2.2)
>>> mains_cable = MilliohmPerMetre(6.72)
>>> data_cable = OhmPerKilometre(93.8)
>>> awg_wire_table_value = OhmPerKft(1.59)

The scale follows the size of the conductor:

* microohms per metre (µΩ/m) for busbars and heavy conductors;
* milliohms per metre (mΩ/m) for power cables, the same numbers as the ohms per
  kilometre (Ω/km) in which their datasheets list them;
* ohms per metre (Ω/m) for resistance wires, heating elements, and printed traces, and
  as the unit of SI calculations;
* kiloohms per metre (kΩ/m) for resistive yarns and sensing cords.

Examples
--------
Copper of 1.68 µΩ·cm in a cable of 2.5 mm²: the resistivity over the cross-section is
the resistance per length.
A datasheet lists it per kilometre:

>>> from kuchka import MicroohmCentimetre
>>> from kuchka import SquareMillimetre
>>> from kuchka.units import OHM_PER_KILOMETRE
>>> cable = MicroohmCentimetre(1.68) / SquareMillimetre(2.5)
>>> cable
0.00672 Ω/m
>>> cable.to(OHM_PER_KILOMETRE)
6.72 Ω/km

The resistance of a run is the resistance per length times its length, and a current
drops a voltage along each metre of it:

>>> from kuchka import Ampere
>>> from kuchka import Metre
>>> from kuchka.units import MILLIVOLT_PER_METRE
>>> cable * Metre(50)
0.336 Ω
>>> (cable * Ampere(16)).to(MILLIVOLT_PER_METRE)
107.52 mV/m

A nickel-chromium wire of 2 m measures 4.4 Ω.
A resistance over the length is a resistance per length, and times the cross-section of
0.5 mm² it is the resistivity of the alloy:

>>> from kuchka import Ohm
>>> from kuchka.units import MICROOHM_CENTIMETRE
>>> wire = Ohm(4.4) / Metre(2)
>>> wire
2.2 Ω/m
>>> (wire * SquareMillimetre(0.5)).to(MICROOHM_CENTIMETRE)
110 µΩ·cm

A resistance belongs to a conductor and a resistance per length to each metre of it, so
the two refuse to add:

>>> Ohm(1) + OhmPerMetre(1)  # doctest: +ELLIPSIS
Traceback (most recent call last):
...
kuchka.errors.IncompatibleDimensionError: ...

Notes
-----
The conversions between the units are exact: 1 Ω/km is 1 mΩ/m, and 1 Ω/m is
1000 Ω/km.
The resistance per length of a metal conductor rises with temperature like its
resistivity, by about 0.4 % per kelvin for copper, so a value belongs to a
temperature, and 20 °C is the usual reference.

`RESISTANCE_PER_LENGTH_UNITS` maps symbols such as ``"Ω/m"``, ``"mohm/m"``,
``"ohm/km"``, ``"Ω/kft"``, and ``"Ω/1000ft"`` to their constructors, for boundary
code that reads a unit from a datasheet or an instrument report.

References
----------
BIPM, The International System of Units (SI Brochure), on derived units:
https://www.bipm.org/en/publications/si-brochure

See Also
--------
~kuchka.quantities.ElectricalResistivity
    A resistivity over an area is a resistance per length.
~kuchka.quantities.Resistance
    A resistance per length times a length is a resistance.
~kuchka.quantities.ElectricFieldStrength
    A resistance per length times a current is a field strength.

"""

from __future__ import annotations

from fractions import Fraction
from typing import TYPE_CHECKING

from kuchka.dimensions import RESISTANCE_PER_LENGTH
from kuchka.internal import prefixes
from kuchka.internal import symbols
from kuchka.internal.prefixes import with_prefix
from kuchka.internal.unit_table import unit_table
from kuchka.quantities import ResistancePerLength
from kuchka.quantities import UnitDef
from kuchka.units.electromagnetics.resistance import OHM
from kuchka.units.length import FOOT
from kuchka.units.length import KILOMETRE
from kuchka.units.length import METRE

if TYPE_CHECKING:
    from collections.abc import Callable
    from collections.abc import Mapping

    from kuchka.numeric import Numeric

OHM_PER_METRE = UnitDef(
    "ohm_per_metre",
    "Ω/m",
    OHM.scale / METRE.scale,
    RESISTANCE_PER_LENGTH,
    aliases=("ohm/m", "Ω m-1", "Ω·m-1", "Ω m^-1", "Ω·m^-1"),
)
OHM_PER_METER = OHM_PER_METRE
OHM_PER_KILOMETRE = UnitDef(
    "ohm_per_kilometre",
    "Ω/km",
    OHM.scale / KILOMETRE.scale,
    RESISTANCE_PER_LENGTH,
    aliases=("ohm/km", "Ω km-1", "Ω·km-1", "Ω km^-1", "Ω·km^-1"),
)
OHM_PER_KILOMETER = OHM_PER_KILOMETRE
OHM_PER_THOUSAND_FEET = UnitDef(
    "ohm_per_thousand_feet",
    f"{symbols.OMEGA}/kft",
    Fraction(1, 1000) / FOOT.scale,
    RESISTANCE_PER_LENGTH,
    aliases=(
        "Ω/1000ft",
        "Ω/1000 ft",
        "ohm/1000ft",
        "ohm/1000 ft",
        "ohm/kft",
    ),
    words=("ohm per 1000 feet", "ohm per thousand feet", "ohm per kft"),
)
OHM_PER_KFT = OHM_PER_THOUSAND_FEET
MICROOHM_PER_METRE = with_prefix(prefixes.MICRO, OHM_PER_METRE)
MICROOHM_PER_METER = MICROOHM_PER_METRE
MILLIOHM_PER_METRE = with_prefix(prefixes.MILLI, OHM_PER_METRE)
MILLIOHM_PER_METER = MILLIOHM_PER_METRE
KILOOHM_PER_METRE = with_prefix(prefixes.KILO, OHM_PER_METRE)
KILOOHM_PER_METER = KILOOHM_PER_METRE

ResistancePerLength.canonical_unit = OHM_PER_METRE


def OhmPerMetre(value: Numeric) -> ResistancePerLength:
    """Construct a ResistancePerLength from a magnitude in ohms per metre.

    Parameters
    ----------
    value : Numeric
        Resistance per length magnitude in ohms per metre.

    Returns
    -------
    ResistancePerLength
        ResistancePerLength represented in ohms per metre.

    Examples
    --------
    Nickel-chromium resistance wire of 0.5 mm² has about 2.2 Ω/m, and a heating element
    is cut to the length that gives the resistance it needs:

    >>> wire = OhmPerMetre(2.2)
    >>> wire
    2.2 Ω/m

    A coil of 10 Ω takes a length of wire, the resistance over the resistance per
    length:

    >>> from kuchka import Ohm
    >>> Ohm(10) / wire
    4.545454545454545454545454545 m

    The same wire per kilometre is a thousand times that:

    >>> from kuchka.units import OHM_PER_KILOMETRE
    >>> wire.to(OHM_PER_KILOMETRE)
    2200 Ω/km

    """
    return ResistancePerLength.of(value, OHM_PER_METRE)


OhmPerMeter = OhmPerMetre


def OhmPerKilometre(value: Numeric) -> ResistancePerLength:
    """Construct a ResistancePerLength from a magnitude in ohms per kilometre.

    Parameters
    ----------
    value : Numeric
        Resistance per length magnitude in ohms per kilometre.

    Returns
    -------
    ResistancePerLength
        ResistancePerLength represented in ohms per kilometre.

    Examples
    --------
    A category 6 data cable of 0.57 mm wire has at most 93.8 Ω/km of conductor
    resistance, the limit of 9.38 Ω for a channel of 100 m:

    >>> data_cable = OhmPerKilometre(93.8)
    >>> data_cable
    93.8 Ω/km

    >>> from kuchka import Metre
    >>> data_cable * Metre(100)
    9.38 Ω

    A power cable of 2.5 mm² stranded copper is listed at about 7.4 Ω/km, the same
    number as in milliohms per metre:

    >>> from kuchka.units import MILLIOHM_PER_METRE
    >>> OhmPerKilometre(7.4).to(MILLIOHM_PER_METRE)
    7.4 mΩ/m

    """
    return ResistancePerLength.of(value, OHM_PER_KILOMETRE)


OhmPerKilometer = OhmPerKilometre


def MicroohmPerMetre(value: Numeric) -> ResistancePerLength:
    """Construct a ResistancePerLength from a magnitude in microohms per metre.

    Parameters
    ----------
    value : Numeric
        Resistance per length magnitude in microohms per metre.

    Returns
    -------
    ResistancePerLength
        ResistancePerLength represented in microohms per metre.

    Examples
    --------
    A copper busbar of 100 mm by 10 mm has about 16.8 µΩ/m at 20 °C:

    >>> busbar = MicroohmPerMetre(16.8)
    >>> busbar
    16.8 µΩ/m

    Carrying 1 kA, the busbar drops 16.8 mV along each metre:

    >>> from kuchka import Ampere
    >>> from kuchka.units import MILLIVOLT_PER_METRE
    >>> (busbar * Ampere(1000)).to(MILLIVOLT_PER_METRE)
    16.8 mV/m

    """
    return ResistancePerLength.of(value, MICROOHM_PER_METRE)


MicroohmPerMeter = MicroohmPerMetre


def MilliohmPerMetre(value: Numeric) -> ResistancePerLength:
    """Construct a ResistancePerLength from a magnitude in milliohms per metre.

    Parameters
    ----------
    value : Numeric
        Resistance per length magnitude in milliohms per metre.

    Returns
    -------
    ResistancePerLength
        ResistancePerLength represented in milliohms per metre.

    Examples
    --------
    A copper cable of 2.5 mm² has 6.72 mΩ/m, and a run of 50 m out and back has twice
    the resistance of one conductor:

    >>> from kuchka import Metre
    >>> cable = MilliohmPerMetre(6.72)
    >>> cable
    6.72 mΩ/m
    >>> cable * Metre(100)
    0.672 Ω

    A milliohm per metre is an ohm per kilometre:

    >>> from kuchka import OhmPerKilometre
    >>> cable == OhmPerKilometre(6.72)
    True

    """
    return ResistancePerLength.of(value, MILLIOHM_PER_METRE)


MilliohmPerMeter = MilliohmPerMetre


def KiloohmPerMetre(value: Numeric) -> ResistancePerLength:
    """Construct a ResistancePerLength from a magnitude in kiloohms per metre.

    Parameters
    ----------
    value : Numeric
        Resistance per length magnitude in kiloohms per metre.

    Returns
    -------
    ResistancePerLength
        ResistancePerLength represented in kiloohms per metre.

    Examples
    --------
    A carbon-loaded sensing yarn of about 2 kΩ/m changes its resistance as it
    stretches, and a piece of 15 cm reads:

    >>> from kuchka import Centimetre
    >>> yarn = KiloohmPerMetre(2)
    >>> yarn
    2 kΩ/m
    >>> yarn * Centimetre(15)
    300 Ω

    Fed with a current of 1 mA, the yarn drops 2 V along each metre:

    >>> from kuchka import Milliampere
    >>> yarn * Milliampere(1)
    2 V/m

    """
    return ResistancePerLength.of(value, KILOOHM_PER_METRE)


KiloohmPerMeter = KiloohmPerMetre

def OhmPerThousandFeet(value: Numeric) -> ResistancePerLength:
    """Construct a ResistancePerLength from ohms per 1000 feet.

    Parameters
    ----------
    value : Numeric
        Resistance per length magnitude in ohms per 1000 feet.

    Returns
    -------
    ResistancePerLength
        ResistancePerLength represented in ohms per 1000 feet.

    Examples
    --------
    Resistance per length of No. 12 AWG standard annealed copper is given as
    1.59 Ω/1000ft at 20 °C.
    A 50 ft one-way run has 100 ft of conductor in its loop.
    At 10 A, estimate the resistive voltage drop and conductor loss:

    >>> from kuchka import Ampere
    >>> from kuchka import Foot
    >>> wire = OhmPerThousandFeet(1.59)
    >>> one_way_run = Foot(50)
    >>> circuit_resistance = wire * (2 * one_way_run)
    >>> circuit_resistance
    0.159 Ω
    >>> load_current = Ampere(10)
    >>> voltage_drop = circuit_resistance * load_current
    >>> voltage_drop
    1.59 V
    >>> voltage_drop * load_current
    15.9 W

    The 1.59 V drop is about 1.3 % of a 120 V supply.

    Notes
    -----
    AWG identifies a conductor size; it does not determine resistance without a
    material, construction, and temperature.
    Use the resistance stated by the relevant wire table or cable datasheet.

    """
    return ResistancePerLength.of(value, OHM_PER_THOUSAND_FEET)


OhmPerKft = OhmPerThousandFeet


RESISTANCE_PER_LENGTH_UNITS: Mapping[str, Callable[[Numeric], ResistancePerLength]] = (
    unit_table(
        "RESISTANCE_PER_LENGTH_UNITS",
        {
            OHM_PER_METRE: OhmPerMetre,
            OHM_PER_KILOMETRE: OhmPerKilometre,
            OHM_PER_THOUSAND_FEET: OhmPerKft,
            MICROOHM_PER_METRE: MicroohmPerMetre,
            MILLIOHM_PER_METRE: MilliohmPerMetre,
            KILOOHM_PER_METRE: KiloohmPerMetre,
        },
    )
)

RESISTANCE_PER_LENGTH_LADDERS: tuple[tuple[UnitDef, ...], ...] = (
    (MICROOHM_PER_METRE, MILLIOHM_PER_METRE, OHM_PER_METRE, KILOOHM_PER_METRE),
)
"""The run of units `auto_scale` moves a resistance per length along.

The run is the ohm per metre and its prefixed forms, smallest first.
"""

__all__ = [
    "KILOOHM_PER_METER",
    "KILOOHM_PER_METRE",
    "MICROOHM_PER_METER",
    "MICROOHM_PER_METRE",
    "MILLIOHM_PER_METER",
    "MILLIOHM_PER_METRE",
    "OHM_PER_KFT",
    "OHM_PER_KILOMETER",
    "OHM_PER_KILOMETRE",
    "OHM_PER_METER",
    "OHM_PER_METRE",
    "OHM_PER_THOUSAND_FEET",
    "RESISTANCE_PER_LENGTH_LADDERS",
    "RESISTANCE_PER_LENGTH_UNITS",
    "KiloohmPerMeter",
    "KiloohmPerMetre",
    "MicroohmPerMeter",
    "MicroohmPerMetre",
    "MilliohmPerMeter",
    "MilliohmPerMetre",
    "OhmPerKilometer",
    "OhmPerKft",
    "OhmPerKilometre",
    "OhmPerMeter",
    "OhmPerMetre",
    "OhmPerThousandFeet",
]
