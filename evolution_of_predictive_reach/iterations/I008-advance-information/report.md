---
id: I008
date: 2026-12-18
question: Q2.2 (with Q1.2)
scope: physics-alone
standard: existence
models: [M01@837c654 (first stage), M01@b2b7282 (second stage; bit-identical for the first stage's runs)]
seeds: [31001 to 31111 step 10 (H3), 33001 to 33111 step 10 (H1), 35001 to 35111 step 10 (H7)]
status: run
verdict: pending
---

# Report: a clean test of advance information in M01

Terms. A *jump* s is the number of regions by which the feed pattern is
rotated at every switch; the level a region will have next is then found now
s regions away. A *history* is one run of the model with its own pattern and
noise. A *fork* is a saved state of a history at a switch instant; an *arm*
is a continuation from a fork that differs from the others only in the jump
used from then on. *Near arms* use a jump of +1 or -1 (the next level is in
a neighbouring region), *far arms* +3 or -3. The *advance edge* of a region
is its 10 length units next to the neighbour that now holds its next level;
the *retrospective edge* is the 10 length units next to the neighbour that
now holds its previous level. Percentages are per history, of the reference
named; brackets are 95% Student-t intervals over 12 histories unless marked
Bonferroni (98.33%, three primary contrasts).

## Short answer

1. **The design as pre-registered failed its second calibration**, and its
   contrasts are not read. Far arms +3 and -3 from histories under +3 differ
   by -3.0% [-4.6, -1.4]. The cause is a property of the design: the reversed
   arm hands every region back the levels it held before the fork, and the
   fields still remember them.
2. **A second stage, registered in an addendum before its runs** (histories
   under a jump of +7, in which no arm returns a region to a recent level),
   **passed all three calibrations** (+0.1% [-1.0, +1.1], +0.3% [-1.6, +2.1],
   +0.5% [-3.6, +4.6]).
3. **Whole-ring pulse count (contrast 1): no effect of an announcing
   neighbour was detected.** +1.9% [-0.6, +4.4]; Bonferroni [-1.3, +5.1]. The
   design resolves 3.2% at the Bonferroni level, not the 0.5% hoped for, so
   an effect of a few per cent is not excluded.
4. **Where pulses stand (contrast 2): a large effect.** The advance edges
   hold 26% [22, 31] more pulses than the retrospective edges (Bonferroni
   [20, 32]; 12 of 12 histories). It is a redistribution: against the far
   arms the advance edge gains 17%, the retrospective edge loses 9% and the
   middle loses 8%.
5. **Continuing against reversing (contrast 3)**: -3.3% [-5.3, -1.4]
   (Bonferroni [-5.9, -0.8]). The reversed arm has more pulses, by 7 to 13%
   in its first 300 time units and by nothing afterwards. This is not
   acquired use of an announcement; it is the same return to remembered
   levels that broke calibration 2.

By the rule fixed in advance, a second contrast that excludes zero means that
the relation between a region's next level and its neighbour's present level
matters to the pulses. What it was shown to matter for is their position
within a region. Their number, which is the measure of persistence, was not
shown to depend on it. In this model the neighbour that announces a level
also delivers substrate, and the announcing neighbour is also the one that
held the region's present level one interval earlier, so the result cannot
be called use of advance information (see "What it does not show").

## What was built

**The feed option** (`models/M01-rd-spots/rd1d.c`, drive 3; `SPEC.md`,
"The jump rotation"). Regions of 25 length units with fixed boundaries; a
binary pattern g on the 32 regions with 16 high; at every switch the pattern
is rotated by `jump_s` regions, so the level of region j in interval k is
g[(j - s k) mod 32]. The pattern is drawn once from the drive stream, by
rejection, with exactly 16 unequal cyclic pairs at every separation that the
jumps in `jump_set` reach in one, two and three switches. On restart the
jump may be changed; that is how arms are made. Nothing else in the program
changed: the equations and the update loop are untouched.

**Tests** (`models/M01-rd-spots/test_rd1d.py`, all pass):

- a binary built from the source before the change (commit 7789632) gives
  the same frames, time series, drive log, state files and checksum for the
  constant, switching, unstructured and travelling drives, across a restart
  with a fresh noise stream and a substituted field, and with the comb;
- the pattern has half its regions high and exactly half of all pairs
  unequal at every required separation (32, 28 and 16 regions; pair counts
  balanced over one and over three switches; jump sets 1,3,5 and 1,3,7);
- the logged level of region j in interval k equals g[(j - s k) mod 32] for
  s = +1, -1, +3, -3, +5 over more than a full turn; half the regions change
  at every switch for every s, and half differ from two and three switches
  before;
- on passive medium the feed that acts, measured from the decay of 1 - u
  cell by cell at every step, is the logged one; the log is unchanged by
  autocatalyst, noise, other feed levels, other reaction parameters and
  another noise seed, so the feed depends on the pattern, the jump and the
  step count only;
- a restart with the same jump is bit-identical; restarts with other jumps
  start from identical fields, keep the levels in force and rotate them by
  the new jump;
- the key `jump_set`, added for the second stage, leaves the default
  bit-identical to the first version (commit 837c654), including a restarted
  arm. One first-stage history regenerated with the final binary and driver
  is identical to the stored one in every array.

In every arm, where its end falls on a later fork of its own history, the
arm with the history's own jump was compared bit for bit with the history's
saved state: 216 of 216 comparisons identical.

## Result

Scripts: `runs/run.py` (campaign), `analysis/analyse.py` (calibrations,
contrasts, registered secondary quantities; `analysis/out/` for the first
stage, `analysis/out_stage2/` for the second), `analysis/describe.py`
(where pulses stand), `analysis/posthoc.py` (post hoc tables),
`theory/I008_lag_model.py` (the reduced calculation). `run_all.sh`
regenerates everything. Stored outputs: 36 files, 11 MB.

The far arms' ring holds 38.7 pulses on average: 16.4 in the 32 low-x edge
zones, 16.4 in the high-x edge zones, 5.9 in the middles.

### First stage: calibration 2 failed

Twelve histories under +3 (H3) and twelve under +1 (H1), eight forks each,
arms +1, -1, +3, -3, +5, window (100, 800].

| Calibration (H3 histories) | Estimate | 95% interval | Positive | Rule |
| --- | --- | --- | --- | --- |
| 1. arm +1 minus arm -1 | -0.92% | [-2.44, +0.59] | 6 of 12 | passes |
| 2. arm +3 minus arm -3 | **-2.99%** | **[-4.58, -1.39]** | 1 of 12 | **fails** |
| 3. arm +3 minus arm +5 | -2.75% | [-7.05, +1.54] | 4 of 12 | passes |
| zone zero (mirror of contrast 2 in arms +3, -3) | -0.47% | [-5.10, +4.16] | 6 of 12 | passes |

By the registered rule nothing is read from this design. Its contrasts are
shown so that a reader can see them, and nothing is concluded from them:

| First stage, **not read: calibration failed** | Estimate | 95% interval |
| --- | --- | --- |
| contrast 1 | +3.64% | [+1.53, +5.76] |
| contrast 2 | +27.46% | [+24.12, +30.80] |
| contrast 3 | -3.34% | [-5.33, -1.35] |

**Why it failed.** The review's argument for calibrations 1 and 2 is that
the two arms are mirror images in law. That holds for the feed after the
fork and not for the fields at the fork. In a history under +3 the levels a
region held earlier lie 3, 6, 9, ... regions towards high x; arm -3 moves
the pattern back along that line and returns each region, interval by
interval, to the levels it held two, three, four, ... intervals before the
fork. Arm +3 gives it levels it never held. Pulse numbers rise slowly, so
the fields are still partly adapted to those levels. The reduced
calculation, asked this question before the calibrations were computed,
gives -1.2% for calibration 2 and -0.4% for calibration 1 (arm -1 returns a
region in its third interval to a level held before the fork); the
measurement gave -3.0% and -0.9%. Calibration 3 passed, but with a
half-width of 4.3% it could not have caught much.

### Second stage: calibrations pass

Registered in `prereg_addendum.md` (commit 62496fd) before the first
stage's calibrations were computed and before any second-stage run. Twelve
fresh histories under +7 (H7), pattern balanced for jumps 1, 3 and 7, arms
+1, -1, +3, -3, +7. With a history under +7 no arm reaches a level the
region held before until its seventh interval, 800 time units after that
level ended.

| Calibration (H7 histories) | Estimate | 95% interval | Positive | Rule |
| --- | --- | --- | --- | --- |
| 1. arm +1 minus arm -1 | +0.06% | [-0.97, +1.08] | 8 of 12 | passes |
| 2. arm +3 minus arm -3 | +0.29% | [-1.55, +2.14] | 6 of 12 | passes |
| 3. arm +3 minus arm +7 (75 against 175 length units) | +0.50% | [-3.55, +4.55] | 8 of 12 | passes |
| zone zero (mirror of contrast 2 in arms +3, -3) | +3.50% | [-0.60, +7.59] | 9 of 12 | passes |

Calibration 3 passes and resolves only 4%: a difference between "far" and
"farther" smaller than that would not have been seen. The zone zero passes
with an estimate that is not small; see the post hoc note below.

### Second stage: primary contrasts

| Contrast | Estimate | 95% interval | Bonferroni interval | Positive | Verdict |
| --- | --- | --- | --- | --- | --- |
| 1. Value of an announcing neighbour: arms +1, -1 minus arms +3, -3, whole-ring pulse count, H7 | +1.87% | [-0.63, +4.38] | [-1.33, +5.08] | 9 of 12 | includes zero |
| 2. Advance against retrospective edge, pulse count, per cent of one edge type's count in the far arms, H7 | **+26.2%** | [+21.5, +30.9] | **[+20.2, +32.3]** | 12 of 12 | excludes zero |
| 3. Continuing against reversing: arm +1 minus arm -1, H1 | **-3.34%** | [-5.33, -1.35] | **[-5.89, -0.79]** | 2 of 12 | excludes zero |

The two parts of contrast 2, each against the same zones of the far arms:
advance edge **+16.8%** [+12.3, +21.2]; retrospective edge **-9.5%**
[-11.6, -7.4]. The middle zone of the near arms, against the far arms:
-8.0% [-11.1, -4.9] (secondary). In pulses per ring: +2.75 in the advance
edges, -1.55 in the retrospective edges, -0.47 in the middles, net +0.71 of
38.7. The first stage's contrast 2, which is a difference between the two
edges within an arm and so is not touched by the failed calibration in any
obvious way, agrees (+27.5%); this is a consistency check and not evidence.

### Detection limits achieved

Half-width of the interval, second stage:

| Quantity | 95% | Bonferroni | Expected in the prereg | Review's guess |
| --- | --- | --- | --- | --- |
| calibrations 1, 2, 3 | 1.0, 1.8, 4.1 | | 1.0 to 1.5 | |
| contrast 1 | 2.5% | 3.2% | 0.6 to 1.2% | 0.5% |
| contrast 2 | 4.7% | 6.0% | 2 to 4% | 1 to 2% |
| contrast 3 | 2.0% | 2.6% | 0.4 to 0.8% | |

The limits are two to five times worse than expected. Arms with different
jumps give each region a different sequence of levels, and the pulse count
depends on that sequence beyond the pair statistics that the pattern law
matches; the scatter between two far arms of one history is 6 to 7% of the
count per history after averaging eight forks. The counts of runs of three
equal levels explain about a third of it in the first stage (post hoc).

### Secondary, unadjusted (registered as secondary)

- **Other measures of the ring.** Contrast 1 for the integral of the
  autocatalyst: +2.6% [+0.4, +4.8]; for consumption: +2.6% [+0.3, +4.9].
  Lineage survival, near minus far arms: +0.020 [+0.001, +0.039] to 200 and
  +0.028 [+0.010, +0.046] to 400 (far arms: 0.80 and 0.71). All four lean
  the same way as contrast 1 and none is adjusted for multiplicity. Taken
  with the primary interval, an effect of a few per cent on the ring is
  possible and not established.
- **Contrast 2 for the other measures**: autocatalyst +23.6% [+19.3, +27.9],
  consumption +24.5% [+20.1, +28.8].
- **Time course.** Contrast 2 by 100-unit bin: +1.3, +5.5, +13.6, +23.3,
  +29.9, +33.8, +37.5, +40.0%, still rising at 800. Contrast 1: between
  +0.7 and +2.7% in every bin, no interval excluding zero. Contrast 3: -7.3,
  -12.6, -7.5, -1.0, +0.8, 0.0, -0.6, -2.5%; lineage survival to 200 is 0.14
  lower in the continuing arm [0.12, 0.16].
- **Where the excess sits** (`describe.md`). The advance edge holds more
  pulses than the far arms' edges in every class of region: newly high
  +0.045 pulses per region [+0.026, +0.065], staying high +0.097, newly low
  +0.093, staying low +0.073; and at every present configuration of the
  boundary it touches (+0.05 to +0.10). The retrospective edge is lower in
  every class (-0.01 to -0.06). So the excess is not confined to regions
  that have just turned high.
- **H1 histories**, which have lived under +1 from the start: contrast 2
  +32.2% [+27.9, +36.5]; near minus far arms on the ring +2.2% [-1.1, +5.4].

### Post hoc (not registered; unadjusted)

- **The asymmetry is not accounted for by the last two intervals.** If each
  near-arm edge zone is given the mean count that the far arms show for the
  same previous and present levels of the region and of the facing neighbour,
  the expected difference between advance and retrospective edges is +0.009
  pulses per zone [-0.002, +0.020]; the observed one is +0.134 [+0.110,
  +0.159]. (This comparison was written after the pre-registration and
  before any production output was analysed.) It builds up over many
  intervals of coherent motion.
- **How fast it builds and turns** (`posthoc.md`). In arm +1 of H7 the
  low-x edges exceed the high-x edges by 6% in the first interval and 38%
  [29, 47] in the eighth; arm -1 reaches -37%. In H1, where it stands at
  about +35% (with wide scatter between histories), reversing the jump
  brings it through zero within 250 time units and to -56% [-74, -38] by
  800.
- **The far arms are not quite free of it.** Arm -3 of H7 reaches -11%
  [-21, -2] late in the continuation; arms +3 and +7 stay within 4% of
  zero. In H1, arms -3 and +5 reach -21% and -16%. The zone zero (+3.5%
  [-0.6, +7.6]) passed, and what it could have missed is 8% of the edge
  count, against 26% in the near arms. One candidate reason: the pattern law
  leaves separation 4 unbalanced (18.6 unequal pairs of 32 on average),
  which under a jump of 3 or 5 relates a region's next level, weakly and
  with a sign that depends on the pattern, to one neighbour's present level.
  Not tested.
- **Contrast 1 and the pattern's unmatched pair counts**: correlation -0.26
  over 12 histories; the bias from long lags that the prereg allowed for is
  not visible, and the 1% threshold on contrast 1 did not come into play.

### The displacement test of I006 (secondary and separate)

From the H1 histories, at the same forks (switch instants), under the jump
rotation with s = +1 and not under the travelling drive: both fields rotated
by d and continued for 200 under the unchanged drive. Pulse count over
(0, 200], per cent of the untouched arm:

| Arm | d = 6 length units | d = 10 | d = 25 (one region) |
| --- | --- | --- | --- |
| leading, new(x) = old(x - d) | +3.8% [+3.1, +4.5], 12 of 12 | +5.9% [+5.1, +6.7], 12 of 12 | +11.0% [+10.1, +12.0], 12 of 12 |
| lagging, new(x) = old(x + d) | -0.3% [-0.9, +0.4] | -0.2% [-1.4, +1.1] | not run |
| leading minus lagging | +4.0% [+3.0, +5.1] | +6.1% [+4.6, +7.6] | |

The sign predicted by I006's lag account for the leading arm is confirmed at
both displacements. The lagging arm loses nothing; the prereg said why that
is expected at a switch instant under this drive (the untouched fields are
already unrelated to the level that follows), so I006's predicted loss of
the lagging arm under the travelling drive is untested. The gain is more
than proportional to d/25 (0.34 and 0.54 of the whole-region gain at 0.24
and 0.40). The whole-region arm also measures, at production parameters and
at a switch instant, what fields matched to the coming levels are worth over
200 time units: 11%.

### The prior prediction compared

The reduced calculation (`theory/I008-neighbour-supply-lag.md`; substrate
diffusion across a stationary boundary plus a local response of pulse
density that rises in 326 time units and falls in 46; nothing moves):

| Quantity | Predicted | Measured (second stage) | |
| --- | --- | --- | --- |
| contrast 1 | +3.7% (+2.6 to +5.7) | +1.9% [-0.6, +4.4] | compatible with the low end and with zero; not confirmed |
| contrast 2 | +0.3% | +26.2% [+21.5, +30.9] | wrong |
| advance edge, retrospective edge against far | +4.3%, +4.0% | +16.8%, -9.5% | wrong: one gains, the other loses |
| calibration 2, first stage | -1.2% | -3.0% [-4.6, -1.4] | sign right, size low |
| contrast 3 | -1.35% | -3.3% [-5.3, -1.4] | sign right, size low |
| calibrations, second stage | +0.1, -0.3, -0.5% | +0.1, +0.3, +0.5% | within the intervals |

The calculation said in advance where it would break: it has no movement or
spread of pulses. That is where it broke. What it got right is what depends
only on memory in pulse numbers: that a reversed arm is favoured.

I006's expectation for M01 as built, no effect of the relation between a
stretch and the place where its next level is found, holds for the number of
pulses to the limit stated (3.2%) and does not hold for their position.

## Ablation

The far arms are the ablation. Removing the relation between a region's
next level and its neighbour's present level, with the spatial structure at
every instant, the levels on the ring and the temporal law at a point up to
three switches kept, removes the edge asymmetry (to within the 8% that the
zone zero resolves) and does not detectably change the ring's pulse count.

## Deviations

From `prereg.md` and from the review's design, in order of weight:

1. **Calibration 2 of the registered design failed. Its contrasts are not
   read.** A second stage was run under `prereg_addendum.md`. The addendum
   was committed (62496fd, 04:23) while the first campaign was running and
   before any calibration or contrast had been computed from production
   output; the second stage's model change, tests and configuration were
   committed (b2b7282) before its runs. The second stage is therefore a
   design chosen after the first was seen to be failing, registered before
   its own data existed. A reviewer should treat it as that.
2. What I had seen when the addendum was written: the mean pulse count of
   each arm for the first history of each condition, printed by a check of
   file structure; and the reduced calculation's answer about reversed arms.
   The addendum says so. It also says that four histories had finished; the
   log shows that eight had. None of the others had been opened.
3. I read the first stage's contrast table while the second stage was
   running, after its design, rule and runs were fixed. No decision depended
   on it.
4. The pattern law (declared in the prereg): pair counts fixed at 16 and
   balanced over three switches, not only "equal at separations 1, 3 and 5".
5. The model was changed between the stages (key `jump_set`). The default
   is bit-identical to the first version; tested, and one first-stage
   history was regenerated with the final binary and found identical.
6. `analysis/describe.py` gained two tables after the pre-registration and
   before any production output was analysed (edge zones by present
   boundary configuration; the history-matched comparison). The second is
   marked post hoc. `analysis/posthoc.py` was written after the contrasts
   were read. `theory/I008_lag_model.py designs` was added with the addendum.
7. The displacement test was run under the jump rotation at switch instants
   and not under the travelling drive (declared in the prereg).
8. Contrast 3 is reported as "continuing against reversing" (addendum).
9. The widening foreseen for a failed third calibration was not needed. The
   third calibration passed in both stages with a half-width of 4%.
10. The detection limits stated in the prereg were too optimistic by a
    factor of two to five.
11. **Interruptions.** The server behind the session restarted twice, during
    and just after the second-stage campaign. Both campaigns ran detached
    and finished by themselves. Before analysis every one of the 36 output
    files was checked: the driver writes each file under a temporary name
    and renames it, no temporary file was left, every file loads with the
    expected arrays, and its identity checks are present and passed. No
    history was restarted or discarded.
12. No web access was used. Novelty outside the repository is unchecked.

## Candidate principle

Two statements, each from one model at one parameter set, neither a
principle.

- **C1.** Where the only carrier between neighbouring stretches of supply is
  the supply itself, a relation between one stretch's present level and its
  neighbour's next level shows in where the self-organised subsystems stand
  and not, to a few per cent, in how many persist.
- **C2.** The arrangement of the subsystems holds information about supply
  levels that ended up to several hundred time units ago, beyond what the
  present level carries, and this has value for persistence when the supply
  returns to them: a feed that retraces its past keeps 7 to 13% more pulses
  for 300 time units than one that goes on to levels never held, from the
  same fields, the same present level and the same law of the next level.
  This reading of contrast 3 and of the failed calibration is post hoc; the
  comparison itself was registered.

## Attempted derivation

`theory/I008-neighbour-supply-lag.md`, written before production. Summary:
substrate diffusing across a boundary mixes a neighbour's level into the
supply felt at the edge; under a jump of one region that makes the supply at
both edges smoother in time; with a slow rise and a fast fall of pulse
density a smoother supply holds more pulses (+3.7% on the ring, both edges
alike). Where it breaks: the measured effect is an asymmetry between the two
edges, which a local response cannot give, because the supply felt at the
two edges is the same process read forwards and backwards. Something that
the calculation lacks must carry it: pulses that drift or spread across a
boundary, or the consumption of substrate by the pulses already there. The
iteration did not establish which. For C2 the same calculation gives the
sign and a third to a half of the size from memory in pulse numbers alone.

## Relation to what was already known

- **I002 and P26.** I002 showed that pulse numbers hold valued information
  about the feed by persistence of the present level, and left advance
  information without an answer (X25). This iteration ran the design its
  reviewer specified. That design's own calibration exposed something the
  reviewer's symmetry argument missed.
- **I002 review, "What M01 lacks for anticipation"** (a cue that is not the
  supply; a response that can begin on a cue): consistent. Nothing here
  shows a response that begins before a change.
- **P08** says no test of the record as memory of the past had been made.
  C2 is such a test for the fields as a whole (pulses and substrate
  together, not separated), with a positive answer.
- **I006 and P27.** Its expectation for M01 as built holds for pulse number
  to 3.2% and fails for position. Its displacement test, moved to the jump
  rotation, gives the predicted sign for the leading arm. P27's condition
  (more than one timescale in the supply as the consumer sees it) is not
  tested here.
- **X27** (the switch clock): the same in every arm, so not a source of any
  difference reported.
- **K01, K02**: under the jump rotation a region's next level is unrelated
  to its present one, so any value of the neighbour is information beyond
  the present level at the pulse; the contrasts are not restatements of
  those results.
- **D015**: persistence and consumption only. No statement about free
  energy is made.
- **P07** (information about a location's future is present elsewhere in an
  extended, moving environment): the jump rotation is a designed instance.
  What a pulse population does with it here is take up position.

## Novelty

Checked against the repository only; no search outside it was made in this
iteration, so no claim of novelty outside it is made. I002's review notes
(from search titles) that pinning and drift of pulses at jumps in a
parameter are established for reaction-diffusion pulses; the edge asymmetry
may be an instance of known pulse dynamics in heterogeneous media, and a
literature request should look before it is called new. New in this record:
the jump-rotation environment and its tests; the measured asymmetry and its
time course; the limit on the whole-ring effect; the finding that mirror
arms from a chiral history are not mirror images, with its size; the
displacement result.

## What it does not show

- **Not use of advance information.** (a) The cue is the supply: a
  neighbour that holds a region's next level also delivers substrate across
  the boundary before that level arrives. (b) One relation, two sides: under
  a jump of one region "my neighbour holds my next level" and "my neighbour
  held my present level one interval ago" are the same statement, and the
  two edges of contrast 2 are the two sides of every boundary. Contrast 2
  measures on which side pulses stand. It cannot say whether they respond to
  what is coming or have followed what was. (c) Nothing about free energy.
- **Not a value for persistence.** The ring's pulse count shows no detected
  effect; the interval reaches +5.1%, so the +3.7% of the reduced
  calculation is not excluded either. Four unadjusted secondary measures
  lean positive.
- The mechanism of the asymmetry is not established. It is not explained by
  the last two intervals at a boundary and it is still growing at 800.
- The second stage exists because the first failed. Its far-against-farther
  calibration resolves 4%, and its zone zero 8%, and one far arm shows a
  smaller asymmetry of its own.
- One model, one dimension, one parameter set, twelve histories per
  condition, patterns from a constrained law, a threshold of 0.1 for a
  pulse, zones of 10 length units. Dependence on any of these is unchecked.
- C2 does not separate memory in pulse numbers from memory in the substrate.
- The displacement test was not run under the travelling drive.

## Suggested next question

1. For the review: is contrast 2 pulse drift along a substrate gradient,
   spread by division across a boundary, or competition with established
   neighbours? Following pulses one by one across boundaries would separate
   the first two. The lineage tracker already links them frame by frame;
   the frames are not stored, so this needs the campaign regenerated with
   the tracks kept, and no new design.
2. The whole-ring question needs a design whose arms give regions the same
   sequences of levels, not only the same pair statistics: for instance one
   pattern and one jump, with the comparison made between rings whose
   regions are laid out in a different order in space.
3. C2 is the first positive test of memory in M01 and is cheap to isolate:
   the same forks, continued under the reversed jump with the substrate
   alone or the pulses alone taken from an unrelated history.
4. Anticipation in the programme's sense still needs what I002's review
   named: a cue that is not the supply. This iteration adds that a test of it
   also needs arms that do not differ in what the fields remember.
