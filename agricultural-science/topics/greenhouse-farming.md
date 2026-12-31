# Greenhouse farming and protected cultivation

Status: draft
Tags: greenhouse farming; high tunnels; protected horticulture; climate control; ventilation; passive solar; shade net

## Scope and system selection

Protected horticulture moderates outdoor conditions with structures that admit sunlight and potentially control ventilation, heat, humidity and pests. It differs from a closed artificially illuminated plant factory, although both fall under [controlled-environment agriculture](vertical-farming.md). Distinguish rain shelters, screen/shade houses, single-span and multi-span tunnels, naturally ventilated greenhouses, mechanically conditioned greenhouses and research chambers.

| Structure | Advantages | Important limitations |
|---|---|---|
| Shade or insect net house | Lower complexity, reduced radiation or insect entry | Nets alter airflow and light; limited storm/rain/thermal protection |
| High tunnel | Extends seasons and protects against rain | Weather-dependent, condensation and variable temperature |
| Naturally ventilated greenhouse | Uses solar photons and passive air exchange | Hot calm days, humidity and vent geometry determine performance |
| Mechanically conditioned greenhouse | More consistent climate, optional supplemental light | Capital, cooling, water, electricity and maintenance |
| Closed LED plant factory | Precise, stackable growing area | Electric photons, heat removal, outage sensitivity |

Match the facility to crop, calendar, local wind, solar radiation, outdoor dew point, water quality, access, structural loading and buyers. Obtain engineered wind, drainage, foundation, fire, electrical and worker-safety review rather than treating illustrative dimensions as designs.

## Greenhouse physics

Shortwave sunlight reaches leaves, floor and equipment; some is reflected or transmitted and much absorbed energy becomes heat. Cover material, solar angle, dirt, screens, shade and condensation affect transmission. The greenhouse exchanges heat with outdoor air by convection, conduction, ventilation, radiation and phase change. Ventilation can remove sensible heat and vapor only within outdoor-condition limits; evaporative cooling is bounded by wet-bulb conditions and can increase moisture. Heating, mechanical cooling/dehumidification, thermal curtains and thermal storage serve different needs.

At a fixed target temperature, a simplified sensible balance uses absorbed solar heat plus internal heat, envelope exchange UA(T_out−T_in), and ventilation exchange rho×cp×Q×(T_out−T_in). All terms are W with U in W/m²/K, A in m², air density rho in kg/m³, specific heat cp in J/kg/K and volume flow Q in m³/s. Positive net sensible gain needs equal removal at the modeled target; negative gain requires heating. Crop latent flux, longwave radiation, thermal storage, dynamic weather, stratification and wind-dependent actual airflow are absent from this abstraction.

## Crop production

Field soil, containers, bags/slabs, drip fertigation and water culture support different crop geometries. Trellised fruiting crops require height, pollination and canopy management; herbs and leafy greens may fit shorter benches. Design nursery, harvest, grading and distribution with batch traceability. Greenhouse pests and diseases are not eliminated by protection; inspect incoming materials, monitor plants and apply locally approved integrated pest management under expert supervision. See [operations](operations-and-food-safety.md), [crop physiology](plant-science-and-crop-selection.md) and [growing systems](growing-systems-and-water.md).

## Sensor/energy dashboard

Measure indoor and outdoor temperature/RH, solar radiation or PPFD, leaf temperature where feasible, vent position, wind, water use, electrical and thermal energy. Record daily light integral from time-series PPFD, not a single noon reading. Evaluate humidity using dew point and air/leaf vapor pressure deficit; colder surfaces may condense water even when average RH appears acceptable. Meter total cooling/heating and production across seasons. Distinguish water withdrawn, recirculated and consumed; quantify marketable crop and failures.

## Pakistan evaluation

Compare low-cost net houses, naturally ventilated tunnels and hybrid greenhouses against outdoor and fully indoor systems at actual sites. Karachi's coastal humidity and inland Sindh heat can make evaporative cooling and ventilation outcomes different. Assess local hourly weather including extreme heat/wind, roof/ground suitability, water chemistry, grid interruptions and real buyer specifications. No local climate design condition, tariff, crop setpoint or cost is established here. Use the [greenhouse sensible-heat simulation](../simulations/greenhouse-sensible-heat/simulation.py) to understand energy accounting, not to size machinery.

## Adversarial review

Protected structures fail when passive cooling is assumed sufficient on hot/humid days, screens reduce airflow, high theoretical yield hides quality loss, or the price received differs from the retail benchmark. Compare seasonal open-field supply, marketable yield, crop quality, actual hourly loads and failure recovery before claiming economic or environmental superiority.

## Further reading

- [FAO (2013), Good Agricultural Practices for greenhouse vegetable crops — Mediterranean climate areas](https://www.fao.org/4/i3284e/i3284e.pdf) — retrieved 2026-12-31.
- [Penn State Extension, High Tunnel Production](https://extension.psu.edu/high-tunnel-production) — retrieved 2026-12-31.
- [FAO (2022), State of Food and Agriculture: Leveraging agricultural automation](https://www.fao.org/family-farming/detail/en/c/1613700/) — retrieved 2026-12-31.
- [World Bank (2021), Groundwater in Pakistan’s Indus Basin: Present and Future Prospects](https://documents1.worldbank.org/curated/en/501941611237298661/pdf/Groundwater-in-Pakistan-s-Indus-Basin-Present-and-Future-Prospects.pdf) — retrieved 2026-12-31.
