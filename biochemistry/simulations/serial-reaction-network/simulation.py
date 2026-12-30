"""Abstract serial state-transition mass balance. Synthetic educational model."""
import csv
import sys
import math

def step(a,b,c,u,v):
    if not all(map(math.isfinite, (a,b,c,u,v))) or min(a,b,c) < 0 or not 0 <= u <= 1 or not 0 <= v <= 1:
        raise ValueError("invalid abstract states")
    return a*(1-u), b*(1-v)+a*u, c+b*v

def rows():
    state=(1,0,0)
    for i in range(11):
        yield i,*state
        state=step(*state,.2,.3)


if __name__ == "__main__":
    writer = csv.writer(sys.stdout)
    writer.writerow(["step","state_a","state_b","state_c"])
    writer.writerows(rows())
