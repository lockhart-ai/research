"""R4b (reviewer).  Two follow-ups to R4 and R2b, linear model, exact, g = 1, nu = 0.02.

 (e) Noise in the WRITERS' memory.  Each number the crowd stores is read with noise of relative
     standard deviation r (relative to that number's own sd).  Independent noise (different for
     each consumer: it averages out over the crowd and only shrinks the weights they arrive at)
     and common noise (the same for the whole crowd: it is written into the stock).
     Probe W95 at positions 4 and 8 and the part beyond k at 8, window writers k = 1, 2, 4.
 (f) A finer map of conversion through a pool (release fraction d per step; d = 1 is the
     report's exact one-step delay): W95, part beyond k, and growth of the crowd's relative
     variance per stage between positions 5 and 6.
What would CONTRADICT the report's result as robust: the need falling to the passive chain's
(1 to 2) at modest noise (r of 0.1) or with a pool that holds the by-product for about a step
(d of 0.7 to 0.9).
"""
import sys, time
import numpy as np
import rv
t0 = time.time()
SETS = [(0.5, 0.3, 0.9), (0.0, 0.3, 0.9), (0.9, 0.3, 0.9), (0.5, 0.7, 0.9), (0.5, 0.1, 0.95), (0.5, 0.5, 0.5)]
KS = list(range(1, 25))


def prof(S):
    full = rv.whole_record(S)[0]
    return np.array([rv.fit(S, rv.feat_window(k))[1] for k in KS]) / full


def row(k, **kw):
    n4, n8, pb, gr = [], [], [], []
    for (a, e, r0) in SETS:
        ch = rv.chain(a, e, r0, ('feats', rv.feat_window(k)) if k else None, 8, **kw)
        if len(ch) < 8 or not all(x['ok'] and x['stable'] for x in ch[:7]): continue
        s4 = prof(rv.spec(ch[3]['probe'], ch[3]['var'])); s8 = prof(rv.spec(ch[7]['probe'], ch[7]['var']))
        n4.append(rv.n_at(s4, KS, 0.95) or 25); n8.append(rv.n_at(s8, KS, 0.95) or 25)
        if k: pb.append(1 - s8[k - 1])
        c0 = r0 * (1 - e); gamma = 0.5 * e / (1 - c0)
        gr.append(rv.spec(ch[5]['u'], ch[5]['var']).mean() / rv.spec(ch[4]['u'], ch[4]['var']).mean() / gamma ** 2)
    f = lambda v: f"{np.median(v):4.1f} ({min(v)}-{max(v)})" if v else "    -    "
    return f"{f(n4)} | {f(n8)} | " + (f"{np.median(pb):.2f}" if pb else "  - ") + f" | {np.median(gr):.2f} | {len(n8)}"

print("== (e) noise in the writers' memory: median (range) over six sets of W95 at 4 | at 8 | part beyond k at 8 | growth of relative variance per stage (5 to 6) | valid sets")
for lab, kws in (("no noise", dict()), ("independent, r = 0.1", dict(wnoise=0.1)), ("independent, r = 0.3", dict(wnoise=0.3)), ("independent, r = 1.0", dict(wnoise=1.0)),
                 ("common, r = 0.03", dict(cnoise=0.03)), ("common, r = 0.1", dict(cnoise=0.1)), ("common, r = 0.3", dict(cnoise=0.3))):
    for k in (1, 2, 4):
        print(f"   {lab:22s} window {k}: {row(k, **kws)}", flush=True)

print("\n== (f) conversion through a pool with release fraction d: same columns")
for d in (1.0, 0.9, 0.8, 0.7, 0.5, 0.3):
    for k in (0, 1, 2, 4):
        print(f"   d = {d:3.1f}  " + ("passive " if k == 0 else f"window {k}") + f": {row(k, pool=d)}", flush=True)
print(f"time {time.time()-t0:.0f} s")
