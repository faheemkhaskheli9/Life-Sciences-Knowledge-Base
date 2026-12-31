# Techno-economics, benchmarks and environmental performance

Status: draft
Tags: unit economics; land efficiency; LCA; energy intensity; water use; carbon; yield; sensitivity

## Measurement boundaries

Use marketable fresh mass (or actual sold mass for commercial unit economics). Record crop, variety, cycle, fraction sold, weather, facility technology, operating dates, meters, electricity source, and whether nursery, cooling, packaging, transport, input production and discarded crops are included. Report kg per net canopy m²/year separately from kg per entire farm footprint m²/year; do not multiply an already footprint-normalized figure by number of layers.

## Published benchmark findings (not guarantees)

| Evidence | Reported result | Interpretation |
|---|---|---|
| 2025 productivity/resource review | Lettuce mean ~60 kg fresh/m²/year from literature vs ~105 from company declarations; medians ~48 and ~70 | Net cultivated surface, different samples/reporting |
| Same review | ~0.08–0.13 kg fresh/kWh; roughly 140 g fresh/L | Reciprocal energy ~7.7–12.5 kWh/kg, water ~7.1 L/kg; study scopes vary |
| Energy benchmarking literature | Around 10–18 kWh per kg | Cross-facility benchmark range, not a target |
| 2026 LCA quantitative review | Median lettuce energy 18 kWh/kg, water 15 L/kg | Harmonization matters; medians need not describe the same facility |
| 2024 multi-system meta-analysis | CEA tends to yield more, but uses more energy and has higher warming potential | Crop and production system heterogeneity |
| 2024 UK commercial LCA | Electricity and substrate important; climate outcome depends on energy source | One facility and scenarios, not universal |
| 2026 modeled economics papers | Cost decreases in high light-use-efficiency scenarios | Predictions depend on future crop performance, design and prices, not proven farm margins |

These are fresh-weight values; comparisons must use a common functional unit and system boundary. Model estimates and company statements are not equivalent to independently metered commercial outcomes.

## Accounting model

Let F = total building floor area, u = net rack-footprint fraction, L = layers, A=F×u×L net growing area. Given harvestable crop density d plants/m², mean fresh weight w kg/plant, cycles c/year and marketable fraction m, annual marketable mass = A×d×w×c×m. Apply capacity utilization separately if d or c were potential rather than realized. Actually sold mass = marketable mass × sell-through; never assume every harvest sells.

Total energy is measured lighting + HVAC + pumps + dehumidification + other relevant equipment. Energy intensity = total kWh / marketable kg (specify sold if different). Water intensity = total make-up liters / marketable kg. Electricity operational emissions = kWh × grid kgCO₂e/kWh; a full life-cycle footprint also includes buildings, racks, LED manufacture, nutrients, media, cold chain, fuel, packaging, losses and end-of-life. Avoid treating annual solar production as proof of 24/7 power coverage, or treating building footprint reduction as total land savings without upstream land use.

## Techno-economics

Income = sold kg × actual realized net price (contract/wholesale, not assumed retail). Include seeds, substrate, fertilizer, source water and treatment, electricity including demand charges, labor, maintenance, rent, packaging, testing, disposal, delivery, admin, equipment replacement and commissioning. Separate variable expenditure, fixed overhead and annualized capital/financing. Report cash operating surplus separately from modeled cost recovery and accounting profit; tax and financing require local analysis. Break-even unit cost = total annual cost / sold kg. Negative surplus is possible even with high yield. Stress-test tariffs, yield, marketable fraction, demand, wage costs, HVAC performance, outage loss and replacement life.

## Illustrative worked example

Assume 20 m² floor × 0.5 rack coverage × 4 tiers = 40 m² canopy. At 250 µmol/m²/s, 16 h/day, PPE 2.8 and capture 0.85, modeled lighting ≈67.2 kWh/day. Let lights operate 365 days, other electricity 60% of lighting (placeholder), gross canopy yield 65 kg/m²/year and marketable fraction 90%; then annual energy ≈39,300 kWh and marketable output 2,340 kg, about 16.8 kWh/kg. A tariff scenario of 40 fictional currency units/kWh implies ~672 currency units/kg in energy alone, before all other costs. This is arithmetic, not a market quote or yield forecast. 

## Comparative life-cycle assessment

Compare equivalent local product delivered at the same time/quality by open field, passive greenhouse, sun-assisted controlled greenhouse and fully indoor racks. Include functional unit, geography, energy mix, lost yield, allocation, water scarcity, land use, emissions, nutrient leakage, waste and supply logistics. Run sensitivity across energy mixes and seasonal climate. A reduction in water or footprint does not imply a reduction in climate impact; avoid blanket sustainability claims.

[Standalone feasibility model](../simulations/vertical-farm-feasibility/simulation.py) emits deterministic synthetic scenarios; [tests](../simulations/vertical-farm-feasibility/test_simulation.py) verify arithmetic, boundaries and invalid inputs. It is not a crop-growth, engineering-sizing or investment forecast.

## Further reading

- [2025 productivity and resource review](https://doi.org/10.1007/s13593-025-01055-w) — retrieved 2026-12-31; consult the full source for methods, geography and applicability.
- [Energy efficiency benchmark](https://www.sciencedirect.com/science/article/pii/S2451904924007832) — retrieved 2026-12-31; consult the full source for methods, geography and applicability.
- [2026 LCA quantitative review](https://www.sciencedirect.com/science/article/pii/S2213138826008453) — retrieved 2026-12-31; consult the full source for methods, geography and applicability.
- [2024 comparative meta-analysis](https://www.sciencedirect.com/science/article/pii/S0959652624025915) — retrieved 2026-12-31; consult the full source for methods, geography and applicability.
- [2024 UK case LCA](https://www.sciencedirect.com/science/article/pii/S0959652624027732) — retrieved 2026-12-31; consult the full source for methods, geography and applicability.
- [2026 integrated cost model](https://doi.org/10.1016/j.enconman.2025.120646) — retrieved 2026-12-31; consult the full source for methods, geography and applicability.
- [2026 crop performance targets](https://doi.org/10.3389/fsufs.2026.1833809) — retrieved 2026-12-31; consult the full source for methods, geography and applicability.
- [2025 energy demand review](https://www.nature.com/articles/s44264-025-00091-z) — retrieved 2026-12-31; consult the full source for methods, geography and applicability.
