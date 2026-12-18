"""Reviewer check R2 (I003): do whitening at g = 1 (theory 3a, 4.2) and the first-order value formula
(1 - theta g) (theory 4.3) survive when stock, feed and effort are constrained to be non-negative and
fluctuations are not small?

Nonlinear mass-action model, mass conserving:
   feed      F_t = exp(f_t - s^2/2) > 0, f AR(1) with coefficient a and stationary sd s; mean feed 1
   stock     U_t = r0 X_{t-1} + F_t
   forecast  Uhat_t = E[U_t | past] exactly (lognormal conditional mean)
   effort    E_t = max(Ebar + g (Uhat_t - Uref)/Uref, 0)       (theorist's linear rule, clipped at zero)
        or   E_t = max(ln(Uhat_t / kappa), 0)                   ('constant expected escapement' rule)
   residual  X_t = U_t exp(-E_t);  uptake per unit effort = U_t (1 - exp(-E_t))/E_t
Uref is a slowly tracked running mean of the stock (rate 0.001 per step, as in the theorist's simulation).
kappa is set so mean effort is about Ebar.
Reported: coefficient of variation of the stock; fraction of steps with effort clipped at zero;
corr(X_t, Uhat_t), which the linear theory puts at 0 for g = 1; the slope of X on Uhat divided by exp(-Ebar),
which the theory puts at 1 - g; and the valued part Cov(Uhat, uptake per unit effort)/(Var(Uhat) phi(Ebar)),
which the theory puts at 1 - theta g.  One process, fixed seed."""
import numpy as np

def phi(E): return -np.expm1(-E) / E if E > 1e-12 else 1.0

def run(s, g, rule, n=150000, a=0.5, r0=0.95, Ebar=0.2, seed=5, Uref=None, kappa=None):
    rng = np.random.default_rng(seed)
    se = s * np.sqrt(1 - a * a); eps = rng.standard_normal(n) * se
    f = 0.0; X = np.exp(-Ebar) / (1 - r0 * np.exp(-Ebar))
    U_ = np.empty(n); Uh_ = np.empty(n); X_ = np.empty(n); per_ = np.empty(n); E_ = np.empty(n)
    for t in range(n):
        Uhat = r0 * X + np.exp(a * f + 0.5 * se * se - 0.5 * s * s)
        f = a * f + eps[t]; U = r0 * X + np.exp(f - 0.5 * s * s)
        if rule == 'linear': E = max(Ebar + g * (Uhat - Uref) / Uref, 0.0)
        else:                E = max(np.log(Uhat / kappa), 0.0)
        X = U * np.exp(-E)
        if rule == 'linear': Uref += 0.001 * (U - Uref)      # consumers track the mean stock slowly
        U_[t] = U; Uh_[t] = Uhat; X_[t] = X; per_[t] = U * phi(E); E_[t] = E
    b = n // 5
    return U_[b:], Uh_[b:], X_[b:], per_[b:], E_[b:]

Ebar = 0.2; theta = 1 / Ebar - 1 / np.expm1(Ebar); r0 = 0.95
U0 = 1 / (1 - r0 * np.exp(-Ebar))
print(f"Ebar = {Ebar}, theta = {theta:.4f}, 1/theta = {1/theta:.3f}; r_eff = {r0*np.exp(-Ebar):.3f}")
print("\nlinear rule E = max(Ebar + g*(Uhat-Uref)/Uref, 0)")
print("  sd(log feed)   g    cv(stock)  clipped   corr(X,Uhat)  slope/exp(-Ebar)  [1-g]    value ratio  [1-theta g]   uptake/feed")
for s in (0.05, 0.3, 0.8, 1.5):
    for g in (0.5, 1.0, 2.0):
        U, Uh, X, per, E = run(s, g, 'linear', Uref=U0)
        C = np.cov(np.vstack([X, Uh, per])); vh = C[1, 1]
        print(f"  {s:<13}  {g:<4} {U.std()/U.mean():.4f}     {np.mean(E <= 0):.4f}    {C[0,1]/np.sqrt(C[0,0]*vh):+.4f}       "
              f"{C[0,1]/vh/np.exp(-Ebar):+.4f}          {1-g:+.2f}    {C[1,2]/(vh*phi(Ebar)):+.4f}      {1-theta*g:+.4f}       {np.mean(U - X):.4f}")
print("\n'constant expected escapement' rule E = max(ln(Uhat/kappa), 0): the exact nonlinear counterpart of g = 1")
print("  sd(log feed)   mean effort  cv(stock)  clipped   corr(X,Uhat)   corr(X_t, X_t-1)   uptake/feed")
for s in (0.05, 0.3, 0.8, 1.5):
    kappa = U0 * np.exp(-Ebar)
    for _ in range(3):                                       # adjust kappa so mean effort is close to Ebar
        U, Uh, X, per, E = run(s, 1.0, 'escapement', kappa=kappa)
        kappa *= np.exp(E.mean() - Ebar)
    U, Uh, X, per, E = run(s, 1.0, 'escapement', kappa=kappa)
    print(f"  {s:<13}  {E.mean():.4f}       {U.std()/U.mean():.4f}     {np.mean(E <= 0):.4f}    {np.corrcoef(X, Uh)[0,1]:+.4f}        "
          f"{np.corrcoef(X[1:], X[:-1])[0,1]:+.4f}            {np.mean(U - X):.4f}")
print(f"  (s.e. of a correlation here is about {1/np.sqrt(120000):.4f})")
print("\nwhere does the valued part change sign when fluctuations are not small? linear rule, value ratio by g")
print("  (first-order theory: zero at g = 1/theta = %.3f, negative beyond)" % (1 / theta))
for s in (0.05, 0.3, 0.8):
    row = []
    for g in (2.0, 2.5, 3.0, 4.0, 6.0, 10.0):
        U, Uh, X, per, E = run(s, g, 'linear', Uref=U0)
        C = np.cov(np.vstack([Uh, per]))
        row.append(f"g={g}: {C[0,1]/(C[0,0]*phi(Ebar)):+.3f} (clipped {np.mean(E <= 0):.2f}, cv {U.std()/U.mean():.2f})")
    print(f"  sd(log feed) {s}: " + "; ".join(row))
print("R2 DONE")
