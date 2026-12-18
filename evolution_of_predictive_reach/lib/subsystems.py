"""Identification and tracking of subsystems in a one-dimensional periodic
field, and their descriptors.

A subsystem is a maximal connected run of cells where the field v exceeds a
fixed threshold. Tracking links runs in consecutive frames by spatial overlap.
Rules (fixed in I001 prereg):

  one parent, which has that one child    -> same identity continues
  a parent overlapping two or more runs   -> parent ends by 'division';
                                             every child gets a new identity
  a run overlapping two or more parents   -> parents end by 'merger';
                                             the run gets a new identity
  a run with no parent                    -> born by 'nucleation'
  a parent with no child                  -> ends by 'extinction'

Pure observation: nothing here is used by a model.
"""
import numpy as np


def segments(v, theta):
    """Connected runs (periodic) of cells with v > theta.

    Returns an (n, 2) int array of [start, length]; start in [0, N), the run
    covers cells start, start+1, ..., start+length-1 modulo N. If every cell
    is above threshold the single run [0, N] is returned."""
    a = np.asarray(v) > theta
    N = a.size
    if not a.any():
        return np.zeros((0, 2), dtype=int)
    if a.all():
        return np.array([[0, N]], dtype=int)
    rise = np.flatnonzero(a & ~np.roll(a, 1))        # first cell of each run
    fall = np.flatnonzero(a & ~np.roll(a, -1))       # last cell of each run
    if fall[0] < rise[0]:                            # a run wraps the origin
        fall = np.roll(fall, -1)
    length = (fall - rise) % N + 1
    return np.stack([rise, length], axis=1)


def describe(u, v, seg, dx):
    """Descriptors of each run. Returns a dict of arrays, one entry per run.

    mass       integral of v over the run
    centroid   v-weighted mean position, in [0, L)
    width      v-weighted r.m.s. half-width
    skew       v-weighted skewness of position (asymmetry; positive means a
               longer tail towards +x)
    peak       maximum of v
    capture    integral of u v^2 over the run (rate of substrate consumption)
    left,right positions of the run's edges (cell boundaries), right may exceed L
    """
    N = v.size
    n = len(seg)
    out = {k: np.zeros(n) for k in ("mass", "centroid", "width", "skew", "peak", "capture", "left", "right")}
    for j, (s, ln) in enumerate(seg):
        idx = (s + np.arange(ln)) % N
        x = (s + np.arange(ln) + 0.5) * dx           # unwrapped positions
        w = v[idx].astype(float)
        m = w.sum()
        xc = (x * w).sum() / m
        var = ((x - xc) ** 2 * w).sum() / m
        sd = np.sqrt(var) if var > 0 else 0.0
        out["mass"][j] = m * dx
        out["centroid"][j] = xc % (N * dx)
        out["width"][j] = sd
        out["skew"][j] = ((x - xc) ** 3 * w).sum() / m / sd ** 3 if sd > 0 else 0.0
        out["peak"][j] = w.max()
        out["capture"][j] = (u[idx].astype(float) * w * w).sum() * dx
        out["left"][j] = s * dx
        out["right"][j] = (s + ln) * dx
    return out


def _overlaps(seg_a, seg_b, N):
    """Pairs (i, j) such that run i of seg_a and run j of seg_b share a cell."""
    owner = np.full(N, -1, dtype=int)
    for i, (s, ln) in enumerate(seg_a):
        owner[(s + np.arange(ln)) % N] = i
    pairs = set()
    for j, (s, ln) in enumerate(seg_b):
        o = owner[(s + np.arange(ln)) % N]
        for i in np.unique(o[o >= 0]):
            pairs.add((int(i), j))
    return pairs


class Tracker:
    """Feed frames in time order with step(); read tracks afterwards.

    tracks[id] = dict(birth_t, birth_kind, parents, end_t, end_kind)
    end_kind is None for a track still present at the last frame (censored).
    step() returns the identity of each run of the frame, in segment order."""

    def __init__(self, theta, N):
        self.theta, self.N = theta, N
        self.tracks = []
        self.prev_seg = None
        self.prev_ids = None

    def _new(self, t, kind, parents):
        self.tracks.append(dict(birth_t=t, birth_kind=kind, parents=list(parents), end_t=None, end_kind=None))
        return len(self.tracks) - 1

    def step(self, t, v, first_kind="initial"):
        seg = segments(v, self.theta)
        if self.prev_seg is None:
            ids = np.array([self._new(t, first_kind, []) for _ in seg], dtype=int)
        else:
            pairs = _overlaps(self.prev_seg, seg, self.N)
            children = {i: [] for i in range(len(self.prev_seg))}
            parents = {j: [] for j in range(len(seg))}
            for i, j in pairs:
                children[i].append(j)
                parents[j].append(i)
            ids = np.full(len(seg), -1, dtype=int)
            for j in range(len(seg)):
                ps = parents[j]
                if len(ps) == 1 and len(children[ps[0]]) == 1:
                    ids[j] = self.prev_ids[ps[0]]
                elif len(ps) == 0:
                    ids[j] = self._new(t, "nucleation", [])
                elif len(ps) >= 2:
                    ids[j] = self._new(t, "merger", [self.prev_ids[p] for p in ps])
                else:
                    ids[j] = self._new(t, "division", [self.prev_ids[ps[0]]])
            for i in range(len(self.prev_seg)):
                cs = children[i]
                tr = self.tracks[self.prev_ids[i]]
                if len(cs) == 0:
                    tr["end_t"], tr["end_kind"] = t, "extinction"
                elif len(cs) >= 2:
                    tr["end_t"], tr["end_kind"] = t, "division"
                elif len(parents[cs[0]]) >= 2:
                    tr["end_t"], tr["end_kind"] = t, "merger"
        self.prev_seg, self.prev_ids = seg, ids
        return seg, ids
