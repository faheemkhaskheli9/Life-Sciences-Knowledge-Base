"""Educational reflectance ratios and equal-area zone aggregates."""
import csv
import math
import sys
from collections import defaultdict


def ndvi(nir, red, valid=True):
    if not isinstance(valid, bool):
        raise ValueError("valid must be boolean")
    if not valid:
        return None
    if any(isinstance(x, bool) or not isinstance(x, (float, int)) or not math.isfinite(x) or not 0 <= x <= 1 for x in (nir, red)):
        raise ValueError("physical reflectance in [0,1] required for valid sample")
    if nir + red == 0:
        return None
    return (nir - red) / (nir + red)


def aggregate(samples):
    zones = defaultdict(list)
    for zone, nir, red, valid in samples:
        if not isinstance(zone, str) or not zone:
            raise ValueError("nonempty zone ID required")
        zones[zone].append(ndvi(nir, red, valid))
    rows = []
    for zone, values in sorted(zones.items()):
        usable = [v for v in values if v is not None]
        rows.append({"zone": zone, "total_samples": len(values), "valid_samples": len(usable),
                     "coverage_fraction": len(usable) / len(values),
                     "mean_ndvi": sum(usable) / len(usable) if usable else None,
                     "min_ndvi": min(usable) if usable else None,
                     "max_ndvi": max(usable) if usable else None})
    return rows


def main():
    samples = [("north", .6, .2, True), ("north", .5, .1, True),
               ("north", None, None, False), ("south", .3, .25, True),
               ("south", .2, .3, True), ("south", 0, 0, True),
               ("cloud", None, None, False), ("cloud", 0, 0, True)]
    rows = aggregate(samples)
    writer = csv.writer(sys.stdout, lineterminator="\n")
    writer.writerow(rows[0].keys())
    for row in rows:
        writer.writerow("" if v is None else f"{v:.6f}" if isinstance(v, float) else v for v in row.values())


if __name__ == "__main__":
    main()
