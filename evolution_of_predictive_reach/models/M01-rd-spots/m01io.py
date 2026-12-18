"""Readers for the files written by rd1d (M01-rd-spots), and the feed F(x, t)
reconstructed from the drive log. Pure observation: nothing here feeds back
into a run."""
import json
import numpy as np


def load_meta(prefix):
    with open(prefix + ".meta.json") as f:
        return json.load(f)


def load_fields(prefix, meta=None, mmap=True):
    """Return (t, u, v): frame times and arrays of shape (nframes, N)."""
    meta = meta or load_meta(prefix)
    N, nf = meta["N"], meta["nframes"]
    if mmap:
        a = np.memmap(prefix + ".fields", dtype=np.float32, mode="r", shape=(nf, 2, N))
    else:
        a = np.fromfile(prefix + ".fields", dtype=np.float32).reshape(nf, 2, N)
    first = meta["burn_steps"] // meta["out_steps"] + 1
    t = (first + np.arange(nf)) * meta["out_steps"] * meta["dt"]
    return t, a[:, 0, :], a[:, 1, :]


def load_ts(prefix):
    return np.loadtxt(prefix + ".ts")


class Feed:
    """The feed F(x, t) of a run, rebuilt from its drive log.

    level(x, t) returns 0 or 1 (F_lo or F_hi); for the constant drive it
    returns 0 everywhere and value() returns the mid level."""

    def __init__(self, prefix=None, meta=None, raw=None):
        """Either a run prefix (reads <prefix>.meta.json and <prefix>.drive),
        or meta (dict) and raw (the bytes of the drive log as an int8 array)."""
        m = self.meta = meta or load_meta(prefix)
        self.drive = m["drive"]
        self.dx, self.N, self.Lr = m["dx"], m["N"], m["Lr"]
        self.Lr_len = self.Lr * self.dx
        self.L = self.N * self.dx
        self.t_switch = m["sw_steps"] * m["dt"]
        if raw is None:
            raw = np.fromfile(prefix + ".drive", dtype=np.int8)
        raw = np.asarray(raw, dtype=np.int8)
        if self.drive == 1:
            self.states = raw.reshape(-1, m["nreg"])      # (interval, region)
        elif self.drive == 2:
            self.g, self.g_min, self.c = raw, m["g_min"], m["c"]

    def level(self, x, t):
        x = np.asarray(x, dtype=float) % self.L
        t = np.asarray(t, dtype=float)
        if self.drive == 0:
            return np.zeros(np.broadcast(x, t).shape, dtype=np.int8)
        if self.drive == 1:
            # the level set at step k*sw_steps holds for t in (k, k+1] * t_switch
            # as seen in the frames (a frame at time t shows the state after the
            # step that ended at t), so use the interval containing t - eps.
            k = np.floor((t - 1e-9) / self.t_switch).astype(int)
            k = np.clip(k, 0, self.states.shape[0] - 1)
            r = np.floor(x / self.Lr_len).astype(int) % self.meta["nreg"]
            return self.states[k, r]
        # travelling pattern: not periodic. New random regions enter at x = 0,
        # so F(x, t + tau) = F(x - c tau, t) only while x - c tau >= 0.
        n = np.floor((x - self.c * t) / self.Lr_len).astype(int)
        return self.g[n - self.g_min]

    def value(self, x, t):
        m = self.meta
        if self.drive == 0:
            return np.full(np.broadcast(np.asarray(x), np.asarray(t)).shape, 0.5 * (m["F_lo"] + m["F_hi"]))
        return np.where(self.level(x, t) == 1, m["F_hi"], m["F_lo"])
