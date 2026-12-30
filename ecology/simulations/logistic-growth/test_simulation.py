import unittest
from simulation import population


class ModelTests(unittest.TestCase):
    def test_approach_from_both_sides(self):
        self.assertEqual(population(10,100,.2,0),10)
        self.assertTrue(10<population(10,100,.2,10)<100)
        self.assertTrue(100<population(200,100,.2,10)<200)
        self.assertAlmostEqual(population(10,100,.2,200),100)

    def test_equilibria_and_invalid(self):
        self.assertEqual(population(0,100,.2,10),0)
        self.assertAlmostEqual(population(100,100,.2,10),100)
        with self.assertRaises(ValueError):
            population(10,0,.2,1)
