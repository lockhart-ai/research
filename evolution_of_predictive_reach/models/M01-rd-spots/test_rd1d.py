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


if __name__ == "__main__":
    test_diffusion_solver(); test_reaction_conserves_mass(); test_passive_relaxation_follows_feed()
    test_switching_statistics(); test_reproducible_and_observer_free()
    print("rd1d: all tests passed")
