"""Tests of lib/zones.py against cases with known answers.

Run: python3 lib/test_zones.py

A known zero at the level of the dynamics (a feed with no direction) needs
runs of a model and is not here: I008's reviewer made it (I008
review/r6_zone_null.py: 16 histories of M01 under the unstructured switching
drive, low-x minus high-x edge count -1.0% [-7.6, +5.7] of the edge count).
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import subsystems  # noqa: E402
import zones  # noqa: E402


def field_with_runs(N, runs):
    """v with value 1 on the given [start, length] runs (periodic), 0 elsewhere."""
    v = np.zeros(N)
    for s, ln in runs:
        v[(s + np.arange(ln)) % N] = 1.0
    return v


def test_known_positions():
    """Runs placed by hand land in the zones worked out by hand. Ring of 4
    regions of 25 cells, edges of 10: zones are cells 0-9, 10-14, 15-24."""
    N, Lr, edge = 100, 25, 10
    runs = [(4, 3),      # cells 4-6, middle 5      -> region 0, low-x edge
            (9, 3),      # cells 9-11, middle 10    -> region 0, middle
            (13, 3),     # cells 13-15, middle 14   -> region 0, middle
            (22, 5),     # cells 22-26, middle 24   -> region 0, high-x edge (the run crosses the boundary)
            (40, 1),     # cell 40                  -> region 1 (cells 25-49), offset 15: high-x edge
            (60, 4),     # cells 60-63, middle 62   -> region 2 (50-74), offset 12: middle
            (98, 5)]     # cells 98-102 = 98, 99, 0, 1, 2; middle 100 = cell 0 -> region 0, low-x edge
    v = field_with_runs(N, runs)
    seg = subsystems.segments(v, 0.5)
    assert len(seg) == len(runs)
    c = zones.zone_counts(seg, N, Lr, edge)
    want = np.zeros((4, 3))
    want[0] = [2, 2, 1]; want[1] = [0, 0, 1]; want[2] = [0, 1, 0]
    assert np.array_equal(c, want), c
    assert c.sum() == len(runs)
    assert np.array_equal(zones.zone_index(Lr, edge), np.repeat([0, 1, 2], [10, 5, 10]))


def test_mirror_exchanges_edges():
    """Reflecting the ring (x -> -x) exchanges the two edges of every region
    and reverses the order of regions, for runs of odd length (whose middle
    cell maps to the middle cell)."""
    rng = np.random.default_rng(1)
    N, Lr, edge = 4000, 125, 50
    for _ in range(20):
        starts = np.sort(rng.choice(N // 10, size=40, replace=False)) * 10      # at least 10 cells apart
        runs = [(int(s), int(rng.choice([1, 3, 5, 7]))) for s in starts]
        v = field_with_runs(N, runs)
        a = zones.zone_counts(subsystems.segments(v, 0.5), N, Lr, edge)
        b = zones.zone_counts(subsystems.segments(v[::-1].copy(), 0.5), N, Lr, edge)
        assert np.array_equal(b, a[::-1, ::-1])
        assert a.sum() == 40
        assert abs(zones.edge_asymmetry(a) + zones.edge_asymmetry(b)) < 1e-12


def test_known_zero_and_known_asymmetry():
    """Runs placed uniformly at random have no edge asymmetry: the estimate
    is within three standard errors of zero and the zones hold runs in
    proportion to their widths. Runs placed only in the low-x halves of
    regions give the asymmetry computed by hand."""
    rng = np.random.default_rng(2)
    N, Lr, edge = 4000, 125, 50
    tot = np.zeros((N // Lr, 3)); vals = []
    for _ in range(400):
        starts = rng.choice(N // 8, size=40, replace=False) * 8 + rng.integers(0, 4, size=40)
        v = field_with_runs(N, [(int(s), 3) for s in starts])
        c = zones.zone_counts(subsystems.segments(v, 0.5), N, Lr, edge)
        tot += c; vals.append(zones.edge_asymmetry(c))
    vals = np.array(vals)
    assert abs(vals.mean()) < 3 * vals.std(ddof=1) / np.sqrt(len(vals)), (vals.mean(), vals.std())
    share = tot.sum(axis=0) / tot.sum()
    assert np.abs(share - np.array([50, 25, 50]) / 125).max() < 0.01, share
    # all runs in the first 62 cells of a region: the low-x edge holds 50/62 of them, the middle 12/62, the high-x edge none
    tot = np.zeros((N // Lr, 3))
    for _ in range(400):
        reg = rng.integers(0, N // Lr, size=30); off = rng.integers(0, 62, size=30)
        cells = np.unique(reg * Lr + off)
        cells = cells[np.r_[True, np.diff(cells) > 1]]                        # single-cell runs that do not touch
        v = field_with_runs(N, [(int(c), 1) for c in cells])
        tot += zones.zone_counts(subsystems.segments(v, 0.5), N, Lr, edge)
    share = tot.sum(axis=0) / tot.sum()
    assert share[2] == 0 and abs(share[0] - 50 / 62) < 0.01, share
    assert abs(zones.edge_asymmetry(tot) - 2.0) < 1e-12                       # (lo - 0) / (lo / 2)


def test_zone_sums():
    """Field sums over zones add up to the field's total and pick the right cells."""
    rng = np.random.default_rng(3)
    N, Lr, edge = 100, 25, 10
    a = rng.random((7, N))
    z = zones.zone_sums(a, Lr, edge)
    assert z.shape == (7, 4, 3) and np.allclose(z.sum(axis=(1, 2)), a.sum(axis=1))
    assert np.isclose(z[3, 2, 0], a[3, 50:60].sum()) and np.isclose(z[3, 2, 1], a[3, 60:65].sum()) and np.isclose(z[3, 2, 2], a[3, 65:75].sum())
    one = np.zeros(N); one[37] = 2.5
    assert np.array_equal(zones.zone_sums(one, Lr, edge)[1], [0, 2.5, 0])


if __name__ == "__main__":
    test_known_positions(); test_mirror_exchanges_edges(); test_known_zero_and_known_asymmetry(); test_zone_sums()
    print("zones: all tests passed")
