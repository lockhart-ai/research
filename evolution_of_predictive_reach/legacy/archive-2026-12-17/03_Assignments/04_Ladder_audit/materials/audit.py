"""Assignment 04. Re-run the sources and audit the three ladders.

The original models are always read from ./source relative to this file.
Use Python without -O so that the checks in the original scripts are active.
"""
from __future__ import annotations

import argparse
from functools import lru_cache
import hashlib
from itertools import permutations, product
import json
from math import log2
import os
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory

for var in ("OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "OMP_NUM_THREADS"):
    os.environ[var] = "1"
if not __debug__ or os.getenv("PYTHONOPTIMIZE", "0") not in ("0", ""):
    raise SystemExit("run without optimization")

import numpy as np
from scipy.integrate import solve_ivp

HERE = Path(__file__).resolve().parent
SOURCE = HERE / "source"
HASH = {
    "ladder_checks.py": "b3f07acc8dbf8ac60c9b4de1cd0daf61a04fa672755ea87706c21e6beec91601",
    "priced_ladder.py": "54f2134769d3ba676be37f44b2eef7bc58d551c673f43f6437519881a4ff4bfb",
    "priced_relay.py": "f3c44e81efd83715dde60f6c083cf5adacdf63fbc4d2579fa3f0b47bcd1380d9",
}
for filename, digest in HASH.items():
    if hashlib.sha256((SOURCE / filename).read_bytes()).hexdigest() != digest:
        raise ValueError("source has changed: " + filename)
sys.path.insert(0, str(SOURCE))
import ladder_checks as nested
import priced_ladder as fixed

A0 = 320
SEED = 1e-5
DURATION = 500
FLOOR = 0.5
B = 1 + 0.1 * log2(0.1) + 0.9 * log2(0.9)


def close(a, b, tol=1e-9):
    np.testing.assert_allclose(a, b, atol=tol, rtol=0)


def rerun_sources():
    """Exercise all original command-line checks, including the random tests."""
    with TemporaryDirectory() as tmp:
        logs = {}
        for name, args in [("ladder_checks.py", []),
                           ("priced_ladder.py", ["fixed.json"]),
                           ("priced_relay.py", ["--json", "relay.json"])]:
            p = subprocess.run([sys.executable, "-B", str(SOURCE / name)] + args,
                               cwd=tmp, check=True, text=True, stdout=subprocess.PIPE)
            logs[name] = p.stdout
        return dict(logs=logs, **{k: json.loads((Path(tmp)/(k + ".json")).read_text())
                                  for k in ("fixed", "relay")})


def support(s):
    """Independent equilibrium by testing every subset. Unit default parameters.

    A positive resident at j imposes sum(p[:j]) == j. Consecutive
    occupied endpoints therefore fix the common load in between.
    """
    s = np.array(s, float)
    n = len(s)
    k = np.arange(1, n+1)
    answers = []
    for mask in range(1 << n):
        ends = [i+1 for i in range(n) if mask & (1 << i)]
        previous = 0
        loads = np.zeros(n)
        for j in ends:
            loads[previous:j] = np.mean(s[previous:j]) - 1
            previous = j
        x = loads - np.r_[loads[1:], 0.]
        if any(x[j-1] <= 1e-11 for j in ends):
            continue
        p = s / (1 + loads)
        g = np.cumsum(p)/k - 1
        if max(g) > 1e-10:
            continue
        close(x*g, 0)
        close(k @ x, np.sum(s-p))
        answers.append(dict(support=ends, x=x, p=p, g=g, power=float(k @ x)))
    assert len(answers) == 1
    return answers[0]


def nested_audit():
    v = [4, 1.2, 4.4, 1.1, 2.9, 1.5]
    cases = [sorted(v, reverse=True), v, sorted(v), [3, .5, 2.5],
             [2, 3], [3, 2], [2, 2, 2], [.4, .6, 1]]
    out = []
    for i, s in enumerate(cases):
        check = support(s)
        for name, values in zip(("x", "p", "g"), nested.equilibrium(s)):
            close(check[name], values)
        if i < 6:
            x, p = nested.dynamics(s, t_end=4000)
            err = max(abs(np.r_[x-check["x"], p-check["p"]]))
            assert err < 1e-8
            check["ode_error"] = err
        out.append(dict(supply=s, **check))
    assert [len(z["support"]) for z in out[:3]] == [6, 4, 1]
    close([z["power"] for z in out[:3]], 9.1)
    # A separate mixed six-value sample used in the original permutation test.
    sample = np.array([151, 1231, 867, 2161, 448, 1743])/1024
    counts = [len(support(order)["support"]) for order in permutations(sample)]
    close(np.mean(counts), 1.45)
    p = np.array([1., .5, 2.5])  # untouched second and third sources
    g = np.cumsum(p)/np.arange(1, 4) - 1
    close(g, [0, -.25, 1/3])
    return dict(cases=out, mixed_permutation_mean=float(np.mean(counts)),
                mixed_permutations=len(counts), after_type_one=g,
                additional_relative_rates_for_3_2=[(2-3)/2, (2-1)/2])


@lru_cache(None)
def histories(m):
    # Chronological tuples. Each row of P appends one new observation.
    states = list(product([0, 1], repeat=m))
    index = {s: i for i, s in enumerate(states)}
    cols = np.array([[index[s[1:] + (b,)] for b in (0, 1)] for s in states])
    return np.array(states), cols


def law(weights, K=4, details=False):
    """Independent stationary distribution and predictive scores.

    Fit all stationarity constraints plus normalization by least squares.
    Group chronological histories by suffix, score by expected log ratio,
    and optionally return full per-context probability tables.
    """
    w = np.array(weights, float)
    m = len(w)
    bits, nxt = histories(m)
    n = len(bits)
    p1 = (1-w.sum())/2 + bits @ w[::-1]
    P = np.zeros((n, n))
    P[np.arange(n), nxt[:, 0]] = 1 - p1
    P[np.arange(n), nxt[:, 1]] = p1
    M = np.vstack([P.T - np.eye(n), np.ones(n)])
    pi = np.linalg.lstsq(M, np.r_[np.zeros(n), 1.], rcond=None)[0]
    joint = np.column_stack([pi*(1-p1), pi*p1])
    if details:
        assert min(pi) > 0
        close(pi @ P, pi)
        close(joint.sum(axis=0), [.5, .5])
    W, tables = [], []
    for k in range(1, min(m, K)+1):
        J = joint.reshape(-1, 2**k, 2).sum(axis=0)
        q = J / J.sum(axis=1, keepdims=True)
        W.append(float((J * np.log2(2*q)).sum()))
        if details:
            tables.append((J, q))
    if K > m:
        W.extend([W[-1]]*(K-m))
        # For the optional cross-law score the caller pads weights to K.
    if details:
        assert max(W) <= B+1e-11 and min(np.diff([0.] + W)) >= -1e-11
        return np.array(W), tables
    return np.array(W)


def fixed_audit(raw):
    out = []
    mixed = "Mostly deep (1, 3, 6)"
    for name, weights in fixed.PROCESSES.items():
        v = [weights.get(lag, 0.) for lag in range(1, max(weights)+1)]
        W, _ = law(v, K=8, details=True)
        direct = 1 - fixed.conditional_entropies(fixed.mtd_process(weights), 8, 8)/np.log(2.)
        close(W, direct[1:], 2e-11)
        close(W, raw["processes"][name]["W"][1:], 5.01e-6)
        cases = []
        for A in ([2, 5, 10, 20, 80, 320, 5000] if name == mixed else [20]):
            S = A*np.diff(np.r_[0., W])
            S[S < 1e-12] = 0.
            ss = support(S)
            # In a one-resource equilibrium each viable k would impose R=k/(A Wk).
            k = np.arange(1, 9)
            valid = A*W > k
            R = np.min(k[valid]/(A*W[valid])) if valid.any() else 1.
            winner = (np.flatnonzero(valid & (abs(R*A*W-k)<1e-10))+1).tolist()
            assert len(winner) <= 1
            xr = fixed.integrate_rival(direct, A, .5, 1., .5)
            xs = fixed.integrate_separable(S, .5, 1., .5)
            assert winner == fixed.survivors(xr) == fixed.predict_rival(direct, A, 1.)
            assert ss["support"] == fixed.survivors(xs) == fixed.predict_separable(S, 1.)
            close(ss["x"], xs, 2e-7)
            close(sum(xr), 1/R-1, 2e-7)
            cases.append(dict(A=A, separable=ss["support"], rival=winner,
                              x_separable=xs, x_rival=xr, R_rival=R))
        out.append(dict(name=name, W=W, cases=cases))
    W = next(z["W"] for z in out if z["name"] == mixed)
    W3, W6 = W[2], W[5]
    q = np.arange(4, 7)
    growth_rival = 3*W[3:6]/(q*W3) - 1
    growth_sep = (3 + 80*(W[3:6]-W3))/q - 1
    assert max(growth_rival)<0 and max(growth_sep[:2])<0<growth_sep[2]
    return dict(signals=out, mixed_thresholds=[3/W3, 3/(W6-W3)],
                rival_from_3=growth_rival, separable_from_3=growth_sep)


def lag_weights(x):
    return .8*np.r_[1., x]/(1+sum(x))


def relay_audit(raw):
    out = {}
    for key, rows in raw["scenarios"].items():
        A = float(key)
        stages = []
        for row in rows:
            x = np.array(row["densities"])
            m = len(x)
            R = 1/(1+x.sum())
            v = lag_weights(x)
            W, _ = law(v, details=True)
            g = A*R*W/np.arange(1,5)-1
            close(R, row["R"])
            close(W[:m+1], row["work_curve"])
            close(g[:m], 0)
            close(g[m], row["next_invasion"])
            close(np.sum(W[-1]-np.r_[0., W[:-1]]), row["excess_bits"])
            ctrl = law([0.]*(m-1) + [row["control_lag_weight"]])
            close(ctrl[m-1:], W[-1])
            close(row["control_invasion"], -1/(m+1))
            P = np.arange(1,m+1) @ x
            close(P, A*R*(x @ W[:m]))
            close(P, row["total_model_power"])
            assert P < A*B-1 and W[m-1] < B
            stages.append(dict(lag_weights=v, x=x, R=R, W=W, g=g, P=P,
                               relative_2_1=g[1]-g[0], relative_3_2=g[2]-g[1],
                               excess=row["excess_bits"], model_control=row["control_invasion"],
                               extra_next_net=A*R*(W[m]-W[m-1])-1))
        out[key] = stages
    assert [len(out[str(a)]) for a in (20,80,320,5000)] == [2,2,3,3]
    return out


def common_panel(stages):
    # Test all buffers on identical laws. Separately transfer each ideal
    # probability table unchanged from its own assembly stage.
    laws = [np.array([.8])] + [s["lag_weights"] for s in stages]
    panels = [law(np.pad(v,(0,4-len(v))), details=True) for v in laws]
    out = []
    for i, (W, tables) in enumerate(panels):
        transfer = []
        for k in range(1,4):
            J = tables[k-1][0]
            trained = panels[k][1][k-1][1]
            score = np.sum(J*np.log2(2*trained))
            assert score <= W[k-1]+1e-10
            if k == i:
                close(score, W[k-1])
            transfer.append(score)
        out.append(dict(law=i, W=W, native_tables=transfer, gain_2_1=W[1]-W[0],
                        gain_3_2=W[2]-W[1], gain_4_3=W[3]-W[2]))
    return out


def segment(x0, R, introduce, A=A0, frozen=None):
    """One original duration in log x and log R, with exact zeros omitted.

    frozen=None means the original live relay. Otherwise pass the constant
    work curve of a stationary law and integrate the original one-pool model.
    """
    x = np.array(x0, float)
    assert x[introduce-1] == 0
    x[introduce-1] = SEED
    idx = np.flatnonzero(x)
    k = idx+1
    m = int(max(k))

    def W_of(density):
        if frozen is not None:
            return np.asarray(frozen)
        return law(lag_weights(density[:m]))

    def unpack(z):
        d = np.zeros(4)
        d[idx] = np.exp(z[:-1])
        return d, np.exp(z[-1])

    def rhs(t, z):
        d, r = unpack(z)
        return np.r_[A*r*W_of(d)[idx]/k-1, 1/r-1-d.sum()]

    sol = solve_ivp(rhs, (0, DURATION), np.log(np.r_[x[idx], R]), method="BDF",
                    rtol=2e-9, atol=2e-11, t_eval=range(DURATION-99, DURATION+1))
    if not sol.success:
        raise ArithmeticError(sol.message)
    tail = [unpack(z) for z in sol.y.T]
    X = np.array([d for d, _ in tail])
    d, r = tail[-1]
    active = np.flatnonzero(X.min(axis=0) >= FLOOR)
    assert len(active)>0
    j = int(active[-1])
    scores = [W_of(t)[j] for t, _ in tail]
    W = W_of(d)
    g = A*r*W/np.arange(1,5)-1
    P = d @ np.arange(1,5)
    close(d*g, 0, 2e-6)
    close(r*(1+d.sum()), 1., 2e-7)
    close(A*r*(d @ W), P, 3e-6)
    close(scores, W[j], 2e-7)
    return dict(probe=introduce, x=d, R=r, W=W, g=g, P=P,
                active=(active+1).tolist(), floor_x=X.min(axis=0),
                max_x=X.max(axis=0), frontier=W[j], frontier_min=min(scores),
                frontier_max=max(scores))


def branches(stages, panel):
    """Same candidate sequence and elapsed time, clamp after 0, 1 or 2 stages."""
    out = {}
    for cut in (3,0,1,2):
        rows = []
        x, R = np.zeros(4), 1.
        for i in range(1,5):
            W = None if cut==3 or i<=cut else panel[cut]["W"]
            seg = segment(x, R, i, frozen=W)
            if W is None:
                base = stages[min(i,3)-1]
                close(seg["x"], np.pad(base["x"],(0,4-len(base["x"]))), 2e-6)
                close(seg["R"], base["R"], 1e-7)
            x, R = seg["x"], seg["R"]
            rows.append(seg)
        if cut<3:
            # Analytic fixed-signal endpoint. Index cut is depth cut+1.
            efficiency = panel[cut]["W"]/np.arange(1,5)
            assert np.argmax(efficiency)==cut
            close(rows[-1]["P"], A0*panel[cut]["W"][cut]-(cut+1), 3e-6)
            assert rows[-1]["active"]==[cut+1]
        out["live" if cut==3 else f"freeze_{cut}"] = rows
    return out


def bypass(stages, A):
    """Remove the depth-2 introduction, then restore it after depth 3."""
    one = stages[0]
    x = np.r_[one["x"], 0., 0., 0.]
    first = segment(x, one["R"], 3, A)
    second = segment(first["x"], first["R"], 2, A)
    last = stages[-1]["x"]
    close(second["x"], np.pad(last, (0,4-len(last))), 3e-6)
    return [first, second]


def run():
    raw = rerun_sources()
    eco = nested_audit()
    signals = fixed_audit(raw["fixed"])
    replay = relay_audit(raw["relay"])
    mixed = raw["relay"]["fixed"]["mixed"]
    for name, key in [("mixed_thresholds", "thresholds"),
                      ("rival_from_3", "rival_probes_at_80"),
                      ("separable_from_3", "separable_probes_at_80")]:
        close(signals[name], mixed[key])
    stages = replay[str(A0)]
    panel = common_panel(stages)
    forks = branches(stages, panel)
    skip = {str(A): bypass(replay[str(A)], A) for A in (80,320)}
    return dict(B=B, source=raw, nested=eco, fixed=signals, relay=replay,
                common=panel, branches=forks, bypass=skip)


def encode(obj):
    if isinstance(obj, np.ndarray):
        return obj.tolist()
    if isinstance(obj, np.generic):
        return obj.item()
    raise TypeError(type(obj))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path,
                        help="optional path for fresh JSON (exclusive create)")
    args = parser.parse_args()
    results = run()
    if args.output:
        with args.output.open("x", encoding="utf8") as fp:
            json.dump(results, fp, default=encode, indent=2, allow_nan=False)
            fp.write("\n")
    for key, data in results["branches"].items():
        z = data[-1]
        print(f"{key:9} sustained {str(z['active']):11} "
              f"W={z['frontier']:.6f}, P={z['P']:.6f}")
    print("original runs, equilibrium checks, signal scores and replay checks passed")
