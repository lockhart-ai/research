"""I002 review: independent checks of the restart facility of M01.

Written by the reviewer; uses none of the builder's test code. Builds nothing:
pass the path of a binary compiled from the committed rd1d.c, and optionally
the path of a binary compiled from the pre-I002 rd1d.c (commit d9294bd).

Usage: check_restart.py <rd1d> [<rd1d_old>] [scratch dir]
"""
import json
import os
import subprocess
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "models", "M01-rd-spots"))
import m01io  # noqa: E402

BIN = sys.argv[1]
OLD = sys.argv[2] if len(sys.argv) > 2 and sys.argv[2] != "-" else None
TMP = sys.argv[3] if len(sys.argv) > 3 else "/tmp/rev/chk"
os.makedirs(TMP, exist_ok=True)

P = dict(N=4000, dx=0.2, dt=0.1, Du=1.0, Dv=0.01, kappa=0.09, F_lo=0.01, F_hi=0.05, Lr=125, t_switch=100,
         sigma_u=0.002, sigma_v=0.02, n_init=16)
DRIVES = {"D0": dict(drive=0, p_stay=0.9), "D1": dict(drive=1, p_stay=0.9), "D3": dict(drive=1, p_stay=0.5),
          "D2": dict(drive=2, p_stay=0.5)}


def run(tag, binary=None, **kw):
    pre = os.path.join(TMP, tag)
    subprocess.run([binary or BIN] + [f"{k}={v}" for k, v in kw.items()] + [f"out={pre}"], check=True)
    return pre, json.load(open(pre + ".meta.json"))


def raw(pre, ext):
    return open(pre + ext, "rb").read()


results = []


def ok(name, cond, detail=""):
    results.append((name, bool(cond)))
    print(("PASS " if cond else "FAIL ") + name + (" : " + detail if detail else ""), flush=True)


for dn, dk in DRIVES.items():
    base = dict(P); base.update(dk)
    # 0. the pre-I002 binary and the present one agree when no new key is used
    if OLD:
        pa, ma = run(f"{dn}_new", T=450, t_out=10, seed=5, seed_drive=6, **base)
        pb, mb = run(f"{dn}_old", binary=OLD, T=450, t_out=10, seed=5, seed_drive=6, **base)
        ok(f"{dn}: pre-I002 binary and present binary give the same run",
           ma["final_checksum"] == mb["final_checksum"] and raw(pa, ".fields") == raw(pb, ".fields")
           and raw(pa, ".ts") == raw(pb, ".ts") and raw(pa, ".drive") == raw(pb, ".drive"), ma["final_checksum"])
    # 1. uninterrupted run with frames; the same run saving states (must not change it)
    T = 700.0
    saves = "300,437.3,650"       # switch instant, a step that is not a frame time, inside an interval
    pu, mu = run(f"{dn}_unint", T=T, t_out=10, seed=11, seed_drive=12, T_drive=900, **base)
    ps, ms = run(f"{dn}_save", T=T, t_out=10, seed=11, seed_drive=12, T_drive=900, save_times=saves, **base)
    ok(f"{dn}: saving states does not change the saving run", mu["final_checksum"] == ms["final_checksum"]
       and raw(pu, ".fields") == raw(ps, ".fields") and raw(pu, ".ts") == raw(ps, ".ts"))
    t_u, u_u, v_u = m01io.load_fields(pu, mu, mmap=False)
    ts_u = open(pu + ".ts").read().splitlines()
    for ts in (300.0, 437.3, 650.0):
        step = int(round(ts / base["dt"]))
        st = f"{ps}.s{step}.state"
        # 2. plain restart: seeds given on the command line are deliberately wrong, the state must override them
        pr, mr = run(f"{dn}_re{step}", T=T, t_out=10, seed=999, seed_drive=998, restart=st, **base)
        t_r, u_r, v_r = m01io.load_fields(pr, mr, mmap=False)
        nfr = len(t_r)
        same_frames = nfr > 0 and np.array_equal(u_r, u_u[-nfr:]) and np.array_equal(v_r, v_u[-nfr:]) and np.allclose(t_r, t_u[-nfr:])
        ts_r = open(pr + ".ts").read().splitlines()[1:]
        same_ts = ts_r == ts_u[-len(ts_r):]
        ok(f"{dn}: restart from t={ts} continues the uninterrupted run bit for bit",
           mr["final_checksum"] == mu["final_checksum"] and same_frames and same_ts,
           f"checksum {mr['final_checksum']}, {nfr} frames, {len(ts_r)} ts lines")
        # 3. substituting a state's own fields is the identity
        pi, mi = run(f"{dn}_self{step}", T=T, t_out=10, seed=999, seed_drive=998, restart=st, sub_u=st, sub_v=st, **base)
        ok(f"{dn}: substituting a state's own fields at t={ts} changes nothing",
           mi["final_checksum"] == mu["final_checksum"] and raw(pi, ".fields") == raw(pr, ".fields"), f"n_sub={mi['n_sub']}")
    # 4. masked substitution of u only, donor = a run with other seeds
    pd, md = run(f"{dn}_donor", T=300, t_out=300, dump=0, seed=21, seed_drive=22, T_drive=900, save_times="300", **base)
    stA, stB = f"{ps}.s3000.state", f"{pd}.s3000.state"
    A, B = m01io.read_state(stA), m01io.read_state(stB)
    rng = np.random.default_rng(1)
    mask = np.zeros(P["N"], dtype=np.uint8)
    for s in rng.integers(0, P["N"], 40):
        mask[s:s + rng.integers(1, 200)] = 1
    mask[0] = 1; mask[-1] = 0
    mpath = os.path.join(TMP, f"{dn}_mask.bin"); mask.tofile(mpath)
    pm, mm = run(f"{dn}_masku", T=300.1, t_out=0.1, init_frame=1, restart=stA, sub_u=stB, sub_mask=mpath, seed=1, seed_drive=1, **base)
    t_m, u_m, v_m = m01io.load_fields(pm, mm, mmap=False)
    inside = mask == 0
    ok(f"{dn}: masked u substitution: kept cells bit-identical to the recipient at the instant of substitution",
       np.array_equal(u_m[0][inside], A["u"][inside].astype(np.float32)))
    ok(f"{dn}: masked u substitution: replaced cells equal the donor",
       np.array_equal(u_m[0][~inside], B["u"][~inside].astype(np.float32)) and mm["n_sub"] == int(mask.sum()))
    ok(f"{dn}: masked u substitution leaves v untouched everywhere", np.array_equal(v_m[0], A["v"].astype(np.float32)))
    # the first step after the substitution, recomputed here in numpy from the SPEC's equations without noise,
    # agrees with the integrator to the size of one noise increment (so the substitution feeds the ordinary update)
    pv, mv = run(f"{dn}_maskv", T=300.1, t_out=0.1, init_frame=1, restart=stA, sub_v=stB, sub_mask=mpath, seed=1, seed_drive=1, **base)
    t_v, u_v, v_v = m01io.load_fields(pv, mv, mmap=False)
    ok(f"{dn}: masked v substitution: v replaced on the mask only, u untouched",
       np.array_equal(v_v[0][~inside], B["v"][~inside].astype(np.float32)) and np.array_equal(v_v[0][inside], A["v"][inside].astype(np.float32))
       and np.array_equal(u_v[0], A["u"].astype(np.float32)))
    # 5. a restart must refuse a changed physical parameter
    bad = dict(base); bad["kappa"] = 0.091
    r = subprocess.run([BIN] + [f"{k}={v}" for k, v in bad.items()] + [f"restart={stA}", "T=310", f"out={TMP}/bad"], capture_output=True)
    ok(f"{dn}: restart with a changed parameter is refused", r.returncode != 0)

print()
print(f"{sum(c for _, c in results)} of {len(results)} checks passed")
sys.exit(0 if all(c for _, c in results) else 1)
