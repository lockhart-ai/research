"""I008 review R2: independent checks of the model change (drive 3, the jump rotation).

Binaries are built by the reviewer from three commits: 7789632 (before the option), 837c654 (first stage),
HEAD (second stage). Usage: r2_model.py <dir with rd1d_7789632, rd1d_837c654, rd1d_HEAD>

1. Existing drives 0, 1, 2: HEAD against 7789632, every output file byte for byte, at parameters and seeds of my
   own choice, including a restart with a new noise stream and a substituted field.
2. Drive 3 with the default jump set: HEAD against 837c654, byte for byte, base run and arms restarted with
   other jumps (the first stage's production path), including an explicit jump_set=1,3,5.
3. The rotation: the logged levels equal g[(j - s k) mod nreg] in my own implementation, for s in
   -7..7, over more than one turn; on restart with another jump the levels in force are kept and rotated.
4. Pattern law: half the regions high; exactly nreg/2 unequal cyclic pairs at every separation the jump set
   reaches in 1, 2, 3 switches, for jump sets 1,3,5 and 1,3,7, 40 seeds each; and the rejection sampler's
   patterns compared with my own enumeration-free check of the same law.
5. The feed that acts depends only on the pattern, the jump and the step count: (a) on passive medium without
   diffusion, u obeys u' = u + dt F (1 - u) exactly, so F is read back cell by cell and step by step and compared
   with the level rebuilt from pattern, jump and floor(step / switch steps); (b) the drive log is byte-identical
   when everything else changes (autocatalyst, noise amplitudes, noise seed, reaction parameters, feed levels,
   diffusion constants, output cadence, saving of states).
6. Rule 7: in the text added to rd1d.c between 7789632 and HEAD, the only statement that changes levels during
   a run is the rotation, and no added line reads the fields u or v. (I also read the diff line by line.)
"""
import os, subprocess, sys, tempfile, filecmp, re
import numpy as np
B = sys.argv[1]
OLD, MID, NEW = (os.path.join(B, f"rd1d_{c}") for c in ("7789632", "837c654", "HEAD"))
TMP = tempfile.mkdtemp(prefix="i008_r2_", dir="/tmp/i008_review")
ok = True
def check(c, msg):
    global ok
    print(("ok   " if c else "FAIL ") + msg)
    ok = ok and bool(c)
def run(exe, tag, **kw):
    p = os.path.join(TMP, tag)
    subprocess.run([exe] + [f"{k}={v}" for k, v in kw.items()] + [f"out={p}"], check=True)
    return p
def same(pa, pb, exts):
    return all(filecmp.cmp(pa + e, pb + e, shallow=False) for e in exts)

# ---- 1. existing drives ----
base = dict(N=1200, dx=0.2, dt=0.1, kappa=0.09, F_lo=0.012, F_hi=0.048, Lr=75, t_switch=30, sigma_u=0.003, sigma_v=0.015,
            T=420, t_burn=60, t_out=10, n_init=6, seed=71, seed_drive=72, save_times="210,333", T_drive=700)
res = []
for drive, ps in ((0, 0.5), (1, 0.7), (1, 0.5), (2, 0.5)):
    kw = dict(base, drive=drive, p_stay=ps)
    a, b = run(NEW, f"d{drive}{ps}_new", **kw), run(OLD, f"d{drive}{ps}_old", **kw)
    r1 = same(a, b, (".fields", ".ts", ".drive", ".meta", ".s2100.state", ".s3330.state")) if os.path.exists(a + ".meta") else same(a, b, (".fields", ".ts", ".drive", ".s2100.state", ".s3330.state"))
    kr = dict(kw, T=600, seed=5, reseed_noise=1, init_frame=1); kr.pop("save_times")
    ra = run(NEW, f"d{drive}{ps}_rnew", restart=a + ".s3330.state", sub_u=a + ".s2100.state", **kr)
    rb = run(OLD, f"d{drive}{ps}_rold", restart=b + ".s3330.state", sub_u=b + ".s2100.state", **kr)
    r2 = same(ra, rb, (".fields", ".ts", ".drive"))
    res.append(r1 and r2)
check(all(res), f"1. drives 0, 1 (p_stay 0.7 and 0.5), 2: HEAD and 7789632 byte-identical in fields, series, drive log and states, base run and restart with substitution ({res})")

# ---- 2. drive 3, default jump set, against the first-stage binary ----
kw = dict(N=2000, dx=0.2, dt=0.1, kappa=0.09, F_lo=0.01, F_hi=0.05, Lr=125, t_switch=100, sigma_u=0.002, sigma_v=0.02,
          T=600, t_burn=0, t_out=10, n_init=8, seed=41, seed_drive=41, drive=3, jump_s=3, save_times="400")
a, b, c = run(NEW, "j_new", **kw), run(MID, "j_mid", **kw), run(NEW, "j_newset", jump_set="1,3,5", **kw)
r = same(a, b, (".fields", ".ts", ".drive", ".s4000.state")) and same(a, c, (".fields", ".ts", ".drive", ".s4000.state"))
arms_ok = []
for s in (1, -1, 3, -3, 5):
    ka = dict(kw, T=900, jump_s=s, init_frame=1); ka.pop("save_times")
    x, y = run(NEW, f"j_arm{s}_new", restart=b + ".s4000.state", **ka), run(MID, f"j_arm{s}_mid", restart=b + ".s4000.state", **ka)
    arms_ok.append(same(x, y, (".fields", ".ts", ".drive")))
check(r and all(arms_ok), f"2. drive 3, default set: HEAD, HEAD with jump_set=1,3,5 and 837c654 byte-identical; arms restarted with jumps +1,-1,+3,-3,+5 identical ({arms_ok})")

# ---- 3. the rotation ----
nreg, Lr = 32, 5
j = np.arange(nreg)
rot_ok, half_ok, pat = [], [], None
for s in range(-7, 8):
    p = run(NEW, f"rot{s}", N=nreg * Lr, dx=0.2, dt=0.1, drive=3, Lr=Lr, t_switch=1, T=70, t_out=70, noV=1, n_init=0,
            seed_drive=123, jump_s=s, jump_set="1,3,7", dump=0)
    log = np.fromfile(p + ".drive", dtype=np.int8).reshape(-1, nreg)
    g = log[0]; pat = g if pat is None else pat
    mine = np.array([[g[(jj - s * k) % nreg] for jj in range(nreg)] for k in range(log.shape[0])])   # the specification, written out
    rot_ok.append(log.shape[0] == 70 and np.array_equal(log, mine) and np.array_equal(g, pat))
    if abs(s) in (1, 3, 7):
        half_ok.append(all(((log[m:] != log[:-m]).sum(axis=1) == nreg // 2).all() for m in (1, 2, 3)))
check(all(rot_ok), "3a. logged level of region j in interval k equals g[(j - s k) mod 32] for s = -7..7 over 70 switches; same pattern for every s")
check(all(half_ok), "3b. for s in +-1, +-3, +-7 (set 1,3,7): exactly 16 regions differ from their level 1, 2 and 3 switches earlier, at every switch")
# next level of region j is the present level of region j - s
p = run(NEW, "rot_next", N=nreg * Lr, dx=0.2, dt=0.1, drive=3, Lr=Lr, t_switch=1, T=10, t_out=10, noV=1, n_init=0, seed_drive=9, jump_s=1, dump=0)
log = np.fromfile(p + ".drive", dtype=np.int8).reshape(-1, nreg)
check(all(np.array_equal(log[k + 1], np.roll(log[k], 1)) for k in range(9)), "3c. s = +1: the next level of region j is the present level of region j - 1 (its neighbour on the low-x side)")
# restart with another jump
kw = dict(N=nreg * Lr, dx=0.2, dt=0.1, drive=3, Lr=Lr, t_switch=1, t_out=1, n_init=2, seed=3, seed_drive=17, sigma_u=0.002, sigma_v=0.02)
pb = run(NEW, "rs_base", T=12, jump_s=7, jump_set="1,3,7", save_times="6", **kw)
full = np.fromfile(pb + ".drive", dtype=np.int8).reshape(-1, nreg)
r = []
for s in (1, -1, 3, -3, 7):
    pa = run(NEW, f"rs_arm{s}", T=12, jump_s=s, jump_set="1,3,7", restart=pb + ".s60.state", **kw)
    la = np.fromfile(pa + ".drive", dtype=np.int8).reshape(-1, nreg)
    r.append(la.shape[0] == 6 and all(np.array_equal(la[q], full[5][(j - s * (q + 1)) % nreg]) for q in range(6)))
    if s == 7:
        r.append(np.array_equal(la, full[6:]))
check(all(r), "3d. restart at a switch instant with jump +1,-1,+3,-3,+7: levels in force before the fork rotated by the new jump from the fork on; own jump reproduces the base run's log")

# ---- 4. pattern law ----
def seps(js):
    return sorted({min((b * m) % 32, 32 - (b * m) % 32) for b in js for m in (1, 2, 3)})
law = []
pats = {}
for name, js in (("1,3,5", (1, 3, 5)), ("1,3,7", (1, 3, 7))):
    for sd in range(1, 41):
        p = run(NEW, "pl", N=nreg * Lr, dx=0.2, dt=0.1, drive=3, Lr=Lr, t_switch=1, T=1, t_out=1, noV=1, n_init=0, seed_drive=sd, jump_set=name, dump=0)
        g = np.fromfile(p + ".drive", dtype=np.int8).reshape(-1, nreg)[0]
        law.append(set(np.unique(g)) <= {0, 1} and g.sum() == 16 and all((g != np.roll(g, d)).sum() == 16 for d in seps(js)))
        pats.setdefault(name, []).append(g)
    check(all(law), f"4. set {name}: 40 patterns, 16 high regions, exactly 16 unequal cyclic pairs at separations {seps(js)}")
    P = np.array(pats[name])
    free = [d for d in range(1, 17) if d not in seps(js)]
    print(f"     set {name}: mean number of unequal pairs at the unconstrained separations " + ", ".join(f"{d}: {np.mean([(g != np.roll(g, d)).sum() for g in P]):.1f}" for d in free))
    print(f"     distinct patterns among 40 seeds: {len({g.tobytes() for g in P})}; high regions by position, min and max frequency: {P.mean(axis=0).min():.2f}, {P.mean(axis=0).max():.2f}")
    # triples of consecutive levels at a point are fixed by the pair counts (1[x=y=z] = (1[x=y] + 1[y=z] + 1[x=z] - 1) / 2)
    tri = {s: [int(((g == np.roll(g, s)) & (g == np.roll(g, 2 * s))).sum()) for g in P] for s in js}
    print(f"     regions with three equal consecutive levels under each jump of the set (identity gives 8): " + ", ".join(f"{s}: {sorted(set(v))}" for s, v in tri.items()))

# ---- 5. the feed that acts ----
dt, sw = 0.1, 2.5
r_feed, logs = [], {}
for s in (1, -1, 3, -3, 7):
    p = run(NEW, f"feed{s}", N=nreg * Lr, dx=0.2, dt=dt, Du=0, F_lo=0.01, F_hi=0.05, drive=3, Lr=Lr, t_switch=sw, T=90, t_out=dt, noV=1,
            n_init=0, u0=0.3, seed_drive=31, jump_s=s, jump_set="1,3,7", sigma_u=0, sigma_v=0)
    log = np.fromfile(p + ".drive", dtype=np.int8).reshape(-1, nreg); logs[s] = log
    fr = np.fromfile(p + ".fields", dtype=np.float32).reshape(-1, 2, nreg * Lr)[:, 0, :].astype(np.float64)   # u after steps 1, 2, ...
    u_prev = np.vstack([np.full((1, nreg * Lr), 0.3), fr[:-1]])
    F = (fr - u_prev) / (dt * (1 - u_prev))                    # the feed that acted in each step, each cell
    step = np.arange(fr.shape[0]); k = step // int(round(sw / dt))
    g = log[0]
    Fspec = np.where(g[(np.arange(nreg)[None, :] - s * k[:, None]) % nreg] == 1, 0.05, 0.01).repeat(Lr, axis=1)
    r_feed.append(float(np.abs(F - Fspec).max()))
check(max(r_feed) < 2e-4, f"5a. passive medium, no diffusion: the feed read back from u cell by cell and step by step equals F(g[(j - s floor(step / 25)) mod 32]); largest deviation {max(r_feed):.1e} (float32 frames) over 900 steps, s = +1,-1,+3,-3,+7")
kw = dict(N=nreg * Lr, dx=0.2, dt=dt, drive=3, Lr=Lr, t_switch=sw, T=90, seed_drive=31, jump_s=3, jump_set="1,3,7")
variants = [dict(n_init=4, sigma_u=0.002, sigma_v=0.02, seed=1, t_out=10), dict(n_init=2, sigma_u=0.02, sigma_v=0.1, seed=2, F_lo=0.02, F_hi=0.04, kappa=0.07, t_out=30),
            dict(n_init=0, noV=1, Du=3.0, Dv=0.001, seed=99, t_out=90, dump=0), dict(n_init=8, seed=5, t_out=1, save_times="10,33.3,60", u0=0.7)]
r = [filecmp.cmp(run(NEW, f"fv{i}", **dict(kw, **v)) + ".drive", os.path.join(TMP, "feed3.drive"), shallow=False) for i, v in enumerate(variants)]
check(all(r), f"5b. the drive log is byte-identical when autocatalyst, noise, noise seed, reaction and diffusion parameters, feed levels, output cadence and state saving change ({r})")

# ---- 6. what was added to the source ----
src = lambda c: open(os.path.join(os.path.dirname(B.rstrip('/')), "src", f"rd1d_{c}.c")).read().splitlines()
import difflib
added = [l[1:] for l in difflib.unified_diff(src("7789632"), src("HEAD"), lineterm="", n=0) if l.startswith("+") and not l.startswith("+++")]
code = "\n".join(l for l in added if not l.strip().startswith(("*", "/*")))
print(f"6. lines added to rd1d.c since 7789632: {len(added)} (comments included)")
loop = [l for l in added if "jump_tmp[r] = state" in l]
check(len(loop) == 1 and "u[" not in code.replace("u0", "") and "v[" not in code.replace("v_amp", "").replace("argv[", ""), "6. the only assignment that changes levels during a run is jump_tmp[r] = state[(r - jump_s) mod nreg]; the added code reads neither field")
print("ALL CHECKS PASSED" if ok else "SOME CHECKS FAILED")
