import sys, numpy as np, time
from scan1 import run, npulses
import m01io
def show(tag, **kw):
    t0=time.time()
    m,t,u,v=run(tag, **kw)
    el=time.time()-t0
    counts=np.array([npulses(r) for r in v])
    print(f"--- {tag} {kw.get('drive')} elapsed {el:.1f}s frames {len(t)} pulses: mean {counts.mean():.1f} min {counts.min()} max {counts.max()} ; vmax {v.max():.2f}")
    print(" counts every 20 frames:", counts[::max(1,len(counts)//30)].tolist())
    return m,t,u,v,counts
base=dict(N=4000,dx=0.1,dt=0.05,kappa=0.09,F_lo=0.02,F_hi=0.04,Lr=250,t_switch=100,sigma_u=0.002,sigma_v=0.02,T=12000,t_burn=2000,t_out=10,n_init=8)
if __name__=="__main__":
    for d,p in [(0,0.9),(1,0.9),(1,0.5),(2,0.5)]:
        m,t,u,v,counts=show(f"e{d}_{p}", drive=d, p_stay=p, seed=1, seed_drive=1, **base)
