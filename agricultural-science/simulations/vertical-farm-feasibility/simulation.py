"""Synthetic annual vertical-farm accounting; not a crop or engineering forecast.

Python 3.10+, standard library. All prices are fictional currency units (CU).
"""
import csv
from dataclasses import dataclass, replace
import math
import sys


@dataclass(frozen=True)
class Scenario:
    footprint_m2: float = 20
    rack_fraction: float = 0.5
    tiers: int = 4
    ppfd_umol_m2_s: float = 250
    photoperiod_h: float = 16
    fixture_efficacy_umol_j: float = 2.8
    capture_fraction: float = 0.85
    lighting_days: int = 365
    other_energy_ratio: float = 0.6
    gross_kg_m2_year: float = 65
    marketable_fraction: float = 0.9
    sell_through: float = 0.95
    water_l_per_marketable_kg: float = 15  # assumed intake, not measured
    tariff_cu_per_kwh: float = 40
    grid_kg_co2e_per_kwh: float = 0.4
    price_cu_per_sold_kg: float = 1200
    variable_cu_per_gross_kg: float = 120
    fixed_annual_cu: float = 180_000
    capital_cu: float = 900_000
    capital_life_years: float = 5

    def validate(self):
        for name, value in vars(self).items():
            if isinstance(value, bool) or not isinstance(value, (int, float)) or not math.isfinite(value):
                raise ValueError(f"{name} must be a finite number")
            if value < 0:
                raise ValueError(f"{name} must be nonnegative")
        for name in ("footprint_m2", "ppfd_umol_m2_s", "photoperiod_h",
                     "fixture_efficacy_umol_j", "gross_kg_m2_year",
                     "capital_life_years"):
            if getattr(self, name) <= 0:
                raise ValueError(f"{name} must be positive")
        for name in ("rack_fraction", "capture_fraction", "marketable_fraction", "sell_through"):
            if not 0 < getattr(self, name) <= 1:
                raise ValueError(f"{name} must be in (0, 1]")
        if type(self.tiers) is not int or self.tiers < 1:
            raise ValueError("tiers must be a positive integer")
        if type(self.lighting_days) is not int or not 1 <= self.lighting_days <= 365:
            raise ValueError("lighting_days must be an integer in [1, 365]")
        if self.photoperiod_h > 24 or self.lighting_days * self.photoperiod_h > 8760:
            raise ValueError("lighting hours exceed annual hours")


def calculate(s: Scenario) -> dict[str, float]:
    """Yield is an independent assumption, not inferred from photons."""
    s.validate()
    area = s.footprint_m2 * s.rack_fraction * s.tiers
    dli = s.ppfd_umol_m2_s * s.photoperiod_h * 3600 / 1e6
    lights_kw = s.ppfd_umol_m2_s * area / (s.fixture_efficacy_umol_j * s.capture_fraction * 1000)
    lighting_kwh = lights_kw * s.photoperiod_h * s.lighting_days
    other_kwh = lighting_kwh * s.other_energy_ratio
    total_kwh = lighting_kwh + other_kwh
    gross = area * s.gross_kg_m2_year
    marketable = gross * s.marketable_fraction
    sold = marketable * s.sell_through
    water = marketable * s.water_l_per_marketable_kg
    electric_cost = total_kwh * s.tariff_cu_per_kwh
    operating_cost = electric_cost + gross * s.variable_cu_per_gross_kg + s.fixed_annual_cu
    capital_recovery = s.capital_cu / s.capital_life_years
    modeled_cost = operating_cost + capital_recovery
    revenue = sold * s.price_cu_per_sold_kg
    return {
        "canopy_m2": area,
        "dli_mol_m2_day": dli,
        "light_kw": lights_kw,
        "lighting_kwh_year": lighting_kwh,
        "other_kwh_year": other_kwh,
        "total_kwh_year": total_kwh,
        "gross_kg_year": gross,
        "marketable_kg_year": marketable,
        "sold_kg_year": sold,
        "kwh_per_marketable_kg": total_kwh / marketable,
        "kwh_per_sold_kg": total_kwh / sold,
        "water_l_year": water,
        "water_l_per_sold_kg": water / sold,
        "electricity_kg_co2e_year": total_kwh * s.grid_kg_co2e_per_kwh,
        "electricity_kg_co2e_per_sold_kg": total_kwh * s.grid_kg_co2e_per_kwh / sold,
        "electricity_cost_cu_year": electric_cost,
        "operating_cost_cu_year": operating_cost,
        "simple_capital_recovery_cu_year": capital_recovery,
        "revenue_cu_year": revenue,
        "operating_surplus_cu_year": revenue - operating_cost,
        "modeled_surplus_after_capital_cu_year": revenue - modeled_cost,
        "modeled_breakeven_cu_per_sold_kg": modeled_cost / sold,
    }


def scenarios():
    base = Scenario()
    # Single-variable sensitivities plus combined downside; not probabilistic.
    return {
        "base": base,
        "higher_tariff": replace(base, tariff_cu_per_kwh=60),
        "lower_yield": replace(base, gross_kg_m2_year=45),
        "better_fixture": replace(base, fixture_efficacy_umol_j=3.5),
        "higher_other_load": replace(base, other_energy_ratio=1.1),
        "lower_sellthrough": replace(base, sell_through=0.7),
        "low_carbon_grid": replace(base, grid_kg_co2e_per_kwh=0.08),
        "combined_downside": replace(base, tariff_cu_per_kwh=60, gross_kg_m2_year=45,
                                     marketable_fraction=0.8, sell_through=0.7,
                                     other_energy_ratio=1.1),
    }


def main():
    results = {name: calculate(s) for name, s in scenarios().items()}
    writer = csv.writer(sys.stdout, lineterminator="\n")
    writer.writerow(["scenario", *next(iter(results.values())).keys()])
    for name, result in results.items():
        writer.writerow([name, *(f"{value:.6f}" for value in result.values())])


if __name__ == "__main__":
    main()
