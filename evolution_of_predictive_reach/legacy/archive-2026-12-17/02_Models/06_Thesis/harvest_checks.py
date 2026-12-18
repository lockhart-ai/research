"""Check the stretched-string identity and the cue example in the thesis.

Run with Python 3.10 or newer, NumPy and SciPy.
    python harvest_checks.py
An optional path runs the comparisons with the original trusted source code.
    python harvest_checks.py priced_ladder.py

The default uses a separate finite-state solve, with the four parameter sets
from Jared Lockhart's priced ladder. It compares the upper hull to a linear
program that allocates fractions of trials to whole context depths. A physical
implementation of such a mixture and its costs are separate questions.
"""
import importlib.util
from pathlib import Path
import sys

import numpy as np
from scipy.optimize import linprog
from scipy.special import entr

CASES = {
    "Shallow (lag 1)": {1: .8},
    "Hidden at depth 4": {4: .8},
    "Fading with depth": {1: .413, 2: .206, 3: .103, 4: .052, 5: .026},
    "Mostly deep (1, 3, 6)": {1: .15, 3: .25, 6: .40},
}


def h2(p):
    return (entr(p)+entr(1-p))/np.log(2)


def harvest(weights, stop=8):
    """Solve for the stationary law at the shortest sufficient history."""
    order=max(weights)
    i=np.arange(2**order)
    p=(1-sum(weights.values()))/2+sum(w*((i>>(lag-1))&1) for lag,w in weights.items())
    T=np.zeros((len(i),len(i)))
    T[i,(2*i)%len(i)]=1-p
    T[i,(2*i+1)%len(i)]=p
    system=(T.T-np.eye(len(i)))
    system[-1,:]=1
    pi=np.linalg.solve(system,np.r_[np.zeros(len(i)-1),1.])
    assert pi.min()>0 and np.max(abs(pi@T-pi))<1e-12 and abs(pi@p-.5)<1e-12
    W=[]
    for k in range(stop+1):
        n=2**min(k,order)
        px=pi.reshape(-1,n).sum(axis=0)
        py1x=(pi*p).reshape(-1,n).sum(axis=0)
        W.append(1.-px@h2(py1x/px))
    return np.array(W)


def vertices(W):
    """Upper convex hull of points (k, W[k]), including both endpoints."""
    keep=[]
    for i in range(len(W)):
        while len(keep)>=2:
            a,b=keep[-2:]
            if (W[b]-W[a])/(b-a)>(W[i]-W[b])/(i-b)+1e-12:
                break
            keep.pop()
        keep.append(i)
    return np.array(keep)


def mix(W,b):
    """Best average bound when whole controllers can share an average budget."""
    solution=linprog(-W,A_ub=[np.arange(len(W))],b_ub=[b],
                     A_eq=[np.ones(len(W))],b_eq=[1],bounds=(0,None),method="highs")
    if not solution.success:
        raise RuntimeError(solution.message)
    return -solution.fun


def test(original=None):
    errors=[]
    for name,weights in CASES.items():
        W=harvest(weights)
        v=vertices(W)
        slopes=np.diff(W[v])/np.diff(v)
        if original is not None:
            assert original.PROCESSES[name]==weights
            h=original.conditional_entropies(original.mtd_process(weights,8),8,8)
            supplied=1.-h/np.log(2)
            np.testing.assert_allclose(W,supplied,atol=2e-12,rtol=0)
            increments=np.maximum(np.diff(supplied),0)
            blocks=original.majorant_blocks(np.where(increments<1.e-12,0.,increments))
            np.testing.assert_equal(v[1:],[b for s,b in blocks])
            np.testing.assert_allclose(slopes,[s for s,b in blocks],atol=2.e-12,rtol=0)
        print(name)
        print("  vertices", v, "slopes", slopes)
        for b in np.linspace(0,8,81):
            errors.append(abs(mix(W,b)-np.interp(b,v,W[v])))
        if list(weights)==[4]:
            ceiling=1-h2(.1)
            np.testing.assert_allclose(W,np.r_[np.zeros(4),np.full(5,ceiling)],atol=1e-12)
            assert abs(mix(W,1)-ceiling/4)<1e-12
            print("  mean depth one",mix(W,1),"selective reading",ceiling)
        if list(weights)==[1,3,6]:
            assert list(v)==[0,3,6,8]
            print("  minimum supply for profitable faces at unit cost",1/slopes[:2])
            if original:
                for A,expected in [(20,[3]),(80,[3,6])]:
                    income=A*np.diff(W)
                    s=np.where(income<1e-12,0.,income)
                    assert original.predict_separable(s,1)==expected
                    assert original.predict_rival(W,A,1)==[3]
    print("LP comparisons",len(errors),"max error",max(errors))
    assert max(errors)<1e-10
    print("two locations. probability, bits, gross, net")
    optimum=16/17
    for p in [.5,.75,.9,optimum,1.]:
        r=1-h2(p)
        print(f"  {p:.7f} {r:.7f} {100*p:.7f} {100*p-25*r:.7f}")
    f=lambda p:100*p-25*(1-h2(p))
    assert f(.75)<f(.9)<f(optimum) and f(1.)<f(optimum)
    assert np.max(f(np.linspace(.5,1,20001)))<=f(optimum)+1e-12
    if original:
        print("the four supplied curves and their pooled slopes agree")


if __name__=="__main__":
    ref=None
    if len(sys.argv)>1:
        path=Path(sys.argv[1]).resolve(strict=True)
        spec=importlib.util.spec_from_file_location("priced_ladder",path)
        ref=importlib.util.module_from_spec(spec)
        spec.loader.exec_module(ref)
    test(ref)
