# Lotka–Volterra predator–prey dynamics

Status: draft
Tags: predator prey; Lotka Volterra; phase portrait; RK4

## Concepts

The ideal Lotka–Volterra model x′=αx−βxy, y′=δxy−γy couples prey x and predators y. The positive equilibrium is (γ/δ,α/β). For positive states, integrate the log variables X=ln x and Y=ln y using classical fourth-order Runge–Kutta (RK4); this preserves positivity when finite. Exact continuous solutions conserve δx−γ ln x+βy−α ln y.

## Worked example

For dimensionless α=β=δ=γ=1, (1,1) is an equilibrium; nearby initial populations can trace closed cycles.

## Limitations and safety

Idealized continuous populations, no carrying capacity, seasons, demographic noise, migrations or empirical calibration. Numerical accuracy depends on timestep; not ecological management guidance.

## Simulation

Run [simulation.py](../simulations/predator-prey-dynamics/simulation.py) with Python 3.10+; standard-library-only standalone synthetic CSV. [Tests](../simulations/predator-prey-dynamics/test_simulation.py) check model properties. Related interactive code (not necessarily the same model): [ecosystem.js](https://github.com/faheemkhaskheli9/Simulations/blob/main/src/sims/ecosystem.js).

## Further reading

- [Chasnov, Mathematical Biology §1.4](https://math.libretexts.org/Bookshelves/Applied_Mathematics/Mathematical_Biology_%28Chasnov%29/01%253A_Population_Dynamics/1.04%253A_The_Lotka-Volterra_Predator-Prey_Model) — foundational reference; checked 2026-12-30. Original educational example; independent review pending.
