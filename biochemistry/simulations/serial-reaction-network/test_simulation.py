import unittest
import math
from simulation import *


class ModelTests(unittest.TestCase):
    def test_conservation(self):
        state=(1,0,0)
        for _ in range(100):
            state=step(*state,.2,.3)
            self.assertAlmostEqual(sum(state),1)
            self.assertGreaterEqual(min(state),0)
    def test_first_step(self):
        self.assertEqual(step(1,0,0,.2,.3),(.8,.2,0))
        with self.assertRaises(ValueError):
            step(1,0,0,2,.3)


if __name__ == "__main__":
    unittest.main()
