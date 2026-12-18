"""Coordinator's independent check of the two interventions in assignment 03.
Run python3 coordinator_check.py beside results.json. Needs NumPy only.
An extra decision rule is a sensitivity test, with an unpriced, ideal tally.
"""
import math as m
from pathlib import Path
from statistics import NormalDist
import json
import numpy as np
from functools import lru_cache

normal = NormalDist()
p = lambda n: normal.cdf(normal.inv_cdf(.75)*m.sqrt(n))
def binomial(n,r):
    return np.array([m.comb(n,k)*r**k*(1-r)**(n-k) for k in range(n+1)])

# Tick = 0.05 times a successful packet's usable energy. Map a charge to
# its next index after a hit or miss. Collapse brownouts into index 801.
C=800
idx=np.arange(C+2)
def jump(cost,ok):
    return np.where((idx>=cost)&(idx<=C),np.minimum(C,idx+ok*20-cost),C+1)

@lru_cache(None)
def survival(cost,hitprob,steps=200):
    value=(idx<=C).astype(float)
    h,z=jump(cost,1),jump(cost,0)
    for k in range(steps):
        value=hitprob*value[h]+(1-hitprob)*value[z]
    return value

def propagate(x,cost,ph,steps):
    h,z=jump(cost,1),jump(cost,0)
    for k in range(steps):
        x=ph*np.bincount(h,x,C+2)+(1-ph)*np.bincount(z,x,C+2)
    return x

def first():
    # Conditional on proposing another correctly aligned sensor, all 24
    # initial packets can be served even under the worst possible sequence.
    weights=np.outer(binomial(12,.75),binomial(12,p(2)))
    a,b=np.mgrid[0:13,0:13]
    res={}
    for keep in [True,False]:
        B=20*(a+b-18) if keep else np.minimum(20*a,156)+20*b-360
        ok=B>=14
        v=np.bincount(B[ok],weights[ok],C+2)
        sustained=float(v@survival(14,p(2)))
        res['retain' if keep else 'shunt']={'proposal':5/12,'write_if_proposed':float(v.sum()),'success_if_proposed':sustained,'overall':sustained*5/12}
        if keep:baseline=propagate(v,14,p(2),188)
    return res,baseline

def eligible_branches(x):
    # Select before assignment to a useful-work intervention. Bound includes
    # the most expensive three-channel trial. There is no reset.
    x[:368]=0
    x[-1]=0
    mass=x.sum()
    x/=mass
    keep=propagate(x,14,p(2),12)
    cut=np.zeros(C+2)
    for b in np.flatnonzero(x):
        y=np.zeros(C+2)
        y[b]=x[b]
        y=propagate(y,14,p(2),12)
        cut[:b]+=y[:b]
        cut[b]+=y[b:-1].sum()
    assert abs(cut.sum()-1)<1e-10
    return mass*5/12,{'retain':keep,'shunt':cut}

def second(dist,min_trial_net):
    # Possible outcomes of changing one of two active and four dormant
    # coordinates. All proposals are independent of charge and information.
    options=[(2/12,13,.75),(2/12,14,.5),(4/12,15,p(3)),(4/12,15,normal.cdf(normal.inv_cdf(.75)/m.sqrt(3)))]
    ans={}
    for arm,w in dist.items():
        setup=np.roll(w,-20)
        three,old,alive=0.,0.,0.
        for prob,cost,rate in options:
            # Track both charge and number of trial hits. This retains
            # overflow losses even if the battery reached capacity midtrial.
            b=np.zeros((13,C+2))
            b[0]=setup
            h,z=jump(cost,1),jump(cost,0)
            for t in range(12):
                known=np.zeros_like(b)
                for k in range(t+1):
                    known[k]+=(1-rate)*np.bincount(z,b[k],C+2)
                    known[k+1]+=rate*np.bincount(h,b[k],C+2)
                b=known
            assert abs(b.sum()-1)<1e-10 and b[:,-1].sum()==0
            ready=(idx[None,:]>=376+cost) & (20*np.arange(13)[:,None]-12*cost>=min_trial_net)
            commit=np.where(ready,b,0).sum(0)
            rollback=b.sum(0)-commit
            stay=float(rollback@survival(14,p(2)))
            persist=float(commit[376:]@survival(cost,rate)[:len(commit)-376])
            old+=prob*stay
            alive+=prob*(stay+persist)
            if rate==p(3):three+=prob*persist
        ans[arm]={'three':three,'rollback':old,'above_one':old+three,'alive':alive}
    return ans

def main():
    src=json.loads(Path(__file__).with_name('results.json').read_text())
    one,x=first()
    for arm in one:
        assert abs(one[arm]['overall']-src['unconditional'][arm])<1e-10
    mass,dist=eligible_branches(x)
    two=second(dist,-10000)
    base=src['second_intervention']
    assert abs(mass-base['original_mass'])<1e-10
    for arm,prefix in [('retain','keep'),('shunt','cut')]:
        for name in ['three','above_one','alive']:
            assert abs(two[arm][name]-base[prefix+'_'+name])<1e-10
    guarded=second(dist,0)
    counted=src['meter']['second_only'][0]
    assert counted['required_net']==0
    for arm,prefix in [('retain','keep'),('shunt','cut')]:
        for name in ['three','above_one','alive']:
            assert abs(guarded[arm][name]-counted[prefix+'_'+name])<1e-10
    extra_per_packet=p(2)-p(1)-.05
    expected_gain=212*extra_per_packet
    setup_and_write=1+18.8
    assert 0<expected_gain<setup_and_write
    payback=dict(expected_extra_per_packet=extra_per_packet,ideal_gain_over_212=expected_gain,
                 setup_and_write=setup_and_write,ideal_break_even_packets=m.ceil(setup_and_write/extra_per_packet))
    print(json.dumps(dict(first=one,second_eligible=mass,second_original=two,
                          second_nonnegative_trial_income=guarded,payback=payback),indent=2))

if __name__=='__main__':main()
