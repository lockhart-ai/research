# The commitment lead: reacting, committing, building

Bears on: Q1.2 (when a forecast, as distinct from tracking, is necessary),
Q1.1 (the access curve with the lead as a parameter), Q3.3 (whether a loop
closes through scale and lead; what keeps information private) and Q5 (a
greatest viable lead). Written for iteration I006 on 2026-12-18, after its
pre-registration (commit 3ee5e64). No principle IDs; those are assigned at
assessment.

Each statement carries one of six words. **Proved**: follows from the
numbered assumptions by the argument given. **Derived under an
approximation**: the approximation is named. **Computed**: an exact numerical
evaluation of the stated model. **From simulation**: a nonlinear,
mass-conserving run. **Argued**: a reason, not a proof. **Conjectured**:
neither. Each result names its script in
`iterations/I006-commitment-lead/checks/`.

**What kind of result this is (rule 7).** Results 1, 2, 4c, 4d and 5 concern
**supplied predictors**: consumers whose rule refers to a forecast. They
cannot be cited as evidence that prediction arises or is selected. Result 3
and the reference consumer of Results 1 and 6 use no forecast: a consumer
that builds capacity out of what it takes up. Results 1 to 3, 4a, 4b and 5
assume no heredity. Where designs that differ in durability are compared
(3d, 4e, 5d) heredity is assumed and said.

**Wording (D015, KL01, KL07).** One temperature. The fuel is the external
feed. The load is whatever a consumer maintains with the part of its uptake
that it does not spend on building. Free energy is not computed; uptake of
substrate stands in for it. Total uptake never exceeds the feed (I003 Result
6; here uptake is U (1 - exp(-E)) <= U by construction), so every "return"
below is a share of a supply fixed from outside, supply taken before it
decayed, or persistence. No net gain is claimed.

## 0. Setting and assumptions

Notation follows `theory/I003-ceiling-with-feedback.md`. Lower-case symbols
are deviations from means. Time is discrete unless a rate is written.

1. **A stock.** U_{t+1} = r0 (U_t - H_t) + F_{t+1}, with H the total uptake,
   r0 the carry-over and F the feed. Results on the lead are derived with no
   carry-over (r0 = 0, the supply is the feed) and checked with carry-over
   where said.
2. **A stationary exogenous supply** u_t with autocovariance C(s) and
   moving-average weights psi_k (u_t = sum_k psi_k eps_{t-k}, innovations of
   variance sigma^2). Three families: (a) one timescale, C(s) proportional to
   a^s; (b) a sum of independent first-order components with variance shares
   w_i and one-step correlations a_i (timescales tau_i = -1/ln a_i); (c) long
   memory, fractionally integrated noise with parameter 0 < d < 1/2, C(s)
   falling as s^(2d-1). Gaussian, so conditional means are linear, except in
   2f and Result 4c, 4d, where the supply has two states.
3. **Mass-action uptake over a window** (I003 assumption 6). A consumer alone
   on its stock with capacity K takes H = U (1 - exp(-phi K)). A consumer of
   negligible size among others with total effort E takes (its effort) x
   U phi(E), phi(E) = (1 - exp(-E))/E. theta(E) = 1/E - 1/(exp(E) - 1) is
   I003's crowding coefficient.
4. **A commitment kernel.** What a consumer commits at time t is in use at
   t + s with weight w(s) >= 0, sum_s w(s) = 1. A pure lead L is w(L) = 1.
   The supply that a commitment meets is j_t = sum_s w(s) u_{t+s}.
5. **Readers**, each defined by what it holds when it commits: (F) the full
   state of the supply, every component separately; (R_k) the last k values
   of the supply's own record; (R_inf) the whole own record; **reactive**, a
   commitment proportional to the present value and nothing else.
6. **Value by matched removal, with a convex cost on the commitment** (I003
   Result 4 and assumption 7). The valued part of a consumer's uptake is the
   uptake coefficient times the covariance of its capacity with the stock it
   meets. With cost (k_c/2) x (modulation of the commitment)^2 the most a
   reader secures is (phi^2 / 2 k_c) Var(E[j_t | what it holds]).
7. **A lone forecaster** among constant-effort consumers (its information is
   private in the sense of P22), and **small fluctuations** for every
   first-order formula (I003 assumption 14).
8. **A crowd** with total effort Ebar + g uhat_t, uhat_t the forecast of the
   stock's relative deviation at t made at t - L (I003 assumptions 3, 15).
9. **Building account B1a: self-financed, alone on a stock without
   carry-over.** dK/dt = eta U (1 - exp(-phi K)) - lambda K. Capacity is built
   from uptake at yield eta and lost at rate lambda (decay and upkeep
   together). No forecast. Return number R0 = eta phi Ubar / lambda (K09's R).
10. **Building account B1b: self-financed, on a stock the builder depletes.**
    dU/dt = F - mu U - phi K U, dK/dt = eta phi K U - lambda K. R0 = eta phi
    (F/mu) / lambda.
11. **Building account B2: a build time independent of the amount.** What is
    allocated at t becomes capacity at t + D.
12. **Building account B3: capacity in units of size S**, each finished when
    eta times the cumulated uptake reaches S.
13. **Building account B4: a store.** Material taken up can be held without
    loss and built at will; what is built at t is capacity from t + D + 1 and
    then decays at rate lambda per step. A forecaster builds only when a unit
    is expected to repay itself. Supplied predictor.
14. **A two-state supply**, U = Ubar (1 +- eps), keeping its state with
    probability p per step (one-step correlation a = 2p - 1).
15. **Designs that differ in lambda** (durability) and follow return.
    Heredity assumed.
16. **M01's pulses as B1 builders** (Result 6): a capacity that follows the
    local feed as a first-order lag with unit gain. An analogy, not derived
    from M01's equations.
17. **Effects in M01 proportional to the tracked covariance** (Result 6): the
    change in pulse number caused by an intervention is taken proportional to
    the change it makes in the covariance of capacity with feed. An
    assumption used only to convert to M01's units.

Three quantities are kept apart throughout, as fractions of Var(u) where the
supply is Gaussian. **Available at the lead**: P_F[w] for the full state,
P_inf[w] for the whole own record, and the information A = -(1/2) ln(1 - P).
**Held**: P_k[w] for a window of k symbols, rho[w]^2 for the reactive
consumer. **Valued**: the same variances times the coefficient of assumption
6, or the share measured by matched removal.

## 1. Result 1: reacting against committing (question 1)

**1a. The general form (proved under 2, 4, 5, 6).** With E[u_{t+s} | past up
to t] = sum_{k>=0} psi_{k+s} eps_{t-k},

    whole record:   P_inf[w] = sigma^2 sum_{k>=0} (sum_s w(s) psi_{k+s})^2 / C(0),      (1.1a)
    reactive:       rho[w]^2 = (sum_s w(s) C(s))^2 / C(0)^2.                            (1.1b)

The loss of the reactive consumer against any reader that also holds the
present value is P - rho^2 >= 0, because rho^2 Var(u) is the variance of the
projection of j on u_t alone. It is zero in two cases: (i) the lead is zero;
(ii) E[j | what the better reader holds] is proportional to u_t. Case (ii)
holds at every lead when the supply is first-order Markov in what the
consumer sees: this is K01 and K02 with a lead, and it is the sense in which
**tracking suffices**.

**1b. Separated timescales at a pure lead (proved under 2b, 4, 5).**

    P_F(L) = sum_i w_i a_i^(2L),   rho(L)^2 = (sum_i w_i a_i^L)^2,
    loss = P_F - rho^2 = the variance of a_i^L over the shares w_i.                      (1.2)

For a lead short against every timescale, a_i^L is about 1 - L/tau_i and

    loss ~ L^2 Var_w(1/tau_i)                                                            (1.2')

(derived to second order in L/tau). The loss is greatest where the lead lies
between the timescales: with a fast and a slow component it tends to
w_f w_s a_s^(2L), the fast part being gone and the slow part intact.

**1c. A consumer with its own response time (proved under 2a).** Let capacity
be a first-order lag of the present supply, e_t = b e_{t-1} + (1 - b)
u_{t-1}, response time tau_r = -1/ln b, facing a one-timescale supply with
tau_c = -1/ln a. Then

    Corr(e_t, u_t)^2 = a^2 (1 - b^2) / (1 - a^2 b^2)   ->   tau_c / (tau_c + tau_r)     (1.3)

in continuous time. This lag is the commitment kernel w(s) = (1 - b) b^(s-1).
With the cost on the commitment (assumption 6) the valued fraction is
(sum_s w(s) a^s)^2 = ((1 - b) a / (1 - a b))^2 for the reactive consumer and
for the full-state reader alike (1.4): for a one-timescale supply no
forecast recovers anything of what the lag loses. What is lost against an
instantaneous responder, 1 - tau_c/(tau_c + tau_r), is lost to the lead and
not to a lack of information.

**Answer to question 1.** A consumer that responds to the present supply
loses, against one that commits with the full state, the variance of
a_i^L over the supply's components (1.2), or in general (1.1a) minus (1.1b).
The loss is zero at zero lead and for a supply with one timescale at every
lead, and is small, of order L^2 Var(1/tau), while the lead is short against
the fastest timescale that carries appreciable variance. The response time
enters twice and the two must not be confused: it sets how much of the
supply's variance is out of reach of anyone (1.3), and it sets the lead at
which a forecaster would have to commit (1.2). Only the second is a loss
that information can recover.

Check: `check_Q1_react_vs_commit.py`. Part A (could have failed: a second
symbol adding to a one-timescale supply in simulation): none in nine cases,
differences below 0.0001 against standard errors of 0.0006 to 0.006. Part B:
eighteen cases of (1.2), simulated fractions within 4 standard errors; loss
up to 0.18 of the supply's variance (shares 0.5 and 0.5, a = 0.3 and 0.97,
L = 5). Part C: (1.3) and (1.4) in five cases, for example 0.9765 against
0.9767 simulated at tau_c = 500, tau_r = 11. Part D, **from simulation**
(mass-action uptake, supply fluctuation 25 per cent, modulation clipped at
zero): the ratio of the valued parts, reactive to full state, by matched
removal is 0.884, 0.769, 0.708, 0.708 (each +- 0.04) at L = 1, 2, 5, 10
against rho/sqrt(P_F) = 0.884, 0.771, 0.709, 0.707. The absolute valued
parts are 0.83 to 0.84 of the first-order formula, which is the effect of
clipping (the covariance of max(1 + z, 0) with z is 0.841 for a unit normal
z).

## 2. Result 2: the access curve with the lead as a parameter (question 2)

**2a. The curve (derived under 2, 6; Gaussian).** A reader holding q nats
about the supply its commitment will meet secures the fraction 1 - exp(-2q)
of Var(u) times the coefficient of assumption 6: I003's (4.4), unchanged.
The lead enters through the cap on the argument,

    q <= A(L) = -(1/2) ln(1 - P_inf(L)),   P_inf(L) = sum_{k>=L} psi_k^2 / sum_k psi_k^2,   (2.1)

which is K01's ceiling evaluated at the lead, and through how much memory it
takes to reach the cap.

**2b. Information and value become proportional at long lead (proved from
2a).** valued / (2 q Var(u)) = P / (-ln(1 - P)), which is 0.14 at P = 0.999,
0.72 at P = 0.5 and 0.995 at P = 0.01. I005 found many nats and little value
along a chain at one-step lead; that is the regime P near 1. At a lead long
enough that P is small, each nat held is worth 2 Var(u) and none is wasted.
The lead does not create value; it removes the part of the information that
had none.

**2c. One timescale (proved under 2a).** P_k(L) = a^(2L) for every k: one
symbol at every lead. Memory has no value at any lead. This is the control
for everything below.

**2d. Separated timescales (proved for the full state; computed for the own
record).** The share of the full-state value that one symbol captures,

    S1(L) = (sum_i w_i a_i^L)^2 / sum_i w_i a_i^(2L),                                    (2.2)

is non-increasing in L and tends to the variance share of the slowest
component. Proof: d ln S1/dL = 2 (<ln a>_1 - <ln a>_2), the mean of ln a_i
under weights w_i a_i^L minus its mean under weights w_i a_i^(2L); the
second set of weights is the first tilted further toward large a_i, so its
mean is at least as large. Against the whole own record the share also falls
with L (computed) but to a higher limit, because the record cannot separate
the components completely: 0.66 against 0.50 for equal shares with a = 0.3
and 0.97; 0.21 against 0.10 for three components with shares 0.6, 0.3, 0.1
and a = 0.2, 0.9, 0.995. The window needed for 95 per cent of the own
record's value rises with the lead and then stops: 4, 6, 16, 48, 78, 93, 93
symbols at L = 1, 2, 5, 10, 20, 100, 1000 in the three-component case. A
recursive reader needs a number of stored values fixed by the number of
components (linear systems theory, restated and not checked here; I005's
review shows that "nearly enough" must be said of value and not of error).

**2e. Long memory (derived from the weights psi_k ~ k^(d-1)/Gamma(d);
computed).** P_inf(L) falls as L^(2d-1) and rho(L)^2 as L^(4d-2), so

    S1(L) ~ L^(2d-1)  ->  0.                                                             (2.3)

The one-symbol share falls without limit, and the window needed for 90 per
cent of the own record's value grows in proportion to the lead: 5.1 L, 3.3 L
and 1.45 L at d = 0.2, 0.3, 0.4 (constant to 4 per cent between L = 10 and
80).

**2f. A hidden state with one decay rate (proved; exact, not Gaussian).** A
two-state signal seen through binary noise. For every window k the exact
valued variance at lead L is a^(2(L-1)) times its value at lead 1. Memory has
value at every lead (eight symbols secure 1.77 times what one does at noise
0.2, p = 0.95) and the lead does not change how much. So it is not hidden
state as such that makes the memory needed depend on the lead, but hidden
state with more than one decay rate.

**Answer to question 2.** With the lead as a parameter the access curve keeps
its form and its cap falls as (2.1). How memory scales with the lead depends
on the supply's correlation structure in three distinct ways. One timescale:
one symbol at every lead. Several separated timescales: the one-symbol share
falls from 1 toward the slow component's share, the memory needed rises with
the lead and saturates at what it takes to isolate the slow components.
Long memory: the share falls as a power of the lead and the window needed
grows in proportion to it, without limit. I005's one-symbol sufficiency is
the short-lead end of this: it breaks where L^2 Var_w(1/tau) is no longer
small. Applied to I005's own chain, (2.1) and rho^2 reproduce its shares at
a six-step lead (0.862, 0.654, 0.494, 0.514 at positions 1, 2, 4, 6) and its
review's 0.20 at twelve steps.

Check: `check_Q2_access_vs_lead.py`. Parts A and D are arithmetic of the
definitions and could fail only through a coding error. Part B could have
failed if S1 rose anywhere on the grid or missed its limit: it did not (three
supplies, twelve leads). Part C could have failed on the fitted exponent or
the proportionality of window to lead: slopes -0.598, -0.399, -0.200 against
-0.6, -0.4, -0.2. Part E, exact enumeration, could have failed on the
scaling with the lead or by the linear predictor beating the exact
conditional mean: neither in 48 cases; the exact valued variance exceeds the
best linear one by up to 6 per cent (function class, as I003 3b). Part F
could have failed against I005's figures and did not.

## 3. Result 3: where the lead comes from (question 3)

**3a. The lead is a residence time (proved; an identity).** In a stationary
state the mean age of capacity in use is 1/lambda, plus the maturation delay
D under assumption 11: standing capacity divided by the rate at which it is
replaced. A unit committed now serves at leads spread over that time. And
because in a stationary state the build rate equals the loss rate, eta H =
lambda K, the time a self-financed builder needs to rebuild a given fraction
of its capacity is that fraction of 1/lambda **whatever its size and
whatever its uptake kinetics**. Under self-financing the natural unit of the
lead is the turnover time of what is built, and it carries no scale.

**3b. The simplest account: more secured, shorter lead (derived by
linearisation under 9 and under 10; confirmed from simulation).**

    B1a:  capacity relaxes at rate lambda (1 - beta),  beta = d ln H / d ln K = E/(exp(E) - 1),
          E = phi K fixed by phi(E) = 1/R0,  so  tau_r = 1 / (lambda (1 - beta)),         (3.1)
          and 1 - beta = E theta(E) with I003's crowding coefficient.
    B1b:  x'' + (F/U*) x' + lambda phi K* x = 0;  with a fast stock the slow rate is
          lambda s,  s = 1 - 1/R0 the share of the supply secured,  tau_r = 1/(lambda s).  (3.2)

In both, the response time **falls** as the return number rises, from a
divergence at the threshold R0 = 1 (critical slowing) to 1/lambda when the
builder takes nearly all of its supply. At 1/lambda = 11.1: tau_r = 563,
119, 44.5, 18.7, 12.1, 11.1 at R0 = 1.02, 1.1, 1.3, 2, 4, 10 (B1a) and 233,
67, 33, 22, 15, 12 at R0 = 1.05 to 10 (B1b). A consumer that secures more,
and so builds more, responds faster. The sign is the opposite of the brief's
conjecture, and it is the same in two kinetic forms.

**3c. The variants.** B2 (assumption 11): the lead is D plus the response
time, and D does not depend on scale by construction. This is the control
with a lead that does not depend on scale. B3 (assumption 12): a builder of n
finished units completes the next in S / (eta U (1 - exp(-phi n S))). While
uptake is proportional to capacity this is 1/(eta phi U n), independent of
the unit's size; it becomes proportional to S only when uptake has saturated
at the supply (tabulated: build time over S is 20.5, 2.5, 1.0 at nS = 0.05,
0.5, 5). So **build time proportional to the amount built is the fixed-supply
case**: it holds exactly where securing more has stopped being possible
(K14's control).

**3d. Across designs (computed under 9, 15; heredity assumed).** With
eta phi Ubar fixed and lambda varied, scale and lead rise together: E* =
1.6, 3.9, 8.0, 18, 36 and tau_r = 9.4, 12.1, 22, 50, 100 at 1/lambda = 5.6,
11, 22, 50, 100. A more durable design is larger and commits further ahead.
The relation, at saturation, is K* = eta H / lambda = eta H x (lead): scale
is secured flow times yield times lead. But lambda is a parameter of the
account. Nothing in the account moves it.

**3e. What kind of limit durability is (proved for a sinusoid; argued in
general).** If capacity can only be added (build rate >= 0), a relative
modulation of depth m at angular frequency omega needs m sqrt(lambda^2 +
omega^2) <= lambda. Durability limits the depth of modulation, not its
timing: within that depth a forecaster can advance the phase by building
ahead, at the price of swings in its build rate larger by sqrt(1 +
(omega/lambda)^2). A cost on those swings (assumption 6) is what turns the
turnover time into a lead.

**Answer to question 3.** The lead comes out of an account of building as
the turnover time of what is built (3a). Whether a consumer that secures
more commits further ahead **depends entirely on which assumption is
varied, and in the simplest account the answer is no, with the opposite
sign**: at fixed loss rate, securing more shortens the response (3b). A
scale-independent build time gives no relation (B2). The lead grows with
scale in two cases only: where the build rate has stopped scaling with the
builder, which is the fixed-supply case (3c), and across designs of
different durability, where the parameter that moves is set by hand (3d).

Check: `check_Q3_building.py`. Part B could have failed, and would have
supported the brief's conjecture, if any measured relaxation time (step of
0.01, 1, 50 or -33 per cent; either model) rose with the return number: none
did. Part A as first written failed in four rows near the threshold, because
a 1 per cent step is not small where the steady state moves 50 times as
much, and was amended (first output kept): with a 0.01 per cent step, (3.1)
and the slow root of (3.2) hold within 0.3 per cent. Part C, **from simulation**: the squared
correlation of capacity with a fluctuating supply is within 0.007 of
tau_c/(tau_c + tau_r) at a supply fluctuation of 5 per cent in five cases;
at 30 per cent it is lower near the threshold (0.540 against 0.692 at R0 =
1.3) and unchanged far from it.

## 4. Result 4: whether the lead closes a loop, and what stops it (question 4)

**4a. Total valued information does not rise with the lead (proved).** A
reader that keeps everything it had holds at t - L - 1 a subset of what it
holds at t - L, so P_inf(L) is non-increasing: K01 at a lead. For a reader of
a fixed finite window this is not guaranteed, and the control shows it: for
a supply with a period of 12 steps the one-symbol value rises in 30 of 60
steps of the lead (0.002 at L = 3, 0.649 at L = 6), while the whole record's
value never rises.

**4b. What does rise with the lead: the part that needs memory, over a
bounded range (proved for two components seen; computed for the own
record).**

    M(L) = P(L) - rho(L)^2 = w_f w_s (a_f^L - a_s^L)^2  is zero at L = 0, greatest at
    L* = ln(ln a_s / ln a_f) / ln(a_f / a_s)  =  tau_f ln(tau_s/tau_f) / (1 - tau_f/tau_s),   (4.1)

and falls as a_s^(2L) beyond. From the own record: peak at L = 3, 6, 4 with
M = 0.099, 0.074, 0.007 of the supply's variance in the three cases
computed. The lead at which memory is worth most is set by the supply's
timescales and nothing else.

**4c. A forecast lowers the threshold of persistence, in a window of return
numbers (derived for expected repayment under 13, 14; almost-sure growth
from simulation).** A unit built when the supply is high repays, in
expectation, R0 (1 + eps rhobar) times its cost, with

    rhobar = sum_s w(s) a^s = lambda a^(D+1) / (1 - (1 - lambda) a)                       (4.2)

the supply's correlation averaged over the commitment kernel. So a builder
that builds only when a unit is expected to repay persists down to

    R0c = 1 / (1 + eps rhobar)                                                            (4.3)

in place of K09's threshold of one, and above R0 = 1/(1 - eps rhobar) a unit
repays in either state, the best rule is to build always, and the forecast
changes nothing. The forecast bears on persistence only for marginal
consumers, in a window of relative width 2 eps rhobar that closes as the
lead grows. Simulated almost-sure thresholds lie between (4.3) and one, 0.2
to 2.8 per cent above (4.3) in six cases (for example 0.848 against 0.838);
with a white supply the threshold is 1.007 (no lowering, the control); the
consumer that always builds has its threshold at 1.002 to 1.035.

**4d. The greatest viable lead (derived under 13, 14; the exact form for a
pure lead from simulation and proof).** For a consumer with R0 < 1 and a
pure lead L (lifetime one step), expected repayment is positive while
eps a^L > 1/R0 - 1:

    L_max = tau_c ln( eps R0 / (1 - R0) )      (upper bound),                             (4.4)

with tau_c = -1/ln a the supply's correlation time. A consumer that commits
its whole store each time grows at the almost-sure rate, which is lower, and
the exact condition is

    a^L > [ -2 ln R0 - ln(1 - eps^2) ] / ln( (1 + eps)/(1 - eps) )  ~  (1 - R0)/eps + eps/2   (4.5)

(proved: each cycle multiplies the store by R0 (1 +- eps) with the high sign
having probability (1 + a^L)/2). For a general supply the same argument
gives the form (argued, not checked beyond the two-state case)

    the correlation of the best forecast with the supply at the lead, sqrt(P(L_max)),
    equals the deficit (1/R0 - 1) divided by z eps,                                       (4.6)

z being the number of standard deviations of forecast that count as
occurring often enough. With P = exp(-2L/tau_c) this is (4.4) up to z; with
long memory, sqrt(P) ~ (L/L0)^(d - 1/2), it gives L_max ~ L0 (z eps R0 /
(1 - R0))^(2/(1-2d)), a power in place of a logarithm. A greatest viable
lead exists whenever P(L) falls to zero. It does not exist from this cause
if the supply has a strictly periodic part. **Greatest viable scale**: by
3d, at most eta H Lmax per consumer, and H is at most the feed.

**4e. The loop (classification under the pre-registered rule).**

- *From information to more secured.* Yes, for marginal consumers (4c). It
  is a share of a fixed supply: at R0 = 0.9 the forecaster takes 0.077 of
  the supply where the consumer that always builds takes none; at R0 = 4 the
  same rule takes 0.766 against 0.973, because withholding when the supply
  is low forgoes uptake that would have repaid (**from simulation**, part F).
- *From more secured to a longer lead.* No in the simplest account: the
  sign is negative (3b). None under B2. Yes only through unit size at fixed
  supply or through durability, both set by hand (3c, 3d).
- *From a longer lead to more valued information.* No for the total (4a).
  Yes for the part that needs memory, up to L* of (4.1), then no.

Both outcomes that the pre-registration named as excluding a loop through
the lead occurred: (a) in the simplest account the lead does not increase
with what is secured, and each variant that makes it increase does so
through a parameter set by hand; (b) the valued variance is non-increasing
in the lead for every reader that keeps what it had. **The loop from
predictive information to more predictive information through scale and lead
is excluded as a mechanism of self-reinforcement in this setting.** What
remains is not a loop: a demand for memory that exists over a range of
leads fixed by the supply's timescales (4b); a threshold of persistence
that a forecast lowers for marginal consumers (4c); and a ceiling (4d). The
feedback the simplest account does contain runs the other way: a consumer
that secures more responds faster, comes to depend less on anything ahead,
and is left with tracking.

Check: `check_Q4_loop_ceiling.py`. Part A could have failed on a rise of the
whole record's value, and its control could have failed to show a rise for a
fixed window; neither. Part B is calculus checked numerically (to 0.001).
Part C is a Monte Carlo of the definition of rhobar (five cases within 1
standard error of about 0.001). Part D could have failed if the simulated
threshold fell outside the interval from (4.3) to one or more than 5 per
cent above (4.3), or if the white-supply control showed a lowering: no
failure. Part E **failed as first written**: the simulated greatest viable
lead was 5 and 10 where (4.4) gives 9.4 and 14.4. Two causes, both recorded
in the script and the first output kept: a timing error of one step in the
simulation, and the substantive one, that (4.4) is a condition on expected
repayment. With the exact condition (4.5) the simulation agrees (6, 1, 11, 0
against 6.7, 1.3, 11.7, 0.8), and (4.4) stands as an upper bound.

## 5. Result 5: with competitors (question 5)

**5a. What a crowd committed at a lead cannot remove (proved under 1, 8, for
any activity g and any information the crowd holds; known in control
theory).** Whatever the crowd commits at t - L is a function of innovations
up to t - L. So the residue's dependence on the last L innovations is that
of the undisturbed stock: its first L impulse weights are the open-loop
weights psi_k = sum_{j<=k} r'^j a^(k-j), r' = r0 exp(-Ebar). At complete
exploitation (g = 1) the residue is the crowd's lead-L forecast error, a
moving average of order L - 1:

    autocorrelation at lag h = sum_{k<L-h} psi_k psi_{k+h} / sum_{k<L} psi_k^2  for h < L, zero beyond.   (5.1)

Contrast P21 and X20. At a one-step lead the residue of complete
exploitation is white. At lead L it keeps everything at lags below L, and
**no reader at lead L can take that part whatever its memory**, because it
concerns innovations that had not occurred when the reader committed. The
one-step predictable fraction of the residue is (a^2 - a^(2L))/(1 - a^(2L))
with no carry-over: 0.67 at a = 0.9, L = 4 (0.55 nats), 0.77 at L = 8.

**5b. The value factor and the open-access factor are unchanged for those
who share the lead (derived under 3, 7, 8, first order; from simulation).**
For a consumer holding the crowd's lead-L forecast,

    valued part / (own modulation x phi(Ebar) x Var(uhat_L)) = 1 - theta g,                (5.2)

I003's (4.3) with the forecast variance at the lead. It is zero at g =
1/theta. I003's argument that a sole owner stops at g = 1 and competitors
at about twice that uses only the form g (1 - g/2) and applies to the
forecast at any lead (argued; not rechecked).

**5c. A shorter lead is private information (derived from I003's (4.3');
from simulation).** A consumer that commits at lead 1 on a stock whose crowd
commits at lead L secures

    own modulation x phi(Ebar) x [ Var(uhat_1) - theta g Cov(uhat_1, uhat_L) ],            (5.3)

and with no carry-over Cov(uhat_1, uhat_L) = Var(uhat_L). At open access
among the crowd (g = 1/theta) it keeps the fraction 1 - a^(2(L-1)) of its
undisturbed value: 0.469 at a = 0.9, L = 4. With carry-over it keeps more
(0.704 at r0 = 0.6), because the crowd's own activity shrinks the part of
the stock predictable at lead L. This answers, for one mechanism, I003's
open question of what keeps information private: **information that
arrives after the crowd has committed is private to whoever can commit
later**. It is privacy by timing and needs no space.

**5c'. A crowd that only tracks leaves a forecaster exactly the loss of
Result 1 (derived from I003's (4.3'); from simulation).** Let the crowd be
reactive at lead L on a supply with several timescales, no carry-over. As
fractions of (own modulation x phi(Ebar) x Var(u)):

    sharing the crowd's forecast:        rho(L)^2 (1 - theta g),                           (5.5)
    full-state reader at the same lead:  P_F(L) - theta g rho(L)^2,                        (5.6)
    full-state reader at lead 1:         P_F(1) - theta g rho(L)^2.                        (5.7)

At open access among the crowd the full-state reader at the same lead keeps
P_F(L) - rho(L)^2, the variance of a_i^L over the components (1.2). So the
quantity that measures what reacting loses against committing is also what
a crowd of reactive consumers leaves, with its value intact, for a consumer
that forecasts. This is the limited-information case that I005's review
found to matter, here for one stock without carry-over.

**5d. The grading it gives is by lead, and runs one way (argued; heredity
assumed where designs are compared).** A consumer with a shorter lead holds
everything a longer-lead consumer can use and more, so in information the
short lead dominates. By 3d a short lead goes with a high loss rate, so with
a low return number. A long-lead design can persist beside a short-lead one
only on its lower loss rate, taking the slow part of the supply; the
short-lead design takes what the lead protects. Whether the two coexist is
not derived here. The ecological literature on consumers that differ in
response speed on a fluctuating resource is where this belongs; it was not
searched.

**Answer to question 5.** A lead does not change P22 or the factor of two
for consumers who share it. It changes what exploitation leaves (5a) and
who can still use what is left (5c): the structure at lags shorter than the
crowd's lead survives any amount of exploitation by the crowd and keeps its
value for a consumer with a shorter lead.

Check: `check_Q5_competitors.py`, **from simulation** throughout (nonlinear
mass-action uptake, mass conserved, crowd effort clipped at zero). Part A
could have failed by a white residue or by structure at lags of L or more:
in five cases, including two with carry-over, every autocorrelation from lag
1 to L + 2 is within 0.004 of (5.1). Parts B and C at a supply fluctuation
of 2 per cent: (5.2) gives 0.541 and 0; measured 0.540 +- 0.005 and 0.004 +-
0.003; (5.3) gives 0.756 and 0.467; measured 0.753 +- 0.004 and 0.467 +-
0.002. Controls: at L = 1 the lead-1 consumer loses everything at g =
1/theta (-0.000 +- 0.001); with a white feed every valued part is zero. As
first written the estimate had a standard error of 0.3 to 0.5 and the check
could not have failed; it was amended with a zero-mean control variate
(first output kept). At a fluctuation of 25 per cent the crowd's effort is
at zero on 8 per cent of steps and the linear formulas fail in the direction
I003's review found: at g = 1/theta the same-lead consumer keeps 0.110 and
the lead-1 consumer 0.520 against 0 and 0.468 (reported, not tested; X19).
Fixed supply, without carry-over: uptake over feed is 0.3934 to 0.3936 at
every g at 2 per cent fluctuation; the part due to forecasts is at most
0.0004 there and 0.033 at 25 per cent. Part D (added after the report's
first draft; a reactive crowd on a two-timescale feed) could have failed if
a full-state reader at the same lead were left with nothing at g = 1/theta:
it keeps 0.1800 +- 0.0017 and 0.1828 +- 0.0017 at L = 2 and 5 against 0.1810
and 0.1833 from (5.6); all eighteen figures at 2 per cent fluctuation are
within 0.002 of (5.5) to (5.7), and at 25 per cent the largest departure is
0.014.

## 6. Result 6: M01 (question 6)

The mapping (assumption 16). A pulse builds autocatalyst from the substrate
it takes up and loses it at rate kappa = 0.09: account B1 with 1/lambda = 11.
(3.1) and (3.2) then give a response time of 11 only for a builder that
takes nearly all of its supply, and longer otherwise; the measured amplitude
response of about 11 is consistent with pulses that deplete their
surroundings, which they do. Pulse number is a second capacity with a
response time of several hundred (I002: a shortfall starts to close at 100
and is half closed at 326; an excess is half gone at 46). No rule of M01
lets a pulse commit ahead: it is a reactive builder.

For a capacity that follows the local feed as a first-order lag of response
time tau, with a preview Delta (it responds to the feed that will arrive
Delta later), the covariance with the feed as a fraction of the feed's
variance is

    C_f(tau, T, Delta) = integral_0^inf (1/tau) exp(-s/tau) rho(s - Delta) ds,             (6.1)
    C_f(tau, T, 0) = 1 - (tau/T)(1 - exp(-T/tau))   for a feed redrawn every T.           (6.2)

(Proved for the lag model; checked against a direct simulation in seven
cases, all within 0.005. Its application to pulses is assumption 16.)

**6a. Under D1 and D3: never (proved; K01, K02).** The feed at a point is
first-order Markov and nothing leads it. Advance information beyond the
present state does not exist, so no parameter of the pulses can make it
matter. What a pulse loses to its response time is lost to everyone: the
amplitude tracks 0.978 of the feed's variance under D1 and 0.890 under D3;
the number, at tau = 300, tracks 0.60 and 0.15. (The ratio of the last two,
0.25, and I002's ratio of the costs of breaking the relation to the drive,
5.3 to 20.1 per cent or 0.26, agree. This is a comparison made after the
fact with a measured interval of about 0.06 to 0.65; it is not a test.)

**6b. Under D2 as built: no effect predicted, for two reasons (argued).**
First, the only carrier of advance information is the substrate, and
diffusion is symmetric: at a point it averages the feed over about one
diffusion length each way, which under a travelling pattern is an average
over 18 to 40 time units ahead and the same behind. That is smoothing with
no net lead. Second, a reactive builder has no channel through which a lead
could act other than the supply itself. Prediction: removing the relation
between a stretch's feed and its upstream neighbour does not lower pulse
persistence in M01 as built. I002's comb measured +0.2 per cent [-0.1, +0.5]
in the first 100 time units and +1.1 per cent [+0.4, +1.9] over 400, a
result its own report calls inconclusive as a test of prediction.

**6c. The condition under which advance information would matter.** A
directed preview Delta raises the tracked fraction by C_f(tau, T, Delta) /
C_f(tau, T, 0) - 1. This is appreciable when (i) the response time is not
short against the switch interval, tau/T of 0.3 or more, and (ii) the
preview is comparable to the smaller of tau and T/2. In M01's units (tau = 11
for amplitude, 300 for number; T = 100; preview through the substrate 18 to
40):

| Capacity | Tracked, no preview | With the best preview up to 23 | Relative gain | In I002's units (assumption 17) |
| --- | --- | --- | --- | --- |
| Amplitude, tau = 11 | 0.890 | 0.924 (preview 7.5; more is worse) | +3.8% | +0.2% of consumption (0.06 to 0.35), below I002's resolution of 0.33% |
| Number, tau = 300 | 0.150 | 0.204 (0.230 at preview 40; 0.241 at preview 100) | +36% (+54%, +61%) | +1.9% of the pulse number (0.5 to 3.3), resolvable |

Condition (i) fails for the amplitude at the default drive. It would hold at
a travelling speed of 1 or more with the same regions (switch interval 25 or
less: relative gain +18 per cent at c = 1, +27 per cent at c = 2). For the
number it holds at every speed from 0.05 up (gains of +23 to +41 per cent),
but the number then tracks only 2 to 50 per cent of the feed.

**6d. What the model lacks.** A carrier of information that leads the supply
and is not the supply: something that reaches a pulse from one side, from
about one region upstream (25 length units, a lead of 100) for the number
and about 2 length units (a lead of 7.5) for the amplitude. And a response
of the pulse to it. Substrate diffusion reaches 4.5 to 10 length units,
symmetrically.

**6e. A test the restart facility already allows.** At a fork under D2,
displace both fields along the ring by a distance d, upstream in one arm
and downstream in the other, and continue under the unchanged drive. The
arrangement then leads or lags the feed pattern by d/0.25 time units. In
the lag model (tau = 300; 200 and 450 give the same within a quarter) the
change in the covariance of capacity with feed over (0, 200], in units of
the loss in I002's independent arm, is

| d, length units | lead or lag, time units | upstream | downstream |
| --- | --- | --- | --- |
| 5.8 | 23 | +0.76 | -0.52 |
| 10 | 40 | +1.43 | -0.74 |
| 17.5 | 70 | +2.66 | -0.92 |
| 25 | 100 | +3.79 | -0.94 |

Under assumption 17, with the independent arm worth 5.3 per cent of the
pulse number (I002, D3 statistics), the downstream arm should lose 2.7 to
5.0 per cent. The upstream figures convert to +4 to +20 per cent, which is
an upper guide and probably too large: I002 found that an excess of pulses
dies within about 46 time units while a shortfall refills over hundreds, so
gains are slower than losses. The firm prediction is the sign and the
asymmetry: the upstream arm ends above the untouched run, the downstream arm
below it, and the difference between them at d = 10 is at least the size of
the independent arm's loss. If the upstream arm is not above the untouched
run, lead has no value for pulse number in M01 beyond avoiding a mismatch,
and assumption 16 is wrong for the number. This would also be the first
arm that does better than untouched for a stated reason (compare P09 and
I002 result 7).

Check: `check_Q6_m01_numbers.py`; part A is the only check, parts B to F are
consequences of (6.1) and of I002's numbers.

## 7. Relation to P09, P24 and the fixed-supply control

- **P09.** A lead does not change it. Every valued part here is a share of a
  fixed supply or supply taken before it decayed. Securing supply that would
  otherwise decay unused is access in the sense that the consumers jointly
  take more (0.033 of the feed at most, at large fluctuations, 5b) but it is
  not supply the undisturbed environment did not offer.
- **K14.** Run in every simulation: uptake over feed with and without
  forecasts. The one place where scale and lead rise together without a
  hand-set parameter is the fixed-supply case itself (3c).
- **P24.** A neutral frontier depends on variation rate, numbers and time.
  The quantities derived here do not: the lead at which memory is worth most
  (4.1), the threshold shift (4.3) and the greatest viable lead (4.4) to
  (4.6) depend on the supply's correlation structure and the return number.
  Changing the supply's correlation time at fixed variation should move
  these and not a neutral frontier.

## 8. Where the derivation stops

1. **No account moves the loss rate.** The only route by which scale and
   lead rise together is durability, and nothing here derives a pressure on
   it. A joint optimum of durability and forecasting needs a cost of
   durability, which is leaf 1.3 and is not known (X06, alert C24).
2. **Almost-sure growth for durable capacity.** (4.5) is exact for a pure
   lead and a one-step lifetime. For overlapping cohorts only the expected
   repayment (4.3) is derived; the simulated threshold is up to 2.8 per cent
   above it.
3. **The store of B4 is lossless and its material is fungible.** With a
   lossy store the forecaster's advantage shrinks; not derived.
4. **Crowds with limited information at a lead.** 5a holds for any crowd.
   5b and 5c were checked for a full-information crowd on a one-timescale
   feed, and 5c' for a reactive crowd on a two-timescale feed without
   carry-over. A limited-memory crowd on a stock with carry-over needs
   I003's self-consistent equilibrium at a lead; not derived. I005's review
   shows that full information can be a knife-edge.
5. **Coexistence of long-lead and short-lead designs** (5d) is argued.
6. **(4.6) for a general supply** is argued; long memory was not simulated
   in the building model.
7. **Space.** Privacy by timing is derived; privacy by place is not touched.
   The mapping to M01 is by analogy (assumptions 16 and 17), and the
   symmetric-carrier argument of 6b is not a calculation on M01's equations.
8. **Free energy** is not computed; uptake stands in for it throughout.
