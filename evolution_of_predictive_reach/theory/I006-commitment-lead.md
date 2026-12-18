# The commitment lead: reacting, committing, building

Bears on: Q1.2 (when a forecast, as distinct from tracking, is necessary),
Q1.1 (the access curve with the lead as a parameter), Q3.3 (whether a loop
closes through scale and lead; what keeps information private) and Q5 (a
greatest viable lead). Written for iteration I006 on 2026-12-18, after its
pre-registration (commit 3ee5e64). Revised the same day after the
independent review (`iterations/I006-commitment-lead/review.md`, commit
fdb0953), whose verdicts are accepted; findings marked "the reviewer's" come
from the scripts in `iterations/I006-commitment-lead/review/` and everything
else from `checks/`. No principle IDs; those are assigned at assessment.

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
(3d, 3e, 4e, 5e) heredity is assumed and said.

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
   commitment proportional to the present value and nothing else. The
   reactive consumer uses the best coefficient for its lead, rho(L): it
   knows one number about the supply's statistics. Every reader reads the
   supply **exactly**, without noise.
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
13. **Building account B4: a store.** (Changed from the pre-registration,
    where B4 was an allocation of uptake between building and load.)
    Material taken up can be held without loss and built at will; what is built at t is capacity from t + D + 1 and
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

**1d. Three conditions on "tracking suffices" (added after review; the
checks are the reviewer's, R1).**

- *Exact reading.* With a one-timescale supply read through white noise of
  the supply's own variance, a window of 40 readings secures 1.39 times what
  the present reading does (a = 0.9) and 1.67 times (a = 0.98), at every
  lead from 0 to 20 by the same factor. Memory then has value for a
  one-timescale supply. What remains true: the commitment is proportional to
  one number, the estimate of the present state, and the lead does not enter
  the memory (this note's 2f; Becker, Mugler and ten Wolde 2015 state the
  noise condition).
- *One decaying mode, not one physical source.* (1.2) applies to the
  supply's decaying **modes** as the consumer sees them. u = x^3 with x
  first-order Gaussian is Markov in its present value and has two modes
  (shares 0.6 and 0.4, decays a^L and a^(3L)); the proportional consumer
  loses 0.036 of the variance at L = 5, a = 0.9, as (1.2) on modes gives. A
  two-state supply has one mode. M01's clocked drives have a second mode
  that is a clock (Result 6a).
- *A cost on the size of the commitment.* (1.3) and (1.4) are right, and "no
  forecast recovers anything of what the lag loses" holds for the cost of
  assumption 6. Without that cost a controller holding only the present
  value and its own state recovers the lag's loss in correlation completely,
  to the one-step limit a^2, by driving its commitment harder (0.980 against
  0.904 at tau_c = 100, tau_r = 9.5, with swings 1.7 times as large). What
  limits a lagging consumer is neither information nor the lag but the cost
  and the sign constraint on its commitment (3g).

**Answer to question 1.** Under those three conditions: a consumer that responds to the present supply
loses, against one that commits with the full state, the variance of
a_i^L over the supply's components (1.2), or in general (1.1a) minus (1.1b).
The loss is zero at zero lead and for a supply with one decaying mode at
every lead, and is small, of order L^2 Var(1/tau), while the lead is short against
the fastest timescale that carries appreciable variance. The response time
enters twice and the two must not be confused: it sets how much of the
supply's variance is out of reach of anyone (1.3), and it sets the lead at
which a forecaster would have to commit (1.2). Only the second is a loss
that information can recover.

Check: `check_Q1_react_vs_commit.py`. Parts A to C are **sampled identities
of linear Gaussian prediction**: they test the code and the algebra. Part A:
a second symbol adds nothing to a one-timescale supply in nine cases. Part
B: eighteen cases of (1.2); loss up to 0.18 of the supply's variance (shares
0.5 and 0.5, a = 0.3 and 0.97, L = 5). Part C: (1.3) and (1.4) in five
cases. Part D (mass-action uptake, supply fluctuation 25 per cent) was
presented in the first version as the nonlinear check. **It is an identity
and is withdrawn as a check**: the test consumer is negligible and there is
no carry-over, so by Stein's lemma the ratio of the two valued parts equals
rho/sqrt(P_F) exactly whatever the clipping or the uptake curve, and the
factor 0.83 to 0.84 against the first-order formula is the mean slope of the
clipped modulation. **The brief's constraint 5 is not met for Result 1 by my
own checks.** The reviewer's R1 part B (the cubed supply above) is a
nonlinear case that could have failed and did not.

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

Conditions: the same three as Result 1 (exact reading; modes as the consumer
sees them; a cost on the commitment).

Check: `check_Q2_access_vs_lead.py`. Parts A to E are **arithmetic or
enumerated identities** of linear prediction and of a two-state chain and
could fail only through a coding error (in E the scaling with the lead holds
for every window because the chain's forecast at lead L is a^(L-1) times its
forecast at lead 1). Slopes for long memory: -0.598, -0.399, -0.200 against
-0.6, -0.4, -0.2. In E the exact valued variance exceeds the best linear one
by up to 6 per cent (function class, as I003 3b). Part F compares with
figures computed elsewhere (I005's, confirmed by its reviewer) and agrees to
three places. **No nonlinear case was run: the brief's constraint 5 is not
met for Result 2.**

## 3. Result 3: where the lead comes from (question 3)

Two times are kept apart in this section. The **turnover time** T is standing
capacity divided by the rate at which it is lost and replaced. The
**response time** tau_r is the time capacity takes to relax after a change
in supply. The first version of this note called both "the lead"; the review
is right that this joined two different things.

**The class for which the results of 3b hold.** A builder whose loss per unit
of capacity does not depend on its size (loss = lambda K); uptake whose
returns to scale fall with size (mass action over a window, or a stock the
builder depletes); a well-mixed stock; no heredity. Outside this class the
sign of 3b is not established, and for one loss law it is reversed (3f).

**3a. The turnover time (proved; an identity).** In a stationary state the
mean age of capacity in use is T = K / (loss rate), plus the maturation delay
D under assumption 11. A unit committed now serves at leads spread over that
time. Because in a stationary state the build rate equals the loss rate, the
time a self-financed builder needs to rebuild a given fraction of its
capacity is that fraction of T. Within the class, T = 1/lambda is a
parameter: it carries no scale and nothing the builder secures can move it.

**3b. The response time, within the class (derived by linearisation under 9
and under 10; the general form is the reviewer's).**

    B1a:  capacity relaxes at rate lambda (1 - beta),  beta = d ln H / d ln K = E/(exp(E) - 1),
          E = phi K fixed by phi(E) = 1/R0,  so  tau_r = 1 / (lambda (1 - beta)),         (3.1)
          and 1 - beta = E theta(E) with I003's crowding coefficient.
    B1b:  x'' + (F/U*) x' + lambda phi K* x = 0;  with a fast stock the slow rate is
          lambda s,  s = 1 - 1/R0 the share of the supply secured,  tau_r = 1/(lambda s).  (3.2)
    General (review, R2.1): with loss ell(K), c = d ln ell / d ln K and T = K/ell(K),
          tau_r = T / (c - beta).                                                         (3.3)

(3.1) and (3.2) are the case c = 1, T = 1/lambda. Within the class the
response time **falls** as the return number rises, from a divergence at the
threshold R0 = 1 to the turnover time 1/lambda when the builder takes nearly
all of its supply: 563, 119, 44.5, 18.7, 12.1, 11.1 at R0 = 1.02, 1.1, 1.3,
2, 4, 10 with 1/lambda = 11.1 (B1a). What shortens is the critical slowing
near the threshold of viability. A builder far above threshold has tau_r =
1/lambda whatever it secures. **The sign is set by two things fixed by
assumption: c = 1, and beta falling with size.** Given those it is algebra:
no parameter value in these two models could have produced a rise.

**3c. The variants computed here.** B2 (assumption 11): a maturation delay D
that does not depend on scale adds D to both times by construction. B3
(assumption 12): a builder of n finished units completes the next in S /
(eta U (1 - exp(-phi n S))). While uptake is proportional to capacity this is
1/(eta phi U n), independent of the unit's size; it becomes proportional to
S only when uptake has saturated at the supply (build time over S is 20.5,
2.5, 1.0 at nS = 0.05, 0.5, 5). Within the class, build time proportional to
the amount built is the fixed-supply case (K14's control).

**3d. Across designs that differ in loss rate (computed under 9, 15;
heredity assumed).** With eta phi Ubar fixed and lambda varied, scale and
both times rise together: E* = 1.6, 3.9, 8.0, 18, 36 and tau_r = 9.4, 12.1,
22, 50, 100 at 1/lambda = 5.6, 11, 22, 50, 100. At saturation K* = eta H /
lambda: scale is secured flow times yield times turnover time.

**3e. Durability under heredity: a pressure with a definite sign and no
limit (the reviewer's finding, R2 part D; known as the minimum-resource rule
of resource competition).** The first version of this note said that
"nothing in the account moves" the loss rate. That is wrong where heredity
is assumed. Two designs of B1b on one stock see the same uptake per unit of
capacity, so ln(K2/K1) changes at exactly lambda1 - lambda2 whatever the
stock does. In the reviewer's simulation the more durable design displaces
the other at 0.04502 per unit time against lambda1 - lambda2 = 0.04500 under
a constant feed, two fluctuating feeds and a two-state feed; successive
replacements raise scale (1, 3, 7, 15) and turnover time (11, 22, 44, 89)
together. With uptake linear in the stock, fluctuation gives a fast
responder no compensating advantage. So under heredity this account selects
the more durable, larger, slower design under every feed tried. What the
account lacks is a **limit** on durability (a cost of it), not a pressure.

**3f. A loss law with the opposite sign (the reviewer's finding, R2 parts A
and C).** Let capacity be lost through its surface, ell = lambda0 K^(2/3),
with one constant for all sizes and the same mass-action uptake. Then c =
2/3, the turnover time T = K^(1/3)/lambda0 rises with size, and by (3.3) so
does the response time away from the fold. In the reviewer's computation, as
the supply rises from 1.02 to 100 times the least that supports a builder,
the amount secured rises 150 times and the turnover time from 11.4 to 139;
the measured relaxation time falls from 99.5 to 30.5 over the first four
rows (critical slowing) and then rises to 208.5. In the reviewer's
mass-conserving nonlinear simulation on a stock the builder depletes, as the
mean feed rises from 0.4 to 64: turnover time 22 to 296, slow relaxation
time 40 to 445, squared correlation of capacity with the present feed 0.68
to 0.12, and the exact information the feed's present state holds about the
feed one turnover time ahead 0.515 to 0.0013 nats. In that account a
consumer that secures more is larger, turns over more slowly, commits
further ahead and has less information available at its own lead: the
brief's conjectured sign, with durability tied to scale by a loss law and
not set per consumer. The reviewer also reports what does not reverse the
sign (a minimum size, cooperative uptake, each with proportional loss) and
that power-law uptake with proportional loss gives no relation at all. A
loss law with c < 1 is set by hand exactly as much as c = 1 is.

**3g. What kind of limit durability is (proved for a sinusoid; argued in
general).** If capacity can only be added (build rate >= 0), a relative
modulation of depth m at angular frequency omega needs m sqrt(lambda^2 +
omega^2) <= lambda. Durability limits the depth of modulation, not its
timing. A cost on swings of the build rate (assumption 6) is what turns the
turnover time into a lead. The reviewer's R1 part D shows the same from the
other side: a lagging consumer recovers its lag completely by driving its
commitment harder, without any forecast.

**3h. Not computed, and not expressible in this setting (the reviewer's
point).** A build time set by a per-unit process: growth at a front,
sequential assembly, transport across the structure. In a well-mixed stock
size has no extent. In space the time to build across an extent l is at
least l over a transport speed, and securing more means spanning more. That
account is the one most likely to tie lead to scale without a dial, and
nothing here bears on it.

**Answer to question 3.** The turnover time of what is built is the natural
unit of the lead (3a). Whether a consumer that secures more commits further
ahead **depends on the loss law, which is an assumption that could as easily
go the other way**. For loss per unit of capacity that does not depend on
size, with saturating uptake, well mixed, without heredity: the turnover
time cannot move and the response time falls toward it as more is secured
(3b). For loss through a surface both times rise as more is secured (3f,
the reviewer's). Under heredity the size-independent account itself selects
for durability, so scale and turnover time rise together by selection (3e,
the reviewer's). The earlier statement that the lead lengthens "only at
fixed supply or through a parameter set by hand" is withdrawn.

Check: `check_Q3_building.py`. Part B (relaxation times at steps of 0.01, 1,
50 and -33 per cent in two models) shows that the sign of 3b survives large
steps; it could not have supported the conjecture, because both models are
in the class (amended header). Near the threshold the linear range is
narrow: at a 50 per cent step the time at R0 = 1.02 is 85 against 563. Part
A as first written failed in four rows near the threshold and was amended
(first output kept): with a 0.01 per cent step, (3.1) and the slow root of
(3.2) hold within 0.3 per cent. Part C, **from simulation**, is a check that
could fail: the squared correlation of capacity with a fluctuating supply is
within 0.007 of tau_c/(tau_c + tau_r) at a fluctuation of 5 per cent in five
cases; at 30 per cent it is lower near the threshold (0.540 against 0.692).
The reviewer's checks are `review/R2_building_accounts.py`.

## 4. Result 4: whether the lead closes a loop, and what stops it (question 4)

**4a. The forecastable fraction does not rise with the lead (proved; a
theorem, not a finding).** A reader that keeps everything it had holds at
t - L - 1 a subset of what it holds at t - L, so P_inf(L) is non-increasing:
K01 at a lead. This is a statement about the **fraction of the supply's
variance, at fixed scale**. For a reader of a fixed finite window it is not
guaranteed: for a supply with a period of 12 steps the one-symbol value
rises in 30 of 60 steps of the lead.

**4b. The part that needs memory rises with the lead over a bounded range
(proved for two components seen; computed for the own record).**

    M(L) = P(L) - rho(L)^2 = w_f w_s (a_f^L - a_s^L)^2  is zero at L = 0, greatest at
    L* = ln(ln a_s / ln a_f) / ln(a_f / a_s)  =  tau_f ln(tau_s/tau_f) / (1 - tau_f/tau_s),   (4.1)

and falls as a_s^(2L) beyond. From the own record: peak at L = 3, 6, 4 with
M = 0.099, 0.074, 0.007 of the supply's variance in the three cases
computed.

**4c. Conditional building lowers the threshold of persistence, with a store
that hardly leaks (derived for expected repayment under 13, 14; almost-sure
growth from simulation).** In the two-state supply the "forecast" is the
present state, so this is a result about conditioning on the present,
consistent with Result 1. A unit built when the supply is high repays, in
expectation, R0 (1 + eps rhobar) times its cost, with

    rhobar = sum_s w(s) a^s = lambda a^(D+1) / (1 - (1 - lambda) a)                       (4.2)

the supply's correlation averaged over the commitment kernel. A builder that
builds only when a unit is expected to repay persists down to

    R0c = 1 / (1 + eps rhobar)                                                            (4.3)

in place of K09's threshold of one, and above R0 = 1/(1 - eps rhobar) the
best rule is to build always. Simulated almost-sure thresholds lie between
(4.3) and one, 0.2 to 2.8 per cent above (4.3) in six cases; with a white
supply the threshold is 1.007; the consumer that always builds has its
threshold at 1.002 to 1.035. **Condition: the store is lossless** (assumption
13, which replaced the pre-registered allocation account B4). The reviewer's
R3 part B: with the store losing 2 per cent per step the forecaster's
threshold rises from 0.850 to 0.923, and at 10 per cent it is 1.25, above the
always-builder's 1.02. The lowering is produced as much by the store as by
the conditioning.

**4d. The greatest viable lead, for consumers that could not persist without
conditioning (derived under 13, 14).** Defined only for 1/(1 + eps) < R0 < 1.
For a pure lead L (lifetime one step), expected repayment is positive while
eps a^L > 1/R0 - 1:

    L_max = tau_c ln( eps R0 / (1 - R0) ),                                                (4.4)

tau_c = -1/ln a. This is the condition for the **best rule under a lossless
store**. It is attained, in the limit of small stakes, by a consumer that
commits a small fraction of its store each time (the reviewer's R3 part A:
greatest viable lead 6, 7, 7, 8, 9 as the committed fraction falls from 1 to
0.01, against 9.4 from (4.4)); this is proportional betting. The first
version of this note called (4.4) "an upper bound" and the next formula
"exact"; the labels are exchanged here. For the one rule in which the whole
store is committed each time,

    a^L > [ -2 ln R0 - ln(1 - eps^2) ] / ln( (1 + eps)/(1 - eps) )  ~  (1 - R0)/eps + eps/2   (4.5)

(proved for that rule: each cycle multiplies the store by R0 (1 +- eps)).
(4.5) was derived after the simulation failed against (4.4) and is tested on
the four cases that prompted it. For a general supply the same argument
suggests (argued; not checked beyond two states) that the correlation of the
best forecast with the supply at L_max equals the deficit (1/R0 - 1) over
z eps, z a number of standard deviations; with long memory that is a power
of the lead in place of a logarithm. The earlier sentence on a "greatest
viable scale" is **withdrawn**: L_max applies only to R0 < 1, and the route
to a long turnover time in 3d is a lower loss rate, which raises R0; the
pure delay of this result and the turnover time of Result 3 are different
leads.

**4e. The loop: what is and is not excluded.**

*The narrowest accurate statement (the review's wording).* For a builder
whose loss per unit of capacity does not depend on its size, taking up by
mass action from a well-mixed stock, without heredity, the response time of
capacity does not rise with what is secured. For any supply, a reader that
keeps everything it had cannot forecast a larger fraction of the supply's
variance at a longer lead. Under those conditions together there is no loop
from more secured, to a longer lead, to more valued information.

*What that does not cover.* The pre-registered exclusion had two parts. Part
(a) is Result 3b and holds only in its class: it fails for loss through a
surface (3f) and where heredity acts on the loss rate (3e). Part (b) is the
theorem 4a, a statement about a fraction at fixed scale. What a loop would
feed on is what a consumer can secure with a forecast, which is its scale
times the forecastable part. If something moves scale and lead together
(K = eta H x turnover time across designs, 3d), that product behaves as
L P(L) with a cost on modulation, or L sqrt(P(L)) at fixed depth. For one
timescale it peaks at L = tau_c/2 or tau_c and falls, a range bounded by the
supply. **For a long-memory supply it rises without bound, as L^(2d)** (the
reviewer's R3 part C: fitted slopes 0.400, 0.600, 0.800 at d = 0.2, 0.3,
0.4). That meets the pre-registration's own criterion for a loop being
supported, for one supply family, on the condition that scale and lead move
together. Valuing absolute variance against a cost that does not scale is
itself an assumption about what is fixed (compare X23).

*No loop is claimed either way.* It is not excluded outside the class of 3b,
and it is not shown: a larger, slower consumer is also better buffered, and
what it still gains from a forecast net of that, and what limits
durability, were computed by nobody. The earlier sentence that the loop "is
excluded as a mechanism of self-reinforcement in this setting" is
withdrawn, and this is not counted as a third exclusion.

*What remains as shown.* A demand for memory over a range of leads fixed by
the supply's timescales (4b); a persistence threshold lowered by conditional
building for marginal consumers with a lossless store (4c); a greatest
viable lead for such consumers (4d). At R0 = 0.9 the conditional builder
takes 0.077 of the supply where the consumer that always builds takes none;
at R0 = 4 the same rule takes 0.766 against 0.973 (**from simulation**, part
F, saturating uptake, fixed supply).

Check: `check_Q4_loop_ceiling.py`. Part A's control (a periodic supply)
could have failed to show a rise for a fixed window. Parts B and C are
arithmetic. Part D could have failed (threshold outside the interval from
(4.3) to one; lowering under a white supply) and did not; it and part E run
where uptake is linear in capacity, so uptake there is not bounded by the
supply, which is harmless for a threshold. Part E **failed as first
written** (a timing error of one step; and the whole-store rule tested
against the best-rule formula); after the rewrite it is a fit confirmed on
its own data. The reviewer's checks are `review/R3_loop_and_ceiling.py`.

## 5. Result 5: with competitors (question 5)

**5a. What a crowd committed at a lead cannot remove (proved under 1, 8, for
any activity g and any information the crowd holds; restated control
theory).** Whatever the crowd commits at t - L is a function of innovations
up to t - L. So the residue's dependence on the last L innovations is that
of the undisturbed stock: its first L impulse weights are the open-loop
weights psi_k = sum_{j<=k} r'^j a^(k-j), r' = r0 exp(-Ebar). At complete
exploitation (g = 1) the residue is the crowd's lead-L forecast error, a
moving average of order L - 1:

    autocorrelation at lag h = sum_{k<L-h} psi_k psi_{k+h} / sum_{k<L} psi_k^2  for h < L, zero beyond.   (5.1)

At a one-step lead the residue of complete exploitation is white (P21). At
lead L it keeps everything at lags below L, and no reader **at lead L** can
take that part whatever its memory. The one-step predictable fraction of the
residue is (a^2 - a^(2L))/(1 - a^(2L)) with no carry-over: 0.67 at a = 0.9,
L = 4 (0.55 nats), 0.77 at L = 8.

**5b. The value factor for those who share the lead (derived under 3, 7, 8,
first order).** For a consumer holding the crowd's lead-L forecast,

    valued part / (own modulation x phi(Ebar) x Var(uhat_L)) = 1 - theta g,                (5.2)

I003's (4.3) at the lead; zero at g = 1/theta. That zero is measured (below).
The sole owner's optimum at g = 1, and so the factor of two, is I003's
argument applied at a lead: **argued, not rechecked**.

**5c. One late committer keeps value against an early crowd (derived from
I003's (4.3'), first order).** A consumer of negligible size that commits at
lead 1 on a stock whose crowd commits at lead L secures

    own modulation x phi(Ebar) x [ Var(uhat_1) - theta g Cov(uhat_1, uhat_L) ],            (5.3)

and with no carry-over Cov(uhat_1, uhat_L) = Var(uhat_L), so at open access
among the crowd (g = 1/theta) it keeps the fraction 1 - a^(2(L-1)) of its
undisturbed value: 0.469 at a = 0.9, L = 4. With carry-over (r0 = 0.6) the
crowd's activity shrinks the stock's variance and every forecast of it, and
two normalisations differ: per unit of its own forecast variance in the
disturbed run the late consumer keeps 0.704; **of the value it had before
the crowd forecast it keeps 0.418** (the reviewer's R4b: 0.702 and 0.423),
which is less than the 0.469 without carry-over. The first version said "with
carry-over it keeps more"; that was true only of the first normalisation and
is corrected.

**5c'. A crowd that only tracks leaves a forecaster the loss of Result 1
(derived from I003's (4.3'), first order).** Crowd reactive at lead L on a
supply with several timescales, no carry-over. As fractions of (own
modulation x phi(Ebar) x Var(u)):

    sharing the crowd's forecast:        rho(L)^2 (1 - theta g),                           (5.5)
    full-state reader at the same lead:  P_F(L) - theta g rho(L)^2,                        (5.6)
    full-state reader at lead 1:         P_F(1) - theta g rho(L)^2.                        (5.7)

At open access among the crowd the full-state reader at the same lead keeps
P_F(L) - rho(L)^2, the variance of a_i^L over the components (1.2). The
reviewer's R4 part C extends this to a stock with carry-over and an early
crowd that reads one symbol with a self-consistent coefficient: at open
access the full-state reader at the same lead keeps 0.273 +- 0.003 of its
undisturbed value and one at lead 1 keeps 0.647 +- 0.003, where before
exploitation the crowd's one symbol was worth 0.987 of the full state.

**5d. A late crowd takes the forecast value (the reviewer's finding, R4
parts A and B).** 5c is for one late committer. With a second crowd at lead
1, activity g1, beside the crowd at lead L, activity gL, the reviewer finds
to first order, without carry-over, that the late consumer keeps 1 - theta
g1 - theta gL a^(2(L-1)) and the early one 1 - theta (gL + g1). In the
reviewer's mass-conserving simulation at a fluctuation of 2 per cent, half
the open-access activity among late committers leaves the late consumer
-0.032 +- 0.001 and the early one -0.496 +- 0.002. When each crowd's
activity follows its own consumer's valued part the system goes to gL = 0,
g1 = 1/theta (0.005 and 0.998 after 30 rounds). So a shorter lead is a
**shared** forecast among those who hold it and P22 applies to it
unchanged; the grading by lead is not a set of layers that coexist; with
entry at both leads only the shortest lead forecasts, and the early
forecast is worth less than nothing. "Private by timing" holds for a lone
late committer, or a few, and not for a crowd.

**5e. What could keep a long-lead forecaster in existence (argued).** Not
information. By 3d a short lead goes with a high loss rate, and by 3e the
high loss rate loses under heredity. Lead against durability under
competition is the gleaner and opportunist question of resource competition
theory and is left open here.

**Answer to question 5.** A lead does not change P22 for consumers who share
it. It changes what exploitation by a crowd at that lead leaves (5a), and a
lone consumer that commits later keeps value for what is left (5c). A crowd
of late committers takes that value and the early crowd's with it (5d).

Check: `check_Q5_competitors.py` (nonlinear mass-action uptake, mass
conserved, crowd effort clipped at zero). **What cannot fail** (the review's
"Measurement", accepted): part A without carry-over is an identity of a
first-order autoregression; parts B and C at a fluctuation of 2 per cent
compare the measured value with 1 - theta g cov/var computed from the same
run's sample moments, so 0.467 against 0.467 is a quantity compared with
itself up to second order; the white-feed control (every forecast is
identically zero) and the L = 1 control (one series compared with itself)
cannot fail either. Part D at 2 per cent is likewise a first-order expansion
sampled where it cannot disagree. **What can fail**: part A's two cases with
carry-over, which test the closed-loop forecast (every autocorrelation from
lag 1 to L + 2 within 0.004 of (5.1)); and the runs at larger fluctuation
compared with closed forms that do not use the run's moments (0 for the
same-lead consumer, 0.469 for the late one, as fractions of the value at
g = 0):

| Fluctuation | Same lead at g = 1/theta (closed form 0) | Lead 1 at g = 1/theta (closed form 0.469) | Crowd effort at zero |
| --- | --- | --- | --- |
| 2 per cent | 0.004 +- 0.003 | 0.473 | 0.000 |
| 10 per cent | 0.005 +- 0.003 | 0.476 | 0.000 |
| 25 per cent | 0.110 +- 0.004 | 0.529 | 0.082 |

So the first-order factors hold to 10 per cent and miss at 25 per cent in
the direction X19 warns of (the reviewer's independent implementation: 0.106
and 0.529). No tolerance was stated in advance for these rows; they are
reported, not passed. For part D (reactive crowd, two timescales) the
largest departure from (5.5) to (5.7) at 25 per cent is 0.014. Fixed supply,
without carry-over: uptake over feed is 0.3934 to 0.3936 at every g at 2 per
cent; the part due to forecasts is at most 0.0004 there and 0.033 at 25 per
cent. The reviewer's checks are `review/R4_two_crowds.py` and
`review/R4b_carryover_normalisation.py`.

## 6. Result 6: M01 (question 6)

The mapping (assumption 16). A pulse builds autocatalyst from the substrate
it takes up and loses it at rate kappa = 0.09: account B1 with a turnover
time of 11. (3.1) and (3.2) give a response time of 11 only for a builder
that takes nearly all of its supply; the measured amplitude response of
about 11 is consistent with pulses that deplete their surroundings. Pulse
number is a second capacity with a response time of several hundred (I002: a
shortfall starts to close at 100 and is half closed at 326; an excess is
half gone at 46, so gains and losses run at different speeds and a single
response time of 300 is a rough stand-in). No rule of M01 lets a pulse
commit ahead.

For a capacity that follows the local feed as a first-order lag of response
time tau, with a preview Delta, the covariance with the feed as a fraction
of the feed's variance is

    C_f(tau, T, Delta) = integral_0^inf (1/tau) exp(-s/tau) rho(s - Delta) ds,             (6.1)
    C_f(tau, T, 0) = 1 - (tau/T)(1 - exp(-T/tau))   for a feed redrawn every T.           (6.2)

(Proved for the lag model; checked against a direct simulation in seven
cases, all within 0.005, the first only through an added tolerance of 0.003
for a discretisation offset. Its application to pulses is assumption 16.)

**6a. Under D1 and D3 (corrected after review; the first version's "proved"
is withdrawn).** M01's switching drives change level only at multiples of
T = 100. The feed at a point is first-order Markov **at the switch times**;
between them the time since the last switch is state that the present level
does not hold. So: nothing predicts **which** level comes next better than
the present level (K01, K02 at the switch times; proved). **When** it may
change is fully predictable from the feed's own record. The reviewer's R1
part C: under D3 a reader that holds the level and the time since the last
switch secures at a pure lead L the fraction 1 - L/T of the feed's variance
against (1 - L/T)^2 for the reactive consumer; the loss is

    (L/T)(1 - L/T),                                                                        (6.3)

0.098 at L = 11 and 0.250 at L = 50, confirmed by the reviewer's simulation.
For a capacity that follows the feed as a lag the clock is worth, by the
reviewer's figures, 4.9 per cent in value at tau = 11 and 29 per cent at
tau = 300 under D3 (2.4 and 14 per cent in covariance at equal depth of
modulation), the same size as the directed preview of 6c; under D1 0.2 to
0.4 per cent, because the level usually survives a switch. This is the
second decaying mode of Result 1 in the form of a clock: it needs memory,
not a carrier. Whether a pulse can hold a clock is the same kind of question
as whether it can read a preview. My own (6.2) already used the triangular
autocorrelation of a clocked feed, which no first-order Markov process in
continuous time has; the statement and the formula were inconsistent.
**Consequence for I002**: an effect of tracking measured "inside an
interval" under D3 may include an effect of the switch clock, which a
lagging response cannot use and a response with memory could.

Under D1 the amplitude tracks 0.978 of the feed's variance and under D3
0.890; the number, at tau = 300, tracks 0.60 and 0.15. (The ratio of the
last two, 0.25, and I002's ratio of the costs of breaking the relation to
the drive, 0.26, agree; a comparison after the fact with a measured interval
of about 0.06 to 0.65, not a test.)

**6b. Under D2 as built: no effect predicted (argued, not calculated).** The
substrate is the only carrier of advance information and diffusion is
symmetric: at a point it averages the feed over about one diffusion length
each way, which under a travelling pattern is 18 to 40 time units ahead and
the same behind. Symmetric smoothing of a concave autocorrelation gives a
tracker a second-order loss and no first-order gain. And a reactive builder
has no channel for a lead other than the supply itself. The argument
ignores two things: pulses that drift up a substrate gradient, and the
substrate's own refill lag of 20 to 100, which is as long as the preview.
Prediction: removing the relation between a stretch's feed and its upstream
neighbour does not lower pulse persistence in M01 as built. I002's comb is
that test and was inconclusive.

**6c. What a directed preview would be worth: an order of magnitude by
analogy, not a prediction for M01 as built.** A directed preview Delta
raises the tracked fraction by C_f(tau, T, Delta) / C_f(tau, T, 0) - 1,
appreciable when tau/T is 0.3 or more and the preview is comparable to the
smaller of tau and T/2.

| Capacity | Tracked, no preview | With the best preview up to 23 | Change in the tracked fraction | Converted to I002's units |
| --- | --- | --- | --- | --- |
| Amplitude, tau = 11 | 0.890 | 0.924 (preview 7.5; more is worse) | +3.8% | 0.2% of consumption (0.06 to 0.35) |
| Number, tau = 300 | 0.150 | 0.204 (0.230 at preview 40; 0.241 at preview 100) | +36% (+54%, +61%) | 1.9% of the pulse number (0.5 to 3.3) |

**Basis of each column.** The first three follow from (6.1) for the lag
model and rest on assumption 16. The last is a linear conversion (assumption
17) using I002's 5.3 and 4.9 per cent, whose intervals are 1.5 to 9.1 and
2.0 to 7.8 and which are under review, and a single response time of 300 for
a capacity whose gains and losses run at 326 and 46. M01 has no directed
carrier and no response to one, so no simulation of M01 as built can test
these rows. They say how large an effect a model with such a carrier might
show. At a travelling speed of 1 the amplitude's figure would be +18 per
cent of its tracked fraction, at 2, +27 per cent.

**6d. What the model lacks.** A carrier of information that leads the supply
and is not the supply, reaching a pulse from the side the pattern comes
from; a response of the pulse to it; or a memory of the switch clock (6a).

**6e. A test the restart facility allows, stated as an index map.** The
pattern of D2 moves toward larger x at c = 0.25. At a fork, write both
fields displaced by d and continue under the unchanged drive:

    leading arm:  new(x) = old(x - d)   (each point receives the fields that stood d toward
                                         smaller x; the fields are carried WITH the pattern;
                                         the arrangement is where the feed will be d/c later)
    lagging arm:  new(x) = old(x + d).

The first version called the leading arm "upstream displacement", which by
the natural reading (moving the fields toward smaller x) is the lagging arm;
the reviewer's R5 found this. **Run at d of 6 to 10 length units only.**
Both fields move, and for the amplitude the leading arm gains only at small
d (+0.10 of its independent arm's loss at d = 5.8, -0.03 at 10, -0.38 at
17.5, -0.76 at 25 in the lag model; the reviewer: +0.13, 0, -0.37, -0.74),
so beyond about 10 the two capacities pull in opposite directions.

In the lag model for the pulse number (tau = 300; 200 and 450 within 7 per
cent), the change in the covariance of capacity with feed over (0, 200], in
units of the size of the loss in I002's independent arm:

| d, length units | d/c, time units | leading arm, new(x) = old(x - d) | lagging arm, new(x) = old(x + d) |
| --- | --- | --- | --- |
| 5.8 | 23 | +0.76 | -0.52 |
| 10 | 40 | +1.43 | -0.74 |

**The firm prediction is a sign and an asymmetry**: over the 200 time units
after the fork the leading arm has more pulses than the untouched run and
the lagging arm fewer, and the two differ at d = 10 by at least the size of
the independent arm's loss. If the leading arm is not above the untouched
run, lead has no value for pulse number in M01 beyond avoiding a mismatch,
and assumption 16 is wrong for the number. Both are statements about
persistence relative to an untouched run (D015). **By analogy only**
(assumption 17, I002's 5.3 per cent with its interval): the lagging arm
would lose 2.7 to 3.9 per cent of the pulse number, with an interval of
roughly 0.8 to 6.8; the leading arm's figures convert to +4 and +7.6 per
cent, an upper guide that is probably too large because gains in number are
slower than losses.

Check: `check_Q6_m01_numbers.py`; part A is the only check, parts B to F are
consequences of (6.1) and of I002's numbers. The reviewer's checks are
`review/R1_tracking_conditions.py` (part C) and `review/R5_m01_displacement.py`.

## 7. Relation to P09, P24 and the fixed-supply control

- **P09.** A lead does not change it. Every valued part here is a share of a
  fixed supply or supply taken before it decayed. The consumers jointly take
  at most 0.033 of the feed more because of forecasts, at large
  fluctuations; that supply was on offer in the undisturbed environment.
- **K14.** Run in every simulation with saturating uptake: uptake over feed
  with and without forecasts. The threshold simulations of Result 4 (parts D
  and E) are in the regime where uptake is linear in capacity and are not a
  fixed-supply run.
- **P24.** A neutral frontier depends on variation rate, numbers and time.
  The lead at which memory is worth most (4.1), the threshold shift (4.3)
  and the greatest viable lead (4.4) depend on the supply's correlation
  structure and the return number. Changing the supply's correlation time at
  fixed variation should move these and not a neutral frontier.

## 8. Where the derivation stops

1. **Durability has a pressure and no limit.** Under heredity the
   size-independent account selects the lower loss rate under every feed
   (3e, the reviewer's). What is missing is a cost of durability, which is
   leaf 1.3 and is not known (X06, alert C24). The first version said
   nothing moved the loss rate; that was wrong.
2. **The loss law.** Results 3b and the narrow exclusion of 4e are for loss
   per unit of capacity independent of size. Loss through a surface reverses
   the sign (3f, the reviewer's). No argument here selects a loss law.
3. **Scale times the forecastable part.** For a long-memory supply it rises
   without bound with the lead if scale and lead move together (4e, the
   reviewer's R3 part C). Whether a larger, slower, better buffered consumer
   gains more or less from a forecast in absolute terms was not computed.
4. **A joint account of durability, lead and forecasting under competition**
   (designs that differ in loss rate or size sharing a fluctuating stock,
   with and without a forecast, with a stated cost of durability) is the
   most important thing not done. It decides whether selection pushes toward
   long leads, whether a forecast is what lets a long-lead design survive
   fluctuation, and whether any grading by lead persists (5d, 5e).
5. **Almost-sure growth for durable capacity.** (4.5) is for a pure lead, a
   one-step lifetime and the whole store committed. For overlapping cohorts
   only the expected repayment (4.3) is derived.
6. **The store of B4 is lossless.** With a leak of 10 per cent per step the
   lowering of the threshold is gone (the reviewer's R3 part B).
7. **Reading noise, and supplies that are nonlinear functions of a Markov
   state.** Results 1 and 2 assume exact reading and linear conditional
   means; the reviewer's R1 parts A and B show what changes.
8. **The general-supply form of the greatest viable lead** (4d) is argued;
   long memory was not put through the building model or any nonlinear
   simulation here.
9. **Space.** A build time set by extent (3h) cannot be expressed here. The
   mapping to M01 is by analogy (assumptions 16, 17), and 6b is an argument,
   not a calculation on M01's equations.
10. **Free energy** is not computed; uptake stands in for it throughout.
