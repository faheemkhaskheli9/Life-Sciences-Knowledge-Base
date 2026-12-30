import math
import unittest
from simulation import *


class ModelTests(unittest.TestCase):
    def test_heterozygous_example(self):
        self.assertEqual(distribution("AB","AB"),{"AA":.25,"AB":.5,"BB":.25})
    def test_symmetry_and_normalization(self):
        self.assertEqual(distribution("AA","BB"),{"AB":1})
        self.assertEqual(distribution("AB","BB"),distribution("BB","BA"))
        self.assertAlmostEqual(sum(distribution("AB","BB").values()),1)


if __name__ == "__main__":
    unittest.main()
