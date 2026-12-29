"""The `*_UNITS` tables: unit text from outside the program to a unit constructor.

A table maps what a configuration file or specification calls a unit to the
constructor that builds it, so `VOLTAGE_UNITS["mV"](5)` is `Millivolt(5)`.
What a table accepts is data on the unit definitions it is built from:

- `symbol`, the display notation, and `aliases`, other symbols (`C`, `degC`, `u` for
  the dalton), are compared exactly after `normalize`: case matters, because it carries
  meaning in a symbol (`mV` and `MV` differ).
- `name`, such as `celsius`, and `words`, such as `degrees C`, are compared after
  `fold`, ignoring letter case, in each of their `readings`: a plural `s` and the
  American `meter` and `liter` are tolerated, so `Degrees C`, `volts`, and
  `volts per meter` all resolve.

A table may name a bare unit, the unit a number is read in when no unit is written:
`PROPORTION_UNITS` names the ratio, so `0.25` is a ratio of a quarter.
A table without one refuses a number with no unit.

A spelling must resolve to one unit.
Building a table raises `ValueError` if two units claim the same spelling, or if a
word could be read as another unit's plural, so a table that exists has no ambiguity.
A spelling that is not claimed raises `KeyError`, as for any mapping.
Iterating a table yields each unit's display symbol once, in definition order.
"""

from __future__ import annotations

from collections.abc import Callable
from collections.abc import Iterator
from collections.abc import Mapping
from typing import TYPE_CHECKING
from typing import Protocol
from typing import TypeVar

from kuchka.internal.spelling import fold
from kuchka.internal.spelling import normalize
from kuchka.internal.spelling import readings
from kuchka.internal.typing import override

if TYPE_CHECKING:
    from kuchka.numeric import Numeric

_QuantityT = TypeVar("_QuantityT")
_ResultT = TypeVar("_ResultT")
_PLURAL = "s"


class SpelledUnit(Protocol):
    """What a table needs to know about a unit, its spellings."""

    name: str
    symbol: str
    aliases: tuple[str, ...]
    words: tuple[str, ...]


class UnitTable(Mapping[str, Callable[["Numeric"], _QuantityT]]):
    """A read-only mapping from the text of a unit to its constructor."""

    __slots__ = ("_bare", "_entries", "_exact", "_label", "_words")

    def __init__(
        self,
        label: str,
        entries: Mapping[SpelledUnit, Callable[[Numeric], _QuantityT]],
        *,
        bare: SpelledUnit | None = None,
    ) -> None:
        """Index `entries`, raising `ValueError` if any spelling is ambiguous.

        `bare`, a unit of `entries`, is the unit a number with no unit is read in.
        """
        self._label = label
        self._entries = tuple(entries.items())
        if bare is not None and bare not in entries:
            msg = f"{label}: the bare unit {bare.name!r} is not a unit of the table."
            raise ValueError(msg)
        self._bare = None if bare is None else (bare, entries[bare])
        self._exact: dict[str, tuple[SpelledUnit, Callable[[Numeric], _QuantityT]]] = {}
        self._words: dict[str, tuple[SpelledUnit, Callable[[Numeric], _QuantityT]]] = {}
        for unit, constructor in self._entries:
            for symbol in (unit.symbol, *unit.aliases):
                self._claim(self._exact, normalize(symbol), unit, constructor)
            for word in (unit.name, *unit.words):
                self._claim(self._words, fold(word), unit, constructor)
        self._check_words_against_symbols()
        self._check_plurals()

    def _claim(
        self,
        index: dict[str, tuple[SpelledUnit, Callable[[Numeric], _QuantityT]]],
        spelling: str,
        unit: SpelledUnit,
        constructor: Callable[[Numeric], _QuantityT],
    ) -> None:
        owner = index.setdefault(spelling, (unit, constructor))[0]
        if owner is not unit:
            msg = (
                f"{self._label}: {spelling!r} is claimed by both "
                f"{owner.name!r} and {unit.name!r}."
            )
            raise ValueError(msg)

    def _check_words_against_symbols(self) -> None:
        """No symbol may read as the case-folded word of a different unit."""
        for spelling, (unit, _) in self._exact.items():
            other = self._words.get(fold(spelling))
            if other is not None and other[0] is not unit:
                msg = (
                    f"{self._label}: the symbol {spelling!r} of {unit.name!r} reads "
                    f"as a word of {other[0].name!r}."
                )
                raise ValueError(msg)

    def _check_plurals(self) -> None:
        """No word may be another unit's word with a plural `s` added."""
        for word, (unit, _) in self._words.items():
            stem = self._words.get(word.removesuffix(_PLURAL))
            if word.endswith(_PLURAL) and stem is not None and stem[0] is not unit:
                msg = (
                    f"{self._label}: {word!r} of {unit.name!r} reads as the plural "
                    f"of {stem[0].name!r}."
                )
                raise ValueError(msg)

    @property
    def label(self) -> str:
        """The name the table was built with, such as `LENGTH_UNITS`."""
        return self._label

    @property
    def units(self) -> tuple[SpelledUnit, ...]:
        """The unit definitions in the table, in definition order."""
        return tuple(unit for unit, _ in self._entries)

    @property
    def bare(
        self,
    ) -> tuple[SpelledUnit, Callable[[Numeric], _QuantityT]] | None:
        """The unit a number with no unit is read in, and its constructor, if any."""
        return self._bare

    def resolve(
        self, spelling: object
    ) -> tuple[SpelledUnit, Callable[[Numeric], _QuantityT]]:
        """Resolve `spelling` to its unit and constructor, or raise `KeyError`."""
        if isinstance(spelling, str):
            exact = self._exact.get(normalize(spelling))
            if exact is not None:
                return exact
            for word in readings(fold(spelling)):
                found = self._words.get(word)
                if found is not None:
                    return found
        raise KeyError(spelling)

    @override
    def __getitem__(self, spelling: object) -> Callable[[Numeric], _QuantityT]:
        """Resolve `spelling` to a constructor, or raise `KeyError`."""
        return self.resolve(spelling)[1]

    @override
    def __iter__(self) -> Iterator[str]:
        """Yield the display symbol of each unit, in definition order."""
        return (unit.symbol for unit, _ in self._entries)

    @override
    def __len__(self) -> int:
        """Return the number of units."""
        return len(self._entries)

    def map(
        self,
        label: str,
        transform: Callable[
            [Callable[[Numeric], _QuantityT]], Callable[[Numeric], _ResultT]
        ],
    ) -> UnitTable[_ResultT]:
        """Return a table of the same units, each constructor passed to `transform`.

        The spellings are those of the original, so a table derived from another
        accepts exactly the same text.
        """
        return UnitTable(
            label,
            {unit: transform(constructor) for unit, constructor in self._entries},
            bare=None if self._bare is None else self._bare[0],
        )

    @override
    def __repr__(self) -> str:
        """Return the label and size."""
        return f"UnitTable({self._label!r}, {len(self)} units)"


def unit_table(
    label: str,
    entries: Mapping[SpelledUnit, Callable[[Numeric], _QuantityT]],
    *,
    bare: SpelledUnit | None = None,
) -> UnitTable[_QuantityT]:
    """Build the table `label` from unit definitions and their constructors.

    `bare` names the unit a number with no unit is read in, when there is one.
    """
    return UnitTable(label, entries, bare=bare)


def units_of(
    table: Mapping[str, Callable[[Numeric], object]],
) -> tuple[SpelledUnit, ...]:
    """Return the unit definitions of a table built by `unit_table`."""
    if not isinstance(table, UnitTable):
        msg = f"{table!r} is not a table built by unit_table."
        raise TypeError(msg)
    return table.units


__all__ = ["SpelledUnit", "UnitTable", "unit_table", "units_of"]
