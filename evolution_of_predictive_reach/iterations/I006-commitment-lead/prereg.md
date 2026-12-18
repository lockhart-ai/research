---
id: I006
date: 2026-12-18
question: Q1.2 (with Q1.1, Q3.3 and Q5)
scope: supplied predictors; heredity where stated
standard: explanation
models: []
seeds: []
status: preregistered
verdict: pending
---

# Pre-registration: the commitment lead

Committed before any script of this iteration is written or run. What is
below comes from reading the brief, I003 (merged), I005 and I002 (read-only,
under review) and from reasoning on paper. No number has been computed.
This is a derivation about **supplied predictors** (rule 7 is not met: some
consumers below are defined by a forecast). One consumer class, the
self-financed builder of assumption B1, uses no forecast and is the
reference against which the forecasters are compared.

## System

Notation follows `theory/I003-ceiling-with-feedback.md`. Lower-case symbols
are deviations from means.

Fuel and load (D015, KL07). One temperature. The fuel is the external feed.
The load is whatever a consumer maintains with the part of its uptake that it
does not spend on building capacity. Total uptake never exceeds the feed
(I003 Result 6), so every "return" below is a share of a supply fixed from
outside, or supply taken before it decayed. No net gain is claimed.

Assumptions planned (numbers may be refined in the theory note; each result
will say which it uses).

- S1. **A stock in discrete steps** as in I003: U_{t+1} = r0 (U_t - H_t) +
  F_{t+1}. Results on the lead itself are first derived with no carry-over
  (r0 = 0, supply = feed) and then checked with it.
- S2. **An exogenous stationary supply** with autocovariance C(s) and moving-
  average weights psi_k (u_t = sum_k psi_k eps_{t-k}). Three families: one
  timescale (first-order autoregression); a sum of independent components
  with separated timescales; long memory (fractionally integrated noise,
  correlation falling as a power of the lag). Control: white supply.
- S3. **Mass-action uptake**: a consumer with capacity K takes
  H = U (1 - exp(-phi K)) over a window when alone on its stock, and
  phi K U phi(E) when it is a small part of a crowd with total effort E
  (I003 assumption 6).
- S4. **A commitment kernel.** Capacity committed at time t is in use at time
  t + s with weight w(s) >= 0. A pure lead L is w = 1 at s = L. The kernel is
  not set by hand in question 3: it is derived from B1 to B3.
- S5. **Readers**: (F) the full state of the supply at the time of
  commitment; (R_k) the last k values of the supply's own record; recursive
  readers with m numbers; the reactive consumer, whose commitment is
  proportional to the present value (one symbol, no model of the supply).
- S6. **Value by matched removal**, as I003 Result 4: the valued part is the
  covariance of a consumer's capacity with the stock it meets, times the
  uptake coefficient; with a convex cost of modulation the best a consumer
  secures is proportional to the predictable variance of what it committed
  against.
- S7. **Private or shared**: a lone forecaster among constant-fraction
  consumers (private, I005 assumption 15) unless a crowd is stated; for a
  crowd the factor 1 - theta g of P22.

Accounts of building (question 3), simplest first.

- B1. **Self-financed, mass action.** dK/dt = eta H(K, U) - lambda K: capacity
  is built from what is secured at yield eta and is lost (decay plus holding
  cost) at rate lambda. No forecast. This is the reference.
- B2. **A build time independent of the amount** (maturation delay D): what
  is allocated at t becomes capacity at t + D.
- B3. **A build time proportional to the amount**: capacity comes in units of
  size S, each finished when eta times the cumulated uptake reaches S.
- B4. **Allocation**: a consumer splits uptake between building (fraction
  alpha) and its load; a forecaster modulates alpha. Varying lambda across
  designs (durability) assumes heredity.

## Observation

- Subsystem and environment: the consumer is its capacity K (and whatever
  memory it is given); the environment is the stock and feed.
- Future to be predicted: the supply over the time the committed capacity is
  in use, j_t = sum_s w(s) u_{t+s}.
- Three quantities kept apart: **available at the lead**, A[w] = I(j_t;
  everything up to t); **held** by a reader of stated memory; **valued**,
  the predictable variance Var(E[j_t | what the reader holds]) and the share
  it secures by matched removal.
- Estimators: closed forms for Gaussian supplies; exact enumeration for a
  finite-state hidden supply (a two-state signal seen through binary noise);
  in the nonlinear simulation, the valued part by matched removal (the
  consumer's modulation replaced by the one computed from an independent
  realisation of the supply) and information as exact Gaussian information
  about the exogenous feed or by enumeration, never a Gaussian-equivalent
  figure for a non-Gaussian stock (X19, I003 review).

## Prediction

Stated expectations, one per question. Each may be wrong.

- **E1 (reacting against committing).** In units of the supply's variance,
  a reader of the full state secures P[w] = Var(E[j | state]) / Var(u) and
  the reactive consumer secures rho[w]^2 = (sum_s w(s) C(s))^2 / C(0)^2.
  The loss P - rho^2 is non-negative and is zero when the lead is zero or
  when the supply is first-order Markov in what the consumer sees (K01,
  K02): then tracking suffices. For a sum of components with weights v_i and
  one-step correlations a_i at a pure lead L, the loss is the variance of
  a_i^L over the weights. A consumer with a first-order response time tau_r
  facing a supply with correlation time tau_c loses about tau_r / (tau_c +
  tau_r) of the value of perfect tracking, and for a Markov supply no
  forecast recovers any of it.
- **E2 (access curve at lead L).** Value against information held is
  Var(u) (1 - exp(-2q)) as in I003, with the argument capped at A(L) =
  -(1/2) ln(1 - P(L)), which falls with L. One timescale: one symbol at
  every lead. Separated timescales: the share of the value one symbol
  captures falls monotonically with L, from 1 to the variance share of the
  slowest component; a recursive reader needs as many numbers as there are
  components. Long memory with parameter d: the one-symbol share falls
  without limit, as L^(2d-1), and the window needed grows in proportion to
  L. I005's one-symbol sufficiency breaks at leads of the order of the
  fastest timescale that carries appreciable variance. At long lead, held
  information and valued variance become proportional (each nat is worth
  2 Var(u)), unlike I005's short-lead case of many nats and little value.
- **E3 (where the lead comes from).** The lead is a residence time: standing
  capacity divided by the rate at which it is replaced, 1/lambda, plus any
  maturation delay. Under B1 the response time of capacity to the supply is
  1 / (lambda (1 - beta)), with beta = d ln H / d ln K the local returns to
  scale of uptake, and 1 - beta = E theta(E) with I003's theta. I expect it
  **not to rise** with what is secured at fixed lambda: it should fall
  toward 1/lambda as the return number rises, and diverge at the viability
  threshold. Under B2 it is independent of scale by construction. Only B3
  (bigger indivisible units) or a more durable design (smaller lambda) gives
  a lead that grows with scale. So I expect the sign of the relation between
  scale and lead to depend on which assumption is made, and to be opposite
  to the brief's conjecture in the simplest account.
- **E4 (loop and ceiling).** The valued variance at lead L is non-increasing
  in L for every reader that keeps what it had (data processing; K01). What
  rises with L is the part of the value that needs memory beyond one symbol,
  P(L) - rho(L)^2, and only up to a lead of order tau_fast ln(tau_slow /
  tau_fast), after which it falls. I expect no runaway loop. A greatest
  viable lead exists for a consumer that is viable only with tracking (mean
  supply does not cover holding cost): the largest L with
  chi eps sqrt(P(L)) >= (loss rate at lead L) / (mean specific return) - 1,
  eps the supply's coefficient of variation and chi a number of order one.
  It is finite when P(L) -> 0 and absent when the supply has a strictly
  periodic part.
- **E5 (competitors).** Among consumers who share a forecast made at the
  same lead the factor 1 - theta g and the open-access factor of two are
  unchanged. What a lead changes is what exploitation leaves: at complete
  exploitation by a crowd committed at lead L the residue is a moving
  average of order L - 1, so structure at lags below L survives, cannot be
  taken by any reader at lead L whatever its memory, and keeps its full
  value for a consumer with a shorter lead (information private by timing,
  I003 equation 4.3'). This would be a grading by lead that, unlike X20's
  grading by window, more memory does not remove.
- **E6 (M01).** Under D1 and D3 advance information can change nothing
  whatever the response time (the feed is Markov at a point). Under D2 the
  greatest fraction of the tracking value that advance information can add
  is of order tau_r / t_switch (about a tenth for the amplitude response)
  and needs a transport lead of at least tau_r. For pulse number (division,
  several hundred time units) the lead needed is three regions of feed
  pattern and the medium carries about a fifth of one region, so I expect
  the derivation to predict no detectable effect in M01 as built, and to
  name what the model lacks. Numbers to be computed.

## Ablation and controls

For every claim that something grows, the case in which it could have failed
to (brief, constraint 4):

- zero lead (everything must reduce to I003 and I005 at one step);
- a lead that does not depend on scale (B2);
- a supply with no structure beyond one step (white): P(L) = 0 for L >= 1,
  nothing to secure by commitment, and a first-order supply, for which
  memory must add nothing at any lead;
- the fixed-supply control of K14: total uptake against the feed with and
  without forecasts, so that a share is not reported as a gain;
- matched removal of the forecast in the nonlinear simulation.

Before each check is committed its docstring states the outcome that would
have contradicted the formula. Identities are labelled as such and not
counted as checks.

## What would count against

- E1: a first-order supply for which a full-state reader beats the reactive
  one at some lead; or a multi-timescale supply with no loss.
- E2: a one-timescale supply where a second symbol adds value at some lead;
  a one-symbol share that rises with L; a long-memory share that levels off
  above zero.
- E3: under B1 a response time that rises with the return number at fixed
  lambda (that would support the brief's conjecture against my expectation).
- E5: a residue at complete exploitation by lead-L consumers that is white,
  or whose short-lag structure a lead-L reader with more memory can secure.
- **The outcome that would exclude a loop through the lead** (constraint 1):
  either (a) in the simplest account of building (B1) the lead does not
  increase with what is secured, and each variant that makes it increase
  does so through a parameter set by hand (unit size, durability); or (b)
  the valued variance is non-increasing in the lead for every reader class,
  so that a longer lead never raises what holding more information secures.
  If both hold the loop is excluded as a mechanism of self-reinforcement in
  this setting; if only the memory-dependent part rises, over a bounded
  range of leads, that is reported as what remains and not as a loop.
- A loop would be supported if, in B1 or a variant with nothing set by
  hand, more secured gives a longer lead **and** the value of the next unit
  of information rises with the lead over a range not bounded by the
  supply's own correlation times.

## Check on built-in answers

- The forecasters' rule refers to a forecast: supplied predictors, stated in
  every headline. B1 does not.
- Set by hand: the three supply families; the form of the commitment kernel
  in questions 1 and 2 (in question 3 it is derived); the cost of modulation
  (I003 assumption 7); the holding cost. The unit size in B3 and the loss
  rate lambda are parameters of the account; any result that depends on
  varying them will say so.
- The payoff does not reward prediction by rule: uptake is mass action and
  whether a forecast pays is an output.

## Prior art to be checked before any claim of novelty

Becker, Mugler and ten Wolde 2015; Kussell and Leibler 2005; Rivoire and
Leibler 2011; Mitchell et al. 2009; Tagkopoulos et al. 2008; multi-step
prediction error and the Smith predictor; lead times in inventory theory.
All are from the coordinating session's memory and unverified; each will be
confirmed to exist and to say what is claimed, with reading levels stated.
