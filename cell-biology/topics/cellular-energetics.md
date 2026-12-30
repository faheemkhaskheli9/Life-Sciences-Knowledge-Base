# Cellular energetics and ATP turnover

Status: draft
Tags: ATP; ADP; energy coupling; turnover; metabolism

## Concepts

Cells couple ATP hydrolysis to energy-requiring processes; the net free-energy change includes all reactants and products, not simply breaking a bond. A toy conserved adenylate pool T=A+D uses dA/dt=k_r D−k_u A, with ATP A, ADP D, and idealized first-order regeneration and utilization. Thus A approaches Tk_r/(k_r+k_u).

## Worked example

With total pool 10 arbitrary units, regeneration 0.2/s and utilization 0.3/s, steady ATP is 4 units; starting with 8 units, the pool relaxes toward 4.

## Limitations and safety

Coarse toy balance, no AMP, phosphate, oxygen, thermodynamics, mitochondrial mechanisms or real concentrations. Not clinical or metabolic prediction.

## Simulation

Run [simulation.py](../simulations/cellular-energetics/simulation.py) with Python 3.10+; standalone, standard-library-only synthetic CSV. [Tests](../simulations/cellular-energetics/test_simulation.py) check model properties. Related existing simulator source (not necessarily the same model): [cell.js](https://github.com/faheemkhaskheli9/Simulations/blob/main/src/sims/cell.js).

## Further reading

- [OpenStax Biology 2e §6.4](https://openstax.org/books/biology-2e/pages/6-4-atp-adenosine-triphosphate) — foundational reference; checked 2026-12-30. Original teaching model; independent review pending.
