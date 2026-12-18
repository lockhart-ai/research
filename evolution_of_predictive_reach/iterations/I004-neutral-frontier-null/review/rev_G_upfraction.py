"""Reviewer check G. Size of the up-fraction test (report, 'Supplement').
Under null (a) the line of descent of an individual drawn at random is
exactly the walk Y, so the size of the test can be measured on single walks
with many replicates. Count steps taken from capacity >= 1; reject when
P(Binomial(n, 1/2) >= ups) <= 0.05. Nominal 0.05. The theorist's estimate
(0.03 to 0.05) rests on 300 runs. Seed 4007.
"""
import numpy as np
from scipy.stats import binom

rng = np.random.default_rng(4007)
out = []
def say(s):
    print(s, flush=True); out.append(s)
R = 200000
say("mu  t  mu*t | counted steps mean | up-fraction (pooled) | rejection rate (s.e.) | same, counting only steps taken from capacity >= 3")
for (mu, t) in [(0.1, 30), (0.1, 100), (0.1, 300), (0.1, 1000), (0.1, 5000), (0.5, 2000), (0.01, 3000)]:
    x = np.zeros(R, dtype=np.int32); U = np.zeros(R, dtype=np.int32); D = np.zeros(R, dtype=np.int32)
    U3 = np.zeros(R, dtype=np.int32); D3 = np.zeros(R, dtype=np.int32)
    for _ in range(t):
        r = rng.random(R)
        up = r < mu / 2; dn = (r >= mu / 2) & (r < mu) & (x >= 1)
        c1 = x >= 1; c3 = x >= 3
        U += up & c1; D += dn; U3 += up & c3; D3 += dn & c3
        x += up; x -= dn
    n = U + D; rej = (binom.sf(U - 1, n, 0.5) <= 0.05) & (n > 0)
    n3 = U3 + D3; rej3 = (binom.sf(U3 - 1, n3, 0.5) <= 0.05) & (n3 > 0)
    say(f"{mu} {t} {mu*t:g} | {n.mean():.1f} | {U.sum()/max(1,n.sum()):.4f} | {rej.mean():.4f} ({np.sqrt(rej.mean()*(1-rej.mean())/R):.4f}) | {rej3.mean():.4f}")
open("out/rev_G.txt", "w").write("\n".join(out) + "\n")
