"""I008 review R6: read-out of the known zero for the zone measure (rule in prestated.md)."""
import glob, os
import numpy as np
import rv
files = sorted(glob.glob(os.path.join(rv.HERE, "out", "R6_h*.npz")), key=lambda p: int(p.split("_h")[-1][:-4]))
hs = [np.load(p) for p in files]
print(f"{len(hs)} histories under the unstructured switching drive (drive 1, p_stay 0.5), production parameters; bins {hs[0]['zone'].shape[0]} of 100 time units from t = 500")
lo = np.array([H["zone"][:, :, 0].sum(axis=1).mean() for H in hs]); mid = np.array([H["zone"][:, :, 1].sum(axis=1).mean() for H in hs]); hi = np.array([H["zone"][:, :, 2].sum(axis=1).mean() for H in hs])
print(f"ring count {np.mean(lo + mid + hi):.2f}; low-x edges {lo.mean():.2f}, middles {mid.mean():.2f}, high-x edges {hi.mean():.2f}")
a = 100 * (lo - hi) / (0.5 * (lo + hi))
print(f"low-x edges minus high-x edges, per cent of the mean edge count: {rv.fmt(a)}; per history {[round(float(x), 1) for x in a]}; positive in {(a > 0).sum()} of {len(a)}")
# the same by the present levels at the boundary: region high facing a low neighbour, on either side
def by_side(H):
    z, lev = H["zone"], H["levels"][:H["zone"].shape[0]].astype(int)      # levels row q = interval of bin q (run starts at t = 0; frames from 500)
    return z, lev
# zone sums agree with the ring count
ok = all(np.allclose(H["zone"].sum(axis=(1, 2)), [H["n"][(H["t"] > 100 * b + 1e-9) & (H["t"] <= 100 * (b + 1) + 1e-9)].mean() for b in range(H["zone"].shape[0])], atol=1e-3) for H in hs)
print(f"zone counts sum to the ring count in every bin: {ok}")
