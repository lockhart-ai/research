"""I008 review: shared helpers for the reviewer's sub-analyses of the committed outputs."""
import glob, os
import numpy as np
from scipy import stats

HERE = os.path.dirname(os.path.abspath(__file__))
RUNS = os.path.join(HERE, "..", "runs", "out")
NREG = 32
J = np.arange(NREG)


def load(cname, d=RUNS):
    files = sorted(glob.glob(os.path.join(d, f"{cname}_h*.npz")), key=lambda p: int(p.split("_h")[-1][:-4]))
    return [dict(np.load(p)) for p in files]


def ext_levels(H, i, back=10):
    """Levels of every region for arm i in intervals -back .. nb-1 relative to the fork (interval 0 is the first
    after the fork, interval -1 the last before it). Before the fork the history ran under its base jump, so
    the level of region j in interval -1-m is that of region j + s_base m in interval -1.
    Returns E with E[back + q] the levels of interval q."""
    prev = H["levels_before"][i].astype(int); sb = int(H["s_base"])
    pre = [prev[(J + sb * m) % NREG] for m in range(back - 1, -1, -1)]
    return np.vstack([np.array(pre), H["levels"][i].astype(int)])


def tci(x, level=0.95):
    x = np.asarray(x, float); n = len(x); m = x.mean(); h = stats.t.ppf(0.5 + level / 2, n - 1) * x.std(ddof=1) / np.sqrt(n)
    return m, m - h, m + h


def fmt(x, level=0.95, nd=2):
    m, lo, hi = tci(x, level)
    return f"{m:+.{nd}f} [{lo:+.{nd}f}, {hi:+.{nd}f}]"


def arm_idx(H, s):
    return np.flatnonzero(H["arm_s"] == s)


def win_n(H, i, lo=100, hi=800):
    t = H["t"]; sel = (t > lo + 1e-9) & (t <= hi + 1e-9)
    return H["n"][i][sel].mean()


def per_hist(hs, s, fn):
    """mean over the forks of arm s of fn(H, i), one value per history"""
    return np.array([np.mean([fn(H, i) for i in arm_idx(H, s)]) for H in hs])
