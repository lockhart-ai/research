"""Check 2b. Exact statements of R2 with many replicates: the variance of
the cloud's centre grows by mu per generation once the internal variance
has settled, and E[V_t] = mu (N - 1)(1 - (1 - 1/N)^t). N = 100, mu = 0.1.
Two independent runs are reported, because the first (seed 5, 6,000
replicates) sat 2 to 4 standard errors below the exact variance at late
times; the second (seed 21, 14,000 replicates) was run to see whether that
was a defect or a fluctuation. Values at successive times share replicates
and are correlated. Standard errors of the centre's rate use the sample
kurtosis. Runtime about 45 s.
"""
import numpy as np
from common import simulate_wf

N, mu = 100, 0.1
L = 90; T = 8 * N
out = []
for seed, R in [(5, 6000), (21, 14000)]:
    rng = np.random.default_rng(seed)
    o = simulate_wf(N, mu, T, R, L, reflect=False, start=L // 2, ks=(1,), rng=rng,
                    record_moments=True, recenter=True, moment_stride=N)
    m = o['mean']
    out.append(f"seed {seed}, {R} replicates")
    for a, b in [(4, 8), (4, 5), (2, 8)]:
        d = m[:, b] - m[:, a]; v = d.var(); k = ((d - d.mean()) ** 4).mean() / v ** 2
        out.append(f"  centre displacement from t={a}N to {b}N: variance / (mu * elapsed) = {v/(mu*(b-a)*N):.3f} +- {v/(mu*(b-a)*N)*np.sqrt((k-1)/R):.3f}")
    v = o['var']
    out.append("  E[V_t]/(mu(N-1)) at t = 0, N, ..., 8N: simulated " + " ".join(f"{x:.3f}" for x in v.mean(0) / (mu * (N - 1))))
    out.append("                                        s.e.      " + " ".join(f"{x:.3f}" for x in v.std(0) / np.sqrt(R) / (mu * (N - 1))))
    out.append("                                        exact     " + " ".join(f"{x:.3f}" for x in 1 - (1 - 1 / N) ** (np.arange(9) * N)))
print("\n".join(out)); open("out/check2b.txt", "w").write("\n".join(out) + "\n")
