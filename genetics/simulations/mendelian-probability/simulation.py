"""Abstract Mendelian probability and segregation: synthetic educational model."""
import csv
import math
import sys

from collections import Counter

def distribution(first,second):
    if first not in ("AA","AB","BA","BB") or second not in ("AA","AB","BA","BB"):
        raise ValueError("two abstract A/B symbols required")
    counts=Counter("".join(sorted((x,y))) for x in first for y in second)
    return {key:count/4 for key,count in sorted(counts.items())}

def rows():
    for a,b in (("AA","BB"),("AB","AB"),("AB","BB")):
        for key,prob in distribution(a,b).items():
            yield a,b,key,prob


if __name__ == "__main__":
    writer = csv.writer(sys.stdout)
    writer.writerow(['abstract_parent_one', 'abstract_parent_two', 'symbol_pair', 'probability'])
    writer.writerows(rows())
