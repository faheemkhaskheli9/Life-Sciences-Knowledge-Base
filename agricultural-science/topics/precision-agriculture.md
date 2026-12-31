# Precision agriculture and remote sensing

Status: draft
Tags: precision agriculture; remote sensing; satellite imagery; NDVI; GNSS; variable rate application; drones; crop monitoring

## Concept and decision loop

Precision agriculture uses spatially and temporally resolved information to adapt farm decisions to local variability. The loop is observe → georeference/quality-check → estimate → ground-truth → decide → execute → measure outcomes. Tools: GNSS positioning and guidance, field geometry/GIS, soil sampling, yield monitors, UAV and satellite imagery, connected weather/soil sensors, variable-rate machinery and farm management software. Do not confuse a sensor map with a validated prescription map.

## Remote sensing

Optical imagery measures reflectance in spectral bands; thermal imagery measures radiance related to surface temperature; radar responds to surface/moisture/geometry factors and can complement optical observations. Sentinel-2 and Landsat provide public multispectral observations, with different spectral/spatial/temporal properties. Always use appropriate processing level, quality/cloud masks, scale/offset, sensor band definitions, spatial reference and acquisition date; atmospheric corrections and cross-sensor consistency matter.

NDVI=(NIR−red)/(NIR+red). For physical reflectance NIR=0.60 and red=0.20, NDVI=0.50. If denominator is zero or pixel/cloud is invalid, mark missing rather than interpret as zero. NDVI is associated with vegetation greenness, but soil background, shadows, crop stage, dense canopy saturation and viewing conditions confound it. A low value cannot identify a disease, nutrient deficit or water stress without additional evidence. Red-edge, shortwave infrared, thermal and other indices may add information subject to validation.

## Farm data and ML workflow

1. Register field boundaries, crop/cultivar, planting date, management history, soil zones and observation timestamps.
2. Align imagery and ground samples; retain QA flags, pixel validity, projection, resolution, scale and uncertainty. Do not interpolate cloud gaps as observations.
3. Analyze within-field variability and time-series deviations versus historical/appropriate baselines. Use sampling plans to investigate ambiguous zones.
4. Train yield, weed, disease or moisture-risk models only with labeled field data. Use held-out farms/seasons and spatial block splits to control leakage; record calibration, uncertainty, class imbalance, latency, error by crop/region and abstention.
5. Evaluate decisions against a uniform baseline in replicated strips or randomized plots; account for input costs, crop quality, environmental outcomes, operator effort and false alarms.

| Problem | Candidate evidence | Evaluation |
|---|---|---|
| Crop vigor monitoring | Optical indices and time series | agreement with field observations |
| Irrigation anomaly | Moisture, weather, thermal, flow | calibrated stress/flow checks |
| Weed/crop detection | Camera imagery plus field labels | per-class precision/recall by site |
| Yield forecasting | Yield monitor, weather, phenology | out-of-season MAE and bias |
| Variable-rate management | soil/yield maps and experiments | incremental outcomes vs uniform rate |

## Technology and constraints

GNSS/RTK and guidance improve spatial repeatability when supported by correction coverage, terrain and equipment accuracy; not all farms need centimeter positioning. Use field metadata and coordinate transforms to prevent treating longitude/latitude as meters. Variable-rate decisions need locally calibrated agronomy, compatible machinery and measured execution. Drones require lawful operation, safe site access, appropriate permissions and validated processing. For small farms, shared services and phone-based data collection may be more practical than hardware ownership. Preserve farmer data rights, consent, access controls and data export options.

[NDVI simulation](../simulations/field-ndvi/simulation.py) uses synthetic reflectance and explicit validity masks; it illustrates zone aggregation, not a satellite processing chain or automated agronomic diagnosis. See [irrigation](irrigation-and-water-management.md), [robotics](agricultural-robotics.md) and [autonomous farming](autonomous-farming.md).

## Further reading

- [USDA ERS (2023), Precision Agriculture in the Digital Era](https://ers.usda.gov/publications/105893) — retrieved 2026-12-31.
- [USDA ARS, Benefits and Evolution of Precision Agriculture](https://www.ars.usda.gov/oc/utm/benefits-and-evolution-of-precision-agriculture/) — retrieved 2026-12-31.
- [USGS, Landsat Normalized Difference Vegetation Index](https://www.usgs.gov/landsat-missions/landsat-normalized-difference-vegetation-index) — retrieved 2026-12-31.
- [ESA, Sentinel-2 plant health](https://www.esa.int/articles/about-us/directorates/earth-observation-programmes/copernicus/sentinel-2/plant-health) — retrieved 2026-12-31.
- [FAO (2022), State of Food and Agriculture: Leveraging agricultural automation](https://www.fao.org/family-farming/detail/en/c/1613700/) — retrieved 2026-12-31.
