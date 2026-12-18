"""I001: print the tables of analyse_mi.py's output as markdown.

Usage: summarise_mi.py <mi.json> [--systems sub,patch,passive]

For each condition, system and lead: mean over runs of the estimate, its
standard error over runs, and the two surrogate floors (mean and the largest
single surrogate value over all runs). An estimate is called 'above floor'
when the mean over runs exceeds the largest single surrogate of both kinds
(the rule fixed in prereg.md)."""
import argparse
import json

import numpy as np


def table(res, systems):
    lines = []
    for cname, c in res["conditions"].items():
        leads = c["leads"]
        if not c["runs"]:
            continue
        lines.append(f"\n### {cname}  ({len(c['runs'])} runs)\n")
        lines.append("| system | n/run | lead | est (bits) | s.e. | perm floor mean / max | cross floor mean / max | above floor | I(Y0;Yl) |")
        lines.append("| --- | --- | --- | --- | --- | --- | --- | --- | --- |")
        for s in systems:
            rr = [r[s] for r in c["runs"].values() if s in r]
            if not rr:
                continue
            n = int(np.mean([r["n"] for r in rr]))
            for j, l in enumerate(leads):
                est = np.array([r["est"][j] for r in rr])
                perm = np.array([r["perm"][j] for r in rr]).ravel()
                cross = np.array([r["cross"][j] for r in rr if r["cross"][j] is not None])
                bound = np.mean([r["bound"][j] for r in rr])
                fl = max(perm.max() if perm.size else -np.inf, cross.max() if cross.size else -np.inf)
                se = est.std(ddof=1) / np.sqrt(len(est)) if len(est) > 1 else float("nan")
                cr = f"{cross.mean():+.4f} / {cross.max():+.4f}" if cross.size else "n/a"
                pm = f"{perm.mean():+.4f} / {perm.max():+.4f}" if perm.size else "n/a"
                lines.append(f"| {s} | {n} | {l:+g} | {est.mean():.4f} | {se:.4f} | {pm} | {cr} | "
                             f"{'yes' if est.mean() > fl else 'no'} | {bound:.4f} |")
    return "\n".join(lines)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("json"); ap.add_argument("--systems", default="sub,patch,gap,passive,occ")
    a = ap.parse_args()
    print(table(json.load(open(a.json)), a.systems.split(",")))
