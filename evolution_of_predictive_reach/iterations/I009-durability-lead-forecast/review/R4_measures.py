"""R4 (reviewer). Three measures of what a signal is worth, on the same runs.

  MR   value by matched removal:   r(rule, true signal) - r(same rule, signal half a run away)
  ADV  advantage over no forecast: r(rule, true signal) - r(m = 1)
  VOI  value of information:       max over rules WITH the signal - max over rules WITHOUT it
       (information-free rules: m = 0.25, 1, 4, and every signal rule fed the lagged
       signal). This is the decision-theoretic definition (both sides optimised; the
       'fitness value of information' of Donaldson-Matasci, Bergstrom and Lachmann 2010)
       and it is the only one of the three that cannot be positive for a rule set that
       does worse than acting without the signal.

Setting: the theorist's C7 setting (law L2, rho = 5, leak 0.1 x loss, sigma 0.6), rare
designs of seven sizes on the stock of no-forecast residents, 11 costs of durability, 3
residents, 3 supplies; signals: the present stock and the oracle at the design's own
lead; rules: the theorist's m = max(0, 1 + g z) with g = 1, 4, and thresholds
(m = 4 if z > c else 0, five values of c). Reviewer's code (rlib).

Counted over (design, rule) entries, beyond 3 standard errors (paired over blocks is
not available across rules here, so the sum of the two standard errors is used, which
is conservative):
  (a) MR > 0 while ADV < 0: matched removal credits a rule that does worse than no forecast;
  (b) ADV > 0 while MR <= 0: 'advantage' credits a rule that gains nothing from the
      signal's relation to the stock (withholding or faster building as such);
  (c) per design: sign of VOI against the best MR and the best ADV over the rules.
Second part, the case that matters for earlier iterations: an action that enters the
return LINEARLY with zero-mean modulation (I003 and I005: uptake = effort x stock,
effort = e0 (1 + g z)). For a rare consumer with return  <e0 (1 + g z) phi U> - loss,
an independent z gives exactly the no-signal return, so MR = ADV identically; computed
here on the same recorded stocks to show the size of the difference (it must be zero
to within the standard error: this part CANNOT fail except by a coding error, and is
included only to put a number beside the argument).

WHAT WOULD CONTRADICT the theorist's statement that the two measures disagree and that
both pitfalls occur: zero entries in (a) or in (b).

Run: python3 R4_measures.py > out_R4_measures.txt     (about 1 minute)
"""
import time, itertools
import numpy as np
from rlib import *

H_, TOTAL, BURN, RHO, SIG = 0.5, 40_000.0, 3000.0, 5.0, 0.6
t0 = time.time()
SUPS = [("S1 tau=100", supply("S1", tau=100.0)), ("S2 (3,100)", supply("S2")), ("S3 d=0.4", supply("S3", d=0.4))]
BETAS = [0.30, 0.31, 0.32, 0.325, 1 / 3, 0.34, 0.345, 0.35, 0.36, 0.38, 0.40]; RES = [1, 3, 5]
THR = [-1.0, -0.5, 0.0, 0.5, 1.0]
R = Rules(); iN = R.add("N"); iC = [R.add("m=0.25", base=0.25), R.add("m=4", base=4.0)]
sig_rules = [R.add(f"U g={g}", "U", g=g) for g in (1, 4)] + [R.add(f"J g={g}", "J", g=g) for g in (1, 4)]
sig_rules += [R.add(f"U>{c}", "U", thr=True, c=c, mhi=4.0) for c in THR] + [R.add(f"J>{c}", "J", thr=True, c=c, mhi=4.0) for c in THR]
lagged = [R.add(R.name[k] + "'", R.src[k], lag=True, thr=R.thr[k], g=R.g[k], base=R.base[k], c=R.c[k], mhi=R.mhi[k]) for k in sig_rules]
free = [iN] + iC + lagged
lam_s = loss_rate("L2", S3); ns = len(S3); dl_s = 0.1 * lam_s
cells = list(itertools.product(range(len(BETAS)), RES)); C = len(cells)
cnt = dict(n=0, a=0, b=0, both_pos=0, both_neg=0); per_design = dict(n=0, voi_pos=0, mr_pos_voi_not=0, adv_pos_voi_not=0, voi_pos_mr_not=0)
lin = []
by_fam = {"theorist's rule (g = 1, 4)": [0, 0, 0], "threshold": [0, 0, 0]}
for p, (sname, sup) in enumerate(SUPS):
    lam = np.array([[lam_s[j]] for _, j in cells]); phi = np.array([[PHI0 * S3[j] ** (-3 * BETAS[ib])] for ib, j in cells]); dl = np.array([[dl_s[j]] for _, j in cells])
    w = residents(sup, SIG, lam, phi, dl, RHO, H_, TOTAL, BURN, 7801 + p)
    Uavg = w["IU"] / H_
    zU = std_(Uavg); zU = np.concatenate([zU[:1], zU[:-1]]); zJ = std_(kernel_average(Uavg, lam_s, H_))
    lamr = np.tile(lam_s, (C, 1)); dlr = np.tile(dl_s, (C, 1)); phir = np.array([PHI0 * S3 ** (-3 * BETAS[ib]) for ib, _ in cells])
    r, se, _ = rare_growth(w, lamr, phir, dlr, RHO, H_, R, zU=zU, zJ=zJ, burn=2000.0, tail=4 / lam_s.min(),
                           ref=dict(lam=lam[:, 0], phi=phi[:, 0], delta=dl[:, 0]))
    for q, (k, kl) in enumerate(zip(sig_rules, lagged)):
        mr = r[..., k] - r[..., kl]; s_mr = se[..., k] + se[..., kl]
        adv = r[..., k] - r[..., iN]; s_adv = se[..., k] + se[..., iN]
        a_ = (mr > 3 * s_mr) & (adv < -3 * s_adv); b_ = (adv > 3 * s_adv) & (mr <= 3 * s_mr)
        cnt["n"] += mr.size; cnt["a"] += int(a_.sum()); cnt["b"] += int(b_.sum())
        cnt["both_pos"] += int(((mr > 3 * s_mr) & (adv > 3 * s_adv)).sum()); cnt["both_neg"] += int(((mr <= 3 * s_mr) & (adv <= 3 * s_adv) & ~a_).sum())
        fam = by_fam["theorist's rule (g = 1, 4)" if q < 4 else "threshold"]; fam[0] += mr.size; fam[1] += int(a_.sum()); fam[2] += int(b_.sum())
    best_sig = r[..., sig_rules].max(-1); best_free = r[..., free].max(-1)
    s_v = np.take_along_axis(se[..., sig_rules], r[..., sig_rules].argmax(-1)[..., None], -1)[..., 0] + np.take_along_axis(se[..., free], r[..., free].argmax(-1)[..., None], -1)[..., 0]
    voi = best_sig - best_free
    mr_all = r[..., sig_rules] - r[..., lagged]; adv_all = r[..., sig_rules] - r[..., [iN]]
    smr = se[..., sig_rules] + se[..., lagged]; sadv = se[..., sig_rules] + se[..., [iN]]
    mr_pos = (mr_all > 3 * smr).any(-1); adv_pos = (adv_all > 3 * sadv).any(-1); voi_pos = voi > 3 * s_v
    per_design["n"] += voi.size; per_design["voi_pos"] += int(voi_pos.sum())
    per_design["mr_pos_voi_not"] += int((mr_pos & ~voi_pos).sum()); per_design["adv_pos_voi_not"] += int((adv_pos & ~voi_pos).sum())
    per_design["voi_pos_mr_not"] += int((voi_pos & ~mr_pos).sum())
    # linear action: return per unit capacity = e0 (1 + g z) eta phi U - lam, z the present stock (true or lagged); growth rate is the time average
    nst = Uavg.shape[0]; half = nst // 2; g = 0.5
    zl = np.roll(zU, -half, axis=0)
    for c in range(C):
        base = ETA * phir[c][None, :] * Uavg[:, c][:, None]                          # (nst, ns)
        true_ = (base * (1 + g * np.clip(zU[:, c], -2, 2))[:, None]).mean(0); lag_ = (base * (1 + g * np.clip(zl[:, c], -2, 2))[:, None]).mean(0); none_ = base.mean(0)
        zc = np.clip(zU[:, c], -2, 2).mean()
        lin.append(((true_ - lag_) / lam_s, (true_ - none_ * (1 + g * zc)) / lam_s, (lag_ - none_ * (1 + g * np.clip(zl[:, c], -2, 2).mean())) / lam_s))
print(f"R4: measures of value on the same runs; law L2, rho = {RHO}, sigma {SIG}; {cnt['n']} (design, rule) entries; {per_design['n']} designs; {time.time() - t0:.0f} s")
print(f"\n(1) per (design, rule) entry, beyond 3 standard errors:")
print(f"    MR > 0 and ADV > 0 (the measures agree the rule gains): {cnt['both_pos']} ({cnt['both_pos'] / cnt['n']:.2f})")
print(f"    (a) MR > 0 while ADV < 0 (matched removal credits a rule worse than no forecast): {cnt['a']} ({cnt['a'] / cnt['n']:.2f})")
print(f"    (b) ADV > 0 while MR not > 0 (advantage credits a rule that gains nothing from the signal's relation to the stock): {cnt['b']} ({cnt['b'] / cnt['n']:.2f})")
for k, v in by_fam.items():
    print(f"        {k}: (a) {v[1]} of {v[0]} ({v[1] / v[0]:.2f});  (b) {v[2]} of {v[0]} ({v[2] / v[0]:.2f})")
print(f"\n(2) per design (rare size x cell): value of information (best rule with the signal minus best information-free rule) positive: {per_design['voi_pos']} of {per_design['n']}")
print(f"    some rule has MR > 0 but the value of information is not positive: {per_design['mr_pos_voi_not']}")
print(f"    some rule has ADV > 0 but the value of information is not positive: {per_design['adv_pos_voi_not']}")
print(f"    value of information positive but no rule has MR > 0: {per_design['voi_pos_mr_not']}")
lin = np.array(lin)
print(f"\n(3) an action LINEAR in the return (uptake = effort x stock, effort modulated by 0.5 z, z clipped at 2): per turnover,")
print(f"    matched removal: mean {lin[:, 0].mean():+.4f}, range {lin[:, 0].min():+.4f} to {lin[:, 0].max():+.4f};  advantage over no signal net of the mean effort: mean {lin[:, 1].mean():+.4f};")
print(f"    their difference (= what the lagged signal 'earns'; zero in expectation): mean {lin[:, 2].mean():+.5f}, largest magnitude {np.abs(lin[:, 2]).max():.5f}")
print(f"    so for a linear action the two measures are the same number up to sampling error, and the pitfalls (a) and (b) cannot arise for a rare consumer.")
