---
id: I009
date: 2026-12-18
status: reviewed
---

# Review: durability, lead and forecasting under competition

Written by a reviewer who did not build the work. Everything the reviewer
computed is in `review/` (`rlib.py`, `R1` to `R4`, each with its output
file); the reviewer's model code is independent of `checks/common.py`.

**Scope and wording.** Heredity is assumed and predictors are supplied in
everything reviewed and in everything added here. Every "value" is a share
of a supply fixed from outside, or persistence. Nothing below is evidence
that prediction arises.

**Symbols.** U: the stock. F: the feed (mean 1); sigma: its log-amplitude;
tau: a timescale of the feed. A **design** is a population of units of one
size; K: its capacity; S: its reserve. lambda: loss rate of capacity; T =
1/lambda: the turnover time, also the design's **lead**. phi: uptake
coefficient; beta: the cost of durability (phi falls as size^(-beta)).
delta: leak rate of the reserve; epsilon = delta/lambda. rho: build rate.
eta: yield. m: the build decision. **U\***: the break-even stock, the
constant stock at which a no-forecast design neither grows nor shrinks;
**gap**: a design's U\* over a competitor's, minus 1. **Resident**: the
design that holds the stock; **rare design**: one that sees the stock and
does not change it. **Rescued**: fails without the signal, invades with it.
H: half-saturation stock in the reviewer's extension, where uptake per unit
capacity is phi U / (1 + U/H); H infinite is the theorist's class (mass
action, linear in U). **Matched removal**: the same rule fed a signal with
the same law and no relation to the stock. **Oracle**: the true future
stock averaged over a design's own turnover kernel. **Perfect-foresight
optimum**: the best build path given the whole future of the stock.

## Summary of verdicts

| # | Answer | Verdict | One-line reason |
| --- | --- | --- | --- |
| 1 | With no forecast one design persists, the one with the lowest U\*; no two coexist; only loss that does not fall with size limits durability | **Stands, for uptake linear in the stock** (restated theory, correctly restated) | Reproduced from independent code: 0 mutually invasible pairs of 112 with mass action. With saturating uptake it fails on both counts: 37 of 448 no-signal pairs are mutually invasible (gaps to 20 per cent; six of six joint runs keep both), and in 54 the design with the *higher* U\* is the only invader (R2) |
| 2 | A signal lowers U\* by a few per cent, under a proved ceiling; a design more durable than its reserve gains nothing from timing; a long-lead design can be rescued within 4 to 6 per cent, a shorter-lead one over a band several times wider; what is worth forecasting is the stock | **Stands narrowed** | Both proofs are correct, with conditions the report does not state (below). The bands are reproduced, survive optimisation in the theorist's setting (exact optimum: long-lead to 6 per cent, one case at 10; short-lead to 22), and are the same at the pre-registered build rate. They are not constants: the long-lead band runs from zero (leakier reserve) to 21 per cent (amplitude 1.0), and "several times" is 2 at the optimum. Most of the rescue by "signals from the stock" is tracking of the present stock, not anticipation. "Value per unit of capacity falls with size" is a corollary of the ceiling, not a finding |
| 3 | A resident's turnover removes the stock's structure slower than its response time, with no forecast; so value moves to the shorter lead; fast and slow coexist only when one holds a signal the other lacks | **Stands narrowed; the last clause does not stand outside linear uptake** | The linearisation is right (rederived). In the nonlinear model it holds within 17 per cent at sigma up to 0.3 and tau = 100; at sigma 0.6, where the bands were measured, the fastest resident leaves 2.1 times the predicted variance; at tau = 10 the formula overstates by 12 to 28 per cent; a fast saturating resident leaves 3 to 6 times as much and a slow one amplifies it. Coexistence without any signal exists under saturating uptake (R2) |
| 4 | No loop; one step toward larger designs only if memory costs a fixed amount per unit | **Stands narrowed** | Reproduced; unchanged in sign at the pre-registered build rate (four scenarios rerun). The shadow test is applied as the library specifies. But in this class the ceiling already bounds any timing gain by lambda minus delta per unit time, which falls with size, so the negative is largely entailed by the one decision allowed. A second decision (which kind of capacity to build) has value beyond timing in 18 of 18 cells with perfect foresight (R3) |
| 5 | The class: one well-mixed stock, uptake linear in the stock, timing of building the only decision; nothing excluded beyond it | **Stands** | Accurate and complete as a list. Three headline sentences (In brief 1, 3, and candidate principle 5) state results without the class in the sentence, and those are the sentences that fail outside it |

Fourteen loop scenarios were run (A to N), not seventeen: eleven with a
cost of memory per unit of capacity (the report says twelve) and three
with a cost per unit (E, L, N).

**The measure.** Neither matched removal nor advantage over no forecast is
the right quantity. Both overstate; the programme should use the value of
information with both sides optimised (section "The measure"). The ledger
results that used matched removal (I003, I005) are not changed in sign;
their positive values are gross of the cost of modulation.

## Reproduction

Every script was rerun from a scratch copy of `checks/` and `runs/` (so
that no committed file was touched) and compared with the committed output,
ignoring only the printed run time. The machine restarted once during the
reruns; the interrupted scripts were run again from the start.

| Script | Outcome |
| --- | --- |
| `check_C0_reproduce.py` | Identical |
| `check_C1_baseline.py` (rho = 1) | Identical except the first line: the committed output predates an edit that prints the build rate |
| `check_C3b_who_keeps.py` L2, L3 (from the saved runs) | Identical |
| `check_C4_loop.py` scenario L | Identical |
| `check_C5_ceiling.py` | Identical |
| `check_C6_joint.py` | Identical |
| `check_C7_oracle.py` | Identical |
| `check_C8_joint_slow_reader.py` | Identical |
| `check_C1_baseline.py` (rho = 5) | Identical |
| `check_C2_value.py` L2, L3 | **One line differs in each.** The committed outputs were printed by re-analysing saved files that held no paired differences, so the count for expectation E2d used unpaired (larger) standard errors. A fresh run prints, for sizes where F or R beats no forecast, 36 (F above 1.2 times R in 4; R the larger in 32) under L2 against the committed 29 (1; 28), and 46 (8; 36) under L3 against 42 (6; 34). The report's "28 of 29" and "34 of 42" are the unpaired figures. E2d fails either way. The header and mass-budget lines also differ, as the committed files say |
| `check_C3_competition.py` L2 | Identical except the two tables the report's deviation 4 names (printed for the wrong cell in the committed first run; lines 88 to 93 and 138 to 146) |
| `check_C3_competition.py` L3; `check_C3b_who_keeps.py` from the fresh runs | Identical |
| `check_C4_loop.py`, all fourteen scenarios | Every line of the nine committed outputs reproduced |

The headline results were also reproduced from the reviewer's own code: in
the theorist's C7 setting the reviewer's fixed rules rescue longer-lead
designs to a gap of 3.4 to 3.5 per cent and shorter-lead designs to 15 per
cent (R1, configuration A), against the report's "about 4" and "10 to 20".

### Order (rule 1)

`prereg.md` was committed alone at 03:38:24 (9ad86bf). The first code
(`common.py`, C0) was committed at 03:42:25. The pre-registration was not
edited afterwards. The order holds.

### Departures from the pre-registration

| Departure | Does it favour a conclusion? | What the reviewer did |
| --- | --- | --- |
| Build rate 5 in place of 1 in every forecast run | **No.** At rho = 1 the rescue counts are slightly higher on both sides and the direction is the same | Reran copies of C7, C8, C6 and C4 (scenarios B, G, J, L) with only the build rate changed, and R1 at both rates. C7: shorter-lead designs rescued by present feed / feed forecast / present stock / oracle 10 / 8 / 44 / 64 of 108 (6 / 6 / 32 / 52 at rho = 5); longer-lead 6 / 3 / 17 / 21 (3 / 1 / 13 / 17); three longer-lead rescues above 4 per cent, all in the 4 to 6 bin (none at rho = 5). C8: at a 2.5 per cent gap the slow reader displaces the faster design in three cases and reaches 0.93 of capacity in the fourth; at 5.8 per cent it holds 0.43 to 0.97 in one case and is excluded in the other. C4: size class with signal minus ablation, B -1.55 (0.09), G -3.2 (0.08), J -0.029 (0.003), L +0.86 (0.05), against -1.31, -2.61, -0.021, +0.73 at rho = 5. R1: largest rescued gap, shorter / longer lead, 0.171 / 0.034 to 0.056 for causal and oracle rules and 0.226 / 0.102 at the optimum, against 0.153 to 0.158 / 0.034 to 0.035 and 0.216 / 0.102 |
| The robustness scan at rho = 0.3 and 3 was not run | Unknown | Not run by the reviewer either |
| Replacement scheme in the loop simulation (the ten least wealthy lineages replaced every 10 time units; the successor inherits the replaced lineage's wealth as its own kind) | Not in direction; both arms share it. It makes scenarios A and I uninformative about speed (65 per cent of uptake is relabelled) | Read the code. The shadow traits follow the same births, so the rank test is unaffected |
| C7, C8 and loop scenarios G to N added after the first draft | **Against the first draft**, not for it: they overturned three of its statements | They are post hoc and are labelled so. Scenario L was found by looking for a step toward larger designs and is one parameter set; it reproduces at rho = 1 |
| Two measures of value; the three-part rescue criterion | No; the change is conservative | See "The measure": the criterion should go one step further |
| S3 spans 1 to 316 (pre-registered to 1,000); four strengths, then two; C3 without sigma 0.1 and S1 tau 10 | The shorter range removes feed structure slower than the longest lead (320) | Under mass action structure slower than the resident's response is removed by the resident whatever the feed holds, so this is unlikely to matter here; not tested |
| L4 and the cost on yield: baseline only or not run | No | None |

## Result by result

### Question 1: the baseline

**Correct, with its condition stated by the theorist and confirmed.** The
restatement of consumer-resource theory is accurate: with growth linear in
the resource the long-run growth rate depends on the mean stock only, a
resident pins the mean at its own U\*, and the lowest U\* excludes the rest
under any fluctuation. The reviewer's independent code agrees: with mass
action, of 112 pairs (slow T = 80 against fast T = 5, gaps 2 to 80 per
cent, four supplies, two amplitudes) the design with the lower U\* is the
only invader in 112, and three joint runs end in exclusion (R2 part A).
The interior best size under a hazard is elementary and correct.

**How much rests on linear uptake: all of the exclusion.** With uptake per
unit capacity phi U / (1 + U/H) and no signal held by anyone (R2):

| Arrangement (H finite: 20, 8, 4, 2; 224 cells each) | Lower U\* is the only invader | Mutually invasible | **Higher** U\* is the only invader | Neither invades |
| --- | --- | --- | --- | --- |
| The slow design saturates and has the lower U\* | 172 | **35** | 17 | 0 |
| The fast design saturates and has the lower U\* | 176 | 2 | **37** | 9 |
| Mass action, either arrangement (112 cells) | 112 | 0 | 0 | 0 |

- Mutual invasibility occurs at gaps up to 20 per cent of U\* (sigma 0.6,
  H = 2), wider than any band the report found with a signal.
- Six pairs taken from that table were run jointly for 200,000 time units
  and both designs persist in all six. Where the feed has a slow
  component (S1 with tau = 100; S2) the fast member persists as a
  boom-and-bust opportunist: in those three pairs its share of uptake
  capacity averages 6 to 21 per cent and is below 0.001 in 33 to 61 per
  cent of samples. The equations have no floor, so it recovers; a finite
  population might not. With tau = 10 the scarcer member's median share is
  17 to 27 per cent and it never falls below 6e-7.
- In 54 cells the design that is inferior at a constant stock, by 2 to 10
  per cent, is the only one that invades. So under saturation "the lowest
  break-even stock wins" fails as well as "one persists".
- The reviewer predicted that coexistence would need the *slow* design to
  be the saturating one, reasoning from the report's 3.1. That was mostly
  borne out (35 against 2) and wrong as an exclusion: two pairs with the
  fast design saturating are mutually invasible and persist jointly.

This is known ecology (Armstrong and McGehee 1980; relative nonlinearity),
and the theorist lists saturating uptake as not covered. The point for the
ledger is that it is not a remote class: it is one parameter away, and it
is the textbook condition under which answers 1 and 3 reverse.

One statement in the table of expectations is softer than "Held": the
fluctuation penalty is smaller for the more durable design in 548 of 600
cells at rho = 1 and 529 of 600 at rho = 5, not in all.

### Question 2: what a forecast changes

**2.1, the ceiling: the proof is correct.** With w = S + K/eta and p the
fraction of w held as capacity, d ln w/dt = p (eta phi U - lambda) - (1 -
p) delta exactly, for any m(t). Rederived line by line. Conditions the
report should state:

1. It is a bound on a rare design (the stock is taken as given). A
   resident's growth rate is zero whatever it knows.
2. The corollary (2.3) bounds the gain over *building at once* (rho
   infinite). The no-forecast design builds at a finite rate, so a rule
   can beat it without information, by building faster. Information-free
   rules with m = 4 do this in the reviewer's runs, which is why "rescued"
   in R1 requires that no information-free rule invades.
3. It holds for any uptake that is a function of the stock (replace phi U
   by phi U / (1 + U/H)); it is not specific to mass action. It is specific
   to one kind of capacity and a reserve that earns nothing.
4. The ceiling is nearly attainable. The exact perfect-foresight optimum
   takes a median 0.73 of the room between the no-forecast growth rate and
   the ceiling, and up to 0.99 (R1, configuration A; 297 cases). The
   report's "median 13 per cent, at most 57" and "median 41, at most 82"
   are properties of the rules tried.

A note on the check: a step built as the theorist's is (two half builds
around one whole step of uptake) admits rules that exceed the proved
ceiling, by up to 3.4 per cent of the loss rate for the fastest design, by
building in the first half step only. The reviewer's first version copied
that structure and its optimum did exactly this. The theorist's rules use
the same m in both half builds and do not exploit it, and the theorist's
time-step test supports that. But C5 (1) and C7 (1) allow a tolerance of 2
per cent of the loss rate, which is the size of the effects measured for
the fastest designs, so they could not have detected a violation of that
size.

**2.2, more durable than the reserve: correct, and narrower than it
reads.** It is the case lambda <= delta of 2.1. Under the leak rule used in
nearly every forecast run (delta = epsilon lambda with epsilon = 0.1) the
premise is false for every size, so the result never applies there. It
applies only when the reserve's leak does not scale with size. Candidate
principle 1, "durability replaces anticipation", is therefore a statement
about that assumption, in the same way that the report says of the cost of
memory (X23). With one leak rate for all sizes the reviewer confirms its
force: longer-lead designs are rescued at gaps no larger than 1.4 per cent
even at the optimum, against 27.5 for shorter-lead designs (R1,
configuration E).

**2.4, "value per unit of capacity always falls with size": for what
class.** Per unit time no timing rule gains more than lambda - delta
(2.1), and lambda falls with size under L2, L3 and L4. So the statement is
a corollary of the ceiling wherever loss falls with size, and is empty
under L1. The pre-registered test (value at T = 16 tau below a tenth of
value at T = tau/2) compares designs whose loss rates differ by a factor
of 32; it could fail only if the gain per turnover rose more than
threefold with size.

**2.6, the rescue bands.** Recomputed in R1 with the reviewer's code, over
eight configurations, with rules optimised in three steps (threshold rules
with the threshold chosen per case; the oracle; the exact optimum) and
with the criterion that no information-free rule invades. Largest gap in
U\* at which an inferior rare design is rescued, shorter lead / longer
lead than the resident:

| Configuration | Theorist's rule, present stock | Threshold, present stock | Threshold, oracle | Perfect foresight |
| --- | --- | --- | --- | --- |
| A: the theorist's (L2, rho 5, sigma 0.6, epsilon 0.1) | 0.153 / 0.034 | 0.158 / 0.035 | 0.158 / 0.035 | 0.216 / 0.102 |
| B: as A, rho = 1 (pre-registered) | 0.171 / 0.034 | 0.171 / 0.035 | 0.171 / 0.056 | 0.226 / 0.102 |
| C: as A, sigma 0.3 | 0.018 / none | 0.036 / none | 0.036 / none | 0.054 / 0.014 |
| D: as A, epsilon 0.3 | 0.012 / none | 0.012 / none | 0.012 / none | 0.036 / none |
| E: as A, one leak rate 0.01 | 0.157 / none | 0.275 / none | 0.275 / none | 0.275 / 0.014 |
| F: L3 (hazard 0.01) | 0.063 / 0.023 | 0.117 / 0.037 | 0.117 / 0.037 | 0.130 / 0.037 |
| G: as A, sigma 1.0 (beyond the range) | 0.279 / 0.101 | 0.420 / 0.149 | 0.420 / 0.149 | 0.420 / 0.214 |
| H: as B, sigma 0.3 | 0.037 / 0.009 | 0.037 / 0.009 | 0.037 / 0.009 | 0.058 / 0.014 |

In configuration A the perfect-foresight optimum rescues, by gap bin,
longer-lead designs in 9 of 9 (to 2 per cent), 23 of 24 (2 to 4), 6 of 24
(4 to 6), 0 of 18 (6 to 10) and 1 of 45 (10 to 20); shorter-lead designs
in 36 of 36, 15 of 15, 21 of 21, 20 of 21, 15 of 24, and 1 of 15 beyond 20
per cent.

What follows:

- **The bands stand in the theorist's setting, including under
  optimisation.** No causal or oracle rule rescues a longer-lead design
  above 4 per cent; the exact optimum reaches the 4 to 6 bin in a quarter
  of cases and one case at 10.2. The report's caution that the rules were
  not optimised turns out not to matter much there.
- **The asymmetry stands in every configuration** (shorter-lead designs
  are rescued more often and further). Its size does not: at the optimum
  the ratio of the two largest gaps is 2.0 to 2.2 in A, B and G, 3.5 to 4.2
  in C, F and H, and 20 in E. "Several times wider" is right for the rules
  tried and is 2 at the optimum in the headline setting.
- **The widths are not constants of the class.** The longer-lead band is
  zero with a leakier reserve (D) or at amplitude 0.3 with causal rules
  (C), and 10 to 21 per cent at amplitude 1.0 (G). "4 to 6 per cent"
  should always be quoted with sigma 0.6 and epsilon 0.1 beside it.
- **The comparison in C7 was made with unequal power.** A design is
  counted as invading when its growth rate exceeds three standard errors
  from block means. Most of the block-to-block variation is the resident's
  own wobble, which every design on that stock shares and which averages
  to exactly zero in the long run. Removing it (a rare copy of the
  resident as a control variate) cuts the standard error per turnover from
  0.0057 to 0.0013 at T = 320 and from 0.0050 to 0.0028 at T = 5. With
  raw standard errors the optimum is counted as rescuing 28 longer-lead
  designs of 162 and 102 shorter-lead of 135; with the corrected ones 39
  and 108. The raw criterion is harder on the slow side, which is the side
  the conclusion is about. The correction moves the count by a third and
  does not reverse the asymmetry.

**"Signals taken from the stock rescue 52 of 108, forecasts of the feed
6": the difference in kind.** It is two differences, and the report runs
them together.

1. *Stock against feed.* Under a resident the stock is the feed with its
   slow part removed (3.1), so a forecast of the feed weights most heavily
   exactly what is no longer in the stock. That part of the report is
   right, and "a forecast of the supply is not a forecast of what the
   design will meet" is its best sentence.
2. *Present against future.* The present stock is the state variable in
   the design's own growth equation. Reading it is tracking, not
   anticipation. Of the 52 shorter-lead rescues by the oracle in C7, 32
   are already made by the present stock; of 17 longer-lead, 13. In R1
   (configuration A) the threshold rule on the present stock rescues 94 of
   135 shorter-lead designs and 16 of 162 longer-lead, the same rule on
   the oracle 102 and 20. So between three fifths and nine tenths of what
   "a signal" does here is reaction to the present; anticipation proper
   adds the rest.

Two consequences. The headline "a signal can make a long-lead design
persist" should say that the signal is mostly the present stock. And a
design can read the present stock from its own intake (its reserve over
its capacity follows phi U / (rho + delta)) with no memory at all, so a
"cost of memory" charged for reading it, which is what scenario L rests
on, has no physical motivation in this model.

### Question 3: who keeps the value

**3.1, the derivation: correct.** With u, f, k the log-deviations of
stock, feed and resident capacity and theta the share secured: u = f -
theta k and dk/dt = lambda u give a high-pass filter with corner lambda
theta, and for a first-order feed component the fraction T'/(T' + tau) of
its log-variance, T' = T/theta. (3.3) and (3.4) follow from the standard
integral of omega^2 over three quadratic factors; rederived.

**In the nonlinear model it needs three conditions the report does not
give** (R2 part B; simulated fraction of the feed's log-variance left in
the stock, over the formula):

| Resident T | 5 | 20 | 80 | 320 |
| --- | --- | --- | --- | --- |
| Mass action, tau 100, sigma 0.1 | 1.08 | 1.05 | 1.08 | 1.05 |
| sigma 0.3 | 1.17 | 1.10 | 1.09 | 1.05 |
| sigma 0.6 | **2.11** | 1.33 | 1.14 | 1.07 |
| sigma 1.0 | **4.54** | 1.81 | 1.24 | 1.10 |
| Mass action, tau 10, any sigma | 0.88 | 0.76 | 0.73 | 0.72 |
| Saturating resident (H = 4), tau 100, sigma 0.3 | 3.08 | 2.75 | 2.40 | 2.12 |

1. *Small amplitude.* At sigma 0.6, the amplitude at which the bands were
   measured, a fast resident leaves twice what the formula says; at 1.0,
   four and a half times.
2. *A feed slower than the stock's own relaxation* (about 4 time units
   here). At tau = 10 the formula overstates what is left by 12 to 28 per
   cent at every amplitude.
3. *Linear uptake.* At tau = 100 a saturating resident leaves 1.4 to 6
   times the formula, and a slow saturating resident *amplifies*: the
   stock's log-variance is 1.2 to 1.8 times the feed's.

The theorist's check D1 was run at sigma 0.3 and tau 100 only, with a
tolerance of 20 per cent on the standard deviation (44 per cent on the
variance). It was run where the formula holds.

The direction of the result (a faster resident leaves less for a slower
challenger than the reverse) survives all of this in the mass-action class:
the fraction still rises steeply with the resident's T in every row.

**"Fast and slow coexist only when one holds a signal the other lacks":
correct for linear uptake, wrong beyond it.** Under saturating uptake they
coexist with no signal (Question 1 above). One probe of what a signal then
does (R2 part C; one pair, one run each, no standard errors): a slow
saturating and a fast linear design that coexist with no signal, the slow
holding 0.64 of uptake capacity. If only the slow reads the present stock
it holds 0.80; if only the fast reads, 0.45; if both read, 0.58, against
0.85 when both are fed the lagged signal. So under open use the faster
design is still the one that gains, which agrees with the report's
direction; but the baseline it moves is coexistence, not exclusion.

Expectation E3b failed as first measured and held only after the measure
was changed; the report says so. Under L3 the asymmetry is absent on both
measures; the report says that too. Both belong in the summary.

### Question 4: the loop

**The shadow-trait test is applied as `lib/frontier_null.py` specifies.**
`inherit(parents)` then `vary(rng, born)` at every replacement, with the
model's own variation rule (one class up or down with probability 0.05
each, suppressed at the ends) and the same ceiling; 19 shadows; ties
against rejection; the summed-rank test over 12 runs. Three remarks:

- *Power.* With 12 runs and 19 shadows the test rejects at a rank sum of
  160 of 240, a mean rank of 13.3 against 10.5 under neutrality. The
  rejections reported have p below 0.0001, 0.0002 (F) and 0.002 (L), and
  every non-rejection has the trait *below* its shadows. Power is not what
  limits these conclusions.
- *The statistic is the unweighted mean class over lineages at the last
  census, while the effect sizes are wealth-weighted means over the second
  half.* Consistent in sign in every scenario; they are different
  quantities.
- *Strength starts at its floor* (class 0), so neutral shadows drift
  upward and a selected interior optimum reads as "below its shadows". The
  report says the test is uninformative there and relies on the ablation,
  which is right.

**The result reproduces and does not depend on the build rate** (table of
departures).

**Is one decision too narrow for a loop to be possible at all? Largely,
yes.** By 2.1 no rule gains more than lambda - delta per unit time from
timing, and with delta = epsilon lambda that is (1 - epsilon) lambda,
which falls with size as fast as turnover does. Per turnover the gain is
bounded by a constant, and by 3.1 less of it is left for the slower
design. A loop needs the valued information to grow with size; in this
class it is bounded above by a quantity that shrinks with size. The
simulations add the direction under open use; the absence of a loop is
close to a consequence of the decision that was allowed.

What else a consumer of that size could decide: **what** to build (units
of another size or durability), how much reserve to keep (this is timing
under another name), how hard to work existing capacity where working
costs something, and when to shed capacity. The first was probed (R3): a
rare design with one reserve that may build either a fast kind (T = 5 or
10) or a durable kind (T = 80 or 160) of equal U\*, on the stock of a
no-forecast resident.

- With perfect foresight, choosing the kind as well as the timing beats
  the better single kind with optimal timing in 18 of 18 cells, by 1 to 61
  parts in 10,000 per unit time (2 to 40 per cent more than the
  timing-only optimum of the fast kind). The optimum puts 5 to 51 per cent
  of its builds into the durable kind.
- The durable kind alone, with optimal timing, grows at -0.6 to +0.2 parts
  in 10,000: timing is worth nothing to it, because its loss is slower
  than the reserve's leak (the report's 2.2). It acquires a use only
  through the choice.
- With simple causal rules the gain is not robust: the best rule that
  chooses the kind beats every information-free rule in 18 of 18, but
  beats the best timing-only rule in 4 and loses to it in 8. For the
  choice of kind the oracle at the durable kind's lead beats the present
  stock in 8 cells and loses in 4.
- A caution: the reserve here leaks faster than the durable kind decays,
  so part of the gain is storage. The information-free mixes measure that
  part and the causal rules beat them by 23 to 162 parts in 10,000.

This is an existence probe with supplied signals. It is not a loop and is
not offered as a result. It shows that the nearest class not covered is
not empty.

**The class in which "no loop" holds:** one well-mixed stock; uptake
linear in the stock; each design one kind of capacity; the timing of
building as the only decision; a signal (feed forecast or present stock)
open to every size at a cost per unit of capacity; heredity on size and
strength in steps of one class; amplitude 0.6; the three supplies. With a
cost per unit that the smallest size cannot bear there is one step. **The
nearest classes not covered:** (i) saturating uptake, where fast and slow
already coexist without signals and residents leave or amplify the
stock's variation; (ii) a design that chooses what to build; (iii) a
signal private for a reason other than an assumed cost (a place, or a
slow design's own state as a record the fast cannot hold); (iv) space.

## The measure

The report's finding is real and important: in R4, over 9,702 (design,
rule) entries in the theorist's setting, matched removal is positive
while the rule does worse than no forecast in 746 (8 per cent; 10 per cent
for threshold rules), and advantage over no forecast is positive while
matched removal is not in 362 (4 per cent).

Both measures are one-sided. For a rule q with signal s, matched removal
is r(q, s) - r(q, decoupled s) and advantage is r(q, s) - r(m = 1). Each
compares the informed rule with *one* uninformed rule, and so each is at
least r(q, s) minus the best uninformed growth rate. The quantity that
bears on persistence, and the one decision theory and the biological
literature use (Donaldson-Matasci, Bergstrom and Lachmann 2010: the best
growth rate with the cue minus the best without it), is

    value of information = max over rules with the signal - max over rules without it,

where "without" includes constant rules and every rule fed a decoupled
signal. It cannot be positive for a rule set that does worse than acting
without the signal, and it does not credit withholding or fast building
as such. In R4, some rule has positive matched removal while the value of
information is not positive in 26 of 693 designs, and some rule has
positive advantage while it is not in 28; the value of information is
never positive without some rule's matched removal being positive. The
theorist's three-part criterion is this definition with two uninformed
rules; R1 uses 17.

**Recommendation.** Report the value of information so defined, with the
uninformed rule set stated. Keep matched removal as a diagnostic of whether
a rule's gain comes from the signal's relation to the world.

**Does the problem touch I003, I005 and I007?** Not in sign, and it adds
one qualification. The two measures part company when the action enters
the return nonlinearly or the rule changes the mean action: here, a build
fraction that saturates, is clipped at zero and withholds from a leaking
reserve. In I003 and I005 the action is an effort that multiplies the
stock, with a zero-mean modulation (I003 theory note, assumptions 3 and
6). For a rare consumer a decoupled modulation then earns exactly the
no-signal uptake, so matched removal equals the gain from the correlation
and pitfalls (a) and (b) cannot arise; R4 part 3 puts a number on it
(difference -0.004 per turnover on average, against a value of 0.18). The
qualification: I003 also charges a convex cost for modulating (assumption
7), which both arms of a matched removal pay. Matched removal there is the
value *gross* of that cost, and a rule beats no rule only if the gross
value exceeds the cost. That holds wherever the strength was chosen to
maximise the net, and is not guaranteed at an imposed strength.

What this means for the ledger. Matched removal is an upper bound on a
rule's net value, so every statement that value is zero or vanishes (P21,
P22, P23) is safe. The positive statements (P25: the ratios of what
readers with more memory secure) are gross values, measured at a
coefficient of variation of 0.035 where clipping does not bind; they
should be labelled gross. The reviewer did not rerun those iterations
tonight and has not seen I007's work (only its brief is on this branch).
I007 should report both measures and the cost, and any later iteration in
which a rule can withhold, saturate or change the mean action must use the
value of information.

## Built-in answers

- The rules refer to supplied signals (rule 7 not met; stated).
- **The decision allowed prescribes much of answer 4** (above).
- **Linear uptake prescribes answer 1 and the last clause of answer 3**
  (above). The theorist says the first is restated theory; the second is
  presented as a finding.
- The reserve's leak scaling with loss (epsilon fixed) makes 2.2 vacuous
  in the forecast runs and sets the ceiling per turnover to a constant.
- Scenario L puts a cost of memory on reading the present stock, which
  needs none.

## Tuning

| Set by hand | Where it matters | What happens when it moves |
| --- | --- | --- |
| Uptake linear in the stock | Answers 1, 3, 4 | Saturating: coexistence without signals, reversal of the U\* ranking (R2) |
| Amplitude 0.6 for every band | Answer 2 | Long-lead band 0 to 1.4 per cent at 0.3, 10 to 21 at 1.0 (R1) |
| epsilon = 0.1 | Answer 2 | At 0.3 no long-lead design is rescued by any rule (R1 D) |
| One leak rate for all sizes | 2.2 | Long-lead band 1.4 per cent at most; short-lead to 27.5 (R1 E) |
| Build rate | All forecast runs | No change in sign; counts within one bin (R1 A and B; reruns) |
| The rule m = max(0, 1 + g z), g = 1, 4 | Band widths | Threshold rules match or widen the short-lead band; the long-lead band moves only at the exact optimum (R1) |
| Residents use no signal | 2.6 | Not varied by the reviewer for mass action; R2 part C for one saturating pair |
| Loss law | Answer 2 | L3: 0.130 / 0.037 at the optimum (R1 F) |
| One decision | Answer 4 | A second decision has value beyond timing (R3) |

## Measurement

- No estimator of information is used; the information quantities are
  exact Gaussian formulas. Sound.
- Invasion is judged against block standard errors that include the
  resident's own wobble; see 2.6. This lowers power for slow designs.
- The gap in C7 is computed from lambda/phi without the factor (rho +
  delta)/rho; the error is at most 0.4 per cent of U\* and does not move a
  case across a bin edge by more than that.
- The reviewer's first two versions of `rlib.py` each had an integrator
  fault, both found by the reviewer's own consistency controls and both
  described in the file: a bang-bang optimum above the proved ceiling, and
  a mismatch between the steps used for residents and for rare designs
  (a rare copy of the fastest resident grew at 1 to 2 per cent of its loss
  rate). All outputs are from the corrected version, in which a rare copy
  of a resident grows at 0.0001 to 0.008 of its loss rate, within one
  standard error, and the optimum never exceeds the ceiling (0 of 10,836
  comparisons).

## Checks that cannot fail, or nearly

| Check | Why |
| --- | --- |
| C0 (b); F against R under S1 | Identities; labelled so by the theorist |
| E2c, value per capacity at T = 16 tau under a tenth of that at tau/2 | The loss rates differ by 32; follows from the ceiling |
| C5 (1), C7 (1), C2 (b) | Tests of the code against a theorem, listed as "controls that could have failed". With a tolerance of 2 per cent of the loss rate they could not have caught the one way the scheme can exceed the bound |
| C3b D1 | Run only at the amplitude and timescale where the linearisation holds, with a tolerance of 44 per cent in variance |
| E2f on the first grid | No inferior longer-lead design at a small gap; found and repaired by the theorist |
| "No two no-forecast designs coexist", 0 of 1,125 and 0 of 1,316 | A theorem for linear uptake in the limit of fast building; the delay could in principle have broken it and did not, so this one could fail a little. It was not tried where theory says it fails |

## Alternative explanations

- *The asymmetry of the bands is partly statistical power.* True in part
  (a third of the long-lead count); it survives correction.
- *The rescue of long-lead designs is reaction, not forecasting.* Largely
  true: three quarters to four fifths of it is the present stock.
- *"No loop" reflects the decision, not scale.* Largely true (Question 4).
- *Scenario L is the cost assumption.* The theorist says so.

## Novelty

Citations checked tonight. Reading levels: *tool summary*: a fetch tool
read the page and the reviewer read its answer. *Not checked*: taken from
the report or from the reviewer's knowledge.

| Citation | Verified? | Level | Does it say what the report claims? |
| --- | --- | --- | --- |
| Armstrong and McGehee 1980, American Naturalist 115, 151 | Exists; a hosted copy was fetched | Tool summary | Yes. With growth linear in resource density persistence of more species than resources is impossible; Appendix B has the time-average argument (the mean resource needed under fluctuation equals the constant level when the response is linear, and exceeds it when the response is concave). It also reports coexistence of two consumers on one resource through cycles when a response is nonlinear, which is the case R2 tests |
| Tuljapurkar, Gaillard and Coulson 2009 | Exists; the PubMed Central text was fetched (first 100,000 characters) | Tool summary | Yes: the variance terms of the stochastic growth rate scale as the inverse square of generation time, the serial-correlation term as its inverse. No density dependence, no cues |
| Donaldson-Matasci, Bergstrom and Lachmann 2010 | Exists; the PubMed Central manuscript was fetched | Tool summary | Yes: the value of a cue is the best growth rate with it minus the best without, at most the mutual information; no density dependence, competition, lead or size. Note that its definition is the one recommended above, not matched removal |
| Chesson, the storage effect and relative nonlinearity | Not verified. One set of course notes fetched describes coexistence of a linear and a saturating consumer on one fluctuating resource and attributes it to Armstrong and McGehee, without those terms | Not checked | The report calls the reserve "the buffered stage (the storage effect)". A search returned a paper titled "The storage effect is not about bet-hedging or population stage-structure" (title only), which suggests the identification should not be made from an encyclopedia summary |
| Litchman and Klausmeier 2001; Cohen 1967; Ellner 1985; Botero et al. 2015; Paniw et al. 2018; McCoy and Gillooly 2008; Levin 1970; Tilman 1982 | Not checked by the reviewer | Not checked | Unknown |

| Answer | New or known | Basis |
| --- | --- | --- |
| 1: lowest U\* wins, no coexistence, linear responses | **Known** (minimum-resource rule; Armstrong and McGehee's Appendix B) | Tool summary |
| 1, reviewer: coexistence and reversal under saturating uptake | **Known** (relative nonlinearity; fluctuation-dependent coexistence) | Tool summary for the mechanism; the name from knowledge |
| 2.1: the ceiling | New to the ledgers; in substance the elementary bound that information is worth at most what the decision can change (the value of perfect information) | Knowledge |
| 2.2: no value of timing when capacity outlasts the reserve | Elementary corollary; the seed-bank analogue (germinate at once when dormancy costs more than growing) is expected to be known | Not checked |
| 2.6: bands of U\* within which a signal rescues a design; wider for the shorter lead | Numbers new to the ledgers. The frame (fitness value of information in a fluctuating environment) is known without competition; whether the competitive version exists was not established by the theorist or the reviewer | Tool summary for the frame |
| 3.1: a consumer removes resource variation slower than its response | **Known in substance** (consumer regulation as a high-pass filter); the closed forms are elementary | Knowledge |
| 3.4: coexistence of fast and slow through a signal one lacks | Probably known as plasticity against a non-plastic competitor (gleaner and opportunist); not verified | Not checked |
| 4: forecasts favour short leads; no loop through scale | New to the ledgers as a negative for a stated class. The direction matches the fast-slow continuum of life-history theory, in which short-lived forms track variation and long-lived forms buffer it | Knowledge; not checked |
| The method (candidate principle 6) | The definition it approaches is standard | Tool summary |

## Does the claim match the evidence

- The standard claimed is explanation, for supplied predictors, heredity
  assumed. Met for answers 1 to 3 within the class; answer 4 is from
  simulation with an argument, and the argument (this review, Question 4)
  is stronger than the report's.
- Labels: "proved" is right for 2.1, 2.2 and the necessary condition 2d;
  "derived by linearisation; checked" for 3.1 should read "checked at
  sigma 0.3 and tau 100; off by a factor of 2 at sigma 0.6 for the fastest
  resident".
- Shares of a fixed supply and persistence, not gain: kept throughout.
  The report notes that a forecasting monoculture secures on average less
  of the feed than one without; that sentence deserves a place in the
  summary.
- "No loop" is stated for the class tested. The headline sentences that
  are stronger than what was shown are listed under required changes.

## Bearing on the root

For one well-mixed stock with uptake linear in the stock and the timing of
building as the only decision, this settles that scale and lead do not
form a loop: no timing rule can gain more per unit time than a quantity
that falls with size, a faster resident leaves a slower one less than the
reverse, and with signals open to all sizes the population moves toward
shorter leads at either build rate. It settles nothing for uptake that
saturates, where fast and slow coexist without signals and residents leave
or amplify the stock's variation; nor for a consumer that chooses what to
build; nor for space. The most important thing left undone is the loop
test in the saturating class with a second decision: there the baseline is
coexistence, the durable design has a use for a signal that timing does
not give it, and neither of the two arguments that close the loop here
applies as it stands.

## What the reviewer did not do

- The pre-registered scan at build rates 0.3 and 3.
- Any loop simulation under saturating uptake or with a second decision.
  R2 part C is one pair with one run per arm; R3 is a rare design with
  simple causal rules and an oracle.
- Rerun I003 or I005, or read I007's work.
- Read the sources marked "not checked".
- Vary the residents' own use of signals in the mass-action class, or the
  time step of the theorist's runs.

## Required changes

1. Put the class in the sentence in "In brief" 1 and 3 and in candidate
   principles 3 and 5: "with uptake linear in the stock". State beside
   answer 3 that under saturating uptake fast and slow coexist with no
   signal (R2).
2. State the conditions of 2.1 (a rare design; the gain is over building
   at once; any uptake function) and of 2.2 (only where the reserve's leak
   does not scale with size; vacuous at epsilon below 1). Reword candidate
   principle 1 accordingly.
3. Quote the bands with their conditions (sigma 0.6, epsilon 0.1) and
   their range over amplitude and leak (R1); replace "several times wider"
   by the measured ratios, 2 at the optimum in the headline setting.
4. Replace the raw three-standard-error criterion by one with equal power
   on the two sides, or report both.
5. Separate tracking from anticipation in the stock signals: of what the
   oracle rescues, how much the present stock already does.
6. Say that "value per unit of capacity falls with size" follows from the
   ceiling where loss falls with size.
7. Restate 3.1's status with its three conditions and the table above;
   run D1 at sigma 0.6.
8. Adopt the value of information (both sides optimised) as the measure;
   keep matched removal as a diagnostic.
9. Remove the tolerance of 2 per cent of the loss rate from C5 (1) and C7
   (1), or use a step in which the bound holds exactly.
10. Mark E2c and the 2.4 statement as near-corollaries, and D1 as tested
    only where it holds.
11. In scenario L say that the cost is charged for reading the present
    stock, which a design can read from its own intake.
12. Correct "the storage effect" to an unverified analogy until the
    source is read.
13. Regenerate `out_C2_value_L2.txt` and `out_C2_value_L3.txt` from a
    fresh run and quote the paired counts for E2d.

## Objections and resolution

| Objection | Severity | Resolution |
| --- | --- | --- |
| Answers 1 and 3 rest on uptake linear in the stock; under saturating uptake there is coexistence without signals and the U\* ranking can reverse | High for the wording, none for the mathematics | Open: required change 1. Shown in R2 |
| "No loop" is largely entailed by allowing only the timing of building | High for the bearing on the root | Open: state it; the next iteration should allow a second decision (R3) |
| Rescue bands quoted as numbers without their amplitude and leak | Medium | Open: required change 3. Shown in R1 |
| Rescue criterion has less power for slow designs | Medium | Open: required change 4. Corrected in R1; the asymmetry survives |
| Rescue by "signals from the stock" is mostly tracking | Medium | Open: required change 5 |
| 3.1 checked only where it holds | Medium | Open: required change 7. Shown in R2 part B |
| Conditions missing from the two proofs | Low | Open: required change 2 |
| Matched removal against advantage | Medium for the programme | Open: required change 8; no ledger entry changes sign |
| Build rate and other departures | Low | Resolved: no conclusion depends on them |
| Two committed outputs (C2, L2 and L3) are not what a fresh run prints, in one count each | Low | Open: regenerate them from a fresh run (rule 2) and quote the paired figures |
| Scenario L's cost of memory | Low | Open: required change 11 |

## The reviewer's checks

| Script | What it does | Could it fail? | Outcome |
| --- | --- | --- | --- |
| `R1_rescue_bands.py` | The bands over eight configurations, with optimised rules up to the exact perfect-foresight optimum, at both build rates | Yes: a long-lead rescue above 6 per cent; a ratio below 2; a difference between build rates | Long-lead rescues above 6 per cent occur (one at 10.2 in the theorist's setting; to 21 at sigma 1.0); the ratio is 2.0 to 2.2 in three configurations; build rates agree |
| `R2_saturating_uptake.py` | Mutual invasibility and joint runs of no-forecast pairs with saturating uptake; the stock's variance against the formula of 3.1; signals given to a coexisting pair | Yes: no coexistence with H finite; coexistence with mass action; the reviewer's own prediction | Coexistence with no signal in 37 cells; none with mass action; the reviewer's prediction that only a slow saturating design would allow it failed in 2 cells |
| `R3_another_decision.py` | A design that chooses which kind of capacity to build | Yes: the choice worth nothing beyond timing | Worth something in 18 of 18 with perfect foresight; not robustly with simple causal rules |
| `R4_measures.py` | Matched removal, advantage and the value of information on the same runs; a linear action | Parts 1 and 2 yes; part 3 cannot fail and says so | Both pitfalls occur (8 and 4 per cent of entries) |
