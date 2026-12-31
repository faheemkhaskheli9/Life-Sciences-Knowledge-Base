# Agricultural Science

Draft educational references; not independently reviewed. This domain covers vertical farming and controlled-environment agriculture (CEA), greenhouse farming, soil science, irrigation, precision agriculture, crop genetics, agricultural robotics and autonomous farming.

- [Topic index](INDEX.md)
- [Agent guide](AGENTS.md)
- [Sources](SOURCES.md)

Start with [Vertical farming](topics/vertical-farming.md) or [Greenhouse farming](topics/greenhouse-farming.md). For field agriculture, start with [Soil science](topics/soil-science.md), [Irrigation](topics/irrigation-and-water-management.md) and [Precision agriculture](topics/precision-agriculture.md). See [Crop genetics](topics/crop-genetics-and-breeding.md), [Agricultural robotics](topics/agricultural-robotics.md) and [Autonomous farming](topics/autonomous-farming.md) for research and technology. Engineering design, local food safety compliance and live commercial decisions require qualified review.

Run a standalone educational model from this directory:

```sh
cd simulations/vertical-farm-feasibility
python simulation.py
python -m unittest -v
```

Other models: [greenhouse heat](simulations/greenhouse-sensible-heat/README.md), [root-zone water balance](simulations/root-zone-water-balance/README.md), [field NDVI](simulations/field-ndvi/README.md), [robot coverage capacity](simulations/robot-coverage/README.md). From the repository root, run `python check_simulations.py` to validate all models.
