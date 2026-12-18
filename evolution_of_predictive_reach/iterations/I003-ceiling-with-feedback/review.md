---
id: I003
date: 2026-12-18
status: reviewed
---

# Review: the ceiling on prediction where a subsystem alters its environment

Written by a reviewer who did not build the work. Everything I computed is in
`review/` beside this file: four scripts (`R1` to `R4`) and their outputs
(`out_R*.txt`). Numbers quoted below as mine come from those outputs.

Symbols, as in the theory file. The stock before harvest is u, the residual
left after harvest is x (it is also the public record), the feed is f with
autocorrelation a and innovation eps of variance sigma^2, and r is the
fraction of the residual carried to the next step. Consumers commit a harvest
equal to g times their forecast of the stock; g is the aggregate activity.
A(g) is the information the whole past holds about the next stock. theta is
the crowding coefficient: the fraction of the aggregate removal that a single
consumer's own uptake experiences. q is the information a consumer holds, Q
the ceiling and R the return number of the manuscript's reinvestment law
(K09). cv is the standard deviation of the stock over its mean.

## Summary of verdicts

| # | Result | Verdict | One-line reason |
| --- | --- | --- | --- |
| 1 | Bound q <= min{m, P} + T | **Stands**, as restated mathematics | The chain rule; the algebra is right; nothing in it is new except the reading |
| 2 | Closed form A(g), its fall on 0 <= g <= 1, A(g) <= A(0) for g <= 2, rise and divergence above 1 | **Stands narrowed** | Formula and both inequalities are right. The rise above g = 1 is real; the divergence is an artefact of linearity (exact information peaks at 2.57 nats and falls back to 1.09, against 1.01 undisturbed) |
| 3 | At g = 1 the residual is uncorrelated with what its maker held; lag k + 1 with coefficient a^(k+1); bounded sequence | **Stands narrowed** | Algebra right, and stronger than claimed for any iid noise. Needs a feed with a linear conditional mean, makers confined to a finite window of the record, and activity exactly at g = 1, which the theorist's own mass-action consumers overshoot. Largely known under other names |
| 4 | Valued part proportional to (1 - theta g); theta from mass action | **Stands narrowed** | Derivation right to first order. Holds only for information the crowd shares, and only while effort is rarely driven to zero |
| 5 | Fixed points of the law with a consumer-made ceiling; N readers; "mass-action crowding is the assumption responsible for saturation" | Fixed-point algebra **stands narrowed**; the attribution **does not stand as worded** | With crowding removed the nonlinear model still saturates. The N-reader result needs identical readers and is open-access rent dissipation |
| 6 | Uptake never exceeds the feed | **Stands** | Mass balance. Not new, and its two "checks" cannot fail |

No algebraic error was found in any of the six. The problems are in what the
headline sentences claim beyond the algebra, in three checks that test
nothing, and in attribution.

## Reproduction

All seven scripts in `checks/` were rerun (Python 3.13, one process).

| Script | Outcome |
| --- | --- |
| `check_T1_bound.py` | Output identical to `out_T1_bound.txt` |
| `check_T2_available.py` | Identical except one rounding-level figure (largest relative error 2.22e-15 here, 3.11e-15 committed) |
| `check_T3_whitening.py` | Identical except three "fixed point" errors of order 1e-15 |
| `check_T4_value.py` | Identical |
| `check_T5_law.py` | Identical |
| `check_T5b_range.py` | Identical |
| `sim_K14_nonlinear.py` | Identical |

The scripts import `common.py` from their own folder; in an environment that
sets Python's safe-path option that import fails unless the folder is put on
the module path. Every number in `report.md` that I traced (all of the Result
table and the Ablation section) matches the committed outputs.

Order (rule 1). `prereg.md` was committed at 00:38:33 (commit 8a9c94b) and has
not been touched since: it has exactly one commit. The first files in
`checks/` were committed at 01:13 (1a058a7); the earliest check scripts have
file times of 00:41, after the pre-registration. The pre-registration says
honestly that algebra had been sketched before it was written. The conjectures
were not edited afterwards, and the report lists where they failed. One
silent change of meaning: the pre-registration's C3 speaks of "the total over
all later stages"; the theory proves a bound on each stage, which is a
different statement (see Result 3 below).

Small record errors: the report's header lists seeds 0, 1, 7 and 20261218 but
`check_T5_law.py` also uses seed 3.

## Line-by-line check of the derivations

I redid each derivation independently on paper before reading the scripts.

**Result 1 (theory section 1). Correct.** Both lines of the proof are the
chain rule for mutual information: I(S;Y) <= I(S;E,Y) = I(S;E) + I(S;Y|E) and
I(S;Y) <= I(S,E;Y) = I(E;Y) + I(S;Y|E). (1.2) and (1.3) are standard. The
Gaussian closed form for T is right (I recomputed the conditional covariance
of the signal and the residual given the predictable part). Three remarks.
(i) The bound is an identity in disguise: I(S;Y) - I(S;Y|E) is the
co-information of the three variables, which is never larger than any of the
pairwise informations. It cannot be violated by any system, so the 4,000
random chains confirm the code, not a physical claim. (ii) T is conditioned
on the whole of the rest of the world, not on the target's own past, so
"transfer entropy" is the right family but the name needs the qualifier
"conditional on the full environment state". (iii) The brief asked for a
bound in terms of memory, the feed's predictability and the strength of the
feedback. T is not a function of feedback strength: it is zero for any
consumer whose state is a function of the public record, however hard it
harvests. Feedback strength enters through P = A(g). The honest summary is
"K01 with the closed-loop predictability in place of the environment's own,
plus the information the consumer's private state injects".

**Result 1b. Correct as an illustration, not checked.** The three numbers in
`check_T4_value.py` are one formula evaluated at hard-coded values; nothing
is simulated or compared.

**Result 2 (section 2). Correct.** The recursion p_{t+1} = c p_t + r eps_t +
a f_t with c = r(1 - g), the cross-covariance (r sigma^2 + a sigma_f^2)/(1 -
a c), and (2.1) all check. (i) and (ii) check. (iii) and (iv) are correctly
proved for a >= 0. For (v) I verified that the numerator of (2.1) at c = -1
equals sigma^2 (r + a/(1 + a))^2, which is positive, so the divergence at
g_c = 1 + 1/r is real for every a >= 0 in the linear model, and logarithmic.
Missing statements: class (F) assumes the feed itself is observed; and the
sentence "this is the only route found by which activity raises what there is
to know" overlooks g < 0 (harvesting less when more is expected), for which
c > r and A diverges at g = 1 - 1/r. Section 7 mentions that sign only to say
it has negative private return.

**Result 3a (section 3). Correct.** Cov(x, forecast) = (1 - g) Var(forecast)
follows from the definition of a conditional mean. The committed check (a)
does not test it: it compares two evaluations of Var(p), both multiplied by
(1 - g). My simulation does (R1, part 0): slopes 0.4994, 0.0013, -0.7000,
0.2043 against 0.5, 0, -0.7, 0.2, each within three standard errors.

**Result 3b. Correct, and stronger than stated in one direction.** With
weights b_j on the record, (1 - aL)(1 + b_1 L + ... + b_k L^k) x = eps is an
autoregression of order k + 1; orthogonality zeroes the autocovariances at
lags 1 to k; the Yule-Walker equations then zero the first k coefficients;
matching powers gives b_j = a^j and the last coefficient a^(k+1). The
residual then splits into k + 1 interleaved chains driven by disjoint sets
of innovations, so x_t is *independent* of the k symbols its maker held for
any iid innovation law, not only a Gaussian one. R1 part (a) confirms this
for Gaussian, exponential, uniform and two-point noise: all thirty-two
linear and nonlinear dependence statistics at the held lags lie within 2.6
standard errors of zero, while lag 3 shows 0.512. The theory's caveat "independence
needs Gaussian noise" is therefore too cautious about the noise and not
cautious enough about the feed (next section).

**Result 3c. Correct for each stage; "total" is not what is proved.**
Var(u) = (r^2 + 2ra) Var(x_k) + sigma_f^2 checks, and so does the chain of
inequalities, so every community's forecast variance is at most the
untouched stock's. That is a bound on a rate at each stage. Nothing is
summed. One natural sum, the gain to the first reader of k + 1 symbols
entering a community of k-symbol readers, added over all k, is 6.11 sigma^2
at a = 0.9 against 4.26 for the untouched feed's predictable variance, and
18.8 against 9.26 at a = 0.95 (R4 part d). So with no carry-over (r = 0) the
pre-registered "total over all later stages is bounded by what full
information gets from the untouched signal" is false under that reading. The
gains are successive and each one disappears when the community catches up,
so they need not be added; but then the word "total", and "sums to no more"
in candidate principle 2, should go.

**Result 4 (section 4). Correct to first order.** Uptake of consumer i is
e_i U phi(E) with phi(E) = (1 - e^-E)/E; expanding to second order in the
fluctuations and keeping the terms that contain the consumer's own
modulation gives Var(forecast) phi (1 - theta g) with theta = -phi'/phi =
1/E - 1/(e^E - 1). I confirm theta -> 1/2 - E/12. The claim that activity
stops short of the instability, 1/theta < 1 + e^E/r0, was only checked on a
grid (smallest margin 0.0001). It can be proved: for r0 = 1 it is equivalent
to 2E < e^E - e^-E, that is E < sinh E, true for every E > 0; smaller r0 only
helps. Two conditions are missing and both matter; see "Hidden assumptions".

**Result 5 (section 5). Algebra correct given what is assumed.** A positive
fixed point exists when R0 > 1 because R -> R0 as q -> 0 and R = 0 at g =
1/theta < g_c. With N readers, q* = g*/(N chi) -> 0 forces R(g*) -> 1. The
bound q* <= Q(0)(1 - 1/R0) for g* <= 2 follows from Result 2(iv). The random
scan behind "exactly one fixed point" drew theta from [1/2, 1] independently
of r, which excludes every mass-action case with effort that is not small
(theta below 1/2). I ran the missing scan (R4 part e): 400 sets with theta =
theta(E) and r = r0 e^-E, all with exactly one fixed point, none above K09's
value, nine with g* above 2.

**Result 6 (section 6). Correct.** Taking means of the recursion gives (6.1);
W <= feed because h_w(1 - r0) <= 1 - r0. It needs a stationary state with
finite means.

## Built-in answers

Rule 7 says nothing in a model's rules may refer to prediction. This
iteration has no model on the register, but the question still applies to
the derivation's consumers, and the answer is that **their rule does refer
to prediction**: assumption 4 defines them as computing the conditional mean
of the stock, and assumption 3 makes their harvest proportional to it. What
depends on this:

- Result 3 depends on it entirely. Orthogonality of the residual is the
  defining property of the conditional mean. If the consumers respond to the
  record by any other fixed rule, nothing is whitened.
- Result 4 depends on it by construction: the "valued part" is defined as
  the part of uptake that covaries with the forecast.
- Result 2 does not depend on it in kind. A harvest proportional to the
  stock actually met, with no commitment and no forecast, gives the same
  closed-loop coefficient c = r(1 - g) and the same fall of predictability
  with activity (my algebra; not run).
- Result 5 inherits it and adds two further rules put in by hand: the
  logistic law, and assumption 9 (activity proportional to the trait).

The report says in "What it does not show" that the consumers and their
forecasts are supplied. That is the right disclosure, but it should be made
where rule 7 is discussed: this is a derivation about *supplied predictors*,
at the explanation standard, and cannot be cited as evidence that prediction
arises or is selected.

The payoff does not reward prediction by rule. Uptake is mass action, and
whether a forecast pays is an output. That part is clean.

## Hidden assumptions

Assumed without a number, or numbered without their consequence drawn out.

1. **Makers are confined to a finite window of the record (inside
   assumption 5).** The "graded sequence" of Result 3b exists only for this
   class. In a community of k-symbol readers, a reader of k + 1 symbols gets
   *everything*, and so does a reader who keeps just three numbers: the last
   two symbols and its own last forecast, because f_{t-1} = x_{t-1} +
   forecast_{t-1} - r x_{t-2} exactly. R4 part (d): residual variance 0.997
   to 1.000 against 1 for full information, at every k, for both. In the untouched
   stock two symbols already give full information. So depletion does not
   leave "higher-order structure intact"; it hides the feed one lag deeper
   in a record that the makers' own harvest has filtered, and a recursive
   memory of fixed size is never behind. Stated in terms of memory capacity
   and not window length, the sequence has one step. That agrees with P17
   ("one further step and almost never a second") and weakens the claim to
   have derived the relay's ladder.
2. **The feed has a linear conditional mean.** For a feed that is a hidden
   two-state signal plus noise, linear k-symbol makers at g = 1 leave a
   residual that is linearly uncorrelated with their symbols (to 0.0002) but
   that a nonlinear reader of *the same* symbols predicts, with out-of-sample
   R^2 of 0.039 (k = 1), 0.091 and 0.020 (k = 2, two noise levels), 0.093
   (no carry-over) (R1 part b). "Unpredictable to the capability that
   produced it" holds only if capability includes the function class, and
   the makers use the true conditional mean.
3. **Everyone knows everyone's weights.** The equilibrium of 3b is
   self-consistent: each reader's regression presumes the others' harvest
   rule. The theory notes that plain best-response iteration is unstable for
   a^2 > 1/2 and damps it by hand. Whether consumers would reach the
   equilibrium is not shown.
4. **g = 1 is not where the theorist's own consumers stop.** Under mass
   action the private value of one more unit of modulation is positive until
   g = 1/theta, which is at least 2. Summing the same second-order expansion
   over all consumers, the part of *total* uptake attributable to forecasts
   is proportional to g(1 - g/2) at a given forecast variance (my algebra,
   confirmed by exact quadrature to four decimals for mean efforts 0.05, 0.2
   and 1; R4 part f): largest at g = 1 and zero at g = 2. So the whitening point
   is the optimum of a sole owner, and unrestricted competitors go to twice
   that activity, where the record carries the pattern reversed at full
   strength and A(2) = A(0) exactly when a = 0. Candidate principle 2
   ("consumers that gain from a forecast shorten the correlation time of the
   stock") therefore holds only while activity is held below g = 2 by cost.
   The theory says "With sequential access they stop at g = 1"; it should
   say as plainly that under assumption 6 they do not.
5. **(1 - theta g) applies only to information the crowd shares.** The
   derivation sets the covariance of a consumer's forecast with the others'
   modulation equal to g times its own forecast variance. That is true only
   if its forecast is the crowd's or coarser. For a consumer whose forecast
   refines the crowd's, the valued part is phi [Var(own) - theta g
   Var(crowd)]. Exact quadrature (R4 part c): at the crowd's g = 1/theta, a
   consumer with as much private forecast variance again keeps 0.500 of the
   undisturbed value per unit, one with nine times as much keeps 0.900. So
   "the valued part is zero at g = 1/theta" is a statement about commonly
   held information. Information the crowd lacks keeps its full value. This
   matters for the root: the crowd's activity does not remove the incentive
   to know more than the crowd.
6. **Small fluctuations, and effort that never reaches zero.** The linear
   model allows negative harvest. In a nonlinear mass-action model with a
   positive feed, a positive stock and effort clipped at zero (R2): at stock
   cv 0.02 everything agrees with the formulas to 0.01. At cv about 0.10
   whitening at g = 1 still holds (slope -0.010 against 0) but the value at
   g = 2 is 0.142 of its undisturbed size against a predicted 0.033, and it
   stays positive to about g = 3.8, well beyond both 1/theta = 2.07 and the
   linear instability at 2.29. At cv 0.32 to 0.41, for g = 1 and 2, effort is
   at zero on 15 to 42 per cent of steps, the slope at g = 1 is -0.07, and
   the value formula is off by 0.09 to 0.15. So "activity stops short of the instability" and
   "the valued part is zero at g = 1/theta" are first-order statements; once
   fluctuations reach a tenth of the mean, clipping relieves the crowding.
7. **The private case treats one class as many competitors.** R(g) = R0 (1 -
   theta g)^2 is the return to a member who takes the others' activity as
   given. A single consumer on its own stock would internalise its own
   depletion and never reach negative marginal value. "Private" in section 5
   means "a class that does not share its stock with other classes", not "a
   sole owner".
8. **Assumption 9 replaces a relation the model already has.** With the
   convex cost of assumption 7, each consumer's best modulation is phi (1 -
   theta g)/k, so aggregate activity is bounded by G/(1 + theta G), with G
   set by numbers, mean stock and cost, whatever q is. Making g proportional
   to q without limit is what lets the no-crowding branch run away. The
   theory lists assumption 9 as assumed; it does not say that the model's
   own incentives contradict it at large q.

## Is grafting the model's functions onto K09's law legitimate?

Partly. The brief asked for exactly this substitution, so doing it is not a
fault. But two things should be said.

First, the conclusion "finite fixed point" is inherited, not derived. The
logistic factor (1 - q/Q) guarantees q* < Q, so the loop saturates unless Q
itself diverges on the range where the return is positive. Under mass action
it does not, and that single fact (Q bounded on 0 <= g < 1/theta) is the
whole content of the saturating branch.

Second, the model's own return function is not logistic. Theory (4.4) makes
the return proportional to (1 - e^(-2q)): concave, with positive slope at
the ceiling. Running the law with that function (R4 part a), and the same
small-q behaviour, gives the same threshold and finite fixed points of
similar size (0.078, 0.345, 0.781 against the graft's 0.081, 0.323, 0.637 at
R0 = 1.5, 4, 20 and chi = 0.5), but several now sit *at* the ceiling A(g):
the trait is then limited by what exists to be known, not by diminishing
returns. The classification survives; the quoted fixed-point values are
properties of the logistic form.

## Is mass-action crowding the assumption responsible for saturation?

No, not as the report words it. Removing only that assumption, with the
supply still fixed (K14, P09), does not remove saturation; something else
then caps the loop. Evidence (R3, the theorist's own no-crowding "pulse"
geometry, run far past the instability):

- Information about the next stock rises from 1.01 nats to a maximum at g =
  3 and then falls. Measured exactly (the stock is forecast plus Gaussian
  noise in this model, so the information is an entropy difference), the
  maximum is 2.57 nats and for every g from 6 to 200 it is 1.09 nats: back
  to the undisturbed level. The theorist's "Gaussian-equivalent" figure is
  an upper bound; it is close at g = 3 (2.61) and wrong beyond (2.40 against
  1.09), because the stock becomes bimodal.
- With a feed fluctuation of 20 per cent instead of 5, the maximum is 1.19
  nats against 1.01, and the private return to modulation never exceeds 1.7
  times its undisturbed value (against 28 times at 5 per cent). The size of
  the excursion is set by the ratio of mean stock to noise.
- Closing the theorist's own law (5.1) on the measured Q(g) and R(g): for
  every R0 and chi tried the trait ends at a finite stable fixed point. At 5
  per cent noise and chi = 2 there is a second, higher one (q* about 2.4
  nats at g about 4.8, against 0.10 to 0.44 for the lower); at 20 per cent
  noise there is only the low one. dq/dt is negative at the largest g in
  every case.

So the accurate statement is: mass-action crowding keeps the loop inside the
linear regime, where K09's fixed point is finite and below its undisturbed
value; without it the loop can jump to a second finite state whose level is
set by the non-negativity of the stock and the noise in the supply. Both
branches saturate. What crowding decides is *which* cap binds. The theory
file says "to the edge of the linear model" and section 6 half-concedes
this, but the report's bold sentence and candidate principle 3 do not.

What g > 1 means physically: consumers remove more than the excess they
forecast, so a stock forecast above its mean is left below it. That is
overcompensation, not anything unphysical, and it needs only that absolute
harvest stay below the stock. The rise of A between g = 1 and g_c is real
while fluctuations are small. The divergence is not: it is the amplitude of
a period-two instability, which the linear model lets grow without limit.

## Tuning

Set by hand: linearity, Gaussian noise, an AR(1) feed, one-step commitment,
a well-mixed stock, the logistic law, assumption 9. Moving them: noise law,
no effect on Result 3 (R1a); feed with nonlinear conditional mean, Result 3
weakens (R1b); fluctuation size, Results 3 and 4 hold to cv about 0.1 for g
<= 1 and fail earlier for g near 2 (R2); the law's functional form, numbers
move and classification does not (R4a); identical readers, see next.

**N readers that are not identical** (R4 part b). With three types of
return number 20, 10 and 5, N of each on one stock: at N = 1 the weakest
type is already at zero; at N = 10 the middle type is too; for large N
total activity goes to 0.911, the value at which the *best* type alone sits
at its threshold, and only that type's trait falls as 1/N (0.0179 at N =
100). Integration from equal small seeds confirms the exclusion (the other
two traits fall below 1e-80). "Each reader's trait falling as 1/N" is the
identical-reader special case of competitive exclusion: the type that can
persist at the lowest return coefficient displaces the rest.

## Measurement

The exact checks are sound. Three committed checks cannot fail and should
not be cited as evidence:

- `check_T3_whitening.py` part (a) compares a quantity with itself.
- `check_T5_law.py` part (5), the "K14 control in the law", computes (1 -
  eta) times a constant and observes that it is largest at eta = 0. The
  theorist caught the same fault in the first simulation control and fixed
  it there, but not here. The report's sentence "with the lineage's return
  held at a matched constant, net return is greatest at zero reinvestment
  for every chi" is true by construction.
- "Uptake never exceeded the feed in any run" is guaranteed by a simulator
  that conserves mass. The informative output of `sim_K14_nonlinear.py` is
  the split of the rise in uptake (0.909 against 0.816 of the feed) into
  0.017 from the covariance of harvest with stock and the rest from a
  higher mean harvest; that split is sound.

The "Gaussian-equivalent information" is not the information once the stock
is non-Gaussian; see above.

## Alternative explanations

- The lag-(k + 1) ladder is a property of an invertible linear filter read
  through a finite window, not of depletion as such (hidden assumption 1).
- The no-crowding "growth" is the linear model's instability (above).
- The public-record result is entry until surplus is gone, which needs no
  information-theoretic argument.

## Novelty

Reading levels. *Read*: I read the text. *Tool summary*: a fetch tool's
model read the page and answered my questions; I did not see the text.
*Knowledge*: from the reviewer's knowledge, not checked against the source.

| Result | Is it new? | Known under what name | Reading level |
| --- | --- | --- | --- |
| 1, the bound | **Restated mathematics.** | Chain rule and data processing; equivalently "co-information is at most each pairwise information" (interaction information, McGill 1954). T is a transfer entropy (Schreiber 2000) conditioned on the full environment; (1.3) bounds it by the one-step information from action to environment, whose maximum over policies is empowerment (Klyubin, Polani and Nehaniv 2005); directed information (Massey 1990) is the multi-step sum | Knowledge, all of these |
| 1, the reading | The physical reading (excess over K01 is the consumer's own imprint) is new to the ledgers. Still 2009, "Information-theoretic approach to interactive learning" (arXiv:0709.1948), optimises prediction against complexity for a learner whose actions feed back; its abstract contains no bound or decomposition of this kind | Tool summary of the abstract only. The body was not read, so I cannot exclude the decomposition there |
| 2, A(g) | The closed form is elementary and I know no source for this exact expression. That proportional negative feedback shortens closed-loop correlation is textbook control. **New as a formula, not as a fact.** | Knowledge |
| 3a, whitening at g = 1 | **Known.** The orthogonality principle of linear prediction and the whiteness of innovations (Wold; Kailath's innovations approach). In control: under minimum-variance control with a delay of one step the controlled output is the one-step prediction error (attributed to Astrom 1970). In economics: properly anticipated prices fluctuate randomly (Samuelson 1965), efficiency relative to an information set (Fama 1970), and the cobweb model with rational expectations, where production committed one period ahead on a forecast leaves an unforecastable price (Muth 1961); the stock model is formally that model with storage. In fisheries: constant-escapement harvesting under stochastic recruitment (Reed 1979), of which g = 1 is the linearisation; R2 shows the exact escapement rule whitens the nonlinear model (correlation -0.002 at cv 0.10, against -0.013 for the linear rule) | Knowledge. Two pages fetched on minimum-variance control (a DTU lecture and arXiv:2108.11336) did **not** state the result; the second gives the equation it follows from (tool's reading). For Reed 1979 only the bibliographic record was reached |
| 3b, nothing left at the maker's memory, structure at memory + 1 | **Known in substance.** Savit, Manuca and Riolo, "Adaptive competition, market efficiency, phase transitions and spin-glasses" (arXiv:adap-org/9712006; minority game): in the crowded phase the outcome conditioned on the last m outcomes carries no information for the memory-m agents who generate it, while conditioning on m + 1 does, and that information is not available to its makers; they call the market efficient in that phase | Tool summary of the whole preprint, reported with section and figure references (Fig. 3a, 3b; pp. 6-7, 12) |
| 3b, the coefficient a^(k+1) and the weights a^j | The explicit linear solution I have not seen. It is the equilibrium of agents fitting a k-lag autoregression to a process their own forecasts shape; economics calls such fixed points restricted-perceptions or consistent-expectations equilibria. **Probably new as a worked example.** | Knowledge |
| 3c and the ratchet telescoping | Bounded per-stage variance: K22 restated, as the report says. The telescoped work bound is a one-line consequence of Boyd et al.'s inequality and is the theorist's own; I found no statement of it in what I read of the source | See next section |
| 4, theta | phi(E) = (1 - e^-E)/E is the catch equation of fisheries (Baranov), and theta is the elasticity of catch per unit effort with respect to total effort. The factor (1 - theta g) is a price-impact or Cournot term. **Known building blocks; the application to the value of a forecast is new to the ledgers** | Knowledge |
| 4, value falls to zero as others use the same information | **Known**: Grossman and Stiglitz 1980, if prices reflected all information nobody would be paid to gather it; in ecology, the ideal free distribution, where consumers settle in proportion to resource input and intake rates equalise | Tool summaries of the Wikipedia pages "Grossman-Stiglitz paradox" and "Ideal free distribution"; originals not read |
| 5a, the classification | **New to the programme**, with the narrowing above | |
| 5b, N readers | **Known**: open-access dissipation of rent (Gordon 1954), the tragedy of the commons (Hardin 1968). The sole-owner optimum at g = 1 against the open-access point at g = 2 (hidden assumption 4) is the linear-fishery result that open-access effort is twice the rent-maximising effort. With unequal readers it is competitive exclusion by the lowest sustainable resource level (Tilman's R* rule) | Knowledge |
| 5 against Lee, Flack and Krakauer 2024 (KL03) | The theory's section 7 is fair on the repository's note: their feedback has a chosen sign, here the sign follows from mass balance, and the public case ends without surplus in both. One correction: "their ratchet has no counterpart here" should be limited to competing consumers. A sole owner here has no reason to stabilise either, but for a different reason (the stock has no growth of its own, so leaving it has no return) | Repository note only; source not reopened |
| 6 | **Not new**: mass balance; same kind as K06 | |

Plainly: Results 1, 3a, 4's vanishing value, 5b and 6 are restated
mathematics or known results with a new physical reading. The qualitative
content of 3b is in the minority-game literature. What looks new is the
explicit closed-loop solution (A(g), the a^(k+1) rule), the crowding
coefficient applied to the value of a forecast, and the classification of
K09's law under a consumer-made ceiling. The report's own Novelty section is
candid about rows 1 and 3a; it should add the minority game, the rational-
expectations and minimum-variance literatures, and open access.

## The ratchet question (Boyd, Mandal and Crutchfield 2017)

Sources and levels. (a) `/tmp/l005/boyd2017.txt`, a text extract of the
preprint (arXiv:1609.05353, version of 11 March 2017) made by an earlier
agent: I **read directly** the abstract, the introduction with equations 1
to 3 and its numbered summary, section III B and C around equations 7 to 12,
the opening of section IV A, and the closing discussion of chained ratchets.
(b) The ar5iv rendering returned by a search, characters 200,000 to 314,000,
through the fetch tool's summary: conclusion and Appendix A. (c) The
coordinator's summary of the first 100,000 characters. Appendix B, which
holds the proof of the main inequality, was **not read** by anyone; the
ar5iv page did not serve it in the parts fetched.

| Question | What the source supports | Level |
| --- | --- | --- |
| Is work per symbol bounded by kT ln 2 times the change in entropy rate? | **Yes.** Equation 1: the asymptotic average work per cycle is at most kT ln 2 times (output entropy rate minus input entropy rate). Stated for finite-state ratchets; the paper says infinite-state ratchets can exceed it. Finite ratchets do not reach the bound | Read (a); proof and its conditions not read |
| Can a memoryless ratchet use only single-symbol statistics? | **Yes, exactly.** For a single-state ratchet the work depends on the input only through its single-symbol distribution; the authors say such ratchets are insensitive to correlations in the input | Read (a) |
| Does a lower-memory stage leave higher-order structure intact? | **No, not supported.** Equation 9, by data processing: a memoryless ratchet acts as a memoryless channel, and the information each output symbol shares with its past is at most that of the input. The conclusion says memoryless ratchets can "only destroy" temporal correlations. The inequality allows equality, so "always degrades" would also overstate it | Read (a), and tool summary (b) for the conclusion |
| Is a chain of ratchets analysed? | **No.** It is proposed as a way to approach the bound and the analysis is deferred. The authors add that copies of the optimal memoryless ratchet in series need not approach it, even with infinitely many | Read (a); tool summary (b) agrees |

Judgment of the theory's subsection. It reports the source correctly and
already withdraws the pointer's third claim. The telescoped bound (total
work of a chain at most kT ln 2 times the tape's redundancy) is a valid
consequence of equation 1 applied stage by stage, provided each stage is a
finite ratchet with a stationary input; that proviso should be written. So
the *bounded total* can rest on this paper. "Structure left for a greater
memory" cannot: it stands only on the theorist's own 3b, and there only for
an invertible linear filter read through a finite window.

## Does the claim match the evidence

Standard claimed: explanation, within a stated model. That is the standard
met for Results 2, 3, 4 and 6. For Result 5 it is met for the fixed-point
algebra and not for the attribution of saturation to one assumption.

Scope and status, result by result.

- Rows 1, 2, 3, 4, 6: "physics alone" is acceptable in the sense that no
  heredity is assumed. It should be read with the rule-7 note: forecasters
  are supplied.
- Row 5: "physics alone for fixed N" is too generous for 5c and 5d. K10 is
  stated for "private, vertically inherited returns" to an "investing
  lineage"; anything that uses it is heredity-assumed.
- Row 3's status "proved in the linear setting ... (independence needs
  Gaussian noise)" should read "independence holds for any iid innovations;
  the result needs a feed with a linear conditional mean and makers
  confined to a finite window of the record".

Headline statements stronger than what was shown.

1. "Which assumption is responsible for saturation. Assumption 6." Not
   shown; see above.
2. Candidate principle 3: "Remove that and the information can grow." It
   rises to a bounded level and then returns to about its undisturbed value.
3. Candidate principle 2: "Complete exploitation leaves a residue
   unpredictable to the capability that produced it, and what remains for a
   greater capability shrinks at each stage and sums to no more than the
   untouched supply offered." Three overstatements: "complete exploitation"
   is the knife-edge g = 1 that competing mass-action consumers pass
   through; "capability" must include function class and exclude recursive
   memory; "sums" is not proved.
4. Row 2 and section 2: "consumers that exploit a forecast shorten the
   correlation time of what they exploit". True for 0 < g < 2 only, and the
   free-entry end point under mass action is at g >= 2.
5. Row 4: "the valued part is zero at g = 1/theta". For shared information,
   at small fluctuations.
6. "Constraint 4. True with conditions": acceptable, but the conditions
   listed omit the two that matter most (hidden assumptions 1 and 4).

D015 and KL07. Nothing claims net gain. The wording section of the theory
defines "return" as cost avoided or substrate taken before it decays, and
Result 6 bounds uptake by the feed. Two phrasings drift: "consumers that
gain from a forecast" (candidate principle 2, section 2, section 4) and "a
consumer's return per unit of modulation 28 times its undisturbed value".
In both the quantity is one consumer's *share* of a fixed supply, taken
from other consumers or from decay. Say "secure a larger share" and say of
the factor 28 that it is a redistribution: the same run attributes 0.017 of
the feed to forecasts in total. The report does say "free energy is not
computed"; uptake of substrate stands in for it throughout.

## Bearing on the root question

If it stands, the derivation tells the programme that in a single well-mixed
stock under a fixed supply, with forecasters supplied, the loop from
prediction to more prediction is closed off in three independent ways: use
of a forecast lowers what there is to know, shared information loses its
value as it is used, and what the consumers jointly secure because of
forecasts is a few per cent of a supply that was there all along. The only
information consumers create is about their own overshoot, and it is
bounded and collectively worthless. The most important thing it leaves
undone is the one P09 already names: nothing in the setting lets a forecast
open access to supply the undisturbed environment did not offer, so this is
a no-go for a fixed, well-mixed supply and not for self-reinforcement in
general. Next to that, hidden assumption 5 shows that information the crowd
lacks keeps its full value, so the question worth carrying into a spatial
model is not only whether crowding weakens, but whether transport keeps
supplying information that is private to where a consumer is.

## Reviewer's checks

| Script | Aimed at | Finding |
| --- | --- | --- |
| `R1_whitening_beyond_gaussian.py` | Result 3 outside the Gaussian case | (0) 3a confirmed by simulation. (a) With exponential, uniform and two-point noise the residual is independent of the held symbols (largest of 32 statistics is 2.6 standard errors). (b) With a two-state feed, linear makers leave 2 to 9 per cent of residual variance predictable to a nonlinear reader of the same symbols |
| `R2_nonnegative_nonlinear.py` | Negative harvests; first-order value formula away from small fluctuations | Agreement to 0.01 at cv 0.02. At cv 0.10, value at g = 2 is 0.142 against 0.033 and stays positive to g about 3.8. At cv 0.3 to 0.4 effort is at zero on 15 to 42 per cent of steps and both formulas drift. The exact constant-escapement rule whitens at cv 0.1 (-0.002) and drifts once clipped (+0.057 at cv 0.3) |
| `R3_no_crowding_nonlinear_cap.py` | Whether removing only crowding removes saturation | It does not. Exact information peaks at 2.57 nats (5 per cent noise) or 1.19 (20 per cent) and returns to 1.09 or 1.01. The theorist's law closed on the measured functions always has a finite stable fixed point |
| `R4_law_readers_memory.py` (a) | The graft of the logistic law | Classification survives the model's own concave return; numbers change; some fixed points sit at the ceiling |
| (b) | Unequal readers | Exclusion of all but the type with the highest return number |
| (c) | A consumer better informed than the crowd | Keeps value in proportion to the forecast variance the crowd lacks, at the crowd's g = 1/theta |
| (d) | What "k symbols" is doing | k + 1 symbols, or three recursively kept numbers, give full information at every stage; sum of entrants' gains exceeds the feed's predictable variance for a >= 0.9 |
| (e) | Uniqueness of the fixed point under mass action proper | 400 of 400 unique; none above K09's value; 9 with g* above 2 |
| (f) | Where the whitening point sits among the consumers' incentives | Forecast-attributable total uptake is proportional to g(1 - g/2): greatest at g = 1, zero at g = 2 |

Not done: no spatial check (out of scope here as it was for the theorist);
no simulation of consumers *learning* the 3b equilibrium; Appendix B of the
ratchet paper not read; the originals of the works marked "knowledge" in the
novelty table not opened. Two fetches failed to produce what I looked for
(the minimum-variance statement; the abstract of Reed 1979) and are recorded
in the table.

## Objections and resolution

| Objection | Severity | Resolution |
| --- | --- | --- |
| "Assumption 6 is responsible for saturation": removing it does not remove saturation in the nonlinear model (R3) | High | Reword in report, theory 5a and candidate principle 3: crowding decides which cap binds; without it the cap is the non-negativity of the stock and the noise in the supply. Cite R3 or rerun it |
| The no-crowding branch's information is reported with a Gaussian-equivalent measure that overstates it beyond g = 3 (2.40 against 1.09 nats) | Medium | Report the exact entropy difference, which this model permits |
| Result 3b's ladder exists only for finite-window readers; a fixed recursive memory or one more symbol recovers everything at every stage (R4d) | High for the claim to have derived the relay's rule; none for the algebra | State the memory class as a numbered assumption; say the sequence has one step in terms of memory capacity; drop "leaves the higher-order structure intact" |
| g = 1 is not selected by the theorist's own incentives; competing mass-action consumers go to g = 1/theta >= 2, where the record is as predictable as the untouched stock | High for candidate principle 2 | State that whitening is the sole-owner optimum and that unrestricted competition overshoots it; restrict "shorten the correlation time" to g < 2 |
| (1 - theta g) holds only for shared information (R4c) and small fluctuations (R2) | Medium | Add both conditions to Result 4 and row 4; add the general formula with the crowd's forecast variance |
| Rule 7: the consumers' rule refers to prediction | Medium | Say so under "Check on built-in answers"; the standard is explanation with supplied predictors |
| Three checks cannot fail: T3 part (a), T5 part (5), "uptake never exceeded the feed" | Medium | Replace T3(a) with a simulation (R1 part 0 does it); delete T5(5) or replace it with a control that could come out otherwise; describe the uptake bound as an identity |
| "Total over the sequence" is not proved, and one natural total exceeds the bound (R4d) | Medium | Say "each stage" and remove "sums"; record under Deviations that C3's wording was changed |
| Result 5's quoted fixed points depend on the logistic form; assumption 9 contradicts the model's own cost-limited activity | Medium | Say so in "Limits of 5"; R4a can be cited for the robustness of the classification |
| N-reader result assumes identical readers (R4b) | Low | State it; note exclusion otherwise |
| Random scan for uniqueness excluded mass-action values of theta below 1/2 | Low | R4e fills the gap; cite or rerun |
| "1/theta < g_c" only checked on a grid | Low | Proof: equivalent to E < sinh E |
| Novelty section omits the minority game, rational expectations and the cobweb model, minimum-variance control, constant escapement, open access | Medium | Add them; a literature request should confirm the items marked "knowledge" before any of rows 2 to 5 is called new outside the ledgers |
| 5c and 5d labelled physics alone | Low | Label heredity assumed |
| "Gain", and "return 28 times", read as more than a share | Low | Reword as share of a fixed supply |
| Section 2(v) calls overshoot the only route to more available information; g < 0 is another | Low | Mention it with its negative private return |
| Report header omits seed 3 | Low | Add it |

## Required changes before assessment

1. Withdraw or reword the attribution of saturation to assumption 6, in the
   report's bold paragraph, theory 5a and candidate principle 3.
2. Number the finite-window memory class and the linear-conditional-mean
   feed as assumptions of Result 3, and rewrite the answer to constraint 4
   and candidate principle 2 accordingly, including that g = 1 is not where
   competing mass-action consumers stop.
3. Add to Result 4 that the factor applies to shared information at small
   fluctuations.
4. Remove or replace the three checks that cannot fail.
5. Replace the Gaussian-equivalent information in the simulation with the
   exact figure.
6. Extend the Novelty section with the prior art named above and mark each
   of the six results as restated, known in substance, or new.
7. Add the rule-7 statement and the scope correction for 5c and 5d.

With these, Results 1, 2, 4 and 6 can be recorded as they stand, Result 3 as
narrowed, and Result 5 as a classification within the linear regime with
the saturation of the no-crowding branch left to the nonlinearity.
