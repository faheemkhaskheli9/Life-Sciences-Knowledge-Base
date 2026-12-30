import unittest
from simulation import trajectory


class ModelTests(unittest.TestCase):
    def test_reproducible_and_bounded(self):
        a = trajectory(25, 25, 100, seed=42)
        self.assertEqual(a, trajectory(25, 25, 100, seed=42))
        self.assertTrue(all(0 <= x <= 50 for x in a))
        self.assertEqual(len(a), 101)

    def test_absorbing_and_invalid(self):
        self.assertEqual(trajectory(5, 0, 4), [0]*5)
        self.assertEqual(trajectory(5, 10, 4), [10]*5)
        with self.assertRaises(ValueError):
            trajectory(5, 11, 4)
