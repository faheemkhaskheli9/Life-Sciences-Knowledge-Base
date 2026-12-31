# Crop genetics, plant breeding and cultivar improvement

Status: draft
Tags: crop genetics; plant breeding; genomic selection; phenotyping; marker assisted selection; genotype environment interaction; seed systems

## Principles

A cultivar differs genetically from others, but observed phenotype arises from genotype, environment, management, and interactions. Target traits may include marketable yield, quality, flowering time, plant architecture, drought or salinity tolerance, disease resistance, shelf life, nutritional composition and input-use efficiency. Not all traits improve together. Genotype-by-environment interaction (G×E) means rankings may differ across sites, seasons and management systems.

Mendelian inheritance describes single or few loci under simplified assumptions; many crop traits are quantitative and affected by many loci, environmental variability and inheritance patterns. Ploidy, heterozygosity, self-pollination/outcrossing, hybrid vigor and seed propagation differ by species. Heritability is population/environment-specific and is not a fixed fraction of an individual's phenotype caused by genes. Broad-sense heritability concerns total genetic variance; narrow-sense heritability focuses on additive genetic variance under specified conditions. Under simplified quantitative genetics, expected response R≈h²S, with S the selection differential and h² narrow-sense heritability in the relevant population.

## Breeding and assessment concepts

| approach | purpose | limitation |
|---|---|---|
| Conventional selection/crossing | combine or select useful inherited variation | time, linkage, variable environment |
| Marker-assisted selection | associate marker loci with known traits | marker-trait association must hold in target population |
| Genomic selection | predict breeding values from genome-wide markers and training phenotypes | prediction accuracy falls across divergent germplasm/environments |
| Phenotyping | quantify traits with standardized assays/field observations | measurement bias and environmental effects |
| Multi-environment trials | assess yield/stability across sites and years | costly, unbalanced trial designs and confounding |
| Gene editing/transgenic methods | research tools for modifying traits | regulatory, biosafety, intellectual property and validation issues |

This is a conceptual reference, not a molecular manipulation, crossing or release protocol. Actual varietal development, seed testing, genetic-resource access, editing and approval require appropriate expertise, rights and oversight.

## Breeding objective and genotype-environment fit

Define a measurable objective before interpreting a trait. For greenhouse/vertical systems, compact canopy, harvest index, low tipburn, response to light, uniformity and crop cycle may matter; for field production, stress resilience, seasonal timing, yield stability and input performance may dominate. Measure both fresh and dry mass when water content affects interpretation. Quantify adverse correlated traits and quality constraints.

A conceptual selection index aggregates standardized predicted traits I=sum(w_i z_i), fixing units/direction and weights before evaluation. Weights represent goals and trade-offs, not objective biological truth. Validate ranking against independent environments and compare selection index results with simple baselines.

## Data, ML and evidence

Use genotype/marker identifiers, environmental records and management metadata; verify provenance, missingness and relatedness. Avoid leakage when closely related lines or repeated site measurements span train/test. Separate marker associations from causal genes. Evaluate cross-validation by population/site/year, prediction accuracy, uncertainty, rank stability and realised performance in independent trials; reporting predictive correlation alone is insufficient.

Maintain diversity and avoid assuming genetically uniform crops are inherently resilient. Germplasm conservation, landraces and seed systems are linked to food security. The FAO Plant Treaty provides frameworks for access/benefit sharing within its scope; verify applicable terms, local seed laws, phytosanitary and intellectual-property requirements for each material and activity. See the [genetics domain](../../genetics/README.md), [evolution domain](../../evolution/README.md) and [plant physiology](plant-science-and-crop-selection.md).

## Further reading

- [USDA ARS, Crop Genome Sequences: A Critical Foundation for Food Security](https://www.ars.usda.gov/oc/utm/crop-genome-sequences-a-critical-foundation-for-food-security/) — retrieved 2026-12-31.
- [USDA ARS, Genomic selection in plant breeding](https://www.ars.usda.gov/research/publications/publication/?seqNo115=308931) — retrieved 2026-12-31.
- [FAO, International Treaty on Plant Genetic Resources for Food and Agriculture](https://www.fao.org/plant-treaty/overview/about-us/en) — retrieved 2026-12-31.
- [FAO (2013), Good Agricultural Practices for greenhouse vegetable crops — Mediterranean climate areas](https://www.fao.org/4/i3284e/i3284e.pdf) — retrieved 2026-12-31.
