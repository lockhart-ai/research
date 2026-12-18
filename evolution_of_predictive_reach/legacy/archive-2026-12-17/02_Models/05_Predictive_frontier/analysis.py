"""Closed-form coexistence and capped counterfactuals.
Run with Python 3.10+, NumPy. Does not require the simulations.
"""
import numpy as np


def profiles(S=620.,B=15.5,cap=20):
    """Default price 2+n and recovery 1/2, no mutation or active conversion.
    Host cap can be imposed. Strict thresholds. Equality in the outside-option
    constraint can give neutral mixtures. This returns one such endpoint.
    """
    if B <= 2 or S<=2 or cap<0:
        raise ValueError("use S and B above 2 and a nonnegative integer cap")
    h=0
    while h<cap and S>(h+4)*(2*h+5) and B>h+4:
        h+=1
    Xc=min(S/(h+3)-1,2*(h+2)) if h else min(4.,S/2-1)
    z=max(0,S/B-1-Xc)
    P=S/(1+z+Xc)
    x=np.zeros(cap+1); y=np.zeros(cap+1)
    if not h:
        x[0]=Xc
        y[0]=max(P-2,0)
    else:
        x[:h]=2
        x[h]=max(0,2*(Xc-2*(h+1)))
        x[h-1]+=2-x[h]/2
        y[:h]=1
        y[0]=2
        y[h]=max(P-h-3,0)
    return h,P,z,x,y


def kernel(N):
    i=np.arange(N+1)
    return 2.**(-np.maximum(i[None,:]-i[:,None],0))


def verify(S=620.,B=15.5,cap=20):
    h,P,z,x,y=profiles(S,B,cap)
    K=kernel(cap)
    i=np.arange(cap+1);m=2+i;L=K.T@y
    pay=P-m-L
    steal=.5*(K@x)-m
    sol=2*P/B-2
    X=z+sum(x)
    check(min(min(x),min(y),z)>=-1e-8,"negative density")
    check(max(max(pay),max(steal),sol)<1e-8,"positive invasion")
    check(np.max(np.abs(np.r_[x*pay,y*steal,z*sol]))<1e-7,"positive resident imbalance")
    check(abs(S/(1+X)-P)<1e-7,"depletion")
    # Every mismatched emitter/receiver, including both single deletions.
    n=i[:,None]; j=i[None,:]
    joint=2.**(-np.maximum(n-j,0))
    mismatch=P*(2/B+(1-2/B)*joint)-(2+(n+j)/2)-L[:,None]
    check(np.max(mismatch)<1e-8,"beneficial mismatch")
    J=P*(sum(x)+2*z/B)
    transfer=x@L
    D=m@(x+y)+2*z
    check(abs(J-D-.5*transfer)<1e-6,"resource balance")
    return dict(h=h,P=P,z=z,x=x,y=y,load=J/8,mean=i@x/X,
                harvest=J/.8,transfer=transfer,stock=D)


def check(v,msg):
    if not v: raise ArithmeticError(msg)


if __name__=='__main__':
    count=0
    for j in range(1,21):
        for edge in [(j+3)*(2*j+3),(j+3)*(2*j+5)]:
            for offset in (-.01,0,.01):
                for B in (2.3,3,4,5.5,9.2,15.5,19.5,40):
                    verify(edge+offset,B,20);count+=1
    print(count,'threshold and balance checks')
    print("cap   h    P   solitary    mean   load   transfer   stock")
    for L in range(15):
        d=verify(cap=L)
        print(f"{L:3d} {d['h']:3d} {d['P']:5.2f} {d['z']:7.2f} {d['mean']:9.4f} "
              f"{d['load']:7.3f} {d['transfer']:8.2f} {d['stock']:10.2f}")
