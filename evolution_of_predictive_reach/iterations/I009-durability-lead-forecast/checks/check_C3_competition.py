"""C3. Forecasts under competition between sizes (questions 2f and 3).

Monocultures of 28 kinds (seven sizes x four rules: no forecast N; forecasting F at
strength 1 and 4; the matched removal of F at strength 4) each hold the stock. In each
such world every size is added as a rare design under nine rules: N; reacting R and
forecasting F at strengths 1 and 4, each with its matched removal. Growth rates when rare
are measured on the stock as the resident leaves it. Nonlinear, mass-conserving. One loss
law per run; costs of durability beta in {0.15, 0.25, 1/3, 0.45}; reserve leak fixed 0.01
or 0.1 x loss rate; sigma 0.3 and 0.6; supplies S1 (tau 100), S2 (3 and 100), S3 (d = 0.4).

Pre-registered expectations and WHAT WOULD CONTRADICT EACH:
 E2f. A forecast flips an outcome (a design that cannot invade a no-forecast resident
      without a signal can with one) only for a design with a SHORTER lead than the
      resident's. Contradicted by any cell in which a longer-lead design that fails as N
      invades as F (or R) a shorter-lead no-forecast resident, by more than three
      standard errors and 1e-5.
 E3a. In a crowd that all forecast, a member's value by matched removal is below the
      value to a lone forecaster among no-forecast residents of the same size.
      Contradicted if the crowd member's value is as large or larger in most cells.
 E3b. Where a fast design is resident (with or without a forecast), a slow design's
      forecast is worth under a quarter of what it is worth among its own size; where the
      slow design is resident the fast design's forecast keeps over three quarters of
      what it is worth among its own size. Contradicted by the reverse in most cells.
 E3c. No two no-forecast designs coexist (mutual invasibility); a durable no-forecast
      design and a faster forecasting design can, and when they do the durable one is
      the one with the lower break-even stock. Contradicted by coexistence of two N
      designs; by coexistence in which the longer-lead member is the one that needs the
      signal; or by no coexistence anywhere.

Run: python3 check_C3_competition.py L2 > out_C3_competition_L2.txt   (about 6 to 10 minutes)
     python3 check_C3_competition.py L3 > out_C3_competition_L3.txt
"""
import sys, time, itertools
import numpy as np
from common import *

LAW = sys.argv[1] if len(sys.argv) > 1 else "L2"
H = float(sys.argv[2]) if len(sys.argv) > 2 else 0.5
TOTAL = float(sys.argv[3]) if len(sys.argv) > 3 else 60_000.0
TAG = sys.argv[4] if len(sys.argv) > 4 else ""
RHO_ = float(sys.argv[5]) if len(sys.argv) > 5 else 5.0
LAMH = 0.03
SUPS = [("S1 tau=100", supply("S1", tau=100.0)), ("S2 (3,100)", supply("S2")), ("S3 d=0.4", supply("S3", d=0.4))]
BETAS = [0.15, 0.25, 1.0 / 3.0, 0.45]
LEAKS = [("fixed", 0.01), ("eps", 0.1)]
SIGMAS = [0.3, 0.6]
ns, P = len(SIZES3), len(SUPS)
lam_s = loss_rate(LAW, SIZES3, lam_h=LAMH)
T = 1.0 / lam_s
# rules per size: index 0 N; 1 R1; 2 R1'; 3 R4; 4 R4'; 5 F1; 6 F1'; 7 F4; 8 F4'   (' = matched removal)
RULES = [(0, 0.0, False), (1, 1.0, False), (1, 1.0, True), (1, 4.0, False), (1, 4.0, True),
         (2, 1.0, False), (2, 1.0, True), (2, 4.0, False), (2, 4.0, True)]
RNAME = ["N", "R1", "R1'", "R4", "R4'", "F1", "F1'", "F4", "F4'"]
nr = len(RULES); n = ns * nr
sig = np.array([RULES[i % nr][0] for i in range(n)]); g = np.array([RULES[i % nr][1] for i in range(n)])
abl = np.array([RULES[i % nr][2] for i in range(n)]); size_of = np.arange(n) // nr
RES_RULES = [0, 5, 7, 8]                         # resident rules: N, F1, F4, F4'
residents = [(j, rr) for rr in RES_RULES for j in range(ns)]
cfgs = list(itertools.product(range(len(BETAS)), range(len(LEAKS)), range(len(SIGMAS))))
W = len(cfgs) * len(residents)
lam = np.empty((1, W, n)); phi = np.empty_like(lam); delta = np.empty_like(lam); sigma = np.empty((1, W)); cpl = np.zeros((1, W, n))
for c, (ib, ik, isg) in enumerate(cfgs):
    for q, (j, rr) in enumerate(residents):
        w = c * len(residents) + q
        lam[0, w] = lam_s[size_of]
        phi[0, w] = uptake_coeff(SIZES3, BETAS[ib])[size_of]
        delta[0, w] = (LEAKS[ik][1] if LEAKS[ik][0] == "fixed" else LEAKS[ik][1] * lam_s[size_of])
        sigma[0, w] = SIGMAS[isg]
        cpl[0, w, j * nr + rr] = 1.0
rep = lambda a: np.repeat(a, P, 0)
t0 = time.time()
B = Batch([s for _, s in SUPS], rep(lam), rep(phi), rep(delta), g, sig, abl, lam_s[size_of], rep(cpl), rep(sigma), h=H, seed=9301, rho=RHO_)
B.add_window_stat(int(32 / H)); B.add_window_stat(int(512 / H))
blocks = B.run(4000.0, TOTAL, nblocks=20)
r, se = mean_se(blocks)
mU, sdU, share = B.stock_stats()
w32, w512 = B.window_sd(int(32 / H)), B.window_sd(int(512 / H))
bud = B.budget()
shp = (P, len(cfgs), len(residents), ns, nr)
Rr = r.reshape(shp); Se = se.reshape(shp)
BL = blocks.reshape((20,) + shp)
_vb = BL[..., 1::2] - BL[..., 2::2]                 # matched-removal differences for the four signal rules, by block
np.savez_compressed(f"../runs/C3_competition_{LAW}{TAG}.npz", r=Rr.astype(np.float32), se=Se.astype(np.float32), mU=mU, sdU=sdU, share=share,
                    w32=w32, w512=w512, cfgs=np.array(cfgs), val=_vb.mean(0).astype(np.float32),
                    vse=(_vb.std(0, ddof=1) / np.sqrt(_vb.shape[0])).astype(np.float32))
MUr = mU.reshape(P, len(cfgs), len(residents)); SDr = sdU.reshape(MUr.shape); SHr = share.reshape(MUr.shape)
W32 = w32.reshape(MUr.shape); W512 = w512.reshape(MUr.shape)
FLOOR = 1e-5
ridx = {res: q for q, res in enumerate(residents)}
print(f"C3 competition, law {LAW}{' (hazard %.2f)' % LAMH if LAW == 'L3' else ''}: {P} supplies x {len(cfgs)} cells (beta, leak, sigma) x {len(residents)} residents x {n} rare designs; "
      f"rho = {RHO_}; step {H}; {TOTAL:.0f} time units; {time.time() - t0:.0f} s; seed 9301")
print(f"mass-budget residuals (stock, reserve, capacity ledgers): {bud[0]:.1e}, {bud[1]:.1e}, {bud[2]:.1e}")
print("turnover times T by size: " + ", ".join(f"{x:.1f}" for x in T))
viable = SHr > 0.02                                # resident holds a share of the feed

def pos(x, s):
    return (x > 3 * s) & (x > FLOOR)

# value by matched removal (paired in blocks): rules (1,2), (3,4), (5,6), (7,8)
def value(p, c, q, i, rule):
    d = BL[:, p, c, q, i, rule] - BL[:, p, c, q, i, rule + 1]
    return d.mean(), d.std(ddof=1) / np.sqrt(len(d))

print("\n== E2f. Does a signal flip the outcome, and for whom? (no-forecast residents; rare design of another size) ==")
tally = {}
long_flips = []
for p in range(P):
    for c, (ib, ik, isg) in enumerate(cfgs):
        for j in range(ns):
            q = ridx[(j, 0)]
            if not viable[p, c, q]:
                continue
            for i in range(ns):
                if i == j:
                    continue
                rr_, ss_ = Rr[p, c, q, i], Se[p, c, q, i]
                side = "shorter lead than resident" if i < j else "longer lead than resident"
                if pos(rr_[0], ss_[0]):
                    kind = "invades with no forecast"
                elif pos(rr_[1], ss_[1]) or pos(rr_[3], ss_[3]):
                    kind = "fails as N, invades by reacting (R)"
                elif pos(rr_[5], ss_[5]) or pos(rr_[7], ss_[7]):
                    kind = "fails as N and R, invades by forecasting (F)"
                else:
                    kind = "fails under every rule"
                tally[(SUPS[p][0], side, kind)] = tally.get((SUPS[p][0], side, kind), 0) + 1
                if i > j and kind.startswith("fails as N"):
                    long_flips.append((SUPS[p][0], BETAS[ib], LEAKS[ik], SIGMAS[isg], SIZES3[j], SIZES3[i], float(rr_[0]), float(max(rr_[5], rr_[7])), float(max(ss_[5], ss_[7]))))
for name, _ in SUPS:
    for side in ("shorter lead than resident", "longer lead than resident"):
        tot = sum(v for (a, b, k), v in tally.items() if a == name and b == side)
        print(f"   {name}, rare design with {side} ({tot} cases): " + "; ".join(
            f"{k}: {v} ({v / tot:.3f})" for (a, b, k), v in sorted(tally.items()) if a == name and b == side))
print(f"   cases contradicting E2f (longer-lead design that fails as N and invades with a signal): {len(long_flips)}")
for f in long_flips[:30]:
    print(f"      {f[0]}, beta {f[1]:.2f}, leak {f[2]}, sigma {f[3]}: resident s^(1/3) = {f[4]:.0f}, invader {f[5]:.0f}: r(N) = {f[6]:+.2e}, best r(F) = {f[7]:+.2e} (se {f[8]:.1e})")

print("\n== the size of what a signal adds, against the gap it would have to close (shorter-lead invader, one step in size below the resident) ==")
print("   per cell: gap = -r(N)/lam of the invader in the resident's world; add = (best r(F) - r(N))/lam; a flip needs add > gap")
for p in range(P):
    for ib in range(len(BETAS)):
        rows = []
        for ik in range(len(LEAKS)):
            for isg in range(len(SIGMAS)):
                c = cfgs.index((ib, ik, isg))
                cell = []
                for j in (2, 4, 6):
                    i = j - 1; q = ridx[(j, 0)]
                    if viable[p, c, q]:
                        rr_ = Rr[p, c, q, i]
                        cell.append(f"{-rr_[0] / lam_s[i]:+.3f}/{(max(rr_[5], rr_[7]) - rr_[0]) / lam_s[i]:+.3f}")
                    else:
                        cell.append("  n.v.  ")
                rows.append(f"[{LEAKS[ik][0]} s{SIGMAS[isg]}: " + " ".join(cell) + "]")
        print(f"   {SUPS[p][0]:11s} beta {BETAS[ib]:.2f} (gap/add at resident s^(1/3) = 4, 16, 64): " + " ".join(rows))

print("\n== E3a. A crowd that all forecast (F4 resident): member's value by matched removal against the lone forecaster's (N resident), same size ==")
less = tot = 0
ninv = ntot = 0
for p in range(P):
    for c, (ib, ik, isg) in enumerate(cfgs):
        if (ib, ik) != (1, 1):
            continue
        row = []
        for j in range(ns):
            qN, qF = ridx[(j, 0)], ridx[(j, 7)]
            vl, sl = value(p, c, qN, j, 7)
            vm = -Rr[p, c, qF, j, 8]; sm = Se[p, c, qF, j, 8]       # the ablated copy's growth in the forecasting crowd, sign reversed
            row.append(f"{vl / lam_s[j]:+.4f}/{vm / lam_s[j]:+.4f}")
        print(f"   {SUPS[p][0]:11s} beta 0.25, leak eps, sigma {SIGMAS[isg]}: lone/member value per turnover by size: " + "  ".join(row))
for p in range(P):
    for c in range(len(cfgs)):
        for j in range(ns):
            qN, qF = ridx[(j, 0)], ridx[(j, 7)]
            if not (viable[p, c, qN] and viable[p, c, qF]):
                continue
            vl, sl = value(p, c, qN, j, 7)
            if vl > 5 * sl and vl > FLOOR:
                tot += 1; less += (-Rr[p, c, qF, j, 8]) < vl
            ntot += 1; ninv += pos(Rr[p, c, qF, j, 0], Se[p, c, qF, j, 0])
print(f"   cells (supply, cell, size) where the lone value is above five standard errors: {tot}; member's value below the lone value in {less} ({less / max(tot, 1):.3f})")
print(f"   the no-forecast design of the same size invades the forecasting crowd (F4) in {ninv} of {ntot} cells: where it does, the crowd's rule is worse than none")

print("\n== E3b. Who keeps the value: forecast value (F4, matched removal, per turnover) of a rare design of size i, by who holds the stock ==")
print("   (beta 0.25, leak eps = 0.1, sigma 0.6). Rows: rare size; columns: resident size (no-forecast resident / F4 resident)")
CREF = cfgs.index((1, 1, 1))
for p in range(P):
    print(f"   {SUPS[p][0]}")
    for i in range(ns):
        row = []
        for j in range(ns):
            a_ = value(p, CREF, ridx[(j, 0)], i, 7)[0] / lam_s[i]; b_ = value(p, CREF, ridx[(j, 7)], i, 7)[0] / lam_s[i]
            row.append(f"{a_:+.3f}/{b_:+.3f}")
        print(f"      rare T={T[i]:6.1f}: " + "  ".join(row))
slow_q = slow_tot = fast_q = fast_tot = 0
for p in range(P):
    for c in range(len(cfgs)):
        for i in range(ns):
            own, so = value(p, c, ridx[(i, 0)], i, 7)
            if not (own > 5 * so and own > FLOOR and viable[p, c, ridx[(i, 0)]]):
                continue
            for j in range(ns):
                if j == i or not viable[p, c, ridx[(j, 0)]]:
                    continue
                v = value(p, c, ridx[(j, 0)], i, 7)[0]
                if j < i:
                    slow_tot += 1; slow_q += v < 0.25 * own
                else:
                    fast_tot += 1; fast_q += v > 0.75 * own
print(f"   a slower rare design under a faster no-forecast resident keeps under a quarter of its own-size value in {slow_q} of {slow_tot} cases ({slow_q / max(slow_tot, 1):.3f})")
print(f"   a faster rare design under a slower no-forecast resident keeps over three quarters of its own-size value in {fast_q} of {fast_tot} cases ({fast_q / max(fast_tot, 1):.3f})")

print("\n== what the resident leaves in the stock: sd of the stock over its mean, raw and averaged over windows of 32 and 512 time units ==")
print("   (beta 0.25, leak eps, sigma 0.6; no-forecast residents by size, then F4 residents)")
for p in range(P):
    for rr_, nm in ((0, "N "), (7, "F4")):
        row = [f"{SDr[p, CREF, ridx[(j, rr_)]] / MUr[p, CREF, ridx[(j, rr_)]]:.3f}/{W32[p, CREF, ridx[(j, rr_)]] / MUr[p, CREF, ridx[(j, rr_)]]:.3f}/{W512[p, CREF, ridx[(j, rr_)]] / MUr[p, CREF, ridx[(j, rr_)]]:.3f}"
               for j in range(ns)]
        print(f"   {SUPS[p][0]:11s} {nm}: " + "  ".join(row))

print("\n== E3c. Coexistence by mutual invasibility among residents (N, F1, F4 of every size) ==")
kinds = {}
examples = []
RR = [0, 5, 7]
for p in range(P):
    for c, (ib, ik, isg) in enumerate(cfgs):
        ents = [(j, rr_) for rr_ in RR for j in range(ns) if viable[p, c, ridx[(j, rr_)]]]
        for a_i, A in enumerate(ents):
            for Bn in ents[a_i + 1:]:
                if A[0] == Bn[0]:
                    continue
                qa, qb = ridx[A], ridx[Bn]
                ab = pos(Rr[p, c, qb, A[0], A[1]], Se[p, c, qb, A[0], A[1]])       # A invades B
                ba = pos(Rr[p, c, qa, Bn[0], Bn[1]], Se[p, c, qa, Bn[0], Bn[1]])   # B invades A
                fast, slow = (A, Bn) if A[0] < Bn[0] else (Bn, A)
                key = f"fast {RNAME[fast[1]][0]} with slow {RNAME[slow[1]][0]}"
                k = kinds.setdefault((SUPS[p][0], key), [0, 0])
                k[1] += 1
                if ab and ba:
                    k[0] += 1
                    if len(examples) < 400:
                        examples.append((p, c, fast, slow, float(Rr[p, c, ridx[slow], fast[0], fast[1]]), float(Rr[p, c, ridx[fast], slow[0], slow[1]]),
                                         float(MUr[p, c, ridx[(fast[0], 0)]]), float(MUr[p, c, ridx[(slow[0], 0)]])))
for (name, key), (a_, b_) in sorted(kinds.items()):
    print(f"   {name:11s} {key}: mutual invasibility in {a_} of {b_} pairs ({a_ / b_:.4f})")
print("   examples (first 25): supply, beta, leak, sigma | fast member, slow member | growth of fast when rare, of slow when rare | mean stock under N monoculture of fast size, of slow size")
for e in examples[:25]:
    ib, ik, isg = cfgs[e[1]]
    print(f"      {SUPS[e[0]][0]}, beta {BETAS[ib]:.2f}, {LEAKS[ik]}, sigma {SIGMAS[isg]} | {RNAME[e[2][1]]} T={T[e[2][0]]:.0f}, {RNAME[e[3][1]]} T={T[e[3][0]]:.0f} | {e[4]:+.2e}, {e[5]:+.2e} | {e[6]:.3f}, {e[7]:.3f}")
lowU = sum(1 for e in examples if e[7] < e[6]); nf = sum(1 for e in examples if e[2][1] != 0 and e[3][1] == 0)
print(f"   of {len(examples)} coexisting pairs listed: the slow member has the lower no-forecast mean stock in {lowU}; pairs of the form fast forecaster with slow no-forecast design: {nf}")

print("\n== absolute terms: share of the feed a monoculture secures, with its forecast (F4), with the matched removal (F4'), with none (N) ==")
print("   (beta 0.25, leak eps, sigma 0.6)")
for p in range(P):
    print(f"   {SUPS[p][0]:11s} N : " + "  ".join(f"{SHr[p, CREF, ridx[(j, 0)]]:.4f}" for j in range(ns)))
    print(f"   {'':11s} F4: " + "  ".join(f"{SHr[p, CREF, ridx[(j, 7)]]:.4f}" for j in range(ns)))
    print(f"   {'':11s} F4': " + "  ".join(f"{SHr[p, CREF, ridx[(j, 8)]]:.4f}" for j in range(ns)))
dmax = 0.0; cnt = 0
for p in range(P):
    for cc in range(len(cfgs)):
        for j in range(ns):
            if SHr[p, cc, ridx[(j, 0)]] > 0.9:
                cnt += 1; dmax = max(dmax, abs(SHr[p, cc, ridx[(j, 7)]] - SHr[p, cc, ridx[(j, 8)]]))
print(f"   over all cells where the no-forecast monoculture secures more than 0.9 of the feed ({cnt} cases): largest |share with forecast - share with matched removal| = {dmax:.4f}")
