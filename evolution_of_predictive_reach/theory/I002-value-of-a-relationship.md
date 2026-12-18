# The value of a relationship to persistence in M01: what should be seen

Bears on: leaf 2.2 and item 2 under "Open" in `knowledge/Q3.2.md`; K01, K02,
K12; P07, P08, P09; decision D015. Written for iteration I002.

Sections 1 to 5 were written on 2026-12-18 before any production run of I002
and are committed with the pre-registration. Section 6, the comparison with
the results, was added afterwards. Each step is marked proved, argued or
assumed.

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
