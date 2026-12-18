---
id: I006
date: 2026-12-18
question: Q1.2 (with Q1.1, Q3.3 and Q5)
scope: supplied predictors for results 1, 2, 4c, 4d and 5; no forecast in result 3; heredity assumed where designs of different durability are compared
standard: explanation
models: []
seeds: [20261218, 606, 404, 55, 6, 66]
status: run
verdict: pending
---

# Report: the commitment lead

The derivation is in `theory/I006-commitment-lead.md` (assumptions numbered
1 to 17 there). Scripts and outputs are in `checks/`. Results 1, 2, 4c, 4d
and 5 are about **supplied predictors**: consumers whose rule refers to a
forecast, so rule 7 is not met and none of it bears on self-organisation.
Result 3 uses no forecast.

Symbols. The **supply** is what arrives for a consumer to take; u is its
deviation from the mean, C(s) its autocovariance at lag s. The **lead** L is
the time between committing capacity and using it. A **commitment kernel**
w(s) spreads one commitment over several leads. tau_c is a correlation time
of the supply; where it has several components, w_i are their shares of the
variance and a_i their one-step correlations (tau_i = -1/ln a_i). P(L) is
the fraction of the supply's variance that can be forecast at lead L:
P_F from the full state, P_inf from the whole of the supply's own record,
P_k from its last k values; rho(L)^2 from the present value alone (the
**reactive** consumer). lambda is the rate at which capacity is lost, eta
the yield of capacity per unit taken up, R0 = eta phi Ubar / lambda the
return number (K09's R; phi is the uptake coefficient, Ubar the mean
stock). g is the strength with which a crowd modulates its effort on a
forecast, theta I003's crowding coefficient (0.46 at the mean effort used).
eps is the relative amplitude of a two-state supply.

Wording (D015). One temperature; fuel is the feed, load is what a consumer
maintains with uptake not spent on building. Uptake never exceeds the feed.
Every "return" is a share of a fixed supply, supply taken before it decayed,
or persistence.

## Result

| # | Question | Finding | Status | Control it was tested against | Script |
| --- | --- | --- | --- | --- | --- |
| 1 | Reacting against committing | The reactive consumer secures rho(L)^2 of the supply's variance, a full-state reader P_F(L). The loss is the variance of a_i^L over the components' shares: zero at zero lead and for a one-timescale supply at every lead (tracking suffices), about L^2 Var(1/tau_i) at short lead, up to 0.18 of the variance in the cases computed. A consumer with response time tau_r tracks the fraction tau_c/(tau_c + tau_r) of a one-timescale supply, and no forecast recovers the rest | Proved; nonlinear case from simulation | One timescale: a second symbol adds nothing in simulation (nine cases). Matched removal with mass-action uptake at 25 per cent fluctuation: ratio reactive to full state 0.884, 0.769, 0.708, 0.708 against 0.884, 0.771, 0.709, 0.707 | `check_Q1_react_vs_commit.py` |
| 2 | Access curve at lead L | Value against information held keeps I003's form; the cap falls with the lead as K01 evaluated at the lead. One timescale: one symbol at every lead. Separated timescales: the one-symbol share falls monotonically toward the slow component's share (0.50, or 0.66 against the own record); the window needed rises with the lead and saturates (4 symbols at L = 1, 93 at L = 100 with three components). Long memory: the share falls as L^(2d-1) without limit and the window needed is proportional to the lead. I005's one-symbol sufficiency is the short-lead end and breaks where L^2 Var(1/tau) is not small. At long lead information and value are proportional | Proved for the full state; computed for the own record; exact enumeration for a two-state hidden signal | One timescale (memory must add nothing); a hidden state with a single decay rate (memory has value but the lead does not change how much: exact, 48 cases); I005's own figures reproduced to three places | `check_Q2_access_vs_lead.py` |
| 3 | Where the lead comes from | The lead is the turnover time of what is built, 1/lambda, plus any maturation delay; under self-financing it carries no scale. In the simplest account the response time is 1/(lambda (1 - beta)), beta the returns to scale of uptake, and it **falls** as more is secured (563, 119, 44, 19, 12, 11 at R0 = 1.02 to 10 with 1/lambda = 11). A build time independent of amount gives no relation. Lead grows with scale only at fixed supply (build time proportional to unit size) or across designs of different durability, a parameter set by hand | Derived by linearisation in two kinetic forms; confirmed from simulation with steps up to 50 per cent | The check would have supported the brief's conjecture if any relaxation time rose with the return number; none did. Build time independent of amount is the scale-free control | `check_Q3_building.py` |
| 4 | Loop and ceiling | Total valued information is non-increasing in the lead. The part needing memory rises to a maximum at L* = tau_f ln(tau_s/tau_f)/(1 - tau_f/tau_s) and falls. A forecast lowers the persistence threshold from R0 = 1 to 1/(1 + eps rhobar), rhobar the supply's correlation averaged over the commitment kernel, and has no effect above 1/(1 - eps rhobar). Greatest viable lead for R0 < 1: L_max = tau_c ln(eps R0/(1 - R0)) as an upper bound; exactly, a^L > (1 - R0)/eps + eps/2 for a consumer that commits its whole store. **No loop**: both pre-registered exclusion outcomes occurred | Monotonicity proved; L* proved for two components; threshold derived for expected repayment, almost-sure thresholds from simulation (0.2 to 2.8 per cent higher); exact lead condition proved and simulated | A periodic supply, where a fixed window's value does rise with the lead (30 of 60 steps); a white supply (threshold stays at 1.007); the consumer that always builds (threshold 1.002 to 1.035); uptake over supply in every run | `check_Q4_loop_ceiling.py` |
| 5 | Competitors | For consumers sharing a lead the factor 1 - theta g and the open-access factor are unchanged (0.540 +- 0.005 and 0.004 +- 0.003 measured against 0.541 and 0). What changes is what exploitation leaves: the residue keeps the undisturbed stock's structure at lags below L (a moving average of order L - 1 at g = 1), which no reader at lead L can take, and a consumer with a shorter lead keeps its value for that part at open access (0.467 +- 0.002 against 0.467; 0.704 with carry-over). A crowd that only tracks leaves a full-state reader at the same lead exactly the loss of Result 1 (0.180 +- 0.002 against 0.181) | Residue structure proved for any crowd; value factors derived to first order; all from nonlinear simulation as well | L = 1, where the short-lead consumer is the crowd and loses everything (-0.000 +- 0.001); a white feed (all values zero); fixed supply: uptake over feed 0.3934 to 0.3936 at every g | `check_Q5_competitors.py` |
| 6 | M01 | See its own section below | Proved for D1, D3; argued for D2 | | `check_Q6_m01_numbers.py` |

Against the pre-registered expectations (E1 to E6 in `prereg.md`).

- **E1** held, including the form of the loss.
- **E2** held in direction. Two things it did not anticipate: against the
  own record the one-symbol share stops at a higher level than the slow
  component's share (0.66 against 0.50), and hidden state with a single
  decay rate gives memory a value that does not depend on the lead at all.
- **E3** held: the sign in the simplest account is opposite to the brief's
  conjecture. Not anticipated: build time proportional to amount turns out
  to be the fixed-supply case and nothing else.
- **E4** held in substance, and one formula in it was wrong as stated. The
  pre-registered greatest viable lead is a condition on expected repayment.
  The simulated greatest lead was 5 and 10 where it gave 9.4 and 14.4; the
  exact condition for a consumer that commits its whole store carries an
  extra eps/2, and with it the simulation agrees (6, 1, 11, 0 against 6.7,
  1.3, 11.7, 0.8). Not anticipated: the forecast matters for persistence only
  in a window of return numbers and is worse than always building above it
  (uptake over supply 0.766 against 0.973 at R0 = 4 for the simple rule).
- **E5** held. Added after the first draft and not pre-registered: the
  reactive crowd on a two-timescale feed (`check_Q5` part D).
- **E6** held for D1 and D3. For D2 the numbers differ from the expectation:
  the fraction that a preview could add is +3.8 per cent for the amplitude,
  not "about a tenth", and for pulse number a time shift is worth most at a
  preview near one switch interval, not three.

**The outcome that would exclude a loop through the lead** (constraint 1)
had two parts, and both occurred. (a) In the simplest account the lead does
not increase with what is secured; it decreases. Each variant that makes it
increase does so through a parameter set by hand (unit size at fixed supply;
durability). (b) The valued variance is non-increasing in the lead for every
reader that keeps what it had. So the loop from predictive information to
more predictive information through scale and lead is excluded as a
mechanism of self-reinforcement in this setting. This is a third exclusion
after depletion (I003) and by-products (I005, under review, where the
review has reopened part of it).

What remains is narrower and is not a loop: a demand for memory that exists
only over a range of leads fixed by the supply's own timescales; a
persistence threshold that a forecast lowers for marginal consumers; a
greatest viable lead; and one positive finding, that a difference in lead
keeps information private.

## Ablation

- **Zero lead.** Every formula reduces to I003 at one step: the loss of
  Result 1 vanishes, the residue of Result 5 is white, the short-lead
  consumer of Result 5 is a member of the crowd.
- **A lead that does not depend on scale** (maturation delay): no relation
  between scale and lead by construction; nothing in Results 4 or 5 changes.
- **A supply with no structure beyond one step** (white): nothing can be
  secured by commitment at any lead; the threshold of Result 4 stays at one
  (1.007 simulated); all valued parts in Result 5 are zero.
- **One timescale**: memory adds nothing at any lead; the reactive consumer
  is the best forecaster.
- **Fixed supply (K14).** Uptake over feed is reported for every nonlinear
  run. Forecasts change who takes the supply and when; jointly the consumers
  take at most 0.0004 of the feed more at small fluctuations and 0.033 at 25
  per cent.
- **Matched removal** in every nonlinear valuation: the consumer's forecast
  series displaced by more than 2e5 steps.

## Deviations

- Three checks failed or were powerless as first written and were amended;
  the first outputs are kept as `out_*_first_run.txt` and each script's
  header says what changed. (i) `check_Q3`: a 1 per cent step is not small
  near the threshold (four rows off by 2 to 15 per cent); a 0.01 per cent
  step is used. (ii) `check_Q4`: a timing error of one step in the
  simulation, and the expected-repayment formula tested where the
  almost-sure condition applies. (iii) `check_Q5`: the matched-removal
  estimate had a standard error of 0.3 to 0.5, so it could not have failed;
  a zero-mean control variate brought it to 0.005. A second error there set
  a test consumer's uptake to zero whenever the crowd's effort was clipped
  at zero; it affected only the 25 per cent run (0.90 before, 0.11 after).
- Parts of `check_Q2` (A, D) and of `check_Q4` (B, C) are arithmetic of
  definitions and cannot fail except through a coding error. They are
  labelled so and not counted as tests.
- The pre-registration listed recursive readers. None was computed; the
  statement about them is restated linear systems theory.
- Long memory was not put through the building model or a nonlinear
  simulation. Constraint 5 is met for Results 1, 3, 4 and 5 and, for Result
  2, only through Result 1's simulation (two timescales) and the exact
  enumeration.
- Assumptions 16 and 17 (the mapping to M01) were added after the
  pre-registration.
- "Exact information" in the nonlinear runs is the Gaussian information of a
  forecast about the exogenous feed, which is exact because the feed is
  Gaussian and nothing acts on it. No information was estimated for a
  non-Gaussian stock.

## Candidate principle

Stated without the model. None is a principle (rule 6); all are for supplied
predictors except the second.

1. **A forecast, as distinct from tracking, is needed only where the lead
   lies between timescales of the supply.** What a consumer that reacts to
   the present loses against one that commits with full knowledge is the
   spread, across the supply's components, of how much each has decayed over
   the lead. It is nothing when the lead is short against all of them or
   when there is only one.
2. **Under self-financing the lead is the turnover time of what is built and
   shortens as more is secured.** A consumer that builds its capacity out of
   what it takes up responds at its loss rate times one minus its returns to
   scale. Size lengthens the lead only where supply is fixed or through
   durability.
3. **Value available falls with the lead; the demand for memory peaks at a
   lead set by the supply.** No loop through scale and lead.
4. **Consumers bound to a lead cannot erase structure shorter than it, and
   that structure stays private to whoever commits later.** Consumers that
   only track leave, for one that forecasts at the same lead, exactly what
   tracking loses.
5. **A forecast lowers the threshold of persistence by the supply's
   forecastable relative amplitude at the commitment, and matters only near
   that threshold.**

## Attempted derivation

In the theory note. Parts 1, 3 (monotonicity) and 4 (residue) are exact
linear results. Part 2 is a linearisation, confirmed in simulation for
steps up to 50 per cent. Part 5 is exact for expected repayment and for the
almost-sure growth of a single cohort; for overlapping cohorts the simulated
threshold is 0.2 to 2.8 per cent above the formula. It breaks, or stops,
where the theory note's section 8 says: no account moves durability; crowds
with limited information at a lead were not treated; long memory was not
simulated; the mapping to M01 is an analogy.

## Relation to what was already known

How each entry named in the brief constrained the work.

- **I003 (P20 to P23, X19, X20).** Same stock, uptake and value factor. X19
  is why the 25 per cent runs are reported and not claimed (the linear value
  factors fail there in the direction I003's review found: 0.110 kept where
  the formula gives 0). X20 is why Result 2 separates a window from the
  whole record and why Result 5a is stated as something **no memory at the
  same lead can recover**, unlike I003's grading by window. P21 becomes: a
  crowd at lead L whitens what is predictable at lead L and nothing shorter.
  P22 is unchanged for those sharing a lead and its second half (information
  the crowd lacks keeps its value) is given a source.
- **I005 (under review) and its review.** Result 2 reproduces its lead-6
  figures and the review's lead-12 figure from one formula, and says where
  one-symbol sufficiency ends. The review's objection that a result obtained
  at g = 1 with full information can be a knife-edge is why 5a is proved for
  any crowd, and why a reactive crowd on a two-timescale feed was added
  (part D of `check_Q5`); limited-memory crowds on a stock with carry-over
  remain unchecked.
- **I002 (under review).** Its finding that persistence in M01 depends on
  tracking the present is what Result 1 predicts for a feed that is Markov
  at a point. Its numbers are used in the M01 section and marked as under
  review.
- **K01, K02.** Result 1's zero and Result 4a are these with a lead. Nothing
  here exceeds them.
- **P07.** The transport horizon is the only lead M01 offers; the M01
  section argues it is symmetric and so gives no net lead.
- **K30, K33.** Both tie a return to a delay for a designed device. (4.4) is
  the same kind of statement for a builder on a fluctuating supply: K30's
  condition is 2 lambda tau < ln(T_hot/T_cold); here L/tau_c < ln(eps R0/(1
  - R0)). The temperature ratio is replaced by the supply's relative
  amplitude over the consumer's deficit.
- **K26, K27.** Not used. The lead here is one number, not a range of
  horizons, and no claim about reach per bit is made.
- **K29.** Its closed form for information a time ahead has the same
  dependence on the lead as the one-timescale case of (2.1) (a correlation
  that decays exponentially), for a two-state drive where (2.1) is Gaussian.
- **K09, K10.** (4.3) is a shift of K09's threshold by a forecast. K10's
  optimum was not revisited.
- **K14.** The fixed-supply control is run throughout and turns out to be
  the one case where build time is proportional to the amount built.
- **KL01, KL07, D015.** No net gain; fuel and load named.
- **P09.** Unchanged by a lead: every valued part is a share or supply taken
  before decay. Supply that would otherwise decay unused is taken by the
  consumers jointly, up to 0.033 of the feed at large fluctuations; it was
  on offer in the undisturbed environment.
- **P24.** The lead at which memory is worth most, the threshold shift and
  the greatest viable lead depend on the supply's correlation structure and
  not on variation rate, numbers or time; that is what this derivation
  predicts and a neutral null does not.
- **Rule 7.** Supplied predictors, stated in each headline.

## Novelty

Marks: **restated**, **known in substance**, **new to the ledgers** (no
claim of novelty outside them is made). Reading levels: *tool summary*
means a fetch tool's model read the page and I read its answer; *search
result* means only the title and record were seen; *knowledge* means not
checked against any source tonight. All seven items on the brief's list
were confirmed to exist.

| Result | Mark | Prior art | Reading level | Does it say what the brief claimed? |
| --- | --- | --- | --- | --- |
| 1, 2: prediction at a forecast interval; kernels for Markov and non-Markov signals | Known in substance | Becker, Mugler and ten Wolde 2015 (arXiv:1512.02124; PRL 115, 258103 per the repository's bibliography). Stationary Gaussian signals with input noise; prediction needed because the response takes time; for Markovian signals one exponential kernel is optimal, for non-Markovian ones oscillatory kernels; predictive information -(1/2) log(1 - r^2) | Tool summary of the first 100,000 characters of the ar5iv page | Yes. It has input noise, which this iteration does not, and no uptake, competitors, building or cost |
| 1c, the delay as a cost | Known in substance | Kussell and Leibler 2005 (Science 309, 2075): long-term growth is the best phenotype's growth minus a sensing or diversity cost minus a delay cost; an entropy term for unpredictable switching | Tool summary of a hosted copy | Yes for sensing against stochastic switching with a delay cost. It has no formula of the form delay over duration, per the summary |
| 4c, 4d: growth and information | Known in substance | Rivoire and Leibler 2011 (J. Stat. Phys. 142, 1124; arXiv:1010.5092): value of information for populations, bounded by mutual information in finance-like models, exceeded with individual-level stochasticity. The eps/2 in (4.5) is the usual gap between expected and almost-sure growth (Kelly) | Tool summary of the abstract; Kelly from knowledge | Abstract only: it does not mention delays |
| 4c: anticipation observed | Context | Mitchell et al. 2009 (Nature 460, 220); Tagkopoulos, Liu and Tavazoie 2008 (Science 320, 1313). The second notes a lead of about 20 minutes between warming and oxygen loss and that a reflex would be costly because expressing the response takes time | Tool summary of the Nature abstract page; tool summary of the full text of the Science paper | Yes. Neither derives a relation between lead and build time; the second states the idea qualitatively |
| 1, strategies against timescale and predictability | Known in substance | Botero, Weissing, Wright and Rubenstein 2015 (PNAS 112, 184): simulated evolution; plasticity where cues predict, bet-hedging where they do not, tracking for slow change, with lag and costs | Tool summary of the full text | Found by my search, not on the brief's list |
| 1c, lag in plastic responses | Known in substance | Padilla and Adolph 1996 | Search result only | Not read |
| 5a: the residue under feedback with a delay | Restated | Minimum-variance control: with a dead time of b steps the closed loop is a moving average of order b - 1 and its first b - 1 weights cannot be changed by any feedback (Astrom 1967, 1970; Box and Jenkins 1976; the invariance, Harris 1989), as reported in Harris and Seppala's review | Tool summary of the review; the originals not read | Yes. This is the "multi-step prediction error" item of the brief |
| The Smith predictor | Not used | Exists (dead-time compensation) | Search result only | Not read; nothing here relies on it |
| 4d, lead times in inventory | Known in substance | Prak, Teunter and Syntetos 2017 (EJOR 256, 454): forecast error over a lead time, variance L sigma^2 + L^2 Var(estimate); independent demand only | Tool summary | Partly: it does not treat autocorrelated demand. Work on autocorrelated demand over a lead time exists (search results) and was not read |
| 3a, residence time; 3b, slowing at a threshold | Restated | Stock over flow; critical slowing near a transcritical point; consumer and resource models | Knowledge |  |
| 1b, the loss as a variance over components; 2d, monotone share and its limit; 2e, the power law of the share | New to the ledgers as formulas | Consequences of textbook linear prediction | Knowledge |  |
| 3b to 3d, the sign of scale against lead by assumption | New to the ledgers | | |  |
| 4b, the lead at which memory is worth most | New to the ledgers | | |  |
| 4c, K09's threshold shifted by a forecast, and the window of return numbers | New to the ledgers; the mechanism is standard | Conditional investment; Kelly | Knowledge |  |
| 5c, a shorter lead as private information under P22 | New to the ledgers | Latency advantage in markets is the obvious analogue | Knowledge, not searched |  |
| 5d, coexistence of fast and slow responders | Not claimed | Ecological work on consumers differing in response speed | Knowledge, not searched |  |

## The prediction for M01

In M01's own units (autocatalyst decay time 11, switch interval 100, region
length 25, travelling speed 0.25, substrate diffusion length 4.5 to 10).
Assumptions 16 and 17 of the theory note apply: a pulse's amplitude (response
time 11) and the number of pulses (several hundred; 300 used, 200 and 450
tabulated) are treated as capacities that follow the local feed as a
first-order lag, and effects on pulse number are taken proportional to the
change in the covariance of capacity with feed. I002's figures are under
review.

1. **Under the switching drives D1 and D3, advance information changes
   nothing at any parameter value.** Proved (K01, K02): the feed at a point
   is first-order Markov. A drive with hidden state would be needed.
2. **Under the travelling drive D2 as built, no effect is predicted.** The
   substrate is the only carrier and it carries symmetrically, so it smooths
   the feed over 18 to 40 time units each way with no net lead; and a pulse
   has no response to anything but its present supply. Argued.
3. **The condition under which a directed preview Delta would change
   persistence**: the response time not short against the switch interval
   (tau/T of 0.3 or more) and the preview comparable to the smaller of tau
   and T/2. The predicted relative gain in what the capacity tracks is
   C_f(tau, T, Delta)/C_f(tau, T, 0) - 1 with (6.1) of the theory note:
   - amplitude at the default drive: +3.8 per cent of the tracking part at a
     preview of 7.5 time units (about 2 length units upstream), which is
     +0.2 per cent of consumption (0.06 to 0.35) and below I002's resolution
     of 0.33 per cent. At a travelling speed of 1 (switch interval 25) it
     would be +18 per cent of the tracking part; at 2, +27 per cent.
   - pulse number at the default drive: +36 per cent of the tracking part at
     a preview of 23 time units, +54 per cent at 40, +61 per cent at 100
     (one region upstream): +1.9 to +3.2 per cent of the pulse number, which
     I002's method resolves.
4. **What the model lacks**: a carrier of information that reaches a pulse
   from upstream only, over about one region, and a response of the pulse
   to it.
5. **A test that needs no change to the model.** At a fork under D2,
   displace both fields by d along the ring, upstream in one arm and
   downstream in the other (the restart facility's substitution from a
   prepared state file), and continue under the unchanged drive. Predicted,
   for the pulse number over the following 200 time units, relative to the
   untouched run: downstream displacement by 5.8, 10, 17.5 and 25 length
   units loses 2.7, 4.0, 4.9 and 5.0 per cent (0.52 to 0.94 of the loss in
   I002's independent arm); upstream displacement by the same distances
   **gains**, by an amount the lag model puts at 0.76, 1.4, 2.7 and 3.8
   times the independent arm's loss, which is an upper guide because gains
   in number are slower than losses. The firm prediction is the sign and the
   asymmetry. If the upstream arm does not end above the untouched run,
   lead has no value for pulse number in M01 beyond avoiding a mismatch and
   the lag account of the number is wrong.

Script: `check_Q6_m01_numbers.py` (its part A tests the formula against a
direct simulation of the lag model, seven cases within 0.005; the rest are
consequences).

## What it does not show

- Scope: supplied predictors, one well-mixed stock, exogenous feed, linear
  and Gaussian except where a two-state supply or exact enumeration is
  stated. Nothing about how a forecaster arises.
- Standard: explanation. No model was built; M01 was not run.
- The exclusion of the loop is for this setting. It rests on the simplest
  account of building and on two variants. An account in which something
  moves durability with what is secured was not found and not excluded.
- Result 5b and 5c: full-information crowd, one-timescale feed; the
  limited-information case only for a reactive crowd without carry-over.
  Not shown for crowds reading a window of a stock with carry-over.
- Set by hand: the supply families and their parameters; the convex cost of
  modulation; the lossless store; mean effort 0.5; the loss rate.
- Things I am unsure about: whether treating pulse number as a first-order
  lag is adequate when gains and losses of pulses run at different speeds;
  whether the symmetric-carrier argument for D2 survives pulses that drift
  up a substrate gradient; and the general form (4.6), which was checked
  only where the supply has two states.

## Suggested next question

1. The test of item 5 above in M01. It is cheap, uses the existing restart
   facility, and decides whether lead has any value for pulse number.
2. In this framework: a crowd at a lead with limited memory on a stock with
   carry-over, the case I005's review found to matter and the one part D of
   `check_Q5` does not reach.
3. The transport derivation already proposed after I003, now with a
   question sharpened by Result 5: in space, is a consumer's position a
   source of a shorter lead (it meets the pattern later and can commit
   later), and is that the same privacy as privacy by place?
