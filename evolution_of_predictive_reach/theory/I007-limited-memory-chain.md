# Exploiters with limited memory in a chain of by-products: what they write, and who needs what to read it

Bears on: Q3.2 (can exploitation make prediction more valuable for a later
system), Q3.1 (what could supply a sequence of opportunities), Q3.3. Written
for iteration I007 on 2026-12-18, after its pre-registration (commit
9fa2e2d). It tests candidate principle P25, which came from one reviewer's
computation in the review of I005. No principle IDs are assigned here.

Each statement carries one of five words. **Proved**: follows from the
numbered assumptions by the argument given. **Derived under an
approximation**: the approximation is named. **Computed**: an exact numerical
evaluation of the linear model over a stated range. **From simulation**: the
nonlinear, mass-conserving model. **Argued**: a reason, not a proof. Scripts
are in `iterations/I007-limited-memory-chain/checks/`.

Scope. A derivation about **supplied predictors**: the consumers' rule refers
to a forecast (rule 7 is not met), so nothing here bears on
self-organisation. Sections 1 to 5 assume no heredity. Section 6 (memory
chosen against a cost) assumes heredity: designs follow return.

Wording (D015, KL01, KL07). One temperature. The fuel at position 1 is the
external feed and at position j > 1 the by-product of position j - 1; the
load is whatever consumers maintain with the fraction 1 - kappa of uptake
they do not release. Uptake summed over the chain is at most the external
feed times e_eff/(1 - gamma). Every "value" below is one reader's share of
that fixed supply, taken from co-consumers or from decay. No net gain is
claimed anywhere.

## 0. Setting and assumptions

Position j = 1, 2, ... counts well-mixed stocks down from the external feed.
Capital letters are levels, lower-case letters deviations from means, L the
one-step lag.

1. **A chain of well-mixed stocks in discrete steps.**
   U^j_{t+1} = r0 (U^j_t - H^j_t) + F^j_{t+1}, with U the stock before
   harvest, H the uptake, r0 the retention.
2. **An exogenous external feed.** F^1_{t+1} = 1 + a (F^1_t - 1) + eps,
   a >= 0, eps independent with standard deviation sigma.
3. **Mass-action uptake.** H = U (1 - exp(-E)), total effort E >= 0, mean
   effort Ebar = -ln(1 - e). e is the mean fraction taken; c0 = r0 (1 - e);
   e_eff = e/(1 - c0); gamma = kappa e_eff is the mean flux passed per stage.
4. **By-product with a one-step conversion delay.**
   F^{j+1}_{t+1} = kappa H^j_t + noise of standard deviation nu times the
   mean flux.
5. **No return path.**
6. **Exploiters with a window of k symbols.** The consumers at a position
   hold the last k values of their own stock and commit effort one step
   ahead: E_t = max(0, Ebar + g p_t/Ubar), p_t = sum_{i=1..k} b_i u_{t-i}.
   g is their aggregate activity. To first order the residual is
   (1 - e)(u - g p) and the uptake deviation is h = e u + (1 - e) g p.
7. **Self-consistent weights.** b is the regression of the stock on its own
   last k values in the stationary chain in which the crowd uses b.
8. **Activity.** g = 1 (what a sole owner of the stock would choose, I003
   3d) and g = 1/theta (where competing mass-action consumers stop),
   theta = 1/Ebar - 1/(exp(Ebar) - 1).
9. **Readers.** Window: the last k' values of the own stock. Recursive: m
   numbers updated linearly from the own stock. Reach: the present value of
   the own stock and of the stock one position up, with or without memory of
   the latter.
10. **Value by matched removal.** A lone reader of negligible size
    modulates its effort in proportion to its forecast q. Its valued part is
    the mean of (modulation x stock x catch factor phi(E) = (1 - exp(-E))/E)
    minus the same with the forecast shifted by half the run. To first order
    it is phi(Ebar) [Cov(q, u) - theta g Cov(q, p)], with p the crowd's
    forecast at the reader's own position.
11. **Relative valuation and a cost c per symbol per step** (heredity
    assumed). Net return of a lone design with memory k' in a crowd holding
    k: v(k'|k) - c k', v = [Cov(q,u) - theta g Cov(q,p)]^2/(Var(q) Ubar^2).
12. **Chosen memory**: a k such that, with the crowd holding k, no lone
    design does better. Positions solved in order from the feed.
13. **The same e, r0, kappa at every position.**
14. **Commitment one step ahead.**
15. **Exploiters with recursive memory** (added after the pre-registration,
    section 4): the consumers' forecast is p_t = [Nm(L)/D(L)] u_{t-1}, a
    filter with m numbers of state, the best such filter for the closed loop
    they create.

Three quantities are kept apart: **available** (what the chain's whole state
holds about the next stock), **held** (by a reader of a stated class),
**valued** (assumption 10).

Controls. **C0**: the passive chain (g = 0; the KL08 baseline). **C1**:
consumers with the same mean uptake and the same regression slope of uptake
on the stock met as the exploiters, who respond to the stock they meet and
hold no memory; **C1x** is its extreme, everything above a fixed residual.
**C2**: exploiters with full information at the same activity. **C3**:
consumers who forecast nothing but respond with a delay: effort set by the
stock of one step earlier with a hand-set coefficient, or proportional to a
pool that integrates their own uptake.

## 1. The stage, and three things that follow from it

**1a. Stage transfer (derived under the linearisation of assumption 6).**
With B(L) = b_1 + b_2 L + ... + b_k L^(k-1),

    u = f / D(L),         D(L) = 1 - c0 L + c0 g L^2 B(L)      (degree k + 1),
    h = M(L) u,           M(L) = e + (1 - e) g L B(L)          (degree k),
    f' = kappa L h + noise.                                               (1.1)

The exploiters enter only through the kernel K(L) = g L B(L).

**1b. A window of k writes the lag k + 1 (proved under 1, 6, 14).** From
(1.1), u_{t+1} = c0 u_t - c0 g (b_1 u_{t-1} + ... + b_k u_{t-k}) + f_{t+1}.
The next stock depends on the stock k + 1 steps before it, with coefficient
-c0 g b_k. The window holds k values and the correction is applied one step
after the last of them was seen (assumption 14), so the exploiters' own
correction reaches one lag beyond their own record. With a white feed the
exploiters' stock is an autoregression of order exactly k + 1 and its
partial autocorrelation at lag k + 1 is -c0 g b_k. This is the rule the
archive's relay assigned by hand (X11, K22: record length k writes lag
k + 1) and the form of the minority game's result (KL13: memory m leaves
structure at m + 1). Here it is a consequence of a window plus a one-step
commitment delay. It is a statement about where structure sits, not about
its value.

**1c. Exact order below (proved by counting degrees, nu = 0, a > 0).** A
reader at position J whose own position is constant-fraction, below J - 1
positions of k-symbol exploiters, meets a stock with autoregressive order
(k + 1)(J - 1) + 2 and moving-average order k (J - 1). The exact own-record
forecast needs (k + 1)(J - 1) + 2 recursively kept numbers, against J + 1 in
the passive chain. (The count agrees with the I005 reviewer's numerical
ranks 4 and 8 for k = 1 at J = 2 and 4, and 5 for k = 2 at J = 2.) This is a
count of hidden state. What part of it carries value is section 2.

**1d. The forecast is not what matters downstream; the kernel is (proved).**
By (1.1) any consumers whose effort responds to the last k values of their
stock with coefficients g b_i give the same stage, whether or not the
coefficients are regression weights. For k = 1 an exploiter is physically a
consumer that responds to last step's stock with coefficient g times the
lag-one autocorrelation of the closed loop. Self-consistency (assumption 7)
selects the coefficients and nothing else. So "limited-memory forecasting"
can be distinguished from "delayed response with a k-lag kernel" only by the
values of the coefficients, never by the kind of pattern left.

**1e. Reach (proved; the model's own recursion, not a check).**
u^J_{t+1} = c0 u^J_t + kappa [e u^(J-1)_t + (1 - e) g sum_i b_i u^(J-1)_{t-i}]
+ noise. A reader who sees the stock one position up needs its present
value and the k earlier values the exploiters there used: the exploiters'
memory exactly, at every position, and nothing more helps.

**1f. Two recursive numbers are full information at position 1 (proved by
construction under 1, 2, 6 with the window replaced by a filter).** The
full-information forecast obeys p_{t+1} = c0 (u_t - g p_t) + a f_t and the
feed is f_t = u_t - c0 (u_{t-1} - g p_{t-1}), so

    p_{t+1} = (c0 + a) u_t - a c0 u_{t-1} - c0 g p_t + a c0 g p_{t-1}.    (1.2)

A consumer that keeps two numbers (for instance its last forecast and the
feed it infers) holds everything the whole chain's state holds about the
next stock. The filter is stable exactly when c0 g (1 + a) < 1. Its poles
are the roots of lambda^2 + c0 g lambda - a c0 g = 0. Two consequences.

- *A window is a poor container for this.* A window of the own stock
  approaches (1.2) only as |lambda_max|^k. At the reference set (a = 0.5,
  e = 0.3, r0 = 0.9, g = 1) lambda_max = -0.959: eight symbols are nowhere
  near enough. This is why raising the exploiters' window from 1 to 8 never
  brings them to full information in the range scanned, and why my
  pre-registered expectation E2 (a hump, with the demand falling back as k
  grows) failed.
- *Where c0 g (1 + a) >= 1 no stable reader of the own record recovers the
  feed, whatever its memory.* Exploiters confined to their own record are
  then limited by what they can see, not by how much they can remember.

## 2. Results at a glance

Filled in from the checks; see the report for the tables. Section numbers
below match the brief's questions.

(The remaining sections are written in `report.md` with the numbers; the
statements and their status are listed in the report's "Result".)
