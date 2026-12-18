"""Check 5b. Case (b) between the two limits (theory section 5.3). With
G = N^3 mu c^2: for G << 1 the cloud moves as a unit under drift and the
mean capacity is exponential with mean 1/(2 N c) (plus the lattice and cloud
corrections); for G >> 1 the Airy balance of check 5 holds, mean
1.0188 (mu/(2c))^(1/3) - 1/2. Seed 1009. Runtime about 1.5 minutes.
"""
import numpy as np
from common import simulate_wf, sustained

rng = np.random.default_rng(1009)
out = []
def say(s):
    print(s, flush=True); out.append(s)
say("N mu c | G | drift-limit mean 1/(2Nc) | Airy mean | simulated population mean at T/2, T (s.e.) | M mean, sd at T | F(w=100,k=5) mean at T")
for (N, mu, c, T, R, L) in [(1000, 0.1, 2e-5, 30000, 80, 260), (1000, 0.1, 2e-4, 8000, 150, 120),
                            (1000, 0.1, 2e-3, 3000, 200, 80), (300, 0.1, 1e-4, 16000, 150, 180)]:
    o = simulate_wf(N, mu, T, R, L, sel=-c, ks=(1, 5), rng=rng, record_moments=True, moment_stride=T // 2)
    l = (mu / 2 / c) ** (1 / 3)
    m = o['mean']
    say(f"{N} {mu} {c:g} | {N**3*mu*c*c:.3g} | {1/(2*N*c):.2f} | {1.01879*l-0.5:.2f} | "
        f"{m[:, 1].mean():.2f}, {m[:, 2].mean():.2f} ({m[:, 2].std(ddof=1)/np.sqrt(R):.2f}) | "
        f"{o['top'][0][:, T].mean():.2f}, {o['top'][0][:, T].std():.2f} | {sustained(o['top'][1], T, 100).mean():.2f}")
open("out/check5b.txt", "w").write("\n".join(out) + "\n")
