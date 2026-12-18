"""R2c (reviewer).  Hidden-state / long-memory feed, and the theorist's own kind of recursive
writer (poles AND read-out fitted to the loop), recomputed independently.

A feed with several time scales (a stand-in for hidden state / long memory): four AR(1)
         components, a = 0.5, 0.9, 0.98, 0.995, equal variances.  The theorist's proof that two
         recursive numbers are full information at position 1 uses a feed with ONE mode.  Tested:
         the share of the available (full-information) forecast variance that self-consistent
         TUNED writers with m = 1, 2, 3 free real poles capture at position 1, under the one-mode
         feed (must be 1.000 for m = 2 where c0 g (1 + a) < 1) and under the four-mode feed; and
         what a probe reader then needs below them.
         The same at the competitive activity g = 1/theta with the one-mode feed, where the
         theorist's own condition c0 g (1 + a) < 1 fails in most sets and where recursive writers
         were not examined at all.  (m = 3 at position 1 only.)
         Would CONTRADICT the theorist: under the one-mode feed at g = 1, m = 2 not reaching 1.000.
         Would show a MISSING CONDITION: under the four-mode feed m = 2 falling short.
"""
import sys, time
import numpy as np
import rv
t0 = time.time()
KS = list(range(1, 25))
SETS3 = [(0.5, 0.3, 0.9), (0.0, 0.3, 0.9), (0.5, 0.5, 0.5)]


def need(S):
    full = rv.whole_record(S)[0]
    sh = np.array([rv.fit(S, rv.feat_window(k))[1] for k in KS]) / full
    return rv.n_at(sh, KS, 0.95) or 25, rv.n_at(sh, KS, 0.99) or 25, np.nan, sh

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
    for kind, g in (('one mode', 1.0), ('four modes', 1.0), ('one mode', 1 / rv.theta_of(e))):
        f1, var1, fresh1 = feeds(kind, a)
        # full information at position 1: what is available about the next stock
        print(f"   a={a} e={e} r0={r0}, feed with {kind}, activity g = {g:.2f} (c0 g (1 + a) = {c0*g*(1+a):.2f} for the one-mode feed):")
        # passive chain and full-information chain: reader's need under this feed
        for nm, crowd in (('passive', None), ('full information', ('full',)), ('window 2', ('feats', rv.feat_window(2)))):
            ch = rv.chain(a, e, r0, crowd, 6, g=g, f1=f1, var1=var1, fresh1=fresh1)
            ns = [need(rv.spec(x['probe'], x['var']))[0] for x in ch[1:]] if len(ch) == 6 and all(x['ok'] and x['stable'] for x in ch[:5]) else 'no stable state'
            print(f"      {nm:18s}: probe W95 at positions 2..6: {ns}")
        for m in (1, 2, 3):
            head = ''
            f = f1; var = var1.copy(); line = []; note = ''
            for j in range(1, 6 if m < 3 else 2):
                tc = rv.tuned_crowd(f, var, e, r0, g, m)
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
