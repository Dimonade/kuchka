"""LogarithmicRatio: a ratio of two like quantities, expressed in decibels.

A gain, an attenuation, a signal-to-noise ratio, an isolation: any ratio that
engineers quote on a logarithmic scale.
The decibel is the canonical unit.
See `kuchka.units.logarithmic` for the unit constructors and worked examples.

A level converts to the linear ratio it describes in two flavours, because the same
number of decibels stands for a different ratio depending on the kind of quantity:

* power quantities (power, energy, intensity): ``ratio = 10 ** (level / 10)``;
* field quantities (voltage, current, pressure): ``ratio = 10 ** (level / 20)``.

Levels combine, scale, and compare exactly.
Converting to or from a linear ratio is the one place a logarithm is evaluated:
it runs in `Decimal` at the active context precision and the result is stored as the
exact `Fraction` of that `Decimal`.
A level that is a whole multiple of the flavour's divisor (10 dB or 20 dB) converts
exactly, since the result is an exact power of ten.
"""

from __future__ import annotations

from fractions import Fraction
from typing import TYPE_CHECKING
from typing import ClassVar
from typing import Self

from kuchka.dimensions import DIMENSIONLESS
from kuchka.internal.display import render
from kuchka.internal.logarithm import log10_of
from kuchka.internal.logarithm import power_of_ten
from kuchka.quantities.base import PureLogarithmicQuantity
from kuchka.quantities.base.registry import _register
from kuchka.quantities.proportion import Proportion

if TYPE_CHECKING:
    from kuchka.dimensions import Dimension

_POWER_DIVISOR = Fraction(10)
_FIELD_DIVISOR = Fraction(20)


def _linear_ratio(level: Fraction, divisor: Fraction) -> Proportion:
    """Evaluate ``10 ** (level / divisor)`` as a `Proportion`."""
    what = f"a level of {render(level, '.6g')} dB as a linear ratio"
    ratio = power_of_ten(level / divisor, what=what)
    return Proportion._make(ratio, Proportion.canonical_unit)


def _level_of(ratio: Proportion, divisor: Fraction) -> Fraction:
    """Evaluate ``divisor * log10(ratio)`` in decibels."""
    if not isinstance(ratio, Proportion):
        msg = (
            "a level is made from a Proportion, such as Ratio(1000), "
            f"not {type(ratio).__name__} ({ratio!r})."
        )
        raise TypeError(msg)
    value = ratio._magnitude  # noqa: SLF001 -- the exact value of a Proportion
    return (
        log10_of(value, what=f"a ratio of {render(value, '.6g')}", kind="ratio")
        * divisor
    )


class LogarithmicRatio(PureLogarithmicQuantity):
    """A ratio of two like quantities, expressed in decibels.

    Supports the arithmetic of `PureLogarithmicQuantity`, plus conversion to and from
    the linear ratio a level describes, as a `Proportion`.
    """

    dimension: ClassVar[Dimension] = DIMENSIONLESS
    __slots__ = ()

    def to_power_ratio(self) -> Proportion:
        """Return the linear ratio of two power quantities this level describes.

        ``Decibel(30).to_power_ratio() == Ratio(1000)``.
        """
        return _linear_ratio(self._magnitude, _POWER_DIVISOR)

    def to_field_ratio(self) -> Proportion:
        """Return the linear ratio of two field quantities this level describes.

        ``Decibel(40).to_field_ratio() == Ratio(100)``.
        """
        return _linear_ratio(self._magnitude, _FIELD_DIVISOR)

    @classmethod
    def from_power_ratio(cls, ratio: Proportion) -> Self:
        """Return the level, in decibels, of a ratio of two power quantities.

        ``LogarithmicRatio.from_power_ratio(Ratio(1000)) == Decibel(30)``.
        Raises `InvalidMeasurementError` unless the ratio is positive, and `TypeError`
        unless it is a `Proportion`.
        """
        return cls._make(_level_of(ratio, _POWER_DIVISOR), cls.canonical_unit)

    @classmethod
    def from_field_ratio(cls, ratio: Proportion) -> Self:
        """Return the level, in decibels, of a ratio of two field quantities.

        ``LogarithmicRatio.from_field_ratio(Ratio(100)) == Decibel(40)``.
        Raises `InvalidMeasurementError` unless the ratio is positive, and `TypeError`
        unless it is a `Proportion`.
        """
        return cls._make(_level_of(ratio, _FIELD_DIVISOR), cls.canonical_unit)


_register(DIMENSIONLESS, LogarithmicRatio)

__all__ = ["LogarithmicRatio"]
