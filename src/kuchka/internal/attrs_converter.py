"""The converter of an `attrs` field, which names the field in what it raises."""

from __future__ import annotations

from typing import TYPE_CHECKING
from typing import Any

from kuchka.errors import MeasurementError

if TYPE_CHECKING:
    from collections.abc import Callable


def field_converter(read: Callable[[object], Any]) -> Callable[[Any], Any]:
    """Return `read` as a converter that `attrs` hands the field it converts for.

    `attrs` passes the field only to an `attrs.Converter`, so that is what this
    returns, callable with a value alone like `read`.
    Without an `attrs` that has `Converter` (24.1), `read` is returned as it is.
    """
    try:
        from attrs import Converter  # noqa: PLC0415 -- kuchka does not depend on attrs
    except ImportError:
        return read

    def convert(value: object, field: Any = None) -> Any:  # noqa: ANN401
        try:
            return read(value)
        except MeasurementError as exc:
            # The same exception, so its type and attributes stay as raised.
            if field is not None:
                exc.args = (f"{field.name}: {exc}",)
            raise

    class _FieldConverter(Converter):  # type: ignore[type-arg]  # ty: ignore[missing-type-argument]
        def __call__(
            self,
            value: object,
            instance: object = None,  # noqa: ARG002 -- the protocol of attrs.Converter
            field: Any = None,  # noqa: ANN401
        ) -> Any:  # noqa: ANN401
            return convert(value, field)

    return _FieldConverter(convert, takes_field=True)
