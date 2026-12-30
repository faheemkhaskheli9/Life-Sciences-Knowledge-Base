"""Dimensionless positive predator-prey ODE via RK4 in log coordinates."""
import math


def frames(x,y,dt,steps,a=1,b=1,d=1,g=1):
    if not all(math.isfinite(v) and v>0 for v in (x,y,dt,a,b,d,g)) or type(steps) is not int or steps<0:
        raise ValueError("positive finite rates/states/timestep and nonnegative integer steps required")
    state=(math.log(x),math.log(y))
    def rhs(z):
        return a-b*math.exp(z[1]),d*math.exp(z[0])-g
    def shifted(z,k,w):
        return tuple(v+w*h for v,h in zip(z,k))
    for i in range(steps+1):
        yield i*dt,math.exp(state[0]),math.exp(state[1])
        if i==steps:
            break
        k1=rhs(state); k2=rhs(shifted(state,k1,dt/2))
        k3=rhs(shifted(state,k2,dt/2)); k4=rhs(shifted(state,k3,dt))
        state=tuple(v+dt*(p+2*q+2*r+s)/6 for v,p,q,r,s in zip(state,k1,k2,k3,k4))


if __name__=="__main__":
    print("time,prey,predator")
    for row in frames(1.5,.5,.02,500):
        print(*row,sep=",")
