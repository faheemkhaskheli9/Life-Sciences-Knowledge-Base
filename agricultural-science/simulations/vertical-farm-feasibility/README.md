# Vertical-farm feasibility scenario calculator

Run `python simulation.py` for deterministic CSV and `python -m unittest -v` for tests. Python 3.10+, no dependencies or seed. Edit the immutable Scenario defaults in code for alternative values. All inputs are synthetic; no measured farm data, currency quotes, growth predictions, HVAC sizing, safety design or investment recommendation.

- Net canopy area = facility footprint × rack coverage × tiers.
- Light demand = PPFD × canopy area / (fixture photon efficacy × capture fraction); DLI integrates PPFD over photoperiod.
- Other electricity is an explicitly assumed ratio; replace with measured subsystem consumption. It is not a climate model.
- Gross annual fresh-mass yield per canopy area is independent of light, operating days, crop cycle and other inputs; test combinations carefully and never infer biological feasibility from arithmetic alone.
- Water intake per marketable kg is an assumed aggregate, not a reservoir simulation. The benchmark literature reports heterogeneous boundaries.
- Cost includes variable cost on gross mass, annual overhead, electricity and simple straight-line capital recovery; excludes financing, discounting, taxes and detailed tariff structure. Operational electricity CO₂e is not a full LCA.
- Zero marketable/sold output is excluded because per-kg KPIs are undefined; outages or failed harvests require a separate cash-loss analysis.

See [economics and environment](../../topics/economics-and-environment.md) for the model's accounting assumptions and sources.
