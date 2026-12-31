# Greenhouse sensible heat balance

Fixed-temperature, steady-state educational accounting. Positive load is modeled heat removal requirement; negative load is heat addition. Inputs are synthetic. Excludes latent energy, longwave radiation, crop transpiration, storage, weather dynamics, HVAC performance and geometry-dependent ventilation; cannot size a real system. See [greenhouse farming](../../topics/greenhouse-farming.md).

Run `python simulation.py` for deterministic CSV output and `python -m unittest -v` for colocated tests. Python 3.10+; standard library only; no random seed or external data.
