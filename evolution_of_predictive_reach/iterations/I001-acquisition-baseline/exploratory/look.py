import sys, numpy as np, collections
sys.path.insert(0,'/home/claude/research/evolution_of_predictive_reach/models/M01-rd-spots'); sys.path.insert(0,'/home/claude/research/evolution_of_predictive_reach/lib')
import m01io
from subsystems import segments, describe, Tracker
def track(prefix, theta=0.1, verbose=True):
    m=m01io.load_meta(prefix); t,u,v=m01io.load_fields(prefix,m)
    tr=Tracker(theta,m['N']); widths=[]; masses=[]; n=[]
    for k in range(len(t)):
        seg,ids=tr.step(t[k],v[k])
        n.append(len(seg))
        if k%50==0:
            d=describe(u[k],v[k],seg,m['dx']); widths+=list(seg[:,1]*m['dx']); masses+=list(d['mass'])
    kinds=collections.Counter((x['birth_kind'],x['end_kind']) for x in tr.tracks)
    ends=collections.Counter(x['end_kind'] for x in tr.tracks)
    life=np.array([x['end_t']-x['birth_t'] for x in tr.tracks if x['end_kind'] is not None and x['birth_kind']!='initial'])
    if verbose:
        print(prefix, 'tracks',len(tr.tracks),'mean n',np.mean(n),'ends',dict(ends))
        print('  birth kinds',collections.Counter(x['birth_kind'] for x in tr.tracks))
        if len(life): print('  completed lifetimes: n',len(life),'median',np.median(life),'mean',life.mean(),'q10,q90',np.percentile(life,[10,90]))
        print('  seg extent mean',np.mean(widths),'sd',np.std(widths),'mass mean',np.mean(masses))
    return tr
if __name__=="__main__":
    for p in sys.argv[1:]: track(p)
