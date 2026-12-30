# Enzyme kinetics and substrate saturation

Status: draft
Tags: enzyme; Michaelis-Menten; Km; Vmax

## Concepts

A simple single-substrate enzyme under initial-rate steady-state assumptions can follow v=Vmax[S]/(Km+[S]). Km is the substrate concentration where v=Vmax/2; it is not necessarily a dissociation constant. At low concentration rate is nearly linear; at high concentration it approaches Vmax.

## Worked example

A hypothetical enzyme with Vmax=4 µmol/L/s and Km=2 µmol/L gives 2 µmol/L/s at [S]=2 µmol/L.

## Limitations and safety

Single synthetic substrate, no cooperativity, inhibitors, reverse reaction or variable enzyme concentration. Not a protocol, clinical prediction or biochemical engineering model.

## Simulation

Run [simulation.py](../simulations/enzyme-kinetics/simulation.py) with Python 3.10+; standalone, standard-library-only synthetic CSV. [Tests](../simulations/enzyme-kinetics/test_simulation.py) check model properties. Related existing simulator source (not necessarily the same model): [reactions.js](https://github.com/faheemkhaskheli9/Simulations/blob/main/src/sims/reactions.js).

## Further reading

- [University of Arkansas Little Rock, Michaelis–Menten kinetics](https://chem.libretexts.org/Courses/University_of_Arkansas_Little_Rock/CHEM_4320_5320%3A_Biochemistry_1/05%3A_Michaelis-Menten_Enzyme_Kinetics/5.3%3A_Michaelis-Menten_Kinetics) — foundational reference; checked 2026-12-30. Original teaching model; independent review pending.
