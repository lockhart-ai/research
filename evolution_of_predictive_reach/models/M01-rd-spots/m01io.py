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
    if meta.get("init_frame"):
        # the first frame is the state before the first step (restart facility)
        t = np.concatenate([[meta.get("restart_step", 0) * meta["dt"]],
                            (first + np.arange(nf - 1)) * meta["out_steps"] * meta["dt"]])
    else:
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
        if self.drive in (1, 3):                          # 3: jump rotation (I008), logged like drive 1
            self.states = raw.reshape(-1, m["nreg"])      # (interval, region)
            self.k0 = m.get("first_interval", 0)          # index of the first logged interval (restarts)
        elif self.drive == 2:
            self.g_min, self.c = m["g_min"], m["c"]
            self.alt_W = m.get("alt_W", 0)
            if self.alt_W:                                # restart facility: second sequence on a comb of cells
                self.g, self.g_alt = raw[:m["g_len"]], raw[m["g_len"]:]
            else:
                self.g = raw

    def level(self, x, t):
        x = np.asarray(x, dtype=float) % self.L
        t = np.asarray(t, dtype=float)
        if self.drive == 0:
            return np.zeros(np.broadcast(x, t).shape, dtype=np.int8)
        if self.drive in (1, 3):
            # the level set at step k*sw_steps holds for t in (k, k+1] * t_switch
            # as seen in the frames (a frame at time t shows the state after the
            # step that ended at t), so use the interval containing t - eps.
            k = np.floor((t - 1e-9) / self.t_switch).astype(int) - self.k0
            k = np.clip(k, 0, self.states.shape[0] - 1)
            r = np.floor(x / self.Lr_len).astype(int) % self.meta["nreg"]
            return self.states[k, r]
        # travelling pattern: not periodic. New random regions enter at x = 0,
        # so F(x, t + tau) = F(x - c tau, t) only while x - c tau >= 0.
        n = np.floor((x - self.c * t) / self.Lr_len).astype(int)
        lev = self.g[n - self.g_min]
        if self.alt_W:
            cell = np.floor(x / self.dx).astype(int)
            alt = (cell // self.alt_W) % self.meta["alt_nclass"] == self.meta["alt_class"]
            lev = np.where(alt, self.g_alt[n - self.g_min], lev)
        return lev

    def value(self, x, t):
        m = self.meta
        if self.drive == 0:
            return np.full(np.broadcast(np.asarray(x), np.asarray(t)).shape, 0.5 * (m["F_lo"] + m["F_hi"]))
        return np.where(self.level(x, t) == 1, m["F_hi"], m["F_lo"])


# ---- full-state files (restart facility, I002) ----------------------------

STATE_HDR = np.dtype([
    ("magic", "S8"), ("version", "<i4"), ("N", "<i4"), ("drive", "<i4"), ("nreg", "<i4"), ("Lr", "<i4"), ("pad0", "<i4"),
    ("step", "<i8"), ("interval", "<i8"), ("g_min", "<i8"), ("g_len", "<i8"),
    ("dx", "<f8"), ("dt", "<f8"), ("Du", "<f8"), ("Dv", "<f8"), ("kappa", "<f8"), ("F_lo", "<f8"), ("F_hi", "<f8"),
    ("t_switch", "<f8"), ("p_stay", "<f8"), ("sigma_u", "<f8"), ("sigma_v", "<f8"),
    ("rn_s", "<u8", 4), ("rn_have", "<i4"), ("pad1", "<i4"), ("rn_spare", "<f8"),
    ("rd_s", "<u8", 4), ("rd_have", "<i4"), ("pad2", "<i4"), ("rd_spare", "<f8"),
    ("acc_cons", "<f8"), ("acc_feed", "<f8"), ("acc_n", "<i8"),
])
assert STATE_HDR.itemsize == 272


def read_state(path):
    """Read a state file written by rd1d (save_times). Returns a dict with
    'hdr' (numpy record), 'u', 'v' (float64, length N) and 'drive_state'
    (int8: the region levels for drives 1 and 3, the sequence g for drive 2, empty
    for drive 0)."""
    with open(path, "rb") as f:
        hdr = np.frombuffer(f.read(STATE_HDR.itemsize), dtype=STATE_HDR)[0]
        assert hdr["magic"] == b"M01STATE" and hdr["version"] == 1, path
        N = int(hdr["N"])
        u = np.frombuffer(f.read(8 * N), dtype="<f8").copy()
        v = np.frombuffer(f.read(8 * N), dtype="<f8").copy()
        ds = np.frombuffer(f.read(), dtype=np.int8).copy()
    return dict(hdr=hdr, u=u, v=v, drive_state=ds)


def write_state(path, st):
    """Write a state file in rd1d's format (used to build donor states for
    field substitution; nothing here is read back by a run except through
    rd1d's own restart, sub_u and sub_v options)."""
    with open(path, "wb") as f:
        f.write(np.array([st["hdr"]], dtype=STATE_HDR).tobytes())
        f.write(np.asarray(st["u"], dtype="<f8").tobytes())
        f.write(np.asarray(st["v"], dtype="<f8").tobytes())
        f.write(np.asarray(st["drive_state"], dtype=np.int8).tobytes())
