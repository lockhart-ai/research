"""R5b (reviewer).  "No window is an equilibrium" (report, question 1; theory section 6): against
a crowd holding a window of k at g = 1, a lone design holding a longer window does better, up to
the cap.  Own recomputation at the reference set.  For a crowd holding k (self-consistent
weights b) and a lone design holding k', value v(k'|k) = [Cov(q,u) - theta g Cov(q,p)]^2 /
(Var(q) Ubar^2) (theory assumption 11), net of a cost c per symbol; q the lone design's
regression forecast, p the crowd's.  Printed: the lone design's best response BR(k) for each
crowd memory k = 0..cap at positions 1 and 2 (position 2 below a crowd holding the end of the
best-response path at position 1), cost 1e-4 and 1e-5, caps 12 and 16, and the same with read-out
noise common to the crowd (relative sd 0.1).
What would CONTRADICT the claim: some k with BR(k) = k (an equilibrium window below the cap).
What would contradict the REASON given ("each window is invaded by a longer one"): crowds whose
best invader holds a SHORTER window.
"""
import time
import numpy as np
import rv
t0 = time.time()
a, e, r0, kap = 0.5, 0.3, 0.9, 0.5
c0 = r0 * (1 - e); gamma = kap * e / (1 - c0); th = rv.theta_of(e)


def position(f, var, Ubar, cap, cost, cnoise=0.0):
    BR = {}; hs = {}
    for k in range(cap + 1):
        feats = rv.feat_window(k)
        if k:
            sc = rv.self_consistent(f, var, e, r0, 1.0, feats, noise=cnoise)
            if not sc['ok']: continue
            b = sc['w']; K = rv.crowd_kernel(1.0, b, feats)
        else:
            b = np.zeros(0); K = 0.0
        n_eff = None; v2 = var
        if cnoise and k:
            u0, _, _ = rv.stage(f, e, r0, K); S0 = rv.spec(u0, var); n_eff = rv.zeros(); v2 = var.copy()
            for i in range(k):
                v2[rv.NS - 1 - (i % 8)] = 1.0
                n_eff[rv.NS - 1 - (i % 8)] += b[i] * cnoise * np.sqrt(S0.mean()) * rv.G.Z ** (1 + i * 0)   # independent per stored symbol only for i < 8; beyond that slots are shared
        u, h, ok = rv.stage(f, e, r0, K, n_eff)
        if not ok: continue
        S = rv.spec(u, v2); gam = rv.acov(S, cap + 8)
        net = [0.0]
        for kq in range(1, cap + 5):
            w, vq = rv.fit(S, rv.feat_window(kq))
            cqp = sum(w[i] * b[j] * gam[abs(i - j)] for i in range(kq) for j in range(k))
            net.append((vq - th * cqp) ** 2 / (vq * Ubar ** 2) - cost * kq)
        BR[k] = int(np.argmax(net)); hs[k] = (h, v2)
    return BR, hs

for cnoise in (0.0, 0.1):
    for cost in (1e-4, 1e-5):
        for cap in (12, 16):
            f = rv.feed_ar1(a); var = np.zeros(rv.NS); var[0] = 0.01
            line = []
            for j in (1, 2):
                BR, hs = position(f, var, gamma ** (j - 1) / (1 - c0), cap, cost, cnoise)
                eq = [k for k in BR if BR[k] == k]
                k = 0
                for _ in range(20):
                    k = min(BR[k], cap)
                line.append(f"position {j}: BR(k) for k = 0..{cap}: {[BR[q] for q in sorted(BR)]}; equilibria {eq if eq else 'none'}; path ends at {k}")
                h, v2 = hs[k]; f = rv.convert(h, kap, j); var = v2.copy(); var[j] = (0.02 * gamma ** j) ** 2
            print(f"   crowd read-out noise {cnoise}, cost {cost:g}, cap {cap}:\n      " + "\n      ".join(line), flush=True)

print("\n== deeper positions: cost 1e-4, cap 16, no noise; each position below crowds holding the end of the best-response path above")
f = rv.feed_ar1(a); var = np.zeros(rv.NS); var[0] = 0.01
for j in range(1, 6):
    BR, hs = position(f, var, gamma ** (j - 1) / (1 - c0), 16, 1e-4)
    eq = [k for k in BR if BR[k] == k]
    k = 0; path = [0]
    for _ in range(20):
        k = min(BR[k], 16); path.append(k)
    longer = sum(1 for q in BR if BR[q] > q); shorter = sum(1 for q in BR if BR[q] < q)
    print(f"   position {j}: BR(k) for k = 0..16: {[BR[q] for q in sorted(BR)]}; equilibria {eq if eq else 'none'}; crowds invaded by a longer window: {longer}, by a shorter one: {shorter}; path {path[:12]}", flush=True)
    h, v2 = hs[k]; f = rv.convert(h, kap, j); var = v2.copy(); var[j] = (0.02 * gamma ** j) ** 2
print(f"time {time.time()-t0:.0f} s")
