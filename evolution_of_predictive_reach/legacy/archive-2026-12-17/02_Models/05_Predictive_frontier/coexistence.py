"""Numerical checks on the algebra of the coexistence proof (page 8).

The mathematical proof is in the note. The random states test the signs,
weights and cancellation only. The frozen matched system has no switching,
component changes, mutations or unmatched pairs.
"""
from analysis import verify, kernel
import numpy as np


def check_identity(cap=20, S=620., B=15.5, repeats=1000):
    q=verify(S,B,cap)
    h,P0,z0,x0,y0=[q[k] for k in ('h','P','z','x','y')]
    assert h==12 and z0>0 and min(x0[:h+1])>0 and min(y0[:h+1])>0
    X0=z0+x0.sum()
    mix=kernel(cap)
    m=2+np.arange(cap+1)
    s=2/B
    a0=P0-m-mix.T@y0
    b0=.5*(mix@x0)-m
    assert np.all(a0[:h+1]==0) and np.all(b0[:h+1]==0)
    assert np.all(a0[h+1:]<0) and np.all(b0[h+1:]<0)
    assert np.isclose(np.linalg.det(mix[:h+1,:h+1]),.5**h)
    random=np.random.default_rng(3611)
    err=0.
    for _ in range(repeats):
        z=random.uniform(.02,25)
        x,y=random.lognormal(0,.85,(2,cap+1))
        X=z+x.sum()
        P=S/(1+X)
        dx=x*(P-m-mix.T@y)/m
        dz=z*(s*P-2)/2
        dy=y*(.5*(mix@x)-m)/m
        direct=2/s*(1-z0/z)*dz+np.dot(m*(1-x0/x),dx)+2*np.dot(m*(1-y0/y),dy)
        formula=-S*(X-X0)**2/((1+X)*(1+X0))+x@a0+2*y@b0
        assert direct<=1e-10 and formula<=0
        err=max(err,abs(direct-formula))
    assert err<1e-9
    print(f"cap {cap}, {repeats} states, maximum absolute derivative error {err:.3g}")


if __name__=='__main__':
    for cap in (12,20,32):
        check_identity(cap)
