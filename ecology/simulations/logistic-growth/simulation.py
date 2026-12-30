"""Closed-form synthetic logistic population trajectory."""
import math


def population(n0,k,r,t):
    if not all(map(math.isfinite,(n0,k,r,t))) or min(n0,r,t)<0 or k<=0:
        raise ValueError("finite nonnegative initial/rate/time and positive capacity")
    if n0==0 or r==0 or t==0:
        return n0
    w=math.exp(-(r*t))
    return 1/((1-w)/k+w/n0)


if __name__=="__main__":
    print("time,population")
    for t in range(51):
        print(t,population(10,100,.2,t),sep=",")
