import unittest
from dataclasses import replace
from simulation import Scenario, calculate


class RobotCoverageTests(unittest.TestCase):
    def test_units_and_effective_capacity(self):
        b = Scenario()
        o = calculate(b)
        self.assertAlmostEqual(o["theoretical_ha_h_per_machine"], .18)
        self.assertAlmostEqual(o["effective_ha_h_per_machine"], .18*.65*.8)
        self.assertAlmostEqual(o["estimated_calendar_work_h"]*o["aggregate_ha_h"], b.area_ha)

    def test_assumed_scaling(self):
        a = calculate(Scenario())
        b = calculate(replace(Scenario(), machines=2))
        self.assertAlmostEqual(b["estimated_calendar_work_h"], a["estimated_calendar_work_h"]/2)
        c = calculate(replace(Scenario(), machine_availability=.4))
        self.assertAlmostEqual(c["estimated_calendar_work_h"], a["estimated_calendar_work_h"]*2)

    def test_validation(self):
        for kwargs in (dict(area_ha=0), dict(field_efficiency=1.1), dict(machines=1.5),
                       dict(machine_availability=0), dict(shift_h=25), dict(width_m=float("nan"))):
            with self.subTest(kwargs=kwargs), self.assertRaises(ValueError):
                calculate(replace(Scenario(), **kwargs))


if __name__ == "__main__":
    unittest.main()
