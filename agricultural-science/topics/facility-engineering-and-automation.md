# Facility engineering, sensors and AI automation

Status: draft
Tags: LED lighting; HVAC; humidity; climate control; IoT; PLC; computer vision; robotics; digital twins

## Facility architecture

Define total footprint, rack area fraction and layers separately. Allow for aisles, propagation, reservoirs, maintenance, loading, utilities, storage and processing. Map light/shadow, air movement, vertical temperature gradients, drainage and access. Verify load capacity, water weight, corrosion, fire protection, waterproofing, electrical zoning, worker access and egress through qualified local engineers. Design against worst seasonal outdoor temperature and humidity, not annual averages.

Subsystems: racks and trays; LED drivers and fixtures; reservoir and distribution pumps; filtration/appropriate treatment; fans; HVAC and dehumidification; heat rejection; drainage and leak sensors; controls; clean propagation/packing rooms; meters; standby equipment. Choose materials suited to food-zone use and cleaning. Use licensed design for electrical and structural installation.

## Light and energy calculations

Fixture efficacy PPE = emitted PPF / electric W (µmol/J). If canopy capture fraction f is known, the idealized lighting power across growing area A is P(W) = PPFD × A / (PPE × f). Example assumptions: PPFD=250, PPE=2.8 µmol/J, f=0.85, A=40 m² → 4.20 kW of lighting; 16 hours gives 67.2 kWh/day. Both PPE and capture must be measured or justified; photoperiod will vary with crop stage and shading. Map PPFD at canopy height, assess uniformity and metered power. Lux is a human-vision metric and not equivalent to PPFD.

Lighting ultimately contributes substantial thermal load. Plants release water vapor; cooling and dehumidification require both sensible and latent removal. Heat released/removed by lights, fans, pumps, envelope, people and air exchange must be counted. As a conceptual approximation, evaporating 1 kg water near room temperature consumes roughly 2.4 MJ (0.67 kWh) of latent heat; equipment electricity is not equal to latent load. Evaluate coil conditions, duty cycle, COP, condensate, ventilation and reheating. Optimize jointly: changing light affects crop transpiration and HVAC load. Meter lights, HVAC, water circulation, refrigeration, controls and packing separately.

## Sensing and controls

| Signal | Sensor/record | Failure checks |
|---|---|---|
| Air temperature and RH | Distributed calibrated probes | Stratification, drift, condensation |
| Light/PPFD | Quantum sensor | Spatial nonuniformity, fouling |
| CO₂ | Calibrated CO₂ instrument | Leakage, supply and worker exposure |
| Water pH/EC/temperature/DO | Appropriate water probes | Calibration, fouling, reference checks |
| Tank level, flow, pressure, leaks | Level/flow/pressure/leak sensors | Dry-run, blockage, broken line |
| Electricity | Submeters and power logging | Meter scope, clock alignment |
| Crop phenotype | Cameras, scales, batch records | Lighting/domain shift, representative samples |

Use local PLC/industrial controllers for bounded control, watchdogs and safety interlocks; send timestamped telemetry via MQTT or other authenticated transport to a time-series store. Batch/zone identity, units, calibration version and missing-data flags belong in the data schema. Cloud dashboards should not be necessary for pump, climate or alarm operation. Keep control network segmented; role-based access, audit logs, backups, safe restart and physical fallbacks.

## AI and robotics

Start with rules, alarms and baselines, then evaluate models for vision-based germination/leaf area, biomass estimation, defect screening, environmental anomaly detection, yield forecasting and predictive maintenance. Validate on new cultivars/batches/sites; avoid leakage between frames of the same plant. Track alert precision, recall, delay, false alarms and operational value; use human review. Model predictive control or digital twins can explore constrained energy/crop trade-offs, but require measured model error, independent safety interlocks, simulation tests and gradual commissioning. Robots may seed, transplant, move trays, harvest or pack; assess food-zone hygiene, throughput, downtime and changeover.

See [Engineering KB](https://github.com/faheemkhaskheli9/Engineering-Knowledge-Base) and [AI KB](https://github.com/faheemkhaskheli9/AI-Knowledge-Base) for control and AI fundamentals.

## Further reading

- [Virginia Tech LED lighting](https://www.pubs.ext.vt.edu/content/pubs_ext_vt_edu/en/SPES/spes-823-how-to-choose-the-right-LED-grow-lights-for-your-plants.html) — retrieved 2026-12-31; consult the full source for methods, geography and applicability.
- [Cornell handbook](https://cea.cals.cornell.edu/files/2019/06/Cornell-CEA-Lettuce-Handbook-.pdf) — retrieved 2026-12-31; consult the full source for methods, geography and applicability.
- [Energy efficiency benchmarking](https://www.sciencedirect.com/science/article/pii/S2451904924007832) — retrieved 2026-12-31; consult the full source for methods, geography and applicability.
- [Model-based viability benchmark](https://doi.org/10.1016/j.enconman.2025.120646) — retrieved 2026-12-31; consult the full source for methods, geography and applicability.
