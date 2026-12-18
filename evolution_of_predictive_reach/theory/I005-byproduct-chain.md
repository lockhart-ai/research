# A chain of by-products: memory, value, and what steep uptake upstream does to both

Bears on: Q3.1 (what could supply a sequence of opportunities), Q3.2 (can
exploitation make prediction more valuable for a later system), Q4.1 (a
frontier that moves while most stay simple). Written for iteration I005 on
2026-12-18, after its pre-registration (commit 6a40672). No principle IDs;
those are assigned at assessment.

**Revised after the independent review** (`iterations/I005-byproduct-chain/
review.md`, commit 0bf6691). The review's verdicts are accepted. Its eleven
required changes are applied here and in the report. In particular the
exclusion stated in the first version of section 5 is **withdrawn**. Where a
figure comes from the reviewer's scripts (`review/R0` to `R6`) it is marked
"reviewer"; I reran four of them in my own code (R2 rows, the R1 scan, R3
part d and the refuge rule of R6) and say where.

Each statement carries one of five words. **Proved**: follows from the
numbered assumptions by the argument given. **Derived under an
approximation**: the approximation is named. **Computed**: an exact
numerical evaluation of the stated model, no closed form. **From
simulation**: the nonlinear model. **Argued**: a reason, not a proof. Each
result names its script in `iterations/I005-byproduct-chain/checks/`.
Section 7 lists which checks could not have failed and are therefore not
evidence.

Scope. This is a derivation about **supplied predictors**: the consumers'
harvest rule refers to a forecast (rule 7 is not met), so nothing here bears
on self-organisation. Results 1 to 3 assume no heredity. Result 4 assumes
that designs follow return (heredity assumed).

Wording (D015, KL01, KL07). One temperature. The fuel at position 1 is the
external feed; the fuel at position j > 1 is the by-product of position
j - 1. The load at each position is whatever its consumers maintain with the
fraction 1 - kappa of their uptake that is not released. Free energy is not
computed; uptake of substrate stands in for it. Summed over the chain,
uptake is at most F e_eff / (1 - gamma) for external mean feed F (symbols
below). That bound is mass balance with kappa < 1: an assumption, not a
finding. Everything a forecast "returns" is a share of a supply fixed from
outside or substrate taken before it decayed.

## 0. Setting and assumptions

Notation follows `theory/I003-ceiling-with-feedback.md`, with a superscript
j for position. Lower-case letters are deviations from means; L is the
one-step lag.

1. **A chain of well-mixed stocks in discrete steps.** Stock before harvest
   U^j_t, uptake H^j_t, retention r0: U^j_{t+1} = r0 (U^j_t - H^j_t) +
   F^j_{t+1}. The chain is a strict line: no branching.
2. **An exogenous external feed.** f^1_{t+1} = a f^1_t + eps_{t+1}, a >= 0,
   eps independent with variance sigma^2, mean feed F. This feed has
   non-negative autocorrelation and finite, non-zero power at zero
   frequency; Results 2a and 2b need both.
3. **Constant-fraction consumers (the KL08 baseline).** Uptake is exactly
   proportional to the stock met, a fixed fraction e (mass action at fixed
   effort Ebar, e = 1 - exp(-Ebar)). Then u^j_{t+1} = c0 u^j_t + f^j_{t+1},
   c0 = r0 (1 - e). This stage is linear.
4. **Forecasting consumers (I003's assumptions 3, 4, 6) with full
   information.** Effort is modulated in proportion to a forecast p of the
   stock, the conditional mean given **the whole chain's state** one step
   before. To first order the residual is (1 - e)(u - g p) and the uptake
   deviation is h = e u + (1 - e) g p, with g >= 0 the aggregate activity.
   g = 0 is assumption 3.
5. **Instantaneous conversion; the consumers themselves hold no state.**
   F^{j+1}_{t+1} = kappa H^j_t, kappa < 1.
6. **Conversion through a pool** with turnover mu: B_{t+1} = (1 - mu) B_t +
   H_t, F^{j+1}_{t+1} = kappa mu B_{t+1}. mu = 1 is assumption 5.
7. **Conversion noise (optional).** Independent Gaussian noise of variance
   nu^2 times the squared mean flux added to each by-product stream. nu = 0
   unless stated.
8. **No return path** from position j + 1 to position j.
9. **Three classes of reader at position j.** Window: the last k values of
   its own stock. Recursive: m numbers updated linearly from its own stock,
   z_t = A z_{t-1} + B u_t, forecast C z_t (a window of m symbols is a
   special case). Upstream: the present values of its own stock and of
   stocks further up, with no memory. The last is reach, not memory.
10. **Value as in I003 Result 4.** The valued part of a reader's uptake per
    unit of its own modulation is phi(Ebar) [Var(own forecast) - theta g
    Var(crowd's forecast)] / (mean stock), found by matched removal (the
    forecast replaced by an independent copy of equal variance, activity and
    cost). First order in fluctuations. It is a share taken from
    co-consumers or from decay.
11. **A constant cost c_m per unit of memory per step**, and I003's convex
    cost of modulation with a fixed coefficient; a reader's design is the
    memory that maximises value minus cost. Heredity assumed.
12. **A least viable uptake** m0 per consumer per step: position j is
    occupied only if mean uptake per consumer there is at least m0 (the
    pre-registered wording, restored). With assumption 17 this is a
    threshold on the position's mean supply, which is how Result 4a uses
    it. Heredity assumed.
13. **The same e, r0, kappa, mu at every position.**
14. **Commitment one step ahead** (I003's assumption 4), unless a longer lead
    is stated. Added after the pre-registration.
15. **The reader's own position is constant-fraction** when the reader is a
    lone forecaster. Added after the pre-registration.
16. **The own record is read exactly.** Unnumbered in the first version
    (review, hidden assumption 1).
17. **A fixed number of consumers at each position, whatever the supply.**
    The fraction taken, e, does not depend on F. Unnumbered in the first
    version (review, hidden assumption 7). It sits badly with the heredity
    that Result 4 assumes: if numbers followed return the stock would be
    pinned.

Derived constants: e_eff = e / (1 - c0), the fraction of a stock's supply
that is eventually taken; gamma = kappa e_eff < 1, the mean flux passed per
stage. Mean supply at position j is F gamma^(j-1) at a fixed mean harvested
fraction.

Three quantities kept apart, as in I003: **available** (what the whole
chain's past holds about the next stock at j), **held** (by a reader of a
stated class), **valued** (assumption 10; proportional to forecast
variance, not to information). "Share" below means share of the forecast
variance obtainable from the whole own record.

## 1. Result 1: memory needed, three ways (question 1)

**1a. Order (proved under 1, 2 with a > 0, 3, 5, 13, 16, nu = 0).** In the
baseline chain

    (1 - c0 L)^j (1 - a L) u^j_t = (kappa e)^(j-1) eps_{t-j+1}.          (1.1)

Proof: each stage multiplies its supply by kappa e L / (1 - c0 L). So stock
j is an autoregression of order exactly j + 1 in its own record, and its
last partial autocorrelation is (-1)^j a c0^j. The innovation is independent
of the stock's past for any innovation law. A window reader needs j + 1
symbols and gains nothing from more. With unequal parameters the order is
unchanged (reviewer, R1 part f).

*What sets the order.* One per state variable with carry-over that the
supply has passed through, plus one for the feed if a > 0. Carry-over only:
j + 1. Pool only: j. Both: 2j (computed to j = 4; these counts could have
disagreed). With no carry-over and instantaneous conversion a stage is a
pure gain and the order is 1 at every position; that is an identity, not a
control. All of this is linear-systems theory restated, and it is a property
of any cascade of stages that hold state: nothing in it is specific to
by-products.

**1b. Recursive memory (exact requirement proved; shortfall computed, upper
bounds).** The exact predictor is a finite filter with j + 1 taps, so no
recursive reader with fewer than j + 1 numbers reproduces it. Unlike I003,
where three numbers recovered everything at every stage (X20), the hidden
state here has dimension j + 1 and the grading is real for recursive
readers. The first version said a small fixed memory is "nearly enough". That
is true **in value and not in error**:

| Case | Position | Error with 2 numbers / full record | 3 numbers | Share of forecast variance, 2 numbers |
| --- | --- | --- | --- | --- |
| a = 0.5, c0 = 0.63 | 4 | 1.135 | 1.0005 | 0.99983 |
| same | 5 | 1.76 | 1.009 | 0.99985 |
| same | 6 | 4.33 | 1.086 | 0.99990 |
| a = 0.5, c0 = 0.855 | 6 | about 1,200 to 1,350 | 18 to 36 | 0.999998 |
| a = 0.9, c0 = 0.855 (reviewer) | 6 | 12,588 | 361 | 0.999999 |

So in error, and therefore in information held, a recursive memory of fixed
size falls further behind as position, carry-over and the feed's
autocorrelation grow; in forecast variance two numbers capture at least
99.98 per cent in all 18 cases the reviewer scanned (R2). The figures are
least errors found by numerical optimisation from several starts, so they
are upper bounds on the true least error; at c0 = 0.855 two runs of the same
optimiser gave 1,184 and 1,353 (two numbers) and 35.8 and 17.8 (three), which
is why ranges are quoted.

**1c. A reader with reach needs no memory (follows from the model's own
recursion under 1 to 8).** In the baseline u^{j}_{t+1} = c0 u^j_t + kappa e
u^{j-1}_t + noise, so the present values of the own stock and of the stock
one position up give the next stock exactly at nu = 0 and up to the
conversion noise otherwise. The chain's joint state is first-order Markov,
so K02 applies to it. Two limits (review).

- "Worth more than unlimited memory" is a statement about error. In the
  valued quantity, at one-step lead in the baseline, the upstream reader's
  forecast variance exceeds the whole own record's by 5 per cent at position
  2 and 0.003 per cent at position 6. Reach is worth much more at long leads
  (2d) and below a stage of steep uptake (473 against 346 at position 6,
  section 3).
- Below forecasters, seeing stocks is not enough at position 2. The reader I
  computed was also given the forecasters' forecast, which is a state of the
  consumers and not a stock. Without it, relative to the innovation, a
  reader of its own stock, stock 1 and the feed is left with 2.78, 0.07 and
  0.00 at e = 0.1, 0.3, 0.7, and a reader of the two stocks only with 51.3,
  2.94 and 0.04 (reviewer R3 part d; reproduced in `check_Q3` part c). From
  position 3 down the distinction disappears because there the forecast is
  the stock.

**1d. Fresh noise at each stage (computed).** With nu > 0 the own record has
no finite order. With conversion noise of 2 per cent of each stage's mean
flux (feed innovation 10 per cent of the mean feed) the information the whole
own record holds about the next stock stops rising along the chain: 1.31,
1.53, 1.575, 1.579, 1.572 nats at positions 2 to 6, against 1.53, 2.41, 3.33,
4.26, 5.21 without noise. The plateau is at 2.67, 1.57 and about 0.7 nats for
noise of 0.5, 2 and 10 per cent (reviewer, R1). In a separate case (noise
variance 1e-3 against feed innovation variance 1, position 4) the partial
autocorrelations beyond lag 1 are all below 0.11 in size and do not cut off.

Check: `check_Q1_memory.py`. (1.1): 1,200 pairs of parameter set and
position, largest partial autocorrelation beyond lag j + 1 is 1.5e-5. Part
(b2), added after review, gives the first four rows of the table above.

## 2. Result 2: what a forecast is worth along the baseline chain (question 2)

**2a. Relative variance falls as a power of position (proved for a white
feed under 1, 2, 3, 5, 13; asymptote derived by the central-term estimate of
the sum).**

    Var(u^j) / (mean stock)^2 = (sigma/F)^2 (1 - c0^2) (1 + c0)^(-2j)
                                 sum_{k=0}^{j-1} C(j-1, k)^2 c0^(2k)
                              ~  (sigma/F)^2 (1 - c0) / (2 sqrt(pi c0 (j - 1))).   (2.1)

Each stage averages its supply over its own carry-over time; j stages average
over a time that grows as sqrt(j). For an autocorrelated feed the same power
appears once the averaging time exceeds the feed's correlation time
(computed: slope -0.51 at a = 0.5 and -0.35, not yet asymptotic, at a = 0.9,
between positions 20 and 40).

**Three conditions the first version left out (review; the figures in this
paragraph are the reviewer's).**

1. *Uptake exactly proportional to the stock* (assumption 3). Linearising a
   passive stage, slow relative fluctuations are passed on with gain G0 =
   [H' / (1 - r0 (1 - H'))] (mean supply / mean uptake), H' the slope of
   uptake against stock. Proportional uptake gives G0 = 1, so only the
   averaging lowers relative variance and a power law results. Saturating
   uptake gives G0 < 1 and a **geometric** fall: the ratio between successive
   positions settles at 0.58 to 0.59 against G0^2 = 0.62 (R6), and at 0.65 to
   0.72 for a hidden two-state feed (R4 part A). The pre-registration listed
   a geometric decline as counting against E2. Uptake that steepens with the
   stock gives G0 > 1 and relative variance that grows down a chain of
   consumers who forecast nothing (1.24 per stage, R6).
2. *A feed with finite non-zero power at zero frequency* (assumption 2). For
   a spectrum going as frequency^alpha near zero the exponent is -(1 +
   alpha)/2 (R1 part e: -0.20 and -0.05 for long-memory feeds, -1.54 for a
   differenced white feed).
3. *Carry-over that does not shrink down the chain* (assumption 13). With
   c0 falling by 0.6 per stage relative variance levels off at 0.71 of its
   value at position 1 (R1 part f).

**2b. Most of the value is in the first one or two symbols; information held
keeps rising (computed).** The valued quantity is forecast variance. At
one-step lead, over 800 cases (a from 0 to 0.95, e from 0.1 to 0.9, r0 from
0.3 to 0.99, positions 1 to 8) one symbol of the own record captures between
86.4 and 100 per cent of the forecast variance available from the whole own
record (median 97.6; below 95 in 30 per cent of cases, below 90 in 9 per
cent), and two symbols at least 97.8 per cent. The first version's "94.7 to
97.8 per cent" was one parameter set. Information behaves differently: every
symbol up to the order adds to it (at position 6 of the default chain,
symbols 2 to 6 add 1.42, 1.02, 0.61, 0.22 and 0.03 nats), and the total held
from the own record rises from 0.72 nats at position 1 to 5.21 at position 6.

Conditions (review). The rise of information held needs exact reading
(assumption 16) and no conversion noise: read to 1 per cent of the stock's
standard deviation it is 3.49 nats at position 6 in place of 5.21 (reviewer,
R1 part d), and with conversion noise of 2 per cent it stops at 1.57 (1d).
The direction survives; the size does not. The statement about value needs
a feed without negative autocorrelation: for differenced white noise one
symbol captures 0.21, 0.59 and 0.88 at positions 1, 2 and 4 (reviewer, R1
part e). It also does not hold below forecasters with limited memory
(section 3, open case).

**2c. The deepest symbol (proved under the assumptions of 1a).** The forecast
variance added by symbol j + 1 at position j is

    sigma^2 (kappa e)^(2(j-1)) a^2 c0^(2j) / (1 - a^2 c0^(2j)),          (2.2)

which falls by (kappa e c0)^2 per position, faster than the squared supply
(gamma^2). Relative to the squared mean stock its leading term is
(sigma/F)^2 a^2 [c0 (1 - c0)]^(2j), free of F (reviewer's algebra; checked
here by hand).

**2d. The commitment lead changes this (computed; assumption 14 varied).**
With a lead of six steps one symbol captures 86, 65, 49 and 51 per cent at
positions 1, 2, 4 and 6, and four symbols are needed for 98 per cent at
position 6. At a twelve-step lead one, two and four symbols capture 0.20,
0.48 and 0.91 at position 6 (reviewer, R1 part b). A reader of the present
state of the whole chain forecasts 100 per cent of the variance at position
6 at a six-step lead against 91 per cent for the own record with all memory,
and 26 against 15 per cent at position 2. This memory is the passive
chain's: nothing shows it to be created by exploitation.

Check: `check_Q2_value.py`; (2.1) to 2e-14 over 160 cases; (2.2) to six
figures at positions 1 to 7; part (e), added after review, is the 800-case
scan and reproduces the reviewer's range.

## 3. Result 3: a stage that holds its residual fixed (question 3)

The first version read this result as "forecasting upstream removes the
growth of order". That reading does not stand (review). What the algebra
shows is narrower, and it is not about forecasting.

**3a. The stage recursion (follows from the update rule under 1, 4, 5, 8,
nu = 0, for a stock whose supply is a by-product).** Nothing new enters
below position 1, so consumers who know the whole chain's state know the
stock exactly: **the forecast is the stock**, p = u, and

    u^{j+1}_{t+1} = c0 (1 - g) u^{j+1}_t + kappa [e + (1 - e) g] u^j_t.     (3.1)

This is the same linear stage as consumers who forecast nothing and respond
to the stock they meet with uptake slope e + (1 - e) g. At g = 1 the stage
pole is zero and the stage is a pure delay: the residual is held fixed and
the whole fluctuation goes into the harvest (constant escapement). A
forecast is needed for this only if consumers must commit before meeting the
stock (assumption 14); the consequences downstream are those of the slope.

**3b. Consequences, and their conditions (proved from 3.1).** At **exactly
g = 1**, with **full information**, **instantaneous conversion by consumers
that hold no state** and **no noise**, the order of the stock stops growing
with position, and because the deviation is passed at gain kappa while the
mean is passed at gamma = kappa e_eff, relative variance grows by 1/e_eff^2
per stage (1.521 at the default parameters). That factor is the decay the
fluctuation escapes: it is 1 when nothing decays (r0 = 1). Remove any one
condition and the stage adds state again:

- *Activity other than 1.* The pole c0 (1 - g) is positive for g < 1,
  negative for 1 < g < 2 and -c0 at g = 2, so the least memory is j + 1 for
  every g other than 1, as in the baseline. I003 found that g = 1 is where a
  sole owner stops and competing consumers go to about 2.
- *A pool.* With turnover 0.4, g = 1 and full information the order grows by
  one per stage again and the own record's information rises from 1.39 to
  4.76 nats (reviewer, R3 part b).
- *Forecasters with limited memory.* Open; see below.

**3c. The control that separates forecasting from slope (from simulation;
added after review).** Consumers with **no forecast and no memory** who take
whatever is above a fixed residual of the stock they meet, in the
mass-conserving chain: relative variance grows by 1.53 to 1.55 per stage at
positions 2 to 6 (feed coefficient of variation 0.115, conversion noise 2
per cent, which adds a little; `sim_chain_nonlinear.py`, last block), and by
1.521 with a lag-1 correlation equal to the feed's at positions 1 to 5
without noise (reviewer, R6). That is 3a and 3b with nobody predicting
anything. The comparison with the constant-fraction chain therefore compares
proportional uptake with steep uptake; it does not isolate the exploitation
of forecasts.

**3d. Beyond the linear model (from simulation; one parameter set, two feed
amplitudes).** With mass-action effort modulated at g = 1 and with the exact
constant-escapement rule, relative variance grows by 1.52 to 1.57 per stage
through all six positions, to a coefficient of variation of 0.13 to 0.15 at
position 6. It does not level off within the chain simulated. At g = 2 it
reaches 1.3 with effort at zero in 66 per cent of steps. The pre-registered
expectation that it would level off below one is not supported.

**3e. What the own-record reader holds below such a stage (computed and from
simulation).** In the linear model, 0.657 nats at every position with all
memory, against 1.53 rising to 5.21 in the baseline. In the simulation, by a
histogram estimate that reads low at high correlation (it is not exact),
0.12 to 0.13 nats from the last symbol at positions 2 to 6 against 1.08 to
1.43. The stream below forecasters at position 1 is kappa (p + e iota),
forecast plus a fraction e of the surprise. When e is small it is not
invertible and no memory of the own record recovers the surprise: the error
with all memory is 167, 35, 12.7 and 2.8 times the innovation at e = 0.1,
0.2, 0.3 and 0.5, and equals it at e = 0.7 and 0.9. A reader who also sees
the upstream stock, the feed and the forecasters' forecast has zero error;
what it has without the forecast is in 1c. Information available to an
observer of the whole chain (exact, by an entropy difference) rises from
2.02 to 2.86 nats, against 2.15 falling to 1.90 in the baseline, with
conversion noise of 2 per cent.

**3f. What it is worth (computed).** Per squared mean stock, the forecast
variance of a one-symbol reader at position 6 is 332e-4 below five such
stages against 21.6e-4 in the baseline, a factor of fifteen per unit of
supply. By matched removal in the simulation the valued part for a reader
holding the crowd's forecast rises from 1.36e-3 to 7.56e-3 per unit of mean
stock between positions 2 and 6. The agreement of that figure with
assumption 10's formula (within 3 per cent) is a first-order test of I003's
formula, already made there; it says nothing new about the chain, and no
lone reader was simulated.

**Answer to question 3, as it now stands.** In a linear chain with
instantaneous, noise-free conversion, consumers who know the whole chain's
state and hold their residual exactly fixed pass their supply's fluctuations
on as a pure delay. Below them the own record's order does not grow with
position, the pattern passed on is the external feed's, and it is larger
relative to a smaller mean. The same holds for consumers with that uptake
slope and no forecast. Whether exploitation of forecasts, as such, changes
what there is to know downstream is **not answered by this derivation**: it
depends on what the forecasters know, and the case that matters was assumed
away.

**Open: forecasters with limited memory (one reviewer's computation; to be
taken up in iteration I007).** Not derived here. The reviewer gave the
consumers above the reader a window of k symbols of their own stock, with
I003's self-consistent weights and g = 1 (R3 part c: linear model, six
parameter sets; R4 part B: the nonlinear simulation of this iteration, one
parameter set; window readers only). A stage then has a delayed negative
feedback with complex poles. Reported there:

- Below one-symbol forecasters the one-symbol share at reader positions 2,
  4, 6, 8 is 0.82, 0.67, 0.56, 0.50 (baseline 0.95 to 0.98), and the least
  memory by numerical rank is 4, 8, 10+, 10+. Below two-symbol forecasters
  the one-symbol share is 0.81, 0.40, 0.08, 0.00.
- By matched removal in the nonlinear simulation, a four-symbol reader
  secures 3.4 times (k = 1) and 17 times (k = 2) what a one-symbol reader
  does at position 6, against 1.00 to 1.05 in the constant-fraction chain;
  25 times at the larger feed amplitude.
- Relative variance grows by about 2.2 per stage for k = 1.

The reviewer's own limits: window readers only, so X20's lesson applies (a
quasi-cycle is two numbers); the demand does not obviously deepen (four
symbols capture 98 to 99 per cent below one-symbol forecasters); the
dependence on k is not monotone; with k = 2 and g = 2 the linear loop is
unstable from the third stage. In the reviewer's words, this shows that the
exclusion is not earned; it does not show a ladder.

**New supply or a share of the old?** A share in amount, by assumption
(kappa < 1 and mass balance); this could not have come out otherwise. Mean
supply at position j is F gamma^(j-1) at a fixed mean harvested fraction.
It is not "whatever is forecast": at g = 1 the fraction of a stock's supply
taken rose from 0.8108 to at most 0.8146, and at g = 2 to 0.98 at position
6, with the supply there 53 per cent higher. That is substrate taken before
it decayed, through a higher mean harvested fraction once effort is clipped
at zero; a higher constant effort obtains the same with no forecast (I003
Result 6). The by-product is new in kind and not in amount, and the kind is
what value in this model responds to: the same mean arriving more
concentrated in time is worth more to a forecaster per unit of supply. None
of it is a net gain; all of it changes shares.

**Predicting a predictor?** In content, at position 2 below forecasters: the
stream is their forecast plus a fraction of their surprise. With no return
path (assumption 8) the upstream consumers do not respond to being
predicted. Whether the memory needed downstream grows depends on the open
case above; under full information at g = 1 it does not. This is not the
escalation of KL10, which needs mutual targeting.

Check: `check_Q3_upstream_forecasting.py`, `sim_chain_nonlinear.py`.

## 4. Result 4: the greatest memory sustained, and where (question 4)

Heredity assumed (assumptions 10 to 12, 15 to 17). Baseline chain, nu = 0. A
lone own-record reader with k symbols at position j secures B F^2 v_j(k) -
c_m k, where v_j(k) is its forecast variance for unit mean feed and B =
phi^2 / (2 k_c) is I003's (4.4) with k_c the cost coefficient of modulation.

**4a. Chain length (arithmetic of assumptions 12, 13, 17).** J = 1 +
floor(ln(F/m0) / ln(1/gamma)). The energetic argument for food-chain length;
not new.

**4b. Greatest memory (lower bound proved under 1 to 3, 5, 10, 11, 13 to 17;
equality computed).** Position j holds its full order j + 1 when (2.2) times
B F^2 is at least c_m. Let j_full be the last such position. Then

    K_max >= j_full + 1,
    j_full ~ ln(B F^2 sigma^2 a^2 / (c_m kappa^2 e^2)) / (2 ln(1/(kappa e c0))),   (4.1)

so the greatest memory rises by one for each factor 1/(kappa e c0) of
external supply. Equality held in 11 of 12 computed cases.

**What the logarithm rests on (review; reviewer's figures, R5).** It is an
arithmetic consequence of two assumptions: value proportional to absolute
variance, hence to F^2, set against a constant cost per symbol, when
successive symbols add geometrically less. It needs no chain: one stock fed
by an autoregressive signal plus white noise sustains 4, 5, 7, 9, 11, 12, 14
symbols at F = 1e0 to 1e6 under the same valuation. It disappears if value
tracks relative variance: the deepest symbol's relative value, (sigma/F)^2
a^2 [c0 (1 - c0)]^(2j), does not depend on F, and the greatest memory is
then 8 or 9 at every supply from 1e3 to 1e5. With a cost per symbol
proportional to the position's mean supply it is 5, 5, 6, 6 at F = 1e2 to
1e5. So Result 4b is not a property of by-product chains, and under the
alternative valuation the pre-registered exclusion (b) holds.

**4c. Where it sits (computed; nu = 0 only).** At one-step lead the profile
is a tent (for example 2, 3, 4, 5, 6, 7, 7, 6, 5, 4, 3 at F = 1e4 m0) with
its peak at an interior position; with a six-step lead the peak is within
the last three positions. This holds only without noise and with exact
reading: with conversion noise of 2 per cent the profile is a broad plateau
with window lengths up to 30 (reviewer, R5), and the tent rests on increments
no physical noise would leave (at F = 1e4 the seventh symbol at position 6
adds about three hundred-millionths of that reader's forecast variance).

**4d. Mean and median (arithmetic).** The flux-weighted median is the memory
at position ceil(ln 2 / ln(1/gamma)). For gamma < 1/2 that is position 1,
which holds more than half the flux, so the median is 2 whatever the supply;
this cannot fail and is not a finding. At gamma = 0.64 the median is 3 and
the mean reaches 3.5, which contradicts the pre-registered E4 ("the median
stays at the memory of position 1, at most 2"). At gamma = 0.41 the mean
rises from 2.00 to 2.68 and levels while the greatest goes from 2 to 8.

**4e. Against a neutral null (argued; I004 is under review and only its
brief was read).** Under neutral variation the sustained maximum depends on
variation rate, population size and time. Here it depends on supply,
efficiency and cost and does not move at fixed supply. Given the paragraph
on the logarithm above, this difference belongs to the valuation and not to
the chain.

Check: `check_Q4_cost_profile.py`. No nonlinear case exists for Result 4.

## 5. What is and is not excluded

The first version concluded: "As a mechanism by which exploitation creates
demand for finer forecasts, by-products are excluded in this setting." **That
exclusion is withdrawn.** It was produced by assumption 4 (forecasters who
know everything) at exactly g = 1 with consumers that hold no state, and in
the same model with forecasters of limited memory the reviewer finds the
opposite. The sentences "consumers who exploit a forecast remove it for
everyone below them" and "forecasting erases the grading" are withdrawn with
it.

What is earned (the review's narrowest accurate version, adopted):

> In a linear chain of well-mixed stocks with instantaneous, noise-free
> conversion, consumers who know the whole chain's state and hold their
> residual exactly fixed pass their supply's fluctuations on as a pure
> delay. Below such consumers the own record's order does not grow with
> position, and the pattern passed on is the external feed's. In the
> constant-fraction chain order grows by one per stage, and at one-step
> lead that growth carries almost no value (one symbol at least 86 per
> cent, two at least 98, of the own record's forecast variance over the
> range scanned).

The three pre-registered exclusion outcomes:

(a) Memory needed by a recursive reader does not grow with position. False
    in information (1b: the error of a fixed memory falls behind as position
    and carry-over grow). True in value at one-step lead (two numbers at
    least 99.98 per cent).
(b) The greatest memory sustained stays bounded as supply grows. False under
    the F^2 valuation, where it grows as the logarithm of supply with or
    without a chain; true if value tracks relative variance.
(c) Everything that grows along the chain grows in the constant-fraction
    baseline and is removed by forecasting. True only in the class of the
    quoted paragraph.

So this iteration leaves leaf 3.2 with neither an exclusion nor a mechanism.
Passive filtering grades positions by hidden state and leaves little of
value beyond the last symbol or two at short lead. Whether by-products of
consumers with limited memory supply valued structure for a deeper memory
below them is open and goes to I007.

## 6. Where the derivation stops

1. **Upstream forecasters with limited memory.** Not derived; the reviewer's
   computation is attached in section 3; iteration I007 takes it up.
2. **How far relative fluctuations grow.** Not levelled off in six positions;
   no bound derived other than the chain's length.
3. **Numbers that follow return at each position** (stocks pinned at
   break-even): not derived; assumption 17 stands in its place and Result 4
   depends on it.
4. **The pool** was varied by me for order in the baseline only; the
   reviewer's R3 part b covers it with forecasters.
5. **The cost of reach.** No cost of sensing another stock is in the model.
6. **A return path.** Not attempted.
7. **Uptake that is not proportional to the stock** in the baseline: only in
   the reviewer's R4 part A and R6.

## 7. Standing of the checks, and the brief's constraint 5

Checks that could not have failed, and are therefore not evidence (review,
Measurement):

- `check_Q1` part (c): the upstream reader's zero residual is the model's
  recursion. Result 1c is labelled accordingly.
- `check_Q1` part (d) and `check_Q2` part (b), the rows with no carry-over:
  identities. They are no longer called controls.
- `check_Q3` part (a): (3.1) is the update rule with p = u. Result 3a is
  labelled accordingly.
- `sim_chain_nonlinear.py`, value by matched removal in the baseline: with
  g = 0 the catch factor is constant and the forecast is the exact
  conditional mean, so the measured gain is Var(forecast) by definition. The
  sentence citing it under Result 2 is removed. Nothing else supported the
  claim that assumption 10 holds along the baseline chain, so that claim is
  downgraded: it rests on I003's derivation for one stock and is untested
  here.
- The flux-weighted median at gamma < 1/2, and the summed uptake over the
  chain: arithmetic and mass balance.

Checks added after review that could fail: `check_Q1` part (b2) (the
recursive reader at positions 5 and 6 and at higher carry-over; it
contradicted "nearly enough" in error); `check_Q2` part (e) (the 800-case
scan; it contradicted "94.7 to 97.8"); `check_Q3` part (c), the upstream
reader without the forecasters' forecast (it contradicted "zero in every
case"); the refuge rule in `sim_chain_nonlinear.py` (had relative variance
not grown under it, Result 3b would have been about forecasting; it grew).

**Constraint 5 was not met for the baseline results.** Mass action at fixed
effort is a constant fraction, so the baseline rows of
`sim_chain_nonlinear.py` and `check_Q1` part (e) are the linear model with
other noise. Results 1, 2 and 4 have no nonlinear case in my work. The
reviewer's R4 part A (a passive chain with saturating uptake, a hidden
two-state feed at coefficient of variation 0.6, exact available information
and a cubic reader) supplies one for Results 1 and 2: one-symbol share 0.987
to 0.996, a cubic reader gaining at most 0.005 of the variance over a linear
one, and relative variance falling geometrically. Result 4 has none. The
constraint was met for Result 3 (g = 1, g = 2, constant escapement and the
refuge rule).
