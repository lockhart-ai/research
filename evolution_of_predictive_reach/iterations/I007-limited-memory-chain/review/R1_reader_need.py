"""R1 (reviewer).  Question 2, own recomputation with rv.py (frequency domain; the whole-record
forecast from the spectral factorisation, not from a window of 200).
 (a) the report's reference table: reader at position 6, conversion noise 2 per cent, share of
     the own record's forecast captured by k' symbols, for writers' windows k = 0..8, full
     information (no noise) and fixed residual (no noise).  Report: 0.573 0.897 0.994 for k = 1;
     0.089 0.535 0.928 for k = 2; n95 = 1, 3, 5, 5, 6, 8, 10 for k = 0, 1, 2, 3, 4, 6, 8.
 (b) parameter sets OUTSIDE the pre-registered grid, and other conversion fractions kappa:
     W95 at position 8 and the part beyond k, for k = 1, 2, 4, 8.
What would CONTRADICT "the reader needs about k + 1 to k + 2": W95 <= k outside the grid.
"""
import numpy as np
import rv
KS = list(range(1, 25))
def prof(S):
    full = rv.whole_record(S)[0]
    return np.array([rv.fit(S, rv.feat_window(k))[1] for k in KS]) / full
print("== (a) reference set a=0.5 e=0.3 r0=0.9, position 6: shares for k' = 1, 2, 4, 6, 8, 12 | W95 | part beyond k")
for k in (0, 1, 2, 3, 4, 6, 8):
    ch = rv.chain(0.5, 0.3, 0.9, ('feats', rv.feat_window(k)) if k else None, 6)
    sh = prof(rv.spec(ch[5]['probe'], ch[5]['var']))
    print(f"   k={k}: " + " ".join(f"{sh[q-1]:.3f}" for q in (1, 2, 4, 6, 8, 12)) + f" | {rv.n_at(sh, KS, 0.95)} | " + (f"{1-sh[k-1]:.2f}" if k else ""))
for nm, crowd in (("full information", ('full',)), ("fixed residual", ('slope', 1.0))):
    ch = rv.chain(0.5, 0.3, 0.9, crowd, 6, nu=0.0); sh = prof(rv.spec(ch[5]['probe'], ch[5]['var']))
    print(f"   {nm}: " + " ".join(f"{sh[q-1]:.3f}" for q in (1, 2, 4)) + f" | {rv.n_at(sh, KS, 0.95)}")
print("\n== (b) outside the pre-registered grid: W95 at position 8 (part beyond k) for k = 1, 2, 4, 8; passive W95 first")
for (a, e, r0, kap) in [(0.7, 0.2, 0.8, 0.5), (0.3, 0.6, 0.7, 0.5), (0.95, 0.4, 0.6, 0.5), (0.0, 0.9, 0.9, 0.5), (0.2, 0.4, 0.3, 0.5), (0.5, 0.3, 0.9, 0.2), (0.5, 0.3, 0.9, 0.9), (0.98, 0.3, 0.9, 0.5)]:
    cells = []
    ch = rv.chain(a, e, r0, None, 8, kappa=kap); cells.append(str(rv.n_at(prof(rv.spec(ch[7]['probe'], ch[7]['var'])), KS, 0.95)))
    for k in (1, 2, 4, 8):
        ch = rv.chain(a, e, r0, ('feats', rv.feat_window(k)), 8, kappa=kap)
        if len(ch) < 8 or not all(x['ok'] and x['stable'] for x in ch[:7]): cells.append('x'); continue
        sh = prof(rv.spec(ch[7]['probe'], ch[7]['var'])); cells.append(f"{rv.n_at(sh, KS, 0.95) or '>24'} ({1-sh[k-1]:.2f})")
    print(f"   a={a} e={e} r0={r0} kappa={kap}: " + " | ".join(cells), flush=True)
