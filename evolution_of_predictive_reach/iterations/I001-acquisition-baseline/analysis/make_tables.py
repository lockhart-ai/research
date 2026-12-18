"""I001: every table and number of report.md, from the outputs of
analyse_mi.py and analyse_records.py and the run tables in runs/out.

Usage: make_tables.py <runs/out> <runs/conditions.json> <mi.json> <records.json> <outdir> [<mi_far.json>]

Writes <outdir>/tables.md (the tables, in the order the report uses them) and
<outdir>/checks.json (the numbers behind each pre-registered expectation).
Decision rule and tolerance are those of prereg.md.
"""
import json
import os
import sys

import numpy as np
from scipy.optimize import brentq

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "lib"))
from mi import h2  # noqa: E402

TOL = 0.03
SYS = ("sub", "patch", "gap", "passive", "occ")


def h2inv(H):
    H = min(max(H, 0.0), 1.0)
    return 0.0 if H <= 0 else 0.5 if H >= 1 else brentq(lambda p: float(h2(p)) - H, 1e-12, 0.5)


def star(a, b):
    return a * (1 - b) + b * (1 - a)


def sem(x):
    x = np.asarray(x, dtype=float)
    return float(x.std(ddof=1) / np.sqrt(len(x))) if len(x) > 1 else float("nan")


class MI:
    """Access to analyse_mi.py output for one condition."""

    def __init__(self, cond):
        self.leads = cond["leads"]
        self.runs = cond["runs"]

    def has(self, s):
        return any(s in r for r in self.runs.values())

    def cell(self, s, lead):
        j = self.leads.index(lead)
        rr = [r[s] for r in self.runs.values() if s in r]
        est = np.array([r["est"][j] for r in rr])
        perm = np.array([p for r in rr for p in r["perm"][j]])
        cross = np.array([r["cross"][j] for r in rr if r["cross"][j] is not None], dtype=float)
        bound = np.array([r["bound"][j] for r in rr])
        p1 = np.array([r["p1"][j] for r in rr])
        d = dict(n=int(np.mean([r["n"] for r in rr])), runs=len(rr), est=est, perm=perm, cross=cross, bound=bound, p1=p1,
                 mean=float(est.mean()), se=sem(est))
        floor = max(perm.max() if perm.size else -np.inf, cross.max() if cross.size else -np.inf)
        if cross.size == est.size and est.size > 1:
            ex = est - cross
            d["excess"], d["excess_se"] = float(ex.mean()), sem(ex)
            d["above"] = bool(d["mean"] > floor and d["excess"] > 3 * d["excess_se"])
        else:
            d["excess"], d["excess_se"], d["above"] = float("nan"), float("nan"), None
        d["floor_max"] = float(floor)
        d["cross_mean"] = float(cross.mean()) if cross.size else float("nan")
        d["perm_mean"] = float(perm.mean()) if perm.size else float("nan")
        return d


def fmt(x, nd=3):
    return "n/a" if x is None or (isinstance(x, float) and np.isnan(x)) else f"{x:.{nd}f}"


def yn(b):
    return "n/a" if b is None else "yes" if b else "no"


def persistence(outdir, conds):
    lines = ["| condition | runs | subsystems per frame, mean | min over frames and runs | tracks | divisions | extinctions | mergers | nucleations | completed lifetimes | median lifetime | quartiles | mean | consumption / feed inflow | capture per subsystem at F_lo / F_hi |",
             "| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |"]
    out = {}
    sys.path.insert(0, os.path.join(ROOT, "models", "M01-rd-spots"))
    import m01io
    for cname, c in conds.items():
        nmean, nmin, ntr, ndiv, next_, nmer, nnuc, life, ratio, cap0, cap1, ext_runs = [], [], 0, 0, 0, 0, 0, [], [], [], [], 0
        for name in c["runs"]:
            f = os.path.join(outdir, name + ".npz")
            if not os.path.exists(f):
                continue
            z = np.load(f)
            meta = json.loads(str(z["meta_json"]))
            n = z["n_sub"]
            nmean.append(n.mean()); nmin.append(n.min()); ext_runs += int(n.min() == 0)
            bk, ek = z["tr_birth_kind"], z["tr_end_kind"]
            ntr += len(bk); ndiv += int((ek == 1).sum()); next_ += int((ek == 4).sum()); nmer += int((ek == 2).sum())
            nnuc += int((bk == 3).sum())
            ok = (ek >= 0) & (bk != 0)
            life += (z["tr_end_t"][ok] - z["tr_birth_t"][ok]).tolist()
            ts = z["ts_interval"]
            keep = ts[:, 0] > meta["t_burn"]
            ratio.append(ts[keep, 3].mean() / ts[keep, 4].mean())
            feed = m01io.Feed(meta=meta, raw=z["drive_raw"])
            lev = feed.level(z["p_x"].astype(float), z["sample_t"][z["p_k"]].astype(float))
            cap = z["p_capture"].astype(float)
            if meta["drive"] != 0:
                cap0.append(cap[lev == 0].mean() if (lev == 0).any() else np.nan); cap1.append(cap[lev == 1].mean())
            else:
                cap0.append(cap.mean()); cap1.append(cap.mean())
        if not nmean:
            continue
        life = np.array(life)
        q = np.percentile(life, [25, 50, 75]) if life.size else [np.nan] * 3
        out[cname] = dict(runs=len(nmean), n_mean=float(np.mean(nmean)), n_min=int(np.min(nmin)), tracks=ntr, divisions=ndiv,
                          extinctions=next_, mergers=nmer, nucleations=nnuc, n_life=int(life.size), median=float(q[1]),
                          q25=float(q[0]), q75=float(q[2]), mean=float(life.mean()) if life.size else float("nan"),
                          ratio_min=float(np.min(ratio)), ratio_max=float(np.max(ratio)), runs_extinct=ext_runs,
                          cap_lo=float(np.nanmean(cap0)), cap_hi=float(np.nanmean(cap1)))
        o = out[cname]
        lines.append(f"| {cname} | {o['runs']} | {o['n_mean']:.1f} | {o['n_min']} | {ntr} | {ndiv} | {next_} | {nmer} | {nnuc} | {o['n_life']} | "
                     f"{fmt(o['median'], 0)} | {fmt(o['q25'], 0)} to {fmt(o['q75'], 0)} | {fmt(o['mean'], 0)} | {o['ratio_min']:.4f} to {o['ratio_max']:.4f} | "
                     f"{o['cap_lo']:.3f} / {o['cap_hi']:.3f} |")
    return lines, out


def mi_table(m, systems, leads=None):
    lines = ["| system | rows per run | lead | estimate (bits) | s.e. | permutation floor, mean / max | cross-realisation floor, mean / max | excess over cross floor (s.e.) | above floor | I(Y_0; Y_l) on these rows | H(Y_l) |",
             "| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |"]
    for s in systems:
        if not m.has(s):
            continue
        for l in (leads or m.leads):
            if l not in m.leads:
                continue
            c = m.cell(s, l)
            pm = f"{c['perm_mean']:+.3f} / {c['perm'].max():+.3f}" if c["perm"].size else "n/a"
            cr = f"{c['cross_mean']:+.3f} / {c['cross'].max():+.3f}" if c["cross"].size else "n/a"
            lines.append(f"| {s} | {c['n']} | {l:+g} | {c['mean']:.3f} | {fmt(c['se'])} | {pm} | {cr} | {fmt(c['excess'])} ({fmt(c['excess_se'])}) | "
                         f"{yn(c['above'])} | {c['bound'].mean():.3f} | {float(np.mean(h2(c['p1']))):.3f} |")
    return lines


def band_table(m, p_stay, systems=("sub", "patch", "gap")):
    lam = 2 * p_stay - 1
    lines = ["| system | lead | estimate | s.e. | SDPI bound lambda^(2l) I_0 | lower extreme | upper extreme (Mrs Gerber) | position in band | within bounds (tol 0.03) |",
             "| --- | --- | --- | --- | --- | --- | --- | --- | --- |"]
    out = {}
    for s in systems:
        if not m.has(s):
            continue
        c0 = m.cell(s, 0)
        for l in (1, 2, 3, 4):
            c = m.cell(s, l)
            e = (1 - lam ** l) / 2
            he = float(h2(e))
            sd, lo, up = [], [], []
            for i in range(len(c["est"])):
                H0 = float(h2(c0["p1"][i])); I0 = min(max(c0["est"][i], 0.0), H0); Hl = float(h2(star(c0["p1"][i], e)))
                sd.append(lam ** (2 * l) * I0)
                up.append(Hl - float(h2(star(h2inv(H0 - I0), e))))
                lo.append(max(0.0, Hl - he - (1 - he) * (H0 - I0)))
            sd, lo, up = float(np.mean(sd)), float(np.mean(lo)), float(np.mean(up))
            ok = (c["mean"] <= sd + TOL) and (lo - TOL <= c["mean"] <= up + TOL)
            pos = (c["mean"] - lo) / (up - lo) if up > lo else float("nan")
            out[f"{s}@{l}"] = dict(est=c["mean"], se=c["se"], sdpi=sd, lower=lo, upper=up, ok=bool(ok), pos=float(pos))
            lines.append(f"| {s} | +{l} | {c['mean']:.3f} | {fmt(c['se'])} | {sd:.3f} | {lo:.3f} | {up:.3f} | {fmt(pos, 2)} | {yn(ok)} |")
    return lines, out


def fractions(m, systems=("sub", "gap", "patch")):
    lines = ["| system | H(Y_0) | I(X; Y_0) | f_0 = I(X; Y_0)/H(Y_0) (s.e.) | I(Y_0; Y_1) | I(X; Y_1) | f_1 = I(X; Y_1)/I(Y_0; Y_1) (s.e.) |",
             "| --- | --- | --- | --- | --- | --- | --- |"]
    out = {}
    for s in systems:
        if not m.has(s):
            continue
        c0, c1 = m.cell(s, 0), m.cell(s, 1)
        H0 = h2(c0["p1"])
        f0 = c0["est"] / H0
        if c1["bound"].min() > 0.05:
            f1 = c1["est"] / c1["bound"]
            f1m, f1s = float(f1.mean()), sem(f1)
        else:                                  # the present level holds (almost) nothing about Y_1: ratio undefined
            f1m, f1s = float("nan"), float("nan")
        out[s] = dict(f0=float(f0.mean()), f0_se=sem(f0), f1=f1m, f1_se=f1s, H0=float(H0.mean()), I0=c0["mean"],
                      I1=c1["mean"], B1=float(c1["bound"].mean()))
        lines.append(f"| {s} | {H0.mean():.3f} | {c0['mean']:.3f} | {f0.mean():.3f} ({fmt(sem(f0))}) | {c1['bound'].mean():.3f} | {c1['mean']:.3f} | "
                     f"{fmt(f1m)} ({fmt(f1s)}) |")
    return lines, out


def rec_agg(items):
    est = np.array([i["est"] for i in items if i["est"] is not None], dtype=float)
    perm = np.array([p for i in items for p in i["perm"]], dtype=float)
    pairs = [(i["est"], i["cross"]) for i in items if i["est"] is not None and i["cross"] is not None]
    cross = np.array([p[1] for p in pairs], dtype=float)
    H = float(np.mean([i["H"] for i in items]))
    if est.size == 0:
        return dict(mean=None, H=H, above=None)
    floor = max(perm.max() if perm.size else -np.inf, cross.max() if cross.size else -np.inf)
    d = dict(mean=float(est.mean()), se=sem(est), H=H, perm_mean=float(perm.mean()) if perm.size else float("nan"),
             perm_max=float(perm.max()) if perm.size else float("nan"),
             cross_mean=float(cross.mean()) if cross.size else float("nan"), cross_max=float(cross.max()) if cross.size else float("nan"))
    if len(pairs) > 1:
        ex = np.array([p[0] - p[1] for p in pairs])
        d["excess"], d["excess_se"] = float(ex.mean()), sem(ex)
        d["above"] = bool(d["mean"] > floor and d["excess"] > 3 * d["excess_se"])
    else:
        d["excess"], d["excess_se"], d["above"] = float("nan"), float("nan"), None
    return d


def rec_table(rec, cname):
    runs = list(rec["conditions"][cname].values())
    lines = [f"Rows: probes not covered by a subsystem at the sample time; {int(np.mean([x['n'] for x in runs]))} per run "
             f"({np.mean([x['frac_unoccupied'] for x in runs]):.2f} of all probe rows), {len(runs)} runs.", "",
             "| target | time s | estimate (bits) | s.e. | permutation floor, mean / max | cross-realisation floor, mean / max | excess over cross floor (s.e.) | above floor | H(target) | estimate / H | feed level alone |",
             "| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |"]
    out = {}
    for key, times, feedkey in (("whether", rec["lags"], "whether_feed"), ("when", ["classes"], None),
                                ("later", rec["leads"], "later_feed"), ("later_occ", rec["leads"], None)):
        for j, s in enumerate(times):
            d = rec_agg([x[key][j] for x in runs])
            fa = float(np.mean([x[feedkey][j] for x in runs])) if feedkey else None
            d["feed_alone"] = fa
            out[f"{key}@{s}"] = d
            if d["mean"] is None:
                lines.append(f"| {key} | {s} | n/a (target nearly constant) | | | | | n/a | {d['H']:.3f} | | {fmt(fa)} |")
                continue
            lines.append(f"| {key} | {s} | {d['mean']:.3f} | {fmt(d['se'])} | {fmt(d['perm_mean'])} / {fmt(d['perm_max'])} | {fmt(d['cross_mean'])} / {fmt(d['cross_max'])} | "
                         f"{fmt(d['excess'])} ({fmt(d['excess_se'])}) | {yn(d['above'])} | {d['H']:.3f} | {d['mean'] / d['H'] if d['H'] > 0 else float('nan'):.2f} | {fmt(fa)} |")
    return lines, out


def main():
    outdir, cond_file, mi_file, rec_file, dest = sys.argv[1:6]
    os.makedirs(dest, exist_ok=True)
    conds = json.load(open(cond_file))
    mi = json.load(open(mi_file))
    rec = json.load(open(rec_file))
    M = {c: MI(v) for c, v in mi["conditions"].items() if v["runs"]}
    L, checks = [], {}

    L += ["# I001 tables", "", "Generated by `analysis/make_tables.py`. Do not edit by hand.", "",
          "## T1. Persistence, turnover and budget", ""]
    lines, checks["persistence"] = persistence(outdir, conds)
    L += lines + ["", "Lifetimes are of completed tracks (born after the first frame and ended before the last). "
                  "Consumption / feed inflow: range over runs of the ratio of the time-averaged integrals of u v^2 and F(1-u). "
                  "Capture: mean of the integral of u v^2 over a subsystem, by the feed level at its position at the sample time "
                  "(for D0 the single mean)."]

    for c, title in (("D1", "D1, local switching (p_stay = 0.9)"), ("D3", "D3, unstructured (p_stay = 0.5)"), ("D2", "D2, travelling pattern"),
                     ("D2h", "D2h, travelling pattern with regions of length 10 (c = 0.1)"), ("D0", "D0, constant feed")):
        if c not in M:
            continue
        L += ["", f"## T2-{c}. Information about the feed at lead l: {title}", ""]
        if c == "D0":
            L += ["The feed is constant, so every target has zero entropy and nothing is estimated.", ""]
            continue
        L += mi_table(M[c], SYS)

    if "D1" in M:
        L += ["", "## T3. D1: predictive information against the bounds set by the memory of the present", ""]
        lines, checks["band_D1"] = band_table(M["D1"], 0.9)
        L += lines + ["", "Exact chain values of I(Y_0; Y_l) for a fair stationary chain: 0.531, 0.320, 0.198, 0.125 bits at l = 1 to 4. "
                      "Position in band: 0 = lower extreme (memory of the present is all-or-nothing), 1 = upper extreme (uniformly noisy memory)."]

    L += ["", "## T4. Fraction of the available information held, subsystems against the passive medium between them", ""]
    checks["fractions"] = {}
    for c in ("D1", "D3", "D2", "D2h"):
        if c in M:
            lines, checks["fractions"][c] = fractions(M[c])
            L += [f"**{c}**", ""] + lines + [""]

    L += ["## T5. Single descriptors of subsystems (estimate / cross-realisation floor mean), bits", ""]
    for c in ("D1", "D3", "D2"):
        if c not in M:
            continue
        leads = [l for l in (-2, -1, 0, 1, 2) if l in M[c].leads]
        L += [f"**{c}**", "", "| descriptor | " + " | ".join(f"l = {l:+g}" for l in leads) + " |", "| --- |" + " --- |" * len(leads)]
        for s in ("sub_mass", "sub_width", "sub_vel", "sub_skew", "sub"):
            if M[c].has(s):
                cells = [M[c].cell(s, l) for l in leads]
                L.append(f"| {s} | " + " | ".join(f"{x['mean']:.3f} / {fmt(x['cross_mean'])}" for x in cells) + " |")
        L.append("")

    L += ["## T6. Record left in the substrate", ""]
    checks["records"] = {}
    for c in ("D0", "D1", "D3", "D2"):
        if c in rec["conditions"] and rec["conditions"][c]:
            lines, checks["records"][c] = rec_table(rec, c)
            L += [f"**{c}**", ""] + lines + [""]

    L += ["## T7. Robustness of the observation (D1): threshold 0.2 and fine grid", "",
          "| condition | runs | rows per run | l = -1 | l = 0 | l = +1 | H(Y_0) | I(Y_0; Y_1) |", "| --- | --- | --- | --- | --- | --- | --- | --- |"]
    checks["robust"] = {}
    for c in ("D1", "D1theta", "D1fine"):
        if c in M:
            cs = [M[c].cell("sub", l) for l in (-1, 0, 1)]
            checks["robust"][c] = [x["mean"] for x in cs]
            L.append(f"| {c} | {cs[0]['runs']} | {cs[0]['n']} | " + " | ".join(f"{x['mean']:.3f} ({fmt(x['se'])})" for x in cs) +
                     f" | {float(np.mean(h2(cs[1]['p1']))):.3f} | {cs[2]['bound'].mean():.3f} |")
    if "D1" in M and "D1theta" in M:
        # the same two runs with the two thresholds
        sub = {k: v for k, v in M["D1"].runs.items() if k in ("D1_s1", "D1_s2")}
        m2 = MI(dict(leads=M["D1"].leads, runs=sub))
        cs = [m2.cell("sub", l) for l in (-1, 0, 1)]
        checks["robust"]["D1_s1-2"] = [x["mean"] for x in cs]
        L.append(f"| D1, seeds 1001-1002 only | 2 | {cs[0]['n']} | " + " | ".join(f"{x['mean']:.3f} ({fmt(x['se'])})" for x in cs) +
                 f" | {float(np.mean(h2(cs[1]['p1']))):.3f} | {cs[2]['bound'].mean():.3f} |")

    if len(sys.argv) > 6:
        far = json.load(open(sys.argv[6]))
        L += ["", "## T8. Post hoc control (not pre-registered): leads at which no information can physically be present", "",
              "Same estimator, surrogates and decision rule, at leads of 6 and 8 switch intervals in both directions. "
              "Any 'yes' here is a false positive of the rule and shows its resolution.", ""]
        checks["far"] = {}
        for c, v in far["conditions"].items():
            if v["runs"]:
                m = MI(v)
                L += [f"**{c}**", ""] + mi_table(m, ("sub", "patch", "gap")) + [""]
                for s_ in ("sub", "patch", "gap"):
                    for l in m.leads:
                        x = m.cell(s_, l)
                        checks["far"][f"{c}/{s_}/{l:+g}"] = dict(mean=x["mean"], excess=x["excess"], excess_se=x["excess_se"], above=x["above"])

    # the travelling drive at whole leads: excess over the cross floor, D2h against D2
    if "D2" in M and "D2h" in M:
        L += ["", "## T9. Travelling drive: excess over the cross-realisation floor at leads of one switch interval and more", "",
              "| system | D2, l = 1 | D2h, l = 1 | ratio D2h / D2 | D2h, l = 1.5 | D2h, l = 2 | D2h: l = 1.5 over l = 1 | D2h: l = 2 over l = 1 |", "| --- | --- | --- | --- | --- | --- | --- | --- |"]
        checks["travel"] = {}
        for s_ in ("sub", "patch", "gap"):
            a1, b1, b15, b2 = M["D2"].cell(s_, 1), M["D2h"].cell(s_, 1), M["D2h"].cell(s_, 1.5), M["D2h"].cell(s_, 2)
            r = b1["excess"] / a1["excess"]
            r_se = r * np.sqrt((a1["excess_se"] / a1["excess"]) ** 2 + (b1["excess_se"] / b1["excess"]) ** 2)
            checks["travel"][s_] = dict(D2_1=a1["excess"], D2h_1=b1["excess"], ratio=float(r), ratio_se=float(r_se),
                                        D2h_15=b15["excess"], D2h_2=b2["excess"])
            L.append(f"| {s_} | {a1['excess']:.3f} ({a1['excess_se']:.3f}) | {b1['excess']:.3f} ({b1['excess_se']:.3f}) | {r:.1f} ({r_se:.1f}) | "
                     f"{b15['excess']:.3f} ({b15['excess_se']:.3f}) | {b2['excess']:.3f} ({b2['excess_se']:.3f}) | {b15['excess'] / b1['excess']:.2f} | {b2['excess'] / b1['excess']:.2f} |")
        L += ["", "Standard errors in brackets (over runs; ratio by propagation). Theory note, section 2, predicted before these results: "
              "ratio D2h / D2 about 2.4 for equal amplitude; l = 2 over l = 1 about 0.03 under D2h. The same form gives 0.18 for l = 1.5 over l = 1 "
              "(computed after the results were seen)."]

    # numbers behind the expectations
    ck = checks
    ck["cells"] = {}
    for c in M:
        for s in SYS:
            if M[c].has(s):
                for l in M[c].leads:
                    x = M[c].cell(s, l)
                    ck["cells"][f"{c}/{s}/{l:+g}"] = dict(mean=x["mean"], se=x["se"], excess=x["excess"], excess_se=x["excess_se"], above=x["above"],
                                                           floor_max=x["floor_max"], cross_mean=x["cross_mean"], bound=float(x["bound"].mean()),
                                                           H=float(np.mean(h2(x["p1"]))), n=x["n"], runs=x["runs"])
    open(os.path.join(dest, "tables.md"), "w").write("\n".join(L) + "\n")
    json.dump(ck, open(os.path.join(dest, "checks.json"), "w"), indent=1)
    print("wrote", os.path.join(dest, "tables.md"))


if __name__ == "__main__":
    main()
