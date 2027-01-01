"""The exact NumPy namespace must not re-export the uncertainty type."""

from kuchka.numpy import UncertainArray as UncertainArray  # type: ignore[attr-defined]  # ty: ignore[missing-module-member]  # noqa: PLC0414
