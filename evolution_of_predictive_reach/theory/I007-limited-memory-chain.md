# Exploiters with limited memory in a chain of by-products: what they write, and who needs what to read it

Bears on: Q3.2 (can exploitation make prediction more valuable for a later
system), Q3.1 (what could supply a sequence of opportunities), Q3.3. Written
for iteration I007 on 2026-12-18, after its pre-registration (commit
9fa2e2d). It tests candidate principle P25, which came from one reviewer's
computation in the review of I005. **Revised after the independent review
of I007** (`iterations/I007-limited-memory-chain/review.md`); results
marked "reviewer's" are from its `review/` scripts and were not computed
by me, except where `check_08` is named. No principle IDs are assigned here.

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
    filter with m numbers of state whose coefficients are fitted to the
    closed loop they create at their own position. This is memory tuned
    to the loop. Nothing in this note uses a memory with time constants of
    its own, and recursive writers are examined at g = 1 only.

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
commitment delay. It is two lines of substitution from assumptions
6 and 14, which supply the window and the delay: the archive's rule is
reproduced from a supplied window and a supplied one-step delay, not
derived from anything more primitive. It needs a non-zero last weight; the
coefficient is first order in fluctuations. It is a statement about where
structure sits, not about its value. With an autoregressive feed the order is k + 2. `check_07` tests the code and could not have failed (the stock is built
as that autoregression): the partial autocorrelation at lag k + 1 equals -c0 g b_k to
1e-15 for k = 1, 2, 3, 4, 6 and vanishes beyond the stated order.

**1c. Exact order below (proved by counting degrees, nu = 0, a > 0).** A
reader at position J whose own position is constant-fraction, below J - 1
positions of k-symbol exploiters, meets a stock with autoregressive order
(k + 1)(J - 1) + 2 and moving-average order k (J - 1). The exact own-record
forecast needs (k + 1)(J - 1) + 2 recursively kept numbers, against J + 1 in
the passive chain. (`check_07`: the numerical rank equals the count in the six cases tried,
k = 1, 2, 3 at J = 2, 3.) This is a
count of hidden state. What part of it carries value is section 2.

**1d. The forecast is not what matters downstream; the kernel is (proved).**
By (1.1) any consumers whose effort responds to the last k values of their
stock with coefficients g b_i give the same stage, whether or not the
coefficients are regression weights. For k = 1 an exploiter is physically a
consumer that responds to last step's stock with coefficient g times the
lag-one autocorrelation of the closed loop. Self-consistency (assumption 7)
selects the coefficients and nothing else. For one lag this is an identity of the rule, not a
finding. For longer responses the values of the coefficients decide
everything (section 3): hand-set kernels of the same length as a
forecaster's window do not leave what the forecaster leaves.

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
next stock. The filter is stable exactly when c0 g (1 + a) < 1. The statement
needs a feed with one mode (n modes need n + 1 numbers; reviewer's: a
four-mode feed costs two fitted numbers 0.1 per cent), exact reading
(untested by anyone) and an activity for which the condition holds: at
g = 1/theta it fails at the reference set (the product is 2.0) and in
most sets. Its poles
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

## 2. What a reader below needs (questions 2 and 3)

Setting for the linear statements: the reader's own position is
constant-fraction and every position above it holds k-symbol exploiters
(assumptions 1 to 7, 9, 13, 14). n95 is the least window that captures 95
per cent of the forecast variance the reader's whole own record offers.

**2a. The need tracks the writers' window (computed; `check_02`; 36
parameter sets, k = 0..8, g = 1 and 1/theta, nu = 0 and 0.02).** Four or
more positions down, n95 is about k + 1 to k + 2: with noise at position 8
its median over the 36 sets is 1, 3, 4, 5, 6, 7, 8, 8, 9 for k = 0..8.
Without noise n95 > k for every k = 1..8 in 32 of 36 sets at position 8 and
in 0 of 36 at position 2. The share jumps just beyond the writers' own
window: at the reference set, position 6, a reader holding k symbols gets
0.54 to 0.77 of the forecastable variance and one holding k + 2 gets 0.93
to 0.96 (k = 2..8). The part beyond k has median 0.41, 0.34, 0.24, 0.26,
0.18, 0.21, 0.15, 0.16 for k = 1..8: declining slowly, not geometrically.
Next to the feed the effect is small (position 2: 0.11, 0.04, 0.02, 0.01).

**2b. Argued, not derived:** why k + 2 several positions down and not the
k + 1 of 1b. Each stage contributes the factor D(L) of degree k + 1 to the
autoregressive side and M(L) of degree k to the moving-average side; the
reader's own stage adds one more lag. I have no closed form for the valued
part.

**2e. Three conditions (added after review; `check_08`, agreeing with the
reviewer's `R8`, `R4`, `R4b`).** Median least window at position 8 over
six base sets, k = 1, 2, 4, 8: activity 0.25: 1, 1, 1, 1; 0.5: 2, 2.5, 2,
2; 0.75: 3, 4, 6, 9; 1: 3, 4, 8, 10; 1.5: 2.5, 5, 8.5, 17. By-product
through a pool releasing a fraction d per step (k = 1, 2, 4): d = 1: 3, 4,
8; 0.7: 3, 3, 5.5; 0.5: 1.5, 1, 1.5; 0.3: 1, 1, 1. Reviewer's: noise in the
writers' read-out, common to the crowd, leaves the need unchanged at 0.1
and gives 2, 3, 3 at 0.3. So 2a needs a sharp one-step conversion,
activity of about 0.75 or more and read-out noise of about a tenth or
less. The model fixes a sharp one-step delay twice by hand: in the
writers' commitment (assumption 14), which gives the lag k + 1, and in the
conversion (assumption 4), which the survival of the pattern down the
chain needs.

**2c. Recursive readers (computed; `check_04`; numerical optima, so lower
bounds on the share).** Three recursively kept numbers capture at least 95
per cent in every case with k = 1 (72 of 72) and in 71 of 72 with k = 2. So
for the reviewer's original cases the demand is for a different kind of
memory, as X20 warned. For k = 4 and 8 at position 8 they capture 95 per
cent in 11 and 28 per cent of sets (median share 0.93 and 0.90): there the
demand is not closed by a small fixed state.

**2d. From simulation (`sim_03`; mass-conserving, stocks and efforts
non-negative, six base sets, three amplitudes, value by matched removal
out of sample; the reader is inside the crowd at its own position).** The
least window giving 95 per cent of a twelve-symbol reader's value is 1 in
the passive chain at every position and, at positions 3 to 6, has median 3
to 4 (k = 1), 5 (k = 2), 7 to 8 (k = 3), 8 to 9 (k = 4) at sigma = 0.1;
at sigma = 0.3, 4 to 5, 4, 7 to 8, 5 to 8. A probe reader whose own
position is constant-fraction (`sim_06`, sigma = 0.1) needs 3, 3.5 to 4.5
and 5 to 6 at positions 4 to 8 for k = 1, 2, 4, against 1 in the passive
chain and 1.5 below full information.

## 3. Forecasting, slope or delay (question 4)

- **C1, C1x (computed, 36 sets; from simulation, 6 sets).** Consumers with
  the exploiters' mean uptake and regression slope who respond to the stock
  they meet leave n95 of 1 or 2 and a one-symbol share of 0.87 to 0.99.
  It is not the uptake slope.
- **C2 (computed; from simulation).** Full-information exploiters leave
  n95 = 1 at the median (up to 7 in a few sets with e = 0.7 or large r0).
- **C3 (an identity for k = 1, theory 1d; computed; from simulation).**
  Lagged responders with a hand-set coefficient of 0.5 to 1 leave n95 = 3
  at the median, as one-symbol exploiters do; with 0.25 they leave 1 or 2
  and a one-symbol share inside the passive range. A numerical-response
  pool leaves 1 or 2.
- **Longer hand-set responses (reviewer's `R3`, `R3b`).** Median least
  window at position 8 for response lengths 2, 4, 8: uniform moving
  average 2, 2, 2; pure delay with gain 0.5: 2, 2, 2; the forecaster's
  weights halved: 1, 1.5, 2; a sign-alternating kernel of total gain one:
  2.5, 8, 9; self-consistent forecasters: 4, 8, 10.

So a response lag gives one step with no forecast. The graded need was
found only for sign-alternating kernels of total gain near one, which
here only regression on a window at activity near one produces. It is not
the slope.

## 4. Writers with recursive memory (question 3, turned on the writers)

- **Proved (1f):** two recursive numbers are full information at position
  1 when c0 g (1 + a) < 1. Checked: the stage equals C2 to 1e-15 in the
  five sets of seven where the condition holds (`check_05` part A).
- **Not established by `check_05` part B.** By the script's own flag the
  iteration for the self-consistent filter converged at every stage in 2
  of 21 cases. A looser criterion applied afterwards (forecast within
  0.02 of the whole own record's) kept 13; it was chosen after the output
  and is withdrawn.
- **Reviewer's.** One fitted number, linear, converged in all six sets:
  need 1 to 3, not rising. Fixed time constants (only read-out weights
  fitted): 2 to 4 and levelling off when spaced by a factor 2; creeping to
  5 to 7 over six filters when spaced by 1.41. At g = 1/theta one fitted
  number leaves a need rising to 5 or 6 in four sets of four (pole on the
  bound of the search in three: an indication only).
- **From simulation (`sim_06`; six sets, sigma = 0.1; filters fitted by
  least squares in the running chain; probe reader).** Below exploiters
  who keep one number, or a two-pole filter, the least window for 95 per
  cent has median 2 at positions 4 to 8 (range 1 to 3), against 1.5 below
  full information, 3 below one-symbol windows, 4.5 below two-symbol and 5
  to 6 below four-symbol windows. It is within one symbol of the
  full-information control in five of six sets and does not rise from one
  number to two.

## 5. What bounds it (question 5)

- **Computed.** Relative variance grows per stage below window exploiters:
  about 2.2 (k = 1), 2.2 falling to 1.4 down the chain (k = 2), about 1.7
  (k = 3) at the reference set, against 1.52 = 1/e_eff^2 for fixed-residual
  and full-information consumers and a fall in the passive chain.
- **From simulation.** The growth slows where effort begins to be held at
  zero and had not stopped by position 10: per stage between positions 9
  and 10 it is 1.1 to 1.6 at sigma = 0.1 and 1.1 to 1.3 at sigma = 0.3,
  with the stock's coefficient of variation between 0.5 and 1.7 and effort
  at zero on 7 to 44 per cent of steps (medians by k, valid chains). Mass conservation
  bounds the stock; nothing diverges.
- **The reference mean (derived under the linearisation).** Exploiters
  measure the stock against a reference mean. The map from the reference
  mean to the realised mean has slope s/(1 + s), s = c0 g sum(b)/(1 - c0).
  For windows whose weights sum to a negative number (even k, deep in the
  chain) the slope is below -1 once s < -1/2, so adjusting the reference
  by plain or half-damped averaging diverges although the self-consistent
  state exists; at s = -1 the linear loop has a pole at 1 and the state
  itself is lost. In simulation half-damped adjustment ended with effort at
  zero throughout in 13 of 150 chains, all but one with even k; with
  damping of 0.15 in 16 of 342, and in 105 of 342 the last round was still
  moving the weights or the mean by more than 5 per cent somewhere.

## 6. Memory chosen against a cost (questions 1 and 6; heredity assumed)

**Computed (`check_01`, `check_08`; assumptions 11, 12; window designs;
positions 1..6; corrected after review).**

- A sole owner's chosen window rises down the chain: at the reference set
  and a cost of 1e-4 per symbol it is 2, 3, 6, 7, 11, 12 at positions 1 to
  6 with the cap at 12 and, reviewer's, the same with the cap at 16. It is
  an interior optimum set by the cost, not a run to the cap. Passive chain:
  2, 2, 1, 1, 1, 1; fixed-residual chain: 1 throughout.
- Among lone designs no window is a best response to itself, but near the
  feed that is a cycle and not an escalation: at position 1 and cost 1e-4
  the best responses to crowds holding 0, 1, 2, 3, 4, ... are 2, 2, 3, 1,
  1, ... (`check_08`; reviewer's `R5b`), so long windows are invaded by
  short ones. Reviewer's: cycles at positions 2 and 3 as well; from
  position 4 every window up to 16 is invaded by a longer one. The first
  version's reason (no window reaches what two recursive numbers hold)
  does not explain a cycle and is withdrawn for positions 1 to 3.
- The direction depends on the valuation (X23; reviewer's `R5`): under
  absolute valuation the sole owner's sequence falls down the chain (10,
  6, 6, 3, 3, 0). With each symbol costed as a fraction of the stock's own
  variance the rise remains (2, 3, 4, 5, 6, 6), so it is shape and not
  only size. Under relative valuation what matters is cost over sigma
  squared: at sigma = 0.03 the choice is 1 at every position.
- At g = 1/theta shared information is worth nothing, so no window held by
  all is an equilibrium at positive cost (P22; Grossman and Stiglitz).

## 7. Where the derivation stops

1. No closed form for the valued part several positions down (2b). The
   explanation standard is met for the lag at the writers' own position
   and not for the need below.
2. The graded need rests on a sharp one-step conversion, high activity and
   exact reading (2e). With mixing on the scale of two steps nothing is
   left for any window.
3. Recursive writers: proved at position 1 for one feed mode at
   sole-owner activity; below it simulated for memory fitted to the loop.
   Not shown for memories with fixed time constants or at competitive
   activity; the reviewer's results there point the other way.
4. The nonlinear chain beyond the point where the reference-mean
   adjustment fails.
5. No return path, no space. In the review's words, which I accept: one
   robust step and no demonstrated sequence.
