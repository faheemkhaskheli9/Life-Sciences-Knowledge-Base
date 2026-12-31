import unittest
from dataclasses import replace
from simulation import Inputs, calculate, scenarios


class HeatTests(unittest.TestCase):
    def test_balance(self):
        o = calculate(Inputs())
        self.assertEqual(o["solar_w"], 25000)
        self.assertEqual(o["envelope_w"], 3520)
        self.assertAlmostEqual(o["ventilation_w"], 4824)
        self.assertAlmostEqual(o["net_sensible_gain_w"], 33844)
        self.assertEqual(o["heat_addition_w"], 0)

    def test_ventilation_depends_on_outdoor_temperature(self):
        s = scenarios()
        self.assertGreater(calculate(s["hot_day_more_ventilation"])["net_sensible_gain_w"],
                           calculate(s["hot_day"])["net_sensible_gain_w"])
        self.assertLess(calculate(s["cool_day_more_ventilation"])["net_sensible_gain_w"],
                        calculate(s["cool_day"])["net_sensible_gain_w"])

    def test_shading_and_heating(self):
        s = scenarios()
        self.assertLess(calculate(s["hot_day_shaded"])["heat_removal_w"], calculate(s["hot_day"])["heat_removal_w"])
        self.assertGreater(calculate(s["cold_night"])["heat_addition_w"], 0)
        self.assertEqual(calculate(s["cold_night"])["heat_removal_w"], 0)

    def test_validation(self):
        for changes in (dict(floor_m2=0), dict(effective_absorption=1.1),
                        dict(ventilation_m3_s=-1), dict(outside_c=float("nan"))):
            with self.subTest(changes=changes), self.assertRaises(ValueError):
                calculate(replace(Inputs(), **changes))


if __name__ == "__main__":
    unittest.main()
