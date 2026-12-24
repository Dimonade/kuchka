"""Array quantities on NumPy, installed by the `numpy` extra.

`import kuchka` imports no NumPy; this module does, so it is imported by name.
"""

try:
    import numpy as np  # noqa: F401 -- the dependency is checked at the import
except ImportError as exc:  # pragma: no cover -- the module is for installs with numpy
    msg = "Install kuchka[numpy] to use array quantities"
    raise ImportError(msg) from exc

__all__: list[str] = []
