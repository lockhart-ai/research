---
id: I008
date: 2026-12-18
question: Q2.2 (with Q1.2)
scope: physics-alone
standard: existence
models: [M01@837c654]
seeds: [31001, 31011, 31021, 31031, 31041, 31051, 31061, 31071, 31081, 31091, 31101, 31111, 33001, 33011, 33021, 33031, 33041, 33051, 33061, 33071, 33081, 33091, 33101, 33111]
status: preregistered
verdict: pending
---

# Pre-registration: a clean test of advance information in M01

Committed before any production run. The design is the section "A clean
test of advance information" of `iterations/I002-function-in-m01/review.md`.
Where this file adds to it or departs from it, the place is marked
**[added]** or **[departure]** and all are listed again at the end.

What was known when this was written, so that a reader can judge how far the
expectations below are tests: the model change and its tests (commit
837c654); a pilot at other parameters (`exploratory/configs_pilot.json`: 28
regions of 20 length units, feed levels 0.015 and 0.045, switch interval 80,
four histories under each base jump, other seeds), whose outputs were looked
at with the analysis script; and a reduced calculation
(`theory/I008_lag_model.py`). No run at the production parameters under the
new drive has been made. The pilot's contrasts were seen and are reported
under "Prediction" as what they are: four histories at other parameters.

## System

M01 (`models/M01-rd-spots/SPEC.md`) at the parameters of I001 and I002: a
ring of 4000 cells of 0.2 length units, substrate supplied at rate
F(x, t)(1 - u) with two levels 0.01 and 0.05, autocatalyst removed at rate
0.09, weak noise. Nothing is assumed about memory, reproduction or
variation; pulses form, divide and die by the reaction-diffusion dynamics.

The feed is the new drive 3, the jump rotation, an intervention on the
environment declared in SPEC: 32 regions of 25 length units with fixed
boundaries, a binary pattern g with 16 high regions, and at every switch
(every 100 time units) the whole pattern is rotated by s regions, so the
level of region j in interval k is g[(j - s k) mod 32]. For every s, at
every instant, the ring holds the same levels in the same cyclic order, all
boundaries are stationary, and half of the regions change level at each
switch. What differs between values of s is where the level that a region
will have next is found now: for s = +1 in its neighbour on the low-x side,
for s = -1 on the high-x side, for s = +3, -3 and +5 three or five regions
(75 or 125 length units, 7 to 28 substrate diffusion lengths) away.

The switch clock (dead end X27). Every region switches at the same instants
in every arm, so time since the last switch is the same usable information
everywhere and cannot produce a difference between arms.

**[departure] The pattern law.** The review asks for 16 high regions and
equal numbers of unequal pairs at separations 1, 3 and 5. Implemented: the
number of unequal cyclic pairs is exactly 16 at separations 1, 3 and 5 (so
that a region's next level is unrelated to its present one, "as under D3"),
and also at separations 2, 6, 10 and 3, 9, 15, which are the separations
that a jump of 1, 3 or 5 regions reaches in two and three switches. Reason:
under the condition as written the pair counts at separations 2, 6 and 10
are free and differ between one another by 4.3 regions of 32 (standard
deviation over patterns, measured on two million random arrangements), so
the arms would differ in how often a region returns to the level it had two
switches earlier, which is a difference in "the law of the feed in time at
every point" that the design means to exclude. The patterns used still
satisfy the condition as written. `jump_lags=1` gives the review's law.
What is still unmatched: lags of four switches and more. Under the law used
the mean number of unequal pairs is 18.6 at separation 4 (reached by a jump
of 1 in four switches) and 19.8 at separation 12 (jumps of 3 and of 5), with
a difference of standard deviation 5.0 over patterns. Its consequence for
the first contrast is estimated under "Prediction".

## Observation

- Rule for identifying a subsystem and its environment: a pulse is a maximal
  run of cells with v > 0.1 (`lib/subsystems.py`, the rule of I001). Its
  environment is the feed pattern and the fields around it.
- Future to be predicted: the level a region will have after the next
  switch. Under s = +1 or -1 it is present now in a neighbouring region.
- Time over which a gain must persist: the primary window is (100, 800]
  after the fork, seven switch intervals.
- Estimator and its test cases in `lib/`: no information estimator is used.
  The quantity is a difference in viability between arms (the value of a
  relationship in the sense of Kolchinsky and Wolpert 2018). Pulse
  identification and lineage tracking are `lib/subsystems.py` (tested in
  `lib/test_subsystems.py`); the bookkeeping of lineages follows I002's
  `analysis/extract.py`.
- What is measured on the environment's side: substrate consumption
  (integral of u v^2) per zone; the logged levels of every region.

**Histories and arms.** Twelve base histories under s = +3 (condition H3)
and twelve under s = +1 (H1), each with its own pattern and noise seed,
started from 16 pulses. Forks at the switch instants 2000, 2400, ..., 4800
(eight per history **[added]**: the review fixes the spacing and not the
number; eight forks pass through eight different rotations of the pattern).
At each fork five arms restart from the same state with the same fields,
levels in force and noise stream, and differ only in s from the fork on:
+1, -1, +3, -3, +5. The first switch of an arm happens at the fork instant.
Continuation 800. Nothing is substituted, so there are no seams or
fragments. The arm with the history's own s is the uninterrupted history;
where its end falls on a later fork time its final fields are compared bit
for bit with the history's saved state (a check on the driver).

**Measures.** From frames every 10 time units: pulse count, integral of v
and integral of u v^2, for the whole ring and for each region split into
the 10 length units at each edge and the middle 5, in bins of 100; survival
to 200 and 400 of the lineages of the pulses present at the fork. A pulse
belongs to the zone that holds the middle cell of its run.

**Primary measure [added where the review leaves it open].** Whole-ring
pulse count averaged over the frames in (100, 800], for the calibrations and
for contrasts 1 and 3; for contrast 2 the pulse count in edge zones over the
same window. Forks of a history are averaged first; a history is the unit.
A contrast is expressed history by history as a percentage of a reference
(the mean of arms +3 and -3 for calibrations and contrast 1; the mean
edge-zone count of arms +3 and -3 for contrast 2; the mean of the two arms
for contrast 3). Intervals: Student t over the 12 histories, 95%; for the
three primary contrasts also at 1 - 0.05/3 = 98.33% (Bonferroni). A
bootstrap over histories is reported beside them.

**Calibrations**, from H3 histories, with the rule of I002: a calibration
fails if its 95% interval excludes zero and the estimate exceeds 1% in
absolute value.

1. Arm +1 minus arm -1: zero, because the two are mirror images in law.
2. Arm +3 minus arm -3: zero for the same reason.
3. Arm +3 minus arm +5: zero if 75 length units is far.

All three must pass before any contrast is read. If the third fails, the
far case is not far: the contrasts of this design are then not read, the
failure is reported, and the design has to be widened (far arms at 5
regions with 7 as the second far case). The option as built balances the
pattern for jumps of 1, 3 and 5 only, so a widened design needs a further
pattern law with its own tests; it will be run in this iteration if time
allows and otherwise returned as a blocker. A failed calibration will not be
extended with further histories.

**[added] A zero for the zone contrast.** The mirror of contrast 2 in the
far arms (low-x edge minus high-x edge in arm +3, minus the same in arm
-3), same rule. It is reported with the calibrations. If it fails, contrast
2 is not read.

**Contrasts (three primary, Bonferroni).**

1. *Value of an announcing neighbour*: mean of arms +1 and -1 minus mean of
   arms +3 and -3, H3 histories.
2. *Advance against retrospective*: within arms +1 and -1, the edge zone
   that faces the region now holding this region's next level (the low-x
   edge in arm +1, the high-x edge in arm -1) minus the edge zone that faces
   the region now holding this region's previous level, each taken as a
   difference from the same zones in arms +3 and -3; summed over all
   regions. The far arms' terms cancel in the difference and remain in the
   two parts, which are reported separately.
3. *Acquired use*: arm +1 minus arm -1 from H1 histories.

**Secondary, unadjusted, and labelled so in the report**: the same contrasts
for the integral of v and for consumption; the time course by 100-unit bin,
including (0, 100]; lineage survival to 200 and 400; the middle zone; the
contrasts of H1 histories corresponding to 1 and 2; and a description of
where an excess of contrast 2 sits (regions in their first interval at the
high level against others). Anything else is post hoc and will be called
that.

**Secondary and separate: the displacement test of I006**, from the H1
histories without changing the primary design. I006 (report, section "The
prediction for M01", as corrected by its review, R5) states a test under the
travelling drive D2: displace both fields by d at a fork and continue under
the unchanged drive; the arm new(x) = old(x - d), in which the fields are
carried with the pattern, has more pulses than the untouched run over 200
time units, and the opposite arm fewer, for d of 6 to 10 length units.
**[departure]** It is run here under the jump rotation with s = +1 (whose
pattern also moves towards high x, one region per switch) and not under D2,
at the same forks: arms new(x) = old(x - d) and new(x) = old(x + d) for
d = 6 and 10 length units (30 and 50 cells), and new(x) = old(x - 25) as a
scale (fields carried one whole region, which matches them to the levels
that come into force at the fork), each continued for 200 with the
history's own jump and noise stream. A rotation of the whole ring makes no
seam. Measure: pulse count over (0, 200] against the untouched arm (arm +1
of the same fork). The forks are switch instants, at which the untouched
fields carry no information about the level that follows (half the regions
change), so under the jump rotation the lag account of I006 predicts a gain
for the leading arm, roughly in proportion to d/25 of the whole-region
arm's gain, and no loss for the lagging arm; the loss predicted for the
lagging arm under D2 does not carry over, and this test cannot check it.

## Prediction

**From I006 and its review.** For M01 as built: no effect of the relation
between a stretch and the place where its next level is found ("the
substrate carries symmetrically and a pulse responds only to its present
supply"). The review calls this argued and not calculated, and names what
it ignores: pulses that drift up a substrate gradient, and the substrate's
refill lag of 20 to 100. I002's review lists what M01 lacks for
anticipation. On that expectation contrast 2 is zero.

**From the reduced calculation (`theory/I008-neighbour-supply-lag.md`),
written before production and after the pilot had been seen.** Substrate
diffusing across a stationary boundary makes the supply felt near a
boundary a mixture of the region's level and its neighbour's. Under a jump
of one region the neighbour holds the region's next level on one side and
its previous level on the other, so the supply felt in both edge zones
changes more smoothly in time than under a far jump. With pulse numbers
that fall fast (46 time units) and rise slowly (326), a smoother supply
holds more pulses. Predicted: contrast 1 = +3.7% (+2.6 to +5.7 for a
substrate diffusion length of 4.5 to 10); contrast 2 = +0.3%, because in
this account both edge zones gain alike (+4.3% and +4.0%). With equal rise
and fall times both are exactly zero. The same calculation without
diffusion gives -0.4% for contrast 1 (standard error 0.12 over 300
patterns): a bias of the design, from the levels four and more switches
apart, which the pattern law does not match between jumps. **[added]**
Because of it, contrast 1 will be read as a non-zero value of the neighbour
only if its Bonferroni interval excludes zero and its estimate exceeds 1%
in absolute value.

**From the pilot (other parameters, four histories each; not an
expectation carried over, stated because it was seen).** Contrast 1 +4.3%
[+2.1, +6.5]; contrast 2 +24% [+14, +33] of the edge-zone count, with the
advance zone +17% and the retrospective zone -7% against the far arms, and
growing over the continuation; contrast 3 +1.0% [-0.1, +2.0]; calibrations
within their (wide) intervals. The pilot therefore disagrees with I006's
expectation and, for contrast 2, with the reduced calculation, which has no
movement of pulses in it. My expectation for production, stated as a guess:
contrast 1 between +2% and +6%; contrast 2 positive and several times
contrast 1 in relative size; contrast 3 small.

**Detection limits expected** (half-width of the 95% interval with 12
histories and 8 forks, scaled from the pilot's scatter at other
parameters): calibrations 1.0 to 1.5% of the pulse count; contrast 1 0.6 to
1.2%; contrast 2 2 to 4% of the edge-zone count; contrast 3 0.4 to 0.8%.
The review's guess from the comb was 0.5% for contrast 1 and 1 to 2% for
the zone contrasts; the patterns' unmatched long lags add scatter that the
comb did not have.

## Reading of each outcome

- **A calibration fails**: nothing is read; see above.
- **Contrast 2 excludes zero (Bonferroni), calibrations and the zone zero
  passed**: by the review's rule, advance information has value for
  persistence in M01, in the sense that pulse numbers are higher on the side
  of a region that faces the place where its next level is now. This will be
  reported with three caveats, fixed here.
  (a) *The cue is the supply.* A neighbour that announces a high level also
  supplies substrate across the boundary before that level arrives. That is
  the same in law at every instant in every arm; only its correlation with
  what follows differs. Whether to call the result use of advance
  information or a favourable ordering of supply in time is not decidable in
  a model where the cue is the supply.
  (b) *One relation, two sides.* Under a jump of one region, "my neighbour
  holds my next level" and "my neighbour held, one interval ago, the level I
  have now" are the same statement about the pattern. A population that
  spreads from where it already is, by division across a boundary into a
  region that has just turned high, therefore gives a positive contrast 2
  with no response to anything that has not yet happened. The two zones of
  contrast 2 are the two sides of every boundary: it measures on which side
  pulses stand, and it cannot say whether they got there before the level
  arrived or after. The secondary description by region history will be
  given, and will not be offered as a separation.
  (c) No claim about free energy (D015): the measure is persistence.
- **Contrast 1 non-zero, contrast 2 not**: a neighbour that holds the next
  or the previous level is worth that much to the ring as a whole, with no
  detectable direction in time; this is what the reduced calculation
  predicts from smoothing, and it is not advance information.
- **Contrast 3 non-zero**: fields grown with the announcement on one side do
  better with it on that side. Its first interval is a different thing (a
  reversed rotation returns every region to its previous level) and is why
  the window starts at 100.
- **All three include zero**: reported as "no effect larger than X per cent
  was detected", X the half-width of the Bonferroni interval of each, and
  as agreement with I006's expectation for M01 as built to that limit. Not
  as "advance information has no value".

## Ablation

The far arms are the ablation: the relation between a region's next level
and its neighbour's present level is removed while the spatial structure at
every instant, the temporal law at a point up to three switches, and the
levels on the ring are kept. Expected under I006: no change. Expected under
the reduced calculation: the near arms hold a few per cent more pulses.

## What would count against

- Against I006's expectation for M01 as built: contrast 2 excluding zero.
- Against the reduced calculation: contrast 1 outside +1.5 to +7% once its
  interval is taken into account, or a contrast 2 well above 1% (it would
  show that something the calculation lacks, movement or spread of pulses
  across boundaries, carries the effect).
- Against the design: a failed calibration; identity checks that fail.
- Against the lag account of I006 in the displacement test: the leading arm
  not above the untouched arm at d = 6 and 10 while the whole-region arm is.

## Check on built-in answers

The dynamics are untouched: a binary built from the source before the
change gives bit-identical output for every existing drive (tested). The
new drive would not have been chosen without an interest in advance
information; it is an environment built to pose the question (rule 7), it
acts on nothing but the feed's arrangement in time, and the feed at a step
is a function of the pattern, the jump and the step count (tested). No rule
acting on pulses refers to the future of the feed. Set by hand: every model
parameter (from I001); the jumps 1, 3, 5; the pattern law; fork times and
continuation length; the zones; the threshold 0.1; the primary measure and
window. The sign of contrasts 1 and 2 is not prescribed by the set-up: the
reduced calculation gives zero for both when pulse numbers rise and fall at
equal rates.

## Departures from the review's design, and additions

1. Pattern law: unequal pairs fixed at 16, and balanced also at the
   separations reached in two and three switches (above).
2. Eight forks per history.
3. The primary measure, window, reference and unit for the calibrations and
   for contrasts 2 and 3, where the review names them only for contrast 1.
4. A zero for the zone contrast, with the same rule.
5. A threshold of 1% on contrast 1, for the design's bias from long lags.
6. The displacement test under the jump rotation at switch instants
   instead of under D2.
7. Widening after a failed third calibration is specified but depends on a
   pattern law not yet built.

Regeneration: `run_all.sh` in this folder (model tests, campaign, analysis).
