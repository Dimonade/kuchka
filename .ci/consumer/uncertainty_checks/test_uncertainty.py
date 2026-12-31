"""Check uncertainty imports and arithmetic in a fresh installed consumer."""

import subprocess
import sys
import unittest

from kuchka import Current
from kuchka import Power
from kuchka import Volt
from kuchka import Voltage
from kuchka.numpy import QuantityArray
from kuchka.numpy.uncertain_array import UncertainArray
from kuchka.units import AMPERE
from kuchka.units import VOLT


class ConsumerUncertaintyTests(unittest.TestCase):
    """Keep uncertainty opt-in even when the NumPy extra is installed."""

    def test_import_boundaries(self) -> None:
        """Check each import path separately in a fresh process."""
        cases = {
            "core": (
                "import kuchka",
                (
                    "numpy",
                    "kuchka.numpy",
                    "kuchka.uncertainty",
                    "kuchka._uncertain_operators",
                ),
                (),
            ),
            "scalar uncertainty": (
                "from kuchka.uncertainty import Uncertain",
                ("numpy", "kuchka.numpy"),
                ("kuchka._uncertain_operators",),
            ),
            "exact array": (
                (
                    "import kuchka.numpy\n"
                    "from kuchka.numpy import QuantityArray, Trace\n"
                    "assert not hasattr(kuchka.numpy, 'UncertainArray')"
                ),
                ("kuchka.uncertainty", "kuchka.numpy._uncertain_array_operators"),
                ("numpy", "kuchka.numpy._array_operators"),
            ),
            "uncertain array": (
                "from kuchka.numpy.uncertain_array import UncertainArray",
                (),
                ("kuchka.uncertainty", "kuchka.numpy._uncertain_array_operators"),
            ),
        }
        for feature, (statement, absent, present) in cases.items():
            with self.subTest(feature=feature):
                source = f"""\
import sys
{statement}
unexpected = set({absent!r}) & sys.modules.keys()
missing = set({present!r}) - sys.modules.keys()
if unexpected or missing:
    raise SystemExit(
        f"unexpected imports: {{unexpected}}; missing imports: {{missing}}"
    )
"""
                result = subprocess.run(  # noqa: S603
                    [sys.executable, "-I", "-c", source],
                    check=False,
                    capture_output=True,
                    text=True,
                )
                self.assertEqual(result.returncode, 0, result.stderr)  # noqa: PT009

    def test_uncertain_power_from_exact_and_uncertain_operands(self) -> None:
        """Power keeps its nominal value and a propagated uncertainty."""
        voltage = QuantityArray.from_canonical(Voltage, [3.0]).to(VOLT)
        current = QuantityArray.from_canonical(Current, [2.0]).to(AMPERE)
        power = UncertainArray(voltage, Volt(0.5)) * current
        self.assertIs(power.kind, Power)  # noqa: PT009
        self.assertEqual(power.nominal.canonical.tolist(), [6.0])  # noqa: PT009
        self.assertEqual(power.uncertainty.canonical.tolist(), [1.0])  # noqa: PT009
