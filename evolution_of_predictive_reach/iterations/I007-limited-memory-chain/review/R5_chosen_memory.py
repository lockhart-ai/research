"""R5 (reviewer).  Question 1: "chosen memory rises down the chain to whatever cap is allowed,
against 1 to 2 in the controls".  Own recomputation of the sole owner's choice (the window k that
maximises Var(p_k)/Ubar^2 - c k at g = 1, positions solved in order; theory assumptions 11, 12),
then the things the report did not vary.

  (a) reference set, cost 1e-4, caps 6, 12, 16: does the sequence reproduce (2, 3, 6, 7, 11, 12 at
      cap 12) and does it follow the cap?
  (b) a sample of the 36 sets and four sets outside them (cap 8).
  (c) feed amplitude: sigma = 0.03 and 0.3 beside 0.1, same cost.  Under relative valuation the
      forecastable relative variance scales as sigma^2, so cost 1e-4 at sigma 0.03 is cost 1.1e-3
      at sigma 0.1.
  (d) how value scales with supply (X23).  Three valuations at the reference set:
        relative   value = Var(p)/Ubar_j^2, cost c per symbol           (the report's)
        own-scale  cost c_rel per symbol as a fraction of the stock's own relative variance
                   at that position (removes the growth of amplitude down the chain: what is
                   left is the shape of the structure)
        absolute   value = Var(p) (falls as gamma^2j with the mean supply), fixed cost per symbol
  (e) the control that matters for (d): the fixed-residual chain (C1x), whose relative variance
      also grows down the chain, under the same three valuations (a lone reader choosing).
What would CONTRADICT "rising to the cap": a plateau below the cap at cap 16.
What would show the rise is amplitude and not structure: no rise under own-scale costing.
"""
import sys, time
import numpy as np
import rv
t0 = time.time()
kap, NU = 0.5, 0.02


def candidates(f, var, e, r0, cap, wprev=None):
    out = {}
    for k in range(cap + 1):
        if k == 0:
            u, h, ok = rv.stage(f, e, r0, 0.0); out[0] = dict(h=h, vp=0.0, cv=rv.spec(u, var).mean()); continue
        feats = rv.feat_window(k)
        sc = rv.self_consistent(f, var, e, r0, 1.0, feats)
        if not sc['ok']:
            continue
        u, h, ok = rv.stage(f, e, r0, rv.crowd_kernel(1.0, sc['w'], feats))
        if not ok:
            continue
        S = rv.spec(u, var)
        out[k] = dict(h=h, vp=rv.fit(S, feats)[1], cv=S.mean())
    return out


def sole_owner(a, e, r0, cost, cap, sigma=0.1, mode='relative', J=6):
    c0 = r0 * (1 - e); gamma = kap * e / (1 - c0)
    f = rv.feed_ar1(a); var = np.zeros(rv.NS); var[0] = sigma ** 2; seq = []
    for j in range(1, J + 1):
        Ubar = gamma ** (j - 1) / (1 - c0)
        cand = candidates(f, var, e, r0, cap)
        if mode == 'relative':
            score = {k: c['vp'] / Ubar ** 2 - cost * k for k, c in cand.items()}
        elif mode == 'own-scale':
            score = {k: c['vp'] / c['cv'] - cost * k for k, c in cand.items()}
        else:
            score = {k: c['vp'] - cost * k for k, c in cand.items()}
        k = max(score, key=score.get); seq.append(k)
        f = rv.convert(cand[k]['h'], kap, j); var[j] = (NU * gamma ** j) ** 2
    return seq


def lone_reader_chain(a, e, r0, cost, cap, crowd, sigma=0.1, mode='relative', J=6):
    """Controls: the chooser is a lone reader of its own record in a chain of a fixed kind."""
    c0 = r0 * (1 - e); gamma = kap * e / (1 - c0)
    ch = rv.chain(a, e, r0, crowd, J, sigma=sigma); seq = []
    for j, r in enumerate(ch, start=1):
        Ubar = gamma ** (j - 1) / (1 - c0); S = rv.spec(r['u'], r['var'])
        vals = [0.0] + [rv.fit(S, rv.feat_window(k))[1] for k in range(1, cap + 1)]
        sc = [(v / Ubar ** 2 if mode == 'relative' else v / S.mean() if mode == 'own-scale' else v) - cost * k for k, v in enumerate(vals)]
        seq.append(int(np.argmax(sc)))
    return seq

print("== (a) reference set a=0.5 e=0.3 r0=0.9, sigma 0.1, cost 1e-4 per symbol, sole owner at g = 1: chosen window at positions 1..6")
for cap in (6, 12, 16):
    print(f"   cap {cap:2d}: {sole_owner(0.5, 0.3, 0.9, 1e-4, cap)}   ({time.time()-t0:.0f} s)", flush=True)
print(f"   passive chain (lone reader), cap 12: {lone_reader_chain(0.5, 0.3, 0.9, 1e-4, 12, None)};  fixed-residual chain: {lone_reader_chain(0.5, 0.3, 0.9, 1e-4, 12, ('slope', 1.0))}")

print("\n== (b) other sets, cap 8, cost 1e-4, sigma 0.1: sole owner | passive | fixed residual")
INSIDE = [(0.0, 0.3, 0.9), (0.9, 0.3, 0.9), (0.5, 0.7, 0.9), (0.5, 0.5, 0.5), (0.0, 0.1, 0.99), (0.9, 0.7, 0.5)]
OUTSIDE = [(0.7, 0.2, 0.8), (0.3, 0.6, 0.7), (0.95, 0.4, 0.6), (0.0, 0.9, 0.9)]
for lab, sets in (("inside the 36", INSIDE), ("outside the 36", OUTSIDE)):
    for (a, e, r0) in sets:
        print(f"   {lab}: a={a} e={e} r0={r0}: {sole_owner(a, e, r0, 1e-4, 8)} | {lone_reader_chain(a, e, r0, 1e-4, 8, None)} | {lone_reader_chain(a, e, r0, 1e-4, 8, ('slope', 1.0))}", flush=True)

print("\n== (c) feed amplitude, reference set, cap 12, cost 1e-4: sole owner | passive | fixed residual")
for sg in (0.03, 0.1, 0.3):
    print(f"   sigma {sg}: {sole_owner(0.5, 0.3, 0.9, 1e-4, 12, sigma=sg)} | {lone_reader_chain(0.5, 0.3, 0.9, 1e-4, 12, None, sigma=sg)} | {lone_reader_chain(0.5, 0.3, 0.9, 1e-4, 12, ('slope', 1.0), sigma=sg)}", flush=True)

print("\n== (d, e) valuation, reference set, cap 12, sigma 0.1: sole owner | passive | fixed residual")
for mode, costs in (('relative', (1e-5, 1e-4, 1e-3)), ('own-scale', (0.003, 0.01, 0.03, 0.1)), ('absolute', (1e-7, 1e-6, 1e-5, 1e-4))):
    for c in costs:
        print(f"   {mode:9s} cost {c:g}: {sole_owner(0.5, 0.3, 0.9, c, 12, mode=mode)} | {lone_reader_chain(0.5, 0.3, 0.9, c, 12, None, mode=mode)} | {lone_reader_chain(0.5, 0.3, 0.9, c, 12, ('slope', 1.0), mode=mode)}", flush=True)
print(f"time {time.time()-t0:.0f} s")
