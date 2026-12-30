"""Two equal-volume well-mixed compartments with passive linear exchange."""
import math


def concentrations(left, right, rate, time):
    if not all(math.isfinite(v) and v >= 0 for v in (left, right, rate, time)):
        raise ValueError("finite nonnegative concentrations, rate and time required")
    weight = -0.5 * math.expm1(-2 * (rate * time))
    return (1-weight)*left + weight*right, (1-weight)*right + weight*left


if __name__ == "__main__":
    print("time_s,left_mol_m3,right_mol_m3")
    for t in range(51):
        print(t, *concentrations(8, 2, .1, t), sep=",")
