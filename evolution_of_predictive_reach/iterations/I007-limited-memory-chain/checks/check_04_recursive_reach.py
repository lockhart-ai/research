"""check_04 (question 3, linear model).  Is the demand below exploiters with limited memory a
demand for MORE memory, or only for a different kind (X20)?

Part A.  Recursive readers.  A reader that keeps m numbers, updated linearly from its own stock
(forecast q_{t+1} = [Nm(z)/D(z)] u_t, deg Nm <= m-1, deg D = m, optimised numerically from
several starts; the m-symbol window is the special case D = 1, so the result is never worse than
the window's and is an upper bound on the least error).  Reported: share of the whole own
record's forecast variance captured with m = 1, 2, 3, 4 numbers, beside windows of the same size.
Optimiser test with a known answer: for u = (1 + 0.6 z)/(1 - 0.7 z) eps the exact predictor keeps
one number, so m = 1 must give share 1.000 while a one-symbol window does not.
  What would kill the lead as a demand for more memory (outcome 2): m <= 3 capturing at least
  95 per cent at every reader position and every exploiters' memory.
  What would contradict E3: m = 3 capturing less than 95 per cent in more than a tenth of cases.

Part B.  Readers with reach (they see the stock one position up).  Residual variance of the
next stock, as a fraction of the forecast variance available from the chain's whole state, for
  own present value + upstream present value (no memory);
  the same + the upstream stock's last k' values, k' = 1..k;
  the same + the upstream consumers' own forecast.
The last, and k' = k, are exact at nu = 0 by the model's own recursion: ALGEBRA, a test of the
code, not a check.  What can fail is how much a memoryless reach reader lacks, and whether reach
with less memory than the exploiters hold is enough.
"""
import os, sys, json, time
os.environ.setdefault('I007_LOGN', '12')
import numpy as np
from lm import *
np.set_printoptions(linewidth=170, precision=3, suppress=True)
kap = 0.5; t0 = time.time()
A_ = (0.0, 0.5, 0.9); E_ = (0.1, 0.3, 0.5, 0.7); R_ = (0.5, 0.9, 0.99)

def rshare(u, var, ms, tries=3):
    S = spec(u, var); gam = acov(u, var, 420); full = win_fit(gam, 200)[1]
    out = {}
    for m in ms:
        Jm, _ = recursive_fit(S, m, gam, tries=tries)
        out[m] = ((gam[0] - Jm) / full, win_fit(gam, m)[1] / full)
    return out

print("== optimiser test with a known answer: u = (1 + 0.6 z)/(1 - 0.7 z) eps")
u = {'eps': (1 + 0.6 * Z) / (1 - 0.7 * Z)}; o = rshare(u, {'eps': 1.0}, (1, 2))
print(f"   m=1: recursive share {o[1][0]:.6f} (exact 1), one-symbol window {o[1][1]:.4f};  m=2: {o[2][0]:.6f}, window {o[2][1]:.4f}")

def chain_above(a, e, r0, g, k, Jmax, nu=0.0):
    """Stocks of a passive reader at each J <= Jmax, plus the signals needed for the reach readers."""
    f = feed_ar1(a); var = {'eps': 0.01}; c0 = r0 * (1 - e); gamma = kap * e / (1 - c0); out = {}
    up = None
    for j in range(1, Jmax + 1):
        u, _ = stage_window(f, e, r0, 0.0, [])
        out[j] = dict(u=u, up=up, var=dict(var))
        if j == Jmax: break
        if k == 0:
            uu, h = stage_window(f, e, r0, 0.0, []); b = np.zeros(0)
        else:
            sols = self_consistent(f, var, e, r0, g, k, nrand=0)
            if not sols: break
            b = sols[0]['b']; uu, h = stage_window(f, e, r0, g, b)
        up = dict(u=uu, b=b)
        nm = f'eta{j+1}' if nu > 0 else None
        fk, nz = convert(h, kap, nm)
        if nu > 0: var[nm] = (nu * gamma ** j) ** 2
        f = add(fk, nz)
    return out

res = []
print("\n== Part A, reference set a=0.5 e=0.3 r0=0.9: share captured, recursive m numbers [window of m symbols]")
for gl, g in (("g=1", 1.0), ("g=1/theta", 1 / theta_of(0.3))):
    for k in (0, 1, 2, 3, 4, 6, 8):
        ch = chain_above(0.5, 0.3, 0.9, g, k, 8)
        for J in (2, 4, 6, 8):
            if J not in ch: print(f"   {gl} k={k} J={J}: no stable state above"); continue
            o = rshare(ch[J]['u'], ch[J]['var'], (1, 2, 3, 4), tries=4)
            res.append(dict(a=0.5, e=0.3, r0=0.9, g=g, k=k, J=J, rec={m: o[m][0] for m in o}, win={m: o[m][1] for m in o}, ref=True))
            print(f"   {gl} k={k} J={J}: " + "  ".join(f"m={m}: {o[m][0]:.3f} [{o[m][1]:.3f}]" for m in (1, 2, 3, 4)), flush=True)
        if gl == "g=1/theta" and k == 0: pass
print(f"   ({time.time()-t0:.0f} s)", file=sys.stderr, flush=True)

print("\n== Part A, all 36 base sets, g=1, nu=0: recursive m = 2 and 3 (and windows), exploiters' k in {1, 2, 4, 8}, reader at J = 4 and 8")
for a in A_:
    for e in E_:
        for r0 in R_:
            for k in (1, 2, 4, 8):
                ch = chain_above(a, e, r0, 1.0, k, 8)
                for J in (4, 8):
                    if J not in ch: continue
                    o = rshare(ch[J]['u'], ch[J]['var'], (2, 3), tries=2)
                    res.append(dict(a=a, e=e, r0=r0, g=1.0, k=k, J=J, rec={m: o[m][0] for m in o}, win={m: o[m][1] for m in o}, ref=False))
            print(f"   done {a} {e} {r0} ({time.time()-t0:.0f} s)", file=sys.stderr, flush=True)
json.dump(res, open('out_04_recursive.json', 'w'))
scan = [r for r in res if not r['ref']]
def q3(x): x = np.array(x, float); return f"{x.min():.3f}/{np.median(x):.3f}/{x.max():.3f}"
for m in (2, 3):
    x = np.array([r['rec'][m] for r in scan]); w = np.array([r['win'][m] for r in scan])
    print(f"   m={m}: recursive share min/median/max {q3(x)}; fraction of the {len(scan)} cases with at least 0.95: {np.mean(x >= 0.95):.3f}, at least 0.99: {np.mean(x >= 0.99):.3f}"
          f" | window of {m}: {q3(w)}; at least 0.95: {np.mean(w >= 0.95):.3f}")
    for k in (1, 2, 4, 8):
        for J in (4, 8):
            xs = [r['rec'][m] for r in scan if r['k'] == k and r['J'] == J]
            print(f"      k={k} J={J}: {q3(xs)}  at least 0.95 in {np.mean(np.array(xs) >= 0.95):.2f} of {len(xs)}")
print("   cases where three numbers capture less than 0.95 (a, e, r0, k, J: recursive 2 / 3, window 3):")
for r in scan:
    if r['rec'][3] < 0.95: print(f"      {r['a']} {r['e']} {r['r0']} k={r['k']} J={r['J']}: {r['rec'][2]:.3f} / {r['rec'][3]:.3f}, window {r['win'][3]:.3f}")

# ---------------------------------------------------------------- Part B
def resid(target, lead, preds, var):
    """Residual variance of target_{t+lead} given predictors [(signal, lag)], all at or before t."""
    H = 40
    n = len(preds); Sg = np.zeros((n, n)); c = np.zeros(n)
    for i, (si, li) in enumerate(preds):
        c[i] = xcov(target, si, var, H)[H + lead + li]          # Cov(target_{t+lead}, s_{t-li})
        for j, (sj, lj) in enumerate(preds):
            Sg[i, j] = xcov(si, sj, var, H)[H + lj - li]        # Cov(si_{t-li}, sj_{t-lj})
    vt = xcov(target, target, var, H)[H]
    w = np.linalg.lstsq(Sg, c, rcond=1e-12)[0]
    return vt - c @ w, vt

print("\n== Part B, readers with reach.  Entries: fraction of the available forecast variance NOT captured.")
print("   columns: whole own record (no reach) | own + upstream present | + upstream last 1, 2, .., k values | + upstream consumers' forecast (algebra: 0 at nu=0)")
allB = []
for (a, e, r0) in [(0.5, 0.3, 0.9)] + [(a, e, r0) for a in A_ for e in E_ for r0 in R_ if (a, e, r0) != (0.5, 0.3, 0.9)]:
    for nu in ((0.0, 0.02) if (a, e, r0) == (0.5, 0.3, 0.9) else (0.0,)):
        for k in (1, 2, 4):
            ch = chain_above(a, e, r0, 1.0, k, 8, nu=nu)
            for J in (2, 4, 8):
                if J not in ch: continue
                u, up, var = ch[J]['u'], ch[J]['up'], ch[J]['var']
                gam = acov(u, var, 420); own_full = win_fit(gam, 200)[1]
                noise = var.get(f'eta{J}', 0.0)
                avail = gam[0] - noise                                           # forecast variance from the chain's whole state
                p_up = mul(Z * Bpoly(up['b']), up['u'])                          # upstream consumers' forecast p_t (made at t-1)
                row = [1 - own_full / avail]
                for kq in range(0, k + 1):
                    preds = [(u, 0)] + [(up['u'], i) for i in range(0, kq + 1)]
                    rv, vt = resid(u, 1, preds, var); row.append((rv - noise) / avail)
                rv, vt = resid(u, 1, [(u, 0), (up['u'], 0), (p_up, 0)], var); row.append((rv - noise) / avail)
                allB.append(dict(a=a, e=e, r0=r0, nu=nu, k=k, J=J, row=row))
                if (a, e, r0) == (0.5, 0.3, 0.9):
                    print(f"   reference, nu={nu}, k={k}, J={J}: " + " | ".join(f"{x:.2e}" for x in row))
B0 = [r for r in allB if r['nu'] == 0.0]
print(f"   all 36 base sets, nu=0, g=1, k in (1,2,4), J in (2,4,8): {len(B0)} cases")
print(f"     whole own record, not captured: min/median/max {q3([r['row'][0] for r in B0])}")
print(f"     own + upstream present, no memory: {q3([r['row'][1] for r in B0])};  fraction of cases in which this memoryless reach reader does WORSE than the whole own record: {np.mean([r['row'][1] > r['row'][0] for r in B0]):.3f}")
print(f"     reach + upstream memory one short of the exploiters' (k-1 past values; k=2,4 only): {q3([r['row'][r['k']] for r in B0 if r['k'] > 1])}")
print(f"     reach + upstream memory equal to the exploiters' (k past values): largest {max(abs(r['row'][r['k']+1]) for r in B0):.1e}  (algebra)")
print(f"     reach + the exploiters' forecast: largest {max(abs(r['row'][-1]) for r in B0):.1e}  (algebra)")
json.dump(allB, open('out_04_reach.json', 'w'))
print(f"   time {time.time()-t0:.0f} s")
