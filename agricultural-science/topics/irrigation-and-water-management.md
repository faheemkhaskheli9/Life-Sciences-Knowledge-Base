# Irrigation and agricultural water management

Status: draft
Tags: irrigation; drip irrigation; sprinkler; flood irrigation; evapotranspiration; soil water balance; salinity; Indus basin

## Irrigation technology

| Method | Application | Trade-offs |
|---|---|---|
| Basin/furrow/border | Gravity and surface distribution | Simple infrastructure in suitable conditions; leveling, runoff, infiltration variation |
| Sprinkler / pivot | Pressurized overhead distribution | Flexible coverage; wind drift, evaporation, pressure/energy, wet foliage |
| Drip or micro-irrigation | Localized emitters near roots | Potentially efficient; filtration, clogging, uniformity, maintenance |
| Subsurface drip | Buried laterals | Reduced surface wetting; harder inspection and root intrusion |
| Supplemental irrigation | Adds water during rainfall gaps | Seasonal scheduling and allocation constraints |

Differentiate source withdrawals, conveyance, application, crop evapotranspiration, drainage, return flows and consumptive use. Improved on-farm efficiency does not guarantee basin-level water savings: return flows, expanded area and higher crop consumption can change net depletion.

## Crop water demand

FAO-56 uses reference evapotranspiration ET0 and crop coefficients Kc: standard-condition ETc=Kc×ET0. Kc varies with crop stage and conditions; a dual coefficient separates basal crop transpiration and soil evaporation. Actual evapotranspiration may decline when water stress occurs. Use quality-controlled local weather observations and calibrated crop/soil assumptions; do not transplant greenhouse or another climate's coefficients directly.

For a root-zone bucket above PWP: S(t+1)=S(t)+effective rain+stored irrigation−actual ET−drainage, with explicit runoff and other inputs if included. Storage is bounded by TAW; overflow can drain or run off depending on soil conditions. Rooting depth and FC/PWP vary with soil. Irrigation application efficiency eta relates net stored input to gross applied volume in simplified arithmetic; measured uniformity and water losses are distinct. 1 mm over 1 ha = 10 m³. Example: 5 mm net over 2 ha is 100 m³; if illustrative application efficiency is 0.75, gross delivery is 133.3 m³, excluding separate conveyance losses.

## Monitoring and scheduling

Soil moisture probes require local calibration, representative depths/locations, maintenance and interpretation of texture and salinity effects. Tensio/soil-water potential sensors measure a different variable from volumetric moisture. Combine observations with ET estimates, rain gauges, crop phenology, weather forecasts, pump flow meters and field checks. A threshold based on allowable depletion is a modeling assumption, not a universal crop prescription. Crop water productivity = marketable mass / specified water denominator; use common boundaries for comparisons.

## Water and nutrient quality

Analyze irrigation supply before design: EC, relevant ions, sodium-related parameters, alkalinity, contaminants, microbiological quality where relevant and changes by season. Map drainage, water-table depth and saline zones. Use qualified local review of treatment, discharge and reuse. Closed nutrient recirculation in [hydroponics](growing-systems-and-water.md) has a different boundary than field irrigation.

## Pakistan and Indus basin

The World Bank's Indus groundwater study documents interactions between canal supply, aquifers, pumping, evaporation, salinity and drainage. Evaluate irrigation reliability and groundwater quality at the site rather than generalizing across Sindh. Review actual allocation/supply rights, pumping head/energy, seasonal canal delivery, field leveling, soil quality and return flows with water professionals. This note contains no prescribed local water allocation, pump sizing or crop irrigation calendar.

## Simulation and evaluation

The [soil-water balance simulation](../simulations/root-zone-water-balance/simulation.py) compares no irrigation, fixed-interval application and a threshold policy on a synthetic weather sequence, reporting applied water, losses, unmet ET and conservation residual. It is not a calibrated irrigation controller or yield model. Compare with measured field moisture and flow before adapting any policy. Record pumping costs, time, stress/quality, downstream effects and seasonal variability.

## Further reading

- [FAO Irrigation and Drainage Paper 56, crop evapotranspiration](https://www.fao.org/4/X0490E/x0490e0a.htm) — retrieved 2026-12-31.
- [FAO Paper 56, single crop coefficient](https://www.fao.org/4/X0490E/x0490e0b.htm) — retrieved 2026-12-31.
- [University of Minnesota Extension, ET-based irrigation scheduling/water balance](https://extension.umn.edu/natural-resources/conservation/agricultural-soil-and-water/irrigation/evapotranspiration-based-irrigation-scheduling-or-water-balance-method) — retrieved 2026-12-31.
- [FAO, Water Quality for Agriculture, salinity](https://www.fao.org/4/T0234e/T0234E02.htm) — retrieved 2026-12-31.
- [University of Minnesota Extension, Soil properties](https://extension.umn.edu/natural-resources/conservation/agricultural-soil-and-water/soil-properties) — retrieved 2026-12-31.
- [World Bank (2021), Groundwater in Pakistan’s Indus Basin: Present and Future Prospects](https://documents1.worldbank.org/curated/en/501941611237298661/pdf/Groundwater-in-Pakistan-s-Indus-Basin-Present-and-Future-Prospects.pdf) — retrieved 2026-12-31.
