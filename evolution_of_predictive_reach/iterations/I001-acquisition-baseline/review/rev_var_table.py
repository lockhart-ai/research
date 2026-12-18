"""Review I001, check 6: table of the robustness variations (rev configs_var.json),
from the builder's analyse_mi.py output, next to the production values.
Usage: rev_var_table.py <mi_var.json> <production mi.json>"""
import json, sys
import numpy as np
from rev_common import h2

var, prod = json.load(open(sys.argv[1]))["conditions"], json.load(open(sys.argv[2]))["conditions"]
LABEL = dict(D3="D3 production", D3n="D3, noise x5", D3f="D3, feed 0.02/0.04", D3t="D3, switch interval 30",
             D1="D1 production", D1n="D1, noise x5", D1f="D1, feed 0.02/0.04", D1t="D1, switch interval 30")
print("| condition | runs | system | rows | H(Y_0) | I at lag 0 | share f_0 | lag -1 | lag -2 | lead +1 | I(Y_0;Y_1) | share f_1 | largest cross floor |")
print("| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |")
for c in ("D3", "D3n", "D3f", "D3t", "D1", "D1n", "D1f", "D1t"):
    cc = prod[c] if c in prod else var[c]
    L = cc["leads"]
    for s in ("sub", "gap", "patch"):
        rr = [r[s] for r in cc["runs"].values() if s in r]
        g = lambda key, l: np.mean([r[key][L.index(l)] for r in rr])
        H0 = np.mean([float(h2(r["p1"][L.index(0)])) for r in rr]); b1 = g("bound", 1)
        cf = max(np.mean([r["cross"][j] for r in rr]) for j in range(len(L)))
        f1 = f"{g('est', 1) / b1:.2f}" if b1 > 0.05 else "n/a"
        print(f"| {LABEL[c]} | {len(rr)} | {s} | {int(np.mean([r['n'] for r in rr]))} | {H0:.3f} | {g('est', 0):.3f} | {g('est', 0) / H0:.2f} | "
              f"{g('est', -1):.3f} | {g('est', -2):.3f} | {g('est', 1):.3f} | {b1:.3f} | {f1} | {cf:.3f} |")
