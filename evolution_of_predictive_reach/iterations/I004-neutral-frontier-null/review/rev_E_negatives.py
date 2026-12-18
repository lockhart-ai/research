"""Reviewer check E. The report's negative claims, reproduced with the
reviewer's simulator at N = 200 (the theorist used N = 100): growth
exponent, minimum test, range, record high, mean. One run each, 5%
one-sided, critical values from the simulated null. w = 10, k = 5.
Also: is 'the frontier moves while the simplest persist' really outside
null (a)? Fraction of null runs in which capacity 0 is still held by at
least 5 individuals while the frontier has risen. Seed 4005.
"""
import numpy as np
from math import sqrt
from revlib import ibm, walk_law

rng = np.random.default_rng(4005)
out = []
def say(s):
    print(s, flush=True); out.append(s)

R = 300
for (N, mu) in [(200, 0.05), (200, 0.0005)]:
    times = [N // 2, N, 2 * N, 5 * N, 10 * N, 20 * N, 50 * N]
    kern = {1: mu / 2, -1: mu / 2}
    say(f"\n===== N={N} mu={mu} (N mu={N*mu:g}), R={R}")
    null = ibm(N, max(times), R, rng, kern, times, track_record=True)
    ex = walk_law(kern, max(times), 400, times); xs = np.arange(400)
    for t in times:
        n = null[t]
        say(f" null t={t} (t/N={t/N:g}): F mean {n['F'].mean():.2f}, mean capacity {n['mean'].mean():.2f} (E[Y_t]={ex[t]@xs:.2f}); "
            f"record high / current max = {n['rec'].mean()/max(n['max'].mean(),1e-9):.2f}; sustained minimum > 0 in {(n['G']>0).mean():.2f}; "
            f"at least 5 individuals at capacity 0 throughout the window in {(n['G']==0).mean():.2f}; "
            f"F >= 3 and those 5 at capacity 0 together in {((n['F']>=3)&(n['G']==0)).mean():.2f}")
    def expo(r_, a, b):
        return np.log(np.maximum(r_[b]['F'], .5) / np.maximum(r_[a]['F'], .5)) / np.log(b / a)
    e0 = expo(null, 10 * N, 50 * N)
    say(f" null growth exponent of F, 10N to 50N: median {np.median(e0):.2f}, 5% {np.quantile(e0,.05):.2f}, 95% {np.quantile(e0,.95):.2f}")
    for name, s in [("driven N s=1", 1 / N), ("driven N s=5", 5 / N)]:
        alt = ibm(N, max(times), R, rng, kern, times, sel=s)
        e1 = expo(alt, 10 * N, 50 * N)
        say(f" {name}: growth exponent median {np.median(e1):.2f}; power of the exponent {(e1 > np.quantile(e0, .95)).mean():.2f}")
        for t in (10 * N, 20 * N, 50 * N):
            a, n = alt[t], null[t]
            pF = (a['F'] > np.quantile(n['F'], .95)).mean()
            pR = ((a['F'] - a['G']) > np.quantile(n['F'] - n['G'], .95)).mean()
            pM = (a['mean'] > np.quantile(n['mean'], .95)).mean()
            say(f"   t={t}: F mean {a['F'].mean():.1f} (null {n['F'].mean():.1f}); power: frontier position {pF:.2f}, mean capacity (against simulated null) {pM:.2f}, range {pR:.2f}; "
                f"range mean {(a['F']-a['G']).mean():.2f} (null {(n['F']-n['G']).mean():.2f}); sustained min > 0 in {(a['G']>0).mean():.2f} (null {(n['G']>0).mean():.2f})")
open("out/rev_E.txt", "w").write("\n".join(out) + "\n")
