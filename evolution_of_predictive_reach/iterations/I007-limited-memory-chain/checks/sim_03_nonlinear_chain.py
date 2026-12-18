"""sim_03 (questions 2, 4, 5, 6 in the nonlinear model).  Mass-conserving chain, stocks and
efforts non-negative (nl.py), 10 positions, every position occupied by the same kind of crowd;
a lone reader of negligible size at each position, valued by matched removal out of sample.

Main batch: the six pre-registered base sets x sigma in {0.03, 0.1, 0.3} x exploiters' memory
k in {0 (passive, C0), 1, 2, 3, 4} x activity g in {1, 1/theta}.  nu = 0.02.
Control batch (sigma 0.03 and 0.1): C1 (immediate responders slope-matched, position by position,
to the k = 1 and k = 2 exploiters at g = 1), C1x (fixed residual), C2 (full information, g = 1),
C3 (lagged responders with hand-set coefficient 0.25, 0.5, 1.0: no forecast, one-step delay).

What would contradict the lead (pre-registration, outcome 4): the ratio of a four-symbol to a
one-symbol reader's value below exploiters no greater than in the passive chain (about 1.1) once
fluctuations are not small.  What would contradict E5: relative variance still growing at
position 10 at all three amplitudes.  What would contradict "it is forecasting" (outcome 3):
C1 or C3 showing the same ratio and the same low one-symbol share as the exploiters.
Writes out_03_nonlinear_chain.json; report_03.py prints the tables.
Usage: python3 sim_03_nonlinear_chain.py SEED [SIGMAS, comma-separated; default 0.1,0.03,0.3]
(one output file per call: out_03_nonlinear_chain_seed<SEED>_s<SIGMAS>.json)
"""
import sys, json, time
import numpy as np
from nl import *
seed = int(sys.argv[1]) if len(sys.argv) > 1 else 20261218
SIGMAS = [float(x) for x in sys.argv[2].split(',')] if len(sys.argv) > 2 else [0.1, 0.03, 0.3]
OUTNAME = f"out_03_nonlinear_chain_seed{seed}" + (f"_s{sys.argv[2]}" if len(sys.argv) > 2 else "") + ".json"
BASE = [(0.5, 0.3, 0.9), (0.0, 0.3, 0.9), (0.9, 0.3, 0.9), (0.5, 0.7, 0.9), (0.5, 0.1, 0.95), (0.5, 0.5, 0.5)]
kap, NU, J, T, KMAX = 0.5, 0.02, 10, 300_000, 4
KS = (1, 2, 3, 4, 5, 6, 8, 10, 12)
# Adjustment of the crowd's weights and reference mean in the running chain: ROUNDS rounds on 60,000 steps, weights
# damped by one half, reference mean damped by DAMP_MEAN.  The first version of this script used one half for both and
# six to eight rounds; it failed in 13 of 150 chains (outputs kept in v1_adjust_half/), because for windows whose weights
# sum to a negative number the map 'reference mean -> realised mean' has slope s/(1+s), s = c0 g sum(b)/(1-c0), which is
# below -1 once sum(b) < -(1-c0)/(2 c0 g): plain or half-damped adjustment of the reference mean then diverges although
# the self-consistent state exists (it ceases to exist only at s = -1, where the linear loop has a pole at 1).
ROUNDS, DAMP_MEAN = 14, 0.15
t0 = time.time()

def theta_of(e):
    Eb = -np.log(1 - e); return 1 / Eb - 1 / (np.exp(Eb) - 1)

def run_batch(cfgs, seed, tag):
    """cfgs: list of dicts with a, e, r0, sigma, mode, g, k and optional fixed weight 'beta' or
    'match' (index of the config whose regression slope a 'slope' config copies)."""
    C = len(cfgs)
    a = np.array([c['a'] for c in cfgs]); e = np.array([c['e'] for c in cfgs]); r0 = np.array([c['r0'] for c in cfgs])
    sig = np.array([c['sigma'] for c in cfgs]); g = np.array([c['g'] for c in cfgs], float)
    c0 = r0 * (1 - e); gam = kap * e / (1 - c0)
    rng = np.random.default_rng(seed)
    Fin = make_feed(a, sig, T, rng.normal(size=T)); Fk = None
    modes = sorted(set(c['mode'] for c in cfgs))
    idx = {m: np.array([i for i, c in enumerate(cfgs) if c['mode'] == m]) for m in modes}
    rows = [[] for _ in range(C)]; bprev = None
    Fknown = np.empty_like(Fin)
    Fknown[1:] = 1.0 + a * (Fin[:-1] - 1.0); Fknown[0] = 1.0           # position 1: what the feed's state gives one step ahead
    for j in range(J):
        U = np.empty((T, C)); E = np.empty((T, C)); H = np.empty((T, C))
        Uref = Fin.mean(0) / (1 - c0); bfin = np.zeros((KMAX, C)); lastchg = np.zeros(C); R2 = np.zeros(C)
        if 'win' in idx:
            ii = idx['win']; b = np.zeros((KMAX, len(ii))) if bprev is None else bprev.copy(); ur = Uref[ii].copy()   # warm start from the position above
            fixed = np.array([cfgs[i].get('beta') is not None for i in ii])
            for q, i in enumerate(ii):
                if fixed[q]: b[0, q] = cfgs[i]['beta']
            if any(cfgs[i]['k'] > 0 and not fixed[q] for q, i in enumerate(ii)):
                for it in range(ROUNDS):
                    Us, Es, Hs = run_stage(Fin[:, ii], e[ii], r0[ii], 'win', g[ii], b, ur, T=60_000)
                    bn = b.copy()
                    for q, i in enumerate(ii):
                        if cfgs[i]['k'] and not fixed[q]:
                            bn[:, q] = 0.0; bn[:cfgs[i]['k'], q] = win_weights(Us[2000:, q], cfgs[i]['k'])
                    chg = np.max(np.abs(bn - b), axis=0)
                    b = 0.5 * b + 0.5 * bn; ur = (1 - DAMP_MEAN) * ur + DAMP_MEAN * Us[2000:].mean(0)
                    chgm = np.abs(Us[2000:].mean(0) / ur - 1)
                lastchg[ii] = np.maximum(chg, chgm)
            U[:, ii], E[:, ii], H[:, ii] = run_stage(Fin[:, ii], e[ii], r0[ii], 'win', g[ii], b, ur)
            Uref[ii] = ur; bfin[:, ii] = b; bprev = b.copy()
            for q, i in enumerate(ii):                                    # regression slope of uptake on the stock met
                y = U[5000:, i]; hh = H[5000:, i]
                R2[i] = np.cov(hh, y)[0, 1] / y.var()
        if 'slope' in idx:
            ii = idx['slope']
            s = np.array([R2[cfgs[i]['match']] for i in ii])              # match the exploiters' uptake slope at this position
            gs = (s - e[ii]) / (1 - e[ii])
            ur = Uref[ii].copy()
            for it in range(3):
                Us, Es, Hs = run_stage(Fin[:, ii], e[ii], r0[ii], 'slope', gs, None, ur, T=60_000); ur = 0.5 * ur + 0.5 * Us[2000:].mean(0)
            U[:, ii], E[:, ii], H[:, ii] = run_stage(Fin[:, ii], e[ii], r0[ii], 'slope', gs, None, ur); Uref[ii] = ur
        if 'full' in idx:
            ii = idx['full']; ur = Uref[ii].copy()
            for it in range(3):
                Us, Es, Hs = run_stage(Fin[:, ii], e[ii], r0[ii], 'full', g[ii], None, ur, Fknown=Fknown[:, ii], T=60_000); ur = 0.5 * ur + 0.5 * Us[2000:].mean(0)
            U[:, ii], E[:, ii], H[:, ii] = run_stage(Fin[:, ii], e[ii], r0[ii], 'full', g[ii], None, ur, Fknown=Fknown[:, ii]); Uref[ii] = ur
        if 'refuge' in idx:
            ii = idx['refuge']; Xbar = (1 - e[ii]) * Fin[:, ii].mean(0) / (1 - c0[ii])
            U[:, ii], E[:, ii], H[:, ii] = run_stage(Fin[:, ii], e[ii], r0[ii], 'refuge', None, Xbar=Xbar, Uref=Uref[ii])
        assert U.min() >= 0 and E.min() >= 0 and (U - H).min() >= -1e-12
        nsd = (sig if j == 0 else NU * gam ** j)                        # sd of what arrives unannounced at this position
        for i in range(C):
            st = reader_stats(U[:, i], E[:, i], Uref[i], ks=KS, mi=True)
            y = U[5000:, i]
            clipF = float(np.mean(Fin[5000:, i] <= 0))
            A = h_hist(y) - 0.5 * np.log(2 * np.pi * np.e * nsd[i] ** 2)
            rows[i].append(dict(j=j + 1, supply=float(Fin[:, i].mean()), cv2=float(y.var() / y.mean() ** 2), z0=float(np.mean(E[5000:, i] <= 0)),
                                rho1=float(np.corrcoef(y[:-1], y[1:])[0, 1]), b=bfin[:, i].tolist(), chg=float(lastchg[i]), slope=float(R2[i]),
                                A=float(A), clipF=clipF, uptake_over_supply=float(H[5000:, i].mean() / Fin[5000:, i].mean()),
                                share={k: float(v) for k, v in st['share'].items()}, r2={k: float(v) for k, v in st['r2'].items()},
                                G={k: float(v) for k, v in st['G'].items()}, v={k: float(v) for k, v in st['v'].items()},
                                held={k: float(v) for k, v in st['held'].items()}))
        Fin, Fknown = next_feed(H, kap, NU * gam ** (j + 1), rng.normal(size=T))
        print(f"   {tag}: position {j+1} done ({time.time()-t0:.0f} s)", file=sys.stderr, flush=True)
    return rows

out = []
for sigma in SIGMAS:
    cfgs = []
    for (a, e, r0) in BASE:
        cfgs.append(dict(a=a, e=e, r0=r0, sigma=sigma, mode='win', g=0.0, k=0, kind='C0'))
        for gl, g in (('sole', 1.0), ('comp', 1 / theta_of(e))):
            for k in (1, 2, 3, 4):
                cfgs.append(dict(a=a, e=e, r0=r0, sigma=sigma, mode='win', g=g, k=k, kind='win', glab=gl))
        if sigma != 0.3:
            n0 = len(cfgs)
            i1 = next(i for i, c in enumerate(cfgs) if (c['a'], c['e'], c['r0']) == (a, e, r0) and c['k'] == 1 and c.get('glab') == 'sole')
            i2 = next(i for i, c in enumerate(cfgs) if (c['a'], c['e'], c['r0']) == (a, e, r0) and c['k'] == 2 and c.get('glab') == 'sole')
            cfgs.append(dict(a=a, e=e, r0=r0, sigma=sigma, mode='slope', g=0.0, k=0, kind='C1', match=i1, matchk=1))
            cfgs.append(dict(a=a, e=e, r0=r0, sigma=sigma, mode='slope', g=0.0, k=0, kind='C1', match=i2, matchk=2))
            cfgs.append(dict(a=a, e=e, r0=r0, sigma=sigma, mode='refuge', g=0.0, k=0, kind='C1x'))
            cfgs.append(dict(a=a, e=e, r0=r0, sigma=sigma, mode='full', g=1.0, k=0, kind='C2', glab='sole'))
            for beta in (0.25, 0.5, 1.0):
                cfgs.append(dict(a=a, e=e, r0=r0, sigma=sigma, mode='win', g=1.0, k=1, beta=beta, kind='C3lag'))
    rows = run_batch(cfgs, seed, f"sigma {sigma}")
    for c, r in zip(cfgs, rows):
        out.append(dict(cfg=c, rows=r))
    json.dump(dict(seed=seed, out=out), open(OUTNAME, 'w'))
print(f"time {time.time()-t0:.0f} s", file=sys.stderr)
