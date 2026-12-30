"""Abstract negative feedback and homeostasis. Synthetic educational model."""
import csv
import sys
import math

def response(t,x0,reference,k):
    if not all(map(math.isfinite, (t,x0,reference,k))) or t < 0 or k <= 0:
        raise ValueError("invalid response input")
    return reference+(x0-reference)*math.exp(-k*t)

def rows():
    for i in range(11):
        t=i/5
        yield t,response(t,2,1,1)


if __name__ == "__main__":
    writer = csv.writer(sys.stdout)
    writer.writerow(["normalized_time","abstract_state"])
    writer.writerows(rows())
