"""R2 (reviewer).  The claim that decides the headline: "for memory as such it is at most a single
step", from exploiters whose recursive memory is the OPTIMAL filter for the loop they are in
(coefficients fitted to the running chain; theory assumption 15).  Here the memory is a state
variable with its own FIXED relaxation time: a consumer keeps m exponential averages of its own
stock, y_i,t = rho_i y_i,t-1 + (1 - rho_i) u_t, with time constants taken from one fixed,
log-spaced bank tau = 1, 2, 4, ..., 128 steps (tau = 1 is the last value itself) that is the same
at every position and for writers and readers alike.  Only the read-out weights are fitted
(self-consistently for the crowd, by regression for a reader), exactly as window weights are.

Linear model, exact.  g = 1, kappa = 0.5, sigma = 0.1, conversion noise 2 per cent.  Probe reader
(own position constant-fraction) at positions 2..8 below a chain in which every position holds
the same kind of writer.

Measures of the reader's need, each as a share of what the WHOLE own record forecasts (exact, by
spectral factorisation):
  W95   least window (1..24) reaching 0.95  (the theorist's n95)
  B95   least number of filters from the fixed bank (best subset of that size) reaching 0.95;
        '>5' if five do not
  same  share captured by a reader holding exactly the writers' filters
  +1    share captured by the writers' filters plus the best one further filter from the bank
  bank  share captured by all eight filters (the ceiling of this kind of memory)

What would CONTRADICT "at most a single step for memory as such": below writers with fixed-
timescale memory the reader's need (W95 and B95) exceeding what full-information and passive
chains leave, and RISING with the writers' number of filters or with position.
What would SUPPORT the theorist: B95 and W95 no larger than below full information, and not
rising with m.
"""
import sys, time, json, itertools
import numpy as np
import rv
t0 = time.time()
TAUS = [1, 2, 4, 8, 16, 32, 64, 128]
SETS = [(0.5, 0.3, 0.9), (0.0, 0.3, 0.9), (0.9, 0.3, 0.9), (0.5, 0.7, 0.9), (0.5, 0.1, 0.95), (0.5, 0.5, 0.5)]
BANK = rv.feat_exp(TAUS)
WR = [('passive', None), ('full information', ('full',)),
      ('window 1', ('feats', rv.feat_window(1))), ('window 2', ('feats', rv.feat_window(2))), ('window 4', ('feats', rv.feat_window(4)))]
SUBS = {'bank {1}': (0,), 'bank {1,2}': (0, 1), 'bank {1,2,4}': (0, 1, 2), 'bank {1,2,4,8}': (0, 1, 2, 3),
        'bank {2}': (1,), 'bank {4}': (2,), 'bank {8}': (3,), 'bank {16}': (4,),
        'bank {2,8}': (1, 3), 'bank {4,32}': (2, 5), 'bank {2,8,32}': (1, 3, 5), 'bank {2,4,8,16}': (1, 2, 3, 4)}
for nm, idx in SUBS.items():
    WR.append((nm, ('feats', [BANK[i] for i in idx])))
KS = list(range(1, 25))


def tuned_one_pole(S):
    """Best single exponential average with a FREE time constant (the theorist's 'one recursive number')."""
    from scipy.optimize import minimize_scalar
    fv = lambda al: -rv.fit(S, [1 / (1 - al * rv.G.Z)])[1]
    best = min((minimize_scalar(fv, bounds=(lo, hi), method='bounded') for lo, hi in ((-0.98, 0.0), (0.0, 0.98))), key=lambda r: r.fun)
    return best.x, -best.fun


def measure(S, idx):
    full = rv.whole_record(S)[0]
    sh = np.array([rv.fit(S, rv.feat_window(k))[1] for k in KS]) / full
    w95 = rv.n_at(sh, KS, 0.95)
    bs = [rv.best_subset(S, BANK, m)[0] / full for m in range(1, 6)]
    b95 = rv.n_at(bs, range(1, 6), 0.95)
    allb = rv.fit(S, BANK)[1] / full
    same = plus = np.nan
    if idx is not None:
        same = rv.fit(S, [BANK[i] for i in idx])[1] / full
        plus = max(rv.fit(S, [BANK[i] for i in idx] + [BANK[q]])[1] for q in range(len(BANK)) if q not in idx) / full
    return dict(w95=w95 if w95 else 25, b95=b95 if b95 else 6, bs=bs, bank=allb, same=same, plus=plus, r2=full / S.mean(), s1=sh[0])


res = {}
for (a, e, r0) in SETS:
    for nm, crowd in WR:
        ch = rv.chain(a, e, r0, crowd, 8)
        rows = []
        for j, r in enumerate(ch):
            if j == 0: continue
            if not all(x['ok'] and x['stable'] for x in ch[:j]): break
            rows.append(measure(rv.spec(r['probe'], r['var']), SUBS.get(nm)))
        eig = [float(np.max(np.abs(x['eig']))) for x in ch if x.get('eig') is not None and len(x['eig'])]
        res[(a, e, r0, nm)] = dict(rows=rows, w=[x['w'].tolist() for x in ch if x['w'] is not None], rho=eig)
    print(f"   done {a} {e} {r0} ({time.time()-t0:.0f} s)", file=sys.stderr, flush=True)

f = lambda v: 'x' if v is None else (f"{v:d}" if isinstance(v, (int, np.integer)) else f"{v:.2f}")
print("== reference set a=0.5 e=0.3 r0=0.9, g=1: probe reader at positions 2..8")
print("   writer above              | W95 by position        | B95 by position      | same-memory share at 4, 8 | +1 filter at 4, 8 | whole bank at 4, 8 | share of variance the own record forecasts at 8")
for nm, _ in WR:
    R = res[(0.5, 0.3, 0.9, nm)]['rows']
    if not R: print(f"   {nm:26s}| no stable self-consistent state"); continue
    g_ = lambda key: " ".join(f"{('>24' if r[key] == 25 else '>5' if (key == 'b95' and r[key] == 6) else r[key])!s:>3}" for r in R)
    q = lambda key, j: f"{R[j-2][key]:.3f}" if len(R) > j - 2 else '  x  '
    print(f"   {nm:26s}| {g_('w95')} | {g_('b95')} | {q('same',4)} {q('same',8)} | {q('plus',4)} {q('plus',8)} | {q('bank',4)} {q('bank',8)} | {q('r2',8)}")

print("\n== all six base sets: median (range) over sets, probe at positions 4, 6, 8")
print("   writer above              | W95 at 4 | at 6 | at 8 || B95 at 4 | at 6 | at 8 || valid sets")
def med(nm, key, j):
    v = [res[(a, e, r0, nm)]['rows'][j - 2][key] for (a, e, r0) in SETS if len(res[(a, e, r0, nm)]['rows']) > j - 2]
    return (f"{np.median(v):4.1f} ({min(v)}-{max(v)})" if v else "   -   "), len(v)
for nm, _ in WR:
    cells = [med(nm, k, j) for k in ('w95', 'b95') for j in (4, 6, 8)]
    print(f"   {nm:26s}| " + " | ".join(c[0] for c in cells[:3]) + " || " + " | ".join(c[0] for c in cells[3:]) + f" || {cells[2][1]}")
print("   (W95 = 25 means more than 24 symbols; B95 = 6 means five fixed filters do not reach 0.95)")

print("\n== best-subset shares by number of fixed filters, reference set, probe at position 6")
for nm, _ in WR:
    R = res[(0.5, 0.3, 0.9, nm)]['rows']
    if len(R) < 5: continue
    print(f"   {nm:26s}| " + " ".join(f"{x:.3f}" for x in R[4]['bs']) + f" | whole bank {R[4]['bank']:.3f} | one symbol {R[4]['s1']:.3f}")

print("\n== does batch adjustment of the read-out weights converge?  largest |eigenvalue| of the plain-adjustment map over positions 1..7, by set")
for nm in SUBS:
    print(f"   {nm:18s}: " + " ".join((f"{max(res[(a, e, r0, nm)]['rho']):.2f}" if res[(a, e, r0, nm)]['rho'] else ' x  ') for (a, e, r0) in SETS))

# ---- the theorist's kind of recursive writer, for comparison: one exponential average whose time
# constant is TUNED to the loop (free pole), found by damped iteration on the pole.
print("\n== tuned one-pole writers (the pole itself fitted to the running loop at every position), probe reader")
for (a, e, r0) in SETS:
    c0 = r0 * (1 - e); gamma = 0.5 * e / (1 - c0)
    f = rv.feed_ar1(a); var = np.zeros(rv.NS); var[0] = 0.01; line = []; okall = True
    for j in range(1, 9):
        probe, _, _ = rv.stage(f, e, r0, 0.0)
        if j > 1:
            m = measure(rv.spec(probe, var), None); line.append((m['w95'], m['b95']))
        al = 0.0; conv = False
        for it in range(200):
            feats = [1 / (1 - al * rv.G.Z)]
            sc = rv.self_consistent(f, var, e, r0, 1.0, feats)
            if not sc['ok']: break
            u, h, ok = rv.stage(f, e, r0, rv.crowd_kernel(1.0, sc['w'], feats))
            aln, _ = tuned_one_pole(rv.spec(u, var))
            if abs(aln - al) < 1e-4: conv = True; break
            al = al + 0.3 * (aln - al)
        if not conv: okall = False; break
        f = rv.convert(h, 0.5, j); var[j] = (0.02 * gamma ** j) ** 2
    print(f"   a={a} e={e} r0={r0}: (W95, B95) at positions 2..: " + " ".join(f"({x},{y})" for x, y in line) + ("" if okall else "   [pole iteration did not converge at the next position]"))
json.dump({"|".join(map(str, k)): dict(rows=v['rows'], rho=v['rho']) for k, v in res.items()}, open('out_R2_fixed_timescales.json', 'w'), default=float)
print(f"time {time.time()-t0:.0f} s")
