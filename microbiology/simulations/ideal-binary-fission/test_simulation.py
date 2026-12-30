import unittest
import math
from simulation import *


class ModelTests(unittest.TestCase):
    def test_doubling(self):
        self.assertEqual(symbol_counts(3),[1,2,4,8])
    def test_bounds(self):
        self.assertEqual(symbol_counts(0),[1])
        with self.assertRaises(ValueError):
            symbol_counts(21)


if __name__ == "__main__":
    unittest.main()
