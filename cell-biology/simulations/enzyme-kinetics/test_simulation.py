import unittest
from simulation import rate


class ModelTests(unittest.TestCase):
    def test_half_saturation_and_bounds(self):
        self.assertEqual(rate(0,2,4),0)
        self.assertEqual(rate(2,2,4),2)
        self.assertAlmostEqual(rate(1e10,2,4),4)
        self.assertTrue(rate(1,2,4)<rate(3,2,4)<4)

    def test_invalid(self):
        for args in [(-1,1,1),(1,0,1),(1,1,-1)]:
            with self.assertRaises(ValueError):
                rate(*args)
