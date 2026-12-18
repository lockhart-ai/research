"""I001: run one configured condition of M01 and extract its sample table.

Usage: run.py <configs.json> <run_name> [<run_name> ...] [--jobs 2] [--keep]

configs.json holds {"common": {...}, "runs": {name: {...}}}; a run's
parameters are common updated by its own entry. Keys understood here and not
passed to rd1d: "passive" (also run the no-V twin with the same drive seed and
sample it at the subsystems' positions), "theta" (subsystem threshold used by
the extraction; default as in extract.py).

For each run this writes  <outdir>/<name>.npz  (sample table, see
analysis/extract.py) and <outdir>/<name>.meta.json (the parameters rd1d ran
with, and its final-state checksum). Frames go to a scratch directory and are
deleted after extraction unless --keep is given. Raw outputs are never edited:
rerunning with the same config and seed regenerates them.
"""
import argparse
import json
import os
import shutil
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
BIN = os.path.join(ROOT, "models", "M01-rd-spots", "rd1d")
EXTRACT = os.path.join(HERE, "..", "analysis", "extract.py")
NOT_MODEL = ("passive", "theta")


def sim(params, prefix):
    args = [BIN] + [f"{k}={v}" for k, v in params.items() if k not in NOT_MODEL] + [f"out={prefix}"]
    subprocess.run(args, check=True)


def one(name, cfg, outdir, scratch, keep):
    p = dict(cfg["common"]); p.update(cfg["runs"][name])
    prefix = os.path.join(scratch, name)
    sim(p, prefix)
    cmd = [sys.executable, EXTRACT, prefix, os.path.join(outdir, name + ".npz")]
    if "theta" in p:
        cmd += ["--theta", str(p["theta"])]
    if p.get("passive"):
        q = dict(p); q.update(noV=1, n_init=0, seed=int(p["seed"]) + 10000)
        sim(q, prefix + "_passive")
        cmd += ["--passive", prefix + "_passive"]
        shutil.copy(prefix + "_passive.meta.json", os.path.join(outdir, name + "_passive.meta.json"))
    r = subprocess.run(cmd, check=True, capture_output=True, text=True)
    shutil.copy(prefix + ".meta.json", os.path.join(outdir, name + ".meta.json"))
    if not keep:
        for suffix in ("", "_passive"):
            for ext in (".fields", ".drive", ".ts", ".meta.json"):
                f = prefix + suffix + ext
                if os.path.exists(f):
                    os.remove(f)
    return r.stdout.strip()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("config")
    ap.add_argument("names", nargs="+")
    ap.add_argument("--jobs", type=int, default=2)
    ap.add_argument("--keep", action="store_true")
    ap.add_argument("--outdir", default=None)
    ap.add_argument("--scratch", default=os.environ.get("I001_SCRATCH", "/tmp/i001_scratch"))
    a = ap.parse_args()
    cfg = json.load(open(a.config))
    names = list(cfg["runs"]) if a.names == ["all"] else a.names
    outdir = a.outdir or os.path.join(os.path.dirname(os.path.abspath(a.config)), "out")
    os.makedirs(outdir, exist_ok=True); os.makedirs(a.scratch, exist_ok=True)
    with ThreadPoolExecutor(a.jobs) as ex:
        for line in ex.map(lambda n: one(n, cfg, outdir, a.scratch, a.keep), names):
            print(line, flush=True)


if __name__ == "__main__":
    main()
