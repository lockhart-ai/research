"""Review I001, check 5: known-answer test of mi_dc at the sample sizes, class
balances and near-ceiling values at which the report compares the shares
f_0 = I(X; Y_0)/H(Y_0) of pulses, gap windows and patches (T4):
    sub   n = 11600, P(Y=1) = 0.87, f_0 about 0.89
    gap   n = 11300, P(Y=1) = 0.76, f_0 about 0.90
    patch n =  3850, P(Y=1) = 0.71, f_0 about 0.95
The builder's tests cover balanced classes with one informative coordinate
(plus one unbalanced case in two dimensions far from the ceiling). Here X is
four-dimensional Gaussian, class means separated by mu along one coordinate
('one') or along the diagonal ('spread'), and mu is chosen so that the true
share is 0.90 or 0.95. Independent samples.
"""
import numpy as np
from scipy.optimize import brentq
from rev_common import mi_dc, h2


def true_mi(mu, p1):
    x = np.linspace(-14, 14, 200001)
    f0 = np.exp(-(x + mu / 2) ** 2 / 2) / np.sqrt(2 * np.pi); f1 = np.exp(-(x - mu / 2) ** 2 / 2) / np.sqrt(2 * np.pi)
    f = (1 - p1) * f0 + p1 * f1
    return float(h2(p1) - np.trapezoid(f * h2(p1 * f1 / np.maximum(f, 1e-300)), x))


print("| case | n | P(Y=1) | layout | true share | estimated share, mean (s.d.) over 6 | bias in share | bias in bits |")
print("| --- | --- | --- | --- | --- | --- | --- | --- |")
for case, n, p1 in (("sub", 11600, 0.87), ("gap", 11300, 0.76), ("patch", 3850, 0.71)):
    H = float(h2(p1))
    for share in (0.90, 0.95):
        mu = brentq(lambda m: true_mi(m, p1) / H - share, 0.5, 12)
        for layout in ("one", "spread"):
            est = []
            for r in range(6):
                rng = np.random.default_rng(100 * r + n)
                y = (rng.random(n) < p1).astype(int)
                x = rng.standard_normal((n, 4))
                if layout == "one":
                    x[:, 0] += (y - 0.5) * mu
                else:
                    x += ((y - 0.5) * mu / 2)[:, None]
                est.append(mi_dc(x, y) / (float(h2(y.mean()))))
            est = np.array(est)
            print(f"| {case} | {n} | {p1} | {layout} | {share:.2f} | {est.mean():.3f} ({est.std(ddof=1):.3f}) | {est.mean() - share:+.3f} | {(est.mean() - share) * H:+.3f} |", flush=True)
