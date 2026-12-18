"""Zone measures on a ring cut into regions of equal length.

Each region of Lr cells is split into three zones: 0, the edge on its low-x
side (its first `edge` cells); 1, the middle; 2, the edge on its high-x side
(its last `edge` cells). A subsystem (a run of cells, see subsystems.py) is
counted in the zone that holds the middle cell of its run, start +
length // 2 (for a run of odd length the central cell; for even length the
cell just above the centre).

Moved here from I008's analysis/extract.py after its review (rule 3: no
measure without a test against a known answer). Tests: lib/test_zones.py.
Pure observation: nothing here is used by a model.
"""
import numpy as np


def zone_index(Lr, edge):
    """Zone (0, 1 or 2) of each of the Lr cells of a region."""
    if not 0 < edge <= Lr // 2:
        raise ValueError("edge must be positive and at most half a region")
    z = np.full(Lr, 1)
    z[:edge] = 0
    z[Lr - edge:] = 2
    return z


def zone_counts(seg, N, Lr, edge):
    """Number of runs in each zone of each region.

    seg: (n, 2) int array of [start, length] as returned by
    subsystems.segments (a run may wrap the origin). Returns a float array
    (N // Lr, 3)."""
    if N % Lr:
        raise ValueError("N must be a multiple of Lr")
    out = np.zeros((N // Lr, 3))
    seg = np.asarray(seg)
    if len(seg):
        c = ((seg[:, 0] + seg[:, 1] // 2) % N).astype(int)       # middle cell of each run
        np.add.at(out, (c // Lr, zone_index(Lr, edge)[c % Lr]), 1.0)
    return out


def zone_sums(a, Lr, edge):
    """Sum of a field over each zone of each region. a: array (..., N).
    Returns (..., N // Lr, 3)."""
    a = np.asarray(a)
    N = a.shape[-1]
    if N % Lr:
        raise ValueError("N must be a multiple of Lr")
    r = a.reshape(a.shape[:-1] + (N // Lr, Lr))
    return np.stack([r[..., :edge].sum(axis=-1), r[..., edge:Lr - edge].sum(axis=-1), r[..., Lr - edge:].sum(axis=-1)], axis=-1)


def edge_asymmetry(counts):
    """Low-x edges minus high-x edges, as a fraction of the mean of the two,
    from an array (..., regions, 3) of zone counts summed over everything but
    the last axis."""
    c = np.asarray(counts, dtype=float)
    lo, hi = c[..., 0].sum(), c[..., 2].sum()
    return (lo - hi) / (0.5 * (lo + hi))
