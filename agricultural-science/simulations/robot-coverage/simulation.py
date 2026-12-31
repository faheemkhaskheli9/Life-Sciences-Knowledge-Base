"""Fictional aggregate capacity, without motion or control."""
import csv
import math
from dataclasses import dataclass, replace
import sys


@dataclass(frozen=True)
class Scenario:
    area_ha: float = 4
    width_m: float = 1
    speed_m_s: float = .5
    field_efficiency: float = .65
    machine_availability: float = .8
    shift_h: float = 8
    machines: int = 1


def calculate(s):
    if any(isinstance(v, bool) or not isinstance(v, (int, float)) or not math.isfinite(v) for v in vars(s).values()):
        raise ValueError("finite numeric inputs required")
    if min(s.area_ha, s.width_m, s.speed_m_s, s.shift_h) <= 0 or s.shift_h > 24:
        raise ValueError("invalid area, rate or shift")
    if not 0 < s.field_efficiency <= 1 or not 0 < s.machine_availability <= 1:
        raise ValueError("invalid efficiency or availability")
    if type(s.machines) is not int or s.machines <= 0:
        raise ValueError("machine count must be positive integer")
    theoretical = s.width_m * s.speed_m_s * 3600 / 10000
    effective = theoretical * s.field_efficiency * s.machine_availability
    aggregate = effective * s.machines
    capacity = aggregate * s.shift_h
    return {"theoretical_ha_h_per_machine": theoretical,
            "effective_ha_h_per_machine": effective, "aggregate_ha_h": aggregate,
            "capacity_ha_per_shift": capacity, "estimated_calendar_work_h": s.area_ha / aggregate,
            "estimated_shifts": s.area_ha / capacity}


def main():
    b = Scenario()
    cases = {"baseline": b, "lower_availability": replace(b, machine_availability=.5),
             "two_machines_no_interference": replace(b, machines=2),
             "lower_field_efficiency": replace(b, field_efficiency=.4)}
    writer = csv.writer(sys.stdout, lineterminator="\n")
    writer.writerow(["scenario", *calculate(b).keys()])
    for name, s in cases.items():
        writer.writerow([name, *[f"{v:.6f}" for v in calculate(s).values()]])


if __name__ == "__main__":
    main()
