from dataclasses import replace
import csv
import io
from contextlib import redirect_stdout
import unittest

from simulation import Scenario, calculate, main, scenarios


class FeasibilityTests(unittest.TestCase):
    def setUp(self):
        self.base = Scenario()
        self.out = calculate(self.base)

    def test_geometry_photons_and_yield(self):
        self.assertEqual(self.out["canopy_m2"], 40)
        self.assertAlmostEqual(self.out["dli_mol_m2_day"], 14.4)
        self.assertAlmostEqual(self.out["light_kw"], 250 * 40 / (2.8 * .85 * 1000))
        self.assertEqual(self.out["gross_kg_year"], 2600)
        self.assertAlmostEqual(self.out["marketable_kg_year"], 2340)
        self.assertAlmostEqual(self.out["sold_kg_year"], 2223)

    def test_accounting_boundaries(self):
        o = self.out
        self.assertAlmostEqual(o["total_kwh_year"], o["lighting_kwh_year"] + o["other_kwh_year"])
        self.assertAlmostEqual(o["water_l_year"], 2340 * 15)
        self.assertAlmostEqual(o["electricity_cost_cu_year"], o["total_kwh_year"] * 40)
        self.assertAlmostEqual(o["electricity_kg_co2e_year"], o["total_kwh_year"] * .4)
        self.assertAlmostEqual(o["operating_surplus_cu_year"] - o["modeled_surplus_after_capital_cu_year"], 180000)
        self.assertAlmostEqual(o["modeled_breakeven_cu_per_sold_kg"] * o["sold_kg_year"],
                               o["operating_cost_cu_year"] + o["simple_capital_recovery_cu_year"])

    def test_sensitivity(self):
        for name in ("higher_tariff", "lower_yield", "higher_other_load", "lower_sellthrough", "combined_downside"):
            self.assertGreater(calculate(scenarios()[name])["modeled_breakeven_cu_per_sold_kg"],
                               self.out["modeled_breakeven_cu_per_sold_kg"])
        self.assertLess(calculate(scenarios()["better_fixture"])["total_kwh_year"], self.out["total_kwh_year"])
        self.assertLess(calculate(scenarios()["low_carbon_grid"])["electricity_kg_co2e_year"],
                        self.out["electricity_kg_co2e_year"])

    def test_invalid(self):
        for changes in ({"rack_fraction": 0}, {"capture_fraction": 1.1},
                        {"photoperiod_h": 25}, {"fixture_efficacy_umol_j": 0},
                        {"sell_through": 0}, {"tiers": 1.5}, {"lighting_days": 366},
                        {"capital_life_years": 0}, {"tariff_cu_per_kwh": -1},
                        {"gross_kg_m2_year": float("nan")}, {"ppfd_umol_m2_s": float("inf")}):
            with self.subTest(changes=changes), self.assertRaises(ValueError):
                calculate(replace(self.base, **changes))

    def test_repeatable_csv(self):
        outputs = []
        for _ in range(2):
            buffer = io.StringIO()
            with redirect_stdout(buffer):
                main()
            outputs.append(buffer.getvalue())
        self.assertEqual(*outputs)
        rows = list(csv.reader(io.StringIO(outputs[0])))
        self.assertEqual(len(rows), len(scenarios()) + 1)
        self.assertTrue(all(len(row) == len(rows[0]) for row in rows))
        self.assertEqual(len(set(rows[0])), len(rows[0]))


if __name__ == "__main__":
    unittest.main()
