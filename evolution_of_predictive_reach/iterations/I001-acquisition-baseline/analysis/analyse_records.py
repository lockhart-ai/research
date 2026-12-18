"""I001: the record that subsystems leave in the substrate.

Usage: analyse_records.py <dir with run .npz> <conditions.json> <out.json> [--perm 3] [--jobs 2]

Rows: record probes (fixed positions) at sample frames where NO subsystem
covers the probe window now. Record R = (mean, slope, curvature) of u over the
probe window: the local depletion profile.

For every run:
  whether[s]   I(R; A_s), A_s = 1 if a subsystem covered the probe a time s ago
  when         I(R; C), C = class of the time since the probe was last covered
               (class edges SINCE_EDGES; last class = not within SINCE_CAP)
  later[s]     I(R; Z_s), Z_s = 1 if the window-mean substrate at the probe a
               time s later is above its median over the rows used
  later_feed[s]  I(feed level now; Z_s): what the drive alone says (plug-in)
  later_occ[s] I(R; B_s), B_s = 1 if a subsystem covers the probe a time s later
each with permutation surrogates and a cross-realisation surrogate (target
taken from another run of the condition at the same probe and sample index),
and the entropy of each target on the rows used.
"""
import argparse
import json
import os
import sys
from concurrent.futures import ProcessPoolExecutor

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "lib"))
sys.path.insert(0, os.path.join(ROOT, "models", "M01-rd-spots"))
import m01io  # noqa: E402
from mi import mi_dc, mi_dd  # noqa: E402

K_NN = 4
SINCE_EDGES = (20, 50, 100, 200, 400, 999.5)     # classes: (0,20], (20,50], ..., (400,cap), not within cap
MIN_CLASS = 20                                   # a binary target with fewer rows in a class is skipped


def entropy_bits(y):
    _, c = np.unique(y, return_counts=True)
    p = c / c.sum()
    return float(-(p * np.log2(p)).sum())


def targets(z, rows):
    """Dict of name -> list of integer target arrays (one per lag/lead)."""
    past, fut, fu = z["r_past"][rows], z["r_future_occ"][rows], z["r_future_u"][rows].astype(float)
    nl, nf = len(z["record_lags"]), len(z["record_leads"])
    med = np.median(fu, axis=0)
    return dict(
        whether=[(past >> j) & 1 for j in range(nl)],
        when=[np.digitize(z["r_since"][rows].astype(float), SINCE_EDGES)],
        later=[(fu[:, j] > med[j]).astype(int) for j in range(nf)],
        later_occ=[(fut >> j) & 1 for j in range(nf)],
    )


def est_with_floors(X, y, y_other, rng, n_perm):
    c = np.bincount(y)
    if len(c) < 2 or np.sort(c)[-2] < MIN_CLASS:
        return dict(est=None, perm=[], cross=None, H=entropy_bits(y))
    cross = None
    if y_other is not None:
        co = np.bincount(y_other)
        if len(co) >= 2 and np.sort(co)[-2] >= MIN_CLASS:
            cross = mi_dc(X, y_other, k=K_NN)
    return dict(est=mi_dc(X, y, k=K_NN), perm=[mi_dc(X, rng.permutation(y), k=K_NN) for _ in range(n_perm)],
                cross=cross, H=entropy_bits(y))


def one_run(args):
    dirname, name, other, n_perm = args
    z = np.load(os.path.join(dirname, name + ".npz"))
    meta = json.loads(str(z["meta_json"]))
    feed = m01io.Feed(meta=meta, raw=z["drive_raw"])
    rows = z["r_occ"] == 0
    X = np.stack([z["r_mean"], z["r_slope"], z["r_curv"]], axis=1)[rows].astype(float)
    tg = targets(z, rows)
    tg_o = targets(np.load(os.path.join(dirname, other + ".npz")), rows) if other else None
    rng = np.random.default_rng(meta["seed"] + 4242)
    res = dict(n=int(rows.sum()), frac_unoccupied=float(rows.mean()))
    for key, ys in tg.items():
        res[key] = [est_with_floors(X, y, tg_o[key][j] if tg_o else None, rng, n_perm) for j, y in enumerate(ys)]
    npr = len(z["probes_x"])
    r_x = np.tile(z["probes_x"], len(z["sample_t"])).astype(float)
    r_t = np.repeat(z["sample_t"], npr).astype(float)
    lev = feed.level(r_x[rows], r_t[rows])
    res["later_feed"] = [mi_dd(lev, y) for y in tg["later"]]
    res["whether_feed"] = [mi_dd(lev, y) for y in tg["whether"]]
    return name, res


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("dir"); ap.add_argument("conditions"); ap.add_argument("out")
    ap.add_argument("--perm", type=int, default=3); ap.add_argument("--jobs", type=int, default=2)
    a = ap.parse_args()
    conds = json.load(open(a.conditions))
    tasks, where = [], {}
    for cname, c in conds.items():
        runs = c["runs"]
        for i, name in enumerate(runs):
            tasks.append((a.dir, name, runs[(i + 1) % len(runs)] if len(runs) > 1 else None, a.perm))
            where[name] = cname
    z = np.load(os.path.join(a.dir, tasks[0][1] + ".npz"))
    result = dict(k_nn=K_NN, n_perm=a.perm, lags=z["record_lags"].tolist(), leads=z["record_leads"].tolist(),
                  since_edges=list(SINCE_EDGES), conditions={c: {} for c in conds})
    with ProcessPoolExecutor(a.jobs) as ex:
        for name, res in ex.map(one_run, tasks):
            result["conditions"][where[name]][name] = res
            print("done", name, flush=True)
    json.dump(result, open(a.out, "w"))


if __name__ == "__main__":
    main()
