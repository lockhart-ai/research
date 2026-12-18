"""Assignment 03. Deterministic probability propagation and interventions.
Run python3 receiver.py from the folder containing this file. Only NumPy is needed.
Energy is integer multiples of 1/20 of a successful packet in the reference design.
Nothing in the machine (advance, install, proposals) uses an information score.
"""
from __future__ import annotations
from dataclasses import dataclass, replace
from math import comb, log2, sqrt
from statistics import NormalDist
import csv
import json
from pathlib import Path
from collections import defaultdict
from functools import lru_cache
import numpy as np

OUT = Path(__file__).resolve().parent
U = 20
EMPTY = (0, 0)
ONE = (1, 0)
TWO = (2, 0)
THREE = (3, 0)
GAUSS = NormalDist()


@dataclass(frozen=True)
class Params:
    slots: int = 6       # programmable coordinates
    warm: int = 12       # incumbent packets until first edit
    trial: int = 12      # candidate packets before each write decision
    length: int = 200    # service packets following each decision
    cap: int = 40*U
    start: int = 18*U
    setup: int = 1*U
    write: int = 376     # 18.8 F
    fixed: int = 11      # 0.50 export + 0.05 housekeeping
    phase: int = 1
    tap: int = 1
    hit: int = 20        # change converter gain by varying hit
    miss: int = 0        # partial recovery from second port
    p1: float = 0.75
    rho: float = 0.0     # common fraction of readout noise variance
    guard: int = 1       # cycles required in addition to cost to write


BASE = Params()


def debit(w, a):
    return a.fixed + a.phase + sum(w)*a.tap


def hit_rate(w, a):
    plus, minus = w
    d = plus - minus
    if not d:
        return 0.5
    var = (1-a.rho)*(plus+minus)+a.rho*d*d
    return GAUSS.cdf(GAUSS.inv_cdf(a.p1)*d/sqrt(var))


def bits(w, a):
    p = hit_rate(w, a)
    return 1 + sum(x*log2(x) for x in (p, 1-p) if x)


def expected_net(w, a):
    p = hit_rate(w, a)
    return (p*a.hit + (1-p)*a.miss-debit(w,a))/U


def proposals(w, a):
    """One uniformly chosen coordinate changes to either other value."""
    i, j = w
    z = a.slots-i-j
    assert z >= 0
    for count, options in [
        (i, [(i-1,j), (i-1,j+1)]),
        (j, [(i,j-1), (i+1,j-1)]),
        (z, [(i+1,j), (i,j+1)])]:
        if count:
            for target in options:
                yield target, count/(2*a.slots)


def point(a):
    x = np.zeros(a.cap+1)
    x[a.start] = 1.
    return x


def shift(x, step, min_cash=0):
    """Pay before receipt, overflow is exported, insufficiency is absorbing."""
    y = np.zeros_like(x)
    lo = max(min_cash, -step)
    hi = min(len(x),len(x)-step)
    if lo < hi:
        y[lo+step:hi+step] = x[lo:hi]
    if step > 0:
        y[-1] += x[max(hi,lo):].sum()
    return y


def advance(x, steps, p, cost, a):
    for _ in range(steps):
        x = p*shift(x,a.hit-cost,cost)+(1-p)*shift(x,a.miss-cost,cost)
    return x


def run(x, steps, w, a):
    return advance(x, steps, hit_rate(w,a), debit(w,a), a)


def install(x, candidate, a):
    """x describes eligible balances at the end of the tryout."""
    required = a.write+a.guard*debit(candidate,a)
    saved = shift(x,-a.write,required)
    rollback = x.copy()
    rollback[required:] = 0.
    assert abs((saved.sum()+rollback.sum())-x.sum()) < 1e-11
    return saved,rollback


def funded(a, arm, w=ONE):
    """All arms begin with identical available energy, including matched tests."""
    if arm == 'static':
        return advance(point(a),a.warm,.5,a.fixed,a)
    if arm == 'shuffled':
        return advance(point(a),a.warm,.5,debit(w,a),a)
    x = run(point(a),a.warm,w,a)
    if arm == 'retain':
        return x
    y = x.copy()
    y[a.start] += y[a.start+1:].sum()
    y[a.start+1:] = 0.
    if arm == 'shunt':
        return y
    if arm == 'matched':
        # A donor capacitor isolated in every arm provides only the amount shunted.
        y[a.start] -= x[a.start+1:].sum()
        y[a.start+1:] = x[a.start+1:]
        assert np.allclose(x,y,atol=1e-14)
        return y
    if arm == 'mean':
        # Give everyone the same average amount, with sub-tick rounding randomized.
        assert abs(x.sum()-1) < 1e-10
        m = (x-y) @ np.arange(len(x))
        lo = int(np.floor(m))
        d = m-lo
        return (1-d)*shift(y,lo)+d*shift(y,lo+1)
    raise ValueError(arm)


def transition(x, w, a, trial_control=None):
    e = shift(x,-a.setup)
    if trial_control is None:
        e = run(e,a.trial,w,a)
    else:
        e = advance(e,a.trial,trial_control,debit(w,a),a)
    return install(e,w,a)


def test(a=BASE, arm='retain', old=ONE, w=TWO, trial_control=None,
         service_control=None):
    x = funded(a,arm,old)
    y,r = transition(x,w,a,trial_control)
    p = hit_rate(w,a) if service_control is None else service_control
    post = advance(y,a.length,p,debit(w,a),a)
    return dict(funded=x.sum(),complete=y.sum()+r.sum(),written=y.sum(),
                sustained=post.sum(),replaced=post[a.start:].sum(),
                survivor_mean=(post @ np.arange(a.cap+1))/(U*post.sum())
                if post.sum() else None)


def all_variants(a, arm):
    ret=[]
    for w, prob in proposals(ONE,a):
        d = test(a,arm,ONE,w)
        ret.append(dict(arm=arm,plus=w[0],minus=w[1],share=prob,
                        p=hit_rate(w,a),I=bits(w,a),
                        increment=bits(w,a)-bits(ONE,a),net=expected_net(w,a),**d))
    return ret


def weights(n,p):
    return np.array([comb(n,k)*p**k*(1-p)**(n-k) for k in range(n+1)])


@lru_cache(maxsize=256)
def backwards(cap, cost, hit, miss, p, length, end):
    """Adjoint calculation of survival as a function of initial balance."""
    v = (np.arange(cap+1)>=end).astype(float)
    b = np.arange(cost,cap+1)-cost
    h, m = np.minimum(b+hit,cap),np.minimum(b+miss,cap)
    for _ in range(length):
        prev = np.zeros_like(v)
        prev[cost:] = p*v[h] + (1-p)*v[m]
        v=prev
    return v


def decompose(a=BASE, end=0):
    """Counterfactuals coupled on identical trials and service paths.
    Uses independent binomial sums where no clipping or underfunding can occur.
    """
    K, M = a.warm,a.trial
    c1,c2 = debit(ONE,a),debit(TWO,a)
    assert a.start >= K*c1+a.setup+M*c2
    assert a.cap >= a.start+K*max(a.hit-c1,0)+max(0,M*(a.hit-c2)-a.setup)
    x = np.arange(K+1)[:,None]
    y = np.arange(M+1)[None,:]
    pr = weights(K,hit_rate(ONE,a))[:,None]*weights(M,hit_rate(TWO,a))[None,:]
    s = (a.hit-a.miss)*x+K*(a.miss-c1)
    base = a.start-a.setup+M*(a.miss-c2)+(a.hit-a.miss)*y-a.write
    cash = base+s
    cut = base+np.minimum(s,0)
    v = backwards(a.cap,c2,a.hit,a.miss,hit_rate(TWO,a),a.length,end)
    ok,ok0 = cash>=a.guard*c2,cut>=a.guard*c2
    g = ok*v[np.maximum(cash,0)]
    g0 = ok0*v[np.maximum(cut,0)]
    assert np.min(g-g0)>-1e-11
    return dict(ordinary=(pr*g).sum(),shunt=(pr*g0).sum(),
                new_write=(pr*g*~ok0).sum(),cushion=(pr*(g-g0)*ok0).sum(),
                additional_written=(pr*(ok & ~ok0)).sum(),written=(pr*ok).sum(),
                diverted=(pr*np.maximum(s,0)).sum()/U,
                founder_mean=(pr*s).sum()/U)


def blind_envelope(a=BASE, charge=11):
    """Upper bound for any blind funding controller, including fractional actions.
    Conditional gross usable energy lies in [0,1] and has mean at most 1/2.
    After the founder block the candidate experiment stays identical.
    The code bounds writing alone and hence bounds all sustained upgrades.
    """
    assert a.hit==U and a.miss==0
    K,m=a.warm,a.trial
    required = a.write+a.guard*debit(TWO,a)-a.start+a.setup+m*debit(TWO,a)+K*charge
    gross = required/U
    y = np.arange(m+1)
    knots = (required-U*y)/U
    tails = np.cumsum(weights(m,hit_rate(TWO,a))[::-1])[::-1]
    out=[]
    for h in range(K):
        # Majorize g(x)=P(x+Y>=gross) by b+r (x-h)_+ for 0<=x<=K.
        b=max(tails[knots<=h],default=0.)
        r=max([(v-b)/(t-h) for v,t in zip(tails,knots) if h<t<=K]+[0.])
        hinge=weights(K,.5)@np.maximum(np.arange(K+1)-h,0.)
        assert all(v<=b+r*max(t-h,0.)+1e-12 for v,t in zip(tails,knots) if t<=K)
        out.append(dict(avoided_per_packet=(debit(ONE,a)-charge)/U,
                        gross=gross,h=h,b=b,r=r,hinge=hinge,upper=b+r*hinge))
    return min(out,key=lambda x:x['upper'])


def repeat(a,arm,times=6,strict=False):
    """Never refill. A failed write leaves the old configuration. A brownout
    ends uninterrupted service. For strict=True follow only consecutive additions.
    """
    x = {ONE:funded(a,arm)}
    b0 = bits(ONE,a)
    rows=[]
    for t in range(1,times+1):
        start_p=sum(v.sum() for v in x.values())
        tried=completed=saved=0.
        dest=defaultdict(lambda:np.zeros(a.cap+1))
        for old,dist in x.items():
            for w,prob in proposals(old,a):
                if strict and w!=(old[0]+1,0):
                    continue
                tried += prob*dist[a.setup+debit(w,a):].sum()
                y,r=transition(prob*dist,w,a)
                saved+=y.sum()
                completed+=y.sum()+r.sum()
                dest[w]+=y
                if not strict:
                    dest[old]+=r
        x = {w:run(d,a.length,w,a) for w,d in dest.items() if d.sum()>0.}
        live=sum(v.sum() for v in x.values())
        better=sum(v.sum() for w,v in x.items() if bits(w,a)>b0+1e-10)
        worse=sum(v.sum() for w,v in x.items() if bits(w,a)<b0-1e-10)
        at_least_three=sum(v.sum() for w,v in x.items() if bits(w,a)>bits(TWO,a)+1e-10)
        net=sum(v.sum()*(bits(w,a)-b0) for w,v in x.items())
        assert -1e-10<=live<=completed+1e-10 and saved<=completed+1e-10
        rows.append(dict(arm=arm,strict=int(strict),index=t,prev_alive=start_p,
                         attempted=tried,trial_complete=completed,write=saved,alive=live,
                         sustained_above_one=better,sustained_below_one=worse,
                         sustained_above_two=at_least_three,
                         change_given_alive=net/live if live else None))
    return rows


def next_step(a=BASE,mode='two'):
    """Hold the first trial fixed and intervene only over its service interval.
    Results conditional on the two favourable edit draws, with no cash reset.
    """
    saved,_=transition(funded(a,'retain'),TWO,a)
    w = TWO if mode=='two' else ONE
    cost=debit(w,a) if mode!='disconnect' else debit(TWO,a)
    t=advance(saved,a.length,hit_rate(w,a),cost,a)
    commit,r=transition(t,THREE,a)
    survived=run(commit,a.length,THREE,a)
    return dict(service=mode,written1=saved.sum(),serviced1=t.sum(),
                trial2=(commit+r).sum(),written2=commit.sum(),
                survived2=survived.sum(),unconditional=survived.sum()*5/12*4/12)


def scan():
    """A structured range of nearby conditions, no sampling measure over nature."""
    rows=[]
    for name,values in (
        ('start',[12,16,17.2,18,19,20,21,22,24,28,32,36,40]),
        ('cap',[18,19,20,21,22,23,24,26,32,40,48]),
        ('write',[0,5,10,12,14,16,17,17.8,18,18.4,18.6,18.7,18.8,18.9,19,19.2,19.5,20,21,22,24,25]),
        ('rho',[0,.1,.25,.3,.5,.75,.9,.99,1]),
        ('p1',[.5,.51,.53,.55,.56,.57,.58,.59,.60,.61,.62,.63,.65,.67,.68,.70,.72,.75,.78,.8,.85,.90,.95,.99]),
        ('length',[1,10,50,100,200,500,1000]),
        ('tap',[0,.05,.10,.15,.20,.25,.30]),
        ('fixed',[.05,.15,.25,.35,.40,.45,.50,.55,.6,.65,.70,.75]),
        ('miss',[0,.10,.25,.40,.5,.6,.75,.9,1]),
        ('hit',[.7,.8,.85,.90,.95,1,1.05,1.1,1.2]),
        ('guard',[0,1,2,3,4,5]),
        ('setup',[0,.5,1,1.5,2,2.5,3,4,5,6])):
        for val in values:
            arg=val if name in ('p1','rho','length','guard') else round(U*val)
            a=replace(BASE,**{name:arg})
            rec=dict(parameter=name,value=val,p2=hit_rate(TWO,a),
                     I_delta=bits(TWO,a)-bits(ONE,a),net1=expected_net(ONE,a),
                     net2=expected_net(TWO,a))
            for arm in ('retain','shunt','static'):
                d=test(a,arm)
                for k in ('complete','written','sustained','replaced'):
                    rec[arm+'_'+k]=d[k]
            assert rec['retain_sustained']+1e-11>=rec['shunt_sustained']
            rec['clip_effect']=rec['retain_sustained']-rec['shunt_sustained']
            rec['forecast_effect']=rec['retain_sustained']-rec['static_sustained']
            rows.append(rec)
    return rows


def grids():
    rows=[]
    for R in (17.25,18,19,20,21,22,23,24):
        for W in np.arange(10.,27.01,.25):
            a=replace(BASE,start=round(U*R),write=round(U*W))
            d=decompose(a)
            rows.append(dict(start=R,write=W,**d,clip_effect=d['ordinary']-d['shunt']))
    return rows


def timing():
    """Wait without extra attempts and keep total post-trial event count fixed.
    There are D extra volatile cycles, then a write, then 200-D paid cycles.
    The last three rows restore the full post-write horizon as a second test.
    """
    rows=[]
    for d in (0,1,2,4,8,12,20,40,50,80,100,150,180):
        a=replace(BASE,trial=BASE.trial+d,length=BASE.length-d)
        for arm in ('retain','shunt','static'):
            rows.append(dict(extra_volatile=d,after_write=a.length,
                             arm=arm,**test(a,arm)))
    for arm in ('retain','shunt','static'):
        a=replace(BASE,trial=BASE.trial+100)
        rows.append(dict(extra_volatile=100,after_write=a.length,
                         arm=arm,**test(a,arm)))
    return rows



def cost_integrals(a=BASE):
    """Exact integrals. For continuous prices W, rounding up to a tick preserves
    all success decisions since every other flow and capacity is on the grid.
    """
    result=[]
    for lo,hi in ((0,25),(16,22)):
        ds=[decompose(replace(a,write=j)) for j in range(lo*U+1,hi*U+1)]
        f=np.mean([d['ordinary'] for d in ds])
        g=np.mean([d['shunt'] for d in ds])
        result.append(dict(low=lo,high=hi,retain=f,cut=g,effect=f-g,
                           area=(f-g)*(hi-lo)))
    assert result[0]['area']<=decompose(a)['diverted']+1e-10
    return result


def metered_trial(x,w,a,margin):
    """A separate meter counts all receipts before overflow. Historical income
    cannot replace the requirement of this alternative acceptance test.
    """
    n=a.trial
    dist=[shift(x,-a.setup)]
    c=debit(w,a)
    p=hit_rate(w,a)
    for k in range(n):
        layer=[np.zeros_like(x) for _ in range(k+2)]
        for j,u in enumerate(dist):
            layer[j]+=(1-p)*shift(u,a.miss-c,c)
            layer[j+1]+=p*shift(u,a.hit-c,c)
        dist=layer
    commit=np.zeros_like(x)
    revert=np.zeros_like(x)
    for j,z in enumerate(dist):
        net=j*a.hit+(n-j)*a.miss-n*c
        if net<margin:
            revert+=z
        else:
            yes,no=install(z,w,a)
            commit+=yes
            revert+=no
    return commit,revert


def step_two_intervention(a=BASE,margin=None):
    """Select the same eligible histories *before* the second intervention.
    They can afford both blocks and setup even with no new income.
    Compare retaining or shunting just the net gain on the last 12 service
    packets of the first two-tap configuration. Preserve finite-cap overflow.
    """
    saved,_=transition(funded(a,'retain'),TWO,a)
    before=run(saved,a.length-a.warm,TWO,a)
    raw=before.sum()
    floor=(a.warm*debit(TWO,a)+a.setup+a.trial*debit(THREE,a))
    before[:floor]=0.
    mass=before.sum()
    assert mass>0
    before/=mass
    x=run(before,a.warm,TWO,a)
    y=np.zeros_like(x)
    for b in np.flatnonzero(before):
        z=np.zeros_like(x)
        z[b]=before[b]
        after=run(z,a.warm,TWO,a)
        after[b]=after[b:].sum()
        after[b+1:]=0.
        y+=after
    result=dict(length=a.length,eligibility=floor/U,admitted_fraction=mass/raw,
                original_mass=mass*(a.slots-1)/(2*a.slots),
                mean_diverted=(x-y) @ np.arange(len(x))/U)
    for arm,f in (('keep',x),('cut',y)):
        comp=paid=advanced=stay=other=0.
        for w,q in proposals(TWO,a):
            c,r=(transition(q*f,w,a) if margin is None else
                 metered_trial(q*f,w,a,margin))
            c_post=run(c,a.length,w,a)
            r_post=run(r,a.length,TWO,a)
            comp+=c.sum()+r.sum()
            paid+=c.sum()
            stay+=r_post.sum()
            if w==THREE:
                advanced+=c_post.sum()
            else:
                assert bits(w,a)<=bits(ONE,a)+1e-10
                other+=c_post.sum()
        assert abs(comp-1)<1e-11
        for tag,val in [('complete',comp),('write',paid),('three',advanced),
                        ('rollback_survive',stay),('above_one',advanced+stay),
                        ('alive',advanced+stay+other)]:
            result[arm+'_'+tag]=val
    return result


def trajectory_sweep():
    rows=[]
    for t in (75,100,125,150,175,200,225,250,275,300):
        a=replace(BASE,length=t)
        rows.append(step_two_intervention(a))
        for arm in ('retain','shunt'):
            u,v=repeat(a,arm,2)
            for tag,val in [('first_above_one',u['sustained_above_one']),
                            ('second_above_one',v['sustained_above_one']),
                            ('second_above_two',v['sustained_above_two'])]:
                rows[-1][arm+'_'+tag]=val
    return rows


def metered(a=BASE):
    """Use a free trial meter initially or at the second intervention only."""
    out={}
    for arm in ('retain','shunt'):
        x=funded(a,arm)
        live=above=written=0.
        for w,q in proposals(ONE,a):
            c,r=metered_trial(q*x,w,a,0)
            c_post=run(c,a.length,w,a).sum()
            r_post=run(r,a.length,ONE,a).sum()
            live+=c_post+r_post
            written+=c.sum()
            above+=c_post*(w==TWO)
        out[arm]=dict(alive=live,above_one=above,written=written)
    out['second_only']=[dict(required_net=m/U,**step_two_intervention(a,m))
                        for m in (0,U,2*U)]
    return out


def put_csv(name,rows):
    with (OUT/name).open('w',encoding='utf-8',newline='') as f:
        w=csv.DictWriter(f,rows[0].keys(),lineterminator='\n')
        w.writeheader()
        w.writerows(rows)


def main():
    variants=sum((all_variants(BASE,arm) for arm in ('retain','shunt','static')),[])
    put_csv('variants.csv',variants)
    repeats=[row for arm in ('retain','shunt','static')
             for strict in (False,True)
             for row in repeat(BASE,arm,5 if strict else 6,strict)]
    put_csv('histories.csv',repeats)
    put_csv('sensitivity.csv',scan())
    put_csv('reserve_grid.csv',grids())
    put_csv('timing.csv',timing())
    put_csv('second_trial.csv',trajectory_sweep())
    rows=[]
    for u in range(7):
        w=(u,0)
        rows.append(dict(taps=u,p=hit_rate(w,BASE),bits=bits(w,BASE),
                         net=expected_net(w,BASE)))
    q=(BASE.slots-1)/(2*BASE.slots)
    arms={arm:test(BASE,arm) for arm in ('retain','shunt','matched','mean','shuffled','static')}
    t=BASE.trial+BASE.length
    frozen=run(point(BASE),BASE.warm+t,ONE,BASE)
    marginal=expected_net(TWO,BASE)-expected_net(ONE,BASE)
    out=dict(params=vars(BASE),aligned=rows,conditional=arms,
             incumbent=dict(survives=frozen.sum(),end_above_start=frozen[BASE.start:].sum(),
                            extra_net_without_interruptions=t*marginal,
                            marginal_payback=(BASE.setup+BASE.write)/U/marginal),
             cost_intervals=cost_integrals(),second_intervention=step_two_intervention(),
             meter=metered(),
             rho_break=2*(GAUSS.inv_cdf(BASE.p1)/GAUSS.inv_cdf(BASE.p1+.05))**2-1,
             recovery_break=1-.05/(hit_rate(TWO,BASE)-hit_rate(ONE,BASE)),
             mean_proposed_delta=sum(r['share']*r['increment'] for r in variants if r['arm']=='retain'),
             unconditional={arm:q*d['sustained'] for arm,d in arms.items()},
             feedback_disabled={
                 'force_one_tap_command':test(trial_control=.75,service_control=.75),
                 'disconnect_extra_in_trial':test(trial_control=.75),
                 'disconnect_extra_in_service':test(service_control=.75),
                 'no_predictive_action':test(trial_control=.5,service_control=.5)},
             partition=decompose(),partition_recover=decompose(end=BASE.start),
             blind_upper=[blind_envelope(charge=c) for c in (11,10,9)],
             successive=[next_step(mode=mode) for mode in ('two','one','disconnect')])
    for arm,key in [('retain','ordinary'),('shunt','shunt')]:
        assert abs(arms[arm]['sustained']-out['partition'][key])<1e-11
        assert abs(arms[arm]['replaced']-out['partition_recover'][key])<1e-11
        assert abs(next(r['sustained_above_one'] for r in repeats
                        if r['index']==1 and r['arm']==arm and r['strict']==0)
                   -out['unconditional'][arm])<1e-11
    assert abs(out['partition']['ordinary']-sum(out['partition'][k]
               for k in ('shunt','new_write','cushion')))<1e-12
    assert abs(out['successive'][0]['unconditional']-next(
        r['alive'] for r in repeats if r['strict']==1 and r['index']==2
        and r['arm']=='retain'))<1e-11
    assert out['blind_upper'][0]['upper']<out['conditional']['retain']['sustained']
    txt=json.dumps(out,indent=2,allow_nan=False)
    (OUT/'results.json').write_text(txt+'\n',encoding='utf-8')
    print(txt)


if __name__=='__main__':
    main()
