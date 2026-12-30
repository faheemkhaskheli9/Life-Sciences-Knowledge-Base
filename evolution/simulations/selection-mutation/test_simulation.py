import unittest
import math
from simulation import *


class ModelTests(unittest.TestCase):
    def test_neutrality(self):
        self.assertAlmostEqual(step(.4,1,1,0),.4)
    def test_bounds_and_switching(self):
        self.assertAlmostEqual(step(0,1,1,.2),.2)
        self.assertAlmostEqual(step(1,1,1,.2),.8)
        with self.assertRaises(ValueError):
            step(-1,1,1,.2)


if __name__ == "__main__":
    unittest.main()
