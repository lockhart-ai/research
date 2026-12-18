"""I008 review R1: regenerate histories chosen by the reviewer with a binary built by the
reviewer from the committed source, and compare every array with the committed output.

Usage: r1_reproduce.py <binary> <configs.json> <condition> <h> [<h> ...]
Writes /tmp/i008_review/repro/<condition>_h<h>.npz (scratch, not committed) and prints one
line per history; the lines are collected in review/out/r1_reproduce.txt by the caller.
"""
import json, os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "runs"))
import run  # the builder's driver, unmodified; only the binary and the scratch folder are the reviewer's

run.BIN = sys.argv[1]
cfg = json.load(open(sys.argv[2]))
cname = sys.argv[3]
outdir = "/tmp/i008_review/repro"; os.makedirs(outdir, exist_ok=True)
for h in map(int, sys.argv[4:]):
    out = os.path.join(outdir, f"{cname}_h{h}.npz")
    if os.path.exists(out):
        os.remove(out)
    run.job((cname, cfg["conditions"][cname], cfg["common"], h, f"/tmp/i008_review/scratch_{cname}_{h}", cfg["general"], out))
    a = np.load(out, allow_pickle=True); b = np.load(os.path.join(HERE, "..", "runs", "out", f"{cname}_h{h}.npz"), allow_pickle=True)
    keys_same = sorted(a.files) == sorted(b.files)
    diff = [k for k in b.files if k not in a.files or not np.array_equal(a[k], b[k])]
    print(f"{cname} h{h}: keys identical {keys_same}; arrays compared {len(b.files)}; arrays differing {diff if diff else 'none'}; "
          f"identity checks {int(a['identity_checks'].sum())}/{a['identity_checks'].size}", flush=True)
