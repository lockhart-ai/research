"""I008 review R4: run the histories of configs_r4.json with the builder's driver (runs/run.py, unmodified)
and a binary built by the reviewer from the committed source. A finished history is kept; each output is
written under a temporary name and renamed (run.job), so a killed job leaves no partial file.

Usage: r4_run.py <binary> <h> [<h> ...]
"""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "runs"))
import run
run.BIN = sys.argv[1]
cfg = json.load(open(os.path.join(HERE, "configs_r4.json")))
for cname, cond in cfg["conditions"].items():
    for h in map(int, sys.argv[2:]):
        out = os.path.join(HERE, "out", f"{cname}_h{h}.npz")
        r = run.job((cname, cond, cfg["common"], h, "/tmp/i008_review/scratch_r4", cfg["general"], out))
        print(f"{r[0]} h{r[1]} {r[3]} {r[2]:.0f} s", flush=True)
