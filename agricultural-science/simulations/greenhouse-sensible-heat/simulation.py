"""Synthetic steady-state sensible load at a fixed indoor temperature."""
import csv
from dataclasses import dataclass, replace
import math
import sys


@dataclass(frozen=True)
class Inputs:
    floor_m2: float = 100
    envelope_m2: float = 220
    envelope_u_w_m2_k: float = 4
    outside_c: float = 30
    target_inside_c: float = 26
    solar_w_m2: float = 500
    effective_absorption: float = 0.5
    ventilation_m3_s: float = 1
    internal_w: float = 500
    air_density_kg_m3: float = 1.2
    air_cp_j_kg_k: float = 1005


def calculate(s):
    if any(isinstance(v, bool) or not isinstance(v, (float, int)) or not math.isfinite(v) for v in vars(s).values()):
        raise ValueError("finite numeric inputs required")
    if min(s.floor_m2, s.envelope_m2, s.air_density_kg_m3, s.air_cp_j_kg_k) <= 0:
        raise ValueError("areas and air properties must be positive")
    if min(s.envelope_u_w_m2_k, s.solar_w_m2, s.ventilation_m3_s, s.internal_w) < 0:
        raise ValueError("negative flux or ventilation")
    if not 0 <= s.effective_absorption <= 1:
        raise ValueError("absorption fraction outside [0,1]")
    if min(s.outside_c, s.target_inside_c) <= -273.15:
        raise ValueError("temperature must exceed absolute zero")
    delta = s.outside_c - s.target_inside_c
    solar = s.floor_m2 * s.solar_w_m2 * s.effective_absorption
    envelope = s.envelope_u_w_m2_k * s.envelope_m2 * delta
    vent = s.air_density_kg_m3 * s.air_cp_j_kg_k * s.ventilation_m3_s * delta
    net = solar + envelope + vent + s.internal_w
    return {"solar_w": solar, "envelope_w": envelope, "ventilation_w": vent,
            "internal_w": s.internal_w, "net_sensible_gain_w": net,
            "heat_removal_w": max(0, net), "heat_addition_w": max(0, -net)}


def scenarios():
    base = Inputs()
    return {"hot_day": base,
            "hot_day_shaded": replace(base, effective_absorption=0.25),
            "hot_day_more_ventilation": replace(base, ventilation_m3_s=2),
            "cool_day": replace(base, outside_c=18),
            "cool_day_more_ventilation": replace(base, outside_c=18, ventilation_m3_s=2),
            "cold_night": replace(base, outside_c=12, solar_w_m2=0)}


def main():
    writer = csv.writer(sys.stdout, lineterminator="\n")
    writer.writerow(["scenario", *calculate(Inputs()).keys()])
    for name, s in scenarios().items():
        writer.writerow([name, *[f"{v:.6f}" for v in calculate(s).values()]])


if __name__ == "__main__":
    main()
