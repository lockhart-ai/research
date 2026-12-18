"""Tests of the mutual information estimators against known answers, at the
sample sizes at which they are used (I001 uses about 2e3 to 3e4 samples per
estimate; see the iteration's analysis scripts).

Run: python3 lib/test_mi.py          (prints a table of bias at each size)
     python3 -m pytest lib/test_mi.py
"""
import numpy as np
from mi import mi_dc, mi_dd, mi_binned, perm_floor, h2, markov_self_information

SIZES = (2000, 8000, 30000)


def true_mi_gauss(mu, p1=0.5):
    """I(X;Y) for Y ~ Bernoulli(p1), X | Y ~ N(+-mu/2, 1), by quadrature."""
    x = np.linspace(-12, 12, 200001)
    f0 = np.exp(-(x + mu / 2) ** 2 / 2) / np.sqrt(2 * np.pi)
    f1 = np.exp(-(x - mu / 2) ** 2 / 2) / np.sqrt(2 * np.pi)
    f = (1 - p1) * f0 + p1 * f1
    post = p1 * f1 / np.maximum(f, 1e-300)
    return float(h2(p1) - np.trapezoid(f * h2(post), x))


def sample_gauss(n, mu, d, rng, p1=0.5, warp=False):
    y = (rng.random(n) < p1).astype(int)
    x = rng.standard_normal((n, d))
    x[:, 0] += (y - 0.5) * mu
    if warp:                       # invertible distortions: MI must not change
        x[:, 0] = np.exp(x[:, 0])
        if d > 1:
            x[:, 1] = x[:, 1] ** 3
    return x, y


def bias_table(reps=8):
    rows = []
    for n in SIZES:
        for d in (1, 4):
            for mu in (0.0, 0.5, 1.0, 2.0, 4.0):
                truth = true_mi_gauss(mu)
                est = [mi_dc(*sample_gauss(n, mu, d, np.random.default_rng(1000 * r + n + d), warp=True)) for r in range(reps)]
                rows.append((n, d, mu, truth, float(np.mean(est)), float(np.std(est))))
    return rows


def test_mi_dc_known_answers():
    """Measured behaviour of the nearest-neighbour estimator (see the table
    printed by running this file):

    - true MI up to 0.5 bits: |bias| below 0.02 bits in d = 1 and below 0.03
      bits in d = 4 (one informative coordinate, three irrelevant), at every
      size used;
    - true MI near 0.9 bits in d = 4: the estimate is LOW, by about 0.09 bits
      at n = 2000, 0.05 at n = 8000 and 0.02 at n = 30000. Estimates near the
      one-bit ceiling in four dimensions are therefore conservative, and
      comparisons between two such estimates need the one-dimensional
      cross-check (mi_binned or mi_dc on single descriptors)."""
    low_bias_bound = {2000: 0.11, 8000: 0.07, 30000: 0.035}
    for n, d, mu, truth, mean, sd in bias_table(reps=4):
        bias = mean - truth
        if truth < 0.6 or d == 1:
            tol = 0.02 if d == 1 else 0.03
            assert abs(bias) < tol + 2 * sd / 2, (n, d, mu, truth, mean, sd)
        else:
            assert -low_bias_bound[n] < bias < 0.01, (n, d, mu, truth, mean, sd)


def test_mi_dc_unbalanced_and_multiclass():
    rng = np.random.default_rng(5)
    n = 8000
    x, y = sample_gauss(n, 2.0, 2, rng, p1=0.2)
    assert abs(mi_dc(x, y) - true_mi_gauss(2.0, 0.2)) < 0.03
    # three well separated classes: I = H(Y) = log2(3)
    y3 = rng.integers(0, 3, n)
    x3 = rng.standard_normal((n, 2)) * 0.05 + y3[:, None] * 10.0
    assert abs(mi_dc(x3, y3) - np.log2(3)) < 0.02


def test_independent_is_inside_surrogate_floor():
    """For independent data the estimate is indistinguishable from the
    permutation floor: it lies within four standard deviations of the
    surrogate mean, and the surrogate mean is itself near zero. (The spread
    of a single estimate at n = 2000, d = 4 is about 0.02 bits.)"""
    for n in SIZES[:2]:
        rng = np.random.default_rng(n)
        x, y = sample_gauss(n, 0.0, 4, rng)
        est = mi_dc(x, y)
        fl = perm_floor(x, y, n_perm=20, seed=1)
        assert abs(fl.mean()) < 0.015
        assert abs(est - fl.mean()) < 4 * fl.std()


def test_mi_dd_and_binned():
    rng = np.random.default_rng(3)
    n = 8000
    # binary symmetric channel with flip probability 0.1: I = 1 - h2(0.1)
    a = rng.integers(0, 2, n)
    b = np.where(rng.random(n) < 0.1, 1 - a, a)
    assert abs(mi_dd(a, b) - (1 - h2(0.1))) < 0.02
    assert abs(mi_dd(a, rng.integers(0, 2, n))) < 0.002
    x, y = sample_gauss(n, 2.0, 1, rng)
    # binning loses a little information; it must sit just below the truth
    t = true_mi_gauss(2.0)
    assert t - 0.05 < mi_binned(x[:, 0], y, bins=8) < t + 0.01


def test_markov_self_information():
    # simulate the chain and compare plug-in with the closed form
    rng = np.random.default_rng(11)
    n, p = 200000, 0.9
    flips = rng.random(n) >= p
    s = (np.cumsum(flips) + rng.integers(0, 2)) % 2
    for lag in (1, 2, 4):
        assert abs(mi_dd(s[:-lag], s[lag:]) - markov_self_information(p, lag)) < 0.01
    assert markov_self_information(0.5, 1) == 0.0


if __name__ == "__main__":
    print("    n  d   mu   truth    mean     sd    bias")
    for n, d, mu, truth, mean, sd in bias_table():
        print(f"{n:6d} {d:2d} {mu:4.1f} {truth:7.4f} {mean:7.4f} {sd:6.4f} {mean - truth:+7.4f}")
    test_mi_dc_known_answers(); test_mi_dc_unbalanced_and_multiclass()
    test_independent_is_inside_surrogate_floor(); test_mi_dd_and_binned(); test_markov_self_information()
    print("mi: all tests passed")
