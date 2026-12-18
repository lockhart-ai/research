"""report_03b.  Compact summary of sim_03 outputs: failures of adjustment, least window by position
(median over valid base sets), growth of relative variance, where the value per unit of mean
stock peaks.  Usage: python3 report_03b.py FILE.json"""
import sys, json, numpy as np
D = json.load(open(sys.argv[1])); d = D['out']
def lab(c):
    return {'C0': 'C0 passive', 'win': f"k={c['k']} {'g=1' if c.get('glab') == 'sole' else 'g=1/theta'}", 'C1': f"C1 matched to k={c.get('matchk')}", 'C1x': 'C1x fixed residual', 'C2': 'C2 full information', 'C3lag': f"C3 lagged {c.get('beta')}"}[c['kind']]
def least(r, frac=0.95):
    ks = sorted(int(x) for x in r['v']); full = r['v']['12']
    return next(k for k in ks if r['v'][str(k)] >= frac * full)
BAD = lambda r: r['z0'] >= 0.99 or r.get('chg', 0) > 0.05      # effort at zero throughout, or the last adjustment round still moved the weights or the reference mean by more than 5 per cent
def ok(o, j): return not any(BAD(r) for r in o['rows'][:j + 1])
sig = d[0]['cfg']['sigma']
bad = [o for o in d if not ok(o, 9)]
print(f"seed {D['seed']} sigma {sig}: {len(d)} chains; adjustment failed in {len(bad)}: " + "; ".join(f"({o['cfg']['a']},{o['cfg']['e']},{o['cfg']['r0']}) {lab(o['cfg'])} from {next(r['j'] for r in o['rows'] if BAD(r))}" for o in bad))
kinds = []
for o in d:
    if lab(o['cfg']) not in kinds: kinds.append(lab(o['cfg']))
print("least window for 95% of the 12-symbol reader's value (reader inside the crowd), median over valid base sets, positions 1..10 [n valid at 10] | one-symbol share at 6 | growth of relative variance per stage 4->5, 9->10 | cv at 10 | effort at zero at 10 | position where the 12-symbol value per unit mean stock peaks (median)")
for kd in kinds:
    oo = [o for o in d if lab(o['cfg']) == kd]
    med = []
    for j in range(10):
        v = [least(o['rows'][j]) for o in oo if ok(o, j)]
        med.append(f"{np.median(v):.1f}" if v else "-")
    val = [o for o in oo if ok(o, 9)]
    if not val: print(f"  {kd:22s}: " + " ".join(med) + " [0]"); continue
    q = lambda x: f"{np.median(x):.3g}"
    print(f"  {kd:22s}: " + " ".join(med) + f" [{len(val)}] | {q([o['rows'][5]['share']['1'] for o in val])} | {q([o['rows'][4]['cv2']/o['rows'][3]['cv2'] for o in val])}, {q([o['rows'][9]['cv2']/o['rows'][8]['cv2'] for o in val])}"
          f" | {q([o['rows'][9]['cv2']**0.5 for o in val])} | {q([o['rows'][9]['z0'] for o in val])} | {q([1 + int(np.argmax([r['v']['12'] for r in o['rows']])) for o in val])}")
