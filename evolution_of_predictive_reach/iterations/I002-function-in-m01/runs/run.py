"""I002: base histories, forks and interventions for one configuration.

Usage: run.py <configs.json> [--jobs 2] [--only D1,D3] [--outdir runs/out]

For every condition and every history h the script runs three base histories
of M01 and saves their full states at the fork times:

  A   drive seed a_h, noise seed n1    the history that is intervened on
  A'  drive seed a_h, noise seed n2    its twin: same drive realisation, other noise
  B   drive seed b_h, noise seed n3    an independent history under the same law

Every arm is a restart from A's state at a fork time (so it has A's drive
from then on and A's noise stream) with fields substituted as the arm says:

  untouched            nothing substituted (bit-identical to the uninterrupted A)
  drive_twin           both fields from A'            (sham)
  drive_indep          both fields from B             (relationship removed)
  drive_shuf           both fields from B, its regions randomly permuted
  drive_lm             both fields from B, each region of A's drive filled with a
                       region of B that has the same feed level now
  rec_twin_r<r>        substrate farther than r from A's pulses, from A'   (sham)
  rec_indep_r<r>       the same cells, from B   (r = -1: the substrate of the whole ring)
  comb_c<j>            drive 2: cells of comb class j follow an independent
                       travelling sequence from the fork on (nothing substituted)

Measures are extracted from the frames (analysis/extract.py), frames and
states are deleted, and one file <outdir>/<condition>.npz is written. Each
finished history is also kept in <outdir>/parts/ (not committed) so that an
interrupted campaign resumes where it stopped; delete that folder to rerun
from nothing.
"""
import argparse
import json
import os
import pickle
import shutil
import subprocess
import sys
import time
from multiprocessing import Pool

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
BIN = os.path.join(ROOT, "models", "M01-rd-spots", "rd1d")
sys.path.insert(0, os.path.join(HERE, "..", "analysis"))
sys.path.insert(0, os.path.join(ROOT, "models", "M01-rd-spots"))
import extract  # noqa: E402
import m01io  # noqa: E402

MODEL_KEYS = ("N", "dx", "dt", "Du", "Dv", "kappa", "F_lo", "F_hi", "Lr", "t_switch", "sigma_u", "sigma_v", "n_init",
              "drive", "p_stay")


def sim(params, prefix, **extra):
    p = {k: params[k] for k in MODEL_KEYS if k in params}
    p.update(extra)
    subprocess.run([BIN] + [f"{k}={v}" for k, v in p.items()] + [f"out={prefix}"], check=True)
    return m01io.load_meta(prefix)


def region_donor(A, B, Lr, rng, match):
    """A donor state built from B's fields region by region. match=True: each
    region of A's drive gets a region of B with the same level now (without
    replacement while B has such regions left); match=False: a random
    permutation of B's regions."""
    la, lb = A["drive_state"], B["drive_state"]
    nreg = len(la)
    if match:
        src = np.zeros(nreg, dtype=int)
        for lev in (0, 1):
            want = np.flatnonzero(la == lev)
            have = rng.permutation(np.flatnonzero(lb == lev))
            if len(have) == 0:                   # B has no region at this level: fall back to any region
                have = rng.permutation(nreg)
            reps = int(np.ceil(len(want) / len(have)))
            pool = np.concatenate([have] + [rng.permutation(have) for _ in range(reps - 1)])
            src[want] = pool[:len(want)]
    else:
        src = rng.permutation(nreg)
    u = np.concatenate([B["u"][s * Lr:(s + 1) * Lr] for s in src])
    v = np.concatenate([B["v"][s * Lr:(s + 1) * Lr] for s in src])
    return dict(hdr=A["hdr"], u=u, v=v, drive_state=A["drive_state"]), src


def job(args):
    cname, cond, common, h, scratch_root, gen, part = args
    if os.path.exists(part):                  # finished in an earlier, interrupted invocation
        with open(part, "rb") as f:
            return pickle.load(f)
    t_start = time.time()
    p = dict(common); p.update({k: v for k, v in cond.items() if k in MODEL_KEYS})
    theta, dt = gen["theta"], p["dt"]
    scratch = os.path.join(scratch_root, f"{cname}_h{h}")
    shutil.rmtree(scratch, ignore_errors=True); os.makedirs(scratch)
    s0 = cond["seed0"] + 10 * h
    forks = cond["forks"]
    fork_times = sorted({f["t"] for f in forks})
    T_base = max(fork_times)
    T_drive = T_base + max(gen["T_cont"], gen.get("T_comb", 0)) + 10
    save = ",".join(str(t) for t in fork_times)
    base = {}
    for tag, sd, sn in (("A", s0 + 1, s0 + 1), ("Ap", s0 + 1, s0 + 2), ("B", s0 + 3, s0 + 3)):
        pre = os.path.join(scratch, tag)
        m = sim(p, pre, T=T_base, t_out=T_base, dump=0, seed=sn, seed_drive=sd, save_times=save, T_drive=T_drive)
        base[tag] = dict(prefix=pre, checksum=m["final_checksum"], seed=sn, seed_drive=sd)
    horizons = gen["horizons"]
    rows = []
    for fi, f in enumerate(forks):
        t0 = f["t"]; step = int(round(t0 / dt))
        st = {tag: f"{base[tag]['prefix']}.s{step}.state" for tag in base}
        A = m01io.read_state(st["A"])
        arms = []          # (name, extra rd1d args, T_cont)
        kinds = f["arms"]
        arms.append(("untouched", {}, gen["T_cont"]))
        if "drive" in kinds:
            arms.append(("drive_twin", dict(sub_u=st["Ap"], sub_v=st["Ap"]), gen["T_cont"]))
            arms.append(("drive_indep", dict(sub_u=st["B"], sub_v=st["B"]), gen["T_cont"]))
        if "lm" in kinds:
            Bs = m01io.read_state(st["B"])
            rng = np.random.default_rng([cond["seed0"], h, fi, 7])
            for name, match in (("drive_shuf", False), ("drive_lm", True)):
                donor, src = region_donor(A, Bs, p["Lr"], rng, match)
                dpath = os.path.join(scratch, f"donor_{name}_{fi}.state")
                m01io.write_state(dpath, donor)
                arms.append((name, dict(sub_u=dpath, sub_v=dpath), gen["T_cont"]))
        if "record" in kinds:
            for r in gen["radii"]:
                if r < 0:      # no neighbourhood kept: the substrate of the whole ring
                    mask = np.ones(p["N"], dtype=np.uint8)
                else:
                    mask = extract.far_mask(A["v"], theta, int(round(r / p["dx"]))).astype(np.uint8)
                mpath = os.path.join(scratch, f"mask_{fi}_r{r}.bin"); mask.tofile(mpath)
                arms.append((f"rec_twin_r{r}", dict(sub_u=st["Ap"], sub_mask=mpath), gen["T_cont"]))
                arms.append((f"rec_indep_r{r}", dict(sub_u=st["B"], sub_mask=mpath), gen["T_cont"]))
        if "comb" in kinds:
            arms = [("untouched", {}, gen["T_comb"])] if kinds == ["comb"] else arms
            for j in range(4):
                arms.append((f"comb_c{j}", dict(alt_seed=cond["seed0"] * 1000 + h * 100 + fi * 10 + j, alt_W=gen["comb_W"],
                                               alt_class=j, alt_nclass=4), gen["T_comb"]))
        level = None
        for name, extra, Tc in arms:
            pre = os.path.join(scratch, f"arm_{fi}_{name}")
            m = sim(p, pre, T=t0 + Tc, t_out=gen["t_out"], dump=1, init_frame=1, restart=st["A"], seed=base["A"]["seed"],
                    seed_drive=base["A"]["seed_drive"], **extra)
            if p["drive"] == 1 and level is None:
                level = np.fromfile(pre + ".drive", dtype=np.int8)[:m["nreg"]].copy()   # levels in force after the fork
            comb = None
            if p["drive"] == 2 and (name.startswith("comb") or name == "untouched"):
                comb = dict(W=gen["comb_W"], zone=gen["comb_zone"], bins=gen["comb_bins"])
            out = extract.measures(pre, theta, horizons, level_at_fork=level if p["drive"] == 1 else None, Lr=p["Lr"], comb=comb)
            out.update(arm=name, fork=fi, t0=t0, hist=h, n_sub=m["n_sub"], checksum=m["final_checksum"])
            if name == "untouched" and p["drive"] == 1:
                out["level"] = level
            rows.append(out)
            for ext in (".fields", ".drive", ".ts", ".meta.json"):
                os.remove(pre + ext)
    shutil.rmtree(scratch, ignore_errors=True)
    res = cname, h, rows, {k: {kk: vv for kk, vv in v.items() if kk != "prefix"} for k, v in base.items()}, time.time() - t_start
    with open(part + ".tmp", "wb") as f:
        pickle.dump(res, f)
    os.replace(part + ".tmp", part)
    return res


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("config")
    ap.add_argument("--jobs", type=int, default=2)
    ap.add_argument("--only", default=None)
    ap.add_argument("--outdir", default=None)
    ap.add_argument("--scratch", default=os.environ.get("I002_SCRATCH", "/tmp/i002_scratch"))
    a = ap.parse_args()
    cfg = json.load(open(a.config))
    outdir = a.outdir or os.path.join(os.path.dirname(os.path.abspath(a.config)), "out")
    os.makedirs(outdir, exist_ok=True); os.makedirs(a.scratch, exist_ok=True)
    conds = [c for c in cfg["conditions"] if a.only is None or c in a.only.split(",")]
    for cname in conds:
        cond = cfg["conditions"][cname]
        parts = os.path.join(outdir, "parts"); os.makedirs(parts, exist_ok=True)   # per-history results, so an interrupted campaign resumes
        tasks = [(cname, cond, cfg["common"], h, a.scratch, cfg["general"], os.path.join(parts, f"{cname}_h{h}.pkl"))
                 for h in range(cond["n_hist"])]
        rows, bases = [], {}
        with Pool(a.jobs) as pool:
            for cn, h, r, b, secs in pool.imap_unordered(job, tasks):
                rows += r; bases[str(h)] = b
                print(f"{cn} history {h}: {len(r)} arms, {secs:.0f} s", flush=True)
        rows.sort(key=lambda r: (r["hist"], r["fork"], r["arm"]))
        arrs = {}
        for key in ("arm", "fork", "t0", "hist", "n_sub", "checksum", "n0"):
            arrs[key] = np.array([r[key] for r in rows])
        for key in ("n", "V", "cons", "umean", "n_hi", "n_lo", "V_hi", "V_lo", "surv", "surv_hi", "surv_lo", "win", "t"):
            have = [r for r in rows if key in r]
            if not have:
                continue
            L = max(len(r[key]) for r in have)
            shape = (len(rows), L) + np.shape(have[0][key])[1:]
            x = np.full(shape, np.nan, dtype=np.float32)
            for i, r in enumerate(rows):
                if key in r:
                    x[i, :len(r[key])] = r[key]
            arrs[key] = x
        lev = [(r["hist"], r["fork"], r["level"]) for r in rows if "level" in r]
        if lev:
            arrs["level_hist"] = np.array([x[0] for x in lev]); arrs["level_fork"] = np.array([x[1] for x in lev])
            arrs["level"] = np.array([x[2] for x in lev])
        np.savez_compressed(os.path.join(outdir, cname + ".npz"), **arrs)
        json.dump(dict(condition=cond, common=cfg["common"], general=cfg["general"], base=bases),
                  open(os.path.join(outdir, cname + ".meta.json"), "w"), indent=1, sort_keys=True)
        print(f"{cname}: wrote {len(rows)} arms", flush=True)


if __name__ == "__main__":
    main()
