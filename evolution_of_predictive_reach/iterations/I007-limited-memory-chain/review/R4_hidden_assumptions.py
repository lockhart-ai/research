"""R4 (reviewer).  Hidden assumptions of the reader's-need result (question 2): the by-product
arrives exactly one step later; the reader reads its stock exactly; value is taken at a one-step
lead; conversion noise is 2 per cent.  Linear model, exact, g = 1, six base sets; probe reader.

For window writers k = 0 (passive), 1, 2, 4 and full information:
  (a) conversion through a pool that releases a fraction d of its content per step
      (d = 1 is the report's one-step delay): W95 and the part beyond k at positions 4, 8.
  (b) reading noise: each number the reader stores carries independent noise of relative
      standard deviation r (relative to the stock's own standard deviation).  Share of the
      NOISELESS whole-record forecast captured by 1, k, k + 2, 8, 24 symbols, and the least window
      reaching 95 per cent of what 24 noisy symbols give.
  (c) lead: the reader must commit L = 1, 2, 3, 6 steps ahead.  Fraction of the stock's variance
      the whole own record forecasts at that lead, and W95 relative to it.
  (d) conversion noise nu = 0, 0.02, 0.1, 0.3.
What would CONTRADICT the report's result as general: the need falling back to the passive
chain's (1 to 2) under a pool, noise or a longer lead.
"""
import sys, time
import numpy as np
import rv
t0 = time.time()
SETS = [(0.5, 0.3, 0.9), (0.0, 0.3, 0.9), (0.9, 0.3, 0.9), (0.5, 0.7, 0.9), (0.5, 0.1, 0.95), (0.5, 0.5, 0.5)]
KS = list(range(1, 25))
WRITERS = [('passive', None, 0), ('window 1', ('feats', rv.feat_window(1)), 1), ('window 2', ('feats', rv.feat_window(2)), 2), ('window 4', ('feats', rv.feat_window(4)), 4), ('full information', ('full',), 0)]


def prof(S, lead=1, noise=0.0):
    full, _ = rv.whole_record(S, lead)
    sh = np.array([rv.fit(S, rv.feat_window(k), lead, noise)[1] for k in KS]) / full
    return sh, full / S.mean()


def med(vals):
    vals = [v for v in vals if v is not None]
    return f"{np.median(vals):4.1f} ({min(vals)}-{max(vals)})" if vals else "    -    "

print("== (a) conversion through a pool with release fraction d: median (range) over six sets of W95 at position 4 | at 8 | median part beyond k at 8")
for d in (1.0, 0.5, 0.2, 0.1):
    print(f"   d = {d}")
    for nm, crowd, k in WRITERS:
        n4, n8, pb = [], [], []
        for (a, e, r0) in SETS:
            ch = rv.chain(a, e, r0, crowd, 8, pool=d)
            if len(ch) < 8 or not all(x['ok'] and x['stable'] for x in ch[:7]): continue
            for j, lst in ((4, n4), (8, n8)):
                sh, _ = prof(rv.spec(ch[j - 1]['probe'], ch[j - 1]['var'])); lst.append(rv.n_at(sh, KS, 0.95) or 25)
            if k: pb.append(1 - sh[k - 1])
        print(f"      {nm:17s}: {med(n4)} | {med(n8)} | " + (f"{np.median(pb):.2f}" if pb else "  - ") + f"   (valid sets {len(n8)})")
    sys.stdout.flush()

print("\n== (b) reading noise on every stored number (relative sd r of the stock's sd); reference set, probe at position 6")
print("   writer, r | share of the noiseless whole-record forecast captured by 1, k, k+2, 8, 24 noisy symbols | least window for 95 per cent of the 24-symbol noisy reader")
for nm, crowd, k in WRITERS:
    ch = rv.chain(0.5, 0.3, 0.9, crowd, 6); S = rv.spec(ch[5]['probe'], ch[5]['var'])
    for r in (0.0, 0.1, 0.3, 1.0):
        sh, _ = prof(S, noise=r); kk = max(k, 1)
        print(f"      {nm:17s} r={r:3.1f} | {sh[0]:.3f} {sh[kk-1]:.3f} {sh[kk+1]:.3f} {sh[7]:.3f} {sh[23]:.3f} | {rv.n_at(sh / sh[23], KS, 0.95)}")
print("   six sets, r = 0.3, position 8: median (range) of the least window for 95 per cent of the 24-symbol noisy reader")
for nm, crowd, k in WRITERS:
    v = []
    for (a, e, r0) in SETS:
        ch = rv.chain(a, e, r0, crowd, 8)
        if len(ch) < 8 or not all(x['ok'] and x['stable'] for x in ch[:7]): continue
        sh, _ = prof(rv.spec(ch[7]['probe'], ch[7]['var']), noise=0.3); v.append(rv.n_at(sh / sh[23], KS, 0.95))
    print(f"      {nm:17s}: {med(v)}")
sys.stdout.flush()

print("\n== (c) lead L: reference set, probe at position 6: fraction of the stock's variance the whole own record forecasts at lead L | W95 relative to it | share in k and k + 2 symbols")
for nm, crowd, k in WRITERS:
    ch = rv.chain(0.5, 0.3, 0.9, crowd, 6); S = rv.spec(ch[5]['probe'], ch[5]['var']); kk = max(k, 1)
    for L in (1, 2, 3, 6):
        sh, r2 = prof(S, lead=L)
        print(f"      {nm:17s} L={L}: {r2:.3f} | {rv.n_at(sh, KS, 0.95)} | {sh[kk-1]:.3f} {sh[kk+1]:.3f}")
print("   six sets, position 8: median (range) of W95 at lead 3")
for nm, crowd, k in WRITERS:
    v = []
    for (a, e, r0) in SETS:
        ch = rv.chain(a, e, r0, crowd, 8)
        if len(ch) < 8 or not all(x['ok'] and x['stable'] for x in ch[:7]): continue
        sh, _ = prof(rv.spec(ch[7]['probe'], ch[7]['var']), lead=3); v.append(rv.n_at(sh, KS, 0.95) or 25)
    print(f"      {nm:17s}: {med(v)}")
sys.stdout.flush()

print("\n== (d) conversion noise nu: reference set, W95 at positions 4 / 8 and the part beyond k at 8")
for nu in (0.0, 0.02, 0.1, 0.3):
    cells = []
    for nm, crowd, k in WRITERS:
        ch = rv.chain(0.5, 0.3, 0.9, crowd, 8, nu=nu)
        s4, _ = prof(rv.spec(ch[3]['probe'], ch[3]['var'])); s8, _ = prof(rv.spec(ch[7]['probe'], ch[7]['var']))
        cells.append(f"{nm}: {rv.n_at(s4, KS, 0.95)}/{rv.n_at(s8, KS, 0.95)}" + (f" ({1 - s8[k-1]:.2f})" if k else ""))
    print(f"   nu = {nu}: " + "; ".join(cells))
print(f"time {time.time()-t0:.0f} s")
