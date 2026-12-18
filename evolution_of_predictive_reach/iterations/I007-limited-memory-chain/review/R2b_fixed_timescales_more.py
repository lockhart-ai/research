"""R2b (reviewer).  Follow-up to R2: how far does the reader's need creep when writers hold more
fixed-timescale filters, and what do noise, competition and a feed with several time scales change?

Part A.  Writers hold the m fastest filters of a fixed bank.  Bank ratio 2 (tau = 1, 2, 4, ...) with
         m = 1..8, and a denser bank of ratio sqrt 2 with m = 1..12.  Probe reader at 4, 6, 8.
         Would CONTRADICT "at most a single step for memory as such": W95 rising steadily with m
         (as it does with a window's k).  Would SUPPORT it: W95 levelling off at a few symbols.
         Also printed: largest real part and largest modulus of the eigenvalues of the plain-
         adjustment map of the read-out weights (batch adjustment converges iff modulus < 1; slow
         continual adjustment iff real part < 1).
Part B.  Read-out noise common to the crowd (written into the stock), and competitive activity.
Part C.  A feed with several time scales (a stand-in for hidden state / long memory): four AR(1)
         components, a = 0.5, 0.9, 0.98, 0.995, equal variances.  The theorist's proof that two
         recursive numbers are full information at position 1 uses a feed with ONE mode.  Tested:
         the share of the available (full-information) forecast variance that self-consistent
         TUNED writers with m = 1, 2, 3 free real poles capture at position 1, under the one-mode
         feed (must be 1.000 for m = 2 where c0 g (1 + a) < 1) and under the four-mode feed; and
         what a probe reader then needs below them.
         Would CONTRADICT the theorist: under the one-mode feed m = 2 not reaching 1.000.
         Would show a MISSING CONDITION: under the four-mode feed m = 2 falling short.
"""
import sys, time
import numpy as np
import rv
t0 = time.time()
KS = list(range(1, 25))
SETS3 = [(0.5, 0.3, 0.9), (0.0, 0.3, 0.9), (0.5, 0.5, 0.5)]


def need(S, feats=None):
    full = rv.whole_record(S)[0]
    sh = np.array([rv.fit(S, rv.feat_window(k))[1] for k in KS]) / full
    same = rv.fit(S, feats)[1] / full if feats is not None else np.nan
    return rv.n_at(sh, KS, 0.95) or 25, rv.n_at(sh, KS, 0.99) or 25, same, sh


print("== Part A: writers with the m fastest filters of a fixed bank; probe reader; g = 1, nu = 0.02")
for ratio, mmax in ((2.0, 8), (2 ** 0.5, 12)):
    taus = [ratio ** i for i in range(mmax)]
    bank = rv.feat_exp(taus)
    for (a, e, r0) in SETS3:
        print(f"   bank ratio {ratio:.3f}, a={a} e={e} r0={r0}:  m | W95 at 4, 6, 8 | W99 at 8 | share captured at 8 by a reader with the writers' own filters | eigenvalues of plain adjustment: largest real part, largest modulus (over positions 1..7)")
        for m in range(1, mmax + 1):
            ch = rv.chain(a, e, r0, ('feats', bank[:m]), 8)
            if len(ch) < 8 or not all(x['ok'] and x['stable'] for x in ch[:7]):
                print(f"      {m:2d} | no stable self-consistent state by position {len(ch)}"); continue
            n = {j: need(rv.spec(ch[j - 1]['probe'], ch[j - 1]['var']), bank[:m]) for j in (4, 6, 8)}
            re = max(float(np.max(x['eig'].real)) for x in ch[:7]); mo = max(float(np.max(np.abs(x['eig']))) for x in ch[:7])
            print(f"      {m:2d} | {n[4][0]:2d} {n[6][0]:2d} {n[8][0]:2d} | {n[8][1]:2d} | {n[8][2]:.3f} | {re:8.2f} {mo:8.2f}")
        sys.stdout.flush()
print(f"   ({time.time()-t0:.0f} s)", file=sys.stderr, flush=True)

print("\n== Part B: reference set.  (i) read-out noise common to the crowd, relative sd 0.3 of each stored number; (ii) competitive activity g = 1/theta")
bank = rv.feat_exp([1, 2, 4, 8, 16, 32, 64, 128])
kinds = [('window 1', rv.feat_window(1)), ('window 2', rv.feat_window(2)), ('window 4', rv.feat_window(4)),
         ('bank {1,2}', bank[:2]), ('bank {1,2,4,8}', bank[:4]), ('bank {2,8}', [bank[1], bank[3]]), ('bank {2,8,32}', [bank[1], bank[3], bank[5]])]
gc = 1 / rv.theta_of(0.3)
for lab, kw in (("g = 1, no read-out noise", dict()), ("g = 1, common read-out noise 0.3", dict(cnoise=0.3)), (f"g = 1/theta = {gc:.2f}", dict(g=gc))):
    print(f"   {lab}:  writer | W95 at 2..8 | share of the stock's variance the own record forecasts at 8")
    for nm, feats in kinds:
        ch = rv.chain(0.5, 0.3, 0.9, ('feats', feats), 8, **kw)
        good = 0
        for x in ch:
            if not (x['ok'] and x['stable']): break
            good += 1
        cells = []
        for j in range(2, 9):
            if j - 1 > good or j > len(ch): cells.append(' x'); continue
            S = rv.spec(ch[j - 1]['probe'], ch[j - 1]['var']); cells.append(f"{need(S)[0]:2d}")
        r2 = (rv.whole_record(rv.spec(ch[7]['probe'], ch[7]['var']))[0] / rv.spec(ch[7]['probe'], ch[7]['var']).mean()) if good >= 7 and len(ch) >= 8 else np.nan
        print(f"      {nm:16s} | {' '.join(cells)} | {r2:.3f}")
    sys.stdout.flush()
print(f"   ({time.time()-t0:.0f} s)", file=sys.stderr, flush=True)

print("\n== Part C: tuned recursive writers (free real poles, read-out and poles both fitted to their own loop), position 1 and below")
MIX_A = [0.5, 0.9, 0.98, 0.995]
def feeds(kind, a):
    if kind == 'one mode':
        f = rv.feed_ar1(a); var = np.zeros(rv.NS); var[0] = 0.01; fresh = None
    else:
        ww = [np.sqrt(0.01 / 0.75 / 4 * (1 - x * x)) for x in MIX_A]      # each mode carries a quarter of the variance of the one-mode feed at a = 0.5
        f = rv.feed_mix(MIX_A, ww); var = np.zeros(rv.NS); fresh = rv.zeros()
        for i, w in enumerate(ww):
            var[rv.NS - 1 - i] = 1.0; fresh[rv.NS - 1 - i] = w
    return f, var, fresh
for (a, e, r0) in SETS3:
    c0 = r0 * (1 - e); gamma = 0.5 * e / (1 - c0)
    for kind in ('one mode', 'four modes'):
        f1, var1, fresh1 = feeds(kind, a)
        # full information at position 1: what is available about the next stock
        chF = rv.chain(a, e, r0, ('full',), 1, nu=0.0, f1=f1, var1=var1, fresh1=fresh1)
        print(f"   a={a} e={e} r0={r0}, feed with {kind} (c0 (1 + a) = {c0*(1+a):.2f} for the one-mode feed):")
        # passive chain and full-information chain: reader's need under this feed
        for nm, crowd in (('passive', None), ('full information', ('full',)), ('window 2', ('feats', rv.feat_window(2)))):
            ch = rv.chain(a, e, r0, crowd, 6, f1=f1, var1=var1, fresh1=fresh1)
            ns = [need(rv.spec(x['probe'], x['var']))[0] for x in ch[1:]] if all(x['ok'] and x['stable'] for x in ch[:5]) else []
            print(f"      {nm:18s}: probe W95 at positions 2..6: {ns}")
        for m in (1, 2, 3):
            f = f1; var = var1.copy(); line = []; note = ''
            for j in range(1, 6):
                tc = rv.tuned_crowd(f, var, e, r0, 1.0, m)
                if not tc['ok']:
                    note = f" [pole iteration did not converge at position {j}]"; break
                S = rv.spec(tc['u'], var)
                if j == 1:
                    # available at position 1 = variance of the stock minus that of the feed's unannounced part
                    fresh_var = var1[0] if kind == 'one mode' else float(sum(var1[rv.NS - 1 - i] * abs(fresh1[rv.NS - 1 - i][0]) ** 2 for i in range(len(MIX_A))))
                    avail = S.mean() - fresh_var
                    covered = rv.fit(S, rv.feat_poles(tc['al']))[1]
                    whole = rv.whole_record(S)[0]
                    head = f"position 1: writers' forecast covers {covered/avail:.4f} of the available variance (whole own record {whole/avail:.4f}); poles {np.round(tc['al'],3)}"
                f = rv.convert(tc['h'], 0.5, j); var[j] = (0.02 * gamma ** j) ** 2
                probe, _, _ = rv.stage(f, e, r0, 0.0)
                line.append(need(rv.spec(probe, var))[0])
            print(f"      tuned, {m} pole(s)  : {head if line or note else ''} | probe W95 at positions 2..: {line}{note}")
        sys.stdout.flush()
    print(f"   ({time.time()-t0:.0f} s)", file=sys.stderr, flush=True)
print(f"time {time.time()-t0:.0f} s")
