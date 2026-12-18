"""Review I001: compare regenerated run tables with the stored ones.
Usage: compare_runs.py <stored runs/out> <regenerated dir> <name> [<name> ...]
Prints, per run, whether the final-state checksum matches and whether every
array in the .npz is identical."""
import json, os, sys
import numpy as np

stored, regen = sys.argv[1], sys.argv[2]
for name in sys.argv[3:]:
    a = json.load(open(os.path.join(stored, name + ".meta.json")))
    b = json.load(open(os.path.join(regen, name + ".meta.json")))
    ck = a["final_checksum"] == b["final_checksum"]
    za, zb = np.load(os.path.join(stored, name + ".npz")), np.load(os.path.join(regen, name + ".npz"))
    diff = [k for k in za.files if k != "meta_json" and not (za[k].shape == zb[k].shape and np.array_equal(za[k], zb[k], equal_nan=True))]
    print(f"{name}: checksum {'same' if ck else 'DIFFERENT'}; arrays differing: {diff if diff else 'none'} (of {len(za.files)})")
