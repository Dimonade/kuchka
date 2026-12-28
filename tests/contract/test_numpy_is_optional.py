"""NumPy is an extra: only `kuchka.numpy` imports it."""

from __future__ import annotations

import os
import subprocess
import sys
from pathlib import Path

import kuchka
from tests.support.libraries import require_or_skip


def run(script: str) -> str:
    """Run `script` in a fresh interpreter and return what it prints."""
    source = str(Path(kuchka.__file__).parent.parent)
    result = subprocess.run(
        [sys.executable, "-c", script],
        capture_output=True,
        check=True,
        env={**os.environ, "PYTHONPATH": source},
        text=True,
    )
    return result.stdout.strip()


def test_the_library_and_its_vectors_import_no_numpy():
    script = (
        "import sys, kuchka, kuchka.units, kuchka.vectors, kuchka.wire\n"
        "print('numpy' in sys.modules)"
    )
    assert run(script) == "False"


def test_the_array_module_says_which_extra_to_install():
    script = (
        "import sys\n"
        "sys.modules['numpy'] = None\n"
        "try:\n"
        "    import kuchka.numpy\n"
        "except ImportError as error:\n"
        "    print(error)"
    )
    assert run(script) == "Install kuchka[numpy] to use array quantities"


def test_the_array_module_imports_with_numpy():
    require_or_skip("numpy")
    script = "import sys, kuchka.numpy\nprint('numpy' in sys.modules)"
    assert run(script) == "True"
