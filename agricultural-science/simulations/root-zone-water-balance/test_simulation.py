import unittest
from dataclasses import replace
from simulation import Soil, simulate, step


class WaterTests(unittest.TestCase):
    def test_capacity_and_units(self):
        soil = Soil()
        self.assertAlmostEqual(soil.capacity_mm(), 90)
        o = step(soil, 40, 0, 10, 5)
        self.assertAlmostEqual(o["gross_irrigation_m3"], 200)
        self.assertAlmostEqual(o["end_mm"], 42.5)
        self.assertAlmostEqual(o["balance_residual_mm"], 0)

    def test_draining_and_dry(self):
        full = Soil().capacity_mm()
        wet = step(Soil(), full, 20, 0, 5)
        self.assertAlmostEqual(wet["drainage_mm"], 20)
        dry = step(Soil(), 2, 0, 0, 5)
        self.assertEqual(dry["unmet_et_mm"], 3)
        self.assertEqual(dry["end_mm"], 0)

    def test_policies_and_conservation(self):
        soil = Soil()
        rows = {p: simulate(soil, [(0, 7)] * 20, p) for p in ("none", "fixed", "threshold")}
        self.assertGreater(sum(r["unmet_et_mm"] for r in rows["none"]),
                           sum(r["unmet_et_mm"] for r in rows["threshold"]))
        for batch in rows.values():
            for r in batch:
                self.assertAlmostEqual(r["balance_residual_mm"], 0)
                self.assertTrue(0 <= r["end_mm"] <= soil.capacity_mm())

    def test_validation(self):
        for s in (replace(Soil(), wilting_point=.4), replace(Soil(), application_fraction=0)):
            with self.assertRaises(ValueError):
                s.capacity_mm()
        for values in ((-1, 0, 0, 0), (91, 0, 0, 0), (0, 0, 0, float("nan"))):
            with self.assertRaises(ValueError):
                step(Soil(), *values)
        with self.assertRaises(ValueError):
            simulate(Soil(), [], "unknown")


if __name__ == "__main__":
    unittest.main()
