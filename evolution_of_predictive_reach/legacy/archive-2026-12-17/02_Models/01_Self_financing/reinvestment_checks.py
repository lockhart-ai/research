"""Independent checks of J. Lockhart's July 2026 manuscript on self-financing
predictive information, especially sections 6.1-6.6 and table 1.

Run with Python 3.10+ after installing numpy and scipy. No author code required.
    python reinvestment_checks.py
    python reinvestment_checks.py --csv controls.csv

The two controls and the empty-start calculation are additional tests.
Units are the manuscript's beta = nu = 1. All slow results use its mean-power
rule. They do not simulate a finite work account or a growing population.
"""

import argparse
import csv
from math import exp, log
from pathlib import Path

import numpy as np
from scipy.optimize import brentq, minimize_scalar

N = 200
ERROR = DELTA = 0.05
L = 100
A = 1 / L
GAMMA = 300.0
LOSS = 0.0025


def entropy(p):
    return -p * log(p) - (1 - p) * log(1 - p)


Q_SLOT = log(2) - entropy(ERROR + DELTA - 2 * ERROR * DELTA)
AR = L * Q_SLOT
ER = 0.8 * AR
ETH = 0.6 * ER
AG = 0.5 * ER


def cycle(flip, stages=512, relaxation=8.0):
    """Mean and variance of work for one independently initialized cycle.

    State is the mismatch bit. The initial quench and matching quench are
    consecutive with no intervening relaxation, so their work telescopes.
    Track a probability and two unnormalized work moments for each state.
    """
    e = ERROR
    f = e + flip * (1 - 2 * e)

    def energies(mismatch):
        return -np.log([1 - mismatch, mismatch])

    prob = np.array([[1 - e], [e]]) * [[1 - flip, flip], [flip, 1 - flip]]
    work = energies(f)[None, :] - energies(e)[:, None]
    p, u, v = [(prob * work**j).sum(axis=0) for j in (0, 1, 2)]
    path = np.linspace(f, e, stages + 1)
    keep = exp(-relaxation)
    for x, y in zip(path[:-1], path[1:]):
        dw = energies(y) - energies(x)
        v += 2 * u * dw + p * dw**2
        u += p * dw
        kernel = keep * np.eye(2) + (1 - keep) * np.array([[1 - y, y]] * 2)
        p, u, v = p @ kernel, u @ kernel, v @ kernel
    return float(u.sum()), float(v.sum() - u.sum() ** 2)


def stationary(i, j, forward, reverse):
    """Positive elimination for the stationary law of the banded continuous-time chain.

    Indices are 2*n+r. No edge spans more than two indices. Eliminate the
    highest state, redistribute incoming rates according to its exit
    probabilities, then recover its stationary weight by balance. Keeping
    off-diagonal rates separate avoids subtracting nearly equal numbers.
    """
    size = 2 * (N + 1)
    rates = np.zeros((size, 5))
    assert np.all((abs(i - j) <= 2) & (i != j))
    np.add.at(rates, (i, 2 + j - i), forward)
    np.add.at(rates, (j, 2 + i - j), reverse)
    ratios = np.zeros((size, 2))
    for k in range(size - 1, 1, -1):
        to_two, to_one = rates[k, 0], rates[k, 1]
        out = to_one + to_two
        ratios[k, 0] = rates[k - 1, 3] / out
        ratios[k, 1] = rates[k - 2, 4] / out
        rates[k - 1, 1] += ratios[k, 0] * to_two
        rates[k - 2, 3] += ratios[k, 1] * to_one
    p = np.ones(size)
    p[1] = rates[0, 3] / rates[1, 1]
    for k in range(2, size):
        p[k] = ratios[k, 0] * p[k - 1] + ratios[k, 1] * p[k - 2]
    p /= p.sum()
    net = p[i] * forward - p[j] * reverse
    imbalance = np.bincount(j, net, minlength=size) - np.bincount(i, net, minlength=size)
    if np.max(abs(imbalance)) > 2e-11 or not np.all(np.isfinite(p)):
        raise ArithmeticError('stationarity check failed')
    return p


def network(eta=0.5, loss=LOSS, supply=None):
    """Solve table 1 using explicit reverse rates from equations (47)-(48).

    supply=None gives a*n. A constant replaces a*n in both directions
    (including at n=0), keeping the return affinity unchanged when positive.
    supply=0 removes the return edge in both directions.
    """
    n = np.arange(N + 1)
    empty = 2 * n
    full = empty + 1
    rate = A * n if supply is None else np.full(N + 1, supply, dtype=float)
    build = GAMMA * eta
    copy = GAMMA * (1 - eta) * np.ones(N + 1)
    failed = build * n / N
    edges = {
        'return': (empty, full, rate, rate * exp(ER - AR)),
        'build': (full[:-1], empty[1:], build * (N - n[:-1]) / N,
                  build * n[1:] / N * exp(ETH - ER)),
        'failed': (full, empty, failed, failed * exp(-ER)),
        'copy': (full, empty, copy, copy * exp(AG - ER)),
    }
    for name, z in [('loss0', empty), ('loss1', full)]:
        edges[name] = (z[1:], z[:-1], loss * n[1:], loss * (N - n[:-1]) * exp(-ETH))
    p = stationary(*map(np.concatenate, zip(*edges.values())))
    currents = {key: float(p[i] @ f - p[j] @ r) for key, (i, j, f, r) in edges.items()}
    jr, jb, jf, jc, loss0, loss1 = currents.values()
    assert abs(jr - jb - jf - jc) < 1e-10 and abs(jb - loss0 - loss1) < 1e-10
    by_count = p[empty] + p[full]
    mean = float(by_count @ n)
    return dict(mean_n=mean, power=AG * jc, prob_zero=float(by_count[0]),
                conditional_n=mean / float(sum(by_count[1:])),
                accepted=jr, dissipated=AR * jr - AG * jc, currents=currents)


def first_seed(eta=0.5):
    """First hit of n=1 from (0,0), allowing arbitrarily many failed starts.

    d is reverse loss from either unseeded state, b is reverse copy from
    (0,0), g is build and c forward copy from (1,0). A return cannot fire
    at n=0 in the paper's network. Solve for absorption via build and time.
    """
    d = LOSS * N * exp(-ETH)
    b = GAMMA * (1 - eta) * exp(AG - ER)
    g, c = GAMMA * eta, GAMMA * (1 - eta)
    minus_transient = np.array([[b + d, -b], [-c, g + c + d]])
    answers = np.linalg.solve(minus_transient, [[0, 1], [g, 1]])
    return dict(reverse_loss_rate=d, reverse_copy_rate=b,
                via_reverse_copy_and_build=float(answers[0, 0]),
                expected_time=float(answers[0, 1]))


def peak(loss=LOSS, supply=None):
    """Refine a grid peak and compare the two endpoints explicitly."""
    def power(x):
        return network(x, loss, supply)['power']

    grid = np.linspace(0, 1, 51)
    best = int(np.argmax([power(x) for x in grid]))
    bounds = (grid[max(0, best - 1)], grid[min(len(grid) - 1, best + 1)])
    optimum = minimize_scalar(lambda x: -power(x), bounds=bounds,
                              method='bounded', options={'xatol': 1e-10})
    if not optimum.success:
        raise ArithmeticError('optimization failed')
    return max([(0., power(0)), (1., power(1)), (float(optimum.x), float(-optimum.fun))],
               key=lambda pair: pair[1])


def matched_rate():
    """Match the stationary net accepted packet current at eta=1/2 only."""
    target = network()['accepted']
    return brentq(lambda x: network(supply=x)['accepted'] - target, 0, A * N)


def curves(fixed, steps=400):
    for eta in np.linspace(0, 1, steps + 1):
        feedback = network(eta)
        external = network(eta, supply=fixed)
        yield (eta, feedback['power'], external['power'], feedback['mean_n'],
               external['mean_n'], feedback['accepted'], external['accepted'],
               feedback['prob_zero'], feedback['conditional_n'])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--csv', type=Path, help='optional new file for the two curves')
    args = parser.parse_args()
    cp, var = cycle(DELTA)
    cn, _ = cycle(0.5)
    print('q per slot, predictive cost, nuisance cost, difference, variance')
    print(Q_SLOT, cp, cn, cn - cp, var)
    ref = network()
    print('reference', ref)
    print('near threshold at eta=0.3', network(0.30))
    off = network(supply=0)
    print('return disabled', off)
    print('empty start', first_seed())
    fixed = matched_rate()
    print('fixed rate and control at eta=0.5', fixed, network(supply=fixed))
    print('fixed supply optimum (eta, power)', peak(supply=fixed))
    print('R_info, predicted eta, finite eta, peak power')
    for r_info in (2.25, 4, 6.25, 9, 16):
        eta, power = peak(A / r_info)
        print(r_info, r_info**-0.5, eta, power)
        if r_info == 4:
            assert abs(eta - 0.50409) < 5e-6
            print('percent gain over eta=0.5', (power / ref['power'] - 1) * 100)
    assert abs(cn - cp - 0.380456873) < 1e-9
    assert abs(var - 0.281373266) < 1e-9
    assert abs(ref['mean_n'] - 98.5190) < 5e-5
    assert abs(ref['power'] - 7.44948) < 5e-6
    assert abs(network(supply=fixed)['accepted'] - ref['accepted']) < 1e-11
    if args.csv:
        with args.csv.open('x', newline='', encoding='utf-8') as handle:
            writer = csv.writer(handle)
            writer.writerow(['eta', 'feedback_power', 'external_power', 'feedback_mean_n',
                             'external_mean_n', 'feedback_net_packets', 'external_net_packets',
                             'feedback_prob_zero', 'feedback_mean_n_given_positive'])
            writer.writerows(curves(fixed))


if __name__ == '__main__':
    main()
