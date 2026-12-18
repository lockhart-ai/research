import subprocess, sys, json, numpy as np, itertools, os
sys.path.insert(0, '/home/claude/research/evolution_of_predictive_reach/models/M01-rd-spots')
import m01io
B='/home/claude/research/evolution_of_predictive_reach/models/M01-rd-spots/rd1d'
def run(tag, **kw):
    args=[B]+[f"{k}={v}" for k,v in kw.items()]+[f"out=/tmp/m01/{tag}"]
    subprocess.run(args, check=True)
    m=m01io.load_meta(f"/tmp/m01/{tag}")
    t,u,v=m01io.load_fields(f"/tmp/m01/{tag}",m)
    return m,t,np.array(u),np.array(v)
def npulses(vrow, th=0.1):
    a=vrow>th
    return int(np.sum(a & ~np.roll(a,1)))
if __name__=="__main__":
    for kappa in [0.06,0.07,0.08,0.09,0.10]:
        for F in [0.01,0.02,0.03,0.04,0.06]:
            m,t,u,v=run("s",N=1000,dx=0.1,dt=0.05,kappa=kappa,F_lo=F,F_hi=F,drive=0,T=3000,t_out=50,n_init=1)
            counts=[npulses(r) for r in v[::6]]
            print(f"kappa={kappa:.2f} F={F:.3f} pulses over time {counts} vmax={v[-1].max():.2f} umin={u[-1].min():.2f} meanv={v[-1].mean():.3f}", flush=True)
