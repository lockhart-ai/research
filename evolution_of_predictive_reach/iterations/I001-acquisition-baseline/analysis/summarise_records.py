"""I001: print analyse_records.py's output as markdown tables.
Usage: summarise_records.py <records.json>"""
import json
import sys

import numpy as np


def agg(items):
    est = np.array([i["est"] for i in items if i["est"] is not None], dtype=float)
    perm = np.array([p for i in items for p in i["perm"]], dtype=float)
    cross = np.array([i["cross"] for i in items if i["cross"] is not None], dtype=float)
    H = np.mean([i["H"] for i in items])
    if est.size == 0:
        return f"n/a | n/a | n/a | n/a | n/a | {H:.3f}"
    se = est.std(ddof=1) / np.sqrt(est.size) if est.size > 1 else float("nan")
    fl = max(perm.max() if perm.size else -np.inf, cross.max() if cross.size else -np.inf)
    cr = f"{cross.mean():+.4f} / {cross.max():+.4f}" if cross.size else "n/a"
    return f"{est.mean():.4f} | {se:.4f} | {perm.mean():+.4f} / {perm.max():+.4f} | {cr} | {'yes' if est.mean() > fl else 'no'} | {H:.3f}"


def main():
    r = json.load(open(sys.argv[1]))
    for cname, runs in r["conditions"].items():
        if not runs:
            continue
        rr = list(runs.values())
        print(f"\n### {cname}  ({len(rr)} runs, {int(np.mean([x['n'] for x in rr]))} unoccupied probe rows per run, "
              f"{np.mean([x['frac_unoccupied'] for x in rr]):.2f} of probe rows)\n")
        print("| target | time | est (bits) | s.e. | perm floor mean / max | cross floor mean / max | above floor | H(target) | feed alone |")
        print("| --- | --- | --- | --- | --- | --- | --- | --- | --- |")
        for key, times, feedkey in (("whether", r["lags"], "whether_feed"), ("when", ["classes"], None),
                                    ("later", r["leads"], "later_feed"), ("later_occ", r["leads"], None)):
            for j, s in enumerate(times):
                fa = f"{np.mean([x[feedkey][j] for x in rr]):.4f}" if feedkey else ""
                print(f"| {key} | {s} | {agg([x[key][j] for x in rr])} | {fa} |")


if __name__ == "__main__":
    main()
