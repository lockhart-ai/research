"""I002 review: what a record substitution actually changes.

For a few production histories of D1 and D3 (same seeds as runs/configs.json)
the three base runs A, twin and independent are regenerated up to the
inside-interval forks and their saved states compared: the mean substrate u
as a function of the distance to the nearest cell of one of A's own pulses
(v > 0.1), in A itself, in the twin and in the independent run, split by the
present feed level of A's region; and the size of the step in u that a
substitution creates at the edge of the neighbourhood kept.

Usage: substrate_profile.py <rd1d binary> <scratch dir>
"""
import json
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
IT = os.path.abspath(os.path.join(HERE, ".."))
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.join(IT, "runs"))
import run as R  # noqa: E402
import m01io  # noqa: E402

R.BIN = sys.argv[1]
scratch = sys.argv[2]; os.makedirs(scratch, exist_ok=True)
cfg = json.load(open(os.path.join(IT, "runs", "configs.json")))
dx = cfg["common"]["dx"]; Lr = cfg["common"]["Lr"]; N = cfg["common"]["N"]
edges = [0, 0.2, 1, 2, 4, 8, 16, 1e9]
for cname, hists in (("D1", (0, 1, 2, 3)), ("D3", (0, 1, 2, 3))):
    cond = cfg["conditions"][cname]
    p = dict(cfg["common"]); p.update({k: v for k, v in cond.items() if k in R.MODEL_KEYS})
    forks = [f["t"] for f in cond["forks"] if "record" in f["arms"]]
    acc = {}
    steps = {r: {"twin": [], "indep": []} for r in (0, 1, 2, 4, 8)}
    for h in hists:
        s0 = cond["seed0"] + 10 * h
        st = {}
        for tag, sd, sn in (("A", s0 + 1, s0 + 1), ("Ap", s0 + 1, s0 + 2), ("B", s0 + 3, s0 + 3)):
            pre = os.path.join(scratch, f"{cname}_{h}_{tag}")
            R.sim(p, pre, T=max(forks), t_out=max(forks), dump=0, seed=sn, seed_drive=sd, save_times=",".join(map(str, forks)),
                  T_drive=max(f["t"] for f in cond["forks"]) + 610)
            st[tag] = pre
        for t0 in forks:
            S = {tag: m01io.read_state(f"{st[tag]}.s{int(round(t0 / p['dt']))}.state") for tag in st}
            near = S["A"]["v"] > 0.1
            idx = np.flatnonzero(near)
            pos = np.arange(N)
            # distance (cells) to the nearest above-threshold cell of A, periodic
            d = np.full(N, N, dtype=int)
            last = -10 ** 9
            for i in list(range(N)) * 2:
                if near[i]:
                    last = 0
                else:
                    last += 1
                d[i] = min(d[i], last) if last >= 0 else d[i]
            last = -10 ** 9
            for i in list(range(N - 1, -1, -1)) * 2:
                if near[i]:
                    last = 0
                else:
                    last += 1
                d[i] = min(d[i], last) if last >= 0 else d[i]
            dist = d * dx
            lev = np.repeat(S["A"]["drive_state"][:N // Lr], Lr)
            for b in range(len(edges) - 1):
                for L in (0, 1):
                    sel = (dist >= edges[b]) & (dist < edges[b + 1]) & (lev == L)
                    a = acc.setdefault((b, L), [0, 0.0, 0.0, 0.0])
                    a[0] += int(sel.sum()); a[1] += S["A"]["u"][sel].sum(); a[2] += S["Ap"]["u"][sel].sum(); a[3] += S["B"]["u"][sel].sum()
            for r in steps:
                rc = int(round(r / dx))
                far = d > rc                                    # cells replaced
                edge_out = far & (~np.roll(far, 1) | ~np.roll(far, -1))      # replaced cells next to a kept cell
                for tag, key in (("Ap", "twin"), ("B", "indep")):
                    steps[r][key].append(np.mean(np.abs(S[tag]["u"][edge_out] - S["A"]["u"][edge_out])) if edge_out.any() else np.nan)
    print(f"== {cname}: mean substrate u by distance to the nearest cell of one of A's own pulses ({len(hists)} histories x {len(forks)} forks)")
    print("| distance from A's pulses | region level now | share of ring | u in A | u in twin | u in independent | independent - twin |")
    print("| --- | --- | --- | --- | --- | --- | --- |")
    tot = sum(a[0] for a in acc.values())
    for b in range(len(edges) - 1):
        for L in (1, 0):
            n, ua, ut, ub = acc[(b, L)]
            if n:
                lab = "inside (v > 0.1)" if b == 0 else f"{edges[b]:g} to {edges[b + 1]:g}" if edges[b + 1] < 1e8 else f"beyond {edges[b]:g}"
                print(f"| {lab} | {'high' if L else 'low'} | {n / tot:.3f} | {ua / n:.3f} | {ut / n:.3f} | {ub / n:.3f} | {(ub - ut) / n:+.3f} |")
    print()
    print("Step in u created at the edge of the neighbourhood kept (mean absolute difference between the donor's u and A's own u on the first replaced cells):")
    for r in steps:
        print(f"  r = {r}: twin donor {np.nanmean(steps[r]['twin']):.3f}, independent donor {np.nanmean(steps[r]['indep']):.3f}")
    print()
