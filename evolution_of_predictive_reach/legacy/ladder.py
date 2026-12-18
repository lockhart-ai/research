"""Ladder-of-gradients model.

Rungs k = 0..K are free-energy sources with supply S_k. A replicator with
heritable memory m can harvest rungs k <= m, pays upkeep c per unit of memory,
and copies itself in proportion to harvested power. Resources are drawn down by
consumption (quasi-steady state): per-capita income from rung k is
    a*S_k / (mu + a*N_{>=k}),
where N_{>=k} counts everyone able to harvest rung k.

Modes
  ladder  : harvest gated by memory, memory costs upkeep
  neutral : memory does nothing and costs nothing (passive drift from a wall)
  cost    : memory does nothing but costs upkeep
"""
import json
import sys

import numpy as np


def simulate(mode, S0=5000.0, r=0.9, a=1e-3, mu=1.0, c=0.5, d0=0.5, u=0.01,
             K=60, T=400.0, dt=0.02, seed=0, n_samples=80, thresh=5):
    rng = np.random.default_rng(seed)
    ks = np.arange(K + 1)
    S = S0 * r ** ks
    N = np.zeros(K + 1, dtype=np.int64)
    N[0] = int(S0 / d0 - mu / a)
    steps = int(round(T / dt))
    every = max(1, steps // n_samples)
    ts, front, mean_m, total = [], [], [], []
    for step in range(steps + 1):
        if step % every == 0:
            occ = np.nonzero(N >= thresh)[0]
            ts.append(step * dt)
            front.append(int(occ.max()) if occ.size else 0)
            tot = int(N.sum())
            total.append(tot)
            mean_m.append(float((N * ks).sum() / max(tot, 1)))
        if mode == "ladder":
            n_geq = np.cumsum(N[::-1])[::-1]
            income = a * S / (mu + a * n_geq)
            b = np.cumsum(income)
            delta = d0 + c * ks
        else:
            b = np.full(K + 1, a * S0 / (mu + a * N.sum()))
            delta = d0 + (c * ks if mode == "cost" else 0.0 * ks)
        births = rng.poisson(N * b * dt)
        deaths = rng.binomial(N, 1.0 - np.exp(-delta * dt))
        up = rng.binomial(births, u)
        down = rng.binomial(births - up, u / (1.0 - u))
        stay = births - up - down
        N = N - deaths + stay
        N[1:] += up[:-1]
        N[-1] += up[-1]
        N[:-1] += down[1:]
        N[0] += down[0]
    return dict(t=ts, front=front, mean_m=mean_m, total=total, final=N.tolist())


def ceiling_pred(S0, r, a, mu, c):
    # highest rung whose untouched return a*S_k/mu still exceeds the upkeep c
    return int(np.floor(np.log(a * S0 / (mu * c)) / np.log(1.0 / r)))


def exponent(t, y, tmin):
    t, y = np.asarray(t, float), np.asarray(y, float)
    m = (t >= tmin) & (y > 0)
    return float(np.polyfit(np.log(t[m]), np.log(y[m]), 1)[0])


if __name__ == "__main__":
    out = {}
    seeds = range(5)

    # 1. Three regimes, same population scale
    for mode in ("ladder", "neutral", "cost"):
        runs = [simulate(mode, seed=s) for s in seeds]
        out[mode] = dict(
            t=runs[0]["t"],
            front=np.mean([x["front"] for x in runs], axis=0).tolist(),
            mean_m=np.mean([x["mean_m"] for x in runs], axis=0).tolist(),
            total=np.mean([x["total"] for x in runs], axis=0).tolist(),
            final=runs[0]["final"],
        )

    # 2. Ceiling against energy supply
    out["ceiling"] = []
    for S0 in (1250.0, 2500.0, 5000.0, 10000.0, 20000.0):
        fs = [simulate("ladder", S0=S0, T=600.0, seed=s)["front"][-1] for s in range(3)]
        out["ceiling"].append(dict(S0=S0, pred=ceiling_pred(S0, 0.9, 1e-3, 1.0, 0.5),
                                   obs=float(np.mean(fs))))

    # 3. Growth law of the frontier: flat ladder (no ceiling) versus neutral drift
    flat = [simulate("ladder", r=1.0, K=400, T=60.0, dt=0.002, seed=s, n_samples=120)
            for s in range(3)]
    ft = flat[0]["t"]
    ff = np.mean([x["front"] for x in flat], axis=0)
    out["flat"] = dict(t=ft, front=ff.tolist(), exponent=exponent(ft, ff, 5.0))

    neut = [simulate("neutral", K=200, T=6000.0, dt=0.05, seed=s, n_samples=120)
            for s in range(8)]
    nt = neut[0]["t"]
    nf = np.mean([x["front"] for x in neut], axis=0)
    out["neutral_long"] = dict(t=nt, front=nf.tolist(), exponent=exponent(nt, nf, 300.0))

    json.dump(out, open(sys.argv[1], "w"))
    print("ladder final frontier", out["ladder"]["front"][-1],
          "pred ceiling", ceiling_pred(5000.0, 0.9, 1e-3, 1.0, 0.5))
    print("neutral final frontier", out["neutral"]["front"][-1])
    print("cost final frontier", out["cost"]["front"][-1])
    print("ladder mean m", out["ladder"]["mean_m"][-1], "total", out["ladder"]["total"][-1])
    print("ceiling", out["ceiling"])
    print("flat exponent", out["flat"]["exponent"], "front end", out["flat"]["front"][-1])
    print("neutral exponent", out["neutral_long"]["exponent"],
          "front end", out["neutral_long"]["front"][-1])
    print("ladder final dist", out["ladder"]["final"][:26])
