"""R3 (reviewer).  Question 4: "forecasting or slope: neither"; lagged responders who forecast
nothing reproduce one-symbol exploiters (theory 1d, marked proved).

The stage depends on the crowd only through the kernel K(z) (rv.stage), so a one-symbol exploiter
with self-consistent weight b IS a lagged responder with coefficient g b: an identity of the
model's rule, exact in the nonlinear model too.  What is not an identity, and is tested here:
  (a) how the reader's need below depends on the responders' LAG d and GAIN beta
      (effort modulation beta (U_{t-d} - mean)/mean, nothing fitted, nothing forecast);
      beta of either sign; where is the self-consistent one-symbol exploiter on this map?
  (b) responders with a DISTRIBUTED lag (effort follows an exponential average of the stock with
      time constant tau, i.e. a pool with turnover): gain x time constant;
  (c) responders who react to the stock they meet (no lag), gain scanned.
Linear model, exact; probe reader at positions 4 and 8; six base sets; nu = 0.02.
What would CONTRADICT "the same demand as one-symbol exploiters over a broad range": W95 below
lagged responders inside the passive range (1 to 2) for most gains.
What would show the equivalence is PARTICULAR: the need depending strongly on lag and gain.
"""
import sys, time
import numpy as np
import rv
t0 = time.time()
KS = list(range(1, 25))
SETS = [(0.5, 0.3, 0.9), (0.0, 0.3, 0.9), (0.9, 0.3, 0.9), (0.5, 0.7, 0.9), (0.5, 0.1, 0.95), (0.5, 0.5, 0.5)]
BETAS = (-1.0, -0.5, -0.25, 0.1, 0.25, 0.5, 0.75, 1.0, 1.5)


def need(S):
    full = rv.whole_record(S)[0]
    sh = np.array([rv.fit(S, rv.feat_window(k))[1] for k in KS]) / full
    return (rv.n_at(sh, KS, 0.95) or 25), sh


def run(a, e, r0, K, J=8):
    ch = rv.chain(a, e, r0, ('kernel', K), J)
    out = {}
    for j in (4, 8):
        if len(ch) >= j and all(x['stable'] for x in ch[:j - 1]):
            S = rv.spec(ch[j - 1]['probe'], ch[j - 1]['var']); n, sh = need(S); out[j] = (n, sh)
    return out

print("== (a) pure lag d, gain beta: probe W95 at position 4 / 8 (x = closed loop unstable somewhere above); reference set a=0.5 e=0.3 r0=0.9")
print("   beta   | " + " | ".join(f"lag {d}" for d in (1, 2, 3, 4, 6)))
for beta in BETAS:
    cells = []
    for d in (1, 2, 3, 4, 6):
        o = run(0.5, 0.3, 0.9, beta * rv.G.Z ** d)
        cells.append("/".join(str(o[j][0]) if j in o else 'x' for j in (4, 8)))
    print(f"   {beta:+5.2f}  | " + " | ".join(f"{c:>5}" for c in cells))
ch = rv.chain(0.5, 0.3, 0.9, ('feats', rv.feat_window(1)), 8)
print("   self-consistent one-symbol exploiters at the reference set use beta = g b = " + " ".join(f"{x['w'][0]:.3f}" for x in ch[:7]) + " at positions 1..7")
print("   share captured at position 8 by 1, 2, 3, 4, 6, 8 symbols, lag 1:")
for beta in BETAS:
    o = run(0.5, 0.3, 0.9, beta * rv.G.Z)
    if 8 in o: print(f"      beta {beta:+5.2f}: " + " ".join(f"{o[8][1][k-1]:.3f}" for k in (1, 2, 3, 4, 6, 8)))
print("   lag 3:")
for beta in BETAS:
    o = run(0.5, 0.3, 0.9, beta * rv.G.Z ** 3)
    if 8 in o: print(f"      beta {beta:+5.2f}: " + " ".join(f"{o[8][1][k-1]:.3f}" for k in (1, 2, 3, 4, 6, 8)))

print("\n== (a) over the six base sets: median (range) of W95 at position 8, by lag and gain; number of sets with a stable chain")
print("   beta   | " + " | ".join(f"   lag {d}      " for d in (1, 2, 3, 4)))
for beta in BETAS:
    cells = []
    for d in (1, 2, 3, 4):
        v = [o[8][0] for o in (run(a, e, r0, beta * rv.G.Z ** d) for (a, e, r0) in SETS) if 8 in o]
        cells.append(f"{np.median(v):4.1f} ({min(v):2d}-{max(v):2d}) n={len(v)}" if v else "      -        ")
    print(f"   {beta:+5.2f}  | " + " | ".join(cells))
    sys.stdout.flush()

print("\n== (b) distributed lag: effort follows an exponential average of the stock (time constant tau), read one step late; W95 at 4 / 8, reference set")
print("   beta   | " + " | ".join(f"tau {t}" for t in (1, 2, 4, 8, 16)))
for beta in (-0.5, 0.25, 0.5, 1.0, 1.5, 3.0):
    cells = []
    for tau in (1, 2, 4, 8, 16):
        o = run(0.5, 0.3, 0.9, beta * rv.G.Z * rv.feat_exp([tau])[0])
        cells.append("/".join(str(o[j][0]) if j in o else 'x' for j in (4, 8)))
    print(f"   {beta:+5.2f}  | " + " | ".join(f"{c:>5}" for c in cells))

print("\n== (c) no lag: uptake slope s on the stock met (s = e is passive); W95 at 4 / 8, reference set")
for s in (0.1, 0.3, 0.5, 0.7, 1.0, 1.3):
    ch = rv.chain(0.5, 0.3, 0.9, ('slope', s), 8)
    print(f"   slope {s:.1f}: " + "/".join(str(need(rv.spec(ch[j - 1]['probe'], ch[j - 1]['var']))[0]) for j in (4, 8)))
print(f"time {time.time()-t0:.0f} s")
