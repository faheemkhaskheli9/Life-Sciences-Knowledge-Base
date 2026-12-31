# Field NDVI and quality masks

Synthetic equal-area reflectance samples with explicit valid/cloud and undefined-denominator handling. No satellite images, interpolation, disease classification or pesticide/fertilizer prescriptions. Zone means operate only over valid physical samples, with counts and coverage. See [precision agriculture](../../topics/precision-agriculture.md).

Run `python simulation.py` for deterministic CSV output and `python -m unittest -v` for colocated tests. Python 3.10+; standard library only; no random seed or external data.
