import unittest
from simulation import concentrations


class TransportTests(unittest.TestCase):
    def test_conservation_and_equilibrium(self):
        self.assertEqual(concentrations(8, 2, .1, 0), (8, 2))
        for t in range(50):
            a, b = concentrations(8, 2, .1, t)
            self.assertAlmostEqual(a+b, 10)
            self.assertTrue(2 <= b <= a <= 8)
        self.assertAlmostEqual(concentrations(8, 2, .1, 100)[0], 5, places=7)

    def test_zero_rate_and_invalid(self):
        self.assertEqual(concentrations(2, 8, 0, 100), (2, 8))
        self.assertEqual(concentrations(2, 8, 1e308, 0), (2, 8))
        for args in [(-1, 2, 1, 0), (1, 2, -1, 0), (1, 2, 1, float("nan"))]:
            with self.assertRaises(ValueError):
                concentrations(*args)
