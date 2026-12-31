"""Daily synthetic root-zone accounting with explicit mass balance."""
import csv
from dataclasses import dataclass
import math
import sys


@dataclass(frozen=True)
class Soil:
    field_capacity: float = .30
    wilting_point: float = .15
    rooting_depth_m: float = .6
    area_ha: float = 2
    application_fraction: float = .75

    def capacity_mm(self):
        if any(isinstance(v, bool) or not isinstance(v, (int, float)) or not math.isfinite(v) for v in vars(self).values()):
            raise ValueError("finite numeric soil inputs required")
        if not 0 <= self.wilting_point < self.field_capacity <= 1:
            raise ValueError("invalid moisture fractions")
        if min(self.rooting_depth_m, self.area_ha) <= 0 or not 0 < self.application_fraction <= 1:
            raise ValueError("invalid geometry or application fraction")
        return 1000 * (self.field_capacity - self.wilting_point) * self.rooting_depth_m


def finite_nonnegative(*values):
    return all(not isinstance(v, bool) and isinstance(v, (int, float)) and math.isfinite(v) and v >= 0 for v in values)


def step(soil, start_mm, effective_rain_mm, gross_irrigation_mm, et_demand_mm):
    cap = soil.capacity_mm()
    if not finite_nonnegative(start_mm, effective_rain_mm, gross_irrigation_mm, et_demand_mm) or start_mm > cap:
        raise ValueError("invalid water or demand")
    applied = gross_irrigation_mm * soil.application_fraction
    loss = gross_irrigation_mm - applied
    available = start_mm + effective_rain_mm + applied
    drainage = max(0, available - cap)
    actual_et = min(et_demand_mm, available - drainage)
    remaining = max(0, available - drainage - actual_et)
    return {"start_mm": start_mm, "rain_mm": effective_rain_mm,
            "gross_irrigation_mm": gross_irrigation_mm, "gross_irrigation_m3": gross_irrigation_mm * soil.area_ha * 10,
            "application_loss_mm": loss, "drainage_mm": drainage,
            "et_demand_mm": et_demand_mm, "actual_et_mm": actual_et, "unmet_et_mm": et_demand_mm - actual_et,
            "end_mm": remaining, "balance_residual_mm": start_mm + effective_rain_mm + gross_irrigation_mm - loss - drainage - actual_et - remaining}


def simulate(soil, weather, policy):
    cap = soil.capacity_mm()
    if policy not in ("none", "fixed", "threshold"):
        raise ValueError("unknown policy")
    storage = cap * .6
    rows = []
    for day, (rain, demand) in enumerate(weather, 1):
        gross = 0
        if policy == "fixed" and day % 4 == 0:
            gross = 12
        if policy == "threshold" and storage <= cap * .4:
            gross = (cap * .8 - storage) / soil.application_fraction
        row = step(soil, storage, rain, gross, demand)
        storage = row["end_mm"]
        rows.append({"day": day, **row})
    return rows


def main():
    soil = Soil()
    # 18 synthetic days: effective rain, standard water-demand estimate.
    weather = [(0, 5)] * 7 + [(18, 4)] + [(0, 6)] * 6 + [(9, 5)] + [(0, 5)] * 3
    writer = csv.writer(sys.stdout, lineterminator="\n")
    for i, p in enumerate(("none", "fixed", "threshold")):
        for j, row in enumerate(simulate(soil, weather, p)):
            if i == 0 and j == 0:
                writer.writerow(["policy", *row.keys()])
            writer.writerow([p, *[f"{v:.6f}" for v in row.values()]])


if __name__ == "__main__":
    main()
