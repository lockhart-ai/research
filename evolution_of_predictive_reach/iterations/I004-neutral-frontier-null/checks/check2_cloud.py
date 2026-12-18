"""Check 2. Result R2 (theory section 3): the neutral cloud without a lower
bound. (i) stationary mean internal variance = mu (N - 1) (exact);
(ii) variance of the centre grows by mu per generation (exact at
stationarity); (iii) the half-width (maximum minus mean) is a random
multiple h of sqrt(N mu); h is measured here for N mu from 0.1 to 1000.
Seed 1002. Runtime about 2 minutes.
"""
import numpy as np
from common import simulate_wf

rng = np.random.default_rng(1002)
rows = []
hdr = ("N mu theta | var/(mu(N-1)) se | centre var rate/mu se | h1 mean sd q05 q95 | h5 mean sd | "
       "lower h1 mean | skew mean sd")
print(hdr)
cfg = [(100, 0.001, 2000), (100, 0.01, 1000), (100, 0.1, 600), (100, 1.0, 400),
       (1000, 0.0001, 300), (1000, 0.001, 200), (1000, 0.01, 150), (1000, 0.1, 100), (1000, 1.0, 60),
       (10000, 0.001, 40), (10000, 0.01, 30), (10000, 0.1, 16)]
for (N, mu, R) in cfg:
    th = N * mu
    L = int(16 * np.sqrt(th) + 40)
    T = 8 * N
    stride = max(1, N // 10)
    o = simulate_wf(N, mu, T, R, L, reflect=False, start=L // 2, ks=(1, 5), rng=rng,
                    record_moments=True, recenter=True, moment_stride=stride)
    js = np.arange(4 * N // stride, T // stride + 1)          # after 4N generations
    ts = js * stride
    var = o['var'][:, js]; mean = o['mean'][:, js]; skew = o['skew'][:, js]
    v_ratio = var.mean() / (mu * (N - 1)); v_se = var.mean(1).std(ddof=1) / np.sqrt(R) / (mu * (N - 1))
    disp = o['mean'][:, T // stride] - o['mean'][:, 4 * N // stride]
    c_rate = disp.var(ddof=1) / (mu * 4 * N); c_se = c_rate * np.sqrt(2.0 / (R - 1))
    h1 = (o['top'][0][:, ts] - mean) / np.sqrt(th)
    h5 = (o['top'][1][:, ts] - mean) / np.sqrt(th)
    l1 = (mean - o['bot'][0][:, ts]) / np.sqrt(th)
    row = (N, mu, th, v_ratio, v_se, c_rate, c_se, h1.mean(), h1.std(), np.quantile(h1, .05), np.quantile(h1, .95),
           h5.mean(), h5.std(), l1.mean(), skew.mean(), skew.std())
    rows.append(row)
    print("%d %g %g | %.3f %.3f | %.3f %.3f | %.3f %.3f %.3f %.3f | %.3f %.3f | %.3f | %+.3f %.3f" % row, flush=True)
np.savetxt("out/check2.txt", np.array(rows), header=hdr, fmt="%.5g")
