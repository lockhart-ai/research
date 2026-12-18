"""I008 review R3a: are all committed output files complete and independent?
Loads every runs/out/*.npz, checks the arrays and shapes expected from the configuration, the identity
checks, the seeds, that patterns differ between histories and satisfy the pattern law, that the logged
levels of every arm are the specified rotation of the levels before the fork, and that no temporary file is left."""
import glob, json, os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); RUN = os.path.join(HERE, "..", "runs")
ok = True
def check(c, msg):
    global ok
    if not c:
        ok = False; print("FAIL:", msg)
tmp = glob.glob(os.path.join(RUN, "out", "*.tmp*"))
check(not tmp, f"temporary files left: {tmp}")
files = sorted(glob.glob(os.path.join(RUN, "out", "*.npz")))
print(f"{len(files)} files, {sum(os.path.getsize(f) for f in files) / 1e6:.1f} MB")
cfgs = {"H3": "configs.json", "H1": "configs.json", "H7": "configs_stage2.json"}
pats = {}
j = np.arange(32)
for cname, cf in cfgs.items():
    cfg = json.load(open(os.path.join(RUN, cf))); cond = cfg["conditions"][cname]; gen = cfg["general"]
    arms, forks = cond["arms"], cond["forks"]
    na = len(arms) * len(forks); nf = int(gen["T_cont"] / gen["t_out"]) + 1; nb = gen["T_cont"] // gen["bin_len"]
    seps = sorted({min((b * m) % 32, 32 - (b * m) % 32) for b in map(int, cond.get("jump_set", "1,3,5").split(",")) for m in (1, 2, 3)})
    nident = sum(1 for tf in forks if tf + gen["T_cont"] in forks)
    for h in range(cond["n_hist"]):
        p = os.path.join(RUN, "out", f"{cname}_h{h}.npz")
        check(os.path.exists(p), f"{p} missing")
        H = np.load(p)
        tag = f"{cname}_h{h}"
        check(int(H["seed"]) == cond["seed0"] + 10 * h + 1, f"{tag} seed")
        check(int(H["s_base"]) == cond["s_base"], f"{tag} s_base")
        check(H["n"].shape == (na, nf) and H["V"].shape == (na, nf) and H["cons"].shape == (na, nf), f"{tag} series shape {H['n'].shape}")
        check(H["zone"].shape == (na, nb, 32, 3, 3), f"{tag} zone shape {H['zone'].shape}")
        check(H["levels"].shape == (na, nb, 32), f"{tag} levels shape {H['levels'].shape}")
        check(np.isfinite(H["n"]).all() and np.isfinite(H["zone"]).all() and np.isfinite(H["surv"]).all(), f"{tag} non-finite")
        check(H["identity_checks"].size == nident and H["identity_checks"].all(), f"{tag} identity checks {H['identity_checks']}")
        check(sorted(set(map(int, H["arm_s"]))) == sorted(arms) and sorted(set(map(float, H["arm_tfork"]))) == sorted(map(float, forks)), f"{tag} arms/forks")
        # zone counts sum to the whole-ring count in every bin
        t = H["t"]
        for b in range(nb):
            sel = (t > b * 100 + 1e-9) & (t <= (b + 1) * 100 + 1e-9)
            check(np.allclose(H["zone"][:, b, :, :, 0].sum(axis=(1, 2)), H["n"][:, sel].mean(axis=1), atol=1e-3), f"{tag} zone sum bin {b}")
        g = H["pattern"]
        check(g.sum() == 16 and all((g != np.roll(g, d)).sum() == 16 for d in seps), f"{tag} pattern law {seps}")
        # levels of every arm: rotation of the levels before the fork by the arm's jump, q + 1 times in interval q
        for i in range(na):
            s = int(H["arm_s"][i]); prev = H["levels_before"][i]
            for q in range(nb):
                check(np.array_equal(H["levels"][i, q], prev[(j - s * (q + 1)) % 32]), f"{tag} arm {i} interval {q} rotation")
            # levels before the fork: the pattern rotated by the base jump (fork at interval tf/100, last interval before it is tf/100 - 1)
            k = int(H["arm_tfork"][i] / 100) - 1
            check(np.array_equal(prev, g[(j - int(H["s_base"]) * k) % 32]), f"{tag} arm {i} levels before the fork")
        if "disp_d" in H.files:
            nd = len(cond["disp_cells"]) * len(forks)
            check(H["disp_n"].shape == (nd, int(gen["T_disp"] / gen["t_out"]) + 1), f"{tag} displacement shape")
        pats[tag] = g
keys = list(pats)
dup = [(a, b) for x, a in enumerate(keys) for b in keys[x + 1:] if any(np.array_equal(np.roll(pats[a], r), pats[b]) or np.array_equal(np.roll(pats[a][::-1], r), pats[b]) or np.array_equal(np.roll(1 - pats[a], r), pats[b]) for r in range(32))]
print("pairs of histories whose patterns are equal up to rotation, reflection or exchange of levels:", dup if dup else "none")
print("ALL CHECKS PASSED" if ok else "SOME CHECKS FAILED")
