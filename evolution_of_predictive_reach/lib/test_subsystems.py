"""Tests of subsystem identification and tracking on fields with known
structure. Run: python3 -m pytest lib/ or python3 lib/test_subsystems.py"""
import numpy as np
from subsystems import segments, describe, Tracker


def bump(N, dx, x0, s, amp=1.0):
    x = (np.arange(N) + 0.5) * dx
    d = np.abs(x - x0)
    d = np.minimum(d, N * dx - d)
    return amp * np.exp(-d ** 2 / (2 * s ** 2))


def test_segments_wrap_and_count():
    N, dx = 400, 0.1
    v = bump(N, dx, 0.2, 0.5) + bump(N, dx, 20.0, 0.5)   # first bump wraps the origin
    seg = segments(v, 0.1)
    assert len(seg) == 2
    assert segments(np.zeros(N), 0.1).shape == (0, 2)
    assert segments(np.ones(N), 0.1).tolist() == [[0, N]]
    # the wrapped run starts near the end of the array
    assert seg[:, 0].max() > N - 20


def test_descriptors_gaussian():
    N, dx, s = 2000, 0.05, 0.7
    v = bump(N, dx, 0.3, s)                               # wraps the origin
    u = np.ones(N)
    d = describe(u, v, segments(v, 1e-4), dx)
    assert abs(d["mass"][0] - s * np.sqrt(2 * np.pi)) < 1e-2
    c = d["centroid"][0]
    assert min(abs(c - 0.3), abs(c - 0.3 - N * dx)) < 1e-6
    assert abs(d["width"][0] - s) < 1e-2
    assert abs(d["skew"][0]) < 1e-6
    assert abs(d["capture"][0] - s * np.sqrt(np.pi)) < 1e-2   # integral of v^2
    # a lopsided profile has skew of the expected sign
    x = (np.arange(N) + 0.5) * dx
    w = np.where((x > 10) & (x < 14), np.exp(-(x - 10)), 0.0)  # long tail towards +x
    d2 = describe(u, w, segments(w, 1e-3), dx)
    assert d2["skew"][0] > 0.3


def test_tracker_events():
    N, dx = 1000, 0.1
    tr = Tracker(0.1, N)
    # frame 0: two bumps A (x=20), B (x=60)
    seg, ids0 = tr.step(0.0, bump(N, dx, 20, 0.5) + bump(N, dx, 60, 0.5))
    assert len(ids0) == 2
    # frame 1: A moves a little, B splits into two
    v1 = bump(N, dx, 20.3, 0.5) + bump(N, dx, 58.8, 0.4) + bump(N, dx, 61.2, 0.4)
    assert len(segments(v1, 0.1)) == 3
    seg, ids1 = tr.step(1.0, v1)
    assert ids1[0] == ids0[0]
    assert tr.tracks[ids0[1]]["end_kind"] == "division" and tr.tracks[ids0[1]]["end_t"] == 1.0
    assert tr.tracks[ids1[1]]["birth_kind"] == "division" and tr.tracks[ids1[1]]["parents"] == [ids0[1]]
    # frame 2: A vanishes, the two children merge
    v2 = bump(N, dx, 60.0, 0.9)
    seg, ids2 = tr.step(2.0, v2)
    assert tr.tracks[ids0[0]]["end_kind"] == "extinction"
    assert tr.tracks[ids1[1]]["end_kind"] == "merger" and tr.tracks[ids1[2]]["end_kind"] == "merger"
    assert tr.tracks[ids2[0]]["birth_kind"] == "merger"
    # frame 3: something appears from nowhere
    seg, ids3 = tr.step(3.0, v2 + bump(N, dx, 90, 0.5))
    assert ids3[0] == ids2[0]
    assert tr.tracks[ids3[1]]["birth_kind"] == "nucleation"
    assert tr.tracks[ids3[1]]["end_kind"] is None      # censored


if __name__ == "__main__":
    test_segments_wrap_and_count(); test_descriptors_gaussian(); test_tracker_events()
    print("subsystems: all tests passed")
