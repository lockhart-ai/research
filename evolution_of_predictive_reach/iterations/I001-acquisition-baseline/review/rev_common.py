"""Review I001: shared loaders for the reviewer's scripts. Reads the builder's
stored run tables (runs/out/*.npz); writes nothing."""
import json, os, sys
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
ITER = os.path.abspath(os.path.join(HERE, ".."))
ROOT = os.path.abspath(os.path.join(ITER, "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "lib"))
sys.path.insert(0, os.path.join(ROOT, "models", "M01-rd-spots"))
import m01io  # noqa: E402
from mi import mi_dc, mi_dd, h2  # noqa: E402

RUNS = os.path.join(ITER, "runs", "out")
SUB = ("mass", "width", "vel", "skew")
WIN = ("mean", "slope", "curv", "dudt")
NRUN = dict(D1=8, D3=8, D2=8, D2h=4, D0=2)


def load(name, d=RUNS):
    z = np.load(os.path.join(d, name + ".npz"))
    meta = json.loads(str(z["meta_json"]))
    return z, meta, m01io.Feed(meta=meta, raw=z["drive_raw"])


def names(cond):
    return [f"{cond}_s{i + 1}" for i in range(NRUN[cond])]


def ms(v):
    v = np.asarray(v, dtype=float)
    return f"{v.mean():.3f} ({v.std(ddof=1) / np.sqrt(len(v)):.3f})" if len(v) > 1 else f"{v.mean():.3f}"
