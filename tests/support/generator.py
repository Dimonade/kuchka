"""The overload generator of `tools/`, loaded as a module for the tests of it."""

from __future__ import annotations

import importlib.util
import sys
from pathlib import Path
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from types import ModuleType

GENERATOR_PATH = Path(__file__).resolve().parents[2] / "tools" / "generate_overloads.py"


def _load() -> ModuleType:
    spec = importlib.util.spec_from_file_location("generate_overloads", GENERATOR_PATH)
    assert spec is not None
    assert spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    sys.modules.setdefault("generate_overloads", module)
    spec.loader.exec_module(module)
    return module


GENERATOR = _load()
