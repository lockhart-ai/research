# Durability, lead and forecasting under competition

Bears on: Q3.3 (is there a loop through scale and lead), Q1.2 (where
anticipation and not reaction is needed for persistence), Q1.4 (what a
forecast's return can sustain) and Q5 (a ceiling on what any forecast can
add). Written for iteration I009 on 2026-12-18, after its pre-registration
(commit 9ad86bf). No principle IDs; those are assigned at assessment.

Each statement carries one of five labels. **Proved**: follows from the
numbered assumptions by the argument given. **Derived under an
approximation**: the approximation is named. **Computed**: an exact
evaluation of a stated formula. **From simulation**: a nonlinear,
mass-conserving run with non-negative stocks, reserves and capacities, over
a stated range. **Restated**: known theory, with its source. Scripts are in
`iterations/I009-durability-lead-forecast/checks/`; the report gives the
numbers.

**What kind of result this is (rule 7).** Heredity is assumed throughout:
a design is a kind of unit that makes more of its own kind. Forecasts are
supplied: the reacting and forecasting designs' rule refers to a signal
computed from the feed. Nothing here is evidence that prediction arises.

**Wording (D015, KL01, KL07).** One temperature. The fuel is the external
feed; uptake of substrate stands in for free energy. Total uptake never
exceeds the feed. "Value" and "advantage" always mean a change in a
design's long-run growth rate at the stock the community leaves, that is,
persistence and a share of a fixed supply. No net gain is claimed.

## 0. Setting and assumptions

1. **A stock.** One well-mixed stock U >= 0 with an exogenous feed F(t),
   decay at rate mu (the carry-over) and mass-action uptake:
   dU/dt = F - mu U - U sum_i phi_i K_i. (I003's framework in continuous
   time, as in the review of I006.)
2. **A design** is a population of identical units of size s. It holds
   capacity K (takes up substrate) and a reserve S (taken up, not yet
   built):
   dS/dt = phi K U - rho m(t) S - delta S,
   dK/dt = eta rho m(t) S - lambda K.
   eta: capacity per unit of reserve built. rho: build rate when nothing is
   withheld. delta: leak of the reserve. lambda: specific loss rate of
   capacity. m(t) >= 0: the design's only decision, how fast it builds.
3. **Heredity.** Units make units of their own size; numbers follow return.
   Because the equations are linear in (S, K) for a given stock, a design's
   long-run growth rate when rare on a given stock is well defined (the
   invasion rate), and a design that holds the stock has growth rate zero.
4. **Loss law (varied).** lambda depends on unit size only. L1: lambda =
   lambda0. L2 (surface): lambda0 s^(-1/3). L3 (surface plus a hazard to
   whole units): lambda_h + lambda0 s^(-1/3). L4 (quarter power): lambda0
   s^(-1/4).
5. **The lead is the turnover time.** Capacity built at t is in use at t + x
   with probability exp(-lambda x). T = 1/lambda is both the turnover time
   and the mean lead of a commitment. It is not assigned; it follows from
   size through assumption 4.
6. **Cost of durability (varied).** phi(s) = phi0 s^(-beta): the geometry
   that lowers loss lowers uptake. beta = 0 none; beta = 1/3 uptake through
   the same surface as loss.
7. **Leak of the reserve (varied).** Either one rate for all sizes, or
   through the unit's own surface, delta = epsilon lambda(s).
8. **Cost of memory (varied).** A design that uses any signal has loss rate
   lambda + kappa, kappa = c_m s^(xi - 1). xi = 0: a cost per unit that does
   not scale with size. xi = 1: a cost per unit of capacity.
9. **Supplies.** F = Fbar exp(sigma x - sigma^2/2), x a unit-variance
   Gaussian process: one first-order component (S1), two (S2, timescales 3
   and 100), or six spaced by half-decades from 1 to 316 with shares
   proportional to tau^(2d-1) (S3; a power-law autocorrelation inside that
   range only).
10. **Rules.** N: m = 1 (no forecast; builds as arrival allows). R: m =
    max(0, 1 + g z), z the present log-feed. F: the same with z the
    conditional mean, from the feed's full state, of the future log-feed
    weighted by the design's own kernel lambda exp(-lambda x). Strength g is
    free. Supplied predictors, exact.
11. **Matched removal.** The same rule fed the same functional of an
    independent feed with the same law.
12. **Mass action is linear in the stock**, and capacity cannot be turned
    back into reserve (a commitment is irreversible; it ends only by loss).

Three information quantities are kept apart. **Available at the lead**: the
fraction P of the variance of the kernel-weighted future log-feed that the
feed's full state forecasts, P = sum_j w_j c_j^2 / sum_j w_j c_j with c_j =
lambda / (lambda + 1/tau_j), and A = -(1/2) ln(1 - P) nats (exact). **Held**:
by rule F the same; by rule R the squared correlation of the present value
with that target, sum_j w_j c_j. **Valued**: growth-rate differences from
simulation, in two forms that must not be merged (Result 3c).

## 1. Result 1: the baseline with no forecast (question 1)

**1a. The lowest break-even stock wins (restated; proved for the limit of
immediate building).** At a constant stock a no-forecast design grows at the
dominant eigenvalue of [[-(rho + delta), phi U], [eta rho, -lambda]], which
is zero at

    U*(s) = lambda(s) (rho + delta) / (eta rho phi(s)).                          (1.1)

For rho large against lambda the design is a one-compartment consumer with
d ln K/dt = eta phi U - lambda, its long-run growth rate is eta phi <U> -
lambda for any stock path, a monoculture holds the mean stock at U*, and
any design with a higher U* declines in it. So one design remains, the one
with the lowest U*, **whatever the feed does**. This is the minimum-resource
rule and its extension to fluctuating supply for responses linear in the
resource (Levin 1970 and Armstrong and McGehee 1980, appendix B, tool
summary; Tilman 1982, not read). It is the review's R2 part D.

**1b. Fluctuations enter only through the delay between uptake and
capacity (derived to second order in the stock's fluctuation, slow
limit).** For finite rho the growth rate at a constant stock is concave in
the stock, r'' / r' = -2 eta rho phi / (rho + delta + lambda)^2 at U*, so a
slowly fluctuating stock raises the mean a monoculture needs by

    Delta U / U* = [lambda (rho + delta) / (rho + delta + lambda)^2] cv_U^2.     (1.2)

The bracket is at most 1/4, falls as lambda/rho for durable designs, and is
the buffering that comes with a slow turnover (restated: the variance cost
of a stochastic growth rate scales as the inverse square of generation
time; Tuljapurkar, Gaillard and Coulson 2009, tool summary).

**1c. What limits durability (computed from (1.1)).**

| Loss law | U*(s) proportional to | Outcome |
| --- | --- | --- |
| L1 | s^beta | the smallest wins for beta > 0; neutral at beta = 0 |
| L2 | s^(beta - 1/3) | the largest wins for beta < 1/3, the smallest for beta > 1/3: a corner |
| L4 | s^(beta - 1/4) | the same with 1/4 |
| L3 | (lambda_h + lambda0 s^(-1/3)) s^beta | an interior best size s^(1/3) = lambda0 (1/3 - beta) / (beta lambda_h) for 0 < beta < 1/3 |

With no cost of durability nothing limits it (the review's finding). A cost
that is a power of size against a loss that is a power of size gives a
corner. An interior best size needs a part of the loss that does not fall
with size; a hazard to whole units is the simplest.

**1d. No two no-forecast designs coexist (restated).** Both respond
linearly (or, with the delay, concavely and nearly identically) to one
limiting stock.

Check: `check_C1_baseline.py` (run at rho = 1, as pre-registered, and at
rho = 5).

## 2. Result 2: when timing can matter at all (question 2)

The only decision is when to build. Write w = S + K/eta for a design's
wealth in units of reserve and p = (K/eta)/w for the fraction of it held as
capacity. From assumption 2, for any rule m(t) and any information,

    d ln w / dt = p (eta phi U - lambda) - (1 - p) delta.                        (2.1)

Capacity earns eta phi U - lambda per unit of wealth; the reserve earns
-delta.

**2a. A ceiling on what any rule can secure (proved).** Since 0 <= p <= 1,

    r(any rule, any information)  <=  C  =  < max(eta phi U - lambda, -delta) >,   (2.2)

the time average taken on the stock as the community leaves it. A design
that builds at once has r_once = eta phi <U> - lambda. So

    advantage of any signal over building at once  <=  < (lambda - delta - eta phi U)^+ >.   (2.3)

The ceiling is a property of the stock's distribution and of the two loss
rates. No quantity of information enters it. It is the value of being able
to stand aside while capacity would earn less than the reserve loses.

**2b. A design at least as durable as its reserve has no use for a forecast
of when to build (proved; corollary of (2.3)).** If lambda <= delta the
right side of (2.3) is zero. Under a leak that is the same for every size
this removes forecasts from every design larger than the size at which
lambda(s) = delta: durability replaces anticipation.

**2c. Matched removal and advantage over no forecast are different
quantities, and only the second bears on persistence (argued; shown in
simulation).** A rule that withholds building loses less when it withholds
at the right times than at random times, so its value by matched removal is
positive; it can still do worse than not withholding at all. In the proved
case 2b this is forced: every rule loses to building at once, and matched
removal is still positive in about a third of entries. So two numbers are
reported throughout: **value by matched removal** (what the correlation is
worth to that rule) and **advantage over no forecast** (what the rule with
its signal adds over the same design without one).

**2d. A necessary condition for persistence with any forecast (proved).** A
unit of reserve built at t returns, over the life of the capacity it makes,
(eta phi / lambda) J(t) units of reserve, where

    J(t) = int_0^inf lambda exp(-lambda x) U(t + x) dx                           (2.4)

is the stock averaged over the design's own turnover kernel. If
(eta phi / lambda) J(t) <= q < 1 at all times, every unit built returns less
than itself, total uptake over all later time is at most the starting
wealth over (1 - q), and the design cannot grow whatever it knows. So **a
design can be made to persist by a forecast only if the stock, averaged
over the design's own turnover time, sometimes exceeds its break-even
stock lambda / (eta phi)**. For a long-lead design that average is a long
one. What is left in it is the stock's fluctuation on timescales longer
than the lead.

Checks: `check_C2_value.py` part (b) for 2b and 2c; `check_C5_ceiling.py`
for (2.2).

## 3. Result 3: what a resident leaves in the stock (questions 2 and 3)

**3a. A resident's numerical response removes the stock's slow structure
(derived by linearisation: small fluctuations, a stock that relaxes fast
against the resident, one-compartment resident).** Let theta be the share
of the feed the resident secures, f and u the log-deviations of feed and
stock, k that of the resident's capacity. Then u = f - theta k and dk/dt =
lambda u, so

    du/dt = df/dt - lambda theta u:     |u/f|^2 = omega^2 / (omega^2 + (lambda theta)^2).   (3.1)

The stock is the feed passed through a high-pass filter whose corner is the
resident's response rate lambda theta. A feed component with timescale tau
keeps the fraction

    Var(u) / Var(f) = T' / (T' + tau),      T' = T / theta,                      (3.2)

of its log-variance in the stock. The rest is in the resident's abundance.
No forecast is involved: this is consumer regulation (restated in
substance; the closed form (3.2) is elementary).

**3b. What a rare design of lead T_i finds at its own lead (derived, same
approximation).** The variance of the kernel-averaged stock (2.4), relative
to the mean, for a feed component of rate kappa = 1/tau under a resident of
response rate a = lambda_res theta, is

    Var(J_i) = sigma^2 kappa lambda_i^2 / [(kappa + a)(a + lambda_i)(lambda_i + kappa)].   (3.3)

Against the same quantity with no resident response (a = 0), which is
sigma^2 lambda_i / (lambda_i + kappa), the resident leaves the fraction

    kappa lambda_i / [(kappa + a)(a + lambda_i)].                                 (3.4)

A resident much faster than both the feed component and the rare design (a
large) leaves kappa lambda_i / a^2: almost nothing. A resident much slower
than both leaves everything. So by 2d: **a faster resident removes what a
slower challenger would need; a slower resident leaves a faster challenger
all of it.** This is I006's privacy by timing obtained without any crowd of
forecasters, from turnover alone, and it gives the direction in which value
moves: toward the shorter lead.

**3c. Consequence for the conjecture (argued from 2d, 3b; the widths are
from simulation).** A long-lead design that is inferior at the mean to a
shorter-lead resident meets a stock whose long averages move little (3.4),
so by 2d a forecast can rescue it only if its break-even stock is close to
the resident's. A shorter-lead design beside a more durable resident meets
nearly the whole of the feed's variation at its own lead, and can be
rescued across a wider gap. A long-lead design that is superior at the mean
needs no forecast (1a). I first wrote here that the inferior long-lead
design "cannot be rescued by any forecast". That was an over-reading of
(3.4), which leaves a small fraction and not zero, and `check_C7_oracle.py`
contradicts it: with a forecast of the stock such designs are rescued at
gaps up to 4 per cent of break-even stock (0 of 75 cases above), against 10
to 20 per cent for shorter-lead designs.

Checks: `check_C3b_who_keeps.py` part D1 for (3.2); `check_C3_competition.py`
for 3c.

## 4. Result 4: forecasts under competition (questions 2 and 3; from simulation)

Stated in the report with ranges; the structure is:

- A forecast's advantage over no forecast is a few per cent of a turnover
  at most, so it decides persistence only between designs whose break-even
  stocks are within a few per cent (the "band").
- Inside the band, a signal can turn failure into persistence for designs
  on either side of the resident, but the band is several times wider for
  the shorter-lead design, and at every gap more of them are rescued. Some
  need the forecast and fail with the present value alone: that is where
  anticipation, and not reaction, is necessary for persistence, and it
  occurs mostly, not only, for the faster design.
- What is worth forecasting is the stock. Signals taken from the stock
  rescue several times as many designs as the feed signals do (32 and 52
  against 6 and 6 of 108 shorter-lead cases).
- The feed forecast at a design's own lead is not a forecast of the stock
  it will meet: among its own size, the resident's numerical response has
  removed from the stock the slow components that the forecast weights most
  (3.1). There the present value can be worth more than the forecast.
- In a crowd that all use the signal a member's value by matched removal is
  below a lone user's, and strong use is worse than none (P22 with a
  numerical response).
- Mutual invasibility (coexistence) occurs only with a signal. With feed
  signals and the first grid, in every pair in which no member's rule is
  worse than none the more durable member has the lower mean stock (the
  reverse arrangement, a slower reader of the stock with the higher
  break-even beside a faster design without a signal, was found later in a
  joint run, and at a smaller gap the slower reader took the whole stock):
  the
  gleaner and opportunist arrangement, with the reserve as the buffered
  stage (the storage effect; Chesson) and information supplying the
  nonlinearity that mass action lacks.

## 5. Result 5: the cost of memory and scale (question 2; computed from the simulated values)

To first order a signal pays while kappa is below what it adds. The largest
bearable c_m is that amount times s^(1 - xi) (tabulated from the value by
matched removal, an upper estimate). The advantage per unit of capacity falls with
size (it is at most a few per cent of lambda, and lambda falls with size).
At xi = 0 the factor s more than makes up for it, and the bearable cost
rises steeply with size; at xi = 1 it falls with size; at xi = 2/3 it is
roughly flat. Whether memory is "cheaper for the large" is therefore the
assumption xi and nothing else (X23).

## 6. Result 6: the loop (question 4; from simulation)

With size and forecast strength heritable, compared with the same
population denied forecasts and with shadow traits: stated in the report.
The structure expected from Results 1 to 3, and found: where a larger size
wins at the mean, it wins with and without forecasts and the forecast does
not change the size reached; where sizes are neutral at the mean, forecasts
move the population toward the shorter-lead end, where more is forecastable
and the more durable leave more to be used; a better signal (the present
stock) moves it further the same way. Larger, slower designs hold less
predictive information at their own lead, not more. One exception was
found by looking for it: if memory costs a fixed amount per unit that the
smallest design cannot bear, and the next size is inferior at the mean by
only a few per cent, the reader displaces the non-reader (3c) and the
population ends one size step larger with the signal than without. Beyond
that step both neighbours read and the faster wins, so it does not repeat.

## 7. The class covered, and the nearest class not covered

Covered: designs that differ in unit size on **one well-mixed stock** with
**mass-action uptake linear in the stock**; loss a function of unit size
(L1 to L4); a cost of durability on uptake; one decision, **the timing of
irreversible building out of a leaking reserve**; supplied, exact
forecasts of the **feed**; heredity; feeds with one, two or six first-order
components at amplitudes up to 0.6 in the log.

Not covered, nearest first.

1. **Another decision.** How hard to work existing capacity, which of two
   kinds of capacity to build, or when to reproduce. (2.2) is a ceiling for
   the timing of building only. A durable design may have a use for a
   forecast that timing does not give it.
2. **A forecast of the stock at a lead, held by designs that act on the
   stock** (tried here only for rare designs, with an oracle, and for
   whole populations with the present stock), or a forecast of
   competitors.
3. **Uptake that saturates in the stock**, where two no-forecast designs
   can already coexist (relative nonlinearity) and the baseline changes.
4. **Size as the dynamic variable of one builder** (the review's R2 part
   C), with a threshold below which a builder collapses. There a forecast
   could matter for survival of the individual, which a population of units
   under heredity does not capture.
5. **A supply with structure only at timescales the fast cannot hold a
   reserve across**, together with a store whose lifetime grows faster than
   turnover with size.
6. **Space.** A resident's numerical response equalises the stock only
   where the resident is. With transport at finite speed a fast design
   cannot erase what has not reached it, and a large one spans more of the
   medium; (3.4) would acquire a dependence on distance. That is where a
   tie between scale and forecast value could reappear, and nothing here
   speaks to it.

## 8. Where it stops

- (2.2) is proved; how close a supplied forecast comes to it is measured
  only for the two strengths and two signal types run (median 13 per cent
  of the ceiling, at most 57).
- Advantage over no forecast includes what a design gains by withholding
  as such when the stock is below its break-even on average. Persistence
  is therefore judged by three conditions together: fails with no
  forecast, invades with the signal, fails with the matched removal.
- (3.1) to (3.4) are linearisations for a one-compartment resident; checked
  in simulation at sigma = 0.3 for one timescale.
- The loop simulation hands capacity from a replaced lineage to its
  successor and counts it as the successor's kind; this speeds replacement
  and is the same in both arms.
- No result is physics alone; no result concerns self-organised prediction.
