"""I001: memory and predictive information of subsystems, passive patches and
passive medium about the feed at their location, with surrogate floors.

Usage: analyse_mi.py <dir with run .npz> <conditions.json> <out.json> [--perm 3] [--jobs 2]

conditions.json: {condition: {"runs": [run names], "leads": "all" | "integer"}}

For every condition, every run (seed) and every lead l (in units of the
switch interval; negative = past, 0 = the interval that has just ended at the
sample time, positive = future):

    target  Y_l = feed level at the row's position x at time t + l * t_switch
    est     I(descriptors; Y_l)                      nearest-neighbour estimator
    perm    the same with Y_l permuted               (--perm surrogates per run)
    cross   the same with Y_l taken from the drive log of a DIFFERENT run of
            the condition at the same (x, t): keeps every autocorrelation in
            the descriptors and in the drive, removes only their coupling
    bound   I(Y_0; Y_l), what the present local feed level holds about Y_l

for the systems
    sub      subsystem descriptors (mass, width, velocity, skew)
    sub_<d>  each of the four descriptors alone
    patch    passive patch between subsystems, same size as a subsystem
             (mean, slope, curvature, du/dt of u over the patch)
    gap      narrow window at the midpoint of (nearly) every gap, same statistics
    passive  the no-V twin run, same four window statistics at the subsystems' positions
    occ      a single bit: whether a subsystem covers a fixed probe now
             (plug-in estimator for two discrete variables)

Single descriptors (sub_<d>) get the estimate and the cross-realisation
surrogate only.

Rows used under the travelling drive are restricted to x in [X_LO, L - X_HI]
(prereg): closer to the inflow edge the feed that will arrive is not yet in
the domain.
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

LEADS_ALL = (-4, -3, -2, -1, -0.5, 0, 0.1, 0.25, 0.5, 0.75, 1, 1.5, 2, 3, 4)
LEADS_INT = (-4, -3, -2, -1, 0, 1, 2, 3, 4)
SUB = ("mass", "width", "vel", "skew")
WIN = ("mean", "slope", "curv", "dudt")
K_NN = 4
D2_EDGE_INTERVALS = 4      # inflow exclusion: this many intervals of travel, plus one region
MIN_ROWS = 200


def load(dirname, name):
    z = np.load(os.path.join(dirname, name + ".npz"))
    meta = json.loads(str(z["meta_json"]))
    return z, meta, m01io.Feed(meta=meta, raw=z["drive_raw"])


def rows(z, meta, feed, system):
    """Descriptor matrix, positions and times of the rows of one system."""
    st = z["sample_t"]
    if system == "patch":
        X = np.stack([z["g_" + k] for k in WIN], axis=1); x = z["g_x"]; t = st[z["g_k"]]
    elif system == "gap":
        X = np.stack([z["h_" + k] for k in WIN], axis=1); x = z["h_x"]; t = st[z["h_k"]]
    elif system == "occ":
        npr = len(z["probes_x"])
        X = z["r_occ"][:, None]; x = np.tile(z["probes_x"], len(st)); t = np.repeat(st, npr)
    elif system == "passive":
        if "q_mean" not in z.files:
            return None
        X = np.stack([z["q_" + k] for k in WIN], axis=1); x = z["p_x"]; t = st[z["p_k"]]
    else:
        X = np.stack([z["p_" + k] for k in SUB], axis=1); x = z["p_x"]; t = st[z["p_k"]]
        if system.startswith("sub_"):
            X = X[:, [SUB.index(system[4:])]]
    X, x, t = X.astype(float), x.astype(float), t.astype(float)
    if meta["drive"] == 2:
        L = meta["N"] * meta["dx"]
        ts = meta["sw_steps"] * meta["dt"]
        lo = feed.c * D2_EDGE_INTERVALS * ts + feed.Lr_len
        keep = (x >= lo) & (x <= L - feed.Lr_len)
        X, x, t = X[keep], x[keep], t[keep]
    return X, x, t


def one_run(args):
    dirname, name, other, leads, n_perm, systems = args
    z, meta, feed = load(dirname, name)
    if meta["drive"] == 0:
        return name, {}                      # constant feed: every target has zero entropy
    _, _, feed_other = load(dirname, other) if other else (None, None, None)
    ts = meta["sw_steps"] * meta["dt"]
    rng = np.random.default_rng(meta["seed"] + 777)
    res = {}
    for system in systems:
        r = rows(z, meta, feed, system)
        if r is None or len(r[1]) < MIN_ROWS:
            continue
        X, x, t = r
        y0 = feed.level(x, t)
        out = dict(n=int(len(x)), est=[], perm=[], cross=[], bound=[], p1=[])
        if system == "occ":
            xi = X[:, 0].astype(int)
            est = lambda yy: mi_dd(xi, yy)                      # noqa: E731
        else:
            est = lambda yy: mi_dc(X, yy, k=K_NN)               # noqa: E731
        npm = 0 if system.startswith("sub_") else n_perm
        for l in leads:
            y = feed.level(x, t + l * ts)
            out["p1"].append(float(y.mean()))
            out["est"].append(est(y))
            out["perm"].append([est(rng.permutation(y)) for _ in range(npm)])
            out["cross"].append(est(feed_other.level(x, t + l * ts)) if feed_other else None)
            out["bound"].append(mi_dd(y0, y))
        res[system] = out
    return name, res


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("dir"); ap.add_argument("conditions"); ap.add_argument("out")
    ap.add_argument("--perm", type=int, default=3)
    ap.add_argument("--jobs", type=int, default=2)
    ap.add_argument("--systems", default="sub,patch,gap,passive,occ,sub_mass,sub_width,sub_vel,sub_skew")
    ap.add_argument("--leads", default=None, help="comma-separated leads overriding the condition's set (post hoc controls)")
    a = ap.parse_args()
    conds = json.load(open(a.conditions))
    systems = a.systems.split(",")
    tasks, where = [], {}
    for cname, c in conds.items():
        runs = c["runs"]
        leads = LEADS_ALL if c.get("leads", "all") == "all" else LEADS_INT
        if a.leads:
            leads = tuple(float(v) for v in a.leads.split(","))
        for i, name in enumerate(runs):
            other = runs[(i + 1) % len(runs)] if len(runs) > 1 else None
            tasks.append((a.dir, name, other, leads, a.perm, systems))
            where[name] = (cname, leads)
    result = {c: dict(leads=None, runs={}) for c in conds}
    with ProcessPoolExecutor(a.jobs) as ex:
        for name, res in ex.map(one_run, tasks):
            cname, leads = where[name]
            result[cname]["leads"] = list(leads)
            result[cname]["runs"][name] = res
            print("done", name, flush=True)
    json.dump(dict(k_nn=K_NN, n_perm=a.perm, conditions=result), open(a.out, "w"))


if __name__ == "__main__":
    main()
