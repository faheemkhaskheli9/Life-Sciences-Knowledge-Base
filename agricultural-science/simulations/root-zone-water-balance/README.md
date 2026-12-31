# Root-zone water balance

Synthetic daily bucket above the assumed wilting point. Rain passed as effective entering water; gross applied irrigation times application fraction enters bucket; overflow is drainage and actual ET is limited by available storage. Constant rooting depth; no capillary rise, field runoff model, stress curve, salt, hydraulic constraints, yield prediction or crop-specific scheduling. Event order: inputs, overflow, ET. The threshold policy refills based on initial storage and does not forecast rain. This is not an irrigation controller. See [irrigation](../../topics/irrigation-and-water-management.md).

Run `python simulation.py` for deterministic CSV output and `python -m unittest -v` for colocated tests. Python 3.10+; standard library only; no random seed or external data.
