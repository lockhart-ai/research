"""check_02 (questions 2, 3 window part, 4, linear model).  A reader at a fixed position J whose
own position is constant-fraction; every position above it occupied by exploiters holding k
symbols of their own stock (self-consistent weights), k = 0 (passive chain, control C0), 1..8.
Beside each case: C1 (consumers with the same uptake slope who respond to the stock they meet and
forecast nothing), C2 (full-information exploiters), C3 (lagged responders with a coefficient set
by hand, and a numerical-response pool: no forecast, but a delay).

Per case, for the reader's stock: share of the whole own record's forecast variance captured by
k' = 1..12 symbols; n95 and n99 (least k' reaching 95 and 99 per cent; 13 means "more than 12");
"extra" = forecast variance that symbols beyond the exploiters' own k add, as a fraction of the
whole own record's and in relative-variance units (per squared mean stock, sigma = 0.1).

What would contradict the lead as a SEQUENCE (pre-registration, outcomes 1 and 3):
  - n95 or n99 not rising with k (a plateau or hump), or "extra" shrinking geometrically in k;
  - C1 or C3 leaving the same demand (one-symbol share as low, n95 as high) as the exploiters.
What would contradict my expectation E2 (a hump): n95 rising monotonically with k up to 8.
What would contradict E4: lagged responders with a hand-set coefficient leaving a one-symbol
share inside the passive range (at least 0.86).
Self-consistency (constraint 2) is reported for every stage solved: number of fixed points found,
whether plain adjustment converges (spectral radius below 1), largest pole.
"""
import os, sys, json, time
os.environ.setdefault('I007_LOGN', '13')
import numpy as np
from lm import *
np.set_printoptions(linewidth=170, precision=3, suppress=True)
kap = 0.5
A_ = (0.0, 0.5, 0.9); E_ = (0.1, 0.3, 0.5, 0.7); R_ = (0.5, 0.9, 0.99)
KS = list(range(0, 9)); JS = (2, 3, 4, 6, 8); KR = list(range(1, 13))
REF = (0.5, 0.3, 0.9)
t0 = time.time()

def reader_stats(u, var, J, e, r0, k):
    c0 = r0 * (1 - e); Ubar = (kap * e / (1 - c0)) ** (J - 1) / (1 - c0)
    gam = acov(u, var, 420)
    fv = np.array([win_fit(gam, kq)[1] for kq in KR]); full = win_fit(gam, 200)[1]
    sh = fv / full
    n95 = next((kq for kq, s in zip(KR, sh) if s >= 0.95), 13); n99 = next((kq for kq, s in zip(KR, sh) if s >= 0.99), 13)
    fk = win_fit(gam, k)[1] if k > 0 else 0.0
    return dict(sh=sh.tolist(), n95=n95, n99=n99, full_rel=full / Ubar ** 2, cv2=gam[0] / Ubar ** 2,
                extra_frac=(full - fk) / full, extra_rel=(full - fk) / Ubar ** 2, r2=full / gam[0])

def chain(kind, a, e, r0, g, k, nu, Jmax=8, extra=None, nrand=0):
    """Returns {J: stats of a passive reader's stock at position J}, and per-stage info."""
    f = feed_ar1(a); var = {'eps': 0.01}; out = {}; info = []
    c0 = r0 * (1 - e); gamma = kap * e / (1 - c0)
    fk_prev, fresh_prev = None, None
    for j in range(1, Jmax + 1):
        if j in JS:
            u, _ = stage_window(f, e, r0, 0.0, [])
            out[j] = reader_stats(u, var, j, e, r0, k)
        if j == Jmax:
            break
        if kind == 'win':
            sols = self_consistent(f, var, e, r0, g, k, nrand=nrand)
            if not sols:
                info.append(None); break
            sol = sols[0]
            u, h = stage_window(f, e, r0, g, sol['b'])
            gam = acov(u, var, k + 2); R2 = win_fit(gam, k)[1] / gam[0] if k else 0.0
            info.append(dict(b=sol['b'].tolist(), pole=sol['pole'], rho=sol['rho'], plain=sol['plain'], nfp=len(sols), R2=R2))
        elif kind == 'slope':                      # extra = list of R2 by stage from the exploiters' chain
            s = e + (1 - e) * g * extra[j - 1]
            u, h = stage_slope(f, e, r0, s); info.append(dict(s=s))
        elif kind == 'full':
            if j == 1:
                fkn = mul(a * Z, f); fresh = {'eps': np.ones(N, complex)}
            else:
                fkn, fresh = fk_prev, fresh_prev
            u, h, p = stage_full(fkn, fresh, e, r0, g); info.append({})
        elif kind == 'lag':                        # extra = beta: effort responds to last step's stock, no forecast
            if c0 * extra >= 1 - 1e-9:
                info.append(None); break
            u, h = stage_kernel(f, e, r0, extra * Z); info.append({})
        elif kind == 'pool':                       # extra = delta: effort proportional to a pool integrating uptake
            K = extra * e * Z / (1 - (1 - extra * e) * Z)
            u, h = stage_kernel(f, e, r0, K); info.append({})
        nm = f'eta{j+1}' if nu > 0 else None
        fkn_, fresh_ = convert(h, kap, nm)
        if nu > 0:
            var[nm] = (nu * gamma ** j) ** 2
        fk_prev, fresh_prev = fkn_, fresh_
        f = add(fkn_, fresh_)
    return out, info

res = []
def record(tag, a, e, r0, g, k, nu, out, info, extra=None):
    for J, st in out.items():
        res.append(dict(tag=tag, a=a, e=e, r0=r0, g=g, k=k, nu=nu, J=J, extra=extra, **st))

sc_rows = []
for a in A_:
    for e in E_:
        for r0 in R_:
            ref = (a, e, r0) == REF
            for gi, g in enumerate((1.0, 1 / theta_of(e))):
                for nu in ((0.0, 0.02) if gi == 0 else (0.0,)):
                    for k in KS:
                        out, info = chain('win', a, e, r0, g, k, nu, nrand=2 if ref else 0)
                        record('win', a, e, r0, g, k, nu, out, info)
                        for j, inf in enumerate(info):
                            sc_rows.append((a, e, r0, g, k, nu, j + 1, None if inf is None else (inf['nfp'], inf['rho'], inf['plain'], inf['pole'])))
                        if k in (1, 2, 4) and nu == 0.0 and all(i is not None for i in info):
                            o1, _ = chain('slope', a, e, r0, g, k, nu, extra=[i['R2'] for i in info])
                            record('C1', a, e, r0, g, k, nu, o1, None)
                    if nu == 0.0:
                        o2, _ = chain('full', a, e, r0, g, 0, nu); record('C2', a, e, r0, g, -1, nu, o2, None)
                        o3, _ = chain('slope', a, e, r0, g, 0, nu, extra=[1.0 / g] * 8); record('C1x', a, e, r0, g, -1, nu, o3, None)   # slope 1: fixed residual
            for beta in (0.25, 0.5, 0.75, 1.0, 1.5):
                o, inf = chain('lag', a, e, r0, 0.0, 1, 0.0, extra=beta)
                if all(i is not None for i in inf): record('C3lag', a, e, r0, 0.0, 1, 0.0, o, None, extra=beta)
            for delta in (0.2, 0.5, 1.0):
                o, inf = chain('pool', a, e, r0, 0.0, 0, 0.0, extra=delta); record('C3pool', a, e, r0, 0.0, 0, 0.0, o, None, extra=delta)
            print(f"   done a={a} e={e} r0={r0}  ({time.time()-t0:.0f} s)", file=sys.stderr, flush=True)
json.dump(dict(res=res, sc=sc_rows), open('out_02_fixed_reader_linear.json', 'w'))

# ------------------------------------------------------------------ report
def sel(**kw):
    return [r for r in res if all((abs(r[q] - v) < 1e-9 if isinstance(v, float) else r[q] == v) for q, v in kw.items())]
def q3(x):
    x = np.array(x, float); return f"{np.min(x):.2f}/{np.median(x):.2f}/{np.max(x):.2f}"

print("== self-consistency of the exploiters' weights, all stages solved (constraint 2)")
ok = [r for r in sc_rows if r[7] is not None]; bad = [r for r in sc_rows if r[7] is None]
print(f"   stages solved: {len(ok)}; stages with no stable self-consistent state found: {len(bad)}")
print(f"   more than one fixed point found: {sum(1 for r in ok if r[7][0] > 1)}   (two starts everywhere, four at the reference set)")
for g_lab, gsel in (("sole-owner activity g = 1", lambda g: abs(g - 1) < 1e-9), ("competitive activity g = 1/theta", lambda g: g > 1.5)):
    sub = [r for r in ok if gsel(r[3])]; subbad = [r for r in bad if gsel(r[3])]
    print(f"   {g_lab}: {len(sub)} stages solved, {len(subbad)} chains stopped for want of a stable state; plain adjustment converges (radius < 1) in {np.mean([r[7][1] < 1 for r in sub]):.3f} of stages;"
          f" radius min/median/max {q3([r[7][1] for r in sub])}; largest pole modulus min/median/max {q3([r[7][3] for r in sub])}")
    for k in KS[1:]:
        s2 = [r for r in sub if r[4] == k]; b2 = [r for r in subbad if r[4] == k]
        if s2: print(f"      k={k}: plain adjustment converges in {np.mean([r[7][1] < 1 for r in s2]):.2f} of {len(s2)} stages; chains stopped {len(b2)}")
if bad:
    print("   chains stopped (a, e, r0, g, k, nu, stage): " + "; ".join(f"({r[0]},{r[1]},{r[2]},{r[3]:.2f},{r[4]},{r[5]},{r[6]})" for r in bad[:40]) + (" ..." if len(bad) > 40 else ""))

for nu in (0.0, 0.02):
    print(f"\n== reference set a=0.5 e=0.3 r0=0.9, g=1, nu={nu}: reader at J; rows = exploiters' memory k; share captured by k'=1,2,3,4,6,8,12 symbols | n95 n99 | extra beyond k (fraction; relative x1e4) | cv2 x1e4 | whole record forecasts")
    for J in JS:
        print(f"   J={J}")
        for k in KS:
            r = sel(tag='win', a=0.5, e=0.3, r0=0.9, g=1.0, k=k, nu=nu, J=J)
            if not r: print(f"     k={k}: no stable state above"); continue
            r = r[0]; sh = r['sh']
            print(f"     k={k}: " + " ".join(f"{sh[i-1]:.3f}" for i in (1, 2, 3, 4, 6, 8, 12)) + f" | {r['n95']:2d} {r['n99']:2d} | {r['extra_frac']:.3f} {r['extra_rel']*1e4:9.2f} | {r['cv2']*1e4:9.1f} | {r['r2']:.3f}")
        if nu == 0.0:
            for tag, lab in (('C2', 'C2 full information'), ('C1x', 'C1x fixed residual (slope 1)')):
                r = sel(tag=tag, a=0.5, e=0.3, r0=0.9, g=1.0, J=J)[0]; sh = r['sh']
                print(f"     {lab}: " + " ".join(f"{sh[i-1]:.3f}" for i in (1, 2, 3, 4, 6, 8, 12)) + f" | {r['n95']:2d} {r['n99']:2d} |  -  | {r['cv2']*1e4:9.1f} | {r['r2']:.3f}")
            for k in (1, 2, 4):
                r = sel(tag='C1', a=0.5, e=0.3, r0=0.9, g=1.0, k=k, J=J)
                if r: sh = r[0]['sh']; print(f"     C1 slope-matched to k={k}: " + " ".join(f"{sh[i-1]:.3f}" for i in (1, 2, 3, 4, 6, 8, 12)) + f" | {r[0]['n95']:2d} {r[0]['n99']:2d} |  -  | {r[0]['cv2']*1e4:9.1f} | {r[0]['r2']:.3f}")
            for r in sel(tag='C3lag', a=0.5, e=0.3, r0=0.9, J=J):
                sh = r['sh']; print(f"     C3 lagged responder, coefficient {r['extra']}: " + " ".join(f"{sh[i-1]:.3f}" for i in (1, 2, 3, 4, 6, 8, 12)) + f" | {r['n95']:2d} {r['n99']:2d} |  -  | {r['cv2']*1e4:9.1f} | {r['r2']:.3f}")
            for r in sel(tag='C3pool', a=0.5, e=0.3, r0=0.9, J=J):
                sh = r['sh']; print(f"     C3 numerical-response pool, turnover {r['extra']}: " + " ".join(f"{sh[i-1]:.3f}" for i in (1, 2, 3, 4, 6, 8, 12)) + f" | {r['n95']:2d} {r['n99']:2d} |  -  | {r['cv2']*1e4:9.1f} | {r['r2']:.3f}")

for g_lab, gsel in (("g = 1", lambda g: abs(g - 1) < 1e-9), ("g = 1/theta", lambda g: g > 1.5)):
    for nu in ((0.0, 0.02) if g_lab == "g = 1" else (0.0,)):
        print(f"\n== all 36 base sets, {g_lab}, nu={nu}: by exploiters' memory k and reader position J: number of sets with a stable state | n95 min/median/max | n99 min/median/max | one-symbol share min/median/max | share at k'=k | share at k'=k+1 | extra fraction beyond k min/median/max")
        for J in (2, 4, 8):
            for k in KS:
                rr = [r for r in res if r['tag'] == 'win' and gsel(r['g']) and r['k'] == k and r['nu'] == nu and r['J'] == J]
                if not rr: print(f"   J={J} k={k}: none"); continue
                print(f"   J={J} k={k}: {len(rr):2d} | {q3([r['n95'] for r in rr])} | {q3([r['n99'] for r in rr])} | {q3([r['sh'][0] for r in rr])} | "
                      + (q3([r['sh'][k-1] for r in rr]) if k else "   -   ") + " | " + q3([r['sh'][k] for r in rr]) + " | " + q3([r['extra_frac'] for r in rr]))

print("\n== the sequence test (outcome 1): over base sets with a stable state for every k = 1..8, at g = 1, nu = 0")
for J in JS:
    cnt = dict(n=0, mono95=0, mono99=0, above95=0, above99=0, peak95=[], peak99=[], geo=0)
    for a in A_:
        for e in E_:
            for r0 in R_:
                rr = {r['k']: r for r in res if r['tag'] == 'win' and abs(r['g'] - 1) < 1e-9 and r['nu'] == 0.0 and r['J'] == J and r['a'] == a and r['e'] == e and r['r0'] == r0}
                if len(rr) < 9: continue
                cnt['n'] += 1
                n95 = [rr[k]['n95'] for k in KS]; n99 = [rr[k]['n99'] for k in KS]
                cnt['mono95'] += all(n95[i + 1] >= n95[i] for i in range(1, 8)) and n95[8] > n95[1]
                cnt['mono99'] += all(n99[i + 1] >= n99[i] for i in range(1, 8)) and n99[8] > n99[1]
                cnt['above95'] += all(n95[k] > k for k in range(1, 9)); cnt['above99'] += all(n99[k] > k for k in range(1, 9))
                cnt['peak95'].append(int(np.argmax(n95))); cnt['peak99'].append(int(np.argmax(n99)))
                ex = [rr[k]['extra_rel'] for k in range(1, 9)]
                cnt['geo'] += ex[7] < 0.1 * max(ex)
    if cnt['n']:
        print(f"   J={J}: {cnt['n']} sets | n95 rises monotonically with k (and n95(8) > n95(1)): {cnt['mono95']} | n99 likewise: {cnt['mono99']} | n95 > k for every k=1..8: {cnt['above95']} | n99 > k for every k: {cnt['above99']}"
              f" | k at which n95 peaks, min/median/max {q3(cnt['peak95'])} | n99 peaks {q3(cnt['peak99'])} | value of symbols beyond k at k=8 below a tenth of its greatest: {cnt['geo']}")

print("\n== controls over all 36 base sets (nu = 0), reader at J = 4 and 8: one-symbol share min/median/max | n95 min/median/max | n99 | share in 4 symbols min/median/max")
for J in (4, 8):
    print(f"   J={J}")
    for lab, f_ in (("C0 passive chain", lambda r: r['tag'] == 'win' and r['k'] == 0 and r['nu'] == 0.0 and abs(r['g'] - 1) < 1e-9),
                    ("exploiters k=1, g=1", lambda r: r['tag'] == 'win' and r['k'] == 1 and r['nu'] == 0.0 and abs(r['g'] - 1) < 1e-9),
                    ("exploiters k=2, g=1", lambda r: r['tag'] == 'win' and r['k'] == 2 and r['nu'] == 0.0 and abs(r['g'] - 1) < 1e-9),
                    ("exploiters k=4, g=1", lambda r: r['tag'] == 'win' and r['k'] == 4 and r['nu'] == 0.0 and abs(r['g'] - 1) < 1e-9),
                    ("exploiters k=8, g=1", lambda r: r['tag'] == 'win' and r['k'] == 8 and r['nu'] == 0.0 and abs(r['g'] - 1) < 1e-9),
                    ("C1 slope-matched to k=1, g=1", lambda r: r['tag'] == 'C1' and r['k'] == 1 and abs(r['g'] - 1) < 1e-9),
                    ("C1 slope-matched to k=2, g=1", lambda r: r['tag'] == 'C1' and r['k'] == 2 and abs(r['g'] - 1) < 1e-9),
                    ("C1x fixed residual", lambda r: r['tag'] == 'C1x' and abs(r['g'] - 1) < 1e-9),
                    ("C2 full information, g=1", lambda r: r['tag'] == 'C2' and abs(r['g'] - 1) < 1e-9),
                    ("C2 full information, g=1/theta", lambda r: r['tag'] == 'C2' and r['g'] > 1.5),
                    ("C3 lagged responder 0.25", lambda r: r['tag'] == 'C3lag' and r['extra'] == 0.25),
                    ("C3 lagged responder 0.5", lambda r: r['tag'] == 'C3lag' and r['extra'] == 0.5),
                    ("C3 lagged responder 0.75", lambda r: r['tag'] == 'C3lag' and r['extra'] == 0.75),
                    ("C3 lagged responder 1.0", lambda r: r['tag'] == 'C3lag' and r['extra'] == 1.0),
                    ("C3 lagged responder 1.5", lambda r: r['tag'] == 'C3lag' and r['extra'] == 1.5),
                    ("C3 pool, turnover 0.2", lambda r: r['tag'] == 'C3pool' and r['extra'] == 0.2),
                    ("C3 pool, turnover 0.5", lambda r: r['tag'] == 'C3pool' and r['extra'] == 0.5),
                    ("C3 pool, turnover 1.0", lambda r: r['tag'] == 'C3pool' and r['extra'] == 1.0)):
        rr = [r for r in res if r['J'] == J and f_(r)]
        if rr: print(f"     {lab:34s} ({len(rr):2d} sets): {q3([r['sh'][0] for r in rr])} | {q3([r['n95'] for r in rr])} | {q3([r['n99'] for r in rr])} | {q3([r['sh'][3] for r in rr])}")
print(f"\n   time {time.time()-t0:.0f} s")
