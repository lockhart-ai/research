"""One endogenous extension of the priced ladder. Python 3.10+, NumPy, SciPy.

Run:  python priced_relay.py
      python priced_relay.py --json relay_results.json

This file runs independently of Jared Lockhart's priced_ladder.py.
The original model uses stationary binary signals. Here a consumer of depth
k can also put its oldest retained observation into the next signal. The
population determines the weights of the resulting mixture of lags. Every
consumer still draws from a single rival resource. This is a proposed
ecological rule, not a microscopic accounting of the cost of relaying.

Time and energy units are those of the original demonstration, with
c=d=1/2, e=a=rho=1 and u=c+ed=1. Each depth is the length of a literal
recent-symbol buffer. The available reversible work bound is treated as
yield. The signal law is stationary at each frozen population (fast signal).
No mutation dynamics are assumed. A probe is introduced explicitly.
"""

import argparse
from functools import lru_cache
import json
from pathlib import Path

import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq, root
from scipy.special import entr

LOG2 = np.log(2.0)
COPY = 0.8


@lru_cache(None)
def contexts(m):
    states = np.arange(1 << m)
    bits = (states[:, None] >> np.arange(m)) & 1
    zero = (2 * states) % (1 << m)
    return states, bits, zero


def curve(weights):
    """W_1 through W_m for P(1|past)=(1-sum(weights))/2 + weights @ past.

    Use a dense stationary solve to check the power iteration independently.
    Cost grows exponentially in m. The implementation is for small examples.
    """
    w = np.asarray(weights, dtype=float)
    if (w.ndim != 1 or not 1 <= len(w) <= 9 or not np.isfinite(w).all()
            or min(w) < 0 or sum(w) >= 1):
        raise ValueError("use 1 to 9 nonnegative lag weights with sum below 1")
    m = len(w)
    s, bits, zero = contexts(m)
    p = (1 - w.sum()) / 2 + bits @ w
    matrix = -np.eye(len(s))
    matrix[zero, s] += 1 - p
    matrix[zero + 1, s] += p
    matrix[-1] = 1
    rhs = np.zeros(len(s))
    rhs[-1] = 1
    pi = np.linalg.solve(matrix, rhs)
    if min(pi) < -1e-13 or abs(pi @ p - 0.5) > 1e-10:
        raise ArithmeticError("stationary distribution check failed")
    out = []
    for k in range(1, m + 1):
        context = pi.reshape(-1, 1 << k).sum(axis=0)
        joint1 = (pi * p).reshape(-1, 1 << k).sum(axis=0)
        conditional = joint1 / context
        h = context @ (entr(conditional) + entr(1 - conditional))
        out.append(1 - h / LOG2)
    return np.array(out)


def relay(x):
    """Lag 1 has baseline mass 1. Lag k+1 has mass x_k. Normalize to 0.8."""
    return curve(COPY * np.r_[1.0, x] / (1 + sum(x)))


def rates(x, R, A):
    """Includes one potential invader just above the largest current depth."""
    w = relay(x)
    return A * R * w / np.arange(1, len(w) + 1) - 1


def steady_rates(x, A):
    return rates(x, 1 / (1 + sum(x)), A)


def rhs(t, z, A):
    x = np.exp(z[:-1])
    R = z[-1]
    return np.r_[rates(x, R, A)[:-1], 1 - R * (1 + x.sum())]


def integrate(x, R, A, duration=500):
    """Integrate log densities and the resource from strictly positive seeds."""
    z0 = np.r_[np.log(x), R]
    sol = solve_ivp(rhs, (0, duration), z0, args=(A,), method='LSODA',
                    rtol=2e-10, atol=2e-12)
    if not sol.success:
        raise ArithmeticError(sol.message)
    z = sol.y[:, -1]
    return np.exp(z[:-1]), float(z[-1])


def resident_stability(x, R, A):
    """Largest real part of the resident Jacobian's eigenvalues, excluding probes."""
    z = np.r_[np.log(x), R]
    h = 1e-6
    jac = np.column_stack([(rhs(0, z + h*v, A) - rhs(0, z - h*v, A))/(2*h)
                           for v in np.eye(len(z))])
    return float(max(np.linalg.eigvals(jac).real))


def matched_control(m, winf, A):
    """A pure lag-m comparison with the same full per-symbol work bound.

    Re-equilibrate its depth-m resident before testing depth m+1. Population
    density and resource levels are allowed to respond to the change.
    """
    def objective(weight):
        q = (1 + weight) / 2
        return 1 - (entr(q) + entr(1 - q)) / LOG2 - winf
    w = brentq(objective, 0, 1)
    ctrl = curve(np.r_[np.zeros(m - 1), w, 0.0])
    np.testing.assert_allclose(ctrl[-2:], winf, atol=2e-12)
    R = m / (A * ctrl[-2])
    if R >= 1:
        raise ArithmeticError('depth-m control resident is not viable')
    s = A * R * ctrl[-1] / (m + 1) - 1
    np.testing.assert_allclose(s, -1 / (m + 1), atol=1e-10)
    return float(w), float(s)


def assembly(A):
    """Successively probe depths 1, 2, ... until the first failed invasion."""
    x, R = np.array([], float), 1.0
    rows = []
    for m in range(1, 5):
        prior = rates(x, R, A)[-1]
        y, Rnew = integrate(np.r_[x, 1e-5], R, A)
        if prior <= 0:
            assert y[-1] < 1e-8
            np.testing.assert_allclose(y[:-1], x, rtol=1e-7, atol=1e-8)
            break
        # Independent root of the resident equations, in log abundance.
        fit = root(lambda v: steady_rates(np.exp(v), A)[:-1], np.log(y), tol=1e-10)
        x = np.exp(fit.x)
        R = 1 / (1 + sum(x))
        np.testing.assert_allclose(np.r_[x, R], np.r_[y, Rnew], atol=1e-8, rtol=1e-7)
        g = rates(x, R, A)
        assert max(abs(g[:-1])) < 1e-8
        w = relay(x)
        control_w, control_s = matched_control(m, w[-1], A)
        eigen = resident_stability(x, R, A)
        assert eigen < 0
        rows.append(dict(A=A, residents=m, densities=x.tolist(), R=float(R),
                         work_curve=w.tolist(), full_work=float(w[-1]),
                         excess_bits=float(np.sum(w[-1] - np.r_[0., w[:-1]])),
                         largest_resident_work=float(w[-2]),
                         next_invasion=float(g[-1]), max_resident_eigenvalue=eigen,
                         control_lag_weight=control_w, control_invasion=control_s,
                         total_model_power=float(x @ np.arange(1, m + 1))))
    # Also introduce all four types at once from two initial compositions.
    target = np.pad(x, (0, 4-len(x)))
    for initial in ([0.2]*4, [1e-5]*3 + [0.2]):
        y, r = integrate(initial, 1.0, A, 900)
        np.testing.assert_allclose(np.r_[y, r], np.r_[target, R], atol=1e-7, rtol=1e-7)
    return rows


def threshold(guess):
    """A resident equilibrium with a marginally neutral next type."""
    def conditions(log_values):
        values = np.exp(log_values)
        return steady_rates(values[:-1], values[-1])
    sol = root(conditions, np.log(guess), tol=1e-11)
    if np.max(abs(sol.fun)) > 1e-9:
        raise ArithmeticError('threshold calculation failed')
    return float(np.exp(sol.x[-1]))


def fixed_signal_checks():
    """Independent comparison with the four examples from the original script."""
    laws = {'shallow': [.8], 'lag4': [0, 0, 0, .8],
            'fading': [.413, .206, .103, .052, .026],
            'mixed': [.15, 0, .25, 0, 0, .4]}
    output = {}
    for name, weights in laws.items():
        w = curve(weights)
        A = 20
        depths = np.arange(1, len(w)+1)
        winner = int(np.argmax(w/depths) + 1)
        assert A * w[winner-1] > winner
        # For the top separable survivor, maximize cumulative power minus cost.
        top = int(np.argmax(np.r_[0, A*w-depths]))
        output[name] = dict(W=w.tolist(), rival=winner, separable_top=top)
    assert [row['rival'] for row in output.values()] == [1, 4, 1, 3]
    w = np.array(output['mixed']['W'])
    m1, m2 = w[2]/3, (w[5]-w[2])/3
    r3 = 1 / (80*m1)
    growth_s = (3 + 80*(w[3:]-w[2])) / np.arange(4, 7) - 1
    growth_r = 80 * r3 * w[3:] / np.arange(4, 7) - 1
    output['mixed'].update(
        thresholds=[float(1/m1), float(1/m2)],
        separable_probes_at_80=growth_s.tolist(),
        rival_probes_at_80=growth_r.tolist())
    return output


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--json', type=Path, help='save to a new file')
    args = ap.parse_args()
    fixed = fixed_signal_checks()
    print('mixed static example', fixed['mixed'])
    numbers = [threshold([2.5, 16.5]), threshold([5.5, 7.6, 120])]
    print('relay thresholds for depths 2 and 3', numbers)
    scenarios = {}
    print('A  residents  next_growth  matched_growth   W_full   excess_bits   densities')
    for A in (20, 80, 320, 5000):
        scenarios[A] = assembly(A)
        for row in scenarios[A]:
            print(f"{A:4d}  {row['residents']:d}  {row['next_invasion']:+.6f}  "
                  f"{row['control_invasion']:+.6f}  {row['full_work']:.6f}  "
                  f"{row['excess_bits']:.6f}  {np.round(row['densities'],5)}")
    output = dict(fixed=fixed, thresholds=numbers, scenarios=scenarios)
    if args.json:
        with args.json.open('x', encoding='utf-8') as f:
            json.dump(output, f, indent=2, allow_nan=False)


if __name__ == '__main__':
    main()
