import sys
from pathlib import Path
import unittest
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from paper_equations import *  # noqa: F403,F401,E402


class TestP3AReference(unittest.TestCase):
    def test_y30_normalization(self):
        t = np.linspace(0, np.pi, 200001)
        val = 2*np.pi*np.trapezoid(y30_sq(t)*np.sin(t), t)
        self.assertAlmostEqual(val, 1.0, places=9)

    def test_m1_integrated_power(self):
        x = np.linspace(-1, 1, 200001)
        expected = 0.5*(C_PLUS+C_MINUS)
        for d in (0.0, np.pi/2, -np.pi/2):
            val = 2*np.pi*np.trapezoid(angular_power_equal_parity(x,d,m=1),x)
            self.assertAlmostEqual(val, expected, places=9)

    def test_m3_integrated_power(self):
        x = np.linspace(-1, 1, 200001)
        expected = 0.5*(C_PLUS+C_MINUS)
        for d in (0.0, np.pi/2, -np.pi/2, DELTA_HELICITY_PLUS, DELTA_HELICITY_MINUS):
            val = 2*np.pi*np.trapezoid(angular_power_equal_parity(x,d,m=3),x)
            self.assertAlmostEqual(val, expected, places=9)

    def test_fig23_endpoints(self):
        self.assertAlmostEqual(float(critical_impact_parameter(2.0)), 4.671481, places=6)
        self.assertAlmostEqual(float(hawking_temperature(2.0)), 0.041428, places=6)
        self.assertAlmostEqual(float(entropy_bh(2.0)), 9.217545, places=6)

    def test_scalar_pattern_pole(self):
        pole = float(C_SCALAR_EM*y30_sq(0.0))
        self.assertAlmostEqual(pole, 0.29205, places=5)


if __name__ == "__main__":
    unittest.main()
