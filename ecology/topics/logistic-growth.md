# Logistic population growth

Status: draft
Tags: population dynamics; density dependence; carrying capacity

## Concepts

The logistic model dN/dt=rN(1−N/K) introduces finite carrying capacity K. For N₀>0 and r≥0, N(t)=K/[1+(K/N₀−1)e^(−rt)]. A population below K grows toward it; one above K declines toward it. N=0 and N=K are equilibria.

## Worked example

With illustrative K=100, N₀=10, r=0.2 per unit time, the population rises smoothly toward 100 instead of growing indefinitely.

## Limitations and safety

Continuous deterministic, constant parameters, no migration, species interactions, age structure, stochasticity or real habitat management predictions.

## Simulation

Run [simulation.py](../simulations/logistic-growth/simulation.py) with Python 3.10+; standard-library-only standalone synthetic CSV. [Tests](../simulations/logistic-growth/test_simulation.py) check model properties. Related interactive code (not necessarily the same model): [ecosystem.js](https://github.com/faheemkhaskheli9/Simulations/blob/main/src/sims/ecosystem.js).

## Further reading

- [OpenStax Biology 2e §45.4](https://openstax.org/books/biology-2e/pages/45-4-population-dynamics-and-regulation) — foundational reference; checked 2026-12-30. Original educational example; independent review pending.
