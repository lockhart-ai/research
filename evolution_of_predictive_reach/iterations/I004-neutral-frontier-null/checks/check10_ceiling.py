"""Check 10 (added after review). A ceiling on capacity (two walls).

(i)   Null (a) with a ceiling C = 12: when does the null frontier reach the
      ceiling? Simulated share of runs with F = C, against the proved bound
      `frontier_null.ceiling_check` and the long-time limit, in which every
      line of descent is uniform on 0..C.
(ii)  The shadow rank test on the height of F loses its power once the
      shadows reach the ceiling. A rank test on the time at which F first
      reaches the ceiling (earlier than every shadow) keeps it.
F with w = 10, k = 5. Seed 1011. Runtime about 2 minutes.
"""
import os, sys
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "lib"))
import frontier_null as fn
from ibm import run

rng = np.random.default_rng(1011)
out = []
def say(x):
    print(x, flush=True); out.append(x)

C, w, k = 12, 10, 5
say("(i) null (a) with ceiling 12: share of runs with F at the ceiling; bound (N/k) P(Y_(t-w) >= C); first t with bound >= 0.05")
for (N, mu, T, R) in [(100, 0.1, 5000, 300), (10000, 0.1, 600, 200), (100, 0.001, 20000, 200)]:
    o = fn.simulate_null(N, mu / 2, mu / 2, T, R, ceiling=C, ks=(k,), rng=rng)
    times = [T // 50, T // 20, T // 10, T // 5, T // 2, T]
    first = next((t for t in range(w, T + 1, max(1, T // 500)) if fn.ceiling_check(N, k, mu / 2, mu / 2, t, w, C) >= 0.05), None)
    say(f"N={N} mu={mu}: first t with bound >= 0.05: {first} generations ({first/N:.3g} N)")
    for t in times:
        F = fn.sustained_from_series(o['top'][0], t, w)
        say(f"   t={t} ({t/N:g} N): F mean {F.mean():.2f}; share at ceiling {(F == C).mean():.3f}; bound {fn.ceiling_check(N, k, mu/2, mu/2, t, w, C):.3g}; "
            f"mean capacity {o['mean'][:, t].mean():.2f} (uniform limit {C/2})")

say("\n(ii) driven frontier under a ceiling of 12, N = 100, 19 shadows, 200 runs: reject when the real trait beats every shadow")
N, R, S = 100, 200, 19
for mu in (0.1, 0.001):
    times = [N // 2, N, 2 * N, 5 * N, 10 * N, 20 * N]
    T = max(times)
    for name, kw in [("null (a)", dict()), ("uniform drive, N s=1", dict(s=1 / N)), ("uniform drive, N s=5", dict(s=5 / N))]:
        mk, mean, zeros = run(N, mu, T, R, rng, S=S, ceiling=C, k=k, **kw)
        line = f"N mu={N*mu:g}, {name}: height test at t/N = " + ", ".join(
            f"{t/N:g}: {(lambda F: (F[:, 0] > F[:, 1:].max(1)).mean())(fn.sustained_from_series(mk, t, w)):.2f}" for t in times)
        # first passage of F to the ceiling, per trait; never = T + 1
        fp = np.full((R, S + 1), T + 1)
        for r in range(R):
            for j in range(S + 1):
                v = fn.first_passage(mk[r, j], C, w)
                fp[r, j] = T + 1 if v is None else v
        early = (fp[:, 0] < fp[:, 1:].min(1)).mean()
        line += (f" | first-passage test within {T//N} N: {early:.2f}; real reaches the ceiling in {np.mean(fp[:, 0] <= T):.2f} of runs "
                 f"(median t {np.median(fp[:, 0]):.0f}); a shadow does in {np.mean(fp[:, 1:] <= T):.2f}")
        say(line)
open("out/check10.txt", "w").write("\n".join(out) + "\n")
