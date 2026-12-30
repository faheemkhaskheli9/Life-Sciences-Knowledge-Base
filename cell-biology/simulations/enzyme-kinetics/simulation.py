"""Synthetic initial-rate saturation curve in consistent concentration units."""
import math


def rate(substrate, km, vmax):
    if not all(map(math.isfinite,(substrate,km,vmax))) or substrate<0 or km<=0 or vmax<0:
        raise ValueError("nonnegative substrate and Vmax, positive Km required")
    if substrate==0:
        return 0.
    fraction=1/(1+km/substrate) if substrate>=km else (substrate/km)/(1+substrate/km)
    return vmax*fraction


if __name__ == "__main__":
    print("substrate_umol_L,initial_rate_umol_L_s")
    for i in range(41):
        s=i/2
        print(s,rate(s,2,4),sep=",")
