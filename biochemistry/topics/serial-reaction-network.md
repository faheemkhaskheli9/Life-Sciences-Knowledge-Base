# Abstract serial state-transition mass balance

Status: draft
Tags: biochemistry; reaction network; mass balance; conserved states

## Concepts

Sequential conversion can be represented as an abstract three-state transfer: A loses fraction u, B receives it and loses fraction v to C, and C accumulates the latter. Total is conserved for simultaneous updates.

## Worked example

With A=1, B=C=0 and fractions 0.2 and 0.3, the first step produces (0.8,0.2,0).

## Limitations and safety

Synthetic state fractions rather than kinetic constants; no real chemicals, enzymes, pathways, synthesis or laboratory conditions.

## Simulation

Run [simulation.py](../simulations/serial-reaction-network/simulation.py) with Python 3.10+; standard-library-only standalone synthetic CSV. [Tests](../simulations/serial-reaction-network/test_simulation.py) check model properties.

## Further reading

- [OpenStax Biology 2e §6.5](https://openstax.org/books/biology-2e/pages/6-5-enzymes) — foundational concept; checked 2026-12-30. Original teaching model; independent review pending.
