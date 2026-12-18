"""R8 (reviewer).  Dependence on the exploiters' activity g.  The pre-registration promised a
mapping at g = 0.5 and 1.5 at the reference set; no output for it is committed.  R3b shows that
hand-set kernels with half the forecasters' weights leave no demand, so the activity matters.
Self-consistent window forecasters (weights are regression weights in the loop at that g),
k = 1, 2, 4, 8; g from 0.25 to 2; linear model, exact, nu = 0.02; probe reader at position 8.
What would show the result needs a minimum activity: W95 falling to the passive range (1 to 2)
for g of one half or less.
"""
import time
import numpy as np
import rv
t0 = time.time()
SETS = [(0.5, 0.3, 0.9), (0.0, 0.3, 0.9), (0.9, 0.3, 0.9), (0.5, 0.7, 0.9), (0.5, 0.1, 0.95), (0.5, 0.5, 0.5)]
KS = list(range(1, 25))
print("   g    | k | reference set: W95 at 8, part beyond k | six sets: median (range) of W95 at 8, median part beyond k, sets with a stable self-consistent chain")
for g in (0.25, 0.5, 0.75, 1.0, 1.25, 1.5, 2.0):
    for k in (1, 2, 4, 8):
        ns, pbs = [], []; ref = ('  x', '  x ')
        for (a, e, r0) in SETS:
            ch = rv.chain(a, e, r0, ('feats', rv.feat_window(k)), 8, g=g)
            if len(ch) < 8 or not all(x['ok'] and x['stable'] for x in ch[:7]): continue
            S = rv.spec(ch[7]['probe'], ch[7]['var']); full = rv.whole_record(S)[0]
            sh = np.array([rv.fit(S, rv.feat_window(q))[1] for q in KS]) / full
            n = rv.n_at(sh, KS, 0.95) or 25; ns.append(n); pbs.append(1 - sh[k - 1])
            if (a, e, r0) == SETS[0]: ref = (f"{n:3d}", f"{1 - sh[k - 1]:.2f}")
        print(f"   {g:4.2f} | {k} | {ref[0]} {ref[1]} | " + (f"{np.median(ns):4.1f} ({min(ns)}-{max(ns)}) {np.median(pbs):.2f} n={len(ns)}" if ns else "no stable chain"), flush=True)
print(f"time {time.time()-t0:.0f} s")
