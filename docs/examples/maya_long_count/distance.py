"""Distance numbers: the span between two Long Count inscriptions."""

from __future__ import annotations

from typing import TYPE_CHECKING

from kuchka.units.archaic.mayan.time import long_count

if TYPE_CHECKING:
    from kuchka import Time


def dotted(span: Time) -> str:
    """Write the five places of `span` as the dotted numbers epigraphers use."""
    return ".".join(str(part.value_in(part.unit)) for part in long_count(span))
