# A chain of by-products: memory, value and what forecasting upstream does to both

Bears on: Q3.1 (what could supply a sequence of opportunities), Q3.2 (can
exploitation make prediction more valuable for a later system), Q4.1 (a
frontier that moves while most stay simple). Written for iteration I005 on
2026-12-18, after its pre-registration (commit 6a40672). No principle IDs;
those are assigned at assessment.

Each statement carries one of five words. **Proved**: follows from the
numbered assumptions by the argument given. **Derived under an
approximation**: the approximation is named. **Computed**: an exact
numerical evaluation of the stated model, no closed form. **From
simulation**: the nonlinear model. **Argued**: a reason, not a proof. Each
result names its script in `iterations/I005-byproduct-chain/checks/`.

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
below), so everything a forecast "returns" is a share of a supply fixed from
outside or substrate taken before it decayed.

## 0. Setting and assumptions

Notation follows `theory/I003-ceiling-with-feedback.md`, with a superscript
j for position. Lower-case letters are deviations from means; L is the
one-step lag.

1. **A chain of well-mixed stocks in discrete steps.** Stock before harvest
   U^j_t, uptake H^j_t, retention r0: U^j_{t+1} = r0 (U^j_t - H^j_t) +
   F^j_{t+1}.
2. **An exogenous external feed.** f^1_{t+1} = a f^1_t + eps_{t+1}, a >= 0,
   eps independent with variance sigma^2, mean feed F.
3. **Constant-fraction consumers (the KL08 baseline).** Uptake is a fixed
   fraction e of the stock met (mass action at fixed effort Ebar, e = 1 -
   exp(-Ebar)). Then u^j_{t+1} = c0 u^j_t + f^j_{t+1}, c0 = r0 (1 - e).
4. **Forecasting consumers (I003's assumptions 3, 4, 6), full information.**
   Effort is modulated in proportion to a forecast p of the stock, the
   conditional mean given the whole chain's state one step before. To first
   order the residual is (1 - e)(u - g p) and the uptake deviation is h = e u
   + (1 - e) g p, with g >= 0 the aggregate activity. g = 0 is assumption 3.
5. **Instantaneous conversion.** F^{j+1}_{t+1} = kappa H^j_t, kappa < 1.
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
    cost). First order in fluctuations.
11. **A cost c_m per unit of memory per step**, and I003's convex cost of
    modulation; a reader's design is the memory that maximises value minus
    cost. Heredity assumed.
12. **A least viable supply** m0: position j is occupied when its mean supply
    is at least m0. Heredity assumed.
13. **The same e, r0, kappa, mu at every position.**
14. **Commitment one step ahead** (I003's assumption 4), unless a longer lead
    is stated.
15. **The reader's own position is constant-fraction** when the reader is a
    lone forecaster (its information is then private in the sense of P22).

Derived constants: e_eff = e / (1 - c0), the fraction of a stock's supply
that is eventually taken; gamma = kappa e_eff < 1, the mean flux passed per
stage. Mean supply at position j is F gamma^(j-1).

Three quantities kept apart, as in I003: **available** (what the whole
chain's past holds about the next stock at j), **held** (by a reader of a
stated class), **valued** (assumption 10; proportional to forecast
variance, not to information).

## 1. Result 1: memory needed, three ways (question 1)

**1a. Order (proved under 1, 2, 3, 5, 13, nu = 0).** In the baseline chain

    (1 - c0 L)^j (1 - a L) u^j_t = (kappa e)^(j-1) eps_{t-j+1}.          (1.1)

Proof: each stage multiplies its supply by kappa e L / (1 - c0 L). So stock
j is an autoregression of order exactly j + 1 in its own record, and its
last partial autocorrelation is (-1)^j a c0^j. The innovation is independent
of the stock's past for any innovation law, so the statement does not need
Gaussian noise. A window reader needs j + 1 symbols and gains nothing from
more.

*What sets the order (computed for j <= 4, counted for all j).* One per
state variable with carry-over that the supply has passed through, plus one
for the feed if a > 0. No carry-over and instantaneous conversion: order 1
at every position (the control with no added state). Carry-over only: j + 1.
Pool only: j. Both: 2j. White feed with carry-over: j. Memory along the chain
reconstructs hidden upstream state and nothing else.

**1b. Recursive memory (exact requirement proved; shortfall computed).** The
exact predictor is a finite filter with j + 1 taps, so no recursive reader
with fewer than j + 1 numbers reproduces it. Unlike I003, where three numbers
recovered everything at every stage (X20), no fixed size is exactly enough
here: the hidden state has dimension j + 1. But a small fixed size is nearly
enough. Least error over recursive readers with m numbers, relative to the
error with the whole own record (a = 0.5, e = 0.3, r0 = 0.9; window of m
symbols in brackets): m = 2 gives 1.0003 [1.041] at j = 2, 1.012 [1.47] at
j = 3, 1.135 [3.35] at j = 4; m = 3 gives 1.0005 [1.22] at j = 4. One
parameter set, numerical optimisation from six starts, so these are upper
bounds on the least error.

**1c. A reader with reach needs no memory (proved under 1 to 8).** Given the
present values of its own stock and of the stock one position up, the next
stock is known exactly at nu = 0 and up to the conversion noise at nu > 0,
at every position, because u^{j}_{t+1} = c0 u^j_t + kappa e u^{j-1}_t +
noise. The chain's joint state is first-order Markov, so K02 applies to it.
One position of reach is worth more than unlimited memory: with conversion
noise of variance 1e-4 (feed innovation variance 1) at position 2 the own
record with all memory leaves an error variance of 2.27e-2, the upstream
reader 1.00e-4.

**1d. Fresh noise at each stage (computed, one parameter set).** With nu > 0
the own record has no finite order, but its partial autocorrelations beyond
lag 1 are below 0.11 and the information the whole own record holds about
the next stock stops rising along the chain: 1.31, 1.53, 1.575, 1.579, 1.572
nats at positions 2 to 6 (nu = 2 per cent), against 1.53, 2.41, 3.33, 4.26,
5.21 without noise.

Check: `check_Q1_memory.py`. (1.1): 1,200 pairs of parameter set and
position, largest partial autocorrelation beyond lag j + 1 is 1.5e-5, largest
error in the last one 1.7e-5 (round-off of the recursion at deep lags). An
independent simulation with uniform innovations gives the same cut-off at
positions 1 to 4.

## 2. Result 2: what a forecast is worth along the baseline chain (question 2)

**2a. Relative variance falls as a power of position (proved for a white
feed under 1, 2, 3, 5, 13; asymptote derived by the central-term estimate of
the sum).**

    Var(u^j) / (mean stock)^2 = (sigma/F)^2 (1 - c0^2) (1 + c0)^(-2j)
                                 sum_{k=0}^{j-1} C(j-1, k)^2 c0^(2k)
                              ~  (sigma/F)^2 (1 - c0) / (2 sqrt(pi c0 (j - 1))).   (2.1)

Each stage averages its supply over its own carry-over time; j stages average
over a time that grows as sqrt(j). In absolute units the variance also falls
by gamma^2 per stage. For an autocorrelated feed the same power appears once
the averaging time exceeds the feed's correlation time (computed: slope
-0.51 at a = 0.5 and -0.35, not yet asymptotic, at a = 0.9, between
positions 20 and 40). Control: with no carry-over the ratio is exactly 1 at
every position.

**2b. One symbol holds nearly all the value; information keeps rising
(computed).** The valued quantity is forecast variance (assumption 10). At
one-step lead a single symbol of the own record captures 94.7 to 97.8 per
cent of the forecast variance available from the whole own record at every
position from 1 to 6; the second adds 2 to 5 per cent; the third at most 0.4
per cent. Information behaves differently: every symbol up to the order
adds to it (at position 6, symbols 2 to 6 add 1.42, 1.02, 0.61, 0.22 and
0.03 nats), and the total held from the own record rises from 0.72 nats at
position 1 to 5.21 at position 6. Held information grows along the chain; the valued part does not
follow it.

**2c. The deepest symbol (proved under the assumptions of 1a).** The forecast
variance added by symbol j + 1 at position j is

    sigma^2 (kappa e)^(2(j-1)) a^2 c0^(2j) / (1 - a^2 c0^(2j)),          (2.2)

which falls by (kappa e c0)^2 per position, faster than the squared supply
(gamma^2).

**2d. The commitment lead changes this (computed; assumption 14 varied).**
With a lead of six steps one symbol captures 86, 65, 49 and 51 per cent at
positions 1, 2, 4 and 6, and four symbols are needed for 98 per cent at
position 6. A reader of the present state of the whole chain forecasts 100
per cent of the variance at position 6 against 91 per cent for the own record
with all memory, and 26 against 15 per cent at position 2.

Check: `check_Q2_value.py`; (2.1) to 2e-14 over 160 cases; (2.2) to six
figures at positions 1 to 7. In the nonlinear simulation the baseline's value
by matched removal agrees with assumption 10 to within 0.7 per cent at all
six positions (`sim_chain_nonlinear.py`).

## 3. Result 3: forecasting upstream against the constant-fraction chain (question 3)

**3a. The stage recursion (proved under 1, 4, 5, 8, nu = 0, for a stock whose
supply is a by-product).** Its consumers know the stock exactly (nothing new
enters below position 1), so p = u and

    u^{j+1}_{t+1} = c0 (1 - g) u^{j+1}_t + kappa [e + (1 - e) g] u^j_t.     (3.1)

At g = 0 this is the baseline stage. At g = 1 it is a pure delay: the stage
passes its supply's deviations on unchanged, scaled by kappa, and adds no
state. That is constant-escapement harvesting: the residual is held fixed
and the whole fluctuation goes into the harvest.

**3b. Consequences in the linear model (proved from 3.1).** With g = 1
everywhere the order of the stock stops growing with position. The deviation
is passed at gain kappa while the mean is passed at gamma = kappa e_eff, so
relative variance grows by 1/e_eff^2 per stage (1.521 at the default
parameters), where the baseline's falls. For 0 < g < 1 the stage has pole
c0 (1 - g) and the growth factor at low frequency is
{[e + (1 - e) g](1 - c0) / (e [1 - c0 (1 - g)])}^2.

**3c. Beyond the linear model (from simulation; one parameter set, two feed
amplitudes, two harvest rules).** With mass-action effort modulated at g = 1,
and with the exact constant-escapement rule, relative variance grows by 1.52
to 1.57 per stage through all six positions, to a coefficient of variation
of 0.13 to 0.15 at position 6. It does not level off within the chain
simulated. At g = 2 (I003's open-access level) it reaches 1.3 with effort at
zero in 66 per cent of steps: the supply arrives in bursts. The
pre-registered expectation that it would level off below one is not
supported. What bounds it in practice is that the mean supply at position 6
is already 1 per cent of the feed.

**3d. What the own-record reader holds, and what reach adds (computed and
from simulation).** Below forecasters the own record holds less, not more:
0.657 nats at every position in the linear model (all memory), against 1.53
rising to 5.21 in the baseline; in the simulation, exactly, 0.12 to 0.13 nats
from the last symbol at positions 2 to 6 against 1.08 to 1.43. The by-product
stream is the forecasters' forecast plus a fraction e of what surprised them,
kappa (p + e iota). When e is small this stream is not invertible, and no
amount of memory of the own record recovers the surprise: the error with all
memory is 167, 35, 12.7 and 2.8 times the innovation at e = 0.1, 0.2, 0.3
and 0.5, and equals it at e = 0.7 and 0.9. The upstream reader's error is
zero in every case. Information available to an observer of the whole chain
rises along the forecasting chain (2.02 to 2.86 nats, exact, against 2.15
falling to 1.90 in the baseline, with conversion noise of 2 per cent).

**3e. What it is worth (computed and from simulation).** Per squared mean
stock, the forecast variance of a one-symbol reader at position 6 is 332e-4
below forecasters against 21.6e-4 in the baseline. By matched removal in the
simulation, the valued part for a reader holding the crowd's forecast rises
from 1.36e-3 to 7.56e-3 per unit of mean stock between positions 2 and 6,
where the baseline's falls from 3.35e-3 to 1.97e-3; assumption 10's formula
is within 3 per cent. At g = 2, where effort is often at zero, the formula
underestimates by a factor of 3 to 7, as I003's review found for one stock.

**Answer to question 3.** Forecasting upstream changes both, in opposite
directions. It removes the growth of order and of held information along the
chain, and it raises the value of a forecast downstream, per unit of supply,
by a constant factor per stage. All growth of order along the chain belongs
to the constant-fraction baseline (KL08): it is passive filtering, and
exploitation of forecasts erases it.

**New supply or a share of the old?** A share. Mean supply at position j is
F gamma^(j-1) whatever anyone forecasts. Forecasting at g = 1 raised the
fraction of a stock's supply taken from 0.8108 to at most 0.8146 (simulation,
feed coefficient of variation 0.115). At g = 2 it rose to 0.98 at position 6
and the supply there by 53 per cent, through a higher mean harvested fraction
once effort is clipped at zero; a higher constant effort obtains the same
with no forecast (I003 Result 6). The by-product is new in kind (a stock that
does not exist without the consumers above it) and not in amount.

**Predicting a predictor?** In content, yes: at g = 1 the stream a reader at
j + 1 must forecast is the forecast of the consumers at j. In consequence,
no: with no return path (assumption 8) the upstream consumers do not respond
to being predicted, and the memory needed downstream does not grow. This is
not the escalation of KL10.

Check: `check_Q3_upstream_forecasting.py` ((3.1): residual below 4e-11 of the
variance over 100 random parameter sets with g up to 1.8),
`sim_chain_nonlinear.py`.

## 4. Result 4: the greatest memory sustained, and where (question 4)

Heredity assumed (assumptions 10 to 12, 15). Baseline chain. A lone
own-record reader with k symbols at position j secures B F^2 v_j(k) - c_m k,
where v_j(k) is its forecast variance for unit mean feed and B =
phi^2 / (2 k_c) is I003's (4.4) with k_c the cost coefficient of modulation.

**4a. Chain length (proved under 12, 13).** J = 1 + floor(ln(F/m0) /
ln(1/gamma)). One further position per factor 1/gamma of supply. This is the
energetic argument for food-chain length and is not new.

**4b. Greatest memory (lower bound proved under 1 to 3, 5, 10, 11, 13 to 15;
equality computed).** Position j holds its full order j + 1 when (2.2) times
B F^2 is at least c_m. Let j_full be the last such position. Then

    K_max >= j_full + 1,
    j_full ~ ln(B F^2 sigma^2 a^2 / (c_m kappa^2 e^2)) / (2 ln(1/(kappa e c0))),   (4.1)

so the greatest memory rises by one for each factor 1/(kappa e c0) of
external supply: logarithmically. Equality held in 11 of 12 computed cases
and K_max was one larger in the twelfth. The pre-registered form had kappa e
in place of kappa e c0.

**4c. Where it sits (computed).** At one-step lead the profile is a tent:
memory rises by one per position up to j_full and falls by one per position
after it (for example 2, 3, 4, 5, 6, 7, 7, 6, 5, 4, 3 at F = 1e4 m0). The
greatest memory is interior, and as supply grows its position tends to the
fraction ln(1/gamma) / ln(1/(kappa e c0)) of the chain's length (0.38 and
0.25 in the two parameter sets). With a six-step lead it sits within the
last three positions.

**4d. Mean and median (computed).** Weighting positions by their mean flux,
the median memory stays at 2 from F = m0 to 1e5 m0 while the greatest goes
from 2 to 8, and the mean rises from 2.00 to 2.68 and levels (gamma = 0.41).
At gamma = 0.64 the median is 3 and the mean reaches 3.5 at the largest supply computed. The frontier
moves with supply; most of the flux stays at positions that need little.

**4e. Against a neutral null (argued; I004 is under review and only its
brief was read).** Under neutral variation the sustained maximum depends on
variation rate, population size and time. Here it depends on supply,
efficiency and cost, does not move at fixed supply, and sits at a stated
position. Raising supply with variation and numbers held fixed should move
this frontier and not the null's; raising the variation rate should do the
reverse.

Limits of 4. Value scales as F^2 because I003's (4.4) has a fixed cost
coefficient and values absolute variance; if numbers follow return and pin
each occupied stock at a break-even level, value would track relative
variance and the profile would differ (not derived). Window length equals
memory capacity only in the baseline, where the stock is a pure
autoregression; with conversion noise or forecasters upstream a window
reader wants many symbols for the reason X20 records, and those counts are
not reported. Supplies above 1e5 m0 are not tabulated because rounding error
times F^2 exceeds the cost.

Check: `check_Q4_cost_profile.py`.

## 5. What excludes what

The pre-registration named three outcomes that would exclude by-products as
a source of a sequence of opportunities.

(a) Memory needed by a recursive reader does not grow with position. False
    exactly (1b), close to true in effect: at position 4 two numbers come
    within 13.5 per cent of the full record's error and three within 0.05
    per cent.
(b) The greatest memory sustained stays bounded as supply grows. False, but
    it grows only as the logarithm of supply (4b).
(c) Everything that grows along the chain grows in the constant-fraction
    baseline, and forecasting removes it. True (3a, 3b, 3d).

So a by-product chain does grade positions by memory, without anyone placing
the grading. The grading is produced by passive filtering through stocks
that integrate their supply, not by exploitation; it carries much
information and little value at one-step lead; and consumers who exploit a
forecast remove it for everyone below them. As a mechanism by which
**exploitation creates demand for finer forecasts**, by-products are
excluded in this setting. What exploitation upstream does create is a
larger, not a finer, opportunity downstream: the same pattern, the external
feed's, passed on at a growing relative size. It can be read with one symbol
of memory, and best of all by looking one position up.

## 6. Where the derivation stops

1. **Upstream forecasters with limited information.** Assumption 4 gives
   them the whole chain's state. A crowd confined to a window of its own
   record needs I003's self-consistent equilibrium at each position; not
   derived. Argued only: such a crowd passes on the part it forecasts and
   leaves the rest to its stock's carry-over, between the two cases here.
2. **How far relative fluctuations grow.** Not levelled off in six positions;
   no bound derived other than the chain's length. A longer chain was not
   simulated.
3. **Numbers that follow return at each position** (stocks pinned at
   break-even): not derived; Result 4 would change.
4. **The pool** was varied for order only, not for value or for Result 3.
5. **The cost of reach.** Reading the stock one position up is worth more
   than any memory, but no cost of sensing another stock is in the model, so
   memory and reach are not compared at matched cost.
6. **A return path.** With recycling from the end of the chain to its start
   the supply of one position would depend on forecasts made below it, which
   is where predicting a predictor could escalate. Not attempted.
7. **Recursive readers** were optimised numerically for positions 1 to 4
   only.
