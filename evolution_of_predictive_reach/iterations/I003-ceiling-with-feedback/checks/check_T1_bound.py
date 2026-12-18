"""Check of Result 1: q <= min(m, P_E) + T, T <= H(S|E), with exact finite Markov chains
and with the linear Gaussian model with a private signal. Exact linear algebra, no sampling."""
import numpy as np
from common import *
rng = np.random.default_rng(20261218)

def H(p):
    p = p[p > 1e-300]; return -(p * np.log(p)).sum()

def MI(pxy):
    return H(pxy.sum(1)) + H(pxy.sum(0)) - H(pxy.ravel())

def chain(nF, nU, nS, feedback=True, conc=0.3):
    PF = rng.dirichlet(np.ones(nF) * conc, size=nF)
    PU = rng.dirichlet(np.ones(nU) * conc, size=(nF, nU, nS))          # U' | f,u,s
    if not feedback:
        PU[:] = PU[:, :, :1, :]                                        # U' ignores s
    PS = rng.dirichlet(np.ones(nS) * conc, size=(nF, nU, nS))          # S' | f,u,s
    n = nF * nU * nS
    P = np.einsum('fg,fusv,fusw->fusgvw', PF, PU, PS).reshape(n, n)
    w, v = np.linalg.eig(P.T); pi = np.real(v[:, np.argmax(np.real(w))]); pi = pi / pi.sum()
    pi = pi.reshape(nF, nU, nS)
    J = np.einsum('fus,fusv->fusv', pi, PU)                            # joint of (F,U,S, U')
    pE_S_Y = J.reshape(nF * nU, nS, nU)                                # (E, S, Y)
    q = MI(pE_S_Y.sum(0)); m = MI(pE_S_Y.sum(2)); PE = MI(pE_S_Y.sum(1))
    T = sum(pE_S_Y[e].sum() * MI(pE_S_Y[e] / pE_S_Y[e].sum()) for e in range(nF * nU))
    HS_E = H(pE_S_Y.sum(2).ravel()) - H(pE_S_Y.sum((1, 2)))
    return q, m, PE, T, HS_E

ok = True
for fb in (True, False):
    viol_new = viol_k01 = 0; worst = -1; maxT = 0
    N = 4000
    for _ in range(N):
        q, m, PE, T, HS = chain(2, 3, 3, feedback=fb)
        if q > min(m, PE) + T + 1e-10 or T > HS + 1e-10: viol_new += 1
        if q > min(m, PE) + 1e-10: viol_k01 += 1
        worst = max(worst, q - min(m, PE)); maxT = max(maxT, T)
    print(f"finite chains, feedback={fb}: {N} random chains; new bound violated {viol_new}; "
          f"K01 form violated {viol_k01}; max(q - min(m,P_E)) = {worst:.4f} nats; max T = {maxT:.4f}")
    ok &= (viol_new == 0) and (fb or viol_k01 == 0) and ((not fb) or viol_k01 > 0)
    if not fb: ok &= maxT < 1e-10

# extreme case: the consumer writes its own private fair coin into the substrate
nS = 3
J = np.zeros((1, nS, nS))
for s in range(nS): J[0, s, s] = 1 / nS
print(f"private-coin example: q = {MI(J.sum(0)):.4f}, m = 0, P_E = 0, T = ln 3 = {np.log(3):.4f}")

# linear Gaussian, private noisy signal s = p + nu, harvest g*phi*s
def lg(a, r, g, sn2):
    phi = 0.5
    for _ in range(500):
        c = r * (1 - g * phi)
        M = np.array([[c, a * a], [0, a]]); B = np.array([[r + a, -r * g * phi], [1.0, 0.0]])
        Vp = solve_discrete_lyapunov(M, B @ np.diag([1.0, sn2]) @ B.T)[0, 0]
        phi = Vp / (Vp + sn2)
    varx = (1 - g * phi) ** 2 * Vp + 1 + (g * phi) ** 2 * sn2
    cov = (1 - g * phi) * Vp - g * phi * sn2
    q = -0.5 * np.log(1 - cov ** 2 / (varx * (Vp + sn2)))
    m = 0.5 * np.log(1 + Vp / sn2)
    PE = 0.5 * np.log(varx / (1 + (g * phi) ** 2 * sn2))
    T = 0.5 * np.log(1 + (g * phi) ** 2 * sn2)
    # T directly from the conditional covariance of (s, x) given p
    C = np.array([[sn2, -g * phi * sn2], [-g * phi * sn2, 1 + (g * phi) ** 2 * sn2]])
    Tdir = -0.5 * np.log(np.linalg.det(C) / (C[0, 0] * C[1, 1]))
    return q, m, PE, T, Tdir
bad = 0; above = 0; n = 0
for a in (0.0, 0.5, 0.9):
    for r in (0.2, 0.6, 0.95):
        for g in (0.3, 1.0, 1.6):
            for sn2 in (0.1, 1.0, 10.0, 100.0):
                q, m, PE, T, Td = lg(a, r, g, sn2); n += 1
                bad += (q > min(m, PE) + T + 1e-10) or abs(T - Td) > 1e-9
                above += q > min(m, PE) + 1e-10
print(f"linear Gaussian with private signal: {n} parameter sets; bound or T-formula failures {bad}; "
      f"cases with q above K01's form {above}")
q, m, PE, T, _ = lg(0.0, 0.6, 1.6, 100.0)
print(f"  example a=0 r=0.6 g=1.6 noise var 100: q={q:.4f} m={m:.4f} P_E={PE:.4f} T={T:.4f} nats")
ok &= bad == 0 and above > 0
print("RESULT 1 CHECK:", "PASS" if ok else "FAIL")
