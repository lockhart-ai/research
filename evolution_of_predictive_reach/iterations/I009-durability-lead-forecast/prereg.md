---
id: I009
date: 2026-12-18
question: Q3.3 (with Q1.2, Q1.4 and Q5)
scope: heredity assumed; supplied predictors
standard: explanation
models: []
seeds: []
status: preregistered
verdict: pending
---

# Pre-registration: durability, lead and forecasting under competition

Committed before any calculation of this iteration. Everything below was
reasoned on paper after reading the brief, I006's review, theory note and
report (read-only copies), the reviewer's scripts R2 and R3, the assessments
of I003, I005 and I006, and the ledger entries the brief names. No script of
this iteration had been run when this was written. Where an expectation
rests on an argument, the argument is given, so that a reader can tell a
guess from a deduction.

Wording (D015, KL01, KL07). One temperature. The fuel is the external feed.
Uptake of substrate stands in for free energy. Total uptake never exceeds
the feed. Every "value" below is a share of a supply fixed from outside, or
persistence (a long-run growth rate of capacity at the prevailing stock). No
net gain is claimed.

Scope. Heredity is assumed throughout: a design is a kind of unit that makes
more units of its own kind out of what it takes up. Forecasts are supplied
(rule 7 is not met): the forecasting designs' rule refers to a forecast of
the feed. Nothing here is evidence that prediction arises.

## System

### The stock (I003's framework, in continuous time as in the review of I006)

One well-mixed stock U >= 0 with an external feed F(t) >= 0 that nothing
acts on, first-order decay at rate mu (the carry-over), and mass-action
uptake by every design present:

    dU/dt = F(t) - mu U - U sum_i phi_i K_i.

### A design

A design i is a population of identical units of size s_i. It holds two
non-negative amounts: **capacity** K_i (the units' working structure, which
takes up substrate) and a **reserve** S_i (material taken up and not yet
built into capacity).

    dS_i/dt = phi_i K_i U - rho m_i(t) S_i - delta_i S_i,
    dK_i/dt = eta rho m_i(t) S_i - (lambda_i + kappa_i) K_i.

eta is the yield of capacity per unit of reserve built; rho is the rate at
which reserve is built into capacity when nothing is withheld; delta_i is
the rate at which the reserve leaks; lambda_i is the specific loss rate of
capacity; kappa_i is a cost of memory (below); m_i(t) >= 0 is the design's
only decision: how fast it builds. m = 1 always is a design with **no
forecast**: it builds out of what it takes up, as arrival allows. Nothing is
set per design except its size and its decision rule: lambda_i, phi_i,
delta_i and kappa_i follow from size by stated laws.

Mass budget, checked in every simulation: feed = change of stock + decay +
uptake; uptake = change of reserve + leak + built; built x eta + change of
capacity accounted against loss. Stocks, reserves and capacities are
non-negative by the form of the integrator (exact exponential updates within
a step).

**The lead follows from turnover and is not assigned.** A unit of capacity
built at t is still in use at t + x with probability exp(-lambda x). The
supply a commitment meets is the future stock weighted by lambda
exp(-lambda x): the commitment kernel of I006 with mean lead T = 1/lambda,
the **turnover time**.

Numbered assumptions that will be varied (constraint 2):

- **A1, the loss law.** How the specific loss rate depends on unit size.
  - L1, proportional to capacity: lambda(s) = lambda0.
  - L2, through a surface: lambda(s) = lambda0 s^(-1/3).
  - L3, through a surface plus a hazard that destroys whole units at a rate
    that does not depend on their size: lambda(s) = lambda_h + lambda0
    s^(-1/3). Physical motivation: erosion at a boundary plus disturbance
    from outside (burial, washout, collision). The turnover time then cannot
    exceed 1/lambda_h.
  - L4 (variant, run if time allows): lambda(s) = lambda0 s^(-1/4), the
    quarter-power rule for biological times.
- **A2, the cost of durability.** The geometry that lowers loss lowers
  uptake: phi(s) = phi0 s^(-beta), beta in {0, 0.15, 0.25, 1/3, 0.45}.
  beta = 0 is no cost; beta = 1/3 is uptake through the same surface as
  loss. (A cost on yield, eta(s) = eta0 s^(-beta), enters the break-even
  stock in the same way and will be run in one case as a variant.)
- **A3, the reserve's leak.** (i) delta fixed for every size, delta in
  {0.003, 0.01, 0.03, 0.1}; (ii) the reserve leaks through the unit's own
  surface, delta_i = epsilon lambda(s_i), epsilon in {0.03, 0.1, 0.3}.
- **A4, the cost of memory.** A design that modulates m on any signal pays
  an added specific loss kappa(s) = c_m s^(xi - 1). xi = 0 is a cost per
  unit that does not scale with size (the assumption X23 warns about); xi =
  1 is a cost proportional to capacity; xi = 2/3 a cost through the surface.
  c_m is reported as the largest cost a design can bear, so no value of c_m
  is chosen by hand.
- **A5, the forecast is of the feed, exact, and used with a free strength.**
  m_i = max(0, 1 + g_i z_i(t)), with z_i a standardised signal and g_i a
  strength that is scanned (and inherited in question 4).

### Decision rules (classes of design)

- **N**, no forecast: m = 1.
- **R**, reacting: z = the present value of the (log) feed's deviation.
- **F**, forecasting at its own lead: z = the conditional mean, given the
  full present state of the feed, of the future log-feed weighted by the
  design's own kernel lambda_i exp(-lambda_i x), standardised.
- **Matched removal** (the ablation for value): the same rule fed the same
  functional of an **independent** feed with the same law. Same variance of
  m, same activity, same costs. Value = long-run growth rate with the true
  signal minus growth rate with the independent one.

### Supplies

The feed is F(t) = Fbar exp(sigma x(t) - sigma^2/2), x a stationary Gaussian
process of unit variance, sigma in {0.1, 0.3, 0.6}.

- **S1, one timescale**: x is a first-order (Ornstein-Uhlenbeck) process,
  tau_c in {10, 100}.
- **S2, several timescales**: x is a sum of independent first-order
  components; main case two, tau = 3 and 100 with variance shares (0.5,
  0.5); variant (0.2, 0.8) and (0.8, 0.2).
- **S3, long memory over a stated range**: a sum of first-order components
  with timescales spaced by half-decades from 1 to 1000 (or 3000 if run
  length allows) and shares proportional to tau^(2d - 1), d in {0.2, 0.4},
  so that the autocorrelation falls as lag^(2d-1) inside the range. This is
  a truncated power law; it will be called long memory only inside the
  range.

For every supply the three information quantities are exact (Gaussian,
exogenous): with c_ij = lambda_i / (lambda_i + 1/tau_j) and shares w_j, the
kernel-weighted future log-feed J_i has variance sum_j w_j c_ij; the full
state forecasts the fraction P_i = sum_j w_j c_ij^2 / sum_j w_j c_ij of it
(**available at the lead**: -(1/2) ln(1 - P_i) nats); the present value
alone the fraction rho_i^2 = sum_j w_j c_ij (**held by a reacting design**:
-(1/2) ln(1 - rho_i^2) nats... of the correlation with J_i, squared
correlation rho_i^2 = (sum_j w_j c_ij)^2 / sum_j w_j c_ij); the **valued**
part is measured by matched removal in the nonlinear simulation.
(Correction made while writing: the squared correlation of the present value
with J_i is (sum_j w_j c_ij)^2 divided by Var(J_i) = sum_j w_j c_ij, which
is sum_j w_j c_ij. Both forms above say the same thing.)

### Fixed constants and ranges

mu = 0.1, Fbar = 1 (undisturbed stock 10), eta = 0.5, phi0 = 0.1, rho = 1
(varied to 0.3 and 3 in one robustness scan), lambda0 = 0.2, lambda_h in
{0.01, 0.03}. Sizes s^(1/3) in {1, 2, 4, 8, 16, 32, 64}, so that under L2
the turnover time runs 5, 10, 20, 40, 80, 160, 320. Forecast strength g in
{0, 0.25, 0.5, 1, 2, 4}. Time step 0.5 with exact exponential updates; the
headline numbers are repeated at 0.25. Run lengths at least 200 times the
longest timescale in the case, split into blocks for standard errors; value
by matched removal uses the same feed for both arms.

## Observation

- Subsystem: a design (a population of units of one size and one rule).
  Environment: the stock and the feed.
- Future to be predicted: the feed weighted by the design's own kernel.
- Persistence: a design **persists** in a community if its long-run growth
  rate when rare, on the stock as the community leaves it, is positive by
  more than three standard errors; two designs **coexist** if each invades
  the other's monoculture (mutual invasibility), confirmed in one joint run.
- Information: exact Gaussian formulas above. No estimator of information is
  used on any simulated non-Gaussian quantity.
- Environment's side: the stock's mean, variance and spectrum-by-timescale
  (variance of block means) under each resident, since that is where what
  one design did is left for another.

## Reproduction first (required before anything else)

From my own code, not the reviewer's: (a) under loss through a surface the
turnover time rises with what is secured (the review: 22 to 296 as the mean
feed rises from 0.4 to 64, in the builder whose own size is the dynamic
variable); (b) under heredity the more durable of two designs displaces the
other at the difference of loss rates under four feeds (0.04502 against
0.04500); (c) lead times forecastable fraction against lead, bounded for
one timescale and rising as lead^(2d) for long memory (slopes 0.4, 0.6, 0.8).
A mismatch beyond the reviewer's printed precision is reported as such.

## Prediction

**E1, baseline (question 1).** Argument: with m = 1 and rho much larger than
lambda a design is close to a one-compartment consumer whose growth rate is
linear in the stock. For such consumers the long-run growth rate is the
time-average, the persisting design holds the mean stock at its break-even
U*(s) = lambda(s) (rho + delta) / (eta rho phi(s)), and the design with the
lowest U* excludes the rest whatever the feed does. This is the
minimum-resource rule and its known extension to fluctuating supply with
linear responses; it is not new.
- L1: U* rises with size if beta > 0 (smallest wins) and is the same for all
  sizes at beta = 0 (neutral).
- L2: largest wins for beta < 1/3, smallest for beta > 1/3, neutral in U* at
  beta = 1/3. **With no cost of durability nothing limits it** (as the
  review found); with the cost, a power law against a power law gives a
  corner, not an interior optimum.
- L3: an interior optimum at s*^(1/3) = lambda0 (1/3 - beta) / (beta
  lambda_h) for 0 < beta < 1/3: the hazard is what limits durability.
- Fluctuations enter only through the two-stage delay (reserve, then
  capacity): the growth rate at a constant stock is concave in the stock, so
  slow fluctuations cost a fast design more than a durable one. Expected
  size of this correction to the break-even mean stock: under 5 per cent at
  sigma = 0.3, and smaller for larger designs (the buffering that comes with
  size).
- **No pair of no-forecast designs coexists** under any loss law or supply.
Contradicted by: any pair with mutual invasibility beyond three standard
errors; or a winner that is not the design of lowest U* where the U* differ
by more than 5 per cent; or a correction that is larger for the more durable
design.

**E2, what a forecast changes (question 2).**
- (a) For S1 the rule F is the rule R identically (P27). This is an identity
  and will not be offered as a check.
- (b) **Proved on paper before any run**: if a design's capacity is at least
  as durable as its reserve (lambda_i + kappa_i <= delta_i), building at
  once is at least as good as waiting along every path of the stock, so no
  signal has value for the timing of building. Under A3(i) this makes
  forecasts worthless to every design larger than the size at which lambda(s)
  = delta. The simulation must show value indistinguishable from zero or
  negative there; a positive value beyond three standard errors contradicts
  the proof or the code.
- (c) Per unit of capacity, the value by matched removal to a lone forecaster
  of a given size among no-forecast residents of the same size is positive
  for lambda > delta, is largest where the turnover time is below the
  supply's timescale, and falls with size beyond it. Expected: value at T =
  16 tau_c below a tenth of value at T = tau_c / 2 under S1 and A3(ii).
  Contradicted by a value per unit of capacity that rises with size across
  the range under S1.
- (d) Under S2 with the turnover time between the two timescales, F is
  worth more than R: ratio above 1.2 at equal shares. Contradicted by a
  ratio below 1.05.
- (e) Under S3 the value per turnover falls with size more slowly than under
  S1, and more slowly at d = 0.4 than at d = 0.2.
- (f) **Does a forecast decide persistence of a long-lead design?**
  Expected: not in general. A forecast can make persist only a design whose
  break-even stock exceeds the best competitor's by less than its fractional
  forecast value, expected to be at most 5 to 15 per cent at sigma = 0.3 to
  0.6; and when the superior competitor at the mean is the **faster** design
  (beta > 1/3 under L2), its own numerical response holds the stock level on
  every timescale longer than its response time, leaving a long-lead
  challenger nothing forecastable at its lead. So I expect the cases where a
  forecast flips an outcome to be those where the forecaster is the
  **shorter-lead, less durable** design living beside a durable one of lower
  break-even stock. Contradicted by: any case in the grid where a long-lead
  design that is inferior at the mean persists with F and not with N or R
  against a shorter-lead resident.
- (g) Absolute terms: for a monoculture that already secures more than 90
  per cent of the feed, the forecast changes the share secured by under 1
  per cent of the feed. Net of memory cost: the largest bearable c_m is
  value times s^(1 - xi); at xi = 0 it rises with size wherever value per
  unit of capacity falls more slowly than 1/s, at xi = 1 it falls with size.
  That sign change is the content of X23 and will be reported as a
  dependence on A4, not as a finding about scale.

**E3, who keeps the value (question 3).**
- (a) A crowd of one size that all hold the forecast: the value by matched
  removal to a member falls as the crowd's strength g rises and the strength
  that cannot be invaded leaves a member's marginal value near zero (P22).
- (b) With a fast and a slow design both forecasting: where the fast design
  is resident its numerical response removes the stock's structure at the
  slow design's lead, and the slow design's forecast is worth under a
  quarter of what it is worth without the fast; where the slow is resident
  the fast design's forecast keeps over three quarters of its lone value.
  The erasure does not need the fast design to forecast: a no-forecast fast
  resident does it too.
- (c) Grading by lead persists only as a durable design with the lower
  break-even stock (needing no forecast) beside a faster design that lives
  on the variance the durable one leaves and needs a signal to do so:
  mutual invasibility in a band of break-even ratios between 1 and 1 plus
  the fast design's fractional value. This is the gleaner and opportunist
  trade-off with the storage effect, with the reserve as the buffered stage.
  Contradicted by: coexistence of two no-forecast designs; coexistence in
  which the long-lead design is the one that needs the signal; or no
  coexistence anywhere in the grid.

**E4, the loop (question 4).** Lineages with heritable size class and
heritable forecast strength, replaced one at a time (a lineage that falls
below a small fraction of the mean is replaced by half of a lineage drawn in
proportion to capacity, with variation of one class up or down in each
trait); shadow traits inherited through the same births
(`lib/frontier_null.py`); the ablation is the same population with every
forecast replaced by its matched removal.
- Under L2 with beta < 1/3 size rises to the ceiling with and without
  forecasts: a baseline pressure, not a loop.
- Under L3 with 0 < beta < 1/3 size settles near the minimum of U*; with
  forecasts available the mean size is not larger than in the ablation
  (forecasts favour the short-lead end) unless xi = 0 and c_m is near the
  bearable limit.
- Forecast strength ranks above its shadows among short-lead designs and
  not among long-lead ones. The information held by the largest persistent
  designs (exact, at their own lead) falls with their size under S1.
- So I expect **no loop of the conjectured kind in this class**: what stops
  it is, in order, the supply's predictability at the lead, the durability
  of capacity relative to the reserve, and the fixed supply.
Contradicted by: mean size with forecasts above the ablation's by more than
the spread across runs under xi = 1 (a cost of memory that scales with
capacity), together with forecast strength ranking above its shadows in the
largest size classes. If that happens the loop is supported in this class
and will be reported so.

If the budget runs short, question 4 is the one to be cut, and the report
will say what remains.

## Ablation

Matched removal as defined above for every value. For question 4 the whole
population denied forecasts (same costs, same variation, same history of the
feed).

## What would count against

Listed under each expectation. In addition: a mass-budget residual above
1e-9 of the feed; a headline number that moves by more than 10 per cent when
the time step is halved; a result that holds in under half of the
pre-registered range will be reported as holding in that fraction, not as a
result.

## Check on built-in answers

- The decision is the timing of building, the only decision a builder with a
  reserve has. It was chosen because it is the decision whose consequences
  last one turnover time, which is what ties the lead to size without
  assigning it. It builds in a known answer: this is the structure of the
  seed-bank and germination-cue models of life-history theory (reserve =
  dormant stage, building = germination, forecast = cue), so the storage
  effect and the fitness value of a cue are expected to reappear and must be
  credited, not rediscovered.
- A different decision (for example, how hard to work existing capacity, or
  which of two kinds of capacity to build) could give durable designs a use
  for forecasts that timing does not. That is the nearest class not covered
  and will be said.
- Set by hand: mu, Fbar, eta, phi0, lambda0 (units and one viability
  margin: the smallest design's return number is eta phi0 (Fbar/mu) /
  lambda0 = 2.5); the size grid; rho. Varied: everything in A1 to A5, sigma,
  the supply family and its timescales.
- The forecast is of the feed, not of the stock the design will meet. With
  competitors acting on the stock these differ. The strength g is free in
  sign and size for that reason, and the report will say where a feed
  forecast is the wrong thing to hold.
