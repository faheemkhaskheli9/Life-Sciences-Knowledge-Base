import math
import unittest
from simulation import frames


class ModelTests(unittest.TestCase):
    def test_equilibrium_and_invariant(self):
        self.assertEqual(list(frames(1,1,.01,100))[-1][1:],(1,1))
        rows=list(frames(1.5,.5,.01,1000))
        def invariant(row):
            _,x,y=row
            return x+y-math.log(x)-math.log(y)
        self.assertLess(max(abs(invariant(row)-invariant(rows[0])) for row in rows),1e-6)

    def test_invalid(self):
        with self.assertRaises(ValueError):
            list(frames(0,1,.01,1))
