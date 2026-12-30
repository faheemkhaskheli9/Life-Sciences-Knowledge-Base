# Passive membrane transport and diffusion

Status: draft
Tags: cell membrane; concentration gradient; diffusion; mass balance

## Concepts

A permeable membrane can allow a neutral solute to diffuse down its concentration gradient. A simplified two-compartment model assumes equal fixed volumes, well-mixed compartments and linear transport: dC₁/dt=−k(C₁−C₂), dC₂/dt=+k(C₁−C₂), k in s⁻¹. The mean concentration is conserved and the difference decays as exp(−2kt).

## Worked example

If C₁=8 and C₂=2 mol/m³ with k=0.1 s⁻¹, the model approaches 5 mol/m³ on each side. After 5 seconds the concentrations are approximately 6.104 and 3.896 mol/m³.

## Limitations and safety

Toy passive-solute model only. Does not include electrochemical gradients, osmosis, real membrane area, cell metabolism, active transport or clinical predictions.

## Simulation

Run [simulation.py](../simulations/passive-membrane-transport/simulation.py) with Python 3.10+; it outputs synthetic CSV with no external dependencies. [Tests](../simulations/passive-membrane-transport/test_simulation.py) check the key properties. Related interactive source: [Simulations/cell.js](https://github.com/faheemkhaskheli9/Simulations/blob/main/src/sims/cell.js). The Python model is independent of that project.

## Further reading

- [OpenStax Biology 2e §5.2](https://openstax.org/books/biology-2e/pages/5-2-passive-transport) — foundational concept; checked 2026-12-30. Original educational model and example, not independently reviewed.
