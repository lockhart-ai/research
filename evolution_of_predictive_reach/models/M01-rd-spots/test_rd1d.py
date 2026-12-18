"""Tests of the M01 integrator against known answers, and of the two
properties the programme's rules require of it: the run is reproducible from
its seeds, and observation (writing frames) changes nothing.

Run: python3 models/M01-rd-spots/test_rd1d.py   (builds nothing; run make first)
"""
import os
import subprocess
import sys
import tempfile

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import m01io  # noqa: E402

BIN = os.path.join(HERE, "rd1d")
TMP = tempfile.mkdtemp(prefix="m01test_")


def run(tag, **kw):
    prefix = os.path.join(TMP, tag)
    subprocess.run([BIN] + [f"{k}={v}" for k, v in kw.items()] + [f"out={prefix}"], check=True)
    return prefix, m01io.load_meta(prefix)


def test_diffusion_solver():
    """Pure diffusion of a dip in u that straddles the periodic seam: mass is
    conserved and the variance of the dip grows by exactly 2 Du t."""
    T, Du, dx, N = 20.0, 1.0, 0.2, 1000
    p, m = run("diff", N=N, dx=dx, dt=0.1, Du=Du, Dv=0.01, F_lo=0, F_hi=0, drive=0, kappa=0, T=T, t_out=T,
               n_init=1, noV=1, Lr=100)
    # one bump is centred at L/2; check there (far from the seam) ...
    t, u, v = m01io.load_fields(p, m)
    x = (np.arange(N) + 0.5) * dx
    dip = 1.0 - np.asarray(u[-1], dtype=float)
    mass0 = 0.5 * 0.5 * np.sqrt(2 * np.pi)
    assert abs(dip.sum() * dx - mass0) < 1e-5
    xc = (x * dip).sum() / dip.sum()
    var = ((x - xc) ** 2 * dip).sum() / dip.sum()
    assert abs(xc - N * dx / 2) < 1e-4
    assert abs(var - (0.25 + 2 * Du * T)) < 2e-3 * (0.25 + 2 * Du * T)
    # ... and with two bumps, at L/4 and 3L/4, the field is symmetric under a
    # shift by L/2, which exercises the periodic corner terms of the solver
    p, m = run("diff2", N=N, dx=dx, dt=0.1, Du=Du, Dv=0.01, F_lo=0, F_hi=0, drive=0, kappa=0, T=400.0, t_out=400.0,
               n_init=2, noV=1, Lr=100)
    t, u, v = m01io.load_fields(p, m)
    u = np.asarray(u[-1], dtype=float)
    assert np.abs(u - np.roll(u, N // 2)).max() < 1e-6
    assert abs((1 - u).sum() * dx - 2 * mass0) < 1e-5
    # compare with the exact solution: a sum of periodic images of two Gaussians
    L, var = N * dx, 0.25 + 2 * Du * 400.0
    exact = np.zeros(N)
    for x0 in (L / 4, 3 * L / 4):
        for n in range(-3, 4):
            exact += mass0 / np.sqrt(2 * np.pi * var) * np.exp(-(x - x0 - n * L) ** 2 / (2 * var))
    assert np.abs((1 - u) - exact).max() < 1e-2 * exact.max()


def test_reaction_conserves_mass():
    """With no feed, no decay and no noise, the reaction turns u into v one
    for one, so the integral of u + v is constant."""
    p, m = run("cons", N=500, dx=0.2, dt=0.1, F_lo=0, F_hi=0, drive=0, kappa=0, T=200, t_out=10, n_init=2, Lr=100)
    t, u, v = m01io.load_fields(p, m)
    tot = (np.asarray(u, dtype=float) + np.asarray(v, dtype=float)).sum(axis=1)
    assert np.abs(tot - tot[0]).max() < 1e-3 * 500 * 1e-2   # float32 frames
    assert np.asarray(v[-1]).mean() > 2 * np.asarray(v[0]).mean()  # the reaction did run


def test_passive_relaxation_follows_feed():
    """No V, no diffusion, no noise: 1 - u decays at the local feed rate, so
    the decay rate measured between frames must equal the feed rebuilt from
    the drive log by m01io.Feed, for the switching and the travelling drive."""
    for drive, p_stay in ((1, 0.7), (2, 0.5)):
        dt = 0.1
        p, m = run(f"relax{drive}", N=400, dx=0.2, dt=dt, Du=0, F_lo=0.01, F_hi=0.05, drive=drive, p_stay=p_stay,
                   Lr=25, t_switch=10 if drive == 1 else 10.3, T=100, t_out=dt, noV=1, n_init=0, u0=0.2, seed_drive=7)
        # (t_switch = 10.3 for the travelling drive keeps region edges off exact
        # cell-centre ties, where C and numpy may round a boundary differently
        # for a single cell at a single instant)
        feed = m01io.Feed(p, m)
        t, u, v = m01io.load_fields(p, m)
        g = 1.0 - np.asarray(u, dtype=float)
        ratio = g[1:] / g[:-1]                               # = 1 - F dt for the step that ended at t[1:]
        F_meas = (1.0 - ratio) / dt
        x = (np.arange(m["N"]) + 0.5) * m["dx"]
        # switching: the level in force during a step ending at t is level(x, t)
        # travelling: the step ending at t used the pattern at t - dt
        tt = t[1:, None] if drive == 1 else t[1:, None] - dt
        F_log = feed.value(x[None, :], tt)
        assert np.abs(F_meas - F_log).max() < 2e-4, (drive, np.abs(F_meas - F_log).max())
        lev = feed.level(x[None, :], tt)
        assert 0.3 < lev.mean() < 0.7
        if drive == 1:
            s = feed.states
            assert s.shape[1] == m["nreg"] and s.shape[0] >= 10
        else:
            # translation: the feed at x at time t + tau is the feed now at
            # x - c tau, for points far enough from the inflow edge x = 0. The
            # pattern is NOT periodic: new random regions enter at x = 0, so the
            # identity does not wrap around the seam.
            tau = 3.7
            ok = x - feed.c * tau >= 0
            a = feed.level(x[ok], 50.0 + tau)
            b = feed.level(x[ok] - feed.c * tau, 50.0)
            assert (a == b).all()
            assert ok.sum() > 0.9 * x.size


def test_switching_statistics():
    """The drive log has the requested persistence."""
    p, m = run("sw", N=4000, dx=0.2, dt=0.1, drive=1, p_stay=0.9, Lr=25, t_switch=1, T=2000, t_out=2000, noV=1, n_init=0,
               seed_drive=3)
    s = m01io.Feed(p, m).states
    stay = (s[1:] == s[:-1]).mean()
    assert abs(stay - 0.9) < 0.005
    assert abs(s.mean() - 0.5) < 0.02


def test_reproducible_and_observer_free():
    """Same seeds give the same final state bit for bit; a different noise
    seed gives a different one; switching frame output off changes nothing."""
    kw = dict(N=1000, dx=0.2, dt=0.1, kappa=0.09, F_lo=0.01, F_hi=0.05, drive=1, p_stay=0.9, Lr=125, t_switch=100,
              sigma_u=0.002, sigma_v=0.02, T=600, t_out=10, n_init=4, seed_drive=5)
    a = run("a", seed=1, **kw)[1]["final_checksum"]
    b = run("b", seed=1, **kw)[1]["final_checksum"]
    c = run("c", seed=2, **kw)[1]["final_checksum"]
    d = run("d", seed=1, dump=0, **kw)[1]["final_checksum"]
    assert a == b and a != c and a == d


# ---- restart facility (I002) ----------------------------------------------

SCI = dict(N=1000, dx=0.2, dt=0.1, kappa=0.09, F_lo=0.01, F_hi=0.05, Lr=125, t_switch=100,
           sigma_u=0.002, sigma_v=0.02, t_out=10, n_init=4, seed=11, seed_drive=5)


def _same_tail(p_full, m_full, p_rest, m_rest):
    """Frames, time series and drive log of a restarted run equal the tail of
    the uninterrupted run, bit for bit."""
    tf, uf, vf = m01io.load_fields(p_full, m_full, mmap=False)
    tr, ur, vr = m01io.load_fields(p_rest, m_rest, mmap=False)
    assert len(tr) > 0 and np.array_equal(tf[-len(tr):], tr)
    assert np.array_equal(uf[-len(tr):], ur) and np.array_equal(vf[-len(tr):], vr)
    a = open(p_full + ".ts").read().splitlines()
    b = open(p_rest + ".ts").read().splitlines()[1:]
    assert len(b) > 0 and a[-len(b):] == b
    if m_full["drive"] == 1:
        da = np.fromfile(p_full + ".drive", dtype=np.int8).reshape(-1, m_full["nreg"])
        db = np.fromfile(p_rest + ".drive", dtype=np.int8).reshape(-1, m_full["nreg"])
        k0 = m_rest["first_interval"]
        assert np.array_equal(da[k0:], db)
    elif m_full["drive"] == 2:
        assert open(p_full + ".drive", "rb").read() == open(p_rest + ".drive", "rb").read()


def test_restart_bit_for_bit():
    """Write the state, restart from it, and compare with the uninterrupted
    run: final-state checksum, every later frame, the time series and the
    drive log are identical. Checked for all three drives, for a state saved
    at a switch instant, inside a switch interval, and at a step that is not a
    frame time (so the running averages of the time series are restored too);
    and for a restart of a restart."""
    for drive, p_stay in ((0, 0.9), (1, 0.9), (1, 0.5), (2, 0.5)):
        kw = dict(SCI, drive=drive, p_stay=p_stay)
        pf, mf = run(f"full{drive}{p_stay}", T=700, save_times="300,350,412.3", **kw)
        for step in (3000, 3500, 4123):
            pr, mr = run(f"rest{drive}{p_stay}_{step}", T=700, restart=f"{pf}.s{step}.state", **kw)
            assert mr["final_checksum"] == mf["final_checksum"], (drive, step)
            assert mr["restart_step"] == step
            _same_tail(pf, mf, pr, mr)
        # restart of a restart, and a restart that itself saves a state
        p1, m1 = run(f"chain1_{drive}{p_stay}", T=500, restart=f"{pf}.s3000.state", save_times="455.5", **kw)
        p2, m2 = run(f"chain2_{drive}{p_stay}", T=700, restart=f"{p1}.s4555.state", **kw)
        assert m2["final_checksum"] == mf["final_checksum"]
        # the dynamics of the restarted run do not depend on frame output
        p3, m3 = run(f"nodump{drive}{p_stay}", T=700, restart=f"{pf}.s3500.state", dump=0, **kw)
        assert m3["final_checksum"] == mf["final_checksum"]
    # saving states does not change the run that saves them
    kw = dict(SCI, drive=1, p_stay=0.9)
    a = run("nosave", T=700, **kw)[1]["final_checksum"]
    b = run("withsave", T=700, save_times="300,350,412.3", **kw)[1]["final_checksum"]
    assert a == b


def test_restart_options():
    """Field substitution, masks, fresh streams and the initial frame."""
    kw = dict(SCI, drive=1, p_stay=0.9)
    pa, ma = run("optA", T=700, save_times="350", **kw)
    pb, mb = run("optB", T=350, save_times="350", **dict(kw, seed=12, seed_drive=6))
    sa, sb = pa + ".s3500.state", pb + ".s3500.state"
    A, B = m01io.read_state(sa), m01io.read_state(sb)
    N = kw["N"]
    assert int(A["hdr"]["step"]) == 3500 and A["u"].size == N and A["drive_state"].size == ma["nreg"]
    assert not np.array_equal(A["u"], B["u"])
    # substituting a state's own fields is the identity
    p, m = run("optSelf", T=700, restart=sa, sub_u=sa, sub_v=sa, **kw)
    assert m["final_checksum"] == ma["final_checksum"] and m["n_sub"] == N
    # python writer reproduces the file byte for byte
    m01io.write_state(os.path.join(TMP, "copy.state"), A)
    assert open(os.path.join(TMP, "copy.state"), "rb").read() == open(sa, "rb").read()
    # whole-ring substitution of u only; zero steps; the initial frame shows it
    p, m = run("optU", T=350, restart=sa, sub_u=sb, init_frame=1, **kw)
    t, u, v = m01io.load_fields(p, m, mmap=False)
    assert len(t) == 1 and t[0] == 350.0
    assert np.array_equal(u[0], B["u"].astype(np.float32)) and np.array_equal(v[0], A["v"].astype(np.float32))
    # masked substitution of both fields
    mask = np.zeros(N, dtype=np.uint8); mask[100:300] = 1; mask[990:] = 1
    mpath = os.path.join(TMP, "mask.bin"); mask.tofile(mpath)
    p, m = run("optM", T=350, restart=sa, sub_u=sb, sub_v=sb, sub_mask=mpath, init_frame=1, **kw)
    t, u, v = m01io.load_fields(p, m, mmap=False)
    assert m["n_sub"] == int(mask.sum())
    assert np.array_equal(u[0], np.where(mask, B["u"], A["u"]).astype(np.float32))
    assert np.array_equal(v[0], np.where(mask, B["v"], A["v"]).astype(np.float32))
    # the continuation after a substitution uses A's drive: same drive log as A's own continuation
    p, m = run("optM2", T=700, restart=sa, sub_u=sb, sub_v=sb, sub_mask=mpath, init_frame=1, **kw)
    pr, mr = run("optA2", T=700, restart=sa, init_frame=1, **kw)
    assert open(p + ".drive", "rb").read() == open(pr + ".drive", "rb").read()
    assert m["final_checksum"] != mr["final_checksum"] and mr["final_checksum"] == ma["final_checksum"]
    t, u, v = m01io.load_fields(pr, mr, mmap=False)
    assert len(t) == 36 and t[0] == 350.0 and t[1] == 360.0 and np.array_equal(u[0], A["u"].astype(np.float32))
    # a donor state written from python is read by rd1d
    D = dict(hdr=A["hdr"], u=np.roll(B["u"], 125), v=np.roll(B["v"], 125), drive_state=A["drive_state"])
    dpath = os.path.join(TMP, "donor.state"); m01io.write_state(dpath, D)
    p, m = run("optD", T=350, restart=sa, sub_u=dpath, sub_v=dpath, init_frame=1, **kw)
    t, u, v = m01io.load_fields(p, m, mmap=False)
    assert np.array_equal(u[0], np.roll(B["u"], 125).astype(np.float32))
    # fresh noise stream: differs from the continuation, reproducible, same drive
    n1 = run("optN1", T=700, restart=sa, reseed_noise=1, **dict(kw, seed=77))
    n2 = run("optN2", T=700, restart=sa, reseed_noise=1, **dict(kw, seed=77))
    assert n1[1]["final_checksum"] == n2[1]["final_checksum"] != ma["final_checksum"]
    assert open(n1[0] + ".drive", "rb").read() == open(pr + ".drive", "rb").read()
    # fresh drive stream: the levels in force at the restart are kept, later ones differ
    kwl = dict(kw, Lr=25)   # 40 regions
    pl, ml = run("optL", T=1250, save_times="350", **kwl)
    d1 = run("optD1", T=1250, restart=pl + ".s3500.state", reseed_drive=1, **dict(kwl, seed_drive=99))
    d0 = run("optD0", T=1250, restart=pl + ".s3500.state", **kwl)
    s1 = np.fromfile(d1[0] + ".drive", dtype=np.int8).reshape(-1, 40)
    s0 = np.fromfile(d0[0] + ".drive", dtype=np.int8).reshape(-1, 40)
    assert s1.shape == s0.shape == (10, 40)                 # the levels in force, then nine switches
    assert np.array_equal(s1[0], s0[0]) and not np.array_equal(s1[1:], s0[1:])
    assert (s1[1:] == s1[:-1]).mean() > 0.8                 # same law (p_stay = 0.9)
    f = m01io.Feed(d0[0], d0[1])
    full = m01io.Feed(pl, ml)
    x = (np.arange(kwl["N"]) + 0.5) * kwl["dx"]
    for tt in (350.5, 400.0, 400.5, 777.0, 1250.0):
        assert np.array_equal(f.level(x, tt), full.level(x, tt))
    # a parameter that differs from the saved run is refused
    r = subprocess.run([BIN] + [f"{k}={v}" for k, v in dict(kw, kappa=0.08, T=700, restart=sa).items()] + [f"out={TMP}/bad"],
                       capture_output=True)
    assert r.returncode != 0


def test_travelling_restart_options():
    """Drive 2 on restart, checked on passive medium (no V, no diffusion),
    where 1 - u decays at the local feed rate: a fresh drive stream keeps what
    is inside the domain and changes what enters later; the comb option
    changes the feed on its own cells only, from the restart on, and the
    python reader rebuilds it."""
    dt = 0.1
    kw = dict(N=400, dx=0.2, dt=dt, Du=0, F_lo=0.01, F_hi=0.05, drive=2, p_stay=0.5, Lr=25, t_switch=10.3, t_out=dt,
              noV=1, n_init=0, u0=0.2, seed_drive=7)
    pf, mf = run("travF", T=60, save_times="20", T_drive=100, **kw)
    x = (np.arange(400) + 0.5) * 0.2

    def measured(p, m):
        t, u, v = m01io.load_fields(p, m, mmap=False)
        gg = 1.0 - np.asarray(u, dtype=float)
        return t[1:], (1.0 - gg[1:] / gg[:-1]) / dt

    full = m01io.Feed(pf, mf)
    # plain restart, running beyond the first run's T but inside T_drive
    p0, m0 = run("trav0", T=90, restart=pf + ".s200.state", init_frame=1, **kw)
    t, F = measured(p0, m0)
    assert np.abs(F - full.value(x[None, :], t[:, None] - dt)).max() < 2e-4
    r = subprocess.run([BIN] + [f"{k}={v}" for k, v in dict(kw, T=200, restart=pf + ".s200.state").items()] + [f"out={TMP}/bad2"],
                       capture_output=True)
    assert r.returncode != 0                                # beyond the range drawn
    # fresh drive stream
    p1, m1 = run("trav1", T=90, restart=pf + ".s200.state", reseed_drive=1, init_frame=1, **dict(kw, seed_drive=8))
    f1 = m01io.Feed(p1, m1)
    assert np.array_equal(f1.level(x, 20.0), full.level(x, 20.0))          # inside the domain now: kept
    assert not np.array_equal(f1.level(x, 85.0), full.level(x, 85.0))      # entered later: redrawn
    xin = x - full.c * (85.0 - 20.0) >= 0                                   # points whose level at 85 was inside at 20
    assert np.array_equal(f1.level(x[xin], 85.0), full.level(x[xin], 85.0))
    t, F = measured(p1, m1)
    assert np.abs(F - f1.value(x[None, :], t[:, None] - dt)).max() < 2e-4
    # comb: cells of class 1 of 4 (width 50 cells) follow an independent sequence
    p2, m2 = run("trav2", T=90, restart=pf + ".s200.state", alt_seed=5, alt_W=50, alt_class=1, alt_nclass=4, init_frame=1, **kw)
    f2 = m01io.Feed(p2, m2)
    t, F = measured(p2, m2)
    assert np.abs(F - f2.value(x[None, :], t[:, None] - dt)).max() < 2e-4
    alt = (np.arange(400) // 50) % 4 == 1
    lev2, lev0 = f2.level(x[None, :], t[:, None] - dt), full.level(x[None, :], t[:, None] - dt)
    assert np.array_equal(lev2[:, ~alt], lev0[:, ~alt])                    # unchanged off the comb
    frac = (lev2[:, alt] != lev0[:, alt]).mean()
    assert 0.25 < frac < 0.75                                              # independent on the comb
    # with the comb switched off the restart is the plain continuation
    assert m0["final_checksum"] == run("trav3", T=90, restart=pf + ".s200.state", alt_seed=5, alt_W=0, **kw)[1]["final_checksum"]


if __name__ == "__main__":
    test_diffusion_solver(); test_reaction_conserves_mass(); test_passive_relaxation_follows_feed()
    test_switching_statistics(); test_reproducible_and_observer_free()
    test_restart_bit_for_bit(); test_restart_options(); test_travelling_restart_options()
    print("rd1d: all tests passed")
