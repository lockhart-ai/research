"""Nested, renewable power sources and costly memory. Independent calculations.

Python 3.10+ with NumPy and SciPy. Run "python ladder_checks.py" for the
examples, equilibrium tests and Monte Carlo checks. Use --trials to change
the number of random orderings. No input files or network calls are needed.

Conventions: arrays start at 0, ecological types are labelled 1 through K.
x[k-1] is the density with k memory units. p[j-1] is the current power per
eligible consumer from source j. S is its unconsumed value. All eligible
types have equal uptake. Growth is signed, with upkeep c per memory unit,
copy energy e per unit and turnover d. All types are initially available.
The finite equilibrium has no persistent mutation flow. This is an
ecological model with an assumed access rule, not a microscopic engine.
"""

import argparse
from itertools import permutations

import numpy as np
from scipy.integrate import solve_ivp


def pool(supply):
    """Yield (total power, number of rungs) for decreasing block averages."""
    blocks = []
    for value in supply:
        total, count = float(value), 1
        while blocks and blocks[-1][0] * count <= total * blocks[-1][1]:
            left, length = blocks.pop()
            total += left
            count += length
        blocks.append((total, count))
    return blocks


def equilibrium(supply, c=0.5, e=1.0, d=0.5, rho=1.0, a=1.0):
    """Return equilibrium densities, realized power per slot and growth rates.

    Constraints are positive S, e, a, rho, nonnegative c, d and c+e*d > 0.
    The construction includes sources below the cost threshold and ties.
    """
    s = np.asarray(supply, dtype=float)
    threshold = c + e * d
    if (s.ndim != 1 or not s.size or not np.isfinite(s).all() or min(s) <= 0
            or min(e, a, rho, threshold) <= 0 or min(c, d) < 0):
        raise ValueError("expected a vector of positive supplies and valid rates")
    averages = np.array([value / count for value, count in pool(s) for _ in range(count)])
    tail = rho / a * np.maximum(averages / threshold - 1, 0)
    x = -np.diff(tail, append=0.0)
    p = s / (1 + (a / rho) * tail)
    g = np.cumsum(p - threshold) / (e * np.arange(1, len(s) + 1))
    return x, p, g


def dynamics(supply, t_end=500, c=0.5, e=1.0, d=0.5, rho=1.0, a=1.0):
    """Direct integration of the full x,p equations from positive densities.

    Integrating log(x) maintains positivity numerically. No equilibrium
    calculation is used in the integration. Near a tie, convergence can
    be slow. A finite-time density is not a mathematical persistence test.
    """
    s = np.array(supply, dtype=float)
    k = np.arange(1, s.size + 1)

    def derivative(t, z):
        x, p = np.exp(z[:s.size]), z[s.size:]
        g = (np.cumsum(p) - c * k) / (e * k) - d
        loads = np.cumsum(x[::-1])[::-1]
        return np.r_[g, rho * (s - p) - a * p * loads]

    init = np.r_[np.log(0.2) * np.ones_like(s), s]
    result = solve_ivp(derivative, [0, t_end], init, method="LSODA",
                       rtol=2e-10, atol=2e-12)
    if not result.success:
        raise RuntimeError(result.message)
    return np.exp(result.y[:s.size, -1]), result.y[s.size:, -1]


def check_constraints(s, c, e, d, rho, a):
    x, p, g = equilibrium(s, c, e, d, rho, a)
    loads = np.cumsum(x[::-1])[::-1]
    assert np.min(x) >= -1e-11 and np.max(g) < 1e-10
    assert np.max(abs(g * x)) < 1e-10
    assert np.max(abs(rho * (s - p) - a * p * loads)) < 1e-10
    k = np.arange(1, len(s) + 1)
    np.testing.assert_allclose(k @ x * (c + e * d), rho / a * sum(s - p), atol=1e-9)


def harmonic(k):
    return float(sum(1 / i for i in range(1, k + 1)))


def random_order_stats(k, trials, rng):
    # Uniform(1,4) has no ties almost surely, and the threshold is 1.
    counts = np.array([len(pool(rng.uniform(1, 4, k))) for _ in range(trials)])
    return harmonic(k), counts.mean(), counts.std(ddof=1) / np.sqrt(trials)


def check_general_mean():
    # Exact average across all orderings, compared to the above-threshold
    # block formula. Explicitly verify general position using exact arithmetic.
    from itertools import combinations
    from math import comb
    from fractions import Fraction
    values = [n / 1024 for n in (151, 1231, 867, 2161, 448, 1743)]
    k = len(values)
    averages = {Fraction(sum(group)) / j for j in range(1, k + 1)
                for group in combinations(values, j)}
    assert len(averages) == 2**k - 1 and 1 not in averages
    means = [sum(total > count for total, count in pool(order))
             for order in permutations(values)]
    predicted = sum(sum(sum(group) > j for group in combinations(values, j))
                    / (j * comb(k, j)) for j in range(1, k + 1))
    np.testing.assert_allclose(np.mean(means), predicted, atol=1e-12)
    print(f"mixed supplies, all {len(means)} orders: mean {np.mean(means):.6f}, "
          f"prediction {predicted:.6f}")


def main():
    parser = argparse.ArgumentParser(description="Test the nested ladder solution.")
    parser.add_argument("--trials", type=int, default=20000)
    args = parser.parse_args()
    if args.trials < 2:
        parser.error("use at least two trials")
    s = [4, 1.2, 4.4, 1.1, 2.9, 1.5]
    print("supply -> occupied memory sizes, equilibrium densities, integration error")
    for example in (sorted(s, reverse=True), s, sorted(s), [3, 0.5, 2.5], [2, 3], [3, 2]):
        x, p, g = equilibrium(example)
        y, z = dynamics(example, t_end=4000)
        err = max(np.max(abs(x - y)), np.max(abs(p - z)))
        print(example, "->", (np.flatnonzero(x > 1e-10) + 1).tolist(),
              abs(x.round(6)), f"{err:.2e}")
        assert err < 1e-7
    np.testing.assert_allclose(equilibrium([2, 2, 2])[0], [0, 0, 1], atol=1e-12)
    np.testing.assert_allclose(equilibrium([0.4, 0.6, 1.0])[0], 0, atol=1e-12)
    rng = np.random.default_rng(271828)
    for _ in range(1000):
        check_constraints(rng.uniform(0.02, 5, rng.integers(1, 80)),
                          *rng.uniform(0.1, 2, 5))
    print("1,000 random tests of resource balance, growth, and feasibility passed")
    print("k, predicted survivors, Monte Carlo mean, standard error")
    for k in (10, 100, 1000):
        pred, obs, se = random_order_stats(k, args.trials, rng)
        print(f"{k:4d}  {pred:.6f}  {obs:.6f}  {se:.6f}")
    check_general_mean()


if __name__ == "__main__":
    main()
