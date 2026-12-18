"""check_01 (questions 1 and 6, linear model).  Memory chosen at each position, positions solved
in order from the feed down (no return path), under a cost c per symbol per step charged in
relative-variance units (assumption 11; heredity assumed: designs follow return).

Every position is occupied by a crowd of exploiters with one memory k (self-consistent weights).
Three ways of choosing, each run down its own chain:
  S   sole owner at g = 1: the k that maximises Var(p_k)/Ubar^2 - c k, p_k the crowd's own
      forecast in the closed loop it creates;
  L   lone designs in a crowd at g = 1: an equilibrium k, i.e. with the crowd holding k no lone
      design k' has a larger v(k'|k) - c k'; v = [Cov(q,u) - theta g Cov(q,p)]^2/(Var(q) Ubar^2);
      the least equilibrium is followed; if there is none it is reported;
  U   competitive activity g = 1/theta: shared information is then worth nothing (P22), so with
      any positive cost there is no equilibrium in which the crowd holds memory.  Reported
      instead: the least k that no deeper design invades, v(k'|k) <= c (k' - k) for all k' > k.
Controls, the chooser a lone reader: C0 the passive chain; C1x the chain of consumers who take
everything above a fixed residual (slope 1, no forecast).
sigma = 0.1, nu = 0.02, kappa = 0.5, candidates k = 0..6, positions 1..6, four costs.

What would contradict the lead's reading for question 1: chosen memory below exploiters not
exceeding the passive chain's and the fixed-residual chain's at the same position and cost.
What would contradict E1 (rise then plateau): chosen memory still rising at position 6, or at the
cap of 6, in a large part of the range.
"""
import os, sys, json, time
os.environ.setdefault('I007_LOGN', '12')
import numpy as np
from lm import *
kap, NU, SIG, KC, JM = 0.5, 0.02, 0.1, int(os.environ.get('I007_KC', '6')), 6
REFONLY = os.environ.get('I007_REFONLY') == '1'      # reference set only, with a larger cap on the candidates (I007_KC)
COSTS = (1e-6, 1e-5, 1e-4, 1e-3)
A_ = (0.0, 0.5, 0.9); E_ = (0.1, 0.3, 0.5, 0.7); R_ = (0.5, 0.9, 0.99)
if REFONLY: A_, E_, R_ = (0.5,), (0.3,), (0.9,)
t0 = time.time()

def cov_qp(gam, w, b):
    return float(sum(w[i] * b[j] * gam[abs(i - j)] for i in range(len(w)) for j in range(len(b))))

def candidates(f, var, e, r0, g, Ubar):
    """For each crowd memory k: the stage, Var(p)/Ubar^2 and v(k'|k) for k' = 0..KC+4; None if no stable state."""
    th = theta_of(e); out = {}
    for k in range(KC + 1):
        sols = self_consistent(f, var, e, r0, g, k, nrand=0) if g > 0 else [dict(b=np.zeros(0))]
        if not sols:
            out[k] = None; continue
        b = sols[0]['b']
        u, h = stage_window(f, e, r0, g if k else 0.0, b)
        gam = acov(u, var, KC + 8)
        vp = win_fit(gam, k)[1] if k else 0.0
        v = [0.0]
        for kq in range(1, KC + 5):
            w, vq = win_fit(gam, kq)
            c_qp = cov_qp(gam, w, b) if k else 0.0
            v.append((vq - th * (g if k else 0.0) * c_qp) ** 2 / (vq * Ubar ** 2) if vq > 0 else 0.0)
        out[k] = dict(h=h, vp=vp / Ubar ** 2, v=np.array(v), cv2=gam[0] / Ubar ** 2)
    return out

def choose(cand, mode, c):
    ks = [k for k in cand if cand[k] is not None]
    if mode == 'S':
        return max(ks, key=lambda k: cand[k]['vp'] - c * k), ''
    if mode == 'L':
        eq = []
        for k in ks:
            net = cand[k]['v'] - c * np.arange(len(cand[k]['v']))
            if int(np.argmax(net)) == k: eq.append(k)
        if eq: return eq[0], ('' if len(eq) == 1 else f"eq{eq}")
        k = 0; path = [0]                                   # no equilibrium: follow best responses
        for _ in range(12):
            k = min(int(np.argmax(cand[k]['v'] - c * np.arange(len(cand[k]['v'])))), max(ks)); path.append(k)
        return path[-1], 'none'
    if mode == 'U':
        for k in ks:
            v = cand[k]['v']
            if all(v[kq] <= c * (kq - k) + 1e-15 for kq in range(k + 1, len(v))): return k, ''
        return max(ks), 'cap'

res = []
for a in A_:
    for e in E_:
        for r0 in R_:
            c0 = r0 * (1 - e); gamma = kap * e / (1 - c0); gcomp = 1 / theta_of(e)
            cache = {}
            for c in COSTS:
                for mode, g in (('S', 1.0), ('L', 1.0), ('U', gcomp), ('C0', 0.0), ('C1x', 1.0)):
                    f = feed_ar1(a); var = {'eps': SIG ** 2}; seq = []; flags = []; cvs = []
                    for j in range(1, JM + 1):
                        Ubar = gamma ** (j - 1) / (1 - c0)
                        if mode in ('C0', 'C1x'):
                            u, h = stage_window(f, e, r0, 0.0, []) if mode == 'C0' else stage_slope(f, e, r0, 1.0)
                            gam = acov(u, var, KC + 8)
                            scale = 1.0 if mode == 'C0' else (1 - theta_of(e)) ** 2
                            net = [0.0] + [scale * win_fit(gam, kq)[1] / Ubar ** 2 - c * kq for kq in range(1, KC + 5)]
                            k = int(np.argmax(net)); fl = ''; cvs.append(gam[0] / Ubar ** 2)
                        else:
                            key = (g, tuple(seq))
                            if key not in cache: cache[key] = candidates(f, var, e, r0, g, Ubar)
                            cand = cache[key]
                            k, fl = choose(cand, mode, c); h = cand[k]['h']; cvs.append(cand[k]['cv2'])
                        seq.append(k); flags.append(fl)
                        fk, nz = convert(h, kap, f'eta{j+1}'); var[f'eta{j+1}'] = (NU * gamma ** j) ** 2
                        f = add(fk, nz)
                    res.append(dict(a=a, e=e, r0=r0, c=c, mode=mode, seq=seq, flags=flags, cv2=cvs))
            print(f"   done a={a} e={e} r0={r0} ({time.time()-t0:.0f} s)", file=sys.stderr, flush=True)
json.dump(res, open('out_01_chosen_memory' + ('_ref_cap%d' % KC if REFONLY else '') + '.json', 'w'))

LAB = dict(S="S   sole owner, g=1", L="L   lone designs, crowd at g=1", U="U   uninvaded from above, g=1/theta", C0="C0  passive chain", C1x="C1x fixed-residual chain")
print("== reference set a=0.5 e=0.3 r0=0.9: chosen memory at positions 1..6 (and relative variance x1e4 of the stock there)")
for c in COSTS:
    print(f"   cost per symbol {c:g}")
    for mode in ('S', 'L', 'U', 'C0', 'C1x'):
        r = next(r for r in res if (r['a'], r['e'], r['r0'], r['c'], r['mode']) == (0.5, 0.3, 0.9, c, mode))
        print(f"     {LAB[mode]:38s}: (cap {KC}) {r['seq']}   cv2x1e4 " + " ".join(f"{x*1e4:.1f}" for x in r['cv2']) + ("   flags " + ",".join(x for x in r['flags'] if x) if any(r['flags']) else ""))
if REFONLY: sys.exit(0)
print("\n== all 36 base sets: by cost and way of choosing")
print("   columns: mean chosen memory at positions 1..6 | sets in which memory at position 6 exceeds position 1 | sets still rising between positions 5 and 6 | sets at the cap of 6 anywhere"
      " | sets where the sequence is non-decreasing | sets where chosen memory at position 6 exceeds the passive chain's | exceeds the fixed-residual chain's | flags")
for c in COSTS:
    print(f"   cost {c:g}")
    for mode in ('S', 'L', 'U', 'C0', 'C1x'):
        rr = [r for r in res if r['c'] == c and r['mode'] == mode]
        seqs = np.array([r['seq'] for r in rr])
        def other(m): return np.array([next(q['seq'] for q in res if (q['a'], q['e'], q['r0'], q['c'], q['mode']) == (r['a'], r['e'], r['r0'], c, m)) for r in rr])
        p0, p1 = other('C0'), other('C1x')
        nf = sum(1 for r in rr if any(r['flags']))
        print(f"     {LAB[mode]:38s}: " + " ".join(f"{x:.2f}" for x in seqs.mean(0)) + f" | {int(np.sum(seqs[:,5] > seqs[:,0])):2d} | {int(np.sum(seqs[:,5] > seqs[:,4])):2d} | {int(np.sum(seqs.max(1) >= KC)):2d}"
              f" | {int(np.sum(np.all(np.diff(seqs, axis=1) >= 0, axis=1))):2d} | {int(np.sum(seqs[:,5] > p0[:,5])):2d} | {int(np.sum(seqs[:,5] > p1[:,5])):2d} | {nf}")
print("\n== every sequence (a, e, r0 | cost | S | L | U | C0 | C1x)")
for a in A_:
    for e in E_:
        for r0 in R_:
            for c in COSTS:
                g_ = lambda m: next(r for r in res if (r['a'], r['e'], r['r0'], r['c'], r['mode']) == (a, e, r0, c, m))
                print(f"   {a} {e} {r0} | {c:g} | " + " | ".join("".join(str(x) for x in g_(m)['seq']) + ("*" if any(g_(m)['flags']) else "") for m in ('S', 'L', 'U', 'C0', 'C1x')))
print(f"   (* = flagged: no equilibrium, several equilibria, or at the cap)   time {time.time()-t0:.0f} s")
