"""I006 check for question 2: the access curve with the lead as a parameter.

Formulas and statements under test (theory note, Result 2). P_k(L) is the
fraction of Var(u_t) predicted from the last k values of the own record at
t - L; S1(L) = P_1(L) / P_inf(L) is the share one symbol captures.

 (2.1) one timescale: P_k(L) = a^(2L) for every k.
 (2.2) separated timescales, components seen: S1 = (sum w a^L)^2 / sum w a^(2L)
       is non-increasing in L and tends to the share of the slowest component.
 (2.3) own record only: computed. Statement to test: S1 against the whole own
       record also falls with L, and a few symbols do not restore it when
       the slow component is long-lived.
 (2.4) long memory, parameter d: P_inf(L) = sum_{k>=L} psi_k^2 / sum psi_k^2
       falls as L^(2d-1); rho(L)^2 as L^(4d-2); so S1 falls as L^(2d-1).
       The window needed for 90 per cent of P_inf grows in proportion to L.
 (2.5) information and value: with q = -(1/2) ln(1 - P), valued fraction
       = 1 - exp(-2q); the ratio valued / (2q) tends to 1 at long lead and to
       0 as P -> 1.
 (2.6) exact, not Gaussian: a hidden two-state signal seen through binary
       noise. For every window k the exact valued variance at lead L is
       a^(2(L-1)) times its value at lead 1 (the lead rescales, the memory
       needed does not change), while the exact information does not scale
       that simply.

What would contradict them.
 A. A second symbol adding value for a first-order supply at any lead.
 B. S1 (components seen) rising between consecutive leads, or a limit
    different from the slowest share by more than 1e-6 at L = 3000.
 C. A fitted log-log slope of S1 for the long-memory supply differing from
    2d - 1 by more than 0.03 over L = 50 to 400, or a 90-per-cent window that
    does not grow with L (ratio window/L changing by more than a factor 2
    between L = 10 and L = 80).
 D. In (2.6), a ratio valued(L)/valued(1) differing from a^(2(L-1)) by more
    than 1e-10 for any k, or the linear window predictor beating the exact
    conditional mean.

Amended after the independent review: parts B, C and E, like A and D, are
enumerated identities of linear prediction and of a two-state chain (in E
the scaling a^(2(L-1)) holds for every window because the chain's forecast at
lead L is a^(L-1) times its forecast at lead 1). They test the code. Only
part F compares with something computed elsewhere (I005). No nonlinear case
is run here: the brief's constraint 5 is not met for Result 2.

Run: python3 check_Q2_access_vs_lead.py > out_Q2_access_vs_lead.txt
"""
import itertools
import numpy as np
from lead_common import (acov_ar1, acov_components, acov_arfima, psi_arfima, rho2, P_window, P_state)

print("== A. one timescale: every window gives a^(2L) ==")
bad = 0
for a in (0.3, 0.8, 0.97):
    C = acov_ar1(a, 200)
    for L in (0, 1, 4, 20):
        vals = [P_window(C, L, k) for k in (1, 2, 5, 20)]
        flag = max(abs(v - a ** (2 * L)) for v in vals) > 1e-9
        bad += flag
        print(f"a={a} L={L:2d}  a^2L={a ** (2 * L):.6f}  k=1,2,5,20: " + " ".join(f"{v:.6f}" for v in vals)
              + ("  FAIL" if flag else "  ok"))
print("failures:", bad)

print("\n== B. separated timescales ==")
bad = 0
cases = (([0.5, 0.5], [0.3, 0.97]), ([0.6, 0.3, 0.1], [0.2, 0.9, 0.995]), ([0.8, 0.2], [0.5, 0.99]))
for v, a in cases:
    w = np.array(v) / sum(v)
    C = acov_components(v, a, 5000)
    prev = 1.0
    print(f"shares {w} a={a}")
    print("   L   avail.nats  P_state  P_record  one symbol  S1(state)  S1(record)  k for 95% of record  P(k=2) P(k=3)")
    for L in (0, 1, 2, 3, 5, 10, 20, 50, 100, 300, 1000, 3000):
        ps, r2_ = P_state(v, a, L), rho2(C, L)
        pinf = P_window(C, L, 400) if L else 1.0
        s1 = r2_ / ps
        k95 = next(k for k in range(1, 401) if (P_window(C, L, k) if L else 1.0) >= 0.95 * pinf)
        flag = s1 > prev + 1e-12
        bad += flag
        prev = s1
        A = -0.5 * np.log(1 - pinf) if pinf < 1 else np.inf
        p2 = P_window(C, L, 2) if L else 1.0
        p3 = P_window(C, L, 3) if L else 1.0
        print(f"{L:5d}  {A:9.4f}  {ps:.5f}  {pinf:.5f}   {r2_:.5f}    {s1:.4f}     {r2_ / pinf:.4f}      {k95:4d}"
              f"              {p2:.5f} {p3:.5f}" + ("  FAIL" if flag else ""))
    slow = w[np.argmax(a)]
    flag = abs(prev - slow) > 1e-6
    bad += flag
    print(f"   limit of S1(state) at L=3000: {prev:.6f}; share of slowest component {slow:.6f}" + ("  FAIL" if flag else "  ok"))
print("failures:", bad)

print("\n== C. long memory ==")
bad = 0
for d in (0.2, 0.3, 0.4):
    n = 400_000
    psi = psi_arfima(d, n)
    tail = np.cumsum((psi ** 2)[::-1])[::-1]          # sum_{k >= L} psi_k^2 (truncated at n)
    # tail beyond n: integral of k^(2d-2)/Gamma(d)^2
    from scipy.special import gamma
    corr = n ** (2 * d - 1) / ((1 - 2 * d) * gamma(d) ** 2)
    tot = tail[0] + corr
    C = acov_arfima(d, 3000)
    Ls = np.array([1, 2, 5, 10, 20, 50, 100, 200, 400])
    Pinf = (tail[Ls] + corr) / tot
    r2s = np.array([rho2(C, L) for L in Ls])
    S1 = r2s / Pinf
    sl = np.polyfit(np.log(Ls[5:]), np.log(S1[5:]), 1)[0]
    slP = np.polyfit(np.log(Ls[5:]), np.log(Pinf[5:]), 1)[0]
    flag = abs(sl - (2 * d - 1)) > 0.03
    bad += flag
    print(f"d={d}: Var check C(0)={C[0]:.4f} sum psi^2={tot:.4f}")
    print("   L:        " + " ".join(f"{L:7d}" for L in Ls))
    print("   P_inf(L): " + " ".join(f"{p:7.4f}" for p in Pinf))
    print("   rho^2:    " + " ".join(f"{p:7.4f}" for p in r2s))
    print("   S1:       " + " ".join(f"{p:7.4f}" for p in S1))
    print(f"   slope of S1, L=50..400: {sl:.3f} (theory {2 * d - 1:.3f}); slope of P_inf: {slP:.3f} (theory {2 * d - 1:.3f})"
          + ("  FAIL" if flag else "  ok"))
    ks = []
    for L in (10, 20, 40, 80):
        pinf = (tail[L] + corr) / tot
        k90 = next(k for k in range(1, 2500) if P_window(C, L, k) >= 0.9 * pinf)
        ks.append(k90)
    ratio = [k / L for k, L in zip(ks, (10, 20, 40, 80))]
    flag = max(ratio) / min(ratio) > 2
    bad += flag
    print(f"   window for 90% of P_inf at L=10,20,40,80: {ks}; window/L = " + " ".join(f"{r:.2f}" for r in ratio)
          + ("  FAIL" if flag else "  ok"))
print("failures:", bad)

print("\n== D. information against value (Gaussian) ==")
for P in (0.999, 0.99, 0.9, 0.5, 0.1, 0.01, 0.001):
    q = -0.5 * np.log(1 - P)
    print(f"predictable fraction {P:6.3f}  information {q:7.4f} nats  valued/(2q) = {P / (2 * q):.4f}")

print("\n== E. exact: hidden two-state signal through binary noise ==")
# s_t in {0,1}, stays with probability p; y_t = s_t xor n_t, n_t = 1 with probability nu.
# Window reader: the last k values of y, committed at t - L, target y_t.
bad = 0
for p, nu in ((0.95, 0.2), (0.8, 0.1), (0.98, 0.35)):
    a = 2 * p - 1
    T = np.array([[p, 1 - p], [1 - p, p]])
    print(f"p_stay={p} noise={nu}: correlation of the hidden signal per step {a:.2f}")
    for k in (1, 2, 4, 8):
        probs, post = [], []
        for win in itertools.product((0, 1), repeat=k):
            alpha = np.array([0.5, 0.5])
            for i, y in enumerate(win):
                if i:
                    alpha = alpha @ T
                alpha = alpha * np.where(np.arange(2) == y, 1 - nu, nu)
            probs.append(alpha.sum())
            post.append(alpha / alpha.sum())
        probs, post = np.array(probs), np.array(post)
        row = []
        val1 = None
        for L in (1, 2, 5, 10):
            sL = post @ np.linalg.matrix_power(T, L)             # P(s_t | window at t-L)
            py1 = sL[:, 1] * (1 - nu) + sL[:, 0] * nu            # P(y_t = 1 | window)
            valued = float(probs @ (py1 - 0.5) ** 2) / 0.25      # fraction of Var(y)
            h = lambda x: -(x * np.log(x) + (1 - x) * np.log(1 - x))
            info = np.log(2) - float(probs @ h(py1))
            # best linear predictor from the same window
            Cy = np.array([(1.0 if s == 0 else (1 - 2 * nu) ** 2 * a ** s) for s in range(L + k + 1)]) * 0.25
            lin = P_window(Cy, L, k)
            if val1 is None:
                val1 = valued
            flag = abs(valued / val1 - a ** (2 * (L - 1))) > 1e-10 or lin > valued + 1e-12
            bad += flag
            row.append(f"L={L}: valued {valued:.5f} (linear {lin:.5f}) info {info:.5f}" + (" FAIL" if flag else ""))
        print(f"  k={k}: " + " | ".join(row))
print("failures:", bad)

print("\n== F. consistency with I005 (read-only; its review confirms these figures) ==")
# I005 Result 2d: baseline chain, a = 0.5, c0 = 0.63; at a six-step lead one symbol captures 0.862, 0.654,
# 0.494, 0.514 of the own record's forecast variance at positions 1, 2, 4, 6; the review adds 0.20 at a
# twelve-step lead, position 6. Stock j has moving-average weights of 1/((1 - c0 B)^j (1 - a B)).
# What would contradict: any of the five shares differing from I005's by more than 0.002 (0.005 for the
# review's two-figure number). This tests that S1 = rho(L)^2 / P_inf(L) here is the quantity I005 computed.
bad = 0
a_, c0 = 0.5, 0.63
n = 4000
for j, L, ref, tol in ((1, 6, 0.862, 0.002), (2, 6, 0.654, 0.002), (4, 6, 0.494, 0.002), (6, 6, 0.514, 0.002), (6, 12, 0.20, 0.005)):
    psi = a_ ** np.arange(n)
    for _ in range(j):
        out = np.empty(n)
        acc = 0.0
        for k in range(n):
            acc = c0 * acc + psi[k]
            out[k] = acc
        psi = out
    C = np.array([np.dot(psi[:n - s], psi[s:]) for s in range(L + 1)])
    Pinf = np.sum(psi[L:] ** 2) / np.sum(psi ** 2)
    S1 = (C[L] / C[0]) ** 2 / Pinf
    flag = abs(S1 - ref) > tol
    bad += flag
    print(f"position {j} lead {L}: one-symbol share {S1:.4f} (I005: {ref}); predictable fraction at that lead {Pinf:.4f}"
          + ("  FAIL" if flag else "  ok"))
print("failures:", bad)
