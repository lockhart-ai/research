# The value of a relationship to persistence in M01: what should be seen

Bears on: leaf 2.2 and item 2 under "Open" in `knowledge/Q3.2.md`; K01, K02,
K12; P07, P08, P09; decision D015. Written for iteration I002.

Sections 1 to 5 were written on 2026-12-18 before any production run of I002
and are committed with the pre-registration. They are left as written.
Section 6, the comparison with the results, was added afterwards and was
amended after the independent review. Section 7 gives the corrections the
review made necessary, including to the reading of sections 1 and 2: where
those sections say "tracking" as opposed to prediction, read section 7.1.
Each step is marked proved, argued or assumed.

History of the estimates, so that they can be weighed (dead end X09). The
estimates in sections 2 and 4 were worked out from the model's timescales
before the pilot was run. The estimate in section 3 was also worked out before
the pilot; the pilot (at other parameters, `iterations/I002-function-in-m01/exploratory/README.md`)
then showed a much smaller effect than it gives, and section 3 says so and
states both numbers. No run at the production parameters had been made when
this was written.

## 0. Definitions

A fork is a moment t0 in a history of M01 at which the full state is saved.
A continuation is a run restarted from a fork. V is any viability measure of
a continuation: number of live pulses, total autocatalyst, consumption rate,
or the share of fork-time pulses with a live descendant at a horizon.

Following Kolchinsky and Wolpert (2018), the value of a relationship between
two parts of the state, X and Y, is

    value = E[V | X and Y drawn jointly] - E[V | X and Y drawn independently, each with its own law].

In the experiment the first term is the twin arm (X from a run that shared
Y's history but not its noise) and the second the independent arm (X from a
run under an independent realisation of the same law).

Timescales of M01 at the production parameters: autocatalyst decay
1/kappa = 11; substrate refill 1/F = 20 at the high feed and 100 at the low;
substrate transport length l = sqrt(Du/F) = 4.5 (high), 10 (low), 5.8 (mean);
region length 25; switch interval 100; correlation time of the Markov drive D1,
-100/ln(0.8) = 450; speed of the travelling pattern c = 0.25.

## 1. What is exact (proved)

Let Y be the drive and X the fields. The continuation after t0 is a function
of the fields at t0, of the drive's state at t0, and of the random numbers
drawn after t0: V = f(X(t0), Y(t0), xi). The future draws xi are independent
of everything before t0. Therefore E[V] depends on the joint law of
(X(t0), Y(t0)) and on nothing else in the past of the drive.

Consequences:

1. For any drive whose future depends on its past only through its present
   state (D0, D1, D3; and D2 if "state" means the whole pattern inside the
   domain), the value of the fields' relationship to the entire history of
   the drive equals the value of their relationship to the drive's present
   state. There is nothing else for an intervention to find. This is K01 and
   K02 restated for viability in place of information, and it is not new.
2. Under D0 the drive has one state, so the value is exactly zero.
3. Under D3 at a switch instant every level is about to be redrawn
   independently, so the present state says nothing about the future and the
   value is exactly zero. Unlike D0, pulses turn over under D3, so this is a
   zero with realistic scatter.
4. Giving the drive a fresh random stream from t0 while keeping its present
   state changes nothing in distribution. It was therefore not run.

Item 1 answers design constraint 6 in principle: under D1 and D3 the whole of
any drive effect is a relationship to the present state. What remains
empirical is its size, and how much of it is the coarse fact that pulses are
where the feed is currently high. That is what the level-matched arm measures
(section 2).

Under D2 item 1 holds for the pattern as a whole. It does not hold locally:
the future feed at a place is not determined by the present feed at that
place, and is present upstream (P07). Section 4 concerns that.

## 2. Relationship to the drive: size and duration (argued)

Numbers assumed from I001: a region held at the high feed fills to about
n_H = 3.3 pulses (spacing about 7 in 25 length units, not all regions
saturated), a region held at the low feed keeps about n_L = 0.6; so the
difference is D = 2.7 (taken as 2 to 3) and the mean per region is
nbar = 1.9, which matches 56 to 62 pulses on 32 regions.

After fields from an independent history are placed under the drive, a
region's present level and the level that shaped its fields are independent.
A quarter of the regions hold dense fields under low feed, a quarter hold
sparse fields under high feed.

- Dense under low. Supply to a region at the low feed is about
  0.01 x 0.6 x 25 = 0.15 per unit time, the consumption of one pulse (I001:
  0.15 to 0.17). Three pulses consume about 1 per unit time and the region's
  stock of substrate, about 11, lasts about 10 time units. Then the excess
  pulses decay at up to kappa. Time constant for losing the excess:
  tau_d = 50 (30 to 60).
- Sparse under high. Substrate refills in 20; a pulse then grows and splits
  in a few 1/kappa. Generation time 70 to 100; going from 0.6 to 3.3 pulses
  takes about 2.5 generations. Time constant tau_g = 200 (150 to 300).

Relative change in the number of pulses, independent minus twin:

    dN(t)/N = -(D / (4 nbar)) (exp(-t/tau_g) - exp(-t/tau_d)),   D/(4 nbar) = 0.36 (0.26 to 0.40).

Predictions for D1, fork inside an interval:

| Quantity | Central | Range |
| --- | --- | --- |
| Pulse count, mean over (0, 200] | -13% | -8% to -18% |
| Time of largest deficit | 90 | 60 to 150 |
| Largest deficit | -16% | -10% to -22% |
| Pulse count, mean over (400, 600] | -3% | -1% to -6% |
| Consumption rate, mean over (0, 200] | -8% | -4% to -13% (fewer pulses, but the survivors under high feed consume more each) |
| Lineage survival to 200 | -0.25 | -0.15 to -0.35 (about 42% of pulses sit in dense-under-low regions and about 70% of those lineages end) |
| Sign | negative, because excess pulses die faster than missing ones are replaced (tau_d < tau_g) | |

How much is coarse tracking (argued). The level-matched arm fills each region
with fields from the independent history taken from a region whose feed is
at the same level now. It restores the relation between a region's fields and
its present level and nothing else, and it has seams at region edges. A seam
disturbs the substrate within one transport length for about l^2/Du = 30
time units, which is short against tau_d. Prediction: level-matched minus
twin within +-3% of the pulse count over (0, 200], that is, the level-matched
arm removes at least three quarters of the deficit; region-shuffled minus
twin equal to independent minus twin within the same +-3%.

Other drives (argued, less firmly):

- D3, fork inside an interval. The levels in force last 50 more time units
  and are then redrawn. Levels are short-lived, so regions differ less:
  D about 1.25, nbar = 1.23 (I001: 39.5 pulses). In 50 time units the dense
  regions lose 0.63 D and the sparse gain 0.22 D. Deficit at t = 50 about
  -10%, then recovery over tau_g. Mean over (0, 200]: -6% (range -3% to -10%).
- D2, whole pattern swapped. As D3 inside an interval, with the remaining
  life of the present level between 0 and 100 depending on position:
  -3% to -10% over (0, 200].
- D0, and D3 at a switch instant: zero (section 1).

In the terms of P09: the value is avoidance of a loss. No arm is expected to
do better than the untouched run.

## 3. The substrate record: size, duration, distance (argued; see the caveat)

The arms differ in the substrate farther than r from the live pulses. The
pulses themselves are the same in both arms.

After a replacement the far substrate returns to the profile set by the
present feed and the present pulses. In a dense region (gaps of about 7) that
takes about d^2/Du = 10 time units, the same as a pulse's response time
1/kappa, so a pulse there sees a blip and its fate should not change. In a
sparse region at the low feed it takes about 1/F = 100 time units, nine
response times, and the pulses there are marginal (the low feed was chosen as
the lowest at which an isolated pulse persists). About 17% of pulses are in
low regions. With substrate from an independent history, half of those
regions receive the far field of a dense, depleted region (about 0.45 against
about 0.85 of their own). A pulse at low feed draws on substrate within
l = 10, so the share of its supply zone that is replaced falls as exp(-r/10).

Estimate from these timescales, independent minus twin, pulse count over
(0, 200]: about -5% for r up to 2, -4% at r = 4, -2.5% at r = 8, persisting
to 600 because low regions do not regrow. Twin minus untouched: within +-1%.

Caveat, recorded before production. The pilot at other parameters gave 0 to
-1.2% at every radius, with every interval including zero and almost no
change in any pulse's fate. There the ring was nearly filled with pulses and
hardly any far field existed. The production low feed is lower (0.01 against
0.015), so low regions are sparser and the estimate above could still hold.
The pre-registered expectation is therefore a range: between -1% and -5% for
r up to 2, smaller in magnitude at larger r with a length scale of 5 to 10.
If the measured effect at r up to 2 is smaller than 1% in magnitude, the
estimate of this section is wrong by a factor of five or more, and the most
likely reason is that pulses at the low feed are not marginal on the
timescale of a refill, that is, that the substrate is slaved to the pulses
and the feed and holds nothing a pulse's fate depends on.

Whole-ring substitution (no neighbourhood kept) also replaces the substrate
inside pulses and is expected to act mainly as a perturbation of the pulses
themselves: twin minus untouched may reach a few percent there.

What the twin sham does and does not control. The twin's substrate has the
same relation to the drive's history as the run's own, but it is the record
of other pulses. Independent minus twin is therefore the value of the part of
the record that is tied to the shared drive history. Twin minus untouched
contains the value of the part specific to this run's own pulses, together
with the disturbance of the replacement. These two cannot be separated by
any substitution, because for that part removing the relationship is the
disturbance. One systematic difference is expected: cells far from this run's
pulses are by definition free of pulses here but not in the donor, so every
substitution lowers the mean substrate a little.

## 4. Advance information under the travelling drive (argued)

Under D2 the level that will arrive at a place is upstream now. The medium
transmits the influence of the feed over about l = 4.5 to 10 length units
(I001 found information about the local future out to about 10), so the lead
is l/c = 18 to 40 time units.

What can a pulse do in that time? Its amplitude follows the local substrate
within 1/kappa = 11, so it responds. It cannot move with or away from the
pattern: pulses drift much more slowly than c = 0.25. It cannot complete a
division, which takes 70 to 100. So the precursor can only bring forward, by
at most the lead, a response that the arrival itself would have caused: an
earlier rise before a rise, an earlier fall before a fall.

The field equations are symmetric under reflection. On the downstream side of
a place the departing level does the mirror image: supply from that side
changes late. To first order in the lateral coupling, early and late cancel
in the supply integrated over a transition. In addition the level of either
neighbour is independent of the place's own present level, with or without
the comb, so the mean lateral supply is the same in every arm.

Prediction. Removing the forward relation (the stretch upstream no longer
holds what will arrive: role U) and removing the backward relation (the
stretch downstream no longer holds what has just left: role D) change
viability by the same amount, and that amount is small:

- U minus D, pulse count in the affected windows over (0, 400]: zero, with
  magnitude below 2% of the count.
- U minus S and D minus S (S: a stretch two windows away is scrambled
  instead): within +-3%.

If U minus D is found different from zero, advance information matters to
persistence in M01 beyond what the reflected, backward relation does, and
this section is wrong. That would be the first sign of prediction, as opposed
to tracking, having value here.

Limit of this test, known in advance. In M01 the precursor and the lateral
supply are one physical quantity: substrate arriving by diffusion from
upstream. No intervention on the feed can remove the first and leave the
second untouched. K12's matched intervention, in which the informative
content is switched and the energetics held fixed, has no exact counterpart
here. The comb keeps the local feed exactly equal and keeps the law of the
neighbouring feed; it cannot keep the neighbouring feed's realisation.

## 5. Summary of predictions

| Contrast | Predicted |
| --- | --- |
| D0, drive and record | zero |
| D3 at a switch instant, drive | zero |
| D1 drive, pulse count (0, 200] | -13% (-8% to -18%), largest near t = 90, mostly gone by 400 to 600 |
| D1 level-matched minus twin | within +-3%: three quarters or more of the effect is coarse tracking of the present level |
| D3 inside an interval, D2 swap | -3% to -10% |
| D1 record, r up to 2 | -1% to -5% (timescale estimate -5%; pilot at other parameters 0 to -1%) |
| D1 record, dependence on r | magnitude falls with a length scale of 5 to 10 |
| D2 advance information, U minus D | zero, below 2% |
| Any arm better than untouched | none (P09: loss avoidance only) |

## 6. Comparison with the results (added after the runs)

Numbers from `iterations/I002-function-in-m01/analysis/out/summary.md` and
`fit.md`. Brackets are 95% intervals over histories.

**Section 1 (exact).** Both zeros held. D3 at a switch instant: +0.4%
[-4.3, +5.1] in pulse count over (0, 200]. D0: +1.4% [+0.2, +2.6] with the
six pre-registered histories, +0.6% [-0.8, +2.0] with 24 further ones; the
two arms are exchangeable there, so the first was a chance exclusion (report,
"Calibration"; the reviewer's 96 further histories give -0.2% [-0.9, +0.5]
and all 126 together +0.03% [-0.55, +0.61]). The consequence drawn for
constraint 6 was borne out to the resolution of the arm: matching each
region's fields to its present level removed the D1 effect on pulse number,
share explained 1.08 [0.85, 1.45], which supports "at least about four
fifths" and not "all" (section 7.2).

**Section 2 (drive effect under D1).**

| Quantity | Predicted | Measured |
| --- | --- | --- |
| Size of the mismatch (prefactor D/(4 nbar)) | 0.36 (0.26 to 0.40) | 0.31 to 0.33: 18.1 pulses missing from high regions and 19.0 in excess in low ones, of 57.8 |
| Pulse count over (0, 200] | -13% (-8 to -18) | -20.1% [-26.2, -14.0] |
| Largest deficit, and when | -16% (-10 to -22) at t = 90 (60 to 150) | -28% at t = 100 |
| Pulse count over (400, 600] | -3% (-1 to -6) | -7.8% [-12.5, -3.2] |
| Consumption over (0, 200] | -8% (-4 to -13) | -20.0% [-24.4, -15.6] |
| Lineage survival to 200 | -0.25 (-0.15 to -0.35) | -0.230 [-0.286, -0.175] |
| Level-matched minus twin | within 3% | +1.5% [-4.1, +7.1] |
| Independent minus shuffled | within 3% | -0.9% [-3.3, +1.5] |
| D3 inside an interval | -6% (-3 to -10) | -5.3% [-9.1, -1.5] |
| D2 whole pattern | -3% to -10% | -0.4% [-15.3, +14.5]: not resolved |

What was right: the amount of mismatch, the sign, the time of the largest
deficit, the loss of lineages, the D3 value, and that the effect lies in the
coarse match of pulse density to the level of each region.

What was wrong, and why. The form -A (exp(-t/tau_g) - exp(-t/tau_d)) assumes
that both the loss of excess pulses and the replacement of missing ones begin
at the fork and proceed exponentially. Neither does (`fit.md`):

- The excess in currently-low regions stays constant for 30 time units and is
  then lost within about 20: half gone by t = 46. I read that as the stock of
  substrate running out, followed by decay at about kappa. The estimate of
  the stock time (10) was three times too short, and the loss that follows is
  a collapse, not an exponential with a time constant of 50.
- The deficit in currently-high regions does not begin to close for about 100
  time units and is half closed at t = 326. A sparse region under high feed
  must refill, and its pulses grow, before the first division; the estimate
  gave a generation time of 70 to 100 but applied it as a rate from t = 0.
  With a dead time of about 100 the deficit over (0, 200] is the full
  mismatch for half the window, which is what is measured.
- Consumption was predicted to fall less than the count, on the argument that
  surviving pulses under high feed consume more each. It fell by the same
  amount. In the first 50 time units it had already fallen by 25% while the
  count had fallen by 4%: the excess pulses in low regions were consuming
  little before they died.

A fit of the pre-registered form to the measured course returns A = 1.06,
which is not a mismatch fraction; the form is wrong, not only its parameters.
A lag before regrowth improves the fit a little (r.m.s. residual 3.0 points
against 3.5) but its parameters are no better determined. The corrected
picture is piecewise: a dead time of about 35 for losses and about 100 for
regrowth, then recovery over several hundred.

**Section 3 (record).** The pre-registered range (-1% to -5% at r up to 2
under D1) contains the result (-1.0% to -1.5%), at its low end. The timescale
estimate of -5% was three to five times too large, as the pilot at other
parameters had suggested. The predicted length scale (5 to 10, the transport
length at low feed) was too long: the count effect falls as about
exp(-r/3.8). Twin minus untouched was within 0.2%, as predicted.

The mechanism was only partly right. For r of 2 and more, consumption falls
at once and stays lower, as the starvation argument says. But the estimate
ignored what happens near the pulses: an unrelated history's substrate is
richer there, because a run's own pulses and its twin's sit where the
depletion is. Under D1 that gives a burst of autocatalyst (+5.7% in the first
50 time units for the whole ring) followed by fewer pulses. Under D3, which
the note did not consider, it gives more pulses (+1.9% at r = 0), the
opposite sign. The section's reasoning about marginal pulses at low feed is
not supported as the main effect: lineage survival changes by 0.025 at most.

After the review (section 7.4): only the whole-ring arm is a clean contrast,
because the masked arms leave 14 to 23% less substrate on the ring with the
independent donor; "twin minus untouched" compares a run with a near copy of
itself; and nothing in section 3 or in the runs is a test of the substrate
as a record of the past.

**Section 4 (advance information).** The prediction U minus D = 0 failed:
-2.3% [-3.1, -1.5]. So did "within 3%" for D minus S (+3.4% [+2.9, +3.9]).
U minus S was within the tolerance (+1.1% [+0.4, +1.9]).

Withdrawn after the review. An earlier version of this section said that one
part of the argument survives, that a pulse cannot use the lead, on the
ground that U minus S shows no loss in the first 100 time units. That
inference does not hold: the first arrivals are announced in both arms, and
U minus S mixes a gain from the seam with whatever is lost with the
precursor (section 7.5). Whether a pulse can use the lead is not settled by
these runs.

The parts that fail: (i) "the mean lateral supply is the same in every arm".
The mean level of a neighbour is the same, but a seam holds a boundary
between high and low feed still, where the unbroken pattern sweeps it past,
and the pulse population responds to that over hundreds of time units by
growing. The argument considered only what a single pulse can do within the
lead and missed the slow response of the population to a changed spatial
structure. This reading is itself untested. (ii) "By reflection the two seams
are equivalent." Reflection maps the upstream seam onto the downstream one
only together with a reversal of the pattern's motion. The argument treated
the remaining difference as second order. It is a factor of three in the
measured effects (+1.1% against +3.4%). I do not have a derivation of either
number.

**P09.** "No arm better than untouched" held under D1 and failed in two
places, both where the intervention hands pulses a richer or steadier
surrounding: independent substrate under D3 (+2%) and a scrambled downstream
neighbour under D2 (+3.4%).

**What would repair the note.** For section 2, a model with explicit dead
times. For section 3, an account of the substrate within one pulse spacing,
where the sign is decided. For section 4, a treatment of a stationary against
a moving boundary between feed levels, with the direction of motion kept.
None of these was attempted here.

## 7. Corrections after the independent review

The review (`iterations/I002-function-in-m01/review.md`) accepted the
measurements and narrowed three readings. This section says what in the
note was wrong or incomplete. Numbers are from the report and from
`analysis/out/after_review.md`.

### 7.1 "Tracking" and prediction (sections 1 and 2)

The exact statement of section 1 stands: the continuation is
V = f(X(t0), Y(t0), xi), so the value of the fields' relationship to the
drive is the value of their relationship to the drive's present state. What
the note drew from it was worded wrongly. It called the resulting effect
tracking of the present as opposed to prediction. Two things follow from the
same statement and the note did not say them.

First (proved). f depends on Y(t0) only through the law of the feed after
t0. Fields that match the present state are worth something only in so far
as that state says what the feed will be. Under a Markov drive the present
state is the whole of the predictive information (K01, K02), so the
relationship that has value and the predictive information are the same
thing. By the programme's definition, mutual information between a
subsystem's present state and the future of its environment, the
arrangement of pulses under D1 holds predictive information and the
experiment measured its value. It is the weakest kind: a forecast by
persistence, which a system obtains in full by reacting to the present
level. What is absent, and impossible under D1 and D3, is value beyond that.

Second (argued, then tested). The size should follow how well the present
level forecasts the next ones. Let m(t) be the probability that a region's
level at t0 + t equals the level its fields were shaped by. For independent
fields m = 1/2 at all times. For the twin's fields, after k switches,
m = (1 + 0.8^k)/2 under D1 and 1/2 under D3 once k is at least 1. The
mismatch that the intervention adds is m_twin - 1/2:

| Fork | D3 | D1 |
| --- | --- | --- |
| Inside an interval | 1/2 for 50 time units, then 0 | 1/2 for 50, then 0.40, 0.32, ... |
| At a switch instant | 0 from the start | 0.40 from the start, then 0.32, ... |

So the value at a switch instant should be zero under D3 and, under D1,
somewhat less than inside an interval: four fifths if the response were
proportional to the mismatch in the first interval, more than that because
the loss of excess pulses takes about 40 time units to begin and regrowth
about 100, so that the first 50 time units matter less than the next few
hundred. Stated before the run (`runs/posthoc_d1s.md`): -16% (-12 to -20).

Measured, pulse count over (0, 200]:

| Fork | D3 | D1 |
| --- | --- | --- |
| Inside an interval | -5.3% [-9.1, -1.5] | -20.1% [-26.2, -14.0] |
| At a switch instant | +0.4% [-4.3, +5.1] | -21.8% [-27.9, -15.8] (12 histories, post hoc); -13.2% [-19.7, -6.6] (reviewer's 8); -18.6% [-23.3, -13.8] (all 20) |

The zero and the non-zero are as derived, and they are the test: the value
exists only where the present level persists. The ratio within D1 is not
resolved by the raw numbers, because per-history effects vary widely with
the drive realisations. Adjusted post hoc for the donors' pulse numbers at
the fork, which have equal expectation, the effect is -19.2% [-20.8, -17.7]
at a switch instant and -20.9% [-23.2, -18.5] inside an interval, a ratio of
about nine tenths, consistent with the argument above and not
distinguishable from one.

Two further points belong here. The information is held by the density of
pulses in a region and not by any pulse: a pulse in a low region survives as
well as any other if the density around it was set by that low level (0.885
against 0.407). And no pulse acquires it; the population does, by
differential death and division.

### 7.2 "All of the effect" (section 2, the level-matched arm)

The level-matched arm tests whether the value lies in anything finer than
the match of density to level, region by region. It cannot test reaction to
the present against prediction, because under D1 it restores all the
predictive information there is. What it shows is bounded by its interval:
level-matched minus twin is +0.9 pulses [-2.3, +4.1] against a deficit of
11.1, so at least about four fifths of the effect is the coarse match and up
to a fifth could lie in something finer. The note's tolerance of 3% of the
count was tighter than the arm could resolve (+-5.6%).

### 7.3 Lineage survival in transplant arms

Not a matter of the derivation, but section 6 and the report had read a
lower lineage survival in the level-matched arm as something left
unrestored. Region-wise transplants cut pulses at region edges and each
piece is counted at the fork. The lower figure is what the twin's survival
becomes when about a tenth of the "pulses" are fragments
(0.880 x 57.8 / 64.8 = 0.785; stored 0.796).

### 7.4 The substrate (section 3)

- Section 3 reasoned about "the record". What the arms replace is the
  present substrate field. No arm shares the present and differs in the
  past, so nothing tested is memory.
- The section expected one systematic difference, that every substitution
  lowers the mean substrate a little. It is not little and not equal between
  donors: with a neighbourhood kept, the independent donor leaves 14 to 23%
  less substrate on the ring than the twin under D1 (7 to 14% under D3). Only
  whole-ring substitution keeps the amount equal, so only it is a scramble
  in the sense of section 0. There the value is -1.5% [-2.3, -0.7] under D1
  and +2.0% [+1.4, +2.6] under D3.
- The section said the twin's substrate "is the record of other pulses".
  It is not: under D1, 78% of a run's pulse cells are pulse cells in the
  twin and the substrate fields correlate at 0.85, because all runs start
  from the same positions and the drive's history fixes where pulses are.
  So twin minus untouched cannot test the part of the substrate field tied
  to a run's own pulse positions. The reviewer's donor with unrelated
  positions under the same drive does, and gives +0.01% [-0.29, +0.31] for
  the pulse count, with a short-lived rise in autocatalyst.

### 7.5 Advance information (section 4)

Section 4 asked what a single pulse can do within the lead and concluded
that the two seams are equivalent and nearly without effect. The reasoning
left out the population. The numbers needed to see this were available
before the run: I001's base counts are 29.9 pulses under D2 and 39.5 under
D3, with identical statistics of the feed at every point. The two drives
differ in the spatial structure of the feed: D3 has a stationary boundary at
every region edge and D2 has none away from the ring's seam. A design that
creates stationary boundaries should have been expected to raise pulse
numbers, by an amount of this order, whatever it does to precursors.

Measured: in untouched runs the window on each side of the ring's own seam
holds 25% [+7, +42] and 32% [+12, +52] more pulses than interior windows,
and about half as many again in the 10 length units next to the seam. The
comb's effects after 400 time units (+1.9% and +6.1%) are the beginning of
that adjustment. The pre-registered contrast U minus D is a difference in
how fast the two sides adjust. The reviewer's suggested mechanism, that a
pulse near such a boundary draws on two independent supplies which are both
low a quarter of the time and not half, is untested.

The warning at the end of section 4 was right and was not heeded in the
design: in M01 the precursor and the lateral supply are one quantity, so an
intervention on the neighbouring feed changes supply as well as
information. The first-100 argument added in section 6 was wrong about
timing: at each fork the pattern's blocks coincide with the comb's windows,
so the first block to arrive had already written itself into the substrate
next to the seam.

The prediction "U minus D is zero" therefore failed for a reason that says
nothing about advance information. What the runs do support is a bundled
statement: under the travelling drive the relation between a stretch and its
neighbours, taken as a whole, has a negative value for pulse number.

### 7.6 What a correct treatment needs

For the drive effect: dead times for loss and regrowth, and the mismatch
m(t) - 1/2 as the driving term, which gives the dependence on persistence
and on fork phase in one expression. For the substrate: an account of the
field within one pulse spacing, with the amount of substrate held fixed. For
advance information: a design in which the spatial law of the feed is the
same in every arm (the reviewer's pattern that moves in jumps), and before
that a derivation of how many pulses a stationary boundary between
independent supplies supports.
