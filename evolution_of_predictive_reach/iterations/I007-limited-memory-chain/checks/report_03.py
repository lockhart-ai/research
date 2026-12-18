"""report_03.  Prints the tables of sim_03_nonlinear_chain.py from its JSON output (no computation
beyond ratios).  Usage: python3 report_03.py out_03_nonlinear_chain_seed20261218.json"""
import sys, json
import numpy as np
d = json.load(open(sys.argv[1])); out = d['out']
# A chain is INVALID from the first position at which the adjustment of the crowd's reference mean and
# weights failed (effort at zero on at least 99 per cent of steps in the final run: the reference mean
# had run away from the actual mean).  Such rows are printed in the reference tables, marked, and left
# out of every summary; they are counted below.
nbad = 0; nch = 0
for o in out:
    bad = False
    for r in o['rows']:
        bad = bad or r['z0'] >= 0.99 or r.get('chg', 0) > 0.05      # also: last adjustment round still moving by more than 5 per cent
        r['valid'] = not bad
    nch += 1; nbad += bad
print(f"chains: {nch}; chains in which the adjustment failed at some position (rows from there on excluded from summaries): {nbad}")
for o in out:
    if not o['rows'][-1]['valid']:
        c = o['cfg']; j = next(r['j'] for r in o['rows'] if not r['valid'])
        print(f"   failed: a={c['a']} e={c['e']} r0={c['r0']} sigma={c['sigma']} {c['kind']} k={c['k']} g={c['g']:.2f}: from position {j}")
print(f"seed {d['seed']}; value = gain by matched removal out of sample; 'ratio k:1' = value of a lone k-symbol reader over a lone one-symbol reader's (per unit of modulation coefficient, as the I005 reviewer);")
print("v = assumption 11's value (squared gain per unit variance of modulation, relative units); A = exact available information (nats); held = mutual information of the forecast and the next stock (nats)")
def lab(c):
    if c['kind'] == 'C0': return 'C0 passive'
    if c['kind'] == 'win': return f"exploiters k={c['k']} {'g=1' if c['glab']=='sole' else 'g=1/theta'}"
    if c['kind'] == 'C1': return f"C1 slope-matched to k={c['matchk']}"
    if c['kind'] == 'C1x': return 'C1x fixed residual'
    if c['kind'] == 'C2': return 'C2 full information g=1'
    if c['kind'] == 'C3lag': return f"C3 lagged responder {c['beta']}"
sigmas = sorted(set(o['cfg']['sigma'] for o in out))
bases = []
for o in out:
    b = (o['cfg']['a'], o['cfg']['e'], o['cfg']['r0'])
    if b not in bases: bases.append(b)
# ---- reference set in full
for sg in sigmas:
    print(f"\n== reference set a=0.5 e=0.3 r0=0.9, sigma={sg}: by position j")
    for o in out:
        c = o['cfg']
        if (c['a'], c['e'], c['r0'], c['sigma']) != (0.5, 0.3, 0.9, sg): continue
        print(f"   {lab(c)}")
        print("     j  supply   cv2x1e4  effort=0 | share 1/2/4/8 of 12 symbols | ratio 2:1 4:1 8:1 12:1 | v x1e4 for 1/2/4/8/12 symbols | A exact | held 1/4/12 | whole record forecasts | weights (last change)")
        for r in o['rows']:
            G = r['G']; v = r['v']; sh = r['share']
            if not r['valid']: print(f"     {r['j']:2d} (adjustment failed here or above; row not valid)"); continue
            rat = lambda k: G[str(k)] / G['1'] if abs(G['1']) > 1e-14 else float('nan')
            print(f"     {r['j']:2d} {r['supply']:.5f} {r['cv2']*1e4:9.2f} {r['z0']:.4f} | {sh['1']:.3f}/{sh['2']:.3f}/{sh['4']:.3f}/{sh['8']:.3f} | {rat(2):6.2f} {rat(4):6.2f} {rat(8):6.2f} {rat(12):6.2f} | "
                  + "/".join(f"{v[str(k)]*1e4:.3g}" for k in (1, 2, 4, 8, 12)) + f" | {r['A']:.2f} | " + "/".join(f"{r['held'][str(k)]:.2f}" for k in (1, 4, 12)) + f" | {r['r2']['12']:.3f} | {np.round(r['b'][:max(c['k'],1)],3).tolist()} ({r['chg']:.0e})")
# ---- summary over the six base sets
def least(r, frac):
    full = r['v']['12']
    for k in sorted(int(x) for x in r['v']):
        if r['v'][str(k)] >= frac * full: return k
    return 13
for sg in sigmas:
    print(f"\n== all six base sets, sigma={sg}: at positions 3, 6, 10: [min/median/max over base sets] of ratio 4:1 | ratio 12:4 | least symbols for 95 per cent of the 12-symbol value v | one-symbol share | cv2x1e4 | effort=0")
    kinds = []
    for o in out:
        if o['cfg']['sigma'] == sg and lab(o['cfg']) not in kinds: kinds.append(lab(o['cfg']))
    for kd in kinds:
        line = f"   {kd:28s}"
        for j in (3, 6, 10):
            rr = [o['rows'][j - 1] for o in out if o['cfg']['sigma'] == sg and lab(o['cfg']) == kd and o['rows'][j - 1]['valid']]
            if not rr: line += f" | j={j}: no valid chain"; continue
            q = lambda x: f"{np.min(x):.3g}/{np.median(x):.3g}/{np.max(x):.3g} (n={len(x)})"
            r41 = [r['G']['4'] / r['G']['1'] if abs(r['G']['1']) > 1e-14 else np.nan for r in rr]
            r124 = [r['G']['12'] / r['G']['4'] for r in rr]
            line += f" | j={j}: {q(r41)} ; {q(r124)} ; {q([least(r, 0.95) for r in rr])} ; {q([r['share']['1'] for r in rr])} ; {q([r['cv2']*1e4 for r in rr])} ; {q([r['z0'] for r in rr])}"
        print(line)
# ---- question 5: where relative variance stops growing
print("\n== question 5: relative variance x1e4 by position (reference set), and fraction of steps with effort at zero in brackets")
for sg in sigmas:
    for o in out:
        c = o['cfg']
        if (c['a'], c['e'], c['r0'], c['sigma']) != (0.5, 0.3, 0.9, sg) or c['kind'] not in ('C0', 'win', 'C1x', 'C2'): continue
        print(f"   sigma={sg} {lab(c):26s}: " + " ".join((f"{r['cv2']*1e4:.3g}[{r['z0']:.2f}]" if r['valid'] else 'x') for r in o['rows']))
print("\n== question 5, all six base sets: ratio of relative variance at position 10 to position 9, and at position 5 to 4 (growth per stage); uptake over supply at position 10")
for sg in sigmas:
    for kd in ['C0 passive'] + [f"exploiters k={k} {g}" for g in ('g=1', 'g=1/theta') for k in (1, 2, 3, 4)]:
        rr = [o['rows'] for o in out if o['cfg']['sigma'] == sg and lab(o['cfg']) == kd and o['rows'][-1]['valid']]
        if not rr: continue
        q = lambda x: f"{np.min(x):.3g}/{np.median(x):.3g}/{np.max(x):.3g} (n={len(x)})"
        print(f"   sigma={sg} {kd:26s}: 10:9 {q([r[9]['cv2']/r[8]['cv2'] for r in rr])} | 5:4 {q([r[4]['cv2']/r[3]['cv2'] for r in rr])} | cv at 10 {q([r[9]['cv2']**0.5 for r in rr])} | effort=0 at 10 {q([r[9]['z0'] for r in rr])} | uptake/supply {q([r[9]['uptake_over_supply'] for r in rr])}")
