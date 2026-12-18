"""Tests of `lib/frontier_null.py` against cases with known answers
(README rule 3). Monte Carlo tests use fixed seeds and the sample sizes
shown; tolerances are four standard errors or the stated accuracy.

Run: python3 lib/tests/test_frontier_null.py
     python3 -m pytest lib/tests/test_frontier_null.py
Runtime about 20 s.
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import frontier_null as fn


def test_sustained_max_by_hand():
    snaps = [np.array([0, 0, 1, 3, 5]), np.array([0, 2, 2, 4, 4]), np.array([1, 1, 3, 3, 9, 9])]
    assert fn.kth_largest(snaps[0], 1) == 5 and fn.kth_largest(snaps[0], 2) == 3
    assert fn.sustained_max(snaps, w=0, k=1) == 9          # maximum now
    assert fn.sustained_max(snaps, w=2, k=1) == 4          # min(5, 4, 9)
    assert fn.sustained_max(snaps, w=2, k=2) == 3          # min(3, 4, 9)
    assert fn.sustained_max(snaps, w=1, k=3) == 2          # min(2, 3)
    assert fn.sustained_max(snaps, w=5, k=1, t=1) == 4     # window cut at 0
    mk = np.array([5, 4, 9, 9, 2, 7, 7, 7])
    assert fn.sustained_from_series(mk, 3, 2) == 4
    assert fn.first_passage(mk, 7, 1) == 3 and fn.first_passage(mk, 7, 2) == 7
    assert fn.first_passage(mk, 10, 0) is None


def test_walk_law_known_answers():
    # one wall, symmetric: mean is sqrt(2 mu t / pi) - 1/2 for mu t >> 1
    mu, t = 0.5, 400
    p = fn.walk_law(mu / 2, mu / 2, t)
    assert abs(p.sum() - 1) < 1e-12
    mean = p @ np.arange(p.size)
    assert abs(mean - (math.sqrt(2 * mu * t / math.pi) - 0.5)) < 0.03
    # two walls, symmetric: stationary law is uniform on 0..C
    C = 6
    p = fn.walk_law(0.2, 0.2, 4000, ceiling=C)
    assert p.size == C + 1 and np.allclose(p, 1 / (C + 1), atol=1e-9)
    # two walls inside a longer array: nothing above the ceiling
    p = fn.walk_law(0.3, 0.1, 500, L=20, ceiling=C)
    assert abs(p[:C + 1].sum() - 1) < 1e-12 and np.allclose(p[C + 1:], 0)
    # one wall, biased down: stationary law geometric with ratio up / down
    p = fn.walk_law(0.1, 0.2, 3000, L=80)
    assert np.allclose(p[1:12] / p[:11], 0.5, atol=1e-6)


def test_tail_bound_and_ceiling_check():
    assert fn.tail_bound(100, 1, 0.1, 0.1, 50, 10, 0) == 1.0
    assert fn.tail_bound(100, 1, 0.1, 0.1, 5, 0, 6) == 0.0             # cannot climb 6 in 5 births
    # one step in one generation: P(Y_1 >= 1) = up
    assert abs(fn.tail_bound(10, 2, 0.05, 0.05, 1, 0, 1) - 10 / 2 * 0.05) < 1e-12
    # window: the bound uses the earliest generation of the window
    assert fn.tail_bound(10, 1, 0.01, 0.01, 3, 2, 1) == pytest_approx(10 * 0.01)
    # ceiling: at long times the walk is uniform on 0..C, so P(Y = C) = 1/(C+1)
    assert abs(fn.ceiling_check(1, 1, 0.2, 0.2, 4000, 0, 4) - 0.2) < 1e-6
    assert fn.ceiling_check(1000, 5, 0.05, 0.05, 20, 5, 12) < 1e-6    # far from a ceiling of 12


def pytest_approx(x, tol=1e-12):
    class _A:
        def __eq__(self, other):
            return abs(other - x) < tol
    return _A()


def test_simulator_identity_with_size_history():
    # Known answer (I004, R1): E[number >= x at t] = N_t P(Y_t >= x), for any
    # history of population size. Size doubles, holds, then halves.
    T = 60
    Ns = np.array([20 * 2 ** min(g, 5) for g in range(40)] + [320] * 21)
    Ns[50:] = 160
    up = down = 0.1
    R = 3000
    o = fn.simulate_null(Ns, up, down, T, R, ks=(1, 5), rng=np.random.default_rng(101))
    p = fn.walk_law(up, down, T, L=o['final'].shape[1])
    cnt = o['final'][:, ::-1].cumsum(1)[:, ::-1]
    assert (o['final'].sum(1) == 160).all()
    tl = fn.tail(p)
    lev = np.nonzero((tl > 0.03) & (tl < 0.97))[0]          # levels holding 3 to 97%
    z = (cnt[:, lev].mean(0) - 160 * tl[lev]) / (cnt[:, lev].std(0, ddof=1) / math.sqrt(R))
    assert lev.size >= 5 and np.abs(z).max() < 4, z
    # mean capacity has expectation E[Y_t] at every generation
    EY = p @ np.arange(p.size)
    m = o['mean'][:, T]
    assert abs(m.mean() - EY) < 4 * m.std(ddof=1) / math.sqrt(R)
    # sustained maximum never exceeds the k = 1 maximum, and k = 5 <= k = 1
    assert (o['top'][1] <= o['top'][0]).all()
    assert (fn.sustained_from_series(o['top'][0], T, 10) <= o['top'][0][:, T]).all()


def test_simulator_tail_bound_holds():
    N, up, down, T, R, w, k = 200, 0.05, 0.05, 150, 2000, 10, 5
    o = fn.simulate_null(N, up, down, T, R, ks=(k,), rng=np.random.default_rng(102))
    F = fn.sustained_from_series(o['top'][0], T, w)
    for x in range(1, 12):
        emp = (F >= x).mean()
        b = fn.tail_bound(N, k, up, down, T, w, x)
        assert emp <= b + 4 * math.sqrt(max(emp * (1 - emp), 1e-9) / R), (x, emp, b)


def test_simulator_ceiling():
    C = 5
    o = fn.simulate_null(100, 0.2, 0.2, 1500, 400, ceiling=C, ks=(1,), rng=np.random.default_rng(103))
    assert o['top'].max() <= C and o['final'].shape[1] == C + 1
    # two walls: expected mean capacity tends to C / 2 (uniform line of descent)
    m = o['mean'][:, -1]
    assert abs(m.mean() - C / 2) < 4 * m.std(ddof=1) / math.sqrt(400)


def test_simulator_cost_known_mean():
    # I004 R8: selection-dominated balance, mean = exact 1.263 at mu = 0.1, c = 0.01
    # (Airy form 1.242); finite N = 2000 adds a little (1.28 to 1.29 in check 5).
    o = fn.simulate_null(2000, 0.05, 0.05, 800, 40, cost=0.01, ks=(1,), L=60, rng=np.random.default_rng(104))
    m = o['mean'][:, 400:].mean()
    assert 1.20 < m < 1.36, m


def test_shadows_mechanics():
    rng = np.random.default_rng(105)
    cap = np.array([0, 3, 7])
    sh = fn.Shadows(cap, S=4, up=0.0, down=0.0)
    sh.inherit([2, 2, 0, 1]); sh.vary(rng)
    assert (sh.values == np.array([7, 7, 0, 3])[None, :]).all()
    sh = fn.Shadows(cap, S=3, up=1.0, down=0.0, ceiling=8)
    sh.vary(rng); sh.vary(rng, born=[True, False, True])
    assert (sh.values == np.array([2, 4, 8])[None, :]).all()       # second individual not reborn; third stops at 8
    sh = fn.Shadows(np.array([0, 1]), S=2, up=0.0, down=1.0)
    sh.vary(rng)
    assert (sh.values == 0).all()                                   # floor
    sh = fn.Shadows(cap, S=2, rule=lambda v, rng: v * 2)
    sh.vary(rng)
    assert (sh.values == np.array([0, 6, 14])[None, :]).all()


def test_shadow_rank_and_size():
    assert fn.shadow_rank(5, [1, 2, 3]) == 4
    assert fn.shadow_rank(3, [1, 3, 5]) == 2                        # tie counts against
    assert fn.shadow_pvalue(5, [1, 2, 3]) == 0.25
    assert fn.shadow_pvalue(3, [1, 3, 5]) == 0.75
    # exchangeable draws: P(real above all 19 shadows) <= 1/20, with ties
    rng = np.random.default_rng(106)
    R = 20000
    x = rng.integers(0, 12, size=(R, 20))
    rej = np.mean([fn.shadow_rank(row[0], row[1:]) == 20 for row in x])
    assert rej <= 0.05 + 4 * math.sqrt(0.05 * 0.95 / R)
    x = rng.random((R, 20))                                          # no ties: exactly 1/20
    rej = np.mean([fn.shadow_pvalue(row[0], row[1:]) <= 0.05 for row in x])
    assert abs(rej - 0.05) < 4 * math.sqrt(0.05 * 0.95 / R)


def test_shadow_test_on_simulated_population():
    # End to end: a neutral population with capacity and 19 shadows; the
    # rejection rate of 'F of capacity above every shadow F' is at most 0.05.
    rng = np.random.default_rng(107)
    N, up, down, T, w, k, runs = 40, 0.05, 0.05, 120, 10, 3, 600
    rej = 0
    for _ in range(runs):
        cap = np.zeros(N, dtype=np.int64)
        sh = fn.Shadows(cap, S=19, up=up, down=down)
        snaps, shsnaps = [], []
        for t in range(T + 1):
            if t >= T - w:
                snaps.append(cap.copy()); shsnaps.append(sh.values.copy())
            par = rng.integers(0, N, N)
            cap = cap[par]; sh.inherit(par)
            r = rng.random(N)
            cap = cap + (r < up) - ((r >= up) & (r < up + down) & (cap >= 1))
            sh.vary(rng)
        F = fn.sustained_max(snaps, w, k)
        Fs = [fn.sustained_max([s[j] for s in shsnaps], w, k) for j in range(19)]
        rej += fn.shadow_rank(F, Fs) == 20
    assert rej / runs <= 0.05 + 4 * math.sqrt(0.05 * 0.95 / runs), rej / runs


def test_summed_ranks():
    sup, pmf = fn.summed_rank_null(1, 19)
    assert sup[0] == 1 and sup[-1] == 20 and np.allclose(pmf, 0.05)
    sup, pmf = fn.summed_rank_null(2, 1)                              # two fair coins valued 1, 2
    assert list(sup) == [2, 3, 4] and np.allclose(pmf, [0.25, 0.5, 0.25])
    assert abs(fn.summed_rank_pvalue([2, 2], 1) - 0.25) < 1e-12
    assert abs(fn.summed_rank_pvalue([20], 19) - 0.05) < 1e-12
    assert fn.summed_rank_critical(1, 19) == 20
    # normal approximation as a cross-check for 8 runs: mean 84, variance 8 * 399 / 12
    c = fn.summed_rank_critical(8, 19)
    assert abs(c - (84 + 1.645 * math.sqrt(8 * 399 / 12))) < 2.5
    sup, pmf = fn.summed_rank_null(8, 19)
    assert abs(pmf.sum() - 1) < 1e-12 and pmf[sup >= c].sum() <= 0.05 < pmf[sup >= c - 1].sum()


def test_conventions():
    assert fn.generations(5000, 100) == 50
    assert fn.coalescent_size(100, 2.0) == 50
    assert fn.choose_window() == 20 and fn.choose_window(0.2) == 10
    assert fn.choose_window(0.1, offspring_variance=2.0) == 10
    assert fn.choose_window(0.1, t=100) == 10
    assert abs(fn.p_floor_present(200, 200) - math.erf(1.9 / math.sqrt(2))) < 1e-12


if __name__ == "__main__":
    import time
    t0 = time.time()
    for name, f in sorted(globals().items()):
        if name.startswith("test_"):
            f(); print("ok  ", name, flush=True)
    print(f"all passed in {time.time() - t0:.0f} s")
