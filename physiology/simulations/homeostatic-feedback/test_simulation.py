import unittest
import math
from simulation import *


class ModelTests(unittest.TestCase):
    def test_initial_and_decay(self):
        self.assertEqual(response(0,2,1,1),2)
        self.assertAlmostEqual(response(1,2,1,1),1+math.exp(-1))
    def test_equilibrium(self):
        self.assertEqual(response(10,1,1,1),1)
        with self.assertRaises(ValueError):
            response(-1,2,1,1)


if __name__ == "__main__":
    unittest.main()
