import unittest
from simulation import pool


class ModelTests(unittest.TestCase):
    def test_conservation_and_steady_state(self):
        self.assertEqual(pool(10,8,.2,.3,0),(8,2))
        for t in range(40):
            a,d=pool(10,8,.2,.3,t)
            self.assertAlmostEqual(a+d,10)
            self.assertTrue(4<=a<=8)
        self.assertAlmostEqual(pool(10,8,.2,.3,100)[0],4)

    def test_inactive_and_invalid(self):
        self.assertEqual(pool(10,8,0,0,100),(8,2))
        with self.assertRaises(ValueError):
            pool(10,11,.2,.3,0)
