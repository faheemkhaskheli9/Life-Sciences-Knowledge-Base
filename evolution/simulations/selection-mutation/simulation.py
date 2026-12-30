"""Abstract allele-frequency selection and mutation. Synthetic educational model."""
import csv
import sys
import math

def step(p,a,b,u):
    if not all(map(math.isfinite, (p,a,b,u))) or not 0 <= p <= 1 or not 0 <= u <= 1 or min(a,b) <= 0:
        raise ValueError("invalid abstract population")
    s = p*a/(p*a+(1-p)*b)
    return s*(1-u)+(1-s)*u

def rows():
    p = .4
    for i in range(11):
        yield i,p
        p = step(p,1.1,1,.02)


if __name__ == "__main__":
    writer = csv.writer(sys.stdout)
    writer.writerow(["step","frequency"])
    writer.writerows(rows())
