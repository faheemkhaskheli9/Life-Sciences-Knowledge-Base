# Abstract negative feedback and homeostasis

Status: draft
Tags: physiology; homeostasis; negative feedback; relaxation

## Concepts

A scalar deviation from a reference value can illustrate negative feedback via dx/dt=−k(x−r), with solution x=r+(x₀−r)e^(−kt).

## Worked example

A normalized deviation of one falls to 1/e after one dimensionless time unit when k=1.

## Limitations and safety

An abstract control model, not a model of a particular organ, patient, clinical measurement or treatment.

## Simulation

Run [simulation.py](../simulations/homeostatic-feedback/simulation.py) with Python 3.10+; standard-library-only standalone synthetic CSV. [Tests](../simulations/homeostatic-feedback/test_simulation.py) check model properties.

## Further reading

- [OpenStax Biology 2e §33.3](https://openstax.org/books/biology-2e/pages/33-3-homeostasis) — foundational concept; checked 2026-12-30. Original teaching model; independent review pending.
