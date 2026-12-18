"""I008: base histories, forks and arms under the jump rotation (drive 3 of M01).

Usage: run.py <configs.json> [--jobs 2] [--only H3,H1] [--outdir runs/out]

For every condition (a set of histories with one base jump s_h) and every
history h the script runs one base history of M01 under drive 3 with
jump_s = s_h and saves its full state at every fork time (all are switch
instants). Every arm is a restart from one of those states: same fields,
same noise stream, same levels in force, and a jump s that may differ from
the fork on. Nothing is substituted in these arms.

  s<+1|-1|+3|-3|+5>   restart with jump_s = s, continued for T_cont

Displacement arms (secondary analysis, only for conditions that list them):
both fields are rotated on the ring by d cells and the run continues under
the unchanged drive with the history's own jump.

  lead<d>   new(x) = old(x - d): each point receives the fields that stood d towards low x
  lag<d>    new(x) = old(x + d)

Measures are extracted from the frames (analysis/extract.py); frames and
states are deleted; one file <outdir>/<condition>_h<h>.npz is written per
history. A history whose file exists is skipped, so an interrupted campaign
resumes where it stopped; delete the files to rerun from nothing.

The driver follows I002's runs/run.py (subprocess calls of rd1d, one job per
history, measures extracted and scratch deleted per history).
"""
import argparse
import json
import os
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
              "drive", "p_stay", "jump_lags", "jump_set")


def sim(params, prefix, **extra):
    p = {k: params[k] for k in MODEL_KEYS if k in params}
    p.update(extra)
    subprocess.run([BIN] + [f"{k}={v}" for k, v in p.items()] + [f"out={prefix}"], check=True)
    return m01io.load_meta(prefix)


def job(args):
    cname, cond, common, h, scratch_root, gen, outfile = args
    if os.path.exists(outfile):
        return cname, h, 0.0, "kept"
    t_start = time.time()
    p = dict(common); p["drive"] = 3
    p.update({k: v for k, v in cond.items() if k in MODEL_KEYS})      # a condition may name its own pattern law (jump_set)
    dt, Lr = p["dt"], p["Lr"]
    scratch = os.path.join(scratch_root, f"{cname}_h{h}")
    shutil.rmtree(scratch, ignore_errors=True); os.makedirs(scratch)
    seed = cond["seed0"] + 10 * h + 1
    s_h = cond["s_base"]
    fork_times = list(cond["forks"])
    T_cont, T_disp = gen["T_cont"], gen.get("T_disp", 0)
    pre = os.path.join(scratch, "base")
    mb = sim(p, pre, T=max(fork_times), t_out=max(fork_times), dump=0, seed=seed, seed_drive=seed, jump_s=s_h,
             save_times=",".join(str(t) for t in fork_times))
    pattern = np.fromfile(pre + ".drive", dtype=np.int8).reshape(-1, mb["nreg"])[0]
    kw = dict(theta=gen["theta"], horizons=gen["horizons"], Lr=Lr, edge=gen["edge_cells"], bin_len=gen["bin_len"],
              track_until=max(gen["horizons"]))
    rows, ident = [], []
    for tf in fork_times:
        step = int(round(tf / dt))
        state = f"{pre}.s{step}.state"
        st = m01io.read_state(state)
        for s in cond["arms"]:
            a = os.path.join(scratch, "arm")
            # the arm with the history's own jump also writes its final state, to be compared with the base history's
            extra = dict(save_times=str(tf + T_cont)) if s == s_h and (tf + T_cont) in fork_times else {}
            sim(p, a, restart=state, T=tf + T_cont, t_out=gen["t_out"], init_frame=1, seed=seed, seed_drive=seed, jump_s=s, **extra)
            m = extract.measures(a, **kw)
            if extra:
                fin = m01io.read_state(f"{a}.s{int(round((tf + T_cont) / dt))}.state")
                ref = m01io.read_state(f"{pre}.s{int(round((tf + T_cont) / dt))}.state")
                ident.append(bool(np.array_equal(fin["u"], ref["u"]) and np.array_equal(fin["v"], ref["v"])))
            rows.append(dict(kind="jump", s=s, d=0, t_fork=tf, levels_before=st["drive_state"].copy(), **m))
        for d in cond.get("disp_cells", []):
            # both fields rotated by d cells; the drive, its jump and the noise stream are the history's own
            donor = os.path.join(scratch, "donor.state")
            m01io.write_state(donor, dict(hdr=st["hdr"], u=np.roll(st["u"], d), v=np.roll(st["v"], d), drive_state=st["drive_state"]))
            a = os.path.join(scratch, "arm")
            sim(p, a, restart=state, sub_u=donor, sub_v=donor, T=tf + T_disp, t_out=gen["t_out"], init_frame=1, seed=seed,
                seed_drive=seed, jump_s=s_h)
            m = extract.measures(a, **dict(kw, horizons=[H for H in gen["horizons"] if H <= T_disp], track_until=T_disp))
            rows.append(dict(kind="disp", s=s_h, d=d, t_fork=tf, levels_before=st["drive_state"].copy(), **m))
    shutil.rmtree(scratch, ignore_errors=True)
    jr = [r for r in rows if r["kind"] == "jump"]
    dr = [r for r in rows if r["kind"] == "disp"]
    out = dict(pattern=pattern, seed=seed, s_base=s_h, jump_draws=mb["jump_draws"], base_checksum=mb["final_checksum"],
               identity_checks=np.array(ident),
               t=jr[0]["t"], arm_s=np.array([r["s"] for r in jr]), arm_tfork=np.array([r["t_fork"] for r in jr]),
               n=np.array([r["n"] for r in jr], dtype=np.float32), V=np.array([r["V"] for r in jr], dtype=np.float32),
               cons=np.array([r["cons"] for r in jr], dtype=np.float32), zone=np.array([r["zone"] for r in jr]),
               surv=np.array([r["surv"] for r in jr]), n0=np.array([r["n0"] for r in jr]),
               levels=np.array([r["levels"] for r in jr]), levels_before=np.array([r["levels_before"] for r in jr]),
               checksum=np.array([r["checksum"] for r in jr]), horizons=np.array(gen["horizons"]))
    if dr:
        out.update(disp_t=dr[0]["t"], disp_d=np.array([r["d"] for r in dr]), disp_tfork=np.array([r["t_fork"] for r in dr]),
                   disp_n=np.array([r["n"] for r in dr], dtype=np.float32), disp_V=np.array([r["V"] for r in dr], dtype=np.float32),
                   disp_cons=np.array([r["cons"] for r in dr], dtype=np.float32), disp_surv=np.array([r["surv"] for r in dr]),
                   disp_n0=np.array([r["n0"] for r in dr]), disp_checksum=np.array([r["checksum"] for r in dr]))
    tmp = outfile + ".tmp.npz"
    np.savez_compressed(tmp, **out)
    os.replace(tmp, outfile)
    return cname, h, time.time() - t_start, "ran"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("config"); ap.add_argument("--jobs", type=int, default=2); ap.add_argument("--only", default="")
    ap.add_argument("--outdir", default=os.path.join(HERE, "out")); ap.add_argument("--scratch", default="/tmp/i008_scratch")
    a = ap.parse_args()
    with open(a.config) as f:
        cfg = json.load(f)
    os.makedirs(a.outdir, exist_ok=True)
    only = [x for x in a.only.split(",") if x]
    jobs = []
    for cname, cond in cfg["conditions"].items():
        if only and cname not in only:
            continue
        for h in range(cond["n_hist"]):
            jobs.append((cname, cond, cfg["common"], h, a.scratch, cfg["general"], os.path.join(a.outdir, f"{cname}_h{h}.npz")))
    # interleave the conditions so that an interrupted campaign has histories of each
    jobs.sort(key=lambda j: (j[3], j[0]))
    t0 = time.time()
    with Pool(a.jobs) as pool:
        for cname, h, sec, what in pool.imap_unordered(job, jobs):
            print(f"{cname} h{h} {what} {sec:.0f} s (elapsed {time.time() - t0:.0f} s)", flush=True)


if __name__ == "__main__":
    main()
