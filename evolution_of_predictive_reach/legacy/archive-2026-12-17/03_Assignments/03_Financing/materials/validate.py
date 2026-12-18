"""Independent packet simulation. Requires NumPy and results.json for comparisons.
No import of the transition program. Energies below are in nJ. The two physical
branches share the same pilot samples, burst modes and random coordinate edits.
"""
from pathlib import Path
import json
import math
import numpy as np

HERE=Path(__file__).resolve().parent
SEED=13032026
N=400_000
MU=0.6744897501960817
rng=np.random.default_rng(SEED)


def packet(n,ntap):
    sign=rng.integers(0,2,n,dtype=np.int8)*2-1
    return sign, rng.standard_normal((ntap,n))+MU*sign


def energy(s,z):
    """Input amplitudes (1,i*s)/sqrt(2), sign switch and 90-degree hybrid.
    The two output voltages are imaginary and real. Use their real coefficients.
    """
    a=np.where(z>=0,1,-1).astype(np.int16)
    i3=-(1+s*a)/2
    r4=-(1-s*a)/2
    assert np.all(i3**2+r4**2==1)
    return (250*.4*i3**2).astype(np.int32)


def step(b,cost,g):
    """A negative balance denotes a stopped service history."""
    return np.where(b>=cost,np.minimum(4000,b-cost+g),-1)


def report(n,mask,exact):
    p=float(np.count_nonzero(mask)/n)
    se=math.sqrt(exact*(1-exact)/n)
    assert abs(p-exact)<5*se+1/n
    return {'trials':n,'observed':p,'expectation':exact,'mc_se':se}


def differences(x,y):
    d=x.astype(float)-y.astype(float)
    return {'paired_difference':float(d.mean()),'paired_se':float(d.std(ddof=1)/math.sqrt(len(d)))}


def main():
    # Choose one of the six coordinates, then one of its two alternative values.
    slot=rng.integers(0,6,N)
    bit=rng.integers(0,2,N)
    first=np.where(slot==0,-bit,1)
    second=np.where(slot==0,0,2*bit-1)
    better=(first==1)&(second==1)
    price=60+5*(abs(first)+abs(second))
    b=np.full(N,1800)
    first_hits=0
    for _ in range(12):
        s,z=packet(N,1)
        g=energy(s,z[0])
        b=step(b,65,g)
        first_hits+=int(g.sum()//100)
    diverted=np.maximum(b-1800,0)
    cut=b-diverted
    b,cut=b-100,cut-100
    second_hits=0
    for _ in range(12):
        s,z=packet(N,2)
        vote=first*z[0]+second*z[1]
        vote=np.where(vote==0,rng.standard_normal(N),vote)
        g=energy(s,vote)
        b,cut=step(b,price,g),step(cut,price,g)
        second_hits+=int(g[better].sum()//100)
    assert np.all(b>=0) and np.all(cut>=0)
    n=int(better.sum())
    paid=(b[better]>=1950)
    paid_cut=(cut[better]>=1950)
    b=np.where(paid,b[better]-1880,-1)
    cut=np.where(paid_cut,cut[better]-1880,-1)
    for t in range(200):
        if t==188:
            before=b.copy()
        s,z=packet(n,2)
        g=energy(s,z[0]+z[1])
        b,cut=step(b,70,g),step(cut,70,g)
    assert np.all(cut<=b)
    expected=json.loads((HERE/'results.json').read_text())
    e=expected['partition']
    stats=dict(seed=SEED,proposal=report(N,better,5/12),
        first_hit=first_hits/(12*N),second_hit=second_hits/(12*n),
        diverted=float(diverted.mean()/100),
        first_written=report(n,paid,e['written']),
        first_sustained=report(n,b>=0,e['ordinary']),
        first_sustained_cut=report(n,cut>=0,e['shunt']),
        first_sustained_all=report(N,b>=0,expected['unconditional']['retain']),
        first_sustained_cut_all=report(N,cut>=0,expected['unconditional']['shunt']),
        funded_write=report(n,(b>=0)&~paid_cut,e['new_write']),
        funded_service=report(n,(b>=0)&paid_cut&(cut<0),e['cushion']),
        restored_reserve=report(n,b>=1800,expected['partition_recover']['ordinary']),
        first_contrast=differences(b>=0,cut>=0))
    assert abs(stats['first_hit']-.75)<.002
    assert abs(stats['second_hit']-.8299259207)<.002
    # A second intervention, admitting the same histories before treatment.
    eligible=before>=1840
    e=expected['second_intervention']
    stats['admitted_all']=report(N,eligible,e['original_mass'])
    b=b[eligible]
    cut=np.minimum(b,before[eligible])
    n=len(b)
    slot=rng.integers(0,6,n)
    bit=rng.integers(0,2,n)
    change_second=np.where(slot<2,-bit,1)
    third=np.where(slot<2,0,2*bit-1)
    up=third==1
    c=65+5*(abs(change_second)+abs(third))
    b,cut=b-100,cut-100
    for _ in range(12):
        s,z=packet(n,3)
        g=energy(s,z[0]+change_second*z[1]+third*z[2])
        b,cut=step(b,c,g),step(cut,c,g)
    assert np.all(b>=0) and np.all(cut>=0)
    save=b>=1880+c
    save_cut=cut>=1880+c
    b-=1880*save
    cut-=1880*save_cut
    for _ in range(200):
        s,z=packet(n,3)
        old=energy(s,z[0]+z[1])
        new=energy(s,z[0]+change_second*z[1]+third*z[2])
        b=step(b,np.where(save,c,70),np.where(save,new,old))
        cut=step(cut,np.where(save_cut,c,70),np.where(save_cut,new,old))
    reach=(b>=0)&save&up
    reach_cut=(cut>=0)&save_cut&up
    sustain=(b>=0)&(~save|up)
    sustain_cut=(cut>=0)&(~save_cut|up)
    stats.update(second_three=report(n,reach,e['keep_three']),
                 second_three_cut=report(n,reach_cut,e['cut_three']),
                 second_more_than_one=report(n,sustain,e['keep_above_one']),
                 second_more_than_one_cut=report(n,sustain_cut,e['cut_above_one']),
                 third_contrast=differences(reach,reach_cut),
                 above_one_contrast=differences(sustain,sustain_cut))
    text=json.dumps(stats,indent=2,allow_nan=False)
    (HERE/'validation.json').write_text(text+'\n')
    print(text)


if __name__=='__main__':
    main()
