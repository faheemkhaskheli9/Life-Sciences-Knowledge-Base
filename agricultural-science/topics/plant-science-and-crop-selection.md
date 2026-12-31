# Plant science, crop selection and cultivation

Status: draft
Tags: photosynthesis; crop physiology; DLI; VPD; hydroponic crops; lettuce; basil; microgreens

## Plant physiology

Photosynthesis fixes carbon using radiant energy; respiration consumes stored chemical energy. Net biomass depends on absorbed light, leaf area, CO₂, temperature, water and nutrient availability. The crop's harvest index, dry matter fraction, growth duration and sellable quality determine fresh marketable yield. A high humidity microclimate can alter stomatal function, calcium transport and disease risk. Rapid growth with insufficient calcium delivery can cause lettuce tipburn even when solution calcium is adequate.

PAR conventionally spans 400–700 nm. PPF measures emitted photons (µmol/s); PPFD measures arriving photosynthetic photons per area (µmol/m²/s). Daily light integral (DLI, mol/m²/day) is the integral of PPFD over a day. Light intensity, spectrum, duration, distribution, canopy height and genotype interact; continuous lighting is not universally tolerated. Blue, red, green and far-red light affect morphology and photosynthesis differently; no universal red-to-blue ratio exists.

Air VPD is the difference between saturation vapor pressure and actual vapor pressure: VPD_air = e_s(T_air) × (1−RH/100). Leaf VPD is e_s(T_leaf) − e_air; use leaf temperature to avoid confusing the two. A common saturation-pressure approximation is e_s(T)=0.6108 exp(17.27T/(T+237.3)) kPa (T in °C). VPD is diagnostic, not a universal target. Monitor actual canopy temperature and airflow. Root temperature and dissolved oxygen affect nutrient absorption and respiration.

## Crop choice

| Category | Examples | Relative fit for stacked electric-light systems | Key constraint |
|---|---|---|---|
| Leafy greens | Lettuce, arugula, kale, pak choi, spinach | Usually favorable | Tipburn, bolting, disease, perishable demand |
| Culinary herbs | Basil, mint, cilantro, parsley | Often favorable if buyers pay | Aroma, regrowth, cultivar, longer residence |
| Microgreens | Radish, broccoli, pea shoots | Often favorable at niche scale | Seed cost, hygiene, short shelf life |
| Fruiting | Strawberry, tomato, peppers, cucumbers | Context-dependent | Pollination, trellising, pruning, longer light exposure |
| Transplants/nursery | Seedlings, cuttings | Useful where uniformity or scheduling matters | Hardening, cultivar rights, customer demand |
| Staple / bulky crops | Rice, wheat, maize, potato | Usually unfavorable under fully artificial light | Low price per kg or long cycles, volume, energy |

Mushrooms are fungi and have distinct substrate, humidity and gas-exchange requirements; insect/fish production is not plant photosynthesis and should be analyzed separately. Medicinal or specialty crops need applicable legal and quality controls.

## Illustrative lettuce reference points (not a universal recipe)

Cornell's raft-greenhouse study described a site-specific DLI near 17 mol/m²/day and cultivar/airflow interactions; UGA describes common leafy-green light requirements broadly around 12–17 mol/m²/day and cool conditions. UF/IFAS small-system guidance gives EC 1.2–1.8 mS/cm and DO around 5 mg/L; actual targets vary by water source, plant stage and method. The Cornell example gives nutrient-solution pH 5.6–6.0. Treat these values as starting references for supervised experiments, not instructions for unattended production. Distinguish total solution EC from fertilizer contribution against source water.

## Worked photon example

250 µmol/m²/s for 16 h gives 14.4 mol/m²/day (250 × 16 × 3600 / 1,000,000). This is a light accounting identity, not a proof that any variety will achieve a particular yield. Reducing DLI, changing spacing or increasing photon efficacy can reduce energy per kg only if marketable yield and quality are maintained.

## Measurements and research

Track germination, days to transplant/harvest, fresh and dry mass, leaf area, quality defect rate, uniformity, root health, shelf life and nutrient composition where analyzed. Randomize cultivars across spatial blocks and repeat independent batches. Keep harvest stage, moisture content and marketable definition constant for comparisons. Do not infer health or nutritional superiority solely from a controlled environment.

## Further reading

- [Cornell CEA lettuce handbook](https://cea.cals.cornell.edu/files/2019/06/Cornell-CEA-Lettuce-Handbook-.pdf) — retrieved 2026-12-31; consult the full source for methods, geography and applicability.
- [UGA CEA basics](https://fieldreport.caes.uga.edu/publications/B1595/controlled-environment-agriculture-basics/) — retrieved 2026-12-31; consult the full source for methods, geography and applicability.
- [UF/IFAS small hydroponic lettuce systems](https://ask.ifas.ufl.edu/publication/HS1422) — retrieved 2026-12-31; consult the full source for methods, geography and applicability.
- [Vertical farming productivity review](https://doi.org/10.1007/s13593-025-01055-w) — retrieved 2026-12-31; consult the full source for methods, geography and applicability.
