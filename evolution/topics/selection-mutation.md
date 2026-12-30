# Abstract allele-frequency selection and mutation

Status: draft
Tags: evolution; population genetics; allele frequency; selection; mutation

## Concepts

In an abstract two-state population with frequency p and positive relative weights a and b, selection produces pa/(pa+(1−p)b). Symmetric state switching then gives s(1−u)+(1−s)u.

## Worked example

Neutral weights and no state switching leave the starting frequency unchanged.

## Limitations and safety

Purely mathematical toy with invented weights, no species, traits, genetic targets or experimental guidance. Ignores drift and structure.

## Simulation

Run [simulation.py](../simulations/selection-mutation/simulation.py) with Python 3.10+; standard-library-only standalone synthetic CSV. [Tests](../simulations/selection-mutation/test_simulation.py) check model properties. Related interactive source (not the identical model): [evolution.js](https://github.com/faheemkhaskheli9/Simulations/blob/main/src/sims/evolution.js).

## Further reading

- [OpenStax Biology 2e §19.2](https://openstax.org/books/biology-2e/pages/19-2-population-genetics) — foundational concept; checked 2026-12-30. Original teaching model; independent review pending.
