"""R6 (reviewer).  Own mass-conserving nonlinear simulation (rv.sim_crowd: stocks and efforts
non-negative, mass-action uptake, nothing linearised; written afresh).  One seed of my own
(20261220), 150,000 steps of adjustment then 200,000 steps measured, unless stated.

The crowd's weights are NOT taken from the linear model and are not found by restarting the chain:
each crowd adjusts continually while the chain runs (every 5,000 steps its weights move a fraction
`damp` of the way to the regression fitted on that block, and its reference mean likewise), then
is frozen for the measurement.  damp = 0.2 is slow continual adjustment; damp = 1 is batch
replacement (the theorist's "plain adjustment").

Readers, at every position: PROBE (own position constant-fraction, fed by the same incoming
by-product) and INSIDE (a lone reader among the crowd), windows of 1..12 symbols, fitted on the
first half of the measured run and valued on the second by matched removal.  n95 = least window
giving 95 per cent of the twelve-symbol reader's value v.  Exact information (no Gaussian
equivalent): available = h(next probe stock) - h(conversion noise) by histogram; held = mutual
information of the reader's forecast and the next stock by two-dimensional histogram (estimators
tested on Gaussians at the head of the output).

Parts (argument: main | large | hidden | pool):
 main   sigma 0.1, 8 positions.  A: passive, full information, windows 1..4 at three base sets
        (claim: reader needs k + 1 to k + 2).  B: writers with fixed-timescale exponential
        averages, with and without read-out noise common to the crowd.  C: lagged responders and
        a hand-set moving-average response.  D: adjustment never frozen, slow and batch (what do
        the cases where batch adjustment diverges do?).  F: competitive activity g = 1/theta with
        windows 1, 2, 5, 6 (no stable linear state for k >= 5).  H: the I005 reviewer's ratio.
 large  sigma 0.3, 10 positions, windows 0, 1, 2, 4: what bounds the growth.
 hidden a feed driven by a hidden two-state variable (telegraph signal plus noise), 6 positions.
 pool   as main, part A at the reference set, but the by-product passes through a well-mixed pool
        that releases half of its content per step instead of arriving exactly one step later.
What would CONTRADICT the report: probe n95 below window-k writers not exceeding the passive
chain's; n95 below fixed-timescale writers rising with the number of filters as it does with k;
unbounded growth at large amplitude.
"""
import sys, time, json
import numpy as np
from scipy.signal import lfilter
import rv
part = sys.argv[1] if len(sys.argv) > 1 else 'main'
t0 = time.time()
kap, NU = 0.5, 0.02
TA, TM = 150_000, 200_000
T = TA + TM
REF = (0.5, 0.3, 0.9)
TAUS8 = [1, 2, 4, 8, 16, 32, 64, 128]

def C_(base, kind, g=1.0, damp=0.2, until=TA, cn=0.0, lab=None):
    return dict(base=base, kind=kind, g=g, damp=damp, until=until, cn=cn, lab=lab)

if part == 'main':
    SIG, J, feedkind = 0.1, 8, 'ar1'
    gc = 1 / rv.theta_of(0.3)
    cfgs = [C_(REF, 'passive', g=0.0, damp=0.0, lab='A passive'), C_(REF, 'full', lab='A full information')]
    cfgs += [C_(REF, ('win', k), lab=f'A window {k}') for k in (1, 2, 3, 4)]
    for b in ((0.0, 0.3, 0.9), (0.5, 0.5, 0.5)):
        cfgs += [C_(b, 'passive', g=0.0, damp=0.0, lab=f'A passive {b}')] + [C_(b, ('win', k), lab=f'A window {k} {b}') for k in (1, 2, 4)]
    for taus in ([1, 2], [1, 2, 4, 8], [2], [8], [2, 8], [2, 8, 32], [2, 4, 8, 16]):
        cfgs.append(C_(REF, ('bank', taus), lab='B bank {' + ','.join(map(str, taus)) + '}'))
    cfgs += [C_(REF, ('bank', [1, 2, 4, 8]), cn=0.3, lab='B bank {1,2,4,8}, common read-out noise 0.3'), C_(REF, ('bank', [2, 8]), cn=0.3, lab='B bank {2,8}, common read-out noise 0.3')]
    cfgs += [C_(REF, ('lag', 1, 0.67), damp=0.0, lab='C lagged responder, lag 1, gain 0.67'), C_(REF, ('lag', 1, 1.0), damp=0.0, lab='C lagged responder, lag 1, gain 1.0'),
             C_(REF, ('lag', 3, 0.5), damp=0.0, lab='C lagged responder, lag 3, gain 0.5'), C_(REF, ('hand', [0.25] * 4), damp=0.0, lab='C moving-average responder, 4 lags, gain 1.0')]
    cfgs += [C_(REF, ('win', 2), damp=0.2, until=T, lab='D window 2, slow adjustment never frozen'), C_(REF, ('win', 2), damp=1.0, until=T, lab='D window 2, batch replacement never frozen'),
             C_(REF, ('win', 4), damp=1.0, until=T, lab='D window 4, batch replacement never frozen')]
    cfgs += [C_(REF, ('win', k), g=gc, lab=f'F window {k}, g = 1/theta') for k in (1, 2, 5, 6)]
elif part == 'large':
    SIG, J, feedkind = 0.3, 10, 'ar1'
    cfgs = [C_(REF, 'passive', g=0.0, damp=0.0, lab='passive')] + [C_(REF, ('win', k), lab=f'window {k}') for k in (1, 2, 4)] + [C_(REF, 'full', lab='full information')]
elif part == 'pool':
    # the by-product passes through a well-mixed pool that releases half its content per step
    SIG, J, feedkind = 0.1, 8, 'ar1'
    cfgs = [C_(REF, 'passive', g=0.0, damp=0.0, lab='passive')] + [C_(REF, ('win', k), lab=f'window {k}') for k in (1, 2, 4)]
else:
    SIG, J, feedkind = 0.05, 6, 'telegraph'
    cfgs = [C_(REF, 'passive', g=0.0, damp=0.0, lab='passive'), C_(REF, 'full', lab='full information (knows the hidden state)')] + [C_(REF, ('win', k), lab=f'window {k}') for k in (1, 2, 4)] \
         + [C_(REF, ('bank', [2, 8]), lab='bank {2,8}'), C_(REF, ('bank', [1, 2, 4, 8]), lab='bank {1,2,4,8}')]

C = len(cfgs)
a = np.array([c['base'][0] for c in cfgs]); e = np.array([c['base'][1] for c in cfgs]); r0 = np.array([c['base'][2] for c in cfgs])
c0 = r0 * (1 - e); gam = kap * e / (1 - c0); g = np.array([c['g'] for c in cfgs]); Ebar = -np.log(1 - e)
damp = np.array([c['damp'] for c in cfgs]); until = np.array([c['until'] for c in cfgs]); cn = np.array([c['cn'] for c in cfgs])
KMAX, MMAX = 6, 4
b0 = np.full((KMAX, C), np.nan); rho = np.full((MMAX, C), np.nan); w0 = np.full((MMAX, C), np.nan); isfull = np.zeros(C, bool)
for i, c in enumerate(cfgs):
    kd = c['kind']
    if kd == 'full': isfull[i] = True
    elif kd == 'passive': pass
    elif kd[0] == 'win': b0[:kd[1], i] = 0.0
    elif kd[0] == 'lag': b0[:kd[1], i] = 0.0; b0[kd[1] - 1, i] = kd[2]
    elif kd[0] == 'hand': b0[:len(kd[1]), i] = kd[1]
    elif kd[0] == 'bank':
        m = len(kd[1]); rho[:m, i] = [1 - 1 / t for t in kd[1]]; w0[:m, i] = 0.0

rng = np.random.default_rng(20261220)
print("== estimator tests: ", end='')
xx = rng.normal(size=200_000); yy = 0.8 * xx + 0.6 * rng.normal(size=200_000)
print(f"mutual information of a bivariate Gaussian with correlation 0.8: {rv.mi_hist(xx, yy):.3f} (exact {-0.5*np.log(1-0.64):.3f}); entropy of a unit Gaussian: {rv.h_hist(xx):.4f} (exact {0.5*np.log(2*np.pi*np.e):.4f})")

# external feed
eps = rng.normal(size=T); F1 = np.empty((T, C)); Fk1 = np.empty((T, C))
if feedkind == 'ar1':
    F1[0] = 1.0
    for t in range(1, T):
        F1[t] = np.maximum(0.0, 1.0 + a * (F1[t - 1] - 1.0) + SIG * eps[t])
    Fk1[0] = 1.0; Fk1[1:] = 1.0 + a * (F1[:-1] - 1.0)
    noise_sd1 = np.full(C, SIG)
else:
    # hidden two-state variable s = +-1, switching with probability 0.05 per step; feed = 1 + 0.3 s + noise
    s = np.empty(T); s[0] = 1.0; flips = rng.random(T) < 0.05
    for t in range(1, T):
        s[t] = -s[t - 1] if flips[t] else s[t - 1]
    F1[:] = np.maximum(0.0, 1.0 + 0.3 * s + SIG * eps)[:, None]
    Fk1[0] = 1.0; Fk1[1:] = (1.0 + 0.3 * 0.9 * s[:-1])[:, None]          # best guess of someone who knows the hidden state
    noise_sd1 = np.full(C, SIG)

Fin, Fknown = F1, Fk1
rows = [[] for _ in range(C)]; b_carry = b0.copy(); w_carry = w0.copy()
for j in range(1, J + 1):
    Uref = Fin[:5000].mean(0) / (1 - c0)
    fk = np.where(isfull, Fknown, np.nan)
    dj = np.where(isfull, 0.2, damp); uj = np.where(isfull, TA, until)
    U, E, H, fin, log = rv.sim_crowd(Fin, e, r0, g, Uref, b=b_carry, rho=rho, w=w_carry, cn=cn, damp=dj, block=5000, until=uj, full_known=fk, rng=rng)
    assert U.min() >= 0 and E.min() >= 0 and np.all(H <= U + 1e-12)
    for i, c in enumerate(cfgs):
        y = U[TA:, i]
        pr = lfilter([1.0], [1.0, -c0[i]], Fin[:, i])
        P = rv.window_readers(pr, np.full(T, Ebar[i]), 12, burn=TA, mi_ks=(1, 2, 4, 6, 12) if j in (1, 3, 6) else ())
        I = rv.window_readers(U[:, i], E[:, i], 12, burn=TA)
        nsd = noise_sd1[i] if j == 1 else NU * gam[i] ** (j - 1)
        avail = rv.h_hist(pr[TA:]) - 0.5 * np.log(2 * np.pi * np.e * nsd ** 2)
        rec = dict(j=j, cv2=float(y.var() / y.mean() ** 2), z0=float(np.mean(E[TA:, i] <= 0)), mean=float(y.mean()),
                   Pv=P['v'].tolist(), Pr2=P['r2'].tolist(), Pmi=P['mi'], Iv=I['v'].tolist(), IG=I['G'].tolist(), Ir2=I['r2'].tolist(), avail=float(avail),
                   b=fin['b'][:, i].tolist(), w=fin['w'][:, i].tolist(), Uref=float(fin['Uref'][i]))
        if log:
            L = np.array([np.concatenate([np.nan_to_num(l[0][:, i]), np.nan_to_num(l[1][:, i])]) for l in log])
            rec['wander'] = float(np.max(L[-10:].std(0))); rec['last'] = L[-4:, :2].round(3).tolist()
            Lr = np.array([l[2][i] for l in log]); rec['ref_wander'] = float(Lr[-10:].std() / Lr[-1])
        if c['kind'][0] == 'bank' and j in (4, 6, 8):
            rec['same'] = rv.reader_value(pr, np.full(T, Ebar[i]), 'exp', c['kind'][1], TA)['r2'] / P['r2'][-1]
            rec['bank8'] = rv.reader_value(pr, np.full(T, Ebar[i]), 'exp', TAUS8, TA)['r2'] / P['r2'][-1]
        rows[i].append(rec)
    b_carry, w_carry = fin['b'], fin['w']             # warm start for the next position
    b_carry = np.where(np.isnan(b0), np.nan, np.where((damp > 0)[None, :], b_carry, b0)); w_carry = np.where(np.isnan(w0), np.nan, w_carry)
    Fin, Fknown = rv.sim_next_feed(H, kap, NU * gam ** j, rng, pool=0.5 if part == 'pool' else 1.0)
    print(f"   position {j} done ({time.time()-t0:.0f} s)", file=sys.stderr, flush=True)
json.dump(dict(part=part, cfgs=[dict(c, kind=str(c['kind'])) for c in cfgs], rows=rows), open(f'out_R6_nonlinear_{part}.json', 'w'), default=float)

n95 = lambda v: rv.least(v, 0.95)
print(f"\n== part {part}: sigma {SIG}, {J} positions, kappa {kap}, conversion noise {NU}; {TA} steps of adjustment, {TM} measured")
print("   per chain: PROBE n95 by position | INSIDE n95 by position | cv2 of the crowd's stock at the last position | effort at zero there | largest wander of a weight over the last 10 blocks (sd), at positions 1, 4, last")
for i, c in enumerate(cfgs):
    R = rows[i]
    wd = " ".join(f"{R[q].get('wander', 0):.3f}" for q in (0, min(3, J - 1), J - 1))
    print(f"   {c['lab']:46s}: P {' '.join(f'{n95(r['Pv']):2d}' for r in R)} | I {' '.join(f'{n95(r['Iv']):2d}' for r in R)} | {R[-1]['cv2']:.4f} | {R[-1]['z0']:.3f} | {wd}")

print("\n   relative variance of the crowd's stock by position (x 1e4) and, in brackets, fraction of steps with effort at zero")
for i, c in enumerate(cfgs):
    print(f"   {c['lab']:46s}: " + " ".join(f"{r['cv2']*1e4:.0f}[{r['z0']:.2f}]" for r in rows[i]))

if part == 'main':
    print("\n== A: share of the twelve-symbol probe reader's value secured by k' symbols, position 6, and exact information (nats)")
    print("   chain | k' = 1, 2, 3, 4, 5, 6, 8 | available about the next stock | held by the forecast of a reader with 1, 2, 4, 6, 12 symbols")
    for i, c in enumerate(cfgs):
        if not c['lab'].startswith('A') or c['base'] != REF: continue
        r = rows[i][5]; v = np.array(r['Pv'])
        print(f"   {c['lab']:22s}| " + " ".join(f"{v[k-1]/v[-1]:.3f}" for k in (1, 2, 3, 4, 5, 6, 8)) + f" | {r['avail']:.2f} | " + " ".join(f"{r['Pmi'][k]:.2f}" for k in (1, 2, 4, 6, 12)))
    print("\n== A: weights the crowds arrived at by slow continual adjustment at positions 1 and 6, beside the linear model's self-consistent weights")
    for k in (1, 2, 4):
        i = next(q for q, c in enumerate(cfgs) if c['lab'] == f'A window {k}')
        ch = rv.chain(0.5, 0.3, 0.9, ('feats', rv.feat_window(k)), 6)
        print(f"   window {k}: simulation {np.round(rows[i][0]['b'][:k], 3)} / {np.round(rows[i][5]['b'][:k], 3)};  linear {np.round(ch[0]['w'], 3)} / {np.round(ch[5]['w'], 3)}")
    print("\n== B: fixed-timescale writers: share of the twelve-symbol probe reader's forecast (r2) captured by a reader holding the writers' own filters | by all eight filters of the bank; positions 4, 6, 8")
    for i, c in enumerate(cfgs):
        if not c['lab'].startswith('B'): continue
        print(f"   {c['lab']:46s}: " + "  ".join(f"{rows[i][q-1]['same']:.3f} | {rows[i][q-1]['bank8']:.3f}" for q in (4, 6, 8)) + f"   read-out weights at position 1: {np.round([x for x in rows[i][0]['w'] if x == x], 3)}")
    print("\n== D: adjustment never frozen: last four blocks of the first two weights at positions 3 and 6")
    for i, c in enumerate(cfgs):
        if not c['lab'].startswith('D'): continue
        print(f"   {c['lab']:46s}: position 3 {rows[i][2]['last']} | position 6 {rows[i][5]['last']} | reference-mean wander (relative sd over the last 10 blocks) at 3, 6: {rows[i][2]['ref_wander']:.3f} {rows[i][5]['ref_wander']:.3f}")
    print("\n== H: the I005 reviewer's ratio.  INSIDE reader's value by matched removal (G, per unit of forecast sd and mean stock) with 1, 2, 4 symbols at position 6, and ratios 4:1 and 4:k (k = the crowd's own memory)")
    for lab, k in (('A passive', 1), ('A window 1', 1), ('A window 2', 2), ('A window 4', 4)):
        i = next(q for q, c in enumerate(cfgs) if c['lab'] == lab); G = rows[i][5]['IG']; v = rows[i][5]['Iv']
        print(f"   {lab:12s}: G = {G[0]:.4e} {G[1]:.4e} {G[3]:.4e} {G[7]:.4e} (1, 2, 4, 8 symbols); ratio 4:1 = {G[3]/G[0]:.2f}; ratio 4:k = {G[3]/G[k-1]:.2f}; ratio 8:k = {G[7]/G[k-1]:.2f}; share of the 12-symbol reader's value v held by 1 symbol {v[0]/v[-1]:.3f}")
if part == 'large':
    print("\n== growth of relative variance per stage (ratio of successive positions)")
    for i, c in enumerate(cfgs):
        cv = [r['cv2'] for r in rows[i]]
        print(f"   {c['lab']:18s}: " + " ".join(f"{cv[q+1]/cv[q]:.2f}" for q in range(J - 1)) + f" | stock's coefficient of variation at the last position {np.sqrt(cv[-1]):.2f}")
    print("   twelve-symbol INSIDE reader's value v by position (x 1e4)")
    for i, c in enumerate(cfgs):
        print(f"   {c['lab']:18s}: " + " ".join(f"{r['Iv'][-1]*1e4:.0f}" for r in rows[i]))
print(f"time {time.time()-t0:.0f} s")
