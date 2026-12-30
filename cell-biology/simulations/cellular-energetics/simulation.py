"""Synthetic conserved ATP/ADP turnover pool."""
import math


def pool(total, initial_atp, regeneration, utilization, time):
    values=(total,initial_atp,regeneration,utilization,time)
    if not all(map(math.isfinite,values)) or min(values)<0 or initial_atp>total:
        raise ValueError("nonnegative finite inputs and initial ATP <= total required")
    if regeneration==utilization==0 or time==0:
        return initial_atp,total-initial_atp
    scale=max(regeneration,utilization)
    r,u=regeneration/scale,utilization/scale
    equilibrium=total*(r/(r+u))
    fraction=-math.expm1(-(scale*time)*(r+u))
    atp=(1-fraction)*initial_atp+fraction*equilibrium
    return atp,total-atp


if __name__ == "__main__":
    print("time_s,ATP_arbitrary,ADP_arbitrary")
    for t in range(31):
        print(t,*pool(10,8,.2,.3,t),sep=",")
