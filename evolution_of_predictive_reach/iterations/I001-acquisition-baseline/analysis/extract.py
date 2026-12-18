"""I001: turn the frames of one M01 run into a compact table of samples.

Usage: extract.py <active_prefix> <out.npz> [--passive <passive_prefix>] [--theta 0.1]

Everything measured here is fixed in prereg.md (section Observation). This is
the observer: it reads frames written by rd1d and never feeds anything back.

Written to the .npz (all sample arrays are float32 unless noted):

  meta_json, drive_raw          the run's parameters and its drive log, so the
                                feed F(x, t) can be rebuilt for any (x, t)
  sample_t                      times of the sample frames (multiples of t_switch)
  p_*   subsystem samples       one row per subsystem per sample frame:
        p_k (index into sample_t), p_id (track identity), p_x (centroid),
        p_mass, p_width, p_vel, p_skew  (the four descriptors),
        p_peak, p_capture, p_extent, p_age
  q_*   passive medium, no V    the paired passive run sampled at the same
                                (x, t) as the subsystem rows:
        q_mean, q_slope, q_curv, q_dudt   (window of the fixed patch size)
                                (q_mean is stored as mean - 1; float16)
  g_*   passive patch           one row per gap between neighbouring subsystems
                                wide enough to hold a patch of width PATCH_W
                                clear of both by PATCH_MARGIN:
        g_k, g_x, g_mean, g_slope, g_curv, g_dudt
  h_*   narrow gap window       one row per gap wide enough for a window of
                                width GAP_W clear of both neighbours (nearly
                                every gap): h_k, h_x, h_mean, h_slope, h_curv,
                                h_dudt (float16)
  r_*   record probes           fixed probe positions probes_x, every sample
                                frame, rows ordered sample-major (row = i_sample
                                * len(probes_x) + i_probe):
        r_occ (uint8, occupied now), r_mean, r_slope, r_curv,
        r_past (uint8 bit field: bit j set if occupied RECORD_LAGS[j] ago),
        r_since (time since last occupied, capped at SINCE_CAP; 0 if occupied),
        r_future_u (float16, (n, len(RECORD_LEADS)): window-mean u later),
        r_future_occ (uint8 bit field, as r_past but for RECORD_LEADS)
  tr_*  tracks                  tr_birth_t, tr_end_t (nan if censored),
        tr_birth_kind, tr_end_kind (codes, see KINDS), tr_birth_x, tr_end_x
        (p_peak, p_capture, p_extent, p_age are float16)
  n_sub                         number of subsystems at every frame (int16);
                                frame i is at time frame_t0 + i * t_out
  ts_interval                   the run's global time series (.ts file) averaged
                                over each switch interval: columns t_end, mean_u,
                                mean_v, consumption rate, feed inflow rate
"""
import argparse
import json
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "lib"))
sys.path.insert(0, os.path.join(ROOT, "models", "M01-rd-spots"))
import m01io  # noqa: E402
from subsystems import Tracker, describe  # noqa: E402

# ---- fixed by prereg.md ----------------------------------------------------
THETA = 0.1              # subsystem threshold on v
PATCH_W = 3.2            # width of a passive patch (length units)
PATCH_MARGIN = 0.4       # clearance between a patch and the nearest subsystem
GAP_W = 0.8              # width of the narrow window placed at every gap midpoint
PROBE_SPACING = 16.0     # spacing of record probes
RECORD_LAGS = (10, 20, 40, 80, 160, 320, 640)     # time units before the sample
RECORD_LEADS = (10, 20, 40, 80, 160, 320, 640)    # time units after the sample
SINCE_CAP = 1000.0
EDGE_INTERVALS = 4       # sample frames keep this many switch intervals clear at both ends
KINDS = {"initial": 0, "division": 1, "merger": 2, "nucleation": 3, "extinction": 4, None: -1}
# -----------------------------------------------------------------------------


def window_stats(u, centres_idx, half, dx):
    """Mean, slope and curvature of u over windows of 2*half cells centred
    between cells centres_idx-1 and centres_idx (periodic). Least-squares
    quadratic fit u ~ a + b s + c s^2 in the offset s from the window centre;
    returns mean, b, c."""
    N = u.size
    off = np.arange(-half, half)
    idx = (np.asarray(centres_idx)[:, None] + off[None, :]) % N
    w = u[idx].astype(float)
    s = (off + 0.5) * dx
    s2 = s * s
    mean = w.mean(axis=1)
    slope = (w * s).sum(axis=1) / s2.sum()
    s2c = s2 - s2.mean()
    curv = (w * s2c).sum(axis=1) / (s2c * s2c).sum()
    return mean, slope, curv, idx


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("prefix")
    ap.add_argument("out")
    ap.add_argument("--passive", default=None)
    ap.add_argument("--theta", type=float, default=THETA)
    a = ap.parse_args()

    m = m01io.load_meta(a.prefix)
    t, U, V = m01io.load_fields(a.prefix, m)
    N, dx = m["N"], m["dx"]
    L = N * dx
    t_out = m["out_steps"] * m["dt"]
    t_switch = m["sw_steps"] * m["dt"]
    per = int(round(t_switch / t_out))
    nf = len(t)
    half = int(round(PATCH_W / dx / 2))
    passive = None
    if a.passive:
        mp = m01io.load_meta(a.passive)
        assert mp["seed_drive"] == m["seed_drive"] and mp["drive"] == m["drive"] and mp["N"] == N
        tp, Up, _ = m01io.load_fields(a.passive, mp)
        assert len(tp) == nf and np.allclose(tp, t)
        passive = Up

    # sample frames: t a multiple of t_switch, with EDGE_INTERVALS clear at both ends
    k_all = np.flatnonzero(np.abs((t / t_switch) - np.round(t / t_switch)) < 1e-9)
    lo, hi = t[0] + EDGE_INTERVALS * t_switch, t[-1] - EDGE_INTERVALS * t_switch
    max_rec = max(max(RECORD_LAGS), max(RECORD_LEADS))
    lo, hi = max(lo, t[0] + max_rec), min(hi, t[-1] - max_rec)
    samp = [k for k in k_all if lo - 1e-9 <= t[k] <= hi + 1e-9 and k >= 1]
    samp_set = {k: i for i, k in enumerate(samp)}

    probes_x = (np.arange(int(L / PROBE_SPACING)) + 0.5) * PROBE_SPACING
    probes_idx = np.round(probes_x / dx).astype(int)
    off = np.arange(-half, half)
    pidx = (probes_idx[:, None] + off[None, :]) % N
    occ = np.zeros((nf, len(probes_x)), dtype=bool)
    ubar = np.zeros((nf, len(probes_x)), dtype=np.float32)

    tracker = Tracker(a.theta, N)
    n_sub = np.zeros(nf, dtype=np.int16)
    P = {k: [] for k in ("k", "id", "x", "mass", "width", "vel", "skew", "peak", "capture", "extent", "age")}
    Q = {k: [] for k in ("mean", "slope", "curv", "dudt")}
    G = {k: [] for k in ("k", "x", "mean", "slope", "curv", "dudt")}
    H = {k: [] for k in ("k", "x", "mean", "slope", "curv", "dudt")}
    half_g = int(round(GAP_W / dx / 2))
    Rr = {k: [] for k in ("k", "occ", "mean", "slope", "curv")}
    track_x = {}            # id -> (birth_x, last_x)
    prev = None             # (ids, centroids) of the previous frame

    for f in range(nf):
        v = np.asarray(V[f])
        seg, ids = tracker.step(float(t[f]), v)
        n_sub[f] = len(seg)
        above = v > a.theta
        occ[f] = above[pidx].any(axis=1)
        need = (f in samp_set) or (f + 1 in samp_set)
        u = np.asarray(U[f])
        ubar[f] = u[pidx].mean(axis=1)
        # positions of tracks at birth and at their last frame (cheap centroid)
        if len(seg):
            mid = ((seg[:, 0] + 0.5 * seg[:, 1]) * dx) % L
            for j, i in enumerate(ids):
                if i not in track_x:
                    track_x[i] = [mid[j], mid[j]]
                else:
                    track_x[i][1] = mid[j]
        if not need:
            prev = None
            continue
        d = describe(u, v, seg, dx)
        if f in samp_set and prev is not None and len(seg):
            i_s = samp_set[f]
            pid, pcen = prev
            lookup = dict(zip(pid.tolist(), pcen.tolist()))
            for j, i in enumerate(ids.tolist()):
                if i not in lookup:
                    continue                       # track younger than one frame: no velocity
                dxc = d["centroid"][j] - lookup[i]
                dxc = (dxc + L / 2) % L - L / 2
                P["k"].append(i_s); P["id"].append(i); P["x"].append(d["centroid"][j])
                P["mass"].append(d["mass"][j]); P["width"].append(d["width"][j])
                P["vel"].append(dxc / t_out); P["skew"].append(d["skew"][j])
                P["peak"].append(d["peak"][j]); P["capture"].append(d["capture"][j])
                P["extent"].append(seg[j, 1] * dx)
                P["age"].append(t[f] - tracker.tracks[i]["birth_t"])
            n_new = len(P["k"]) - len(Q["mean"])
            if passive is not None and n_new:
                cidx = np.round(np.array(P["x"][-n_new:]) / dx).astype(int)
                up, up_prev = np.asarray(passive[f]), np.asarray(passive[f - 1])
                mean, slope, curv, idx = window_stats(up, cidx, half, dx)
                Q["mean"] += mean.tolist(); Q["slope"] += slope.tolist(); Q["curv"] += curv.tolist()
                Q["dudt"] += ((mean - up_prev[idx].astype(float).mean(axis=1)) / t_out).tolist()
            # passive patches: midpoints of gaps wide enough to keep clear of both neighbours
            if len(seg) >= 2:
                order = np.argsort(seg[:, 0])
                s0 = seg[order, 0]; e0 = s0 + seg[order, 1]          # run = [s0, e0) in cells
                nxt = np.roll(s0, -1).copy(); nxt[-1] += N
                gap = (nxt - e0) * dx
                u_prev = np.asarray(U[f - 1])
                for tab, width, hw in ((G, PATCH_W, half), (H, GAP_W, half_g)):
                    ok = gap >= width + 2 * PATCH_MARGIN - 1e-9
                    cidx = np.round((e0[ok] + nxt[ok]) / 2.0).astype(int)
                    if len(cidx):
                        mean, slope, curv, idx = window_stats(u, cidx, hw, dx)
                        assert not above[idx].any()
                        tab["k"] += [i_s] * len(cidx); tab["x"] += ((cidx * dx) % L).tolist()
                        tab["mean"] += mean.tolist(); tab["slope"] += slope.tolist(); tab["curv"] += curv.tolist()
                        tab["dudt"] += ((mean - u_prev[idx].astype(float).mean(axis=1)) / t_out).tolist()
            # record probes
            mean, slope, curv, _ = window_stats(u, probes_idx, half, dx)
            Rr["k"] += [i_s] * len(probes_x); Rr["occ"] += occ[f].astype(int).tolist()
            Rr["mean"] += mean.tolist(); Rr["slope"] += slope.tolist(); Rr["curv"] += curv.tolist()
        prev = (ids.copy(), d["centroid"].copy())

    # record probes: occupancy in the past and future, time since last occupied, later substrate
    rk = np.array(Rr["k"], dtype=int)
    rf = np.array(samp)[rk]                                       # frame index of each probe row
    rp = np.tile(np.arange(len(probes_x)), len(samp))
    assert len(rp) == len(rk)
    past = np.zeros(len(rk), dtype=np.uint8)
    fut = np.zeros(len(rk), dtype=np.uint8)
    for j, lag in enumerate(RECORD_LAGS):
        past |= (occ[rf - int(round(lag / t_out)), rp].astype(np.uint8) << j)
    fut_u = np.zeros((len(rk), len(RECORD_LEADS)), dtype=np.float16)
    for j, lead in enumerate(RECORD_LEADS):
        fj = rf + int(round(lead / t_out))
        fut |= (occ[fj, rp].astype(np.uint8) << j)
        fut_u[:, j] = ubar[fj, rp]
    # time since last occupied
    last = np.full(len(probes_x), -np.inf)
    since_frame = np.zeros((nf, len(probes_x)), dtype=np.float32)
    for f in range(nf):
        last = np.where(occ[f], t[f], last)
        since_frame[f] = np.minimum(t[f] - last, SINCE_CAP)
    since = since_frame[rf, rp]

    tr = tracker.tracks
    ts = m01io.load_ts(a.prefix)
    nint = len(ts) // per
    ts_int = ts[:nint * per].reshape(nint, per, -1)
    ts_interval = np.concatenate([ts_int[:, -1, :1], ts_int[:, :, 1:].mean(axis=1)], axis=1)
    f16 = np.float16
    out = dict(
        meta_json=json.dumps(m), drive_raw=np.fromfile(a.prefix + ".drive", dtype=np.int8),
        theta=a.theta, sample_t=t[samp], frame_t0=float(t[0]), t_out=t_out, n_sub=n_sub,
        ts_interval=ts_interval.astype(np.float32), probes_x=probes_x.astype(np.float32),
        record_lags=np.array(RECORD_LAGS), record_leads=np.array(RECORD_LEADS),
        tr_birth_t=np.array([x["birth_t"] for x in tr], dtype=np.float32),
        tr_end_t=np.array([np.nan if x["end_t"] is None else x["end_t"] for x in tr], dtype=np.float32),
        tr_birth_kind=np.array([KINDS[x["birth_kind"]] for x in tr], dtype=np.int8),
        tr_end_kind=np.array([KINDS[x["end_kind"]] for x in tr], dtype=np.int8),
        tr_birth_x=np.array([track_x[i][0] for i in range(len(tr))], dtype=np.float32),
        tr_end_x=np.array([track_x[i][1] for i in range(len(tr))], dtype=np.float32),
        r_past=past, r_future_occ=fut, r_future_u=fut_u, r_since=since.astype(f16),
        r_occ=np.array(Rr["occ"], dtype=np.uint8),
    )
    small = ("peak", "capture", "extent", "age")
    for key, val in P.items():
        out["p_" + key] = np.array(val, dtype=np.int16 if key == "k" else np.int32 if key == "id" else f16 if key in small else np.float32)
    for key, val in G.items():
        out["g_" + key] = np.array(val, dtype=np.int16 if key == "k" else np.float32)
    for key, val in H.items():
        out["h_" + key] = np.array(val, dtype=np.int16 if key == "k" else np.float32 if key == "x" else f16)
    for key in ("mean", "slope", "curv"):
        out["r_" + key] = np.array(Rr[key], dtype=np.float32)
    if passive is not None:
        for key, val in Q.items():
            v = np.array(val, dtype=float)
            out["q_" + key] = (v - 1.0 if key == "mean" else v).astype(f16)
    np.savez_compressed(a.out, **out)
    print(f"{os.path.basename(a.out)}: frames {nf}, sample frames {len(samp)}, subsystem rows {len(P['k'])}, "
          f"patch rows {len(G['k'])}, gap rows {len(H['k'])}, probe rows {len(rk)}, tracks {len(tr)}, "
          f"mean subsystems {n_sub.mean():.1f}, min {n_sub.min()}")


if __name__ == "__main__":
    main()
