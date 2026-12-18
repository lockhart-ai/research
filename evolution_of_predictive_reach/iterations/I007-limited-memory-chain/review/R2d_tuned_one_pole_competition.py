"""R2d (reviewer).  The theorist's recursive writers were examined at sole-owner activity g = 1
only.  Here: writers who keep ONE recursively updated number whose retention (pole) and read-out
are both fitted to the loop they create (the same construction as the last part of R2, which at
g = 1 reproduced the theorist's simulated result), at the competitive activity g = 1/theta, where
the theorist's own condition for a two-number filter to be full information, c0 g (1 + a) < 1,
fails in most sets.  Linear model, exact, nu = 0.02; probe reader at positions 2..6.  Beside
them: full information and one-symbol windows at the same activity.  The pole is searched in
(-0.98, 0.98); a pole at the bound is reported as such.
What would SUPPORT "at most a single step for memory as such" under competition: a need no larger
than below full information.  What would CONTRADICT it: a need as large as below windows.
"""
import sys, time
import numpy as np
from scipy.optimize import minimize_scalar
import rv
t0 = time.time()
KS = list(range(1, 25))
SETS = [(0.5, 0.3, 0.9), (0.0, 0.3, 0.9), (0.5, 0.5, 0.5), (0.5, 0.7, 0.9)]


def w95(S):
    full = rv.whole_record(S)[0]
    sh = np.array([rv.fit(S, rv.feat_window(k))[1] for k in KS]) / full
    return rv.n_at(sh, KS, 0.95) or 25


def best_pole(S):
    fv = lambda al: -rv.fit(S, [1 / (1 - al * rv.G.Z)])[1]
    best = min((minimize_scalar(fv, bounds=(lo, hi), method='bounded') for lo, hi in ((-0.98, 0.0), (0.0, 0.98))), key=lambda r: r.fun)
    return best.x

for (a, e, r0) in SETS:
    c0 = r0 * (1 - e); gamma = 0.5 * e / (1 - c0)
    for g in (1.0, 1 / rv.theta_of(e)):
        print(f"   a={a} e={e} r0={r0}, g = {g:.2f} (c0 g (1 + a) = {c0*g*(1+a):.2f})")
        for nm, crowd in (('full information', ('full',)), ('window 1', ('feats', rv.feat_window(1)))):
            ch = rv.chain(a, e, r0, crowd, 6, g=g)
            okc = len(ch) == 6 and all(x['ok'] and x['stable'] for x in ch[:5])
            print(f"      {nm:26s}: probe W95 at positions 2..6: " + (str([w95(rv.spec(x['probe'], x['var'])) for x in ch[1:]]) if okc else 'no stable state'))
        f = rv.feed_ar1(a); var = np.zeros(rv.NS); var[0] = 0.01; line = []; poles = []; cover = []; note = ''
        for j in range(1, 6):
            al = 0.0; conv = False
            for it in range(250):
                feats = [1 / (1 - al * rv.G.Z)]
                sc = rv.self_consistent(f, var, e, r0, g, feats)
                if not sc['ok']: break
                u, h, ok = rv.stage(f, e, r0, rv.crowd_kernel(g, sc['w'], feats))
                if not ok: break
                S = rv.spec(u, var); aln = best_pole(S)
                if abs(aln - al) < 1e-4: conv = True; break
                al = al + 0.2 * (aln - al)
            if not conv:
                note = f" [pole iteration did not converge at position {j}]"; break
            poles.append(al); cover.append(rv.fit(S, feats)[1] / rv.whole_record(S)[0])
            f = rv.convert(h, 0.5, j); var[j] = (0.02 * gamma ** j) ** 2
            probe, _, _ = rv.stage(f, e, r0, 0.0); line.append(w95(rv.spec(probe, var)))
        print(f"      one tuned recursive number : probe W95 at positions 2..: {line}; poles {np.round(poles, 3)}; share of the whole own record's forecast the writers' own forecast covers {np.round(cover, 3)}{note}", flush=True)
print(f"time {time.time()-t0:.0f} s")
