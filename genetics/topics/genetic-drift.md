# Genetic drift in finite populations

Status: draft
Tags: genetic drift; numerical model; simulation

## Concepts

In a neutral Wright–Fisher allele-count model, each generation draws 2N independent allele copies from the parental frequency p. The conditional expected next frequency is p, with variance p(1-p)/(2N). Fixation and loss are absorbing in the absence of mutation. Smaller populations fluctuate more strongly.

## Worked example

At p = 0.5 and N = 25 diploid individuals, the next-generation standard deviation is √(0.25/50) ≈ 0.071. This is stochastic, not a deterministic decline.

## Limitations and safety

Assumes neutral alleles, constant population size, discrete nonoverlapping generations, random sampling and no migration or mutation. Not a diagnostic or clinical genetics model.

## Simulation

Run the [standalone Python model](../simulations/genetic-drift/simulation.py) from any directory; it writes CSV to stdout and requires only Python 3.10+. See [tests](../simulations/genetic-drift/test_simulation.py). The existing [Simulations evolution module](https://github.com/faheemkhaskheli9/Simulations/blob/main/src/sims/evolution.js) offers a related interactive experiment; the local script does not depend on it. Change parameters in the script to compare hypotheses; results are synthetic, not measurements.

## Further reading

- [OpenStax textbook section](https://openstax.org/books/biology-2e/pages/19-2-population-genetics) — supports the conceptual model and assumptions; checked 2026-12-30.
