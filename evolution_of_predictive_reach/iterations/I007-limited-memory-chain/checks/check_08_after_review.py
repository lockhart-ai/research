"""check_08 (added after the independent review; linear model, I007's own code).  Three things the
review found with its own code are recomputed here, so that the revised report does not rest on
one implementation:
 (a) the pre-registered mapping over activity g, which the first report omitted: least window W95
     of a probe reader at position 8 and the part beyond the writers' k, for g = 0.25 .. 1.5;
 (b) conversion through a well-mixed pool that releases a fraction d of its content per step
     (d = 1 is the report's sharp one-step delay): by-product f' = kappa d z h / (1 - (1 - d) z);
 (c) best responses of lone window designs at position 1 (reference set, cost 1e-4, sigma 0.1).
What would contradict the review: (a) W95 still tracking k at g = 0.5; (b) W95 still tracking k at
d = 0.5; (c) every crowd window being invaded by a LONGER one at position 1.
Six base sets (the nonlinear ones), nu = 0.02, kappa = 0.5; medians over the six.
"""
import os
os.environ.setdefault('I007_LOGN', '12')
import numpy as np
from lm import *
BASE = [(0.5, 0.3, 0.9), (0.0, 0.3, 0.9), (0.9, 0.3, 0.9), (0.5, 0.7, 0.9), (0.5, 0.1, 0.95), (0.5, 0.5, 0.5)]
kap, NU, J = 0.5, 0.02, 8
KR = list(range(1, 17))

def probe(a, e, r0, g, k, d=1.0):
    f = feed_ar1(a); var = {'eps': 0.01}; c0 = r0 * (1 - e); gamma = kap * e / (1 - c0)
    for j in range(1, J):
        if k and g > 0:
            sols = self_consistent(f, var, e, r0, g, k, nrand=0)
            if not sols: return None
            u, h = stage_window(f, e, r0, g, sols[0]['b'])
        else:
            u, h = stage_window(f, e, r0, 0.0, [])
        var[f'eta{j+1}'] = (NU * gamma ** j) ** 2
        f = add(mul(kap * d * Z / (1 - (1 - d) * Z), h), {f'eta{j+1}': np.ones(N, complex)})
    u, _ = stage_window(f, e, r0, 0.0, [])
    gam = acov(u, var, 420); full = win_fit(gam, 200)[1]
    sh = [win_fit(gam, q)[1] / full for q in KR]
    w95 = next((q for q, s in zip(KR, sh) if s >= 0.95), 17)
    return w95, (1 - sh[k - 1]) if k else 1.0

def med(vals):
    vals = [v for v in vals if v is not None]
    return (f"{np.median([v[0] for v in vals]):.1f} ({np.median([v[1] for v in vals]):.2f}) [{len(vals)}]") if vals else "none"

print("== (a) activity: W95 at position 8 (part beyond k) [sets with a stable state], median over six base sets; reference set in braces")
for g in (0.25, 0.5, 0.75, 1.0, 1.25, 1.5):
    line = f"   g={g:4.2f}: "
    for k in (1, 2, 4, 8):
        vals = [probe(a, e, r0, g, k) for (a, e, r0) in BASE]
        line += f"k={k}: {med(vals)} {{{vals[0][0] if vals[0] else 'none'}}}   "
    print(line, flush=True)
print("   passive chain: " + med([probe(a, e, r0, 0.0, 0) for (a, e, r0) in BASE]))

print("\n== (b) pool releasing a fraction d per step, g = 1: W95 at position 8 (part beyond k), median over six base sets")
for d in (1.0, 0.9, 0.7, 0.5, 0.3):
    print(f"   d={d}: " + "   ".join(f"k={k}: {med([probe(a, e, r0, 1.0, k, d) for (a, e, r0) in BASE])}" for k in (1, 2, 4)) + "   passive: " + med([probe(a, e, r0, 0.0, 0, d) for (a, e, r0) in BASE]), flush=True)

print("\n== (c) lone window designs at position 1, reference set, g = 1, sigma = 0.1, cost 1e-4 per symbol: best response to a crowd holding k")
a, e, r0 = BASE[0]; c0 = r0 * (1 - e); th = theta_of(e); Ubar = 1 / (1 - c0); f = feed_ar1(a); var = {'eps': 0.01}
for cost in (1e-4, 1e-5):
    br = []
    for k in range(0, 13):
        b = self_consistent(f, var, e, r0, 1.0, k, nrand=0)[0]['b'] if k else np.zeros(0)
        u, _ = stage_window(f, e, r0, 1.0 if k else 0.0, b); gam = acov(u, var, 40)
        net = [0.0]
        for q in range(1, 17):
            w, vq = win_fit(gam, q)
            cqp = sum(w[i] * b[jx] * gam[abs(i - jx)] for i in range(q) for jx in range(k)) if k else 0.0
            net.append((vq - th * (1.0 if k else 0.0) * cqp) ** 2 / (vq * Ubar ** 2) - cost * q)
        br.append(int(np.argmax(net)))
    print(f"   cost {cost:g}: crowd k = 0..12 -> best response " + " ".join(str(x) for x in br) + "   (a window k is an equilibrium only if its best response is k)")
