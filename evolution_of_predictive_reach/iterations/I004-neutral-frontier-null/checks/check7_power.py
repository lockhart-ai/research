"""Check 7. Which statistics separate a driven frontier from the null, and
the power of each (theory section 7). Individual-based version of the same
model so that lines of descent can be followed.

Driven alternative: parent weight exp((s - c) x). Nulls: (a) s = c = 0;
(b) s = 0, c > 0.

Per replicate and record time t:
  F      sustained maximum, window w = 10, occupancy k = 5
  G      sustained minimum (largest value the 5th smallest never exceeded... i.e.
         max over the window of the 5th smallest)
  range  F - G
  U, D   up and down steps on the line of descent of one individual drawn at
         random at time t, counting only steps taken from capacity >= 1
  Uf, Df the same counts on the line of descent of a holder of the greatest
         capacity at t (to show the bias from choosing the line by its capacity)
  skew   skewness of the population at t
  expo   log-log slope of F between the first and last record time
Tests are one-sided at 5%, with critical values from the simulated null,
except the up-fraction test, which is an exact binomial test against 1/2.
Seed 1007. Runtime about 4 minutes.
"""
import numpy as np
from scipy.stats import binom

rng = np.random.default_rng(1007)
out = []
def say(s):
    print(s, flush=True); out.append(s)

def run(N, mu, sel, times, R, w=10, k=5):
    T = max(times)
    x = np.zeros((R, N), dtype=np.int32); U = np.zeros((R, N), dtype=np.int32); D = np.zeros((R, N), dtype=np.int32)
    rows = np.arange(R)[:, None]
    res = {t: {} for t in times}
    need = set()
    for t in times:
        need.update(range(max(0, t - w), t + 1))
    topk = {}; botk = {}
    for t in range(T + 1):
        if t in need:
            part = np.partition(x, (k - 1, N - k), axis=1)
            botk[t] = part[:, k - 1].copy(); topk[t] = part[:, N - k].copy()
        if t in res:
            F = np.min([topk[u] for u in range(max(0, t - w), t + 1)], axis=0)
            G = np.max([botk[u] for u in range(max(0, t - w), t + 1)], axis=0)
            m = x.mean(1); d = x - m[:, None]; v = (d ** 2).mean(1)
            with np.errstate(divide='ignore', invalid='ignore'):
                sk = np.where(v > 0, (d ** 3).mean(1) / v ** 1.5, 0.0)
            top = x.argmax(1)[:, None]                 # a holder of the greatest capacity
            res[t] = dict(F=F, G=G, U=U[:, 0].copy(), D=D[:, 0].copy(), skew=sk, mean=m, min=x.min(1), max=x.max(1),
                          Uf=np.take_along_axis(U, top, 1)[:, 0], Df=np.take_along_axis(D, top, 1)[:, 0])
        if t == T:
            break
        if sel == 0.0:
            par = rng.integers(0, N, size=(R, N))
        else:
            wgt = np.exp(sel * (x - x.max(1, keepdims=True)))
            cw = np.cumsum(wgt, axis=1); cw /= cw[:, -1:]
            u = rng.random((R, N))
            flat = np.searchsorted((cw + np.arange(R)[:, None]).ravel(), (u + np.arange(R)[:, None]).ravel())
            par = np.minimum(flat.reshape(R, N) - np.arange(R)[:, None] * N, N - 1)
        x = np.take_along_axis(x, par, 1); U = np.take_along_axis(U, par, 1); D = np.take_along_axis(D, par, 1)
        r = rng.random((R, N))
        up = r < mu / 2; dn = (r >= mu / 2) & (r < mu) & (x >= 1)
        counted = x >= 1
        U += up & counted; D += dn
        x = x + up - dn
    return res

def power(null, alt, upper=True):
    crit = np.quantile(null, 0.95 if upper else 0.05)
    return (alt > crit).mean() if upper else (alt < crit).mean(), crit

R = 300
for (N, mu) in [(100, 0.001), (100, 0.1)]:
    times = [10 * N, 20 * N, 50 * N]
    say(f"\n===== N={N} mu={mu} (N mu = {N*mu:g}); R={R}; record times {times}")
    null = run(N, mu, 0.0, times, R)
    cases = [("null (a) again", 0.0), ("driven N s=1", 1.0 / N), ("driven N s=5", 5.0 / N), ("cost only N c=1 (null b)", -1.0 / N)]
    keep = {}
    for name, sel in cases:
        alt = run(N, mu, sel, times, R)
        keep[name] = alt
        say(f"-- {name}: sel = {sel:g}")
        for t in times:
            a, n0 = alt[t], null[t]
            pF, cF = power(n0['F'], a['F'])
            pR, cR = power(n0['F'] - n0['G'], a['F'] - a['G'])
            pS, cS = power(n0['skew'], a['skew'])
            nst = a['U'] + a['D']
            pv = binom.sf(a['U'] - 1, nst, 0.5)
            pU = (pv <= 0.05).mean()
            upfrac = a['U'].sum() / max(1, nst.sum())
            pMin = (a['G'] > 0).mean()
            nf = a['Uf'] + a['Df']; pUf = (binom.sf(a['Uf'] - 1, nf, 0.5) <= 0.05).mean()
            say(f"   t={t}: F mean {a['F'].mean():.1f} (null {n0['F'].mean():.1f}, null q95 {cF:.0f}) power {pF:.2f} | "
                f"up-fraction {upfrac:.3f}, steps/line {nst.mean():.1f}, binomial-test power {pU:.2f} | "
                f"range mean {(a['F']-a['G']).mean():.1f} (null q95 {cR:.0f}) power {pR:.2f} | "
                f"skew power {pS:.2f} | sustained min > 0 in {pMin:.2f} (null {(n0['G']>0).mean():.2f}) | "
                f"line of the frontier holder instead: up-fraction {a['Uf'].sum()/max(1, nf.sum()):.3f}, binomial test rejects in {pUf:.2f}")
        # growth exponent between first and last record time
        def expo(r_):
            f1 = np.maximum(r_[times[0]]['F'], 0.5); f2 = np.maximum(r_[times[-1]]['F'], 0.5)
            return np.log(f2 / f1) / np.log(times[-1] / times[0])
        e0, e1 = expo(null), expo(alt)
        pE, cE = power(e0, e1)
        say(f"   growth exponent of F between t={times[0]} and {times[-1]}: median {np.median(e1):.2f} (null median {np.median(e0):.2f}, q05 {np.quantile(e0,.05):.2f}, q95 {cE:.2f}); power {pE:.2f}")
    # the same driven runs read as 'return 2/N with cost 1/N' (net 1/N) and tested against the cost-only null (b)
    nb, dr = keep["cost only N c=1 (null b)"], keep["driven N s=1"]
    for t in times:
        pF, cF = power(nb[t]['F'], dr[t]['F'])
        say(f"-- net advantage 1/N with cost 1/N, tested against null (b): t={t}: null (b) F mean {nb[t]['F'].mean():.2f}, q95 {cF:.0f}; power {pF:.2f}")
open("out/check7.txt", "w").write("\n".join(out) + "\n")
